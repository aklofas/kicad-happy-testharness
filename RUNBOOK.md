# Test Harness Runbook

27 operational checklists for the kicad-happy test harness. Designed for Claude Code
agents working autonomously or with minimal supervision.

**This is the primary operational reference.** Agents MUST follow the relevant
checklist rather than improvising workflows. If a task doesn't fit any checklist,
follow the closest one and add a new checklist for the pattern afterward.

**Checklists are living documents.** Update them when:
- A new tool or script is added to the harness
- An existing step is found to be wrong or incomplete
- A new workflow pattern is established that should be repeatable
- A step caused a problem and needs to be clarified or expanded

**Prerequisites:** `KICAD_HAPPY_DIR` env var set (or `../kicad-happy` exists), repos
checked out via `python3 checkout.py`, manifests built via `python3 discover.py`.
`checkout.py` (clone or pin failures) and `run/run_datasheets.py` (download failures, sync
errors) exit 1 when anything failed; pass `--best-effort` to accept partial results.

---

## Checklist 1: Validate a kicad-happy code change

Use when the kicad-happy repo has new or modified analyzer code and you need to verify
it doesn't break anything.

### 1a. Determine what changed

```bash
python3 tools/detect_changes.py --since HEAD~1
```

This tells you which analyzer types are affected and what actions to take. If nothing
changed, stop here.

### 1b. Run affected analyzers

Only re-run the types flagged by `tools/detect_changes.py`. Use `--jobs 16` for speed.

```bash
python3 run/run_schematic.py --all --jobs 16          # if schematic affected
python3 run/run_pcb.py --all --jobs 16                # if pcb affected
python3 run/run_gerbers.py --all --jobs 16            # if gerber affected
python3 run/run_spice.py --all --jobs 16              # if spice affected
python3 run/run_emc.py --all --jobs 8                 # if emc affected
python3 run/run_thermal.py --all --jobs 8             # if thermal affected (needs sch+pcb)
```

A mutating full-corpus run requires `--all`; an empty selection exits 2 (B12/TH-049).

Add `--repo {repo}` to test a single repo first before full corpus.
Add `--cross-section quick_200` to test a balanced ~200-repo subset.
Add `--validate` to check output JSON structure.
The batch runners parallelize (default `--jobs` = cpu count); not every tool takes `--jobs` or `--resume`, so check its options.

### 1c. Run assertions

```bash
python3 regression/run_checks.py --type {type}
```

Compare pass/fail counts against status.md. Any NEW failures (not pre-existing) are
regressions caused by the code change.

### 1c2. Run parser verification (v1.3+)

If the schematic analyzer changed, run the independent parser verification:

```bash
python3 validate/verify_parser.py --cross-section smoke --summary    # quick
python3 validate/verify_parser.py --jobs 16                          # full corpus
```

An independent S-expression reader walks the raw `.kicad_sch` source and compares
extracted component refs, nets, and labels against the analyzer output. Any mismatches
are extraction bugs — they corrupt every downstream detector, so always investigate
before continuing. File as KH-* with an `analyzer_section=parsing` label.

**Scope:** schematic files only. No PCB parser verifier exists yet.

**Limitation:** parser verification catches extraction bugs, not interpretation bugs.
A detector that reads R15 correctly but misclassifies its role will still pass this
check. See philosophy.md § "v1.3 correctness layers" for what each layer does and
does not cover.

### 1c3. Run property invariants (v1.3+)

```bash
python3 validate/validate_invariants.py --cross-section quick_200
```

Universal structural rules (e.g., divider ratio ∈ (0, 1), filter cutoff > 0 when
R > 0 and C > 0, no duplicate component refs). Invariant failures are shape bugs,
always investigate before any re-seed.

**Validator exit policy** (stated in each tool's docstring): `verify_parser.py` is
*enforcing* — exit 2 on any mismatch, text and `--json` alike. `validate_invariants.py`,
`validate_outputs.py`, `cross_analyzer.py`, `validate_emc.py` and `validate_spice.py` are
*advisory* — they exit 0 after a complete run (the corpus carries known violations, e.g.
thousands of invariant hits on smoke), so read their counts, never their exit status.

**Limitation:** invariants catch bugs in output *shape*, not *content*. A detector
that consistently reports a wrong `ratio = 0.5` for every divider still passes every
invariant.

### 1c4. Run A/B diff against prior kicad-happy commit (v1.3+)

For a blast-radius view larger than pass/fail counts:

```bash
python3 validate/ab_test.py HEAD~1 HEAD --cross-section quick_200
```

Reports files changed, new detections added, detections removed, values changed, and
top changed fields. Target runtime < 5 minutes on `quick_200`. Use this to distinguish
small code changes with large downstream impact from innocuous refactors.

### 1d. Run cross-validation

```bash
python3 validate/validate_spice.py --summary    # if spice affected
python3 validate/validate_emc.py --summary      # if emc affected
python3 validate/cross_analyzer.py --summary    # if schematic or pcb affected
```

### 1e. Check for schema drift

```bash
python3 validate/validate_schema.py diff
```

If new fields appeared, run `auto-seed` to report proposed field assertions and stale
references. It writes nothing: review the report, then add or update the assertion
specifications by hand.

### 1f. File issues for any regressions

See Checklist 5 (Issue Management) below.

### 1g. Audit constants and equations

Run after ANY code change to catch new/changed constants that need verification:

```bash
python3 validate/audit_constants.py scan --diff
python3 validate/audit_constants.py corpus   # check Vref heuristic coverage gap
python3 validate/audit_equations.py scan --diff
```

The `corpus` command now reports regulators falling back to the 0.6V heuristic
Vref. If a part appears 5+ times in the heuristic list, it's a candidate for the
`_REGULATOR_VREF` lookup table (see TH-009).

If new constants or equations appear, follow Checklist 11 to verify them before
merging. New constants without authoritative sources are a hallucination risk.

### 1h. Update status.md

Record what was tested, pass rates, and any new findings.

### 1i. Scan coverage + API bindings

`python3 tools/source_scan.py check --product $KICAD_HAPPY_DIR` must print CLEAN (lost emit
sites / EQ ids / constants / files, a grown per-rule untagged-era count, unresolved emit
sites, or an exception count that grew or shrank fail it; re-baseline only with
`--accept-baseline` and commit the diff). An exception-ledger shrink is edited into
`tools/scan_exceptions.json` in the same commit as the product change. When `check`
prints `coverage grew: …`, ratchet the baseline in the round's commit:
`python3 tools/source_scan.py check --product $KICAD_HAPPY_DIR --accept-baseline`. The same
check runs in the required offline tier as `tests/test_scan_coverage_gate.py`. When the
round moved symbols, pass its relocation map to the check (`check --map <relocation.json>`):
moved constants are re-keyed to their new file and a moved-from file reads `relocated (map)`
instead of lost (TH-070). Also: `python3 tools/api_migration.py apply-map <relocation.json> --product
$KICAD_HAPPY_DIR` lists every harness site to edit; `python3 tools/api_migration.py check`
must then show no violation from this round before the round's response record is
written. In the same re-baseline, apply the map to the constants registry and rescan both
audit registries (Checklist 11a; TH-076). An
`UNVERIFIABLE (dynamic binding; verify with apply-map)` line means a done/retire entry is
on `reference/product_api/binding_blind_list.json` (shrink-only; pinned by
`tests/test_api_migration.py`): verify its sites by hand with `apply-map` and teach the
scanner the binding shape so the entry can leave the list. Policy text for the product's
CONTRIBUTING: `tools/SCANNER_POLICY.md`.

---

## Checklist 2: Test a new kicad-happy feature

Use when a new feature (e.g., Monte Carlo, thermal analysis, what-if) has been
implemented and needs end-to-end validation.

### 2a. Nominal regression — verify existing outputs unchanged

```bash
python3 regression/run_checks.py --type schematic
python3 regression/run_checks.py --type pcb
python3 regression/run_checks.py --type spice
python3 regression/run_checks.py --type emc
```

All pass counts must match status.md baselines. If a new feature changes existing
analyzer outputs, the affected assertions may need re-seeding (see Checklist 4).

### 2b. Feature-specific testing

If the kicad-happy agent has written a test plan file (`TODO-{feature}-test-plan.md`),
execute it using **Checklist 17** instead of writing your own.

Otherwise, write or execute a test plan covering:
- Nominal operation (does it work on known-good inputs?)
- Edge cases (empty inputs, missing data, boundary values)
- Corpus smoke test (run on 50+ files, verify zero crashes)
- Output structure validation (expected JSON keys present)

### 2c. Integration testing

If the feature touches `format-report.py` or `entrypoint.sh`:
```bash
python3 $KICAD_HAPPY_DIR/action/format-report.py \
    --schematic {sch.json} --severity all --derating-profile commercial \
    --output /tmp/test_report.md --output-summary /tmp/test_summary.json
```

Verify backward compatibility (old flags still work, new flags are optional).

### 2d. Delete the test plan file when done

Test plan files (`TODO-*-test-plan.md`) are temporary — delete after execution.

---

## Checklist 3: Full corpus health check

Use periodically (e.g., weekly) or before a release to verify overall harness health.

### 3a. Run the health report

```bash
python3 tools/generate_health_report.py --log
```

Check for assertion count drops vs last logged entry. Any WARNING lines indicate
regressions.

### 3b. Check assertion staleness

```bash
python3 regression/check_staleness.py
```

If many assertions are stale (outputs newer than assertions), prune then re-seed:
```bash
python3 regression/seed.py --all --type {type} --prune-stale --dry-run  # preview removals
python3 regression/seed.py --all --type {type} --prune-stale            # remove stale
python3 regression/seed.py --all --type {type}
python3 regression/seed_structural.py --all --type {type}
```

### 3c. Run mutation testing

```bash
python3 validate/mutation_test.py --repo {repo} --type schematic --mutations 100
```

Target: 95%+ catch rate. If lower, assertions for that repo/type are too weak —
re-seed with structural assertions.

### 3d. Check detector coverage

```bash
python3 tools/coverage_detector_map.py
```

Any detector with corpus hits but zero assertions needs attention. Any detector
with zero equations or unverified constants is a risk area.

### 3e. Check cross-analyzer consistency

```bash
python3 validate/cross_analyzer.py --summary
```

Agreement should be >90%. Mismatches by check type indicate systematic issues.

### 3f. Check schema drift

```bash
python3 validate/validate_schema.py auto-seed
```

The command reports proposed assertions for new fields and stale references to
removed fields; it does not write assertions. Review the report, then add or update the
applicable assertion specifications by hand.

### 3g. Run the required test tiers

```bash
KICAD_HAPPY_DIR=<product checkout> .venv/bin/python -m pytest -m "unit or offline_contract"
```

`run_tests.py --unit` runs only the `unit` tier; the required set is `unit` plus
`offline_contract` (see pytest.ini). Must be 100% pass. If not, fix before doing anything else.

### 3h. (Reserved) Gold-standard benchmark

_Planned but not yet implemented._ Harness Checklist 23 documents the intended design
(`reference_gold/` tree + `validate/run_gold_checks.py` runner). Neither the runner
nor the curated entries exist.

### 3i. Run metamorphic test suite (v1.3+)

```bash
python3 tests/test_metamorphic.py
```

Expected: all invariance and covariance cases pass on the synthetic fixtures.
Failures indicate detectors that aren't causally responding to input changes, or that
are responding to cosmetic changes they should ignore. Investigate before any re-seed.

**Limitation:** v1.3 metamorphic tests run on synthetic fixtures only, not on real
corpus files. A detector can pass every metamorphic test on synthetic inputs and still
be insensitive on real layouts. Full real-corpus metamorphic testing is a v1.4
candidate.

### 3j. Run full-corpus parser verification (v1.3+)

```bash
python3 validate/verify_parser.py --jobs 16
```

Expected: 100% exact match on component references, 99.9%+ on values. Any mismatches
are parser bugs — file as KH-* and fix before the next corpus re-seed. Report lands in
`reports/parser_verification/latest.md`.

**Limitation:** catches extraction bugs only, not interpretation bugs.

---

## Checklist 4: Re-seed assertions after analyzer changes

Use when an analyzer change modifies output structure (new fields, changed counts,
renamed detections) and existing assertions are failing legitimately.

### Schema-era stamping (always on by default)

`seed.py` / `seed_structural.py` / `seed_negative.py` auto-stamp `schema_era`
on emitted assertions whose `detector_filter` is in the changed-detector registry
for the selected era (currently `regression/v30_changed_detectors.json`). The
default era is `CURRENT_SCHEMA_ERA` from `regression/schema_era.py`, currently
`"v3.0"`. For a recorded run pass it explicitly:

```bash
python3 regression/seed.py --repo X --schema-era v3.0
```

Never stamp a fresh re-seed with an older era: default `run_checks.py` keeps only
assertions whose era equals `CURRENT_SCHEMA_ERA` (or that carry no era), so a
`--schema-era v1.4` re-seed writes assertions that never run by default.

Use `--no-schema-era` only for debug runs where era stamping interferes with
what you're testing. See `regression/schema_era.py` for the module API and
`docs/superpowers/specs/2026-05-16-a8-schema-era-tagging-design.md` for the
full design. For bumping the era at v3.0+, see Checklist 27.

### 4a. Verify the change is correct

Before re-seeding, confirm the new output is correct — not a regression. Read the
diff output, check that counts make sense, verify new fields are populated correctly.

**Common trigger:** New additive rules (e.g., EMC PD-003/PD-004) add findings that
change SEED count assertions. This is expected for additive features — the finding
count increased because new rules fire, not because existing rules broke. Verify the
new findings are correct, then re-seed.

### 4b. Re-run analyzers for affected repos

```bash
python3 run/run_{type}.py --repo {owner/repo} --jobs 16
```

`{type}` is `schematic`, `pcb`, `spice`, `emc` or `thermal`; gerber uses
`run_gerbers.py`. For a full-corpus regeneration replace `--repo {owner/repo}` with
`--all` (a run with no selector exits 2).

**After every runner pass, prove the outputs were actually rewritten** — a
runner's PASS count is NOT evidence (a stale pre-existing output can conceal an
analyzer failure unless rewriting is verified). Before the pass, touch a marker
file; after it, compare:

```bash
find results/outputs/{type} -name '*.json' ! -name capability_mode.json ! -name '_*' -newer <marker> | wc -l   # must ≈ unit count
```

The chained runners (emc / spice / thermal) retire a downstream output whose schematic (or,
for thermal, schematic or PCB) output is missing or `.stale`: they rename it `<name>.stale`,
print `RETIRED ...`, and count `retired` in `_aggregate.json`, so an output built from an
upstream that has since timed out or vanished stops feeding `run_checks`. Expect a one-time
retirement of the orphans at the first full pass after this rule (2026-10-25: EMC 127,
SPICE 46, thermal 23); assertions on them then report "output file not found" — reseed or
recover the upstream.

