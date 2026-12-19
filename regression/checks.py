"""Assertion data model and evaluation for analyzer outputs.

Assertions are machine-checkable facts about what an analyzer should
find in a specific file. They live in reference/{owner}/{repo}/{project}/assertions/{type}/
and are checked into git, providing permanent regression protection.

Assertion format:
{
    "file_pattern": "dcdc.kicad_sch",
    "analyzer_type": "schematic",
    "assertions": [...]
}

Supported operators:
    range, min_count, max_count, equals, exists, not_exists,
    greater_than, less_than, field_equals, contains_match,
    not_contains_match, count_matches
"""

import fnmatch
import functools
import json
import re
import sys
from pathlib import Path


@functools.lru_cache(maxsize=256)
def _compile(pattern):
    """Compile and cache a regex pattern (case-insensitive)."""
    return re.compile(pattern, re.IGNORECASE)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import resolve_path, split_quoted_path
from reference_io import resolve_project_path
from regression.schema_era import normalize_schema_era

# All supported assertion operators — validated at load time
KNOWN_OPS = frozenset({
    "range", "min_count", "max_count", "equals", "exists", "not_exists",
    "greater_than", "less_than", "field_equals", "contains_match",
    "not_contains_match", "count_matches",
})


def validate_assertion_structure(assertion, source_file=None):
    """Validate assertion structure at load time. Returns list of warning strings."""
    warnings = []
    prefix = f"{source_file}: " if source_file else ""

    if not isinstance(assertion, dict):
        warnings.append(f"{prefix}assertion is not a dict")
        return warnings

    aid = assertion.get("id", "?")

    if "id" not in assertion:
        warnings.append(f"{prefix}assertion missing 'id'")
    if "description" not in assertion:
        warnings.append(f"{prefix}[{aid}] missing 'description'")

    check = assertion.get("check")
    if not isinstance(check, dict):
        warnings.append(f"{prefix}[{aid}] missing or invalid 'check'")
        return warnings

    if "path" not in check:
        warnings.append(f"{prefix}[{aid}] check missing 'path'")
    if "op" not in check:
        warnings.append(f"{prefix}[{aid}] check missing 'op'")

    return warnings


def assertion_errors(assertion):
    """Reasons the engine refuses to evaluate an assertion (it is reported as a load error):
    an operator outside KNOWN_OPS would fail forever (TH-100), and a non-aspirational lock on
    an INCORRECT finding may pin the defect it reports unless a review says otherwise (TH-105)."""
    errors = []
    check = assertion.get("check") if isinstance(assertion, dict) else None
    if not isinstance(check, dict):
        return errors
    if "op" in check and check["op"] not in KNOWN_OPS:
        errors.append(f"unknown operator '{check['op']}'")
    # TH-109: these defaults make a check that cannot fail (pattern "" / ".*", range 0..inf)
    if check.get("op") in ("contains_match", "not_contains_match", "count_matches") \
            and "pattern" not in check and not check.get("where"):
        errors.append(f"{check['op']} without 'pattern' or 'where'")
    if check.get("op") == "range" and "min" not in check and "max" not in check:
        errors.append("range without 'min' or 'max'")
    desc = str(assertion.get("description") or "").lstrip()
    if (desc.upper().startswith("INCORRECT") and not assertion.get("aspirational")
            and not assertion.get("incorrect_review")):
        errors.append("non-aspirational lock on an INCORRECT finding without incorrect_review")
    return errors


def _item_field(item, field):
    """Get a field value from a dict, supporting dotted paths (e.g., 'r_top.ref')."""
    if not isinstance(item, dict):
        return ""
    parts = split_quoted_path(field) if '["' in field else field.split(".")
    val = item
    for part in parts:
        if isinstance(val, dict):
            val = val.get(part, "")
        else:
            return ""
    return val


def _item_path(item, field):
    """A dotted-path field of a dict item, or None when any step is missing (plain keys read
    exactly like item.get)."""
    val = item
    for part in (split_quoted_path(field) if '["' in field else field.split(".")):
        if not isinstance(val, dict):
            return None
        val = val.get(part)
    return val


