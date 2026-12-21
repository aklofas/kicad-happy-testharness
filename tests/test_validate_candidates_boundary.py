"""validate_candidates clones only well-formed https candidates into a scratch dir each job
owns, and cleans up only that dir (sec A1-F1)."""
import sys
from pathlib import Path

import pytest

HARNESS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS / "tools"))
import validate_candidates as vc  # noqa: E402

pytestmark = pytest.mark.unit

OK = {"owner": "acme", "repo": "board", "url": "https://github.com/acme/board"}


@pytest.mark.parametrize("bad", [
    {"repo": "/etc"}, {"repo": "../../victim"}, {"owner": ".."}, {"repo": "a/../b"},
    {"repo": ""}, {"owner": "a/b"}, {"url": "ext::sh -c x"}, {"url": "http://github.com/acme/board"},
    {"url": "file:///tmp/x"},
])
def test_malformed_candidates_are_rejected(bad):
    assert vc.candidate_rejection({**OK, **bad})


def test_gitlab_subgroup_repo_is_accepted():
    assert vc.candidate_rejection({**OK, "repo": "group/sub-proj.v2"}) is None


def test_failed_clone_cleans_only_its_own_job_dir(tmp_path, monkeypatch):
    keep = tmp_path / "acme" / "board"
    keep.mkdir(parents=True)
    (keep / "precious.txt").write_text("x")
    monkeypatch.setattr(vc, "_shallow_clone", lambda url, dest, timeout=60: False)
    assert vc.validate_one(OK, str(tmp_path), 10)[2] == "clone_failed"
    assert (keep / "precious.txt").exists()
    assert not list(tmp_path.glob("job_*"))
    assert vc.validate_one({**OK, "repo": "/etc"}, str(tmp_path), 10)[2] == "invalid_candidate"


def test_resume_merge_dedupes_by_owner_repo():
    """code A5-F9: the incremental save wrote this run's passes, then the final merge added
    them again (existing + passed)."""
    old = [{"owner": "a", "repo": "x", "v": 1}, {"owner": "b", "repo": "y", "v": 1}]
    new = [{"owner": "b", "repo": "y", "v": 2}, {"owner": "c", "repo": "z", "v": 2}]
    merged = vc.merge_validated(old + new[:1], new)
    assert [(c["owner"], c["v"]) for c in merged] == [("a", 1), ("b", 2), ("c", 2)]


def test_clone_timeout_default_and_flag_reach_the_clone(monkeypatch, tmp_path):
    """TH-038: a 60 s clone timeout misread 200 MB repos as clone_failed."""
    seen = []
    monkeypatch.setattr(vc, "_shallow_clone", lambda url, dest, timeout: seen.append(timeout) or False)
    vc.validate_one(OK, str(tmp_path), 10)
    vc.validate_one(OK, str(tmp_path), 10, clone_timeout=300)
    assert seen == [180, 300]


def test_scan_records_max_format_versions(tmp_path):
    (tmp_path / "a.kicad_sch").write_text('(kicad_sch\n\t(version 20260306)\n\t(lib_id "x")\n)\n')
    (tmp_path / "b.kicad_sch").write_text('(kicad_sch (version 20211123) (lib_id "y"))\n')
    (tmp_path / "c.kicad_pcb").write_text('(kicad_pcb\n\t(version 20260206)\n)\n')
    scan = vc._scan_repo(tmp_path)
    assert scan["max_sch_version"] == 20260306
    assert scan["max_pcb_version"] == 20260206
    assert vc._scan_repo(tmp_path / "nothing")["max_sch_version"] is None


def test_scan_records_generator_versions(tmp_path):
    (tmp_path / "a.kicad_sch").write_text(
        '(kicad_sch\n\t(version 20260306)\n\t(generator "eeschema")\n\t(generator_version "10.99")\n)\n')
    (tmp_path / "b.kicad_pcb").write_text('(kicad_pcb (version 20261130) (generator "pcbnew") (generator_version "11.0"))\n')
    (tmp_path / "c.kicad_sch").write_text('(kicad_sch (version 20211123) (generator eeschema))\n')
    assert vc._scan_repo(tmp_path)["generator_versions"] == ["10.99", "11.0"]
    assert vc._scan_repo(tmp_path / "nothing")["generator_versions"] == []


def test_validated_record_carries_format_versions(tmp_path, monkeypatch):
    scan = {**vc._scan_repo(tmp_path), "total_components": 9, "kicad_sch_files": 1,
            "max_sch_version": 20260306, "quality_score": 50}
    monkeypatch.setattr(vc, "validate_one", lambda c, *a: (c, scan, "pass"))
    cands, out = tmp_path / "c.json", tmp_path / "v.json"
    cands.write_text('[{"owner": "acme", "repo": "board", "url": "https://github.com/acme/board"}]')
    monkeypatch.setattr(sys, "argv", ["validate_candidates.py", "--input", str(cands), "--output", str(out), "--jobs", "1"])
    vc.main()
    import json
    rec = json.loads(out.read_text())[0]["validation"]
    assert rec["max_sch_version"] == 20260306 and rec["max_pcb_version"] is None
    assert rec["generator_versions"] == []


FP = '(footprint "R:R_0603" (layer "F.Cu") (property "Reference" "R1") (pad "1" smd rect))'


@pytest.mark.parametrize("board, expected", [
    # KiCad 8+ writes tabs
    (f'(kicad_pcb\n\t(version 20240108)\n\t{FP}\n\t{FP}\n)\n', 2),
    # KiCad 6/7 write two spaces
    (f'(kicad_pcb (version 20221018)\n  {FP}\n  {FP}\n  {FP}\n)\n', 3),
    # KiCad 5 says (module
    ('(kicad_pcb (version 20171130)\n  (module R_0603 (layer F.Cu) (fp_text reference R1))\n)\n', 1),
    # generated boards: no indent, deep indent, everything on one line
    (f'(kicad_pcb (version 20240108)\n{FP}\n            {FP}\n)\n', 2),
    (f'(kicad_pcb (version 20240108) {FP} {FP} {FP} {FP})', 4),
    ('(\n  kicad_pcb\n  (\n    footprint\n    "A"\n  )\n  (\n    module\n    B\n  )\n)\n', 2),
    # a footprint name inside a string, and a (footprint property nested in a footprint, are not counted
    ('(kicad_pcb (version 20240108)\n\t(gr_text "(footprint x" (at 0 0))\n'
     '\t(footprint "A" (layer "F.Cu") (footprint "nested"))\n)\n', 1),
])
def test_footprint_count_is_depth_based(tmp_path, board, expected):
    p = tmp_path / "b.kicad_pcb"
    p.write_text(board)
    assert vc._count_footprints_pcb(p) == expected