Any shortfall beyond the known timeout class means the analyzer is failing
silently — run it by hand on one unit (the runner's exact command) and read
stderr before doing anything else. For a release regen, also run the chain
oracle (`results/v230_regen/chain_oracle.py` pattern): the fresh corpus
outputs for the gate's `--full` chain projects must equal the chain's
candidate tree modulo inputs/capability_mode_ref/elapsed_s.

**SPICE runs are hermetic by default (TH-059 harness half): `run_spice.py` strips distributor credentials unless `--online`, so `summary.pass` locks seeded since the v2.3.2 regen assume no live part lookups. Audit skips, not just rewrites:** the simulator reports `skip` (never `fail`) when a measurement cannot be read back, so a broken environment looks like a quiet run. After the pass, bucket `summary.skip` / `summary.total` by whether the unit path has whitespace or punctuation — the two rates must agree (~3 %). The v2.3.2 regen first pass skipped 95 % of sims on 5,198 units because the per-unit `--workdir` carried raw repo/file names into an unquoted ngspice redirect (KH-463 / TH-075; `unit_workdir()` now sanitizes the name).

**pcb timeout class (TH-055):** the standard pass quarantines a board whose previous output exists but which times out at 120 s as `<out>.stale`. Collect those repos and run a recovery pass before emc/thermal (they consume pcb outputs): `run_pcb.py --repo-list <repos> --jobs 8 --timeout 600`, then `--jobs 6 --timeout 1800` for the remainder; delete a `.stale` only once a fresh output exists next to it. v2.3.2 regen: 189 quarantined → 183 recovered at 600 s; the remainder are the KH-449 MAXWELL board and five other large THT boards.

### 4c. Snapshot new baselines

```bash
python3 regression/snapshot.py --repo {repo}
```

### 4d. Prune stale seed assertions

```bash
python3 regression/seed.py --all --type {type} --prune-stale --dry-run  # preview
python3 regression/seed.py --all --type {type} --prune-stale            # remove
```

Removes seed assertion files whose outputs no longer meet seeding thresholds
(e.g., sub-sheets with <10 components). Do this BEFORE re-seeding to avoid
re-generating assertions that will immediately be stale again.

### 4e. Re-seed assertions

```bash
python3 regression/seed.py --all --type {type}
python3 regression/seed_structural.py --all --type {type}
```

SEED tolerance scales with count: <50 items →10%, 50-200 →5%, >200 →3%.

### 4f. Reconcile and audit bugfix assertions

```bash
python3 regression/generate_bugfix_assertions.py            # dry-run: added / updated / removed / unchanged
python3 regression/generate_bugfix_assertions.py --apply    # write (atomic), after reviewing the diff above
python3 regression/audit_bugfix_paths.py
```

The generator is a grouped reconciliation (TH-057): every `*_bugfix.json`
is brought into agreement with the registry by id — changed expected values
print as `~ BUGFIX-… check.value: 7 -> 6`, registry removals as `- …`, and a
file whose last record was removed is deleted. `--issue KH-nnn` scopes both
additions and removals to that issue; other issues' records in the same file
are untouched. Hand-authored files at a generator path are an error. Every
validation error (hand-authored collision, duplicate id, incomplete registry row)
is collected before any write, so those abort the run with nothing written
(two-phase). An I/O error during the write phase can still leave earlier files
written; rerunning is idempotent and converges. Duplicate ids are checked per
output file, not registry-wide, on purpose: the real registry reuses `-01`
across different files for KH-066, KH-077, KH-118 and KH-150. An updated record
that keeps a non-current `schema_era` prints a `! … keeps schema_era=…` warning
(see 27f).
The audit then verifies all bugfix assertions resolve to actual output files —
any "unmatched" entries indicate wrong `project` or `source_file` paths in the
registry. Fix them before proceeding.

### 4g. Run assertions to verify 100% pass

```bash
python3 regression/run_checks.py --type {type}
```

### 4h. Promote to reference

```bash
python3 regression/promote.py --repo {repo} --apply
```

### 4i. Update status.md and reset health baseline

```bash
python3 tools/generate_health_report.py --reset-baseline "re-seed after {reason}"
```

This sets the new assertion count as the comparison baseline so the next health
report doesn't flag the intentional count change as a regression.

---

## Checklist 5: Issue management

### Filing a new issue

Either agent (main-repo or harness) can file issues. All issues live in the
harness repo's `ISSUES.md` — this is the single source of truth.

1. Check `ISSUES.md` "Numbering convention" for the next available number
   - KH-* for kicad-happy analyzer bugs
   - TH-* for test harness infrastructure bugs
2. Add the issue to the appropriate section in ISSUES.md using the format described
   there. Every issue **must** include:
   - **Function name and line number** that produces the wrong result (not just the file)
   - **Actual input values** from the repro file (component ref, field values, matrix, etc.)
   - **Expected vs actual output** — what the code returns and what it should return
   - **Root cause** that describes what the code *does wrong*, not what it's "missing".
     Trace the code path for the repro input and identify the exact line that diverges.

   Common root-cause pitfalls to avoid:
   - "Code doesn't check X" — verify by tracing; it may check X but match the wrong strings
   - "Code ignores field Y" — it may read Y but apply it in the wrong priority order
   - "Code doesn't apply Z" — it may apply Z but compute the inputs to Z incorrectly
   - "Fix exists but callers bypass it" — check all call sites, not just the function body

```markdown
### KH-NNN — One-line title (SEVERITY)

**Symptom:** What goes wrong (cite specific component refs and values).

**Root cause:** `function_name()` at `file.py:NNN` does X with input Y, producing Z
instead of expected W. Trace: [step-by-step through the code path].

**File:** `file.py:NNN-MMM` (function name), `:NNN` (secondary location if applicable).

**Repro:** `owner/repo` — specific file, specific component ref, specific field values.

**Discovered:** YYYY-MM-DD via {context}.
```

3. Increment the "Next KH/TH number" in the numbering section — update the
   `Next KH number: **KH-NNN**` line (or TH equivalent).
4. Update memory files — update `memory/project_issues_kicad_happy.md` or
   `memory/project_issues_testharness.md` with the new next number and open
   issue count.

### Fixing an issue — main-repo agent (kicad-happy)

The main-repo agent owns the code fix and local verification. It edits
harness files (ISSUES.md, FIXED.md) but does not commit them — the harness
agent owns git in this repo.

**Push policy:** The main-repo agent commits freely but does NOT push until
the user explicitly says to. Stacked commits are fine. Pushes are gated on
completed/coherent snapshots at the user's discretion. The harness agent
can commit and push its own repo freely.

1. **Fix the bug** in the kicad-happy repo.
2. **Verify locally:**
   - `python3 -m py_compile <changed_file>` for every modified file.
   - `python3 <script> --help` smoke test for every modified CLI.
   - Run any synthetic unit tests (inline `python3 -c "..."`) that exercise
     the fix against controlled inputs.
3. **Commit** in the kicad-happy repo with message `Fix KH-NNN <short desc>`.
4. **Update harness tracker** (edit, do not commit):
   - Remove the issue from `ISSUES.md`.
   - Update the open issue count and "Next KH/TH number" in `ISSUES.md`.
   - Add it to `FIXED.md` using this format:

```markdown
## YYYY-MM-DD — Batch NN: Short description (KH-NNN)

### KH-NNN (SEVERITY): One-line title

- **Where fixed:** kicad-happy repo, commit `SHA`
- **Root cause**: Detailed explanation of WHY it broke
- **Fix**: What was changed
- **Verified**: Local verification (py_compile, --help, synthetic tests)
- **Harness verification**: Affected analyzer types. Suggested corpus cross-section or specific repos to re-run.
```
5. **Write targeted verification tests** — for each fix, write a short
   Python script (or inline `python3 -c "..."` command) that the harness
   agent can run against corpus outputs to confirm the fix is working.
   These tests should:
   - Run against real analyzer output JSON (not synthetic data — that was
     the local verification in step 2)
   - Check the specific field or behavior that was broken
   - Be self-contained (no imports beyond stdlib + the analyzer scripts)
   - Print PASS/FAIL with a count of checked items
   - Be runnable from the harness repo root

   Good targeted tests check the *contract* the fix restores. Examples:
   - KH-241 (compact severity): run analyzer with `--compact --severity high`,
     verify finding count matches `--severity high` alone
   - KH-242 (suppression filtering): load output JSON with suppressed findings,
     verify `emc_risk_score` excludes them
   - KH-247 (MLCC package): scan `output_capacitors` in schematic JSONs,
     verify `package` field is present when footprint contains a known SMD size
   - KH-240 (battery ground): scan for regulators on BATT-/BAT- rails,
     verify they now get feedback_divider detection

6. **Write a harness handoff prompt** — a self-contained message the user
   can copy-paste to the harness agent session. Use this template:

````markdown
## Harness verification needed

kicad-happy pushed N commits fixing KH-NNN [, KH-NNN, ...].

**Commits:**
| SHA | Fix | Affected analyzers |
|-----|-----|--------------------|
| `SHA` | KH-NNN: one-line desc | schematic / PCB / EMC / thermal / SPICE |

**What changed (brief):**
- bullet per fix, enough for the harness agent to understand the blast radius

**ISSUES.md / FIXED.md already edited** — review and commit when verification passes.

**Targeted verification tests:**

For each fix, a self-contained test to run against corpus data:

```python
# KH-NNN: description
# Run: python3 -c "..." or save as verify_kh_nnn.py and run
# Expected: PASS with N items checked
[test code]
```

**Broad verification:**
1. Pull kicad-happy
2. Re-run: `python3 run/run_{type}.py --all --jobs 16` for affected types
3. `python3 regression/run_checks.py --type {type}` — expect pass or legitimate re-seed
4. Run the targeted tests above against fresh outputs
5. Consider BUGFIX assertions for: [list specific fixes worth regression-protecting]
6. Commit tracker + assertion changes
````

### Fixing an issue — harness agent

The harness agent owns corpus validation, regression assertions, and git in
this repo. The main-repo agent will have already edited ISSUES.md and
FIXED.md. Work arrives via a handoff prompt from the user.

1. **Pull the fix** from the kicad-happy repo.
2. **Review ISSUES.md / FIXED.md edits** left by the main-repo agent.
3. **Run targeted verification tests** provided in the handoff prompt.
   These are per-fix tests that check specific fields or behaviors against
   real corpus outputs. Run each one and record PASS/FAIL.
4. **Re-run affected analyzer types** on the appropriate corpus cross-section:
   - Use `quick_200` for broad smoke checks.
   - Use targeted repo lists from the issue's blast radius data if available.
5. **Verify assertions pass:**
   - `python3 regression/run_checks.py --type {analyzer_type}`
   - If new fields appeared, run `auto-seed` to report proposed assertions, then add
     the ones that apply by hand (the command writes nothing).
   - If assertion counts changed legitimately, re-seed (Checklist 4).
6. **Add BUGFIX assertion** if warranted (prevents regression of a specific
   fixed behavior):
   - Add entry to `regression/bugfix_registry.json`
   - Preview with `python3 regression/generate_bugfix_assertions.py` (dry-run), then
     write with `python3 regression/generate_bugfix_assertions.py --apply`
7. **Commit** the ISSUES.md/FIXED.md changes (already edited by main-repo agent)
   along with any new/updated assertions and status.md updates.
8. **Update memory files** — update `memory/project_issues_kicad_happy.md` or
   `memory/project_issues_testharness.md` with new open issue count and next
   number.
9. **Write a handoff response** the user can paste back to the main-repo agent:

````markdown
## Harness verification complete

**Targeted test results:**
| Fix | Test | Items checked | Result |
|-----|------|--------------|--------|
| KH-NNN | description | N | PASS/FAIL |

**Broad verification:**
| Analyzer | Cross-section | Assertions | Result |
|----------|--------------|------------|--------|
| schematic | quick_200 | N pass, N fail | PASS/FAIL |

**Re-seeded:** [list any re-seeded assertions, or "none"]
**BUGFIX assertions added:** [list, or "none"]
**New issues found:** [KH-NNN filed, or "none"]
**Committed:** `SHA` — tracker + assertions
````

### Fixing a TH-* issue (harness code)

For test harness infrastructure bugs, the harness agent handles everything:
fix the code, update ISSUES.md/FIXED.md, run unit tests, commit. No
main-repo agent involvement needed.

### Issue severity levels

| Severity | Definition | Action |
|----------|-----------|--------|
| CRITICAL | Cascading failures, major data loss, large portions unusable | Fix immediately |
| HIGH | Significant accuracy impact, many false positives/negatives | Fix before next release |
| MEDIUM | Localized false positives or misclassifications, workarounds exist | Fix when convenient |
| LOW | Cosmetic, minor noise, edge cases affecting few files | Fix opportunistically |

---

## Checklist 6: Testing a single repo end-to-end

Use when adding a new repo to the corpus or deep-diving one repo's results.

**Note on Eagle `.sch` files:** If `discover.py --repo {repo}` finds 0 schematic
files, check whether the repo uses Eagle format. `discover.py` filters legacy `.sch`
files by checking headers for "EESchema" — Eagle XML/binary `.sch` files are excluded
automatically. Adafruit repos are all Eagle format. If the repo is Eagle-only, it is
not suitable for the test corpus.

```bash
REPO=MyNewRepo

# 1. Clone (if new)
python3 checkout.py              # or add URL to repos.md first

# 2. Discover files
python3 discover.py --repo $REPO
# Check output — if 0 files found, verify the repo has KiCad files (not Eagle)

# 3. Run all analyzers (check exit codes after each)
python3 run/run_schematic.py --repo $REPO --jobs 4
# Check: any errors reported? Crashes are potential KH-* bugs.
python3 run/run_pcb.py --repo $REPO --jobs 4
# Check: any errors reported?
python3 run/run_gerbers.py --repo $REPO --jobs 4
# Check: any errors reported?
python3 run/run_spice.py --repo $REPO --jobs 16
# Check: any errors reported?
python3 run/run_emc.py --repo $REPO --jobs 8
# Check: any errors reported?

# 4. Snapshot baselines
python3 regression/snapshot.py --repo $REPO

# 5. Seed assertions
python3 regression/seed.py --repo $REPO
python3 regression/seed_structural.py --repo $REPO

# 6. Run assertions (should be 100% on freshly seeded)
python3 regression/run_checks.py --repo $REPO

# 7. Validate outputs
python3 validate/validate_outputs.py --repo $REPO

# 8. Cross-validate
python3 validate/validate_spice.py --repo $REPO
python3 validate/validate_emc.py --repo $REPO
python3 validate/cross_analyzer.py --repo $REPO

# 9. Promote to reference
python3 regression/promote.py --repo $REPO --apply
```

---

## Checklist 7: Upstream kicad-happy monitoring

Use to stay aware of changes in the kicad-happy repo that affect the test harness.

### 7a. Check what changed

```bash
python3 tools/detect_changes.py --since HEAD~5     # or a specific commit range
```

### 7b. Interpret the output

- **Affected types listed:** These analyzer outputs may have changed
- **Functions changed:** Specific detector or utility functions modified
- **Recommended actions:** Follow them in order

### 7c. Verify constants haven't drifted

```bash
python3 validate/audit_constants.py scan
python3 validate/audit_constants.py corpus
```

If the kicad-happy agent added/changed constants, verify them:
```bash
python3 validate/verify_constants_online.py --limit 10    # spot-check via DigiKey
```

### 7d. Verify the change-impact map is current

```bash
python3 tools/detect_changes.py generate-map
```

Checks whether the hand-maintained file-to-types map in `tools/detect_changes.py` matches
what the import graph says. If divergences are reported, the hand-maintained map may
need updating so that `tools/detect_changes.py` correctly identifies which analyzer types
are affected by future changes.

---

## Checklist 8: Generating negative assertions from findings

Use to improve false-positive prevention after Layer 3 reviews have accumulated.

### 8a. Preview candidates

```bash
python3 regression/seed_negative.py --all --dry-run
```

Review the output — candidates with "explicit" checks are high-quality (they have
machine-verifiable check fields from findings). Candidates with "needs review" are
generated from keyword matching and may need manual validation.

### 8b. Apply (after review)

```bash
python3 regression/seed_negative.py --all --apply
```

This writes `{file}_negative.json` assertion files to `reference/`.

### 8c. Verify they pass

```bash
python3 regression/run_checks.py --type schematic
```

Negative assertions are aspirational — failures indicate the analyzer still has the
false positive (which is the point — tracking known issues).

---

## Checklist 9: SPICE Monte Carlo testing

Use when testing tolerance analysis features or validating MC outputs.

```bash
# Run MC on a specific repo
python3 run/run_spice.py --repo {repo} --jobs 16 \
    --extra-args "--monte-carlo 100 --mc-seed 42"

# Validate MC output structure
python3 -c "
import json, glob
for f in glob.glob('results/outputs/spice/{repo}/*.json'):
    data = json.load(open(f))
    for r in data.get('simulation_results', []):
        ta = r.get('tolerance_analysis')
        if ta:
            print(f'{r[\"subcircuit_type\"]}: {ta[\"n_converged\"]}/{ta[\"n_samples\"]} converged')
"

# IMPORTANT: Restore nominal outputs after MC testing
python3 run/run_spice.py --repo {repo} --jobs 16
```

MC args: `--monte-carlo N` (trials), `--mc-seed S` (reproducibility),
`--mc-distribution uniform|gaussian`.

---

## Checklist 10: Session wrap-up

Do these at the end of every testing session.

### 10a. Run the required test tiers

```bash
KICAD_HAPPY_DIR=<product checkout> .venv/bin/python -m pytest -m "unit or offline_contract"
```

`run_tests.py --unit` runs only the `unit` tier. Both required tiers must pass; review
unexpected skips and xfails. If not, fix before ending.

### 10b. Update documentation

- **status.md** — Add batch entry with what was tested, pass rates, findings
- **ISSUES.md** — File any new issues found, remove any fixed
- **FIXED.md** — Add details for any issues fixed this session
- **TODO-v1.4-roadmap.md** — Mark completed items, add new ideas (local file, not git-tracked)

### 10c. Update RUNBOOK.md

If any new workflow pattern was established during the session, add or update a
checklist in this file. Checklists should stay current with actual practice — don't
let the runbook drift from reality.

### 10d. Update memory files if project state changed

Update the relevant memory files under
`~/.claude/projects/-home-aklofas-Projects-kicad-happy-testharness/memory/`:

- **`project_implementation_status.md`** — if assertion counts, unit test counts, or
  corpus size changed significantly
- **`project_issues_kicad_happy.md`** — if KH-* issues were filed or fixed (update
  open count and next number)
- **`project_issues_testharness.md`** — if TH-* issues were filed or fixed
- **`project_repo_expansion.md`** — if repos were added to or removed from the corpus
- **`project_layer3_status.md`** — if Layer 3 reviews were conducted

### 10e. Log health metrics

```bash
python3 tools/generate_health_report.py --log
```

### 10f. Review uncommitted changes

All changes are uncommitted until the user explicitly requests a commit. List what
changed so the user can review:
```bash
git status
git diff --stat
```

---

## Checklist 11: Constants and equations — hallucination prevention

The kicad-happy analyzers contain 292 hardcoded constants (Vref lookup tables, switching
frequencies, component classification keywords, risk scoring weights) and 86 engineering
equations (radiation formulas, impedance calculations, filter frequencies). These are the
highest-risk areas for hallucinated values — an LLM that adds a wrong Vref silently
produces incorrect voltage calculations for every design using that part.

### 11a. Scan for new or changed constants

Run after ANY change to kicad-happy analyzer scripts:

```bash
python3 validate/audit_constants.py scan --diff
```

This AST-scans every `skills/**/scripts/**` file (the shared walker, TH-066) and reports:
- **New constants** — added since last scan. MUST be verified before merging.
- **Changed constants** — content hash differs. Review what changed and why.
- **Removed constants** — may indicate cleanup or regression. Verify intentional.

A constant that moved file, moved into a split-off helper in the same file, or was
merged with identical copies into a shared table keeps its id and evidence: `scan`
pairs an orphaned entry with the single newcomer that has the same name and literal
content hash (TH-076). A rename or a move whose content also changed needs the
round's map first: `python3 validate/audit_constants.py relocate --map <relocation.json>`
(record shape; `tools/round_record.py` converts the product shape), then `scan`.
Rescan BOTH registries (`audit_constants.py scan`, `audit_equations.py scan`) at every
re-baseline — they went unscanned from round 5 to round 7 once.
A pure line shift changes nothing: inline keyword sets are keyed `<function>:kw<n>` and
non-literal constants hash their AST without positions (TH-065), so a rescan that reports
added/removed entries is reporting real source changes.

If new constants are found:
```bash
python3 validate/audit_constants.py list --unverified    # show all unverified
python3 validate/audit_constants.py show CONST-XXX       # detail view of specific constant
```

### 11b. Verify new constants against authoritative sources

**Every new constant MUST have a verification source.** Acceptable sources:

| Source type | Example | Reliability |
|-------------|---------|-------------|
| Manufacturer datasheet | "TI TPS5430 datasheet SLVS632L, Table 7.5" | Highest |
| Distributor parametric | "DigiKey parametric data for TPS5430" | High |
| Industry standard | "IPC-2221B Table 6-1" | High |
| Textbook | "Ott, EMC Engineering (Wiley 2009) Eq. 6.4" | High |
| Application note | "Murata MLCC app note, Table 3" | Medium |
| Self-evident physics | "Ohm's law: V = IR" | N/A (auto-verified) |
| Engineering heuristic | "Empirical threshold from corpus tuning" | Low — document rationale |

**DO NOT accept:** LLM training data, "common knowledge", values without citation,
round numbers that look plausible but have no source.

To verify a constant:
```bash
python3 validate/audit_constants.py verify CONST-XXX --source "TI datasheet SLVS632L"
python3 validate/audit_constants.py verify CONST-XXX --entry TPS5430 --source "datasheet Table 7.5"
```

### 11c. Automated verification via DigiKey API

For constants with part-number-keyed entries (Vref tables, switching frequencies,
quiescent currents):

```bash
python3 validate/verify_constants_online.py --dry-run    # preview what will be checked
python3 validate/verify_constants_online.py --limit 20   # check 20 entries against DigiKey
python3 validate/verify_constants_online.py --constant _REGULATOR_VREF  # one constant only
```

This queries DigiKey parametric data and compares stored values. Review mismatches
carefully — the MPN prefix may match a different variant than intended.

**Currently verifiable constants (102 entries across 3 tables):**
- `_REGULATOR_VREF` — 65 entries (reference voltages for TI/ST/ADI/Diodes/Maxim parts)
- `known_freqs` — 21 entries (switching frequencies)
- `_iq_estimates_uA` — 16 entries (quiescent currents)

### 11d. Cross-reference constants against the corpus

```bash
python3 validate/audit_constants.py corpus
```

This scans all analyzer outputs to determine which constant entries are actually
exercised by the test corpus. Flags:
- **Unused entries** — entries that never fire across the corpus. May be dead weight
  or may indicate the constant was added for a specific project not in the corpus.
- **Low-hit entries** — entries exercised by <3 repos. Harder to validate empirically.
- **High-hit entries** — entries exercised by 100+ repos. High confidence if verified.

### 11e. Scan for new or changed equations

```bash
python3 validate/audit_equations.py scan --diff
```

Reports new EQ tags, changed function bodies (detected via AST hash), and missing tags.

### 11f. Verify new equations

Each equation needs an `# EQ-NNN:` comment tag in the source with:
1. The formula in symbolic form
2. At least one authoritative source citation

```python
# EQ-042: Ztrack = sqrt(L/C) (microstrip characteristic impedance)
# Source: Pozar "Microwave Engineering" (Wiley, 2012) Eq. 3.197
# Source: IPC-2141A Section 4.2.1
```

To verify:
```bash
python3 validate/audit_equations.py verify EQ-042 --source "Pozar Eq. 3.197"
```

### 11g. Find untagged equations

```bash
python3 validate/audit_equations.py untagged
```

Uses heuristics (presence of `math.sqrt`, `math.pi`, `**2`, `math.log`, etc.) to find
functions with engineering math that lack `# EQ-NNN:` tags. These are risks — the
formula may be correct but without a tag it can't be tracked or verified.

### 11h. Risk assessment

```bash
python3 validate/audit_constants.py list --risk critical   # most dangerous constants
python3 validate/audit_constants.py list --risk high       # second tier
python3 validate/audit_constants.py stats                  # overall risk breakdown
```

Risk scoring combines two axes:
- **Impact** (0.0-1.0) — how bad is it if wrong? Vref values = high, format codes = low.
- **Overfit** (0.0-1.0) — was it added for one project or does it generalize?

A fully verified high-impact constant drops to low risk. An unverified high-impact
constant is critical risk regardless of how many repos exercise it.

### 11i. When to remove vs verify

If a constant cannot be verified from an authoritative source:
- **Remove it** if the analyzer can function without it (use a generic fallback)
- **Flag it** in the registry as `unverified` with a note explaining why
- **Never leave a hallucinated value** — it's better to use a conservative default
  than an incorrect specific value

### 11j. Periodic audit (do monthly or before releases)

```bash
# Full audit pipeline
python3 validate/audit_constants.py scan                   # refresh registry
python3 validate/audit_constants.py corpus                 # refresh corpus hits
python3 validate/audit_constants.py list --unverified      # anything still unverified?
python3 validate/audit_constants.py list --risk critical    # anything critical-risk?
python3 validate/verify_constants_online.py --limit 20     # spot-check against DigiKey
python3 validate/audit_equations.py scan                   # refresh equation registry
python3 validate/audit_equations.py list --unverified      # any unverified equations?
python3 validate/audit_equations.py untagged               # any untagged math?
python3 validate/audit_constants.py render                 # regenerate markdown summary
python3 validate/audit_equations.py render                 # regenerate equation summary
```

---

## Checklist 12: Investigating an assertion failure

Use when `run_checks.py` reports failures. The goal is to determine: is this a real
regression, a stale assertion, or an intentional improvement?

### Decision tree

```
Assertion failed
  │
  ├─ Was the analyzer recently changed?
  │    ├─ YES → Does the new output look correct?
  │    │          ├─ YES → Assertion is stale. Re-seed (Checklist 4).
  │    │          └─ NO  → Real regression. File KH-* issue (Checklist 5).
  │    └─ NO  → Was the test repo recently updated?
  │              ├─ YES → Re-run analyzer, re-seed if output changed.
  │              └─ NO  → Possible intermittent bug. Investigate.
  │
  ├─ Is the failure in a SEED assertion (count-based)?
  │    └─ Check: did the count change slightly (within old tolerance)?
  │         ├─ YES → Tolerance tightened (QW4). Count is correct. Re-seed.
  │         └─ NO  → Significant count change. Investigate root cause.
  │
  ├─ Is the failure in a STRUCT assertion (specific ref)?
  │    └─ Check: does the ref still exist in the output?
  │         ├─ YES but in a different detector → Reclassification. Review.
  │         └─ NO  → Detection dropped. Likely regression. Investigate.
  │
  ├─ Is the failure in an FND assertion (aspirational)?
  │    └─ Aspirational failures are expected. Check if the finding's
  │       underlying issue was fixed — if so, flip aspirational→required.
  │
  └─ Is the failure in a BUGFIX assertion?
       └─ BUGFIX failures are always regressions. The fixed bug has returned.
          File a new KH-* issue referencing the original.
```

### 12a. Quick diagnosis

```bash
# See which assertions failed
python3 regression/run_checks.py --repo {repo} --type {type} 2>&1 | grep "FAIL"

# Check if the output file is valid
python3 -c "import json; json.load(open('results/outputs/{type}/{repo}/{file}.json'))"

# Compare output against baseline
python3 regression/compare.py --repo {repo}
```

### 12b. If re-seeding is the right call

Only re-seed if you've confirmed the new output is correct:

```bash
python3 regression/seed.py --repo {repo} --type {type}
python3 regression/seed_structural.py --repo {repo} --type {type}
python3 regression/run_checks.py --repo {repo} --type {type}   # verify 100%
python3 regression/promote.py --repo {repo} --apply
```

### 12c. If it's a real regression

```bash
# Get the assertion details
python3 regression/run_checks.py --repo {repo} --type {type} --json > /tmp/failures.json
# File an issue (see Checklist 5)
# After fixing, add a BUGFIX assertion to prevent recurrence
```

---

## Checklist 13: Layer 3 — LLM review workflow

Layer 3 uses Claude to review analyzer outputs against source files, discovering
semantic issues that assertions can't catch (wrong detection, missed circuit, incorrect
parameter values).