def _field_strings(field_val):
    """Normalize a field value into an iterable of strings for regex matching.

    For scalars, returns a single-element list with str(field_val).
    For lists, returns str() of each element. This lets contains_match /
    not_contains_match / count_matches iterate list-typed fields (e.g., a
    finding's `components: ["R5", "C3"]`) without relying on Python's
    list repr (TH-031).
    """
    if isinstance(field_val, list):
        return [str(v) for v in field_val]
    return [str(field_val)]


def _empty_aware_strings(field_val):
    """Like _field_strings, but null and [] read as the empty string, the same as a missing
    key: a required-field lock (`not_contains_match pattern=^$`) must fail on a field that
    regressed to null or to an empty list."""
    if field_val is None or field_val == []:
        return [""]
    return _field_strings(field_val)


def _item_match(item, field, pat, where, empty_aware=False):
    """The string of a list item that `pat` matches, or None. `field` "." is the item itself
    (lists of plain values); any other field reads a dict item. With `where` ({field: regex}),
    every listed field must also match (an empty list reads as ""); a missing field never does."""
    if field == ".":
        if item is None or isinstance(item, (dict, list)):
            return None
        strings = [str(item)]
    elif isinstance(item, dict):
        val = _item_field(item, field)
        strings = _empty_aware_strings(val) if empty_aware else _field_strings(val)
    else:
        return None
    for wfield, wpattern in (where or {}).items():
        wval = _item_path(item, wfield) if isinstance(item, dict) else None
        if wval is None or not any(_compile(wpattern).search(s) for s in _empty_aware_strings(wval)):
            return None
    for s in strings:
        if pat.search(s):
            return s
    return None


def _countable(val):
    if val is None:
        return 0
    if isinstance(val, (list, dict)):
        return len(val)
    if isinstance(val, float):
        return val      # a fractional scalar keeps its value: int(6.5) would compare as 6
    if isinstance(val, int):
        return int(val)
    return 0