### 13-pre. Use the structured finding schema (v1.3+)

When creating or editing findings, prefer structured fields over free-text
descriptions. Each finding item in `correct`, `incorrect`, and `missed` arrays should
include:

- `claim_type`: `"correct" | "incorrect" | "missed"` (matches the array name)
- `detector`: the detector's full function name as it appears in `findings[].detector`
  (e.g., `"detect_voltage_dividers"`; a short suffix such as `"voltage_dividers"` is
  mapped to the full name)
- `subject_refs`: list of component references (e.g., `["R15", "R16"]`)
- `expected_relation`: one of the relations `generate_finding_checks.py` implements
  (see 24a)
- `why`: short human-readable explanation (does NOT replace the structured fields)
- `confidence`: 0.0-1.0
- `evidence_source`: typically `"human_review"` for Layer 3 findings

**Legacy findings** have only `description` free-text. `generate_finding_checks.py`
parses those via regex — it works but is fragile (see methodology.md § "Check field
generation is fragile"). Don't mass-migrate legacy findings prophylactically. Only
upgrade a legacy finding when you're already touching it for another reason (editing,
re-reviewing, promoting to assertions).

**Why structured:** explicit fields eliminate regex parsing, enable precise drift
detection, and let future layers (risk-weighted review, counterexample mining) reason
about findings without guessing. The limitation: structured fields don't make a
wrongly-judged finding correct, they just make its downstream representation less
fragile.

### 13a. Generate review packets

```bash
# Random selection (good for broad coverage)
python3 regression/packet.py --strategy random --count 5

# Changed repos (good after analyzer updates)
python3 regression/packet.py --strategy changed --repo {repo} --count 3

# Specific file
python3 regression/packet.py --file results/outputs/schematic/{repo}/{file}.json
```

Review packets are written to `results/review_packets/`. Each pairs the source KiCad
file with the analyzer output summary for side-by-side review.

### 13a-bis. Ensure all output types are current

Before generating review prompts, verify the repo has up-to-date outputs for all
analyzers. The combined prompt is most valuable when all types are present:

```bash
python3 run/run_schematic.py --repo {repo}
python3 run/run_pcb.py --repo {repo}
python3 run/run_gerbers.py --repo {repo}
python3 run/run_spice.py --repo {repo}
python3 run/run_emc.py --repo {repo}
python3 run/run_thermal.py --repo {repo}
```

Thermal analysis requires both schematic and PCB outputs. If thermal output is
missing, the generated prompt includes a run-on-demand command that the subagent
can execute during review.

### 13b. Conduct the review

Use `batch_review.py` with Claude Code subagents. Prompts now include all available
output types per repo: schematic, PCB, gerber, SPICE (when simulations present),
EMC (when findings present), and thermal (when hotspots flagged or via run-on-demand).
Cross-reference instructions cover all pairwise combinations:

```bash
# List unreviewed repos by complexity (shows PCB/GBR availability)
python3 tools/batch_review.py list --count 20

# Generate combined prompts (schematic + PCB + gerber where available)
python3 tools/batch_review.py prompts --count 5

# Check review coverage by analyzer type
python3 tools/batch_review.py status
```

In a Claude Code session, spawn subagents in parallel (5 at a time works well).
Each subagent gets a combined prompt covering all available output types for the repo.
When multiple types are present, the subagent produces a JSON array with one finding
per analyzer type and cross-references between them (component counts, layer counts,
routing completeness).

Each review takes 3-6 minutes. Subagents read source files and analyzer JSON for
each output type, compare detections against reality, and produce structured findings
naming specific components (U1, R3) with analyzer_section paths.

**Tips from batch experience:**
- Skip repos >8K components (subagent may time out)
- Skip hackrf/hackrf forks (many duplicates in corpus)
- Skip repos with only connectors/pads (low signal value)
- The sweet spot is 200-2000 component designs with mixed analog/digital
- Subagent findings are ~4x more thorough than old manual reviews
- Prioritize repos with all 3 output types for cross-referencing value
- Use `--count 5` for prompts — 5 parallel subagents is a good batch size
- Category coverage gaps: check `batch_review.py status` and repo catalog
  to target underrepresented categories (aerospace, wearables, measurement)
- Use `--repo X` to generate a prompt for a specific repo (bypasses unreviewed filter)

**Verify root causes:**

When filing issues from Layer 3 findings, the symptom is usually correct but the root
cause is often wrong. The subagent sees "X is wrong" and infers "the code must not
check X" — but the code may check X using the wrong strings, wrong format, or with
callers that bypass the check. Before writing a root cause:

1. **Trace, don't infer.** Read the actual function and follow the repro input through
   each branch. Identify the exact line that returns the wrong result.
2. **Check what the code matches, not just what it checks.** Code may check the right
   field but match `p-channel` when the data contains `PMOS` (KH-213), or match `Vnn`
   format when the data uses `nnVn` (KH-209).
3. **Check all callers.** A fix may exist in the function but callers may not pass the
   required parameter (KH-212: `component_type` not passed by 2 of 3 call sites).
4. **Check the math, not just the flow.** Code may call the right function but compute
   wrong inputs — e.g., matrix decomposition produces wrong angle (KH-207).
5. **Include actual field values.** Quote the component's lib_id, keywords, value, and
   description from the source file so the root cause can be verified without re-reading
   the schematic.

### 13c. Save findings

Extract the JSON from each subagent result and save. For combined reviews, the
subagent produces a JSON array (one finding per analyzer type) — `save` handles both
single findings and arrays:

```bash
# Single finding (schematic-only review)
python3 tools/batch_review.py save --repo {owner/repo} --file /tmp/finding.json

# Multi-finding array (combined schematic+PCB+gerber review)
# save processes each element, assigning unique FND IDs per type
python3 tools/batch_review.py save --repo {owner/repo} --file /tmp/findings.json

# From stdin (useful for piping subagent output)
echo '...' | python3 tools/batch_review.py save --repo {owner/repo} --file -

# Check coverage
python3 tools/batch_review.py status
```

Track recurring patterns across reviews — when the same issue appears in 3+ repos,
file a KH-* issue (e.g., KH-208 was filed after lib_id classification appeared in
4 repos). Before filing, verify the root cause by tracing the code path for at least
one repro case (see Checklist 5 and the root cause accuracy guidance in 13b above).
Subagent-reported root causes should be treated as hypotheses, not facts.

### 13d. Auto-generate check fields

```bash
python3 regression/generate_finding_checks.py --repo {repo} --dry-run
python3 regression/generate_finding_checks.py --repo {repo} --apply
```

This adds machine-checkable `check` fields to finding items, enabling automated
drift detection and assertion promotion.

### 13e. Promote findings to assertions

```bash
# Promote a specific finding
python3 regression/findings.py promote FND-00000001

# Promote all eligible findings for a repo: preview, then write
python3 regression/findings.py promote-all --repo {repo}
python3 regression/findings.py promote-all --repo {repo} --apply
```

Do not use `regression/promote.py` here: it promotes baselines (re-snapshots and
regenerates SEED assertions), not findings.

Promoted findings become FND-* assertions. Items with `incorrect` tags become
candidates for negative assertions (see Checklist 8).

### 13f. Detect drift

```bash
python3 regression/drift.py --repo {repo}
```

Compares current outputs against finding expectations. Surfaces:
- **Regressions** — something that was correct is now wrong
- **Improvements** — something that was wrong is now correct
- **Possibly fixed** — an `incorrect` item that may have been addressed
- **Unresolvable** — the item's check path no longer exists in the output (a legacy
  `signal_analysis.*` path or a renamed section); regenerate the check, it proves nothing

### 13g. Clean up stale drift

```bash
python3 regression/cleanup_drift.py --dry-run   # preview
python3 regression/cleanup_drift.py --apply
```

Records a `disposition` (`state`, `date`, `by`) on drifted items — possibly-fixed
`incorrect`, now-detected `missed`, regressed `correct` — and keeps them with their
evidence; drift skips dispositioned items afterwards. `refresh_findings.py --apply` does the
same for items whose check now passes. Nothing is deleted.

---

## Checklist 14: Adding a new repo to the corpus

### 14a. Find the repo

Good candidates:
- Real hardware projects (not tutorials or templates)
- Multiple schematic sheets with analog + digital circuits
- Has a PCB layout (not schematic-only)
- KiCad 5-9 (not Eagle, Altium, or other EDA)
- Open source with a permissive license

### 14b. Add to repos.md

Edit `repos.md` directly. The exact format is:
```
- https://github.com/user/repo @ 40char_commit_hash
- https://github.com/user/large-repo @ 40char_commit_hash (shallow)
```

**Format rules:**
- Every entry must have a `@ 40char_hash` commit pin for reproducibility
- Use `(shallow)` suffix for repos >100MB — all repos use `--depth 1` shallow clones
- The URL must be the full GitHub HTTPS URL
- One repo per line, prefixed with `- `

### 14c. Clone and discover

```bash
python3 checkout.py
python3 discover.py --repo {repo}
```

Verify KiCad files were found. If the repo uses Eagle `.sch` files, they'll be
filtered out automatically.

**Eagle disambiguation:** If `discover.py` finds 0 schematic files for a repo that
you know has `.sch` files, the repo likely uses Eagle format (not KiCad). Check the
file header — KiCad legacy `.sch` files start with "EESchema", while Eagle files are
XML or binary. Adafruit repos are all Eagle format. If the repo is Eagle-only, remove
it from `repos.md` — it is not suitable for the test corpus.

### 14d. Run full analysis pipeline

```bash
python3 run/run_schematic.py --repo {repo} --jobs 4
python3 run/run_pcb.py --repo {repo} --jobs 4
python3 run/run_gerbers.py --repo {repo} --jobs 4
python3 run/run_spice.py --repo {repo} --jobs 16
python3 run/run_emc.py --repo {repo} --jobs 8
```

Check for script errors. Any crashes are potential bugs — file as KH-* issues.

### 14e. Validate outputs

```bash
python3 validate/validate_outputs.py --repo {repo}
python3 validate/validate_spice.py --repo {repo}
python3 validate/validate_emc.py --repo {repo}
python3 validate/cross_analyzer.py --repo {repo}
```

### 14f. Snapshot and seed assertions

```bash
python3 regression/snapshot.py --repo {repo}
python3 regression/seed.py --repo {repo}
python3 regression/seed_structural.py --repo {repo}
python3 regression/run_checks.py --repo {repo}    # should be 100%
```

### 14g. Promote to reference

```bash
python3 regression/promote.py --repo {repo} --apply
```

### 14h. Update tracking

- Rebuild the repo catalog: `python3 tools/generate_catalog.py`
- Update corpus count in status.md
- Update `memory/project_repo_expansion.md` with the new repo count

---

## Checklist 15: Adding a new analyzer type

Use when a new analyzer is added to kicad-happy and needs test harness integration.
This is a multi-step process that touches many files. `analyze_thermal.py` was
integrated using this checklist (2026-04-09) — see `run/run_thermal.py` as a
reference implementation for a multi-input analyzer (requires both sch + pcb).

### 15a. Create the batch runner

Create `run/run_{type}.py` following the pattern in `run/run_emc.py`:
- Parse `--repo`, `--jobs` arguments
- Find inputs (usually from another analyzer's outputs)
- Run the analyzer subprocess per file
- Collect aggregate stats and write `_aggregate.json`
- Include timing instrumentation (per-file elapsed, `_timing.json`)

**Note:** Some analyzers require multiple input types. For example,
`analyze_thermal.py` requires both `--schematic` and `--pcb`. The batch runner
must find matching pairs of outputs (use stem matching like `run_emc.py`'s
`find_pcb_output()`), not just iterate one type.

### 15b. Register the type

In `utils.py`, add to `ANALYZER_TYPES`:
```python
ANALYZER_TYPES = ["schematic", "pcb", "gerber", "spice", "emc", "datasheets", "{type}"]
```

### 15c. Add output validation

In `utils.py`, add expected keys to `EXPECTED_KEYS`:
```python
EXPECTED_KEYS = {
    ...
    "{type}": {"findings", "summary"},  # adjust for actual output structure
}
```

### 15d. Create assertion generators

Add `generate_{type}_assertions()` in `regression/seed.py`:
- Count-based assertions for top-level statistics
- Detection-specific assertions for key output sections

Add structural assertions in `regression/seed_structural.py` if the output has
per-component or per-detection data.

### 15e. Add to run_checks.py

The `--type` choices in `regression/run_checks.py` come from `ANALYZER_TYPES`, so
this should work automatically after step 15b.

### 15f. Create a cross-validator (if applicable)

If the new analyzer consumes data from other analyzers, add cross-validation:
- In `validate/cross_analyzer.py`: add a `cross_validate_{type}()` function and
  update `find_paired_outputs()` to locate the new output type's files
- Or create `validate/validate_{type}.py` following the pattern in `validate_emc.py`

### 15g. Add to schema inventory

In `validate/validate_schema.py`, add the new type's sections to the scan functions
so schema drift detection covers the new output format.

### 15h. Add to coverage detector map

Update the `DETECTORS` list in `tools/coverage_detector_map.py` to include any new
detectors introduced by this analyzer type, so they appear in coverage reports.

### 15i. Run full corpus and seed

```bash
python3 run/run_{type}.py --all --jobs 16
python3 regression/seed.py --all --type {type}
python3 regression/seed_structural.py --all --type {type}
python3 regression/run_checks.py --type {type}
```

### 15j. Write unit tests

Create `tests/test_{type}.py` with at minimum:
- Seed assertion generation from synthetic data
- Structural assertion generation
- Cross-validation function tests (if applicable)

Target: 20+ tests per analyzer type.

### 15k. Create sidecar documentation

Create `{type}.md` sidecar documentation explaining:
- What the analyzer does and how it works
- Input requirements (which other analyzer outputs it reads)
- Output format (JSON structure, key fields)
- Known limitations and edge cases

### 15l. Update documentation

- `CLAUDE.md` — add to directory structure, running commands, regression section
- `README.md` — add to analyzers table, directory structure, validation commands
- `RUNBOOK.md` — mention in relevant checklists
- `status.md` — add corpus summary section for the new type

### 15m. Audit constants and equations

```bash
python3 validate/audit_constants.py scan     # picks up new constants automatically
python3 validate/audit_equations.py scan     # picks up new EQ tags automatically
```

Verify all new constants and equations per Checklist 11.

---

## Checklist 16: Preparing for a kicad-happy release

Full validation sequence before tagging a release. This is the most comprehensive
check — it covers everything.

### 16a. Pre-flight checks

```bash
# Required test tiers (must be 100%): unit + offline_contract, see pytest.ini.
# `run_tests.py --unit` would run only the unit tier. The local pre-push hook
# (.git/hooks/pre-push, untracked) requires KICAD_HAPPY_DIR exported.
KICAD_HAPPY_DIR=<product checkout> .venv/bin/python -m pytest -m "unit or offline_contract"

# Check for open issues
cat ISSUES.md   # should show "No open issues"

# Check upstream changes since last release
python3 tools/detect_changes.py --since {last_release_tag}
```

### 16b. Full corpus analyzer run

Run ALL analyzer types on the full corpus:

```bash
python3 run/run_schematic.py --all --jobs 16
python3 run/run_pcb.py --all --jobs 16
python3 run/run_gerbers.py --all --jobs 16
python3 run/run_spice.py --all --jobs 16
python3 run/run_emc.py --all --jobs 8
```

Check all exit 0. Note any error counts.

```bash
python3 run/run_thermal.py --all --jobs 8            # thermal (needs sch+pcb)
```

### 16c. Full assertion suite

```bash
python3 regression/run_checks.py --type schematic
python3 regression/run_checks.py --type pcb
python3 regression/run_checks.py --type gerber
python3 regression/run_checks.py --type spice
python3 regression/run_checks.py --type emc
```

Record pass/fail counts. Compare against status.md baselines. Any NEW failures
must be investigated before release.

#### Era-baseline check

Default-mode `run_checks.py` keeps only assertions whose `schema_era` equals
`CURRENT_SCHEMA_ERA` (or that carry no era); `--era all` includes every era. Assertions
stamped with the current era run in both modes. To distinguish era-suppression from a
real regression:

```bash
# Full population — compare against the recorded baseline.
python3 regression/run_checks.py --era all

# Default mode — lower by the non-current-era population. PASS rate on the
# remainder must still be 100%.
python3 regression/run_checks.py
```

The difference between the two totals is the number of assertions stamped with a
non-current era. Reproduce it with (update the era literal at the next era bump):

```bash
python3 - <<'EOF'
import json, os
from pathlib import Path
total = 0
for dirpath, _, files in os.walk('reference'):
    if '/assertions/' not in dirpath:
        continue
    for f in files:
        if not f.endswith('.json'):
            continue
        try:
            d = json.load(open(os.path.join(dirpath, f)))
        except Exception:
            continue
        for a in d.get('assertions', []):
            era = a.get('schema_era')
            if isinstance(era, dict):
                era = era.get('era')
            if era not in (None, 'v3.0'):
                total += 1
print(f"Non-current-era assertions: {total:,}")
EOF
```

A drop in default-mode PASS rate is a real regression unrelated to era
filtering and must be investigated. A difference in TOTAL count that matches the
non-current-era number is expected era-suppression.

### 16d. Cross-validation

```bash
python3 validate/validate_spice.py --summary
python3 validate/validate_emc.py --summary
python3 validate/cross_analyzer.py --summary
```

Agreement rates should match or exceed status.md baselines.

### 16e. Assertion check through the entry point

```bash
python3 harness.py validate
```

This runs only `regression/run_checks.py` against existing outputs (with a 300 s cap,
reported as a failure when hit). It does not run the tests, output validation, schema
checks or cross-validation; those are separate steps in this checklist. Use
`python3 harness.py validate --cross-section smoke` for a smaller assertion check.

### 16f. Constants and equations audit

```bash
python3 validate/audit_constants.py scan --diff
python3 validate/audit_constants.py list --unverified
python3 validate/audit_constants.py list --risk critical
python3 validate/audit_equations.py scan --diff
python3 validate/audit_equations.py list --unverified
```

No critical-risk unverified constants. No untagged equations in changed files.

### 16g. Schema inventory refresh

```bash
python3 validate/validate_schema.py scan      # WRITES reference/schema_inventory.json
python3 validate/validate_schema.py diff      # must print NO SCHEMA CHANGES afterwards
```

`auto-seed` only REPORTS new fields (it does not refresh the inventory) — the
2026-09-01 and 2026-10-05 regens re-listed the same ~90 "new" fields until
`scan` was run.

Refresh the schema inventory to capture any new output fields introduced since
the last release. Review for unexpected field additions or removals.

### 16h. Verify bugfix coverage

```bash
python3 regression/audit_bugfix_coverage.py
```

Ensure all closed KH-* issues have corresponding BUGFIX-* assertions in the
regression suite. Any gaps mean a fixed bug could silently return.

### 16i. Quality assurance

```bash
python3 validate/mutation_test.py --repo {high-complexity-repo} --type schematic --mutations 100
python3 validate/cross_analyzer.py --summary
python3 tools/coverage_detector_map.py --uncovered-only
python3 regression/check_staleness.py --type schematic
```

Mutation catch rate >95%. No detectors with hits but zero assertions.

**v1.1 tool smoke tests** — verify standalone tools don't crash on corpus data:

```bash
# Outputs live at results/outputs/<type>/<owner>/<repo>/<file>.json.

# What-if smoke test (20 files, change a resistor, verify no crashes)
python3 -c "
import subprocess, glob, json, sys
files = [f for f in sorted(glob.glob('results/outputs/schematic/*/*/*.json'))
         if not f.endswith('/capability_mode.json')][:20]
assert files, 'No schematic outputs selected'
errors = checked = 0
for f in files:
    data = json.load(open(f))
    r = next((c['reference'] for c in data.get('components', [])
              if c.get('reference', '').startswith('R')
              and isinstance(c.get('parsed_value'), (int, float, dict))), None)
    if r:
        result = subprocess.run([sys.executable,
            '$KICAD_HAPPY_DIR/skills/kicad/scripts/what_if.py', f, f'{r}=4.7k'],
            capture_output=True, text=True, timeout=10)
        checked += 1
        if result.returncode != 0 and 'cannot parse' not in result.stderr:
            errors += 1
print(f'What-if smoke: {checked} checked, {errors} errors')
assert checked > 0, 'No inputs exercised'
assert errors == 0, 'Smoke failures'
"

# Diff smoke test (20 files, self-diff, verify no crashes)
python3 -c "
import subprocess, glob, sys
files = [f for f in sorted(glob.glob('results/outputs/schematic/*/*/*.json'))
         if not f.endswith('/capability_mode.json')][:20]
assert files, 'No schematic outputs selected'
errors = checked = 0
for f in files:
    result = subprocess.run([sys.executable,
        '$KICAD_HAPPY_DIR/skills/kicad/scripts/diff_analysis.py', f, f],
        capture_output=True, text=True, timeout=10)
    checked += 1
    if result.returncode not in (0, 1):
        errors += 1
print(f'Diff smoke: {checked} checked, {errors} errors')
assert checked > 0, 'No inputs exercised'
assert errors == 0, 'Smoke failures'
"
```

### 16j. Health report

```bash
python3 tools/generate_health_report.py --log
```

No assertion count drops. Record the metrics for release notes.

### 16k. Layer 1 regression gate on candidate tag commit (HARD REQUIREMENT)

**Non-negotiable: run the v1.4 Layer 1 gate against the exact commit you
intend to tag.** Contract suite + targeted spot-checks are NOT a substitute.

**Cautionary tale:** v1.4.0-rc.1 was first declared "tag-ready" on `693b664`
based on 462/462 contract tests + 5 single-fixture spot-checks of the
polish-pass commits. A fresh quick_200 gate exposed 1,742 disappeared
findings + 558 FAIL + 530 NewUnknown introduced by a single VD-DET dedup in
`8c36212`. The dedup's blast radius (via the `detect_rc_filters`
exclusion-set cascade) was invisible to every test that wasn't a Layer 1
gate run. Final tag landed on `f561e47` (revert commit) only after a fresh
full-corpus CLEAN. Worked example in v1.4 shared log entries 98-102.
**Mirrors the main-repo CLAUDE.md "Pre-tag validation gate (hard
requirement)" Release Checklist section.**

Procedure: **run Checklist 26** against the candidate tag SHA. Stage
quick_200 first (~8 min, bails out cheaply on regression); on a pass
proceed to full-corpus (~30-45 min). The verdict is the rollup's
`gate_pass.pass` (its `criterion` field names the rule applied). It ANDs findings
`strict_clean` and `strict_field_clean` (structural round) or the budgeted verdict
(output-changing / relock round, 26i), with `census_ok`, `skips_ok`,
`candidate_failures == 0`, `worker_exceptions == 0` and `compared_units > 0`. The
three findings counts alone are not the verdict. Apply 26i's round-kind criteria
to the exact candidate commit. The full-corpus rollup at
`results/<label>_gate/rollup_<label>_full.json` is the artifact consumed by
step 16l VALIDATION.md generation.

If non-CLEAN: **do NOT tag.** Bisect against the prior CLEAN gate result
to identify the regression-introducing commit.

### 16l. Update documentation

- `status.md` — add release entry with all metrics
- `ISSUES.md` — verify all known bugs are filed (check aspirational FND failures)
- `FIXED.md` — all issues fixed this cycle are documented

```bash
# Regenerate VALIDATION.md for the kicad-happy repo
python3 tools/generate_catalog.py                    # refresh catalog first
python3 regression/run_checks.py --json > /tmp/run_checks_release.json  # measured pass rate
python3 tools/generate_validation_md.py \
  --check-results /tmp/run_checks_release.json \
  --gate-rollup results/{label}_gate/rollup_{label}_full.json \
  --gate-label 'the vX.Y.Z batch gate (`<base>` → `<tip>`, harness `results/{label}_gate/adjudication_{label}.md`)' \
  --gate-verdict 'CLEAN under the batch budget — <one-line summary from the adjudication record>' \
  --output $KICAD_HAPPY_DIR/VALIDATION.md
```

`--check-results` makes the measured `run_checks --json` total AND the
per-prefix breakdown authoritative (the catalog's per-repo sums are only the
fallback when the flag is absent). `--gate-rollup` injects a release-agnostic
`### Layer 1 regression gate (pre-tag requirement)` section; `--gate-label`
names the run and `--gate-verdict` is REQUIRED whenever the rollup is not
strict-clean (a budgeted gate's verdict lives in its adjudication record — the
generator refuses to print a bare FAIL for an adjudicated-CLEAN budgeted gate).
Output-file counts exclude the `capability_mode.json` sidecars. No manual
post-processing of the generated file should ever be needed; if it is, fix the
generator (tests: `tests/test_generate_validation_md.py`).

Review the generated file — check assertion counts, issue ranges, and detector
coverage look correct. Commit in kicad-happy (do NOT push — user manages that).

### 16m. Tag the release

Record alongside the tag:
- kicad-happy commit hash
- Assertion counts by type
- Pass rates for each analyzer
- Corpus size
- Unit test count
- Cross-validation agreement rates

### 16-v1.3. v1.3 correctness exit criteria (once v1.3 ships)

In addition to the standard exit criteria above, v1.3 releases must verify:

- [ ] **Parser verification**: 100% exact match on component references, 99.9%+ on values, across full corpus
- [ ] **Synthetic fixture suite**: 5 detector families × 4 buckets each, all positive cases detect correctly, all negative cases produce zero false detections
- [ ] **Metamorphic tests**: all invariance and covariance cases pass on the synthetic suite
- [ ] **Gold-standard tier**: 10+ curated cases, 100% pass rate against current analyzer
- [ ] **Bug cemetery**: 10+ minimal reproducer fixtures in `tests/fixtures/regressions/`
- [ ] **Structured findings schema**: migration helper run, new findings use structured form
- [ ] **Evidence provenance**: field present on findings, assertions, and bugfix registry entries
- [ ] **Property invariants**: 5 universal rules in place, 100% pass on full corpus
- [ ] **SPICE coverage metrics**: per-detector-class coverage reported (what % of dividers simulated)
- [ ] **Automated A/B framework**: runs `quick_200` in <5 min
- [ ] **Zero regressions** in hobbyist corpus pass rate

Remember: none of these individually prove analyzer correctness. They are specific
slices of independent evidence. See methodology.md § "Toward correctness" for the
framework and § "Weaknesses and limitations" for what v1.3 still does not cover.

---

## Checklist 17: Executing a test plan from the kicad-happy agent

The kicad-happy agent writes test plans as `TODO-{feature}-test-plan.md` files in the
testharness root. These are temporary files — execute the plan, report results, then
delete the file.

### 17a. Read and understand the test plan

```bash
cat TODO-{feature}-test-plan.md
```

Before executing, understand:
- What feature is being tested (source files, what changed)
- How many phases the plan has
- What pass criteria each phase defines
- Whether any phases require specific repos, API credentials, or tools (e.g., ngspice)
- If the plan reports a suite count (e.g., "646 passed"), reproduce it AND run the
  full `tests/` tree — behavior locks live outside `tests/contract/` too (root
  B-series files, `tests/datasheets/` shape-locks). Running only the contract
  directory can miss behavior locks elsewhere in `tests/`.

### 17b. Check prerequisites

- Does the feature script exist? (`ls $KICAD_HAPPY_DIR/skills/*/scripts/{script}.py`)
- Are required analyzer outputs present? (check `results/outputs/`)
- If the plan mentions `--extra-args` or similar passthrough, does `run_spice.py` support it?
  If not, add it (or invoke the script directly).
- Select test repos: pick repos with good subcircuit diversity and matching output types.
  Check `results/outputs/{type}/` for repos with actual data.

### 17c. Create task list

Create tasks for each phase. This helps track progress and gives the user visibility:

```
Phase 1: Nominal regression
Phase 2: {feature-specific test}
Phase 3: ...
```

### 17d. Execute phases in order

For each phase:
1. Mark the task as `in_progress`
2. Run the commands from the test plan
3. Check pass criteria — all assertions in the plan must pass
4. If a phase fails, investigate before moving on:
   - Is it a bug in the new feature? Note it for the report.
   - Is it a test plan error (wrong assumption, bad test data)? Adapt and continue.
   - Is it a pre-existing issue? Note it separately.
5. Mark the task as `completed` with a short result summary

### 17e. Restore outputs if test modified them

Some test plans (e.g., Monte Carlo) overwrite standard outputs with test-specific data.
After testing, restore nominal outputs:

```bash
python3 run/run_spice.py --repo {repo} --jobs 16    # restore non-MC outputs
```

Clean up any temp files created during testing:
```bash
rm -rf /tmp/{test_dirs}
```

### 17f. File issues for any bugs found

Check ISSUES.md for the next available number, then:

- **KH-*** for bugs in kicad-happy analyzer code (the feature being tested)
- **TH-*** for bugs in test harness infrastructure

Each issue must include: file, symptom, impact, reproduction steps, discovered date.
See Checklist 5 for the full issue management protocol.

If the kicad-happy agent fixes a bug you found, and you verify the fix in a later test
plan, move it from ISSUES.md to FIXED.md in the same session.

### 17g. Write a detailed summary for the kicad-happy agent

After all phases complete, the user will ask you to write a detailed summary for the
kicad-happy agent. This is a critical deliverable — the other agent uses it to fix
bugs, understand test coverage, and decide whether to merge. Write it as a standalone
document that makes sense without conversation context.

**Required sections:**

1. **Header** — feature name, test date, source files tested
2. **Overall verdict** — "All N phases passed" or "N-1 passed, 1 failed"
3. **Per-phase results table** — phase name, PASS/FAIL/SKIPPED, key metrics (numbers,
   percentages, counts). Be specific — "100% catch rate" not "tests passed"
4. **Per-phase detail** — for each phase, a subsection with:
   - What was tested (setup, inputs, expected behavior)
   - Actual results (exact values, not summaries)
   - Why it passed or failed
5. **Bugs found** (if any) — for each bug:
   - File path and line number
   - Root cause explanation (WHY it breaks, not just WHAT breaks)
   - Severity and impact (what % of corpus is affected)
   - Exact error message or traceback
   - Specific repos/files that trigger it
   - Suggested fix with code example
   - How many corpus files would be affected by the fix
6. **Observations** that aren't bugs — edge cases, accuracy notes, performance data,
   things that could be improved but aren't broken
7. **Conclusion** — one paragraph confirming feature readiness or listing blockers

**Quality bar:** The summary should be detailed enough that the kicad-happy agent can
fix any bugs without needing to reproduce the test themselves. If you found a crash,
include the full traceback. If a value was wrong, include expected vs actual. If a
pattern affects many files, include the corpus-wide count.

### 17h. Write test results file

Write a detailed `TEST-{feature}-{date}.md` file with:

1. **Header** — feature name, test date, kicad-happy commit, verdict
2. **Features tested** — bullet list of what was covered
3. **Phase results table** — phase, what, PASS/FAIL/SKIP, key metrics
4. **Phase details** — per-phase subsections with exact values, not summaries
5. **Bugs found** — full details per Checklist 17g format, or "None"
6. **Observations** — non-bug notes (edge cases, coverage gaps, performance)

The filename mirrors the test plan: replace `TODO-` with `TEST-`. For example,
`TODO-v1.2-engine-features-test-plan.md` becomes `TEST-v1.2-engine-features-test-plan.md`.

Test result files are **committed to git** — they serve as permanent records of
what was tested and what was found. Unlike test plan files (TODO-*), they persist.

### 17i. Delete the test plan file

Test plan files are temporary. Delete after execution:

```bash
rm TODO-{feature}-test-plan.md
```

### 17j. Update documentation if needed

If the test plan required harness changes (e.g., adding `--extra-args` to a runner):
- Update CLAUDE.md directory structure and running commands
- Update RUNBOOK.md if a new operational pattern was established
- Update status.md with the test session results
- Update ISSUES.md / FIXED.md as appropriate

### 17k. Update memory files

If the session changed project state (assertion counts, issue tracker numbers,
implementation status), update the relevant memory files under
`~/.claude/projects/-home-aklofas-Projects-kicad-happy-testharness/memory/`:

- **`project_implementation_status.md`** — assertion counts, unit test counts, corpus size
- **`project_issues_kicad_happy.md`** — open KH-* count and next number
- **`project_issues_testharness.md`** — open TH-* count and next number
- **`project_layer3_status.md`** — if Layer 3 reviews were part of the test plan

---

## Checklist 18: Datasheet workflow

The datasheet pipeline has three phases with different automation levels. Use this
checklist when downloading, extracting, or validating datasheets for the test corpus.

### 18a. Check prerequisites

Ensure DigiKey API credentials are set:
```bash
echo $DIGIKEY_CLIENT_ID       # must be non-empty
echo $DIGIKEY_CLIENT_SECRET   # must be non-empty
```

If not set, obtain credentials from the DigiKey API portal and export them in your
shell profile. Datasheet downloading will fail without valid credentials.

### 18b. Download datasheets

```bash
python3 run/run_datasheets.py --repo {repo} --download-only
```

This uses the DigiKey API to download PDFs for all ICs found in schematic outputs.
PDFs, the sync's `manifest.json`/`index.json` and the `extracted/` cache live in the
harness-owned `results/datasheets/{owner}/{repo}/` (git-ignored), never in the clone: the
sync reads and renames entries named by a manifest in its output directory, and a clone's
committed `datasheets/manifest.json` is untrusted. Downloads made before 2026-10-25 under
`repos/{repo}/datasheets/` are no longer read. The downloader is idempotent — re-running
skips already-downloaded files.

For bulk downloading across multiple repos:
```bash
python3 run/run_datasheets.py --all --jobs 4 --download-only
```

### 18c. Extraction (interactive only)

Structured data extraction from PDFs is done by Claude reading PDF pages during a
kicad skill session. This is NOT automated in batch because it requires LLM inference
(a Claude Code session, not API calls).

When the kicad skill reviews a project, it reads datasheets and caches extractions in
`datasheets/extracted/`; for a corpus repo, point the session at
`results/datasheets/{owner}/{repo}/` so 18d finds them in `extracted/` there. Extraction coverage grows incrementally over time as projects
are reviewed in Claude Code sessions.