def evaluate_assertion(assertion, data):
    """Evaluate a single assertion against analyzer output."""
    if "schema_era" in assertion:
        assertion["schema_era"] = normalize_schema_era(assertion["schema_era"])
    check = assertion.get("check", {})
    path = check.get("path", "")
    op = check.get("op", "")
    desc = assertion.get("description", "")
    aid = assertion.get("id", "?")

    result = {"id": aid, "description": desc, "passed": False}

    # detector_filter: pre-filter findings[] by detector name before evaluation; an indexed
    # head (findings[1].x) indexes the filtered list (TH-109)
    detector_filter = check.get("detector_filter")
    head = re.match(r'^(\w+)\[(\d+)\](?:\.(.+))?$', path) if detector_filter else None
    if head:
        items = [item for item in resolve_path(data, head.group(1)) or []
                 if isinstance(item, dict) and item.get("detector") == detector_filter]
        idx = int(head.group(2))
        val = items[idx] if idx < len(items) else None
        if val is not None and head.group(3):
            val = resolve_path(val, head.group(3))
    else:
        val = resolve_path(data, path)
        if detector_filter and isinstance(val, list):
            val = [item for item in val
                   if isinstance(item, dict) and item.get("detector") == detector_filter]

    if op == "range":
        count = _countable(val)
        lo, hi = check.get("min", 0), check.get("max", float("inf"))
        result["passed"] = lo <= count <= hi
        result["actual"] = count
        result["expected"] = f"{lo}-{hi}"
    elif op == "min_count":
        count = _countable(val)
        threshold = check.get("value", 0)
        if not isinstance(threshold, (int, float)):
            result["passed"] = False
            result["actual"] = count
            result["expected"] = threshold
        else:
            result["passed"] = count >= threshold
            result["actual"] = count
            result["expected"] = f">= {threshold}"
    elif op == "max_count":
        count = _countable(val)
        threshold = check.get("value", 0)
        if not isinstance(threshold, (int, float)):
            result["passed"] = False
            result["actual"] = count
            result["expected"] = threshold
        else:
            result["passed"] = count <= threshold
            result["actual"] = count
            result["expected"] = f"<= {threshold}"
    elif op == "equals":
        expected = check.get("value")
        # When comparing a list/dict to a number, compare count
        if isinstance(val, (list, dict)) and isinstance(expected, (int, float)):
            actual = len(val)
            result["passed"] = actual == expected
            result["actual"] = actual
        else:
            result["passed"] = val == expected
            result["actual"] = val
        result["expected"] = expected
    elif op == "exists":
        result["passed"] = val is not None and val != [] and val != {} and val != ""
        result["actual"] = "present" if result["passed"] else "missing"
        result["expected"] = "present"
    elif op == "not_exists":
        result["passed"] = val is None or val == [] or val == {} or val == ""
        result["actual"] = "missing" if result["passed"] else "present"
        result["expected"] = "missing"
    elif op == "greater_than":
        count = _countable(val)
        threshold = check.get("value", 0)
        if not isinstance(threshold, (int, float)):
            result["passed"] = False
            result["actual"] = count
            result["expected"] = threshold
        else:
            result["passed"] = count > threshold
            result["actual"] = count
            result["expected"] = f"> {threshold}"
    elif op == "less_than":
        count = _countable(val)
        threshold = check.get("value", 0)
        if not isinstance(threshold, (int, float)):
            result["passed"] = False
            result["actual"] = count
            result["expected"] = threshold
        else:
            result["passed"] = count < threshold
            result["actual"] = count
            result["expected"] = f"< {threshold}"
    elif op == "field_equals":
        if not isinstance(val, list):
            result["actual"] = "not a list"
            result["expected"] = check.get("assert_value")
            return result
        match_field = check.get("match_field", "")
        match_value = check.get("match_value", "")
        assert_field = check.get("assert_field", "")
        assert_value = check.get("assert_value", "")
        found = False
        for item in val:
            if isinstance(item, dict) and _item_path(item, match_field) == match_value:
                actual = _item_path(item, assert_field)
                result["actual"] = actual
                result["expected"] = assert_value
                result["passed"] = actual == assert_value
                found = True
                break
        if not found:
            result["actual"] = f"{match_field}={match_value} not found"
            result["expected"] = assert_value
    elif op == "contains_match":
        if not isinstance(val, list):
            result["actual"] = "not a list"
            return result
        field = check.get("field", "")
        pattern = check.get("pattern", "")
        pat = _compile(pattern)
        for item in val:
            s = _item_match(item, field, pat, check.get("where"))
            if s is not None:
                result["passed"] = True
                result["actual"] = s
                result["expected"] = f"match for /{pattern}/"
                return result
        result["actual"] = f"no match in {len(val)} items"
        result["expected"] = f"match for /{pattern}/"
    elif op == "not_contains_match":
        if not isinstance(val, list):
            result["passed"] = True
            result["actual"] = "not a list"
            return result
        field = check.get("field", "")
        pattern = check.get("pattern", "")
        pat = _compile(pattern)
        for item in val:
            s = _item_match(item, field, pat, check.get("where"), empty_aware=True)
            if s is not None:
                result["passed"] = False
                result["actual"] = s
                result["expected"] = f"no match for /{pattern}/"
                return result
        result["passed"] = True
        result["actual"] = f"no match in {len(val)} items"
        result["expected"] = f"no match for /{pattern}/"
    elif op == "count_matches":
        if not isinstance(val, list):
            result["actual"] = 0
        else:
            field = check.get("field", "")
            pattern = check.get("pattern", ".*")
            pat = _compile(pattern)
            count = 0
            # Count the item once if any element of the (possibly-list) field matches.
            for item in val:
                if _item_match(item, field, pat, check.get("where")) is not None:
                    count += 1
            result["actual"] = count
        expected = check.get("value", 0)
        result["passed"] = result["actual"] == expected
        result["expected"] = f"exactly {expected} matches"
    else:
        result["actual"] = f"unknown op: {op}"

    return result