**Do not attempt to automate this step** — it requires interactive Claude sessions.

### 18d. Validate extractions

```bash
python3 run/run_datasheets.py --repo {repo} --validate-only
```

This scores existing extractions for completeness and checks for staleness. Reports
are written to `results/outputs/datasheets/`. Review for:
- Low extraction scores (incomplete data)
- Stale extractions (datasheet PDF updated since extraction)
- Missing fields (required data not captured)

### 18e. Check MPN coverage

```bash
python3 validate/extract_mpns.py --repo {repo}
```

Reports which manufacturer part numbers were found in schematic outputs and whether
datasheets exist for them. Low coverage indicates more downloading is needed.

### 18f. Validate MPNs

```bash
python3 validate/validate_mpns.py --limit 50
```

Validates extracted MPNs against distributor APIs (DigiKey, Mouser) to confirm they
are real parts with correct manufacturer attribution. Use `--limit` to control API
call volume.

---

## Checklist 19: Testing a new domain-specific detector

Use when a new signal detector (e.g., `adc_signal_conditioning`) is added to
kicad-happy's `signal_detectors.py`. The harness auto-discovers new detectors
from outputs — no code changes needed for basic seeding. But field-level quality
assertions require a spec entry.

### 19a. Run full schematic batch

```bash
python3 run/run_schematic.py --all --jobs 16
```

Verify 0 crashes. Check the Detector Summary at the end — the new detector should
appear with corpus hit counts.

### 19b. Check field distributions

```bash
python3 validate/detector_dashboard.py --detector {name}
```

Review field presence %, enum value distributions, and numeric ranges. Flag any
unexpected values or low-presence required fields.

### 19c. Verify auto-seeding works

```bash
python3 regression/seed.py --all --type schematic --dry-run | grep {name}
```

Should show `min_count` assertions being generated for the new detector.

### 19d. Add field spec (if the detector has structured fields)

Edit `regression/seed.py` — add an entry to `_DETECTOR_FIELD_SPECS`:

```python
_DETECTOR_FIELD_SPECS["{name}"] = {
    "required_fields": ["ref", "type"],
    "enum_fields": {"type": ["value1", "value2"]},
}
```

### 19e. Re-seed with field-level quality assertions

```bash
python3 regression/seed.py --all --type schematic
python3 regression/run_checks.py --type schematic   # verify 100%
```

### 19f. Update schema inventory

```bash
python3 validate/validate_schema.py scan
```

### 19g. Run EMC batch (if detector output affects EMC)

```bash
python3 run/run_emc.py --all --jobs 16
python3 regression/run_checks.py --type emc
```

---

## Checklist 20: Corpus expansion

Use when expanding the corpus by searching for new KiCad repos on GitHub and adding
them in bulk. This automates the Checklist 14 pipeline at scale.

### 20a. Search for candidates

Run the discovery script. For GitHub only (default):

```bash
python3 tools/search_repos.py --all
```

For all platforms (GitHub + GitLab + Codeberg):

```bash
python3 tools/search_repos.py --source all
```

Or individual platforms:

```bash
python3 tools/search_repos.py --source gitlab
python3 tools/search_repos.py --source codeberg
```

GitHub uses code search (size-sharded `extension:kicad_sch`), topic search
(`topic:kicad fork:false`), and keyword search. GitLab and Codeberg use their
public REST APIs. All strategies deduplicate against repos.md automatically.
Writes `results/candidates.json`.

**Estimated time:** GitHub ~10 minutes (rate-limited at 30 req/min), GitLab ~2 min,
Codeberg ~30 seconds. Bitbucket requires auth (not supported).

Review `candidates.json`: check total count, category distribution, and spot-check
a few entries for quality.

### 20b. Validate candidates

Clone each candidate into a temp directory, check for KiCad files, count
components, score quality, then delete the clone. This filters out tools,
libraries, trivial repos, and repos without actual KiCad files.

```bash
python3 tools/validate_candidates.py --jobs 8
python3 tools/validate_candidates.py --jobs 8 --min-components 10   # stricter
python3 tools/validate_candidates.py --jobs 8 --min-score 30        # quality filter
```

This writes `results/validated.json` with only repos that pass. Expect
~20-40% pass rate depending on the source (code-confirmed repos pass at
higher rates than topic/keyword repos).

**Estimated time:** ~3 seconds per repo. 11,000 candidates at --jobs 8 ~ 1 hour.

Use `--resume` to continue after interruption. Use `--limit 100` to test
a sample first and check the pass rate before committing to the full run.

### 20c. Add repos in batches

```bash
python3 tools/add_repos.py --input results/validated.json --batch-size 50
python3 tools/add_repos.py --input results/validated.json --batch-size 50 --skip-spice --skip-emc
```

This runs the full Checklist 14 pipeline for each candidate:
1. Get HEAD hash via `git ls-remote`
2. Append to repos.md under the auto-assigned category
3. Clone via checkout.py
4. Discover files via discover.py
5. Run schematic + PCB + gerber analyzers
6. Snapshot baselines to reference/
7. Seed SEED-* and STRUCT-* assertions
8. Run checks (confirm 100%)

Repos with 0 KiCad files are automatically purged (removed from repos.md, clone
deleted). Progress is saved every `--batch-size` repos.

**Estimated time:** ~30 seconds per repo for clone + analyze + seed.
50-repo batch ~ 25 minutes. Full 1,500 repos ~ 12 hours.

### 20d. Resume after interruption

If the script is interrupted, resume with:

```bash
python3 tools/add_repos.py --resume
```

Progress is tracked in `results/add_repos_progress.json`. Already-completed and
purged repos are skipped on resume.

### 20e. Run deferred analyzers

If SPICE and EMC were skipped during bulk import (`--skip-spice --skip-emc`):

```bash
python3 run/run_spice.py --all --jobs 16
python3 run/run_emc.py --all --jobs 8
python3 regression/seed.py --all
python3 regression/seed_structural.py --all
python3 regression/run_checks.py
```

### 20f. Verify corpus integrity

```bash
python3 regression/run_checks.py          # All assertions
python3 validate/cross_analyzer.py --summary
python3 validate/validate_outputs.py
```

Confirm 100% pass rate on assertions. Investigate any failures per Checklist 12.

### 20g. Update tracking

```bash
python3 tools/generate_catalog.py               # Regenerate catalog
python3 tools/generate_health_report.py --log   # Health report + trend
```

Update corpus count in `status.md`. Record the expansion as a new batch entry.

### 20h. Commit

The `reference/` directory will have large diffs (new baselines and assertions
for every new repo). This is expected.

---

## Checklist 21: Parser verification (v1.3+)

Use when verifying that the analyzer's extraction matches the raw KiCad source files
exactly. This is a correctness check on extraction only — it does NOT verify
interpretation (detector semantics). See methodology.md § "Toward correctness" for
scope.

### 21a. Run the verifier on a cross-section

```bash
python3 validate/verify_parser.py --cross-section smoke
python3 validate/verify_parser.py --cross-section quick_200 --jobs 16
```

The verifier covers schematics only (it has no `--type` option). It parses each
`.kicad_sch` with an independent S-expression reader (sharing
no analyzer code) and compares extracted facts against the analyzer output. Scope for
schematic:

- Component reference set (exact match required)
- Component count (exact match required)
- Value properties (exact or normalized)
- Net name set (exact after normalization)
- Power symbol count
- Hierarchical label count
- No-connect marker count

Each field is reported as one of: `verified_exact`, `verified_with_normalization`,
`not_verifiable_yet`, or `mismatch`.

### 21b. Investigate mismatches

For each mismatch, classify:

- **Missing item** (analyzer output is missing a component/net in the source) → analyzer bug
- **Extra item** (analyzer output has something not in the source) → analyzer bug
- **Wrong property value** → analyzer bug
- **Wrong normalization** → verifier normalization rule needs expansion
- **Unsupported format** → file the file for later; don't count it as a failure

File each real mismatch class as a KH-* issue with the affected file, field, and exact
diff.

### 21c. Run full corpus verification

Only after single-repo and cross-section runs are clean:

```bash
python3 validate/verify_parser.py --all --jobs 16
```

Expected: 100% exact match on component references, 99.9%+ on values. Report to
`reports/parser_verification/latest.md`.

### 21d. When to re-run

- After any `kicad_utils.py` or `sexp_parser.py` change
- As part of Checklist 1 (code change validation) when schematic or PCB code changed
- As part of Checklist 3 (full corpus health check)
- Before any v1.3+ release (Checklist 16)

**Limitation:** parser verification catches extraction bugs only. If the parser
correctly extracts R15 but a downstream detector misclassifies it, parser verification
passes.

---

## Checklist 22: Synthetic detector fixtures (v1.3+)

Use when adding, validating, or debugging the synthetic detector cases. Each case is a
schematic built in code with its correct answer known by construction — the cases test
detector semantics on deterministic ground truth.

### 22a. Layout

Synthetic cases are Python tests in `tests/test_synthetic.py`; metamorphic variants are
in `tests/test_metamorphic.py`. They use `tests/fixtures/_build_sch.py` to construct
schematics in temporary directories and assert on the analyzer's JSON directly (the
`findings` entries for the detector under test). There is no fixture-file tree and no
`expected.json`. Test names group by family: `test_vd_*` (voltage dividers), `test_rc_*`
(RC filters), `test_reg_*`, `test_crystal_*`, `test_protection_*`; negative cases carry
`negative` in the name.

### 22b. Run the synthetic test suite

```bash
.venv/bin/python -m pytest tests/test_synthetic.py                 # all cases
.venv/bin/python -m pytest tests/test_synthetic.py -k vd_          # one family
.venv/bin/python -m pytest tests/test_synthetic.py -k negative     # negative cases only
```

When a case fails, classify it: false positive (fires on a negative case), false
negative (misses a positive case), wrong label, or wrong computed value.

### 22c. Add a new case

Add a `test_*` function beside the relevant family in `tests/test_synthetic.py`. Build
its schematic with `Schematic`, call `run_analyzer`, and assert the expected detector
findings and numeric fields. Follow `test_vd_equal_divider` for a positive example and
`test_vd_negative_pullup` for a negative example. Run the selected test:

```bash
.venv/bin/python -m pytest tests/test_synthetic.py -k test_vd_equal_divider
```

### 22d. Metamorphic variants

Variants are built with the same `_build_sch.py` helpers:

- **Invariance** (output should be identical): reorder symbols, rename neutral labels, add floating component
- **Covariance** (output should change predictably): change R value, change regulator suffix, delete filter leg

Add variants and their explicit comparisons in `tests/test_metamorphic.py`. Run
`.venv/bin/python -m pytest tests/test_metamorphic.py`.

### 22e. When to re-run

- After any detector change in kicad-happy signal-detection code
- After any kicad-happy schematic parser change
- Before any v1.3+ release (Checklist 16)
- As part of Checklist 3 (full corpus health check) subsection 3i

**Limitation:** synthetic fixtures test detector semantics on hand-built inputs. They
do NOT exercise real-world edge cases (messy library resolution, hierarchical
cross-sheet references, unusual naming conventions). A detector can pass every
synthetic fixture and still fail on real corpus files in an unfamiliar domain.

---

## Checklist 23: Gold-standard benchmark (PLANNED — NOT YET IMPLEMENTED)

> **Status:** the design-gold tree (`reference_gold/`) and runner
> (`validate/run_gold_checks.py`) do not exist. The following subsections specify the
> planned benchmark; they are not executable procedures. The implemented extraction-gold
> workflow is Checklist 25.

Use when adding, validating, or running the curated gold-standard tier under
`reference_gold/`. Gold entries are hand-reviewed real designs with structured claim
files that anchor the analyzer to verified truth on specific cases.

### 23a. Directory layout

```
reference_gold/
  {owner}/{repo}/{project}/
    case.kicad_sch           (symlink or copy from repos/)
    claims.json              (structured claims)
    evidence/
      datasheet_refs.md
      reviewer_notes.md
    review_metadata.json     (reviewer, date, confidence, review round)
```

### 23b. Run the gold benchmark

```bash
python3 validate/run_gold_checks.py                       # all gold entries
python3 validate/run_gold_checks.py --repo owner/repo     # one entry
```

Expected: 100% pass. Any failure is either a real analyzer regression against
human-verified truth, or a case that needs re-review.

### 23c. Add a new gold entry

1. Select a real repo/project — prefer ones with existing Layer 3 reviews (reuse work)
2. Create directory `reference_gold/{owner}/{repo}/{project}/`
3. Copy the `.kicad_sch` case file (or symlink to `repos/`)
4. Hand-review and write `claims.json`:

```json
{
  "board": "owner/repo/project",
  "reviewer": "your-name",
  "review_date": "2026-04-15",
  "confidence": 0.9,
  "evidence_source": "human_review",
  "claims": [
    {
      "id": "rail_3v3_present",
      "claim_type": "correct",
      "detector": "power_regulators",
      "subject_refs": ["U2"],
      "expected_relation": "field_value_equals",
      "field": "vout_v",
      "expected": 3.3,
      "evidence": [
        {"source": "datasheet", "note": "AP2112K-3.3 fixed output"}
      ]
    }
  ]
}
```

5. Write `evidence/datasheet_refs.md` with links to every cited datasheet
6. Write `review_metadata.json` with reviewer name and date
7. Run `validate/run_gold_checks.py --repo owner/repo` to verify
8. Commit the gold entry

### 23d. Claim selection guidance

Choose claims that are:

- **Important** (regulator output rails, interface buses, oscillator frequencies, current-sense topology)
- **Verifiable** (datasheet citation possible)
- **Diverse** (cover multiple detector families)
- **Stable** (unlikely to change between review rounds)

Avoid subtle-but-low-value claims (minor thermal hotspot, small decoupling placement issue).

### 23e. When to update gold entries

- **Never for consistency** — if the analyzer drifts from a gold entry, investigate the analyzer, not the gold entry
- **Only when the original review was wrong** — and mark as `superseded` rather than deleted, with the reason
- **When a repo is updated upstream** — update `case.kicad_sch` to the new pinned commit, re-review all claims, bump `review_round` in metadata

### 23f. Growth target

1-3 new gold entries per month. Quality > quantity. Ten carefully-curated cases with
verified claims are more valuable than a hundred with vague notes.

**Limitation:** ~10 cases at the start, 1-3/month growth. Meaningful corpus coverage
is years away. Every claim inherits the fallibility of its reviewer (Claude or human);
there is no second reviewer. The gold tier anchors *specific* claims, not general
correctness.

---

## Checklist 24: Structured findings migration (v1.3+)

Use when migrating legacy free-text findings to the structured schema, or when
creating new findings that should use the structured form from day one.

### 24a. The schema

Each finding item in `correct`, `incorrect`, or `missed` arrays should have:

- `claim_type`: `"correct" | "incorrect" | "missed"` (matches the array name)
- `detector`: the detector's full function name (e.g., `"detect_voltage_dividers"`; a
  short suffix is mapped to the full name)
- `subject_refs`: list of component references (e.g., `["R15", "R16"]`)
- `expected_relation`: one of the relations `generate_finding_checks.py` implements:
  `"in_detector"`, `"not_in_detector"`, `"field_value_equals"` (with `field` and
  `expected_value`), `"count_equals"` (with `expected_value`) or `"section_exists"`. Any
  other relation produces no check.
- `why`: short human explanation (does NOT replace structured fields)
- `confidence`: 0.0-1.0
- `evidence_source`: typically `"human_review"` for Layer 3 findings

### 24b. Migrating a legacy finding

Legacy findings have free-text `description` only. `generate_finding_checks.py`
parses them via regex. To upgrade:

```bash
python3 regression/findings.py show FND-NNNNNNNN
```

For each item in `correct`/`incorrect`/`missed`, extract the structured fields from
the description:

- Component refs → `subject_refs` list
- Detector name → `detector` field (the full function name, as in `REF_FIELD_MAP` keys)
- "is a X" → `claim_type: "correct"`, `expected_relation: "in_detector"`
- "is falsely detected as X" → `claim_type: "incorrect"`, `expected_relation: "not_in_detector"`
- "is missing from X" → `claim_type: "missed"`, `expected_relation: "in_detector"`

Edit the finding JSON directly, run `regression/findings.py render` to regenerate the
markdown, and verify:

```bash
python3 regression/generate_finding_checks.py --repo {repo} --dry-run
```

Checks derived from structured fields should now be precise (exact ref matching)
rather than regex-extracted.

### 24c. Don't mass-migrate

**Policy:** Only upgrade legacy findings when you touch them for another reason
(editing, re-reviewing, promoting to assertions). Prophylactic mass migration is not
required. The `generate_finding_checks.py` regex path still works for legacy findings
— it's just less robust.

### 24d. New findings use structured form

When creating a new finding (any source: Layer 3 review, manual observation, drift
detection), populate the structured fields from the start. The regex-parsing fallback
is for legacy items only.

### 24e. Evidence provenance

Every finding should have `evidence_source`:

- `human_review` — Layer 3 or manual review
- `datasheet` — backed by a datasheet citation
- `spice` — validated via SPICE simulation
- `cross_analyzer` — validated via cross-analyzer consistency check
- `corpus_heuristic` — derived from corpus patterns (lower trust)
- `auto_seeded` — from automated seeding (lowest trust)

Reports should weight findings by provenance. A `human_review` + `datasheet` claim is
stronger than `auto_seeded`.

**Limitation:** structured fields don't make a wrongly-judged finding correct. They
just make its downstream representation less fragile and searchable.

---

## Checklist 25: Promoting an extraction to gold (extraction gold workflow)

Use this when a new extraction (or schema bump) needs to land as v1.4+ gold.

1. Confirm the gate passes 4/4:
   ```bash
   python3 validate/check_acceptance_gate.py --mpn <MPN> \
     --extract-dir tests/fixtures/datasheets-extracted/
   ```

2. Run the promote tool (interactive — it shows what changes before anything is
   written). PDF dir + cache dir default to harness-internal:
   ```bash
   python3 regression/promote_gold.py --mpn <MPN>
   ```

   The tool re-runs the gate, runs the sanity-vector diff, validates the
   cache against `extraction.schema.json` and checks the PDF SHA. It then prints
   the A5 differ output against the newest existing gold for the MPN, or a
   content summary on first curation, and prompts "Promote? [y/N]:". If the diff
   cannot be produced, the promotion is blocked (exit 2). Nothing moves before you
   confirm: on a PDF SHA change the existing gold and `meta.json` are archived into
   `archived_pdf_sha_<old>/` only after a "y", and answering N leaves the gold
   untouched (exit 1).

   For batch seeding (e.g., bulk migration on schema bump), use `--yes` to
   skip the prompt (the diff or summary is still printed).

3. Stage + commit:
   ```bash
   git add regression/reference_extractions/<slug>/
   git commit -m "A7 gold seed: <MPN>"
   ```

4. Verify currency-check + batch-diff still clean:
   ```bash
   python3 regression/check_gold_currency.py --all
   python3 regression/run_extraction_checks.py --all
   ```

   Both should exit 0. Cache dir defaults to `tests/fixtures/datasheets-extracted/`.

**Major schema bump?** Use `--re-curate-from <prev_version>` instead of bare
promote. Example:
```bash
python3 regression/promote_gold.py --mpn LM2596-ADJ --re-curate-from 1.0
```
This runs the same validations, then renames the existing
`gold_v<prev>.json` to `gold_v<prev>.json.archived` in-place and writes the
new `gold_v<new>.json` with `event: "recurate_major_bump"` history entry.