def load_assertions(data_dir, analyzer_type=None, file_pattern=None, repo_name=None):
    """Load assertion files from reference/{owner}/{repo}/{project}/assertions/{type}/.

    Args:
        data_dir: Path to the reference/ directory (utils.DATA_DIR, under the
            data root that KICAD_HAPPY_TESTHARNESS_DATA_DIR can relocate)
        analyzer_type: Filter to one type (schematic, pcb, gerber)
        file_pattern: Filter by file_pattern glob
        repo_name: Filter to one repo

    Returns list of assertion set dicts, each with extra 'repo', 'project',
    'project_path' keys for mapping back to outputs.
    """
    if not data_dir.exists():
        return []

    all_assertions = []

    # Walk reference/{owner}/{repo}/{project}/assertions/{type}/*.json
    repo_dirs = []
    if repo_name:
        rd = data_dir / repo_name
        if rd.exists() and rd.is_dir():
            repo_dirs.append(rd)
    else:
        for owner_dir in sorted(data_dir.iterdir()):
            if not owner_dir.is_dir() or owner_dir.name.startswith("."):
                continue
            for repo_dir in sorted(owner_dir.iterdir()):
                if repo_dir.is_dir() and not repo_dir.name.startswith("."):
                    repo_dirs.append(repo_dir)

    for repo_dir in repo_dirs:
        for proj_dir in sorted(repo_dir.iterdir()):
            if not proj_dir.is_dir():
                continue
            assertions_dir = proj_dir / "assertions"
            if not assertions_dir.exists():
                continue

            # Resolve project_path for output file mapping.
            # Try baselines metadata first, then discover from repo.
            repo_key = f"{repo_dir.parent.name}/{repo_dir.name}"
            project_path = resolve_project_path(repo_key, proj_dir.name)

            # Stray-directory guard: a project dir with assertions/ but no
            # baselines/metadata.json AND no resolvable project_path in the
            # checked-out corpus is almost certainly a leftover from a prior
            # layout restructure (TH-035). Skip with a warning rather than
            # silently mis-resolving output file paths via project_prefix("").
            if project_path is None and not (proj_dir / "baselines").is_dir():
                print(
                    f"WARNING: skipping stray project dir without baselines/ "
                    f"and unresolvable project_path: {proj_dir}",
                    file=sys.stderr,
                )
                # A BUGFIX guard lives only where bugfix_registry.json points, so
                # skipping it would switch the guard off unseen (TH-126).
                for f in sorted(assertions_dir.glob(f"{analyzer_type or '*'}/*_bugfix.json")):
                    if file_pattern and not fnmatch.fnmatch(f.name[:-len("_bugfix.json")], file_pattern):
                        continue
                    all_assertions.append({
                        "_load_error": "BUGFIX guard in a stray project dir: re-point its "
                                       "bugfix_registry.json entry to the project's folder",
                        "_repo": repo_key, "_project": proj_dir.name,
                        "_project_path": None, "_source_file": str(f),
                        "analyzer_type": f.parent.name, "file_pattern": f.name,
                        "assertions": [],
                    })
                continue

            type_dirs = []
            if analyzer_type:
                td = assertions_dir / analyzer_type
                if td.exists() and td.is_dir():
                    type_dirs.append(td)
            else:
                for d in sorted(assertions_dir.iterdir()):
                    if d.is_dir():
                        type_dirs.append(d)

            for type_dir in type_dirs:
                for f in sorted(type_dir.glob("*.json")):
                    try:
                        data = json.loads(f.read_text(encoding="utf-8"))
                        if file_pattern:
                            fp = data.get("file_pattern", "")
                            if not fnmatch.fnmatch(fp, file_pattern):
                                continue
                        # Validate assertion structure at load time
                        for a in data.get("assertions", []):
                            warnings = validate_assertion_structure(a, str(f))
                            for w in warnings:
                                print(f"WARNING: {w}", file=sys.stderr)
                            errs = assertion_errors(a)
                            if errs:
                                a["_invalid"] = "; ".join(errs)
                        # Annotate with location info for output mapping
                        data["_repo"] = repo_key
                        data["_project"] = proj_dir.name
                        data["_project_path"] = project_path
                        data["_source_file"] = str(f)
                        all_assertions.append(data)
                    except (json.JSONDecodeError, OSError, UnicodeDecodeError, AttributeError) as e:
                        # an unreadable file is an error set, never a silent loss of its assertions
                        all_assertions.append({
                            "_load_error": f"{type(e).__name__}: {e}",
                            "_repo": repo_key, "_project": proj_dir.name,
                            "_project_path": project_path, "_source_file": str(f),
                            "analyzer_type": type_dir.name, "file_pattern": f.name,
                            "assertions": [],
                        })

    return all_assertions