---

## Checklist 26: Layer 1 corpus regression gate

Use before accepting or tagging a product candidate. `regression/run_corpus_gate.py`
runs the last accepted baseline and the candidate under one declared execution profile
and compares their outputs. Section 26i defines the current round kinds and acceptance
criteria; 26e summarizes them.

### 26a. Create the two worktrees

Choose the accepted baseline SHA and the candidate SHA from the handoff.

```bash
git -C ~/Projects/kicad-happy worktree add /tmp/kh-baseline <baseline-SHA>
git -C ~/Projects/kicad-happy worktree add /tmp/kh-candidate <candidate-SHA>
```

The candidate SHA is often a LOCAL commit not yet on origin — worktree it from the
user's `~/Projects/kicad-happy` checkout, not a fresh clone. A clean local clone at the
SHA works as well.

### 26b. Rule allowlists are closed

`NEW_V14_RULES` / `UPGRADED_V14_RULES` in `regression/regression_diff.py` are a closed
historical allowlist. Do not extend them for new product changes. Declare allowed
output changes in a tracked field budget (`regression/budgets/`, see its README) and run
the appropriate round kind from 26i.

### 26c. Run the gate, staged

```bash
python3 regression/run_corpus_gate.py --baseline-dir /tmp/kh-baseline --candidate-dir /tmp/kh-candidate --gate-dir results/<label>_gate_smoke --label <label>_smoke --cross-section smoke --jobs 16
python3 regression/run_corpus_gate.py --baseline-dir /tmp/kh-baseline --candidate-dir /tmp/kh-candidate --gate-dir results/<label>_gate_quick_200 --label <label>_quick_200 --cross-section quick_200 --jobs 16
python3 regression/run_corpus_gate.py --baseline-dir /tmp/kh-baseline --candidate-dir /tmp/kh-candidate --gate-dir results/<label>_gate --label <label>_full --all --jobs 16   # full
```

Use a fresh `--gate-dir` for each selection: a non-empty gate dir without `--resume`
exits 2, and `--resume` only continues the same selection and argv (the run identity);
a different selection is an identity mismatch, also exit 2. Keep the earlier trees until
adjudication — do not delete one to make a later stage fit. The final rollup is
`results/<label>_gate/rollup_<label>_full.json`. Add `--kind output-changing --budget
regression/budgets/<id>.json` (or `--kind relock`) for a budgeted round; the default kind
is `structural`.

`regression/run_v14_gate.py` is only a compatibility wrapper: it maps
`--v131-dir`/`--v14-dir` to `--baseline-dir`/`--candidate-dir`, accepts and ignores the
legacy `--symmetric`, and maps `--timeout N>120` to `--profile long-tail`. Use
`run_corpus_gate.py` directly. Per-unit outputs live in the `baseline/` and `candidate/`
slots. Exit 0 means `gate_pass.pass` (26e); `manifest.json` and `units.jsonl` are part
of the evidence.

Validate on smoke first (catches driver bugs cheaply), then quick_200, then the full
corpus. The driver runs the selected profile on both sides (the `standard` profile
passes `--only-deterministic` and `--no-hierarchy`, and does not enable pcb `--full`),
diffs findings via `regression/regression_diff.py`, runs the field comparator (26i), and
writes rollups and field reports under the gate dir. It pins `PYTHONHASHSEED=0` for
every analyzer subprocess — several detectors (RC-DET, DO-DET) iterate hash-seeded sets
and `--only-deterministic` does not suppress that; pinning the seed identically on both
sides keeps the comparison fair. Each unit gets a private output directory so the
`capability_mode.json` sidecar (non-atomic TOCTOU writer) cannot be raced by sibling
jobs.

### 26d. Read the rollup

```
Analyzer  PASS  WARN  FAIL  SKIP  Disappeared  Downgrades  NewKnown  NewUnknown
```

- **FAIL** = a baseline finding's canonical key absent in the candidate (`disappeared`),
  OR a severity downgrade on a shared key, OR the candidate analyzer crashed.
- **SKIP** = both versions failed (logged; must be covered by the baseline-debts ledger)
  or thermal had no PCB pair.
- **NewKnown** = rule_ids in the closed `NEW_V14_RULES` allowlist.
- **NewUnknown** = rule_ids not in it. Findings `strict_clean` requires zero.
- **NewUpgraded** (`UPGRADED_V14_RULES`) should be ≈0 — non-zero means a
  heuristic path drifted; investigate and report.
- **Rewrites** (per-unit `rewrites_count`, rollup `Rewrites`) = a finding whose
  summary changed but whose rule_id and component / net / pin sets did not,
  paired one-to-one with the new wording. It is one row, not a `disappeared` +
  `new_unknown` pair: a pure rewrite is WARN, a rewrite with a severity drop
  counts as a downgrade (FAIL). Ambiguous matches stay `disappeared` + new.

The findings table is the secondary summary; the field comparator's verdicts under
`rollup["modes"]` (26i) carry the field-level claim.

### 26e. Pass criteria

The verdict is `gate_pass.pass` in the rollup; `gate_pass.criterion` names the rule
applied. A structural round requires findings `strict_clean` (zero FAIL, NewUnknown and
WARN) AND `strict_field_clean`. An output-changing or relock round requires a valid
budget and a clean budgeted verdict instead. Every kind also requires `census_ok`,
`skips_ok` (every both-failed SKIP covered by the ledger), `candidate_failures == 0`,
`worker_exceptions == 0` and `compared_units > 0`. Investigate every component that is
not met before acceptance; the rollup's `fail_repos[]` lists the flagging analyzer and
findings per repo.

### 26f. Tear down worktrees

```bash
git -C ~/Projects/kicad-happy worktree remove --force /tmp/kh-baseline
git -C ~/Projects/kicad-happy worktree remove --force /tmp/kh-candidate
```

### 26g. Symmetric mode and findings-level adjudication

Both sides of a current corpus gate run the same selected profile; `run_corpus_gate.py`
has no `--symmetric` option (the `run_v14_gate.py` wrapper accepts and ignores it).

```bash
git -C ~/Projects/kicad-happy worktree add /tmp/kh-baseline <baseline-SHA>
git -C ~/Projects/kicad-happy worktree add /tmp/kh-candidate <candidate-SHA>

python3 regression/run_corpus_gate.py \
  --baseline-dir /tmp/kh-baseline --candidate-dir /tmp/kh-candidate \
  --gate-dir results/<label>_gate \
  --label <label> --cross-section <smoke|quick_200> --jobs 32   # full corpus: --all
```

**Slot names:** `--baseline-dir` is the baseline (output slot `baseline/`),
`--candidate-dir` is the candidate (`candidate/`). Old `--v131-dir`/`--v14-dir`
still work through the `run_v14_gate.py` wrapper.

`--gate-dir` is required; `--resume` reuses units only when the manifest identity
matches.

**Historical examples (v1.4 differ era).** Use 26i's tracked field budgets for current
output-changing rounds. The material below explains findings-level movement from gates
run before field budgets existed; it does not replace the field comparator or reopen the
closed allowlist. In that era:

1. Legitimate new rule_ids showed as `NewUnknown` until added to
   `NEW_V14_RULES` (rc.2 added `LA-004`, `RS-003`, `LC-007`). The set is now
   closed.
2. **Demote-with-summary-rewrite** (e.g. rc.2 PM-002 / PP-001) shifts the
   `_canon_key` (which includes `_norm_summary`) on every reclassified
   finding. The diff engine now pairs the old and new wording one-to-one on
   (rule_id, components, nets, pins) and reports a `rewrites` row
   (`severity_change_with_rewrite` when the severity moved too, counted as a
   downgrade/upgrade); only ambiguous matches still show as `disappeared` +
   `new_unknown`.

**Manual adjudication recipe:** the per-unit diff records at
`<gate-dir>/diff/<analyzer>/<owner>/<repo>/<unit>.json` nest the
regression_diff report under a `_record` key (`verdict`, `disappeared[]`,
`downgrades[]`, `new_{known,upgraded,unknown}_rule_ids[]`, per-class
counts). Current per-unit `disappeared[]`/`downgrades[]` lists are complete;
older retained gates may contain lists truncated to 5 per unit (their `*_count`
fields are exact). For conditional budgets ("deltas allowed only in repos
with property X"), walk these records, collect delta repos, and verify the
property per repo (worked example: the 2026-07-11 mirror-fix gate greps
each delta repo's `.kicad_sch` for `(at .. 90|270)`+`(mirror x)`; 1,074
repos, 0 violations). For exact per-rule net deltas, aggregate from the raw
`snap.json` pairs under `<gate-dir>/baseline/...` + `<gate-dir>/candidate/...` (historical gates: `v131/` + `v14/`) with
`python3 tools/gate_rule_delta.py <gate-dir> [per_unit_out.json]` (Counter
on `findings[].rule_id` both sides; global + per-unit nets). Same-rule-id
paired disappeared+new_unknown with equal counts (several per unit, so the
one-to-one rewrite pairing could not claim them) = demote-with-rewrite
signature (expected, net 0). Critical zero-deltas to verify: gerber /
thermal / emc / cross_analysis 100% PASS, zero Downgrades anywhere. If any
of these four moves on a rc-vs-rc, real regression.

**Gate-blind surfaces (v2.1 lesson — check BEFORE trusting a clean gate):**
the differ scopes `findings ∪ assessments` only, and Phase A runs
analyze_pcb WITHOUT `--full`. Two whole classes of change are therefore
invisible to the gate on both sides: (1) aux-section changes
(`pwr_flag_warnings`, `sleep_current_audit`, `ic_pin_analysis`, …) — verify
those DIRECTLY (canary repo A/B + a corpus-wide walk over the gate's own
snap trees, e.g. the KH-354 record: 3,442 units / 7,946 warnings removed /
0 gained); (2) `--full`-only producers (`pcb_connectivity` → #24-class emc
rules, VP-001 via-in-pad, DC-003 via lists, BE-001, KH-394
disconnected_pads order) — cover with a targeted `--full` A/B on
trigger-rich boards and budget the rest at corpus regen; (3) segment-level
track geometry (v2.2.x lesson): plain-mode pcb output carries only track
SUMMARIES (`tracks.segment_count`, no `segments[]`), so cross_analysis
rules needing per-segment positions (NR-001, RP-002, TW-001) skip
corpus-wide in gates — the cross `checks_run` manifest (KH-381+) shows
this directly (`ran:false, "no PCB track segments present"`); read a
sample manifest BEFORE assuming a rule was exercised.
The findings-level summary covers findings and assessments. Strict field comparison
(26i) additionally checks the complete captured JSON under the normalization policy,
but the standard profile still cannot exercise data the PCB analyzer did not emit; use
the full-chain profile for full PCB geometry.
**Reusable --full chain A/B (v2.3 batch):** `results/v23_gate/full_chain_ab.py
--base <wt> --cand <wt> --out <dir> [--n 300 --seed 23]` samples same-stem
.kicad_pro/.kicad_sch/.kicad_pcb triples and runs schematic + pcb --full
--proximity + emc + thermal on both worktrees (PYTHONHASHSEED=0); walk the
result with a per-batch classifier in `--layout chain` mode (worked example
`results/v23_gate/walker_v23.py`). Pass `--out` as an ABSOLUTE path — the
analyzers run with cwd set to each unit's output dir.

**Isolation-invariant walk for budgeted gates (v2.2 pattern):** when the
budget is expressed as "boards triggering none of the expected classes must
be unchanged," don't argue it from the findings-scoped diff records — walk
the raw snap.json pairs whole-output. Write a per-unit classifier for the
budget classes and flag any diffing unit with no class marker as a
violation; hand-adjudicate the residue instead of over-engineering the
classifier (v2.2: 36,462 pairs → 15 hand-adjudicated, all in-budget).
Worked example kept at `results/v22_gate/walker_script_v22.py` +
`walk_report_v22.json` + `adjudication_v22.md`. Pitfalls found there:
(1) drop `inputs` AND `capability_mode_ref` before comparing; (2) normalize
additive schema-shape keys (e.g. `bus_topology.unresolved: []`) in the
top-level identity check, not just the classifier — otherwise every unit
carrying the new shape reads as a violation; (3) splits/merges can be
pin-less (labelled wire segments with no pins) or invisible as key changes
(pin moves + `__unnamed_N` renumbering with identical key sets) — classify
on pin-set movement, not key add/remove alone. The walk subsumes the
aux-section (gate-blind) check for the walked analyzer.

**Performance:** 5,857-repo full corpus in 34.5 min at `--jobs 32`
(2026-05-19 benchmark, kicad-happy `c904bb3..6b6e622`). Use as planning
estimate for future symmetric gates.

**rc.2 worked example:** see `[[project_rc1_vs_rc2_gate]]` memory and
shared `LOG-v1.4-progress.md` entry "[harness] 2026-05-19 — v1.4.0-rc.2
gate CLEAN + SHIPPED".

### 26h. Prune adjudicated gate outputs (disk hygiene)

Each gate dir keeps two full per-SHA output trees (`<gate-dir>/baseline/` +
`<gate-dir>/candidate/`, ~27G each on full corpus) that dominate its footprint.
Once the gate is adjudicated AND the verdict is recorded (status.md /
shared LOG / memory), delete both trees:

```bash
rm -rf results/<label>_gate/baseline results/<label>_gate/candidate
```

**Never delete** `manifest.json`, `units.jsonl`, `diff/` or `rollup_*`. Keep the rollup JSON/CSVs, and any adjudication files
(`adjudication_*.txt`, `affected_repos.txt`) — ~900M total, and the only
artifacts the §26g adjudication recipe and `--gate-rollup` consume after
the fact.

**Exception:** leave the most recent pre-tag gate intact until its tag
ships — it is the standing evidence for the tag-candidate SHA.

**Wave gates with an aux dir** (`results/<label>_gate_aux/`): prune after the product accepts
the wave and the user says so. Build the path list explicitly, assert it has no duplicates,
dry-run it with `du` sizes, then delete, and write the list and the result to
`<label>_gate_aux/cleanup_<date>.log`.
- First record per-unit digests of every slot (`snap_digests.py`, `match_digests.py`: copy them from the last
  wave's aux dir), so a pruned tree can still be compared. A one-sided unit is acceptable only when it is a
  known timeout that the long-tail rerun shows identical. Digest the trees side by side, not one after another
  (a std tree takes about 5 minutes at 8 jobs). The baseline side must equal the last wave's candidate digests.
- Hash the files of the `so/`, `step/out*` and `*_full` trees too (`files_sha256*.txt`).
- Do any check that still needs the outputs first. The next gate cannot reuse a candidate tree as its baseline:
  `--resume` needs the same SHAs, harness commit and arguments.
- `prune.py` in the Wave 13b aux dir does the list, the checks, the dry run and the log: copy it and edit the paths.
- Remove: `<label>_gate{,_fc}/{baseline,candidate}`; the step trees `step/sNN` with
  `step/out*` and `step/probe*`; the spice-offline mirrors `so/{base,cand}` and
  `so_moved/{base,cand}` with their fakegate / lockgate dirs; any `--full` A/B output dirs
  (`cross_full`, `emc_full`, `thermal_full`) and their fakegate dirs; the wave's baseline clone
  under `results/v3_baseline/` (once the next baseline exists).
- Keep: `units.jsonl` and `units_tipside_*`, rollups, field reports, `diff/`, manifests, the
  step lists (`step/*.jsonl`, `commits.txt`), judge / audit outputs, lock previews, the
  verdict, A/B summaries and logs, `exports/`, and `<label>_gate_do/`.
- Before deleting a clone, run `git worktree list` in it and in the kept clones, so no kept
  clone is left with a stale worktree entry. Symlinks inside the trees point into the live
  repo (`reference/cross_sections.json`); `rm -rf` removes the link only.

The trees are reproducible from the pinned SHAs (~35 min full corpus,
§26g), but §26g's raw `snap.json` per-rule dives need them — so prune
only after adjudication is fully closed. Rationale: eight retained gates
had accumulated ~434G before the 2026-07-15 cleanup recovered 370G.

### 26i. Field-level modes

The findings multiset diff (`regression_diff.py`) is the SECONDARY summary. The field-level
claim is made by `regression/compare_snap_trees.py` over the gate's slot trees. The two see different things:
- The rollup reads `findings[]` and `assessments[]` only, paired by rule, components, nets, pins and summary
  (never `finding_id`). A block such as `design_analysis.erc_warnings` can move while the unit reads PASS, and a
  renumbered `__unnamed_N` net counts as one disappeared plus one new finding.
- The field comparison sees every unmasked field and pairs lists by position, so a moved block needs a budget
  class of its own. State such budgets as entries (type, severity, pins), not as deltas.


```bash
python3 regression/compare_snap_trees.py results/<gate>/baseline results/<gate>/candidate --mode raw      -o results/<gate>/field_report_raw.json
python3 regression/compare_snap_trees.py results/<gate>/baseline results/<gate>/candidate --mode strict   -o results/<gate>/field_report_strict.json
python3 regression/compare_snap_trees.py results/<gate>/baseline results/<gate>/candidate --mode budgeted --budget regression/budgets/<id>.json -o results/<gate>/field_report_budgeted.json
```

Three verdicts, never conflated:
- **raw** compares the per-unit file set (names + sha256 of every regular file in the unit
  dir, `snap.json` and sidecars such as `capability_mode.json`, excluding `*.stale` and
  `*.tmp-*`). It fails on run ids by design, and the report says so (`note`,
  `summary.run_id_differs`). Spec §3.2's comparison of captured stdout/stderr/exit is
  DEFERRED: the gate records only `exit_code`/`stderr_tail` in `units.jsonl`, and raw does
  not read them.
- **strict** compares fields under `regression/normalization/volatile-leaves-v1.json`,
  exact leaves only. Chained `/inputs/source_hashes` values keyed under the slot roots are
  masked only after each is verified as the sha256 of the keyed upstream snap.
- **budgeted** classifies strict deltas against a tracked `regression/budgets/<id>.json`.
  Residuals beyond the budget's `unexplained_deltas_allowed` (0 in every tracked
  budget) mean not clean. A budget whose `normalization_policy` or
  `baseline_sha`/`candidate_sha` contradict the run (policy in use; gate `manifest.json`
  when present, SHA prefixes allowed) is an error, exit 2.

`run_corpus_gate.py` runs them itself after phase B with `--compare-jobs` workers (default
`min(--jobs, 8)`; `compare_snap_trees.py --jobs` defaults to `min(cpu, 8)`) (pass
`--budget FILE` for the budgeted verdict; a malformed budget fails before phase A). The
result is stored under `rollup["modes"]`, and the gate exit requires
`modes.strict_field_clean`. With `--budget`, that is the budgeted verdict == clean.

**Large reports (TH-096).** Comparator workers write each unit's deltas to a scratch spool and
return only counts. The budget is evaluated inside the workers in the same pass
(`field_compare.compare_budgeted`); unit bounds and magnitudes are judged on the totals. A report
of at most `field_compare.INLINE_DELTAS_MAX` (200,000) deltas keeps the inline lists
(`deltas_file: null`). Above that, `deltas` is `null` and the complete list is in
`<report stem>.deltas.jsonl` beside the report (named in `deltas_file`); a budgeted report also
nulls `budget.claimed` / `budget.residuals` and writes `.residuals.jsonl` (`residuals_file`) and
per-unit `{unit, analyzer, deltas, claimed: {class: n}, residuals}` rows in `.claims.jsonl`
(`claims_file`). `budget.residual_count` is always present. Read deltas with
`field_compare.iter_report_deltas(report, report_dir)`; take the units that moved from
`units[].delta_count`, never from `len(report["deltas"])`. Keep the sidecars with the report.
Worker memory, not deltas, sets the process-tree peak (about 6 GB per worker on the largest
std units); lower `--compare-jobs` to cut it. The `stream_budgeted.py` copies under
`results/*_aux/` are superseded.

**Removals cascade under index alignment — budget them per UNIT.** `compare_strict` aligns
`findings[]` (and every other list) by index, so one removed finding produces a
`changed`/`added`/`removed` delta on every later index and on the `audience_summary.*.top_issues`
rows that embed findings: a 30-finding unit losing one PU-001 yields ~200 deltas, a 6-sheet root
~2,600 (v2.3.2 backport gate, 2026-10-22). A budget class for an output-changing round therefore
claims those paths with a unit-level `predicate`: re-pair the two `findings[]` by `finding_id`
BASE (the product numbers findings that share a detection hash `…`, `…#1`, `…#2` in list order,
so a removal renumbers its group's survivors — pair on the base id and match by content),
classify every movement against the handoff's classes, and claim a delta only when its whole
unit is explained, so an unrelated change in the same unit leaves EVERY delta of that unit as a
residual. `summary`, `trust_summary` and `audience_summary` are pure functions of the final
`findings[]` (`compute_trust_summary`, `build_audience_summary`): recompute them from each
side's own findings and claim their deltas only when both sides equal their recomputation.
First instance: `regression/budgets/v232_backport.py` (+ `python -m
regression.budgets.v232_backport GATE_DIR -o class_summary.json` for the per-class findings /
units / repos the adjudication quotes — delta counts are cascade-inflated and mean nothing
per class). `docs_for_report` (used only by the post-pass `budgeted_report` on an inline report) hands `evaluate_budget` a lazy mapping that loads a delta unit's
pair on first access and keeps a few, so a round that touches ten thousand units does not hold
them all in memory. Validate a new budget on a prototype first: a `--repo-list` gate over a
handful of affected repos under `--kind structural`, then `compare_snap_trees.py --mode
budgeted --budget <file>` over its slots, before the full run.

**Exit code vs round verdict.** `gate_pass.pass` depends on `--kind`:

| `--kind` | `--budget` | `gate_pass.pass` |
|---|---|---|
| `structural` (default; `gate` is a deprecated alias) | forbidden (exit 2) | findings `strict_clean` AND `strict_field_clean` AND `census_ok` AND `skips_ok` AND `candidate_failures == 0` AND `worker_exceptions == 0` AND `compared_units > 0` |
| `aa`, `baseline` | forbidden (exit 2) | same as `structural` |
| `output-changing`, `relock` | required (exit 2 without) | `census_ok` AND `skips_ok` AND `modes.budgeted.verdict == "clean"` AND `candidate_failures == 0` AND `worker_exceptions == 0` AND `compared_units > 0` |

For the output-changing kinds the findings-level `strict_clean` stays in `gate_pass` as
information only. `candidate_failures` counts units whose baseline succeeded and candidate failed or produced no output; they are never budgetable. `worker_exceptions` counts units whose gate worker raised (a `FAIL` / `worker_exception` record, no snapshot to compare); they block every kind. `compared_units` counts units with both sides published: a run whose units are all skips (ledgered debt included) has no evidence and does not pass. `gate_pass` records the resolved `kind` and its `criterion`; the budget
file's sha256 lands in `modes.budgeted.budget_sha256`, `identity.budget_sha256` and the
finished manifest (null without a budget).
Full-corpus runs (`--all`) also check the global manifests against `results/manifests/census.json`, which `discover.py` writes: each `all_*.txt` the profile reads must carry the sha256 discover recorded (exit 2 otherwise: re-run `discover.py`), and its unit count must not fall below the census floor of the last full discover unless `--allow-census-drop` is passed; the census check lands in the run manifest as `manifest_census`. `discover.py --repo X` refreshes one repo's per-repo manifest and then rebuilds every global from all per-repo manifests (atomic replace, under a lock), so it never shrinks the globals to one repo. Preflight for every evidence run: `git status --porcelain` on BOTH product trees must be empty — the gate refuses a dirty tree (exit 2, before any unit runs). The usual culprit is an untracked `analysis/capability_mode.json`: any analyzer invoked in stdout mode (no `-o`, no `--analysis-dir`) with the product root as cwd writes that sidecar into `./analysis/` (round-3 gate attempt 1, 2026-10-15, on the 6a91aaa baseline clone). Delete it and relaunch; `--schema` runs do not write it. Size `--jobs` to memory, not only to cores, for the hierarchy profile: every sub-sheet unit redirects to its root and re-parses the whole project, and `BerkeleyLab/Marble` peaks at ~3 GB RSS per unit (KH-448), so 32 jobs took a 62 GB box to the OOM killer (round-4 attempt 1, 2026-10-16; TH-071). Run the hierarchy profile at ≤ 10 jobs on a 62 GB box; the standard profile (`--no-hierarchy`) is unaffected. Since TH-071 the gate enforces this: with no `--jobs` it caps the job count at MemAvailable ÷ the profile's `max_rss_mb` (6 GB for hierarchy / full-chain / long-tail, ≈ 9–10 jobs here) and warns when an explicit `--jobs` exceeds that; those three profiles also run each unit under a 16 GB address-space ceiling (`unit_mem_limit_mb`), so a runaway unit ends as a `crash` whose detail names the memory limit, and every `units.jsonl` side records `peak_rss_mb`. A ledgered runaway (KH-447 LT3514 full-chain, formerly an OOM SIGKILL) changes exit code under the ceiling: re-key its `crash_units` entry at the first full-chain gate. The same applies to ANY profile whose cap exceeds 120 s (full-chain 600 s, long-tail 600 s): the KH-447 unit `cristobalcuevas/Kicad` LT3514 is a memory blow-up (~20 GB at 77 s and climbing) that the standard cap truncates but a 600 s cap lets run into the host OOM killer (round-5 full-chain gate, 2026-10-16, both sides SIGKILLed at ~400 s with 32 workers). Until the gate enforces a per-unit RSS ceiling (TH-071), run those profiles at ≤ 10 jobs or exclude the KH-447 units from the selection, and warn the user before launching: they share the box. The `full-chain` profile declares `schematic` as well as pcb/emc/thermal/cross_analysis: Phase B pairs chained units off the schematic records of the SAME run, so a profile without schematic silently runs no chained unit (TH-072, fixed 2026-10-16 at the round-5 gate). It also runs gerbers with `--full` (pin→net `connectivity`), the only gate lane that compares gerber connectivity (TH-101), so full-chain budgets must claim gerber deltas too. Its selection is the H0 300-project sample (`results/v3_baseline/6a91aaa/full-chain/sample.json`, seed 23) reduced to repos (`--repo-list`, 260 repos); the chained analyzers take `-o/--schematic/--pcb` paths, so `--analysis-dir` write paths are pinned by the fixture lane (`tools/aa_run.py --fixture-trees` recipe), not by the gate.

`skips_ok` consults the baseline-debts ledger (`--ledger FILE`, default `reference/baseline_debts/<baseline sha7>.json` when present): a both_failed / dependency_missing SKIP fails it only when `tools/baseline_ledger_check.skip_is_ledgered` does not cover it (a both_failed unit is covered by its `timeout_units` identity when it timed out on BOTH sides or, when it crashed on BOTH sides with the ledgered `exit_code`, its `crash_units` identity; a baseline timeout never covers a candidate `invalid_output` / `no_output` / `exit_unexpected`; a crash on one side only or with another exit code is never covered; a dependency_missing unit follows its upstream); see `gate_pass.ledgered_skips` / `unledgered_skips`. `gate_pass.ledgered_unaccepted` lists covering ledger entries whose `accepted_by` is null (provenance only; coverage alone governs `skips_ok`). The ledger's `product_sha` (full or prefix) must match the run's baseline sha, else exit 2. `run_corpus_gate.py --recheck GATE_DIR [--ledger FILE]` re-evaluates a finished gate's `gate_pass` from its `units.jsonl` + rollup without re-running analyzers (exit 0/1).
`--recheck` trusts the stored `modes` (including `budgeted.verdict`) and does not re-run the comparator. It refuses (exit 2) a gate dir whose manifest has no `finished_at` or whose rollup `identity.run_id` differs from the manifest's `run_id`. Before any unit runs, the gate also refuses (exit 2) a missing manifest for a profile analyzer and any two inputs whose `(analyzer, repo, safe_name)` keys collide after path flattening.
**Unledgered timeouts.** Boards near the 120 s cap can time out on either side when the box is loaded, and one of them fails the gate. Do not add them to the ledger: rerun their repos on both sides with `--profile long-tail --repo-list <file> --jobs 3` into `<gate>_lt`, and check that every such unit is compared there. Identical outputs clear them; the standard rollup keeps its FAIL, so the verdict must cite the rerun.

**Resolved ledger debts (TH-078).** When a ledgered `timeout_units` / `crash_units` identity fails that way on the baseline and succeeds on the candidate, `gate_pass.resolved_debts` lists it with the `dependency_missing` units downstream of it. Those units are kept out of `unledgered_skips`, its `WARN baseline failed; not comparable` does not count against findings `strict_clean`, and the strict comparator lists its candidate-only snap under `summary.resolved_missing` instead of failing on `missing`. The gate then passes mechanically. Quote `resolved_debts` in the adjudication and retire the entries at the next ledger build. A ledgered both-sided crash whose exit code changed stays unledgered (ruling Q3, a round delta); it is also listed under `gate_pass.shape_changed_debts`. Adjudicate it by hand against the handoff's declared movements and re-key the exit code at the re-baseline.
`--recheck` takes the kind from `manifest.json` and falls back to `structural`, with a warning, only when the manifest has no `kind`.

CLI exit codes: 0 clean, 1 deltas/residuals, 2 error. The CLI takes `--jobs` (default
cpu_count); reports are byte-identical for any `--jobs`. Reports are complete (every delta
path), not samples; keep them with the gate record. Historical trees with `v131/`+`v14/`
slot names are accepted by `run_modes()` as a fallback. A historical tree that was MOVED
after its gate ran cannot be re-evaluated in strict mode: its envelopes hold the old
absolute paths, so prefix stripping and the sha256 linkage checks fail.

---

### 26j. distributor-offline profile (product oracle)

The distributor layer (`skills/{digikey,mouser,lcsc,element14}` sync/fetch CLIs over
`skills/datasheets/distributor_core/`) emits no analyzer output, so the corpus gate is blind
to it. Its evidence is the product's offline oracle `tools/distributor_offline.py` over
`tools/tests/fixtures/distributor/` (in-process sync/fetch runs — 41 through Wave 4, 62 from 3.0.x Wave 5 — with the clock frozen,
network and PDF seams replaced by recorded responses; five artefacts per run — manifest bytes,
stdout, stderr, summary, files listing — byte-compared with an expected set frozen at the
pre-round tip). `harnesslib.profiles` declares it as `distributor-offline` (cap 120 s for the
whole oracle; `run_corpus_gate.py` REFUSES the profile, exit 2, because it runs no corpus
analyzer — the same guard covers `spice-offline`). Run it both ways from clean clones:

```bash
python3 regression/run_distributor_offline_gate.py \
    --baseline-dir results/v3_baseline/product_<base> --candidate-dir results/v3_baseline/product_<cand> \
    --runner-rev <pre-move oracle rev> --gate-dir results/<label>_gate_do --label <label>
```

Direction 1 runs the candidate's own oracle against its frozen set (`--expected`, must exit 0);
direction 2 overlays the oracle + fixtures at `--runner-rev` on a `git archive` export of the
baseline and `--write-expected`s there, then byte-compares with the frozen set. `--runner-rev`
is the candidate-repo revision whose PATCH_TARGETS match the BASELINE module layout (the runner
is re-targeted when the moved names move again, so the tip's runner does not patch the old
tree). Both trees are exported, never written to, so the clones stay clean for a concurrent
corpus gate. The record is `<gate-dir>/distributor_offline.json` (`gate_pass.pass`, `diffs`,
per-direction exit codes/summary lines, runner sha); keep it with the round's evidence and
name the profile in the round record (`round_record.py --profile distributor-offline`). Exit
0 pass / 1 fail / 2 usage. Limits (handoff §10): the oracle stubs `download_pdf`, search and
scrape whole, so URL normalisation, the `%PDF` sniff, the transport cascade and `pdftotext`
are covered only by the product's unit tests; `--parallel > 1` is completion-order
nondeterministic and not part of the oracle.

**Re-freeze rounds.** When a round changes distributor behaviour, the product re-freezes
the expected set and adds runs (3.0.x Wave 5: 41 → 62 runs, 21 re-frozen + 21 new), and the
handoff lists every run as unchanged / M (re-frozen) / A (new) with the commits behind it.
Run the gate with `--runner-rev <candidate>` (the tip's oracle and scenarios on the baseline
export): direction 1 must still exit 0, and direction 2 then FAILS by construction. The
verdict is the per-run match instead: the runs with any differing artefact must be exactly
the declared M + A set, and every unchanged run byte-identical. Spot-read a few M diffs
against the stated reason, and record the match in the round's aux dir.

### 26k. Launching a multi-hour run and waiting on it (no pgrep)

Launch detached in its own process group (TH-067) and record the PID:

```bash
PYTHONHASHSEED=0 setsid nohup python3 regression/run_corpus_gate.py ... > results/<label>.log 2>&1 &
echo $! > results/<label>.pid
```

Wait on the run's **completion marker**, not on its command line or its PID alone:

```bash
python3 tools/wait_for_run.py --marker results/<gate-dir>/manifest.json --pid $(cat results/<label>.pid) --log results/<label>.log
python3 tools/wait_for_run.py --marker results/<out>/done.json --pid ...   # full_chain_baseline.py
```

Exit 0 = marker satisfied (`manifest.json` has `finished_at`; `done.json` exists — both are written
last). Exit 1 = the process is gone without a marker (it died; read the log). Exit 2 = timeout.
Zombie detection needs Linux `/proc`; POSIX systems without `/proc` check existence only (signal 0); `--pid` is not supported on Windows.

Why not the obvious shell loops:

- `until ! pgrep -f "<pattern>"` **matches itself** whenever the pattern appears in the waiter's own
  command line (it always does when you paste the gate argv) — the loop never ends, the box sits
  idle and nobody is notified. Same trap for `pkill -f`, which then kills the shell issuing it.
  If a pattern match is unavoidable, use the bracket form (`pgrep -f "[r]un_corpus_gate"`).
- `while kill -0 $PID` **never returns for a zombie**: a `setsid nohup … &` parent whose launching
  shell has exited lingers in state `Z` after finishing, and `kill -0` succeeds on zombies.
  `wait_for_run.py` reads `/proc/<pid>/stat` and treats `Z` as gone.
- The gate's stdout is block-buffered under `nohup`; progress is the `snap.json` count under
  `<gate-dir>/baseline/`, not the log.

To abort a run, kill the whole group (`kill -TERM -- -$(cat results/<label>.pid)`; under `setsid`
the PID is the PGID), then check for orphaned analyzer workers before relaunching.

### 26l. spice-offline profile

`harnesslib.profiles` declares `spice-offline` (`("spice",)`, 60 s per-file cap, hermetic), but
`run_corpus_gate.py` refuses it (no corpus analyzer, TH-073): run it through `run/run_spice.py`
once per product with the harness data dir redirected, then compare the two spice trees. The
data dir redirects every corpus path (checkouts, reference data, outputs, manifests), so the
runner reads schematic outputs from `<DATA_DIR>/results/outputs/schematic` and the cross-section
from `<DATA_DIR>/reference/cross_sections.json`: symlink both into each data dir (read-only use)
and keep `--workdir` under the data dir too:

```bash
for s in base cand; do mkdir -p /tmp/so/$s/results/outputs /tmp/so/$s/reference; ln -s $PWD/results/outputs/schematic /tmp/so/$s/results/outputs/schematic; ln -s $PWD/reference/cross_sections.json /tmp/so/$s/reference/cross_sections.json; done
python3 tools/inventory_spice_caches.py --repos-root repos -o /tmp/so/caches_before.json
KICAD_HAPPY_TESTHARNESS_DATA_DIR=/tmp/so/base KICAD_HAPPY_DIR=results/v3_baseline/product_<base> PYTHONHASHSEED=0 \
  python3 run/run_spice.py --cross-section quick_200 --jobs 16 --workdir /tmp/so/base/spice_work
KICAD_HAPPY_TESTHARNESS_DATA_DIR=/tmp/so/cand KICAD_HAPPY_DIR=results/v3_baseline/product_<cand> PYTHONHASHSEED=0 \
  python3 run/run_spice.py --cross-section quick_200 --jobs 16 --workdir /tmp/so/cand/spice_work
python3 tools/inventory_spice_caches.py --repos-root repos --check /tmp/so/caches_before.json   # 0 differences = hermetic
mkdir -p results/<gate>_aux/spice_offline
python3 regression/compare_spice_offline.py /tmp/so/base/results/outputs/spice /tmp/so/cand/results/outputs/spice -o results/<gate>_aux/spice_offline/compare.json
```

quick_200 = 8,829 report files per side, ~2.5 min per side at 16 jobs. The comparator masks run
ids, timings and the data-dir prefix; everything else is reported by (op, wildcarded path) with
a count and an example unit. The runner pins the simulator's model cache to each unit's
workdir (`--model-cache-dir`, TH-077) — without it the product falls back to one global
`/tmp/kicad-happy-spice/models` shared by every worker and run (KH-477) — so two passes of
the same product are identical (A/A quick_200: 8,829 / 8,829) and a `model_note` difference
is the candidate's. Expect `lookup:` on a part's first use in a unit and `cache:` on later
uses in the same unit; outputs regenerated before 2026-10-24 carry the old global-cache
labels.

**When the round changes schematic output** (connectivity, values), the shared corpus
schematic outputs above hide it: both sides simulate the same input. Point each data dir at its
own side of the standard gate instead, by symlinking every `<gate>/<slot>/schematic/<owner>/<repo>/<file>/snap.json`
to `<DATA_DIR>/results/outputs/schematic/<owner>/<repo>/<file>.json` (quick_200 repos only;
`results/v30x_w3_gate_aux/so/` is the Wave 3 instance). Differences are then expected: adjudicate by
mapping each differing report to its schematic unit's budget label (every one must be a moved,
explained unit), and treat any runner FAIL / timeout on the candidate side as a finding (Wave 3:
KH-676, a zero-step DC sweep that took one file past the 60 s cap).

### 26m. Product text oracle (`tools/check_refactor.py snapshot` / `text-compare`)

The product's own refactor oracle renders every `--text` / `--help` / JSON / summarize artefact over the
harness fixtures and compares the two trees byte-for-byte. The maintainer captures the round's baseline
(`<ARC>/roundN/text-baseline-rN`) over a PINNED harness fixture export, `/tmp/harness-pin/tests/fixtures`
(= `git archive 7abf547b4a6 tests/fixtures`, verified identical 2026-10-24). Snapshot with THAT tree, not the
live `tests/fixtures`:

```bash
cd <candidate clone> && python3 tools/check_refactor.py snapshot --fixtures /tmp/harness-pin/tests/fixtures --product <candidate clone> --out <scratch>/rN-cand
python3 tools/check_refactor.py text-compare --allow <ARC>/roundN-text-allow.json <ARC>/roundN/text-baseline-rN <scratch>/rN-cand   # OK (776 artefacts, k allowed differ)
python3 tools/check_refactor.py text-compare <ARC>/roundN/text-baseline-rN <scratch>/rN-cand                                        # FAIL listing exactly the allowed names
mkdir -p <scratch>/rN-base && git -C <candidate clone> archive <base sha> | tar -x -C <scratch>/rN-base
python3 tools/check_refactor.py snapshot --fixtures /tmp/harness-pin/tests/fixtures --product <scratch>/rN-base --out <scratch>/rN-base-snap
python3 tools/check_refactor.py text-compare <ARC>/roundN/text-baseline-rN <scratch>/rN-base-snap                                   # OK, no allow list
```

The live fixture tree fails for two harness-side reasons that are not product deltas (round 9, first
attempt): every fixture added since the pin shows as `EXTRA in candidate` (the `ko001` pcb alone = 112
artefacts), and every artefact that embeds the fixture path (gerber `directory`, kh418 manifests) differs by
the path prefix. Run the no-allow compare as well and check that its FAIL list equals the allow list by
name; run the base side with no allow list. Keep both logs under `results/<gate>_aux/text_oracle.log`.
Any analyzer invoked with the product clone as cwd and no `-o` writes `analysis/capability_mode.json`
into the clone and dirties it (26i preflight); run the product's own `tools/tests` from the harness cwd
or delete the sidecar afterwards.

### 26n. Very large output-changing rounds (tens of millions of deltas)

The comparator (`run_modes` in the gate, `compare_snap_trees.py`) holds every delta in memory and
writes them all (TH-096). Wave 3 (`004bba5..d2b9e72`, ~36 M strict deltas) drove the gate's 32
comparator workers to ~67 GB with swap rising; the run was stopped by hand after phase B (the snap
trees were complete). Before a round you expect to be large, sample it: run `compare_strict` on ~150
random moved units of the first finished analyzer and multiply out. Watch `free -m` once phase B
ends, and if memory runs away stop the gate's process group (`kill -TERM -<pid>`; the trees stay).

Interim verdict path until TH-096 is fixed: `results/v30x_w3_gate_aux/stream_budgeted.py GATE_DIR
BUDGET OUT_PREFIX --jobs 8` runs the same `compare_strict` / `evaluate_budget` per unit and keeps
counts only (summary, claimed counts / units per class, residual units, verdict with the ruling-R3
zero-compared rule), plus a `units.jsonl` of per-unit labels for `class_summary.py`. It is valid only
when no budget class carries `unit_bound` or `expected_magnitude` (those aggregate across units).
Record it as the verdict and say in the reply that the in-gate report was not produced.

### 26o. Legacy `.sch` connectivity oracle (shipped KiCad-5 netlists)

kicad-cli 10 loads legacy `.sch` files with zero symbols, so the kicad-cli oracle cannot check
KiCad-5 designs. Many corpus projects ship the `<stem>.net` KiCad 5 wrote beside the root sheet; it
is ground truth when its ref set equals the analyzer's (otherwise it is stale). The comparison runs
straight off both gate trees, no reruns: for every legacy `snap.json` whose source has a sibling
`.net`, parse the netlist (KiCad 5 writes unquoted `(name GND)`, which `regression/netlist_oracle.NET_RE`
misses; the product's `oracle-scripts/legacy/tools/netparse.py` handles both) and compare with
`regression.netlist_oracle.compare`. Report clean boards / split rows / merged rows per side and
list every board that gets worse (Wave 3: 2,233 fresh boards, clean 100 → 1,855; six worse → KH-677;
`results/v30x_w3_gate_aux/legacy_oracle.json`).

For a wave that changes connectivity, run both oracles over the two gate trees, no analyzer reruns:
`results/v304_w12e_gate_aux/oracle_ab.py cli UNITS OUT` (kicad-cli export of the `.kicad_sch` units the bus or
hierarchy commits moved) and `oracle_ab.py legacy OUT` (this step). Both take about a minute and answer what a
judge cannot: whether a moved net is right. `root_check.py` there does the same for added errors on a sheet read
alone, against the read of a sheet that holds it.

### 26p. Before proposing a CI pin

Product CI clones the harness at a pinned SHA and runs `unit or offline_contract` on a runner
without ngspice, pdftotext or kicad-cli unless the job installs them. Before naming a pin, run the
two tiers against the product commit the pin will serve with those tools removed from PATH
(symlink every other PATH binary into a scratch dir and use it as PATH), and check pytest's
**exit code**, not the summary line: the root conftest fails a session with unlisted skips in the
required tiers after the summary prints. A tool-gated test must be listed in
`tests/known_skips.json` with reason `external tool: <tool> not installed` (TH-098); a usage error
must not depend on a tool being present (TH-097). A pin that re-keys baselines (scan coverage,
test adoptions) is valid only for product bases at or after the gated candidate.

A pin that adds strict-xfail or skipping contract tests needs them in the next ledger's `contract`
group (kind `xfailed` / `skipped`): run `tests/contract` with `--junitxml` against the candidate
**with tools on PATH** (tools off PATH adds tool-gated skips, which are not debts) and check
`tools/baseline_ledger.py check --ledger <new> --junit <xml>` exits 0. A pin that adds files under
`tests/fixtures/` also grows the product's fixture oracle (`check_refactor.py` reads the whole
pinned tree): run `check_refactor.py quick --fixtures <git archive of the pin's tests/fixtures>`
from an export of the candidate and expect rc 0 before naming the pin.

### 26q. Multi-commit output-changing waves: commit-bound judge

A product budget is path-level and first-match, so it cannot show that a moved record belongs to
the commit that claims it. Run the gate with an empty draft budget (`--kind output-changing`), then
locate and judge every moved record. The current tools are in `results/v303_w12h_gate_aux/` (Wave
12h, `judge12h.py`; earlier versions in the 12b / 12c / 12d / 12d-3 aux dirs):

1. `step/sKK/skills` = `git archive <commit> skills` per range commit, `step/commits.txt` = `k sha`.
2. `moved_units.py ANALYZER OUT.jsonl` per analyzer, then `stepwise.py ANALYZER OUT.jsonl --jobs 16`:
   per unit, bisect the range (only located steps are kept, gzipped). Every unit must end at the gate
   candidate (`end_ok`); a step that fails to run is a run failure, not a change.
   Commits that touch no analyzer file are left out of the bisect; when the last commit is one of
   them, the bisect ends at the last one that is not.
3. `judge12d.py ANALYZER PREFIX`: each located step must be claimed by a class whose task's commits
   (or the class's own `commit`) include that step, by kind, rule and top-level key. Rollups and
   derived blocks ride with a claimed record of the same unit-step; chained analyzers fall back to
   "downstream of the claimed input step". The loose tier (`~class`) counts records whose class names
   the commit and key but not the record kind or field. Report it separately.
4. `audit_paths.py ANALYZER OUT.json`: lists the strict claims that match a class only by top-level
   key, and groups the loose tier by step and field. Read every group. A 0-residual judge is not
   the verdict until those groups are read. The audit must read the budget's `added_at_close`
   classes too, and treat `<rail>` / `<net>` / `*` path segments as wildcards (rail names hold dots).
5. The standard profile pairs plain PCB snaps, so cross checks that need track data (TW-001, DP-005,
   CC-001, NR-001) never run there. When the product's chained A/B used `--full` PCB outputs, measure
   cross the same way: the gate's schematic snaps + the corpus `results/outputs/pcb/` outputs on
   the moved schematic units (12d-2: `results/v303_w12d2_gate_aux/cross_full_ab.py`). Units with no
   PCB stay in the std lane. Approximate-count emc SEED locks also move with the PCB input mode.
   When the range changes cross or EMC code itself, also run the boards whose schematic does not move
   (`cross_full_ab.py --units`, `results/v304_w13c_gate_aux/`): rules can move there too.
6. Lock previews: measure them yourself on the gate's moved units at the tip (`lock_preview.py`,
   emc / thermal keyed by the schematic unit), then attribute each flip to its step
   (`lock_by_step.py`, which evaluates the assertion on the stepwise snapshots). A product preview
   made at an intermediate commit misses later commits' flips, and one keyed by board finds no emc
   sets (12h: 2,108 std / 572 fc BE-002 flips at the last fix commit, reported as 0). Product-only
   rows on units the base -> tip gate does not move are usually transients: evaluate them at the
   step the product measured (`probe_prefix.py`).

Map the budget's task numbers to integrated SHAs by subject (`task_commits.py`) when lanes were
cherry-picked without `-x`.

### 26r. kicad-cli as an oracle: name the binary

More than one KiCad can be installed side by side (`kicad-cli`, `kicad-cli-<version>`,
`kicad-cli-nightly`), and plain `kicad-cli` changes when the box is upgraded. Patch releases can
change what an export shows: 10.0.9 reads a duplicated mandatory field differently from 10.0.8
(KH-1572) and reports two DRC checks differently.

- The reference is KiCad 10.0.9 (the first of two properties for one field wins, as in KiCad 11).
  Run the golden boards with `python3 regression/run_netlist_oracle.py --all`, after checking that
  `kicad-cli version` says 10.0.9; otherwise name the binary with `--kicad-cli`. The report names
  the binary and its `version`; keep that line with the result.
- Record the binary and its `version` output beside every other kicad-cli export (netlist, BOM,
  DRC), and write the full command in a fixture's README, options included.
- Comparing two versions: freeze the input tree, export each version twice to get the run-to-run
  noise, and class every difference beyond it by the KiCad commit behind it. DRC needs about ten
  runs per version on the boards that differ: a count or an exclusion can flip between runs of one
  version. Compare DRC counts and positions, not the items a violation names.
- A netlist set built from project roots misses schematics without a `.kicad_pro`; measure the
  corpus reach of a reading change with a source scan.

## Checklist 27: Era bump for a new analyzer era (v3.0 and beyond)

When the analyzer ships a new era with material detector behavior changes,
follow this sequence to roll the harness forward.
Spec: `docs/superpowers/specs/2026-05-16-a8-schema-era-tagging-design.md` §3.7.

### 27a. Hand-curate gating notes for the new era

Create `regression/_v30_gating_notes.json` (or `_v{N}_gating_notes.json`)
mirroring the structure of `_v14_gating_notes.json`. One entry per detector
literal that changes in the new era. Each value is a one-line human-readable
gating summary.

### 27b. Run discovery against the new analyzer source

```bash
export KICAD_HAPPY_DIR=/home/aklofas/Projects/kicad-happy
python3 tools/discover_versioned_detectors.py \
    --era v3.0 \
    --gating-notes regression/_v30_gating_notes.json
```

This writes `regression/v30_changed_detectors.json`. Discovery fails loudly
if any gating-notes key references a detector that does NOT appear at any
`schema_era="v3.0"` emit site — catches typos and renames.

Since round 8 the walk covers every `skills/*/scripts` tree (EMC emits carry the era too) and
resolves three shapes the keyword scanner cannot: EMC's positional
`_make_finding(category, severity, rule_id, …, schema_era="v3.0")` (detector `emc_<category>`;
the scanner keeps the site unresolved for coverage but records its era), `Det.<ENUM>` detector
attributes, and dict-literal findings with literal `detector` / `rule_id` / `schema_era` keys
(RS-001 / PP-001). A site whose `rule_id` is a variable (the UC-001..003 spec table in
`system_analyses`) still lands in `unresolved_sites`; its detector is discovered through its
other sites, only the rule list is short. Point `KICAD_HAPPY_DIR` at the CANDIDATE clone, not
the worktree.

### 27c. Bump `CURRENT_SCHEMA_ERA` in `regression/schema_era.py`

```python
CURRENT_SCHEMA_ERA = "v3.0"
KNOWN_ERAS = ("pre-v1.4", "v1.4", "v3.0")   # v3.0 is already present; this step only moves CURRENT
```

KNOWN_ERAS is append-only — never remove old values. Run the module unit
tests (`python3 -m pytest tests/test_schema_era_module.py tests/test_schema_era_required.py`) to confirm;
two of them pin the current era and move with it.

`era_filter` is strict equality (`schema_era == CURRENT` or untagged): after the bump every
assertion still stamped with the OLD era drops out of default mode, not only the freshly
tagged ones. Before the bump, count them (`rg -c '"era": "v1.4"' reference --glob '*.json'`
— 27,538 SEED/STRUCT, 0 curated, at the round-8 relock) and make sure the relock reseed
replaces them; re-stamp any curated lock that still passes at the new era rather than letting
the filter retire it.

### 27d. Identify repos where assertions fracture against new analyzer output

```bash
python3 regression/run_checks.py --cross-section quick_200 --era all 2>&1 | grep FAIL
```

Run with `--era all`: after 27c, default mode already hides assertions still stamped with
the old era, so only an all-era run shows their fractures. Failures should concentrate in the v3.0-changed-detector set. Anything outside
that set is a true regression and must be investigated separately before
proceeding.

### 27e. Tag pre-v3.0 assertions, then re-seed affected repos

```bash
# Tag the OLD-era assertions whose detector is in the NEW changed set:
# selection registry = new era, stamped value = old era (TH-057 / A4 fix —
# the old single --schema-era flag selected the old set by mistake).
python3 regression/tag_assertions.py --select-era v3.0 --stamp-era v1.4 --dry-run
python3 regression/tag_assertions.py --select-era v3.0 --stamp-era v1.4 --apply

# Re-seed each failing repo at the new era.
python3 regression/seed.py --repo X --schema-era v3.0
python3 regression/seed_structural.py --repo X --schema-era v3.0
```

`tag_assertions.py` is idempotent, skips already-tagged assertions unless
`--force`, and exits 2 (touching nothing) when the selection registry is missing.

### 27f. Hand-annotate `bugfix_registry.json` entries

For each registry entry whose `assertions[].check.detector_filter` is in
the v3.0-changed set, add:
- `first_appeared_era: "v1.4"`
- `corrected_era: "v3.0"`
- `migration_note: "<short rationale>"`

When a BUGFIX lock that 27e stamped with the old era is later re-anchored to
new-era output through the registry, `generate_bugfix_assertions.py` keeps the
old `schema_era` on the updated record and prints `! <id> keeps schema_era=...`;
re-stamp that record with `tag_assertions.py` or drop its `schema_era`,
otherwise default `run_checks.py` keeps skipping the corrected lock.

### 27g. Verify regression baseline shift

```bash
PYTHONHASHSEED=0 python3 regression/run_checks.py --cross-section quick_200 --era all
PYTHONHASHSEED=0 python3 regression/run_checks.py --cross-section quick_200
```

Run both after re-seeding and investigate failures against the recorded baseline.
Default mode excludes assertions whose stored era differs from `CURRENT_SCHEMA_ERA`;
re-seeded current-era assertions stay included. Compare the actual totals rather than
assuming the backfill's `Tagged` count is the difference.

### 27h. Record the era-update commits

Use five commits covering infrastructure, read-side filtering, write-side stamping,
assertion backfill with RUNBOOK updates, and public documentation.

---

## Quick reference: Common commands

| Task | Command |
|------|---------|
| Run all schematic analysis | `python3 run/run_schematic.py --all --jobs 16` |
| Run all assertions | `python3 regression/run_checks.py` |
| Run assertions for one type | `python3 regression/run_checks.py --type schematic` |
| Run assertions for one repo | `python3 regression/run_checks.py --repo {owner/repo}` |
| Check assertion staleness | `python3 regression/check_staleness.py` |
| Cross-analyzer consistency | `python3 validate/cross_analyzer.py --summary` |
| Mutation test effectiveness | `python3 validate/mutation_test.py --repo X --type schematic` |
| Detector coverage matrix | `python3 tools/coverage_detector_map.py` |
| Detector field dashboard | `python3 validate/detector_dashboard.py` |
| Upstream change impact | `python3 tools/detect_changes.py` |
| Generate change-impact map | `python3 tools/detect_changes.py generate-map` |
| Schema drift detection | `python3 validate/validate_schema.py auto-seed` |
| Schema inventory scan | `python3 validate/validate_schema.py scan` |
| Negative assertion preview | `python3 regression/seed_negative.py --all --dry-run` |
| DigiKey constant check | `python3 validate/verify_constants_online.py --dry-run` |
| Health report + log | `python3 tools/generate_health_report.py --log` |
| Reset health baseline | `python3 tools/generate_health_report.py --reset-baseline "reason"` |
| Prune stale seed assertions | `python3 regression/seed.py --all --type {type} --prune-stale` |
| Audit bugfix paths | `python3 regression/audit_bugfix_paths.py` |
| Required test tiers (`unit` + `offline_contract`, see `pytest.ini`) | `KICAD_HAPPY_DIR=<product> .venv/bin/python -m pytest -m "unit or offline_contract"` |
| Unit tier only | `python3 run_tests.py --unit` |
| Unit tests (tier filter; `--tier all` = `--all-tiers`) | `python3 run_tests.py --tier unit\|online\|all` |
| Re-seed assertions | `python3 regression/seed.py --all --type {type}` |
| Promote to reference | `python3 regression/promote.py --repo {repo} --apply` |
| Assertion check via entry point (run_checks only) | `python3 harness.py validate` |
| Quick assertion check | `python3 harness.py validate --cross-section smoke` |
| Bugfix assertion reconcile | `python3 regression/generate_bugfix_assertions.py` (dry-run) then `--apply` |
| Bugfix coverage audit | `python3 regression/audit_bugfix_coverage.py` |
| Findings drift | `python3 regression/drift.py --repo {repo}` |
| Finding refresh | `python3 regression/refresh_findings.py` |
| Assertion metrics | `python3 regression/assertion_metrics.py summary` |
| Full corpus run | `python3 harness.py run --all` |
| Smoke corpus run | `python3 harness.py run --smoke` |
| What-if sweep | `python3 $KICAD_HAPPY_DIR/skills/kicad/scripts/what_if.py analysis.json R5=4.7k` |
| Diff two outputs | `python3 $KICAD_HAPPY_DIR/skills/kicad/scripts/diff_analysis.py base.json head.json` |
| Thermal analysis | `python3 $KICAD_HAPPY_DIR/skills/kicad/scripts/analyze_thermal.py -s sch.json -p pcb.json` |

## Key file locations

| File | Purpose |
|------|---------|
| `CLAUDE.md` | Machine instructions (not git-tracked) |
| `RUNBOOK.md` | This file — operational checklists |
| `ISSUES.md` | Open bugs (git-tracked) |
| `FIXED.md` | Closed bugs with details (git-tracked) |
| `status.md` | Batch history, corpus stats (git-tracked) |
| `TODO-v1.4-roadmap.md` | Improvement ideas and status (local, not tracked) |
| `reference/` | Known-good baselines + assertions (git-tracked) |
| `results/outputs/` | Current analyzer outputs (git-ignored) |
| `results/outputs/{type}/_timing.json` | Per-type timing data |
| `results/outputs/{type}/_aggregate.json` | Per-type summary stats |
| `reference/smoke_pack.md` | Curated repos for `--smoke` mode |
| `reference/health_log.jsonl` | Health metric history |
| `reference/health_baseline.json` | Health report comparison baseline |
| `reference/constants_registry.json` | Hardcoded constant audit |
| `reference/equation_registry.json` | Equation tracking registry |
| `reference/schema_inventory.json` | Output field inventory |
| `regression/bugfix_registry.json` | KH-* issue to assertion mapping |
| `~/.claude/projects/.../memory/` | Agent memory files (cross-session context) |
