# Issue Tracker

Single source of truth for kicad-happy analyzer bugs (KH-*) and test harness
issues (TH-*). Contains enough detail to resume work with zero conversation
history. Enhancements and features are tracked in `TODO-v1.3-roadmap.md`
in each repo, not here.

> **Protocol**: When fixing issues, remove them from this file and add to FIXED.md in the
> same session. See README.md "Issue tracking protocol" for full details. Closed issues
> with root cause and verification details are in [FIXED.md](FIXED.md).

> **Reporting guidelines for Level 3 subagents**: Root cause descriptions must cite
> specific function names and line numbers, not just file names. When claiming code
> "doesn't check X", trace the actual code path for the repro input and show which line
> returns the wrong result — don't infer from the symptom what the code must be doing.
> Common pitfalls:
> - Code checks the right field but matches the wrong strings (KH-213: checked keywords
>   for `p-channel` but actual keywords contain `PMOS`)
> - Code has the right pattern but wrong format (KH-209: matched `Vnn` but not `nnVn`)
> - Fix exists but callers bypass it (KH-212: KH-153 fix requires `component_type` param
>   that callers don't pass)
> - Transforms are applied but decomposed wrong (KH-207: `compute_pin_positions` runs but
>   matrix→angle extraction is mathematically incorrect)
>
> Include in every report: (1) the function name and line number that produces the wrong
> result, (2) the actual input values from the repro file, (3) what the code returns vs
> what it should return.

Last updated: 2026-12-25

---

## Numbering convention

Issue numbers are **globally unique and never reused**. Before assigning a new
number, check both ISSUES.md (open) and FIXED.md (closed) for the current
maximum. Next KH number: **KH-1675** (KH-1620..1674 filed 2026-12-25 by the harness from the product's v3.0.4 Wave 12e handoff and its own gate; KH-1573..1619 filed 2026-12-22 by the harness from the product's v3.0.4 rulings handoff (N-a..N-e = KH-1573..1577; KH-695 split = KH-1578..1588) and its Wave 13a filings; KH-1572 filed 2026-12-21 by the harness from the KiCad 10.0.8 → 10.0.9 comparison (v3.0.4 kickoff ask 2(b)) — 10.0.9 keeps the first of two properties that claim a mandatory field name, we keep the last; KH-1567..1571 filed 2026-12-20 by the harness from the product's v3.0.4 fork survey (`forks/kh-filings-forks.md` N1-N5, user-approved), each checked at `84dd153f` (KH-1569 by code read); addenda on KH-704, KH-1452, KH-1453, KH-1480 and KH-1560 from the same list; KH-1554 ruled in scope for v3.0.4; KH-1552..1566 filed 2026-12-20 by the harness from the product's v3.0.3 README-search and soak 14/15 candidate lists (`12k/kh-candidates-readme.md`, `12k/soak-14-15.md`), each verified on code and corpus copies; KH-1566 is a side find; KH-1550 / 1551 filed 2026-12-19 by the harness from the RC1 check §1 A/B: capped lists in file order, KiCad 11 rule constraint types; KH-1546..1549 filed 2026-12-19 by the harness from the KiCad 11 RC1 check netlist oracle: slack bus pairing (KiCad 10 reading) and three RC1 connectivity changes (point on a wire interior, local vs global label name, bus-named wire label), target v3.0.4; KH-1545 filed 2026-12-19 by the harness from the KiCad 11 RC1 check (bus-alias member naming an alias, `alias-member-names-alias`, atlas-electronics x2), target v3.0.4; KH-1544 filed 2026-12-19 by the harness from the product's KiCad 11 RC1 check §4 (rule-area variant overrides, `rule-area-variant-override`), synthetic repro, target v3.0.4; KH-1543 filed 2026-12-19 by the harness from the KiCad 11 RC1 fixture re-run (sheet-symbol DNP rule area, `k11-sheet-rule-area-dnp`), target v3.0.4; KH-1538..1542 filed 2026-12-18 by the harness from the product's v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4, found by the CHANGELOG pass), each checked at `52746413`; `K/` in those entries is the product's `.superpowers/sdd/2026-12-08-v3.0.3-wave12d-3/12k/`; KH-1525..1537 filed 2026-12-18 by the harness from the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A, B; user placement ruling 2026-12-18), each checked at `a7ede805` by the harness; folded: `pu001-int-suffix-supply-name` into KH-1493, `pnp-bottom-rotation-convention` into KH-704; `G/` in those entries is the product's `.superpowers/sdd/2026-12-16-github-triage/`; KH-1494..1524 filed 2026-12-13 by the harness from the v3.0.3 Wave 12h handoff, each checked at `a7ede805` by read-only agents: KH-1494..1496 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12h.md` (A, B; 6 folded into existing KHs, 2 not filed); `H/` and `O/` in those entries are the product's `.superpowers/sdd/2026-12-08-v3.0.3-wave12d-3/12h/` and its `oracle-scripts/`, `C/` the product's close scratch `/tmp/claude-1000/w12h-close/` (may be gone); KH-1454..1493 filed 2026-12-11 by the harness from the v3.0.3 Wave 12d-3 handoff, each checked at `16113275` by read-only agents: KH-1454..1457 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12d-3.md` (A, B; 8 folded into existing KHs) and two harness finds (KH-1492..1493); `W3/` and `E/` in those entries are the product's `.superpowers/sdd/2026-12-08-v3.0.3-wave12d-3/` and its `runs/close-records/`; KH-1450..1453 filed 2026-12-08 by the harness from the product's 12d-2 acceptance §7: GitHub #71 / #72 / PR #73 deferrals, target v3.0.4; KH-1388..1449 filed 2026-12-08 by the harness from the v3.0.3 Wave 12d-2 handoff, each checked at `02768499` by read-only agents: KH-1388..1390 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12d-2.md` (A, B; 7 duplicates folded into existing KHs) and five harness-filed residues (KH-1445..1449); `D/`, `W2/` and `X/` in those entries are the product's `.superpowers/sdd/2026-11-19-v3.0.3-wave12d/`, `.superpowers/sdd/2026-11-24-v3.0.3-wave12d-2/` and `.claude/worktrees/v3.0.x-dev/.superpowers/sdd/2026-11-24-v3.0.3-wave12d-2/`; KH-1340..1387 filed 2026-11-24 by the harness from the v3.0.3 Wave 12d handoff, each checked at `a9d11680` by read-only agents: KH-1340..1345 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12d.md` (A, B; 6 duplicates folded into existing KHs) and two harness finds (KH-1386, KH-1387); `D/` and `X/` in those entries are the product's `.superpowers/sdd/2026-11-19-v3.0.3-wave12d/` and `.claude/worktrees/v3.0.x-dev/.superpowers/sdd/2026-11-22-v3.0.3-wave12d/`; KH-1339 filed 2026-11-19 from the 12c constants check, product-confirmed; KH-1285..1338 filed 2026-11-19 by the harness from the v3.0.3 Wave 12c handoff, each checked at `ea5f7fd1` by read-only agents: KH-1285..1287 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12c.md` (A, B; 5 duplicates folded into existing KHs) and two harness finds (KH-1337, KH-1338); `D/` and `X/` in those entries are the product's `.superpowers/sdd/2026-11-17-v3.0.3-wave12c/` and `.claude/worktrees/v3.0.x-dev/.superpowers/sdd/2026-11-17-v3.0.3-wave12c/`; KH-1195..1284 filed 2026-11-17 by the harness from the v3.0.3 Wave 12b handoff; KH-1195..1284 filed 2026-11-17 by the harness from the v3.0.3 Wave 12b handoff, each checked at `7ed10f3e` by read-only agents: KH-1195..1207 fixed in the range and filed straight to FIXED.md, the rest open from `kh-filings-wave12b.md` (A, B), survey-H section 3 (H1-H3, H5, H7-H9) and one harness find (KH-1284); `E/` and `D/` in those entries are the product's `.claude/worktrees/v3.0.x-dev/.superpowers/sdd/2026-11-16-v3.0.3-wave12b/` and `.superpowers/sdd/2026-11-16-v3.0.3-wave12b/`; KH-1175 filed 2026-11-16 by the product; KH-1176..1194 filed 2026-11-16 by the harness from the v3.0.3 Wave 12a handoff, each verified at `08879e2d` / `f254cb23` (KH-1176..1178 and KH-1193 fixed in the range, filed straight to FIXED.md; KH-1193 was a regression inside the range, reverted at `f254cb23`; KH-1194 split from KH-805); KH-1122..1137 filed 2026-11-15 from the product's v3.0.3 triage survey at `6b9767e1` — SPICE sources typed varistor, VM-001 multi-supply ICs, DP-001 untyped-pair default, #50 net ties (power_budget, rail voltages), single-layer fill_ratio > 1, ES-002 without a ground pad, KiCad 10 project bus aliases / rounded-rect outlines / rule-area flags / backdrill knockouts, KiCad 11 footprint `(transform)` (HIGH) / ellipses / pin-to-pad maps / escaped stacked pins / variant `symbol_override`; KH-1138..1174 split the same day from the umbrellas KH-674 (13), KH-710 (12) and KH-495 (12); KH-364 merged into KH-751; KH-915 / 906 / 981 / 1071 / 437 / 634 closed and KH-328 / 855-857 / 859-861 moved to the roadmap, see FIXED.md; KH-1109..1121 filed 2026-11-15 by the harness from SacMap rev2 soak runs 12 + 13 at the v3.0.2 release `2c645996` (product report), each verified by code read at `365aea94` — lifecycle PN stderr, multi-MPN part numbers (KH-970 residue), capability_mode legacy index (KH-458 residue) and platform, offline lifecycle trust (MEDIUM), silkscreen completeness without a finding, cross_verify logo orphans, fab gate `--analysis-dir`, summarize_findings stray JSON, reworded deep-review diff, previous-run choice, PM-002 by-design, DC-002 per-IC (LOW-MEDIUM); addenda on KH-430, 1042, 716, 661, 971, 973, 896, 1107, 495, 432, 428, 968, 930, 969; KH-1108 filed 2026-11-13 from the product's v3.0.2 Wave 11e handoff (junction-load pin-type trust + RC direction when the far end is the source); KH-1103..1107 filed 2026-11-13 by the harness from the product's v3.0.2 Wave 11d handoff (CHANGELOG accuracy pass), each re-read at `206403e8`: export_issues Markdown gaps, two tools' `--output` stream writes, NCP1117 order codes read as 1.25 V (MEDIUM), balanced merge conflicts with no diagnostic, LC-004 no-answer vs no-match; KH-1080..1102 filed 2026-11-13 by the harness from the v3.0.2 Wave 11c handoff, each verified at `db551674` (KH-1088 / KH-1089 fixed in the range, filed straight to FIXED.md); KH-1073..1079 filed 2026-11-11 by the harness from the product's TH-109 rulings, each re-verified by re-running the analyzer at `6138b126` — keyword-only regulators on uncached KiCad 5 libraries, discrete ORing / backfeed diodes in no detector, TVS keyword gaps (SMF/SM6T/SM712, MEDIUM), the HX711 regulator dropped by the op-amp/ADC exclusion, ESD-array `clamp_net` null, buzzer driver on the other pin, I2C pull-ups through 3-pad solder jumpers (MEDIUM); KH-1070..1072 filed 2026-11-11 from the TH-109 triage — `kicad_version` unknown without `generator_version`, BUZ11 FETs missing from transistor circuits, `single_pin_nets` duplicate `nets` key; KH-1068 / 1069 filed 2026-11-08 from the KH-755 / KH-480 closure reads — schematic-only DNP connectors, machine-dependent failed-run diagnostics; KH-1040..1067 filed 2026-11-08 by the harness at the product v3.0.2 Wave 11b-2 gate (unreleased, candidate `6138b126`) — the handoff's new-KH slugs, the ruled `es001-dnp-protection` slug its list dropped, and two residues found verifying the KH-573 / KH-713 closures, each claim re-read at the candidate; KH-1039 filed 2026-11-07 on the user's Wave 11b-1 ruling — no annotation for a duplicate `Value` property, the Eagle-import hidden empty copy that KiCad 10 reads; KH-994..1038 filed 2026-11-07 by the harness at the product v3.0.2 Wave 11b-1 gate (unreleased, candidate `f53d107e`) — the handoff's new-KH slugs plus the survey asks it dropped, each claim re-read in the candidate with probes and corpus snaps (several corrected: legacy `.sch` runs no system-level analyses, every GOST `VD`/`VT` reference typed varistor, MIC2305x dropped by a "load switching" substring, RM-DET `sma` matching `*_Small`), plus two false VM-001 adds from the gate and three closure residues; addenda on KH-925 (x3), KH-447, KH-654; 46 entries FIXED in Wave 11b-1 (KH-993 on the harness release-gate rerun), 16 partly fixed with addenda, see FIXED.md; KH-993 filed 2026-11-06 by the harness from the release-gate `RealPlaywrightTest` run at `a8207138` — the browser fallback never saves a direct PDF, Wave 11b list; KH-991 / KH-992 assigned FIXED-direct 2026-11-06 from the Wave 11a handoff — Windows CRLF stdout, JLCPCB translator LCSC part number, see FIXED.md; KH-980..990 filed 2026-11-06 by the harness at the product v3.0.2 Wave 11a gate (unreleased, candidate `5510006a`) from the handoff's new-KH list, each claim re-read in the candidate with probes — thermal extraction reader, `analysis.output_dir` containment, trusted-model `.end`, NaN/bool voltage overrides, lifecycle `X7R, 50V` split, Deep Review `not_found` fallback, `find_extraction` underscore collision, SPICE fetcher own lookup, NaN quality trust, VM-001 open-drain status pins, Action ordered-list lead; the `.kicad_dru` candidate is a KH-924 addendum (comma decimals refuted), the ground-name candidate a KH-925 addendum; KH-329..970 (83 entries) FIXED in v3.0.2 Wave 11a, see FIXED.md; KH-634 / 647 / 906 / 965 claimed fixed but partly fixed, KH-482 / 495 / 496 / 554 / 559 / 743 / 805 / 872 / 914 / 924 / 973 partly fixed as declared, addenda on each; KH-974..979 filed 2026-11-06 from the product's v3.0.2 survey candidates, each verified by the harness at `4c2a0d6` (the LTspice/Xyce exponent crash is a KH-743 addendum, the corpus capability sidecars a KH-793 addendum); KH-968..973 filed 2026-11-06 by the harness from SacMap rev2 soak run 11 at the v3.0.1 release `7d9d4d9f`, each verified by code read there — footprint keepouts never read, GP-001 per-net 95 % threshold without gap location, lifecycle MPN-only search, XV-004 blank-MPN / distributor-PN sub-cases, silent capability-loss diagnostics umbrella, `diff_analysis` tool-version grading and missing gerber / cross_analysis diffs; addenda on KH-433, KH-930, KH-462; KH-967 filed 2026-11-06 from the product ruling on the Wave 10b gate — `<n>V<n>_N` split rails read positive, verified in the candidate; KH-957..966 filed 2026-11-05 by the harness at the product 3.0.x Wave 10b gate (unreleased, candidate `2abc8496`) from the handoff's new-KH list, each claim re-read in the candidate — PM-001 ignores `drc_exclusions` (the handoff's graze-tolerance cause refuted: 0.119 mm overlaps) and both-layer tie order, duplicate courtyard outlines without `malformed_courtyard`, RP-001 power / high-speed classifiers, VS-001 branch disagreement (vias but no ground via), RP-002 `ran: true` without coverage, pin-only regulator outputs leaving `rail_voltages`, power-budget LDO sign guard, `VSS*` as ground for EN, DFM vs market-inferred IPC class, op-amp dead-output gain error (the 0.00 dB half refuted: deliberate below-minimum demotion); KH-947..956 filed 2026-11-05 by the harness at the product 3.0.x Wave 10a gate (unreleased, candidate `e60d03b5`) from the handoff's new-KH list, each claim re-read in the candidate — nested `.kicad_dru` bound ignored, `analysis: null` / non-string power_rails patterns, BOM-prefixed config, `RecursionError` at ~45 JSON loads, `--v14` null pin, Deep Review split exponent, SPICE LCSC `mfr`, Action residue, fab gate text, lazy `kicad_core.executables` import; addenda on KH-924 (nested condition) and KH-910 (still present); KH-915..946 filed 2026-11-04 by the harness at the product 3.0.x Waves 9b + 9c gate (unreleased, candidate `8c42799`) from the handoff's new-KH list, each claim re-read in the candidate — KH-920 filed FIXED-direct (load switches typed LDO, see FIXED.md) and KH-946 its open residual (dual-switch pin pairing); KH-912..914 filed 2026-11-03 by the harness at the product 3.0.x Wave 9d (docs) gate (unreleased, candidate `389fbd5`) from the handoff's new-KH list, each re-read in the candidate — gerber X2 docstring, unverified gerber version rows, raw `<MPN>` schema / provider text; KH-904..911 filed 2026-11-03 by the harness at the product 3.0.x Waves 9a + 9e gate (unreleased, candidate `6009004`) from the handoff's new-KH list, each claim re-read in the candidate — SPICE model-manifest reset, silent stale for PDFs outside `datasheets/`, `load_manifest` FIFO, abandoned download thread, LTspice/Xyce metadata, Action Top Risks severity, `test_cache_reader` isolation, deep-review partial pin names; KH-870 FIXED in 3.0.x Wave 9a, see FIXED.md; KH-895..903 filed 2026-11-03 by the harness on the product's request from SacMap rev2 soak run 10 at `07b7fb1` (v3.0.0 release base), each verified by code read at `07b7fb1` and v3.0.x-dev `5687ee1` — TE-001 touch pads, lifecycle `sources_available`, LC-007 contradiction, LC-004 multi-MPN wording, report-section gate, SPICE simulator version, two run ids, `power_domain` warning dedup, SKILL.md migration note; KH-894 filed 2026-11-03 by the harness on the product's request after the Wave 8c + 8b acceptance — supply-rail recognition by name only, su-pcb decoupling → rc_filter under KH-800's KiCad names; KH-867..893 filed 2026-11-03 by the harness at the product 3.0.x Wave 8c + 8b gate (unreleased, candidate `0efc012`) — KH-867..873 from the 8c handoff (other `--output` CLIs, `/dev/` link write-through, raw pipeline cache reads, PDF FIFO hash hang, Windows identity fallback, wrong-part `ok` refresh, Windows replace-onto-open-file), KH-874..892 from the 8b handoff (bus members as naming candidates, VM-001 cascade / multi-unit voltage, `4.5V-28V IN` rail, `SCLn`/`SDAn`, legacy and multi-root tie-break, stripline, plain `routing_complete` wording, ferrite `@` / `0R/2A` parsing, HS classifier, split-detection geometry gaps, SW-003 dead note), KH-893 by the harness (text-oracle jlcsearch call); each claim re-read in the candidate; KH-806/791/811/797/807/813 FIXED in 3.0.x Wave 8c and KH-851/820/825/863/850/800/864 FIXED in 3.0.x Wave 8b, KH-795 narrowed to the void half, KH-643 addendum, see FIXED.md; KH-863..866 filed 2026-11-02 by the harness at the product 3.0.x Wave 8a gate (unreleased, candidate `647bc85`) from the handoff's new-KH list, each claim re-read in the candidate — OR-001 angle rounding, EMC limit band edges, the Action's no-op `derating-profile`, what_if no-affected `--output` stdout; KH-818/819/821/822/826/827/828/849/852/853/854 FIXED in 3.0.x Wave 8a, KH-814 narrowed to the schematic / PCB `error` opt-in half, see FIXED.md; KH-829..848 assigned FIXED-direct 2026-11-01 from the product 3.0.x Wave 7 (architecture) close handoff (unreleased, candidate `988d576`) — the range's output-neutral slugs, each landed and closed by its named commit: UTF-8 register sites, dead `NetlistQueries` surface, dead core helpers, unread what-if / thermal / cross inputs, dead provider members, EMC severity-map duplicate, dead datasheet v2 validator / SPICE tables / smoke check, named-pin net / `pin_nets` annotation / S-expression property-decode duplicates, lifecycle derived writer, dead cache / context helpers, run-folder name, verifier helper names, detector netlist inline, lifecycle engine owner, PCB `--schema` thickness / `via_analysis` text, `summarize_findings` help vocabulary, see FIXED.md; KH-659 FIXED in 3.0.x Wave 7, see FIXED.md; KH-849..854 filed 2026-11-01 from the Wave 7 handoff's found-and-not-fixed list (each output-changing) — ~45 more locale-default text sites, ferrite `600R/200mA` parsed as 600 Ω, `(general (thickness))` dropped without `(setup)`, the Action's EMC / thermal "blocking findings" notice (thermal twin added by the harness), LC-007 text naming `lifecycle_audit.py`, undeclared `fix_params`; KH-855..862 filed 2026-11-01 from the Wave 7 deferred-by-ruling list — detector-family move, what-if engine extraction, vendor clients, PCB point-to-segment merge, SPICE kind registry, Action Python runner, `build_connectivity_graph` move (harness patch targets first), Phase 4 exercise script; KH-814..828 filed 2026-11-01 by the harness at the product 3.0.x Wave 6 (docs) gate (unreleased, candidate `c0a8a62`) from the handoff's new-KH list, every claim re-read in the candidate — Action `has-critical` / `findings-count` scope with the retired `voltage_derating` read (MEDIUM), per-CLI output-flag precedence, TW-001 width-table provenance, SPICE extraction-tier key and `meta` mismatch, EMC score after `--severity`, typed-lookup parent-folder cache (Security, MEDIUM, KH-782 residue), microstrip impedance on bulk εr (MEDIUM, output-changing under `--full`), five undeclared PCB envelope keys, silent missing `--config`, Action EMC/SPICE base lanes, Mouser default delay, PCB routing note as a `ValueError` diagnostic, what_if / detector `vref_source` confidence, what_if sweep `±tol` and `--output`; KH-636, 637, 638, 639, 640, 641, 642 FIXED (docs) in 3.0.x Wave 6, see FIXED.md; KH-329 doc halves fixed, entry narrowed to the `--use-cached-scout` traceback; addenda on KH-592 and 554, and on KH-633 in FIXED.md; KH-780..790 assigned FIXED-direct 2026-10-31 from the product 3.0.x Wave 5 handoff (unreleased, candidate `698116c`) — generic-transistor audit sync-manifest `parts`, multi-unit IC verification, extraction caches from a shared temp / parent directory (Security), review-plan run dir, Gerber job-file inner-layer completeness, Gerber X2 reader, Gerber drill model, empty return-path result (GitHub #60.1), `--gp001-debug` path (#60.4), Type-C detection (#61.2), degenerate switching-loop area (#62); KH-330, 484, 488, 571, 572, 577, 578, 579, 580, 595, 596, 600, 601, 602, 603, 604, 605, 614, 615, 616, 617, 620, 621, 622, 624, 625, 633, 646, 652 FIXED in 3.0.x Wave 5, see FIXED.md (commit-message omissions recorded under KH-571 / 572 / 578 / 617 / 646 / 652 / 781 / 786); KH-492, 606, 634, 636, 637 partly fixed (entries stay open with addenda); KH-791..813 filed 2026-10-31 from the Wave 5 handoff follow-ups — `analysis/manifest.json` 0600, SPICE model cache in a shared cwd, `capability_mode` cwd output, relative `inputs.source_files`, reference-net change under a trace (GitHub #60.2/#60.3, MEDIUM), pad-based hot loop, non-atomic `merge_results`, extraction lookup order, multi-condition SpecValue, root-sheet order dependence (MEDIUM), back-mounted THT side, Gerber outline choice, nightly job ids, Type-C CC reader, lifecycle / gerber carry-forward, `--output` atomic writes, spaced `±` in the Deep Review gate, family digit boundary, unnamed supplier slot, DNP value markers, cache-read nofollow, `export_issues` paging, orphan PDF on `--force-all`; addenda on KH-487 (GitHub #61.3), 585, 592, 495, 606, 634 (and 492, 636, 637); note on KH-522 (GitHub #61.1, already fixed); KH-779 filed 2026-10-29 from the product ruling on the 3.0.x relock FND locks — RT-001 gives no hint when a net's zones are unfilled, LOW; addenda on KH-484 (5 FND ids kept failing) and KH-685 (stacked NC pins, RTK Facet); KH-751..777 filed 2026-10-29 (+ KH-778 filed by the harness for the KH-575 KO-001 bounding-box residue) from the product 3.0.x Wave 4 Part B handoff — C14 board contact-model umbrella KH-751 (pad-to-fill misses, 11/296 false-incomplete boards; home of KH-701/702/710 (a)(b)(c)(i)), inferred stackup absent from output and EMC, PM-002 edge-mount keywords, ergogen nested modules / locked reference, IO-001 DNP / net identity / unclassified VBUS, schematic PDN DNP caps, PDN plane-area and grid residue, low-frequency PDN wording, EF rail-tap direction, legacy non-copper rule layers, legacy project rules reported, `.kicad_dru` expressions, custom-rule / annulus edge cases, per-side malformed courtyards, footprint parse edge cases, inferred-stackup edge cases, repeated stackup layer, small-patch return-path reference, KH-750 residue KH-771, SK-001 footprint text / rotated pads, `courtyard_clearance` for PM-001, `net_tie_pad_groups`, PD-003 dead key, board-setup annular width, TV-001 `drill_penalized`; KH-427 and 750 FIXED in 3.0.x Wave 4 Part B (unreleased, candidate `40b8ff3`), KH-364 track-in-zone half and KH-710 (d) fixed (entries stay open), KH-417 return-path half closed by construction (addendum on the FIXED entry), see FIXED.md; KH-711..749 filed 2026-10-28 from the product 3.0.x Wave 4 Part A handoff — case-insensitive mandatory fields, PCB rail set from board nets, op-amp bench below the feedback pole (gates KH-507), PNP bench never on (MEDIUM), P-ch `vth_V`, SPICE presence passes (KH-618 remainder, MEDIUM), `is_power_net_name` signal suffixes stop divider chains (MEDIUM), family Vref table values (MEDIUM), rail-sign readers (KH-675 remainder), CAN split termination (MEDIUM), VM-001 PG exemption unconditional, label-like regulator values, field-trim residue (KH-708 residue), reference nodes as rails, pre-KiCad 7 PCB rule / EG-001, `/x/PGND`, `ctx.rail_by_net` phase order, config-override consistency, regulator/half-bridge misdetections, DO-DET provenance, Vref rows awaiting datasheets, diff-pair ESD / USB-name / SPI-CAN / I2C VOL / family nickname / ERC / RC / LED / COMP / domain-advisory residues, alternate SPICE backends, op-amp `supply_min`, Monte Carlo parallel arms, bench-input residue, Vref key core cut, crystal residue, follow-up umbrella KH-749; KH-750 filed 2026-10-28 by the harness at the Wave 4 Part A gate — `/fpga-pg5/VCCINT` classed `interrupt` once KH-678 drops its rail match (KH-678 census); KH-675 (partly, → KH-719), 678, 699, 705, 708 (residue → KH-723), 672, 442, 676, 611, 612, 618 (partly, → KH-716), 619, 539, 669 FIXED in 3.0.x Wave 4 Part A (unreleased, candidate `b31d4ff`) and KH-709 closed as answered by ruling entry 54, see FIXED.md (commit-message corrections recorded under KH-675 / 678 / 676, the KH-509 CHANGELOG slip under KH-669); addenda on KH-548 / 667 / 483 / 707; KH-701..710 filed 2026-10-27 from the product 3.0.x Wave 3b Part B handoff §Asks 4 — net propagation onto net-less copper, custom-pad residue, instance-aware property writers, JLCPCB CPL convention reference, analyzer sheet-file case / KiCad 6 value settle, bom_manager diagnostics, unit-count semantics, mandatory-field whitespace trim, KiCad 5 `~` ruling question, follow-up umbrella; KH-417 / KH-426 FIXED in 3.0.x Wave 3b Part B (unreleased), see FIXED.md; KH-700 reclassified (R33 / R34: (a) budgeted class, (b) conformant, (c) → KH-708); addenda on KH-574 / 364 / 483; KH-699 / KH-700 filed 2026-10-27 by the harness at the Wave 3b Part A gate — `D_Zener` from an `*LED*` nickname typed `led` (false LR-001), `~` empty-field placeholder kept as a BOM footprint/datasheet on legacy schematics (MEDIUM); KH-679..698 filed 2026-10-27 from the product 3.0.x Wave 3b Part A handoff §Asks 4 — sibling-sheet driver ties, bus member fallbacks, hierarchical-label ERC, ktiger hierarchy join, PU-001 `MISO`, DO-DET port-name exemption, wired NC pins, bus group/quoted/mixed parsing, `~` pin names, bus-member naming, brace decode table, multi-root projects, unresolved text variables, CG-AUD by name, sheet-pin shape preference, follow-up umbrella KH-695; addenda on KH-483 / 667 / 669 / 671 / 677; KH-403 / KH-404 FIXED in 3.0.x Wave 3b Part A (unreleased) and KH-664 closed as conformant, see FIXED.md; KH-662 completion addendum in FIXED.md; KH-678 filed 2026-10-26 at the Wave 3 verdict — sheet net promoted to power by a same-named rail elsewhere (`/HVIL/HVIL_N`), Wave 4 group 1; KH-663..674 filed 2026-10-26 from the product 3.0.x Wave 3 handoff §Asks 4 — legacy buses, `E` decimal mark, EMC BE-001 origin distance, footprint Edge.Cuts outline, VM-001 heuristics, CS-DET set order, root hierarchical label fusion, LR-001 resistor association, same-net pad overlap, follow-up umbrella; KH-675..677 filed 2026-10-26 by the harness at the Wave 3 gate — negative regulator estimates on positive-named rails (Wave 4 group 1), SPICE zero-step transistor sweep (the spice-offline candidate failure), six legacy boards worse against their KiCad-5 netlist; KH-510..519, 560, 575, 576 FIXED in 3.0.x Wave 3 (unreleased) and KH-662 / 668 / 670 assigned FIXED-direct, see FIXED.md; KH-574 / KH-364 narrowed; KH-404 re-verified (reproduces); KH-653..661 filed 2026-10-25 from the product 3.0.x Wave 2 handoff §Asks 4 — `PH0`/`PH1` read as a regulator SW pin (MEDIUM), `RF-C10` typed resistor, EG-001 / GR-005 / CC-001+TW-001 follow-ups, `ThermalSkipped.reason` description, dead `has_esd` line, cross_verify keep/retire, LOW; KH-655 assigned FIXED-direct (test-plan / op-amp 2-hop / what_if order, fixed on discovery); KH-563..570, 582, 584, 591, 509, 607, 421 FIXED in 3.0.x Wave 2 (unreleased), see FIXED.md; KH-620 / 581 / 579 narrowed to their non-order halves; addenda on KH-484 and KH-529; KH-647..652 filed 2026-10-25 from the product 3.0.x Wave 1 residue — DNS rebinding (MEDIUM), NAT64/6to4 `is_global` bypass (MEDIUM), browser-fallback deadline/buffering/WebSocket gaps, `provider_mouser` unbounded `product_url` fetch, SPICE model denylist, `datasheet_extract_cache` fixed temp names / unchecked manifest joins, LOW; KH-497..505 FIXED in 3.0.x Wave 1 (unreleased), see FIXED.md, KH-507 left open by that round; KH-646 filed 2026-10-25 — split from KH-626 at the 3.0.x Wave 0 handoff: `distributor_offline` evicts only the selected tree's provider modules (sk/R6-F4), LOW; KH-626 FIXED on `v3.0.x-dev` `b3e4954` except that finding, see FIXED.md; KH-645 filed 2026-10-25 by the harness audit fix session — netlist oracle m68k-hbc splits 16 `/Bus/PEP/AD*` nets (oracle 4/5 since at least `0490c49`), MEDIUM; KH-644 filed 2026-10-25 by the harness audit fix session — PCB zone `fill_ratio` sums every filled layer over one layer's outline (1.83 on a two-layer zone), LOW, surfaced when the assertion engine stopped truncating fractional values; KH-643 filed 2026-10-25 by the main-repo agent — EMC SW-001 ignores `--standard` and discards its harmonic amplitude, MEDIUM; KH-497..642 filed 2026-10-25 from the external audit round 1 at `07b7fb1` — 30 static reviews in five bundles, every finding re-verified against the code, one entry per fix group; records and the wave plan in the main repo at `docs/audit/FIX-PLAN.md` and `docs/audit/0*/findings/VERIFICATION.md`; addenda added to KH-329, KH-331, KH-428, KH-432, KH-433, KH-437, KH-439, KH-442, KH-443, KH-470, KH-481, KH-482, KH-484, KH-487, KH-494; KH-480..496 filed 2026-10-24 from the v3 round-9b handoff §7 — the review-period bug-hunt deferrals, every claim re-verified in source at `07b7fb1` (19 confirmed / 4 partly), each with its budget or oracle re-freeze: failed-SPICE-run diagnostics (93 units), missing-sheet / truncated-input diagnostics, unannotated duplicate-ref collapse (1,598 units / 466 repos), GR-002 extents-only (MEDIUM), root-only `inputs` (4,261 multi-sheet units), suppressions only in EMC/thermal, `--parasitics` verbatim names, Mouser `""` key (4 frozen runs), SPICE cache hygiene, EMC `--severity` vocabulary, analysis_cache M3/M4, DigiKey 429, Action diff-base, three review-minor umbrellas; KH-479 assigned FIXED-direct 2026-10-24 to the review-period Critical A-C1 (analysis-dir containment, new in v3, fixed before release — see FIXED.md); KH-477 / KH-478 / KH-446 FIXED in round 9b (`cd2e49b` / `c6f4807`), KH-447 resolved for LT3514, see FIXED.md; KH-478 filed 2026-10-24 from the v3 round-9 handoff §11 — `emc_spice.run_distributed_pdn_spice` measurement tuples in the wrong shape → always `(False, None)`, temp dir never removed, no product caller, LOW; KH-472 / KH-464 / KH-466 / KH-475 FIXED in v3 round 9 (`ec81ca6`), see FIXED.md; KH-477 filed 2026-10-24 while fixing TH-077 — the SPICE model cache falls back to one global `/tmp` directory because `analyze_schematic.py` strips `file`; non-atomic manifest, cross-project leakage, LOW; KH-476 filed 2026-10-24 during the Checklist 11 `_KNOWN_FREQS` verification — the TPS62160 / TPS63000 keys miss the siblings of their own datasheets, 31 regulator findings default to 500 kHz, LOW; KH-470..475 filed 2026-10-23 from the v3 round-8 handoff §11 — thermal `title`+`summary` twin, `export_issues` severity vocabulary, `emc_spice.py` unquoted redirect without `cwd` (KH-463 sibling), RS-001 "carries power_in pins" wording on a name-admitted bootstrap-only rail, `lifecycle_audit` without `diagnostics`, Monte-Carlo per-trial fallback stderr noise; all pre-existing at `a0df172`, LOW; KH-454 / KH-455 / KH-463 FIXED in round 8 (`6222468`, `c598140`), see FIXED.md; KH-469 filed 2026-10-23 during the Checklist 11 SWITCHING_EFFICIENCY verification — three of the four `analyze_thermal.SWITCHING_EFFICIENCY` keys are unreachable and the schematic detector carries a third, different efficiency table; `ic_with_internal_regulator` regulators are costed as 85 %-efficient switchers, LOW; KH-468 filed 2026-10-23 during the Checklist 11 ADC-map verification — `_ADC_RESOLUTION_MAP` 15 of 29 part-number prefixes are wrong, span several resolutions, or name parts that do not exist, LOW; KH-467 filed 2026-10-23 during the Checklist 11 backlog pass — three divergent LED forward-voltage tables (`_LED_VF` / `_LED_VF_FLOOR` in domain_detectors, `_LED_VF_BY_COLOR` in validation_detectors) disagree per colour, LOW; KH-464..466 filed 2026-10-23 from the v3 round-7 handoff §11 — lifecycle_audit missing-input traceback, `is_cross_analysis_ground_name` exact-set policy (SGND/GNDPWR/GND_ISO/VSSA/`/Power/GND` not ground), `analyze_gerbers` exit 0 on a nonexistent dir; all pre-existing, verified at 0490c49, LOW; KH-463 filed 2026-10-23 at the v2.3.2 corpus regen — SPICE testbench `.control` `echo … > <path>` redirect unquoted, every measurement silently skips when the workdir path has whitespace or `,`/`&`/`'`/non-ASCII, the user-facing `analysis/<run>/spice_work/` default inherits the project path, MEDIUM; KH-456..462 filed 2026-10-22 from the SacMap rev2 run-9 soak at the v2.3.2 pre-tag `4701c26` — fab_release_gate counts `G***` logo footprints (false FAIL), silk revision regex misses `rev2`, `capability_mode` `datasheet_coverage_pct` is a hard-coded stub, `audit_pwr_flags` ignores `power_in` pins off named rails (ERC `power_pin_not_driven` ×3 unseen), EMC DC-002 fires on a part-numbered ESD array (dupes UC-001), `cross_domain_signals.needs_level_shifter` stale after KH-424, `datasheet_verify` rc 1 for warnings; riders on KH-431/432/436; all code-verified by the main-repo agent; KH-455 filed 2026-10-22 at the v2.3.2 backport gate — PP-001 `(ref, pin_number)` dedup masks a second symbol's power pin on unannotated `U?` designs, the gate's one residue unit, LOW; KH-454 filed 2026-10-22 at the v2.3.2 backport adoption — RS-001 fires on a bootstrap-only net whose sole `power_in` pin is the BST/BOOT pin, LOW, with the two GitHub #55 riders; KH-450..453 assigned 2026-10-22 FIXED-direct — GitHub #52–#55 / PRs #56–#59 by EldarPolitkin on `main` @ 4701c26, see FIXED.md; KH-449 filed 2026-10-16 at the v3 round-5 full-chain gate — pcb `--full` exceeds the 600 s cap on starshipraider MAXWELL both sides, LOW; KH-447 addendum: LT3514 is a ≥ 20 GB memory blow-up, OOM-killed under the 600 s cap; KH-448 filed 2026-10-16 at the v3 round-4 gate — hierarchy-mode `analyze_schematic.py` ~3 GB RSS on BerkeleyLab/Marble, both sides equal, LOW; KH-446/447 filed 2026-10-15 at the v3 round-2 reply per ruling Q3 — empty-input pcb traceback (hackclub/OnBoard placeholders), schematic 120 s timeouts on three hierarchical roots (discrete-nes ×2, LT3514); KH-445 filed 2026-10-15 at H0 plan 4 — `EQ-042` tags two different equations, LOW; KH-444 assigned 2026-10-14 FIXED-direct — PR #51 AM-001 `<domain>_max` key lookup, imrcly, see FIXED.md; KH-443 filed 2026-10-14 from GitHub #50 — net ties not bridged by RS-001/PP-001 DC-continuity audits, MEDIUM; KH-442 filed 2026-10-06 at the v2.3.1 regen — behavioral opamp model gain 0 false SP-WARN; KH-441 filed 2026-10-06 at the soak-fix gate — via_in_pad first-match attribution ambiguity on rotated QFN/DFN; KH-424 VM-001 trusted-extraction EN fallthrough + KH-425 diff_analysis float delta FIXED-direct and KH-419 FIXED at the SacMap soak fixes @ ef6d55c, see FIXED.md; KH-426..440 filed 2026-10-06 from the SacMap rev2 run-8 soak long tail — XV MPN compare, `.kicad_dru` hole_size precedence, has_pull_up sign, find_pdf glob, SOT-563/θJA, lifecycle finding_id, RGB-LED/PTC power budget, extraction local_path staleness, PD-001 silence, DS-003 sidecars, touch-pad test points, trust_summary provenance (Aug B13), datasheet_verification null rules, sleep-audit riders, DRC lib-table doc note; KH-421..423 filed 2026-10-06 at the KH-418/420 follow-up adoption — Marble U54 hash-seed nondeterminism, `--full` `_point_in_polygon` cost, legacy `.sch` empty-field skip; KH-418 + KH-420 FIXED on main @ 9fbbb26, see FIXED.md; KH-420 filed 2026-10-05 at the v2.3.1 gate — KH-413 THT touch-pad sampling 11× slower on a 130-touch-pad board, the only candidate-side timeout in 170,014 units; KH-416..419 filed 2026-10-05 at the v2.3.1 batch adoption — peer-sheet inner-hierarchy sheet-pin tagging, `_pad_on_layer` NPTH wildcard, KH-414 regression: generic `Part#` overrides explicit `MPN` with an LCSC code, KH-413 circle-pad bbox rider; KH-408..415 FIXED in v2.3.1, see FIXED.md; KH-415 filed 2026-10-05 — `capability_mode.get_capability_mode_ref` KeyError on a malformed `capability_mode.json`, LOW, found at the v2.3.0 regen via TH-054; KH-414 filed 2026-10-04 — GitHub #46 `Manufacturer P/N`/`Digikey P/N` alias gap, three divergent MPN alias lists, MEDIUM; KH-408..413 filed 2026-09-13 from the v2.3.0 correctness batch — thermal-pad-via rotation sign, Altium peer-sheet `_sheet` tagging, RP-001 touch-void wording, thermal skip-reason vocabulary, DFM `parameter` pad-drill, THT-only touch pads; KH-373..379/383/386/396..401/405..407 FIXED and KH-395 REFUTED in that batch, see FIXED.md; KH-407 filed 2026-09-13 — `0V<suffix>` ground spellings read as rails after PR #44, gate residue; KH-406 filed 2026-09-12 — `differential_pairs[].esd_protection` set-order nondeterminism, pre-existing, found during PR #44 review; KH-403/404 filed 2026-09-10 — schematic connectivity over-unions on MAXI030 / Olivetti M20 L1, kicad-cli-refuted, surfaced by PR #43's SH-001 sample; KH-405 filed 2026-09-10 — jlcsearch `extra` block gone, lcsc datasheet fetch degraded; KH-402 assigned 2026-09-01 at the
PR #41 fold adoption — no-connect mid-span connectivity, externally
reported+fixed by danielboston38, FIXED-direct, never open here;
KH-401 filed 2026-08-31 during the
v2.2.x gate adjudication — cross_analysis VS-002 crash on
`board_outline.bounding_box: null`, pre-existing at v2.2.0, --full-only
trigger, verified identical at 43dad23 and ced9c8c; KH-395..400 filed 2026-08-31 during
v2.2.x Task 27 bookkeeping — item 11 remainder: KH-395 LOW bus_alias per-file
scoping merged project-wide; KH-396 MEDIUM rf_chains component_roles dict
key-order nondeterminism, pre-exists this batch, observed during Task 11's
hackrf-one A/B; KH-397 LOW GP-001 via-antipad credit (KH-392 fix) lacks
via-layer-span filter; KH-398 MEDIUM thermal assessment-level confidence
live twin of KH-387 at :444; KH-399 LOW EMC circle-outline edges fall through
to the generic (wrong) distance branch; KH-400 LOW project_config.py
trailing-comma regex not string-aware, KH-368's preserved-scope gap; KH-394 =
pcb_connectivity.py disconnected_pads
pair-order hash-nondeterminism, found by the v2.2.x determinism CI guard during
pre-landing sanity 2026-08-25 and FIXED-ON-DISCOVERY same session on v2.2.x-dev
commit 60d0f9e — never open, FIXED.md entry arrives with the v2.2.x adoption
handoff; KH-392/393 filed 2026-08-24 from GitHub
#39/#40 (curtisgalloway) — GP-001 via-antipad FP + power_rails never threaded
into analyze_pcb; both code+repro verified by main-repo agent, minimal-pair
fixture, evidence in the entries; KH-373..391 filed 2026-08-20 from the SacMap rev2 fresh-eyes soak review — 15 reviewer claims verified by 4 parallel agents (13 confirmed, 1 partial, 1 regression-theory refuted) + 4 verifier incidentals; evidence: kicad-happy sandbox Old-Reviews/sacmap-rev2/7/ + session-43 chat; KH-371/372 filed 2026-08-17 from GitHub PR #37 (fl4p) deliberately-left-out defects, code-verified — LC-ACT missing provenance fields, LC-005 single-source denominator semantics; KH-370 filed 2026-08-01 from GitHub #33, KH-220 description-substring oscillator FP, code+repro verified; KH-368/369 filed 2026-07-26 from verified external-review claims — JSONC string corruption + Action file-detect; KH-367 filed 2026-07-25, two more
hash-order nondeterminism sources; KH-366 filed 2026-07-24, RC-DET
nondeterminism found during v2.2 work; KH-357 filed 2026-07-24 from GitHub #31;
KH-358..365 filed 2026-07-24 from the verified subset of the KiCad-source audit
`docs/2026-07-24-kicad-parser-and-analysis-audit.md` — each entry cites its
KHPA finding ID). Next TH number: **TH-131** (TH-128 filed 2026-12-22 — the source scanner misses `datasheet_types/` and `distributor_core/`; TH-129 and TH-130 filed and FIXED 2026-12-22 — tests and the netlist oracle wrote in the fixture tree and the corpus clones, see FIXED.md; TH-056 FIXED 2026-12-21 — the KH-313 crash path is pinned by a contract test, see FIXED.md; TH-118 and TH-119 FIXED 2026-12-21 — `add_repos.py` checks second entries before it writes, re-adds nothing, and runs one runner per output root at a time; the unit-log rotation tolerates a concurrent rotation, see FIXED.md; TH-120 FIXED 2026-12-21 — the thermal and EMC runner summaries count findings again, see FIXED.md; TH-127 filed and FIXED 2026-12-21 — `run_netlist_oracle.py` could not choose its kicad-cli and recorded no version; it now takes `--kicad-cli` and reports the version, see FIXED.md; TH-126 filed and FIXED 2026-12-19 — 4 BUGFIX guards in stray project folders that run_checks skipped, see FIXED.md; TH-125 filed 2026-12-19 at the v3.0.3 regen — 8 repos.md entries in flat-layout clones, 8 never cloned, the catalog counting 66 subfolders as repos; TH-122 / TH-123 re-anchored and FIXED at the v3.0.3 regen 2026-12-19, see FIXED.md; TH-124 filed and FIXED 2026-12-13 at the v3.0.3 Wave 12h gate — the offline SPICE comparator skipped unit reports named `_*` below the tree root, see FIXED.md; TH-123 filed 2026-12-08 at the v3.0.3 Wave 12d-2 gate — BUGFIX-KH-098-01 loses its anchor (the 74th Q3 is a P-FET), re-anchor on an N-FET relay driver at the regen; TH-122 filed 2026-11-19 — BUGFIX-KH-307-02 / -03 lose their anchor at Wave 12c; TH-121 filed and fixed 2026-11-17 — the netlist oracle dropped `(pin "")` nodes / read blind netlists as same; TH-120 filed 2026-11-16 — `run_thermal.py` summary reads pre-harmonization keys; TH-119 filed 2026-11-16 — concurrent runners race on the `units.jsonl` rotation; TH-118 filed 2026-11-16 — `add_repos.py` pre-add not atomic, 13 duplicate pinned lines in repos.md; TH-117 filed and FIXED 2026-11-15 — `validate_candidates` footprint counter missed KiCad 5 `(module`, tab-indented KiCad 8+ and generated boards, see FIXED.md; TH-114 FIXED 2026-11-15 — `--check-updates` keeps a per-row failure reason, retries failures once, and `--github-api` resolves GitHub through gh GraphQL, see FIXED.md; TH-116 filed and FIXED 2026-11-15 at the same batch — `add_repos.py` without `--resume` crashed on its first result, see FIXED.md; TH-115 filed and FIXED 2026-11-15 at the v3.0.3 first corpus batch — the schematic detector summary re-read every corpus output, see FIXED.md; TH-114 filed 2026-11-15 at the v3.0.3 Track H update scan — `--check-updates` reads GitHub throttling as `error`, LOW; TH-113 filed and FIXED 2026-11-13 at the v3.0.2 VALIDATION draft (generator read KH-1000+ as three-digit ids); TH-044 FIXED 2026-11-13 at the v3.0.2 regen (catalog + cross-sections regenerated); TH-112 filed and FIXED 2026-11-13 at the same regen (`seed.py --prune-stale` skipped STRUCT files), see FIXED.md; TH-049 and TH-063 FIXED 2026-11-11, TH-109 and TH-064 FIXED 2026-11-11, see FIXED.md; TH-111 filed 2026-11-11 from the TH-109 triage — check paths cannot reach dotted net names, LOW; TH-110 filed 2026-11-07 at the v3.0.2 Wave 11b-1 registry rescan — `audit_constants.py` reuses retired `CONST-NNN` ids for new constants, LOW; TH-109 filed 2026-11-06 from the TH-105 triage — 144 live FND locks with a check shape that cannot fail or reads the wrong finding; TH-107 / TH-108 filed 2026-11-06 at the v3.0.2 kickoff while classifying the nine standing non-passing locks for VALIDATION.md — 36 assertions never load their output (2 from a doubled `file_pattern` prefix), and the nine standing locks were never reviewed (7 stale, the analyzer now matches KiCad); earlier: TH-106 filed 2026-11-03 — `generate_analytics.py` issue counts read only `### <id>` headings, the TH-104 undercount in a second tool, LOW; TH-105 filed 2026-11-03 at the v3.0.1 regen — 360 FND locks on INCORRECT-marked findings are not aspirational, some pin the reported defect (six caught as Wave 5 KH-484 `aligned` flips); audit + rule recorded, MEDIUM; TH-104 filed and fixed 2026-11-03 at the v3.0.0 release prep — `generate_validation_md.py` counted only `### <id>` headings, so `## <date> — <id>` closures were dropped and the filed total shrank, see FIXED.md; TH-103 filed and fixed 2026-11-03 at the Waves 8c + 8b push — the hash-seed determinism test compared `elapsed_s`, see FIXED.md; TH-102 filed and fixed 2026-11-01 at the 3.0.x Wave 7 close — the fixture set had no multi-unit schematic (a placed symbol with unit > 1), so product `test_model_records` could not pin per-unit records; `tests/fixtures/multi-unit/dual_opamp.kicad_sch` + `tests/test_multi_unit_fixture.py`, see FIXED.md; TH-101 filed 2026-10-31 at the 3.0.x Wave 5 gate — no profile exercises gerber `--full` connectivity, the Task 52 class is gate-blind harness-side, LOW; TH-100 filed 2026-10-29 at the relock rulings — 235 aspirational FND assertions use operators `checks.py` does not know; TH-099 filed 2026-10-29 at the 3.0.x relock — emc / thermal pair a schematic with an orphan pre-hash pcb output; TH-098 filed and fixed 2026-10-26 — tool-gated skips (pdftotext / ngspice) failed the required-tier skip guard on runners without the tools; listed in `tests/known_skips.json`, see FIXED.md; TH-097 filed and fixed 2026-10-26 — `run_spice.py` checked for ngspice before validating the selection, product CI red at pin `bd551df5b41`, see FIXED.md; TH-096 filed 2026-10-26 at the Wave 3 gate — the field comparator holds every delta in memory, ~55 M deltas exhausted the box, MEDIUM; TH-095 filed and fixed 2026-10-26 — `run_netlist_oracle.py` did not resolve a relative `--kicad-happy`, see FIXED.md; TH-093 and TH-094 filed and fixed 2026-10-25 at the wave 10 final review — bare-list assertion files crash the coverage and health report counters; `audit_equations.py untagged` indicator order follows PYTHONHASHSEED, both LOW, see FIXED.md; TH-091 filed and fixed 2026-10-25 during wave 10 planning — `generate_analytics.py` ignores `KICAD_HAPPY_TESTHARNESS_DATA_DIR`, see FIXED.md; TH-092 filed and fixed 2026-10-25 during wave 10 planning — `audit_equations.py` reads sources as UTF-8 text and `find_untagged` swallows `SyntaxError`, see FIXED.md; TH-090 filed and fixed 2026-10-25 during wave 10 planning — `refresh_findings.py` counted drift's no-checkable-items sentinel as an item and reported such findings as current, see FIXED.md; TH-089 filed and fixed 2026-10-25 by the harness audit fix session — `generate_catalog.py` counted the `capability_mode.json` sidecar as a schematic/PCB/EMC/SPICE output, see FIXED.md; TH-080..088 filed 2026-10-25 from the harness external audit round 1 — budgeted-kind worker exceptions, ledgered-timeout coverage, `discover.py --repo` global-manifest shrink, silent assertion-file drop, null/`[]` required-field locks (all HIGH, gate/assertion false-pass paths), constants corpus-hit names, `audit_equations --diff` no-op, `validate_design_intent` multi-repo scope, `analyze_bom_mismatch` layout (LOW); records `docs/audit/0*-harness-*/findings/VERIFICATION.md`, plan `docs/audit/HARNESS-FIX-PLAN.md`; TH-079 filed 2026-10-25 from the external audit round 1 — `generate_validation_md.py` category table and total use different denominators (1,855 = the aspirational count), LOW; TH-078 filed 2026-10-24 at the v3 round-9b gate — no "debt resolved" disposition: a ledgered unit the candidate fixes fails `skips_ok`, `strict_clean` and the strict comparator (`missing_a`), so the structural criterion cannot pass mechanically and the response builder carries a hand-written exception, LOW; TH-065, TH-066 + TH-077 FIXED 2026-10-24, see FIXED.md; TH-077 filed 2026-10-24 at the v3 round-8 spice-offline gate — `run_spice.py` output is not deterministic run-to-run: `simulation_results[*].model_note` flips `lookup:<MPN>` ↔ `cache:<MPN>` for the same product and inputs (132 of 8,829 reports between two baseline passes), LOW; TH-076 fixed-on-discovery 2026-10-23 during the Checklist 11 backlog pass — `audit_constants.py scan` dropped and re-added every constant whose file moved without a `relocate --map` (rounds 2/3), losing 41 verification records incl. `_REGULATOR_VREF` 55/114 and `_CAP_ESL` 7/7; the registry had also not been rescanned since round 5, see FIXED.md; TH-075 fixed-on-discovery 2026-10-23 at the v2.3.2 corpus regen — `run_spice.py` per-unit `--workdir` carried raw repo/file names into ngspice, 18,464 sims silently skipped on 5,198 corpus units, directory name now sanitized + digest, see FIXED.md; TH-074 fixed-on-discovery 2026-10-22 at the v2.3.2 backport gate — long-run waiters stalled on a `pgrep -f` self-match and on a zombie PID; `tools/wait_for_run.py` + RUNBOOK 26k + full-chain `done.json` marker, see FIXED.md; TH-073 fixed-on-discovery 2026-10-17 at the v3 round-6 gate preflight — `run_corpus_gate.py` accepted analyzer-less profiles (`spice-offline`, the new `distributor-offline`) and would have run a zero-unit gate, guard added, see FIXED.md; TH-072 fixed-on-discovery 2026-10-16 at the v3 round-5 gate preflight — `full-chain` profile declared no schematic analyzer, Phase B ran no chained unit, see FIXED.md; TH-071 filed 2026-10-16 at the v3 round-4 gate — `run_corpus_gate.py --jobs` not memory-aware, hierarchy profile at 32 jobs OOMs the box, LOW; TH-070 filed 2026-10-15 at the v3 round-2 reply — scan-coverage identity by line/file yields ~150 false losses per structural round, MEDIUM; TH-069 FIXED 2026-10-15 at the v3 round-3 reply — discover.py regular-file filter + manifest regen, see FIXED.md; TH-068 filed 2026-10-15 at H0 plan 6 — fixture-lane A/A chained envelopes unverifiable after the basetemp move, LOW; TH-067 filed 2026-10-15 — batch-runner pool workers outlive a killed parent (the TH-063 mechanism), MEDIUM; TH-066 filed 2026-10-15 at the H0 plan 4 final review — audit tools walk 58 of the 90 scanner files; TH-065 filed 2026-10-15 at H0 plan 4 — audit_constants function-scope `name:line` identity churns the registry; TH-064 filed 2026-10-15 — emc/thermal/spice `--resume` refused until identity-based resume exists; TH-063 filed 2026-10-14 — mutating runner launched against the live tree from a TDD RED step, 16,909 emc outputs rewritten, no measurable impact; TH-055 and TH-059 (harness half) fixed 2026-10-15 (H0 plan 2), see FIXED.md; TH-062 filed 2026-10-14 — 58 print-and-return vacuous skip paths in required-tier smoke files; TH-061 filed 2026-10-14 — test_datasheet_db_cli.py fallback fixture writes under repos/; TH-060 filed 2026-10-14 — test_kh393_power_rails_threaded premise stale since PR #44, now strict xfail; TH-052/053/058 fixed 2026-10-14 (H0 plan 1, honest pytest collection), see FIXED.md; TH-059 filed 2026-10-06 at the v2.3.1 regen — batch SPICE side effects: spice/ dirs in repos/ + live DigiKey lookups; TH-058 filed 2026-10-06 — `test_kh420_zone_fill_segment_grid.py` wall-clock assertion (< 30 s on the NLoy corpus board) is load-sensitive: 8.5 s idle, 19.5 s with a 32-job gate running, so the pre-push hook can flake under load; TH-057 FIXED 2026-10-15 at H0 plan 5 — generator rewritten as grouped reconciliation, see FIXED.md; TH-056 filed 2026-10-05 — KH-313 corpus-lock anchor lost: TERES never runs check_inductor_leakage's crash path (no PCB pairing, 0 rf_chains) and `categories_checked` semantics changed, lock re-anchored; TH-055 filed 2026-10-05 — the 198 pcb timeout-class units keep v1.3-era outputs (148 schema 1.3.0 / 29 pre-schema / 21 none) under a hard-coded 120 s `ANALYZER_TIMEOUT`, downstream emc/thermal stale too; TH-054 fixed-on-discovery 2026-10-05 at the v2.3.0 regen — run_emc masked analyzer crashes behind stale outputs, EMC corpus stale since 2026-08-20/2026-05-15, see FIXED.md; TH-053 filed 2026-09-13 — pytest vs run_tests.py tier disagreement on 17 files; TH-052 filed 2026-09-13 — 17 root tests/ files without a `__main__` runner, 190 tests silently skipped by the pre-push hook; TH-051 fixed-on-discovery 2026-09-01 at the v2.2.1 regen — dual-format twins raced on one thermal output, see FIXED.md; TH-050 fixed-on-discovery 2026-09-01 at the v2.2.1 regen — capability_mode.json sidecars fed to spice/emc/thermal runners, see FIXED.md; TH-049 filed 2026-09-01, results/outputs partial-contamination tripwire, found at the v2.2.1 regen before-baseline; TH-048 fixed-on-discovery 2026-08-20, seed.py enum-count gap, see FIXED.md; TH-047 filed 2026-08-20, KH-198 corpus-lock anchor lost at v2.2.0 regen; TH-046 fixed-on-discovery
2026-07-16, see FIXED.md).

> 497 open issues (495 KH + 2 TH).

---

## Severity levels

- **CRITICAL** -- Causes cascading failures, major data loss, or makes large portions of output unusable
- **HIGH** -- Significant accuracy impact, many false positives/negatives, or missing important data
- **MEDIUM** -- Localized false positives or misclassifications; workarounds exist
- **LOW** -- Cosmetic, minor noise, or edge cases affecting few files

---

## kicad-happy Analyzer Issues

### KH-1674: a bus-named and a plain-named sheet pin on one unlabelled bus wire are not ranked against each other (`bus-sheet-pin-not-ranked`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, harness, v3.0.4 Wave 12e gate at `bd61b912`
**Symptom:** Named as not changed in the message of `807d7909` and found in no filing: such a wire stays a bus in ours, where KiCad ranks the plain-named pin first (an output-shaped pin, then the lower name) and makes it a net. Not run by the harness; no corpus case known. It was part of the area of KH-696, which closes.

### KH-1673: a connector on a bare `Conn_*` symbol is typed by the first letter of its reference (`conn-symbol-first-letter-type`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it); fits wave 13b with KH-1208 / KH-1401
**Discovered:** 2026-12-25, harness, v3.0.4 Wave 12e gate at `bd61b912`
**Symptom:** `kicad_core/classify.py:555` looks for `conn_` in the value, never in the symbol name, and the last-resort fallback (`:618`) takes the first letter. skumlos/bkm-129x-compatible YG_IN1 (`Conn_Coaxial`, `Y/G IN`) is typed crystal and gives a false XL-DET: new on `AnalogVideo.sch` in wave 12e, older on `bkm-129x.sch`. It flips the lock `FND-00002011-AST-29`. Fix: also test the symbol name for a `conn_` prefix.

### KH-1672: level shifters whose pins have no names report 0 channels (`level-shifter-unnamed-pins`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, harness, v3.0.4 Wave 12e gate at `bd61b912`
**Symptom:** `detect_level_shifters` collects its signal nets from a map keyed by pin name (`_build_pin_net_map`, `domain_detectors.py:3920`, used at `:4375`), so unnamed pins are dropped and pins that share a name collapse to one. anthonydotmoe/68040pc `testboard.kicad_sch` U808 and U810 (SN74LVC07) and jusdisgi/TooManyKeys U2 (SN74LV1T126, both boards) report 0 channels; at `d77d869d` all their `~` pins collapsed into 1 arbitrary channel. The fallback in `detect_power_path` (`:2975`) has the same gap. VM-001 skips nets in `shifted_nets`, so an empty list also removes that exemption. Fix: go through the pins by number where the name is not needed.

### KH-1671: PR-001 "missing pull-up" stays an error on a KiCad 5 sub-sheet read alone (`pr001-read-alone-severity`)

**Severity:** MEDIUM
**Placement:** v3.0.4, one commit after `bd61b912` (user's rulings of 2026-12-25); the CI pin waits for it
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** PR-001 "SDA / SCL missing pull-up" stays an error on a KiCad 5 sub-sheet read alone, where the pull-up may be on another sheet (`_ABSENCE_RULES`, `schematic/pipeline.py:1615`, leaves PR-001 out). 18 added errors on 9 units; 10 are false for the design (blemasle, cansat-ptl, coastalwarming, pms67, scottbez1). Ruling LR-P3 left PR-001 out. KiCad 6+ sheets under `--no-hierarchy` do the same (Dreamy-Jy/slack `led_matrix`: 4 at the base, 2 at the tip). Evidence: legacy I-2, kicad6 "Pre-existing".

**Harness check (`bd61b912`):** Corpus size: the wave adds 126 PR-001 errors on 61 units (18 on 9 in the product's sample). For 64 of them on 32 units in 23 repos the read of a sheet that holds this one does not report the same net, so they are probably false for the design; matched by net name, drawings not checked. 62 of the 64 are KiCad 5; the other 2 are Dreamy-Jy/slack `led_matrix` (KiCad 6+), which the ruled change does not cover. Rows: `results/v304_w12e_gate_aux/root_check.json`.

### KH-1670: RS-001 stays deterministic on a KiCad 5 sub-sheet read alone (`rs001-read-alone-confidence`)

**Severity:** MEDIUM
**Placement:** v3.0.4, one commit after `bd61b912` (user's rulings of 2026-12-25); the CI pin waits for it
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** RS-001 stays `confidence: deterministic` on a KiCad 5 sub-sheet read alone; the mark takes only sheets with unread parts (`schematic/pipeline.py`, `_mark_unread_source_heuristic`). On the sample, 334 deterministic warnings on 264 units are not in the root's own read; 188 are new as deterministic in this wave, 146 were so at the base. Marking them heuristic would move 521 records, 187 of them true. Ruling E-5 left this trigger out. Evidence: legacy I-1, P-3.

**Harness check (`bd61b912`):** Consistent with the gate: 1,146 RS-001 on 842 units go from heuristic to deterministic, and 431 the other way, all causes together. Not split by whether the root's own read agrees.

### KH-1669: code notes from the 12e reviews: a doubled rank table, a test that cannot fail, a private import, the no-fill record (`wave12e-code-notes`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The bus rank tables are written twice (L98); the first assertion of `test_bus_tap_keeps_its_tolerance` cannot fail (L168); `bom_manager` imports the private `_sub_reference` (L487); an unfilled mask or silk zone alone gives the "no fill" record (kicad6 §5, C1).

**Harness check (`bd61b912`):** Confirmed by code read: `connectivity.py:640` / `:1618` and `:1264`; `test_coordinate_identity.py:241` (`cluster_at` never returns None); `bom_manager.py:753`; `pcb/presentation.py:541` takes any zone that is not a keepout.

### KH-1668: the `f_at_zmin` measurement fails on LTspice (`ltspice-f-at-zmin`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b (user's ruling)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The `f_at_zmin` measurement always fails on LTspice. No output effect. Evidence: L278-279, `.superpowers/sdd/2026-12-16-github-triage/issue-71-ltspice-26.2.1-logs/NOTES.md`.

**Harness check (`bd61b912`):** Confirmed in the one native log (26.2.1: `Measurement "f_at_zmin" FAIL'ed`). `WHEN z = z_min` needs a real crossing. Code: `emc_spice.py:154`, `spice_templates.py:1496`, `:1642`, `:1918`. No output effect.

### KH-1667: a power symbol whose hidden pin is named `~` names its net; KiCad leaves the net unnamed (`power-symbol-unnamed-pin`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A KiCad 6 power symbol whose hidden pin is named `~`: we name the net by the Value (`HV_Range`, baldengineer Monitor IIc), KiCad leaves it unnamed. 1 unit. Evidence: `survey-12e-EV.md:62`, `:182`.

**Harness check (`bd61b912`):** Confirmed (run): `HV_Range` holds #PWR0152 and T502 in ours; kicad-cli 10.0.8 lists the T502 pin under `<NO NET>`.

### KH-1666: malformed sheet path tables in KiCad 6+ roots are read differently from KiCad (`kicad6-path-table-corners`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** In a root of format 20221110 or later, a repeated `/` entry (KiCad takes the last, we the first) and a root without a uuid. Malformed files only. Evidence: L379.

**Harness check (`bd61b912`):** Confirmed by code read on our side (`schematic/reader.py:647`, `schematic/hierarchy.py:157`). Only page numbers (`${#}`) are affected. KiCad's side was not tested.

### KH-1665: PP-001 / RS-002 errors are not lowered when a missing KiCad 5 sheet may hold the source (`absence-missing-sheet`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** PP-001 / RS-002 are not lowered where a missing sheet may hold the source. 0 of 90 units today. Evidence: L346.

**Harness check (`bd61b912`):** Confirmed by code read (`_lower_absence_errors`, `schematic/pipeline.py`); KiCad 5 only. The 0 of 90 was not recounted.

### KH-1664: the KiCad 6+ BOM path skips a missing sheet without a word (`bom-missing-sheet-silent`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The KiCad 6+ BOM path skips a missing sheet without a word (`skills/bom/scripts/kicad_sexp.py:171`). Evidence: L346.

**Harness check (`bd61b912`):** Confirmed (run): with one sub-sheet missing, `bom_manager.py analyze --recursive --json` exits 0, lists the other sheets and prints nothing on stderr. The KiCad 5 path warns since `e2199b24`.

### KH-1663: the run manifest keeps the hash of a removed sheet, and two sheets with one file name share a key (`manifest-sheet-hashes`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The run manifest keeps the hash of a removed sub-sheet, and two sub-sheets with one file name share a key. Nothing acts on either. Evidence: L85.

**Harness check (`bd61b912`):** Confirmed by code read (`analysis_cache.py:778`, `:902`; `output_io.py:48`). "Nothing acts on either" is too strong: `create_run` compares these hashes to decide whether an earlier output is stale (`analysis_cache.py:728`), so a change in the second of two same-named sheets is not seen there. No wrong result was found.

### KH-1662: `diff_analysis` calls a design unchanged when two sub-sheets swap contents (`same-design-content-swap`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `diff_analysis._same_design` compares sorted hashes without file names, so exchanging the contents of two sub-sheets reads as "unchanged". Evidence: L90.

**Harness check (`bd61b912`):** Confirmed (run on the `sch-bus-aliases/proj` fixture): the text says the design files are unchanged, above 16 real changes (`diff_analysis.py:77`).

### KH-1661: an open top sheet read directly gets no `hierarchy_warning` (`hierarchy-warning-coverage`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** An open top read directly gets no warning, 162 units (L355, kicad6 M6). The field's description is too narrow (`envelopes/schematic.py:439`, `output-schema.md:162`). The warning is in the JSON only, not on stderr.

**Harness check (`bd61b912`):** Confirmed: exactly 162 corpus files, 103 of them with sheets of their own. The text is set only on a redirect (`schematic/pipeline.py:1508`). `SKILL.md:377` already has the wider wording.

### KH-1660: a file with its own board or project is still read as a sub-sheet when a sibling uses it (`root-evidence-own-board`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A file's own `.kicad_pcb`, with or without its own `.kicad_pro`, does not make it a root when a sibling uses it (Startlight PCB1_Mainboard). A first try was reverted on sierra-to-usb. Evidence: L290, L318, L329.

**Harness check (`bd61b912`):** Confirmed, narrower than the title of the filing: a file with its own `.kicad_pro` and no sheets of its own is already a root (`schematic/reader.py:1711`, `:1737`). Left are a file with its own project and its own sheets (`:1726`; Startlight `PCB1_Mainboard`), and a file with a board but no project.

### KH-1659: a sheet used only by a project in a folder above is read as a root, with no warning (`sub-sheet-found-from-above`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `detect_sub_sheet` asks files of the same folder only: 111 units are read as roots with no warning although a project in a folder above reaches them. Evidence: L318.

**Harness check (`bd61b912`):** Confirmed: exactly 111 corpus files. `detect_sub_sheet` (`schematic/reader.py:1687`) asks siblings only; `discover_root_schematic` does walk up (`kicad_core/project.py:527`), but only for a file already known to be a sub-sheet. Example: 43rt1k/obc_kikad_2025 `IMX7Solo_Computer_1.kicad_sch`. It does not cover the two files left on KH-1307.

### KH-1658: the Deep Review gate lets an invented pin name pass on a part whose pins have no names (`deep-review-empty-pin-name`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The Deep Review gate should read an empty pin name in the schematic output as "known to have no name"; now a cited name on such a pin passes as partly checked. 45,495 parts on 1,644 units have no pin names; 876 on 252 units have only some (769 are ICs), worth doing first. Evidence: L546 and ledger D2.

**Harness check (`bd61b912`):** Confirmed (run), and new in this wave: the baseline quarantined the citation `U1.INVENTED`, the candidate returns partial (`skills/kicad/review/scripts/deep_review_gate.py:107`, `:249`).

### KH-1657: one LB-001 can cover several nets, so suppressing it for one suppresses all (`lb001-fold-suppression`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** One LB-001 can now cover several nets, so silencing it for one net silences all. 237 folds come from a parent that draws the join several times. A ruled trade-off. Evidence: L541.

**Harness check (`bd61b912`):** Confirmed by code read. A ruled trade-off, kept as a limitation.

### KH-1656: LR-001's reverse-bias check knows only five LED pin names (`lr001-led-pins`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** LR-001's reverse-bias silence knows only A / ANODE / K / C / CATHODE (72 LEDs on about 35 units use other names); it still reports an unnamed LED in a string with a reversed one; and it tells a two-colour LED with numbered pins that "it stays dark" (34 on 6 units, none across a supply). Evidence: ledger, D4 ruling and close.

**Harness check (`bd61b912`):** Confirmed by code read (`validation_detectors.py:1868`, `:1985`). Counts not recounted.

### KH-1655: FS-001 misses a compensation capacitor behind a series resistor (`fs001-comp-resistor`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** FS-001 does not follow a series resistor on COMP. Evidence: L188.

**Harness check (`bd61b912`):** Confirmed: bondus/KlipperToolboard `Huvud.sch` U1, COMP to R29 to C14 to GND, warns "missing compensation capacitor" (`validation_detectors.py:2290`).

### KH-1654: PS-001 reports a regulator enabled from its own output as a circular dependency, at error (`ps001-self-enable`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** PS-001 calls a regulator enabled from its own output a circular dependency (mangoh-red U600, tmk HHKB U3). Evidence: `survey-12e-LR.md:244`, `:284`.

**Harness check (`bd61b912`):** Confirmed; raised from LOW. Both boards get an error marked deterministic ("U600 -> U600"). In a random sample of 11,502 outputs all 12 circular records are such self-loops. Code: `validation_detectors.py:1712`.

### KH-1653: PU-001 and PR-001 ignore pull-downs with a transistor switch and address straps (`pullup-rules-context`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** PU-001 warns on an enable pin switched by a transistor and held by a pull-down (Foalyy U1; L206), and where a resistor is on the net (183 records read; `survey-12e-LR.md:284`). PR-001 reports an address conflict without reading address straps (slack IC3 / IC4; L96).

**Harness check (`bd61b912`):** Confirmed: Foalyy `silver.sch` U1 EN has Q1's drain and R8 22k to GND (`validation_detectors.py:378`); slack IC3 `ADDR2` is on DGND and IC4 `ADDR2` on `I2C1.SCL`, so the addresses differ (`:1511`). The 183 were not recounted.

### KH-1652: VM-001 reports an error for open-drain pins, 5 V tolerant inputs and nets only the lower domain drives (`vm001-pin-kinds`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** VM-001 calls open-drain pins across domains an error: telem3 `PF14`, LiPo-Charger `I2C.SDA`, both false. It does not know 5 V tolerant inputs either (JonathSpirit `USER_OE`). Its `pins` entries have no pin number. Evidence: `survey-12e-BUS.md:237`, legacy P-4, ledger D2.

**Harness check (`bd61b912`):** Confirmed. Pins without a number: `validation_detectors.py:1359`. The wave added 55 VM-001 errors corpus-wide on 15 repos, mostly on parts that have pins for the first time. By part type (datasheets not read) many look false: llegoff/bobuino 12 (inputs of a 4050), RobertPHeller/RPi-RRCircuits 8 (74LV125A), JonathSpirit (74AHC), zukaitis/midi-grid 6 (a 3.3 V MCU drives 5 V 74HC138 inputs, so nothing exceeds a rating). Related: KH-1527.

### KH-1651: RS-001 reads switch nodes and signal names as supply rails (`rs001-rail-reading`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** RS-001 takes `12V_SW-` and `VOUT` for supply rails (8 false warnings, formicidae and ashtonchase; L361); warns with PP-001 on a switch node whose regulator pin is typed power input (psylink, 6; L197); does not follow a rail through a FET switch (dmitrystu `xPWR`; legacy P-4).

**Harness check (`bd61b912`):** Confirmed, with details corrected: `12V_SW-` is 6 records; ashtonchase `VOUT` is 2 records on nets with no pins at all; psylink is 4 RS-001 on net `L` (circuits 9, 9.1, 11, 12) and 2 PP-001 on pin `L` (circuits 7, 8), not both on one node; `xPWR` is fed through Q4 (NTS4173) and is reported as deterministic.

### KH-1650: DO-DET takes the supply net `USB_DC` for a USB data line (`usb-dc-as-data-line`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** DO-DET takes the supply net `USB_DC` for a USB data line: any name that holds `USB_D` (`signal_detectors.py:4896`). Evidence: L298.

**Harness check (`bd61b912`):** Confirmed: 7 records on loxodes/vna (`USB_DC`, `USB_DC_IN`); ISSUIUC/ISS-PCB has it too.

### KH-1649: `detect_debug_interfaces` drops pins without a name (`debug-interface-unnamed-pins`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `detect_debug_interfaces` drops pins with no name (`domain_detectors.py:2769`), so such a connector is never matched by its nets. CFL FeatherDebugShield J5 now says SWDIO is missing, which is false. Evidence: ledger, D2 ruling.

**Harness check (`bd61b912`):** Confirmed on the gate outputs: J5 had `SWDIO` found at the base and has nothing at the tip. Same family as `level-shifter-unnamed-pins`.

### KH-1648: NT-001 names only the first contact, with an empty pin number on parts without one (`nt001-text`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The text names the first contact only (L394); for a part without pin numbers it reads "0 only connects to U?." (605 records on one unit; kicad6 "Pre-existing"). DO-DET "Single-pin nets" counts contacts, so it can omit a net NT-001 reports (`signal_detectors.py:4667`; L394).

**Harness check (`bd61b912`):** Confirmed. Ahmed-H300/Pipelined-Processor: 605 of 642 records read `U?.`; only one is on a net named `0`. `schematic/net_analysis.py` counts symbol pins but prints `pins[0]`. Related: KH-1520.

### KH-1647: `erc_warnings` keeps error severity on a KiCad 5 unit with unread parts (`erc-severity-partly-read`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (product ruling E-8)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `design_analysis.erc_warnings` keeps KiCad's severities on a KiCad 5 unit with unread parts. The stock table added 479 error entries there; 81 of them came from unread `PWR_FLAG` symbols, which are read now. Evidence: RULINGS-12e E-8, L227.

**Harness check (`bd61b912`):** Confirmed: `_check_erc_warnings` (`schematic/net_analysis.py:1756`) never looks at unread parts. Jana-Marie/USB-LED-Otter (6 unread parts) gains two `power_pin_not_driven` errors. Corpus, wave 12e: `power_pin_not_driven` errors +6,275 / -2,196, `no_driver` errors +5,482 / -3,344, all causes together.

### KH-1646: KiCad 5 schematics are searched and read twice (`legacy-repeated-work`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The project's schematics are searched twice and sheets read twice (legacy M-4); a KiCad 6+ child sheet is parsed again for its title block (L379).

**Harness check (`bd61b912`):** Confirmed. The second search runs only when an absence-rule error is lowered (`schematic/pipeline.py:1095`, `:1637`); the KiCad 6+ child is parsed again only when a sheet pin name holds a text variable (`schematic/reader.py:1674`).

### KH-1645: merge-conflict markers are missed when the file has another problem, and reported twice under two top sheets (`conflict-report-gaps`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A conflicted sub-sheet under two top-level sheets is recorded twice; a `.sch` with a conflict on line 1 takes the KiCad 6+ path with no word of the conflict. Evidence: L458.

**Harness check (`bd61b912`):** Confirmed, with a third gap that matters more: `parse_checked` (`kicad_core/sexp.py`) looks for a conflict only when it found no other problem. 10 of the 21 corpus files with a real conflict are reported as "the file ends inside an open list" only (GenerateNU Motor and Power, Jana-Marie trainlog x2, acarpm x2, bm6t, eshazen, jojo20000, SCFormulaElectric `Roll_Hoop_Board`). Fix: append the conflict to the other problem. The line-1 case is not silent: it says the file starts with `<<<<<<<`.

### KH-1644: the KiCad 5 reader splits a pin number `[3,4]`, a KiCad 10 notation (`legacy-stacked-notation`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The KiCad 5 reader splits a pin number `[3,4]` as KiCad 10 does. 0 corpus parts. Evidence: L389.

**Harness check (`bd61b912`):** Confirmed (run, synthetic).

### KH-1643: three joins a KiCad 5 netlist can hold and we do not make (`legacy-pin-joins`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Three joins a KiCad 5 netlist can hold and we do not: a not-connected pin that touches a wire (embeddedalpha U1.4; L223); a local label with a power-pin label of its name on another sheet (6 nets, 6 units, none could be judged; `survey-12e-LR2.md:296`); hidden power-input pins with no name on ordinary parts (0 units; ledger, D2).

**Harness check (`bd61b912`):** The first is confirmed on embeddedalpha `Battery_Charger.net`: KiCad has U1.4 with D5.1, L2.1 and U1.2, ours has it alone (`schematic/connectivity.py:942`). The other two are confirmed on our side only.

### KH-1642: a KiCad 5 sheet block without a timestamp is joined at the wrong level (`legacy-sheet-without-timestamp`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A bus sheet pin on a sheet block with no timestamp does not meet the child's label, and inside a sub-sheet it meets the parent page's label. 0 of 241 such blocks. Evidence: L414, L421.

**Harness check (`bd61b912`):** Confirmed (run, both halves): `child_path` falls back to the parent's path in `walk_legacy_sheets`. 0 of 241 corpus blocks was not recounted.

### KH-1641: a damaged KiCad 5 line crashes the reader or silently drops the next part (`legacy-damaged-lines`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A coordinate of 310 digits ends in an OverflowError; a damaged wire line crashes the reader or swallows the next item (L414, L421); a `LIBS:` name too long for a file name ends in an OSError (L196). All at the base too.

**Harness check (`bd61b912`):** Confirmed (run, same at `d77d869d`): a 310-digit coordinate gives OverflowError, a non-numeric wire line ValueError, a 300-character `LIBS:` name OSError 36, all exit 1. A wire header with no coordinate line exits 0 and drops the next part without a word, which is the worse half.

### KH-1640: the KiCad 5 reader strips spaces from label text; KiCad keeps them (`legacy-label-text-strip`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The reader strips a label's text; KiCad 5.1.10 keeps it, so `VCC ` does not meet `VCC`. Evidence: L414.

**Harness check (`bd61b912`):** Confirmed on our side (run): labels `VCC ` and `VCC` give one net. KiCad 5's side is the product's evidence.

### KH-1639: the missing-library diagnostic skips power symbols and names only five parts (`library-gap-text`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The diagnostic for missing symbols skips power symbols and names only five parts of a library. Evidence: L77.

**Harness check (`bd61b912`):** Confirmed (`_record_library_gaps`, `schematic/pipeline.py`). On Jalapeno it hides the previous entry: the missing `power` library is never named.

### KH-1638: `power:GND` without its library is matched to an unrelated symbol ending in `_GND`, and the board loses its ground net (`power-id-suffix-match`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `power:GND` without its library is matched to a project symbol `XTAL_GND` (Jalapeno). Evidence: L188.

**Harness check (`bd61b912`):** Confirmed; raised from LOW. `_cache_suffix_map` (`schematic/pipeline.py:1104`) maps `GND` to `XTAL_GND`, so every `power:GND` takes the crystal's three pins and names no net. GeeWizWow/Jalapeno `jalapeno.sch`: 48 GND symbols, 138 stranded nets, no `GND` net, at the base and at the tip. With `XTAL_GND` renamed in a copy: 0 stranded, `GND` with 41 pins, 339 -> 169 nets. `logos.sch` and `underglow.sch` show the same. This is the Jalapeno remainder of KH-1289. Fix: never suffix-match a `power:` id to a symbol that is not a power symbol.

### KH-1637: pin snapping holds a power symbol at its origin although it joins at its pin (`snap-power-symbol-origin`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Snapping still holds a power symbol at its origin, although it now joins at its pin. No corpus case. Evidence: legacy M-3.

**Harness check (`bd61b912`):** Confirmed (run, synthetic): a resistor pin 100 mil from a power pin that lies off its origin was snapped onto it and joined that net (`schematic/legacy_reader.py`, about `:889`). No corpus case known.

### KH-1636: pin snapping moves a pin away from another part's pin it already touches (`snap-moves-direct-contact`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Pin snapping moves a pin that meets another part's pin with no wire between them (L502), and may move a pin whose built-in row every library copy confirms: 160 push-button pins on 3 keyboards are wrong before and after (ledger, A14 addendum).

**Harness check (`bd61b912`):** Confirmed (run). The three keyboards hold 138 moved `SW_Push` pins, 46 each (74hc595/Amethyst `avr-colorvideo.sch`, koron/yuiop `yuiop60pi_main/main.sch` and `matrix60hh.sch`), not 160. On Amethyst 7 buttons now have both pins on one net.

### KH-1635: `PWR_FLAG` under a rescue name is not read as a flag (`rescue-name-pwr-flag`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** 11 `PWR_FLAG` symbols under a rescue name are not read as flags; reading them would remove 5 RS-001 on 4 units. Evidence: L495, L502.

**Harness check (`bd61b912`):** Confirmed (run): the fallback needs the bare name to be `PWR_FLAG` (`schematic/pipeline.py:1152`). 11 flags on 6 units; the five RS-001 are +5V on three 0Prashant units and +5V, VCC on AugustoS97.

### KH-1634: a built-in pin row is taken by bare name under any library nickname (`builtin-row-any-nickname`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A built-in row is taken by bare name under any nickname: pmnlla/neokey Q1 is `Transistor_FET:Q_PMOS_GSD`. Evidence: legacy P-2.

**Harness check (`bd61b912`):** Confirmed: pmnlla/neokey `latch/latch.sch` Q1 `Transistor_FET:Q_PMOS_GSD` gets G, S, D from the table (`schematic/pipeline.py`, `analyze_legacy_schematic`).

### KH-1633: built-in KiCad 5 pin rows differ from the cache copies of the same symbols (`builtin-row-geometry`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Built-in rows that differ from KiCad 5 cache copies: `CONN_5`, `_8`, `_9`, `_12`, `_20`, `CONN_7X2`, `_8X2`, `_10X2`, `_20X2` (L485); `Device:LED` 200 mil against 150 (153 of 153 copies; legacy P-1); `MOSFET_P` drain and source probably exchanged (18 parts, 5 units; copies split; L495).

**Harness check (`bd61b912`):** Confirmed, and wider than listed: every `CONN_n` and `CONN_nX2` row that has a cache copy differs from all its copies (`CONN_1`..`_15`, `_17`, `_20`; `_2X2`..`_8X2`, `_10X2`..`_13X2`, `_16X2`, `_20X2`): pins at 350 / 400 mil in the copies, 200 / 250 in the rows. `CONN_01Xnn` / `CONN_02Xnn` agree. `MOSFET_P`: 36 of 37 copies have drain and source the other way round, and copies number the pins `D` / `G` / `S`, not 1 / 2 / 3 (`MOSFET_N` too, 17 of 18). The `LED` row is right for the old bare `LED` (274 copies) and wrong for `Device:LED`, so the fix has to look at the nickname.

### KH-1632: a bus range has no size limit: `[0..4000000]` takes gigabytes (`bus-range-no-cap`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `[0..4000000]` takes 24 s and 3.2 GB, KiCad 5 and 6+ alike. Evidence: L410.

**Harness check (`bd61b912`):** Confirmed by extrapolation from `D[0..40000]`: KiCad 6+ 0.31 s and 31 MB, KiCad 5 0.15 s and 18 MB above a trivial file. `_parse_bus_vector` (`schematic/connectivity.py:38`) builds the full list.

### KH-1631: bus entries on a net-typed wire get no `unresolved` note; bus-named labels leave nets with no pins (`bus-topology-notes`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** An entry on a net-typed bus wire gets no `unresolved` note (L213). A bus label with a comma (`I2C1{SDA, SCL}`) leaves nets with no pins, named after the label (kicad6 M6).

**Harness check (`bd61b912`):** Partly confirmed. The missing note: code read only. The nets with no pins exist (Dreamy-Jy/slack: 17, base and tip alike), but the comma is not the cause: 12 are vectors such as `Row[1..6]`, and `I2C1{SDA, SCL}` on bus wires leaves none. Likely bus-named labels that lie on no bus wire (code reading).

### KH-1630: a net that meets a bus through a sheet pin keeps the plain label; KiCad names it after the bus (`bus-named-net-label`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** KiCad names a net after the bus it meets through a sheet pin (`/D[0..1]`); we keep the plain label (17-18 nets on 165 synthetic cases). A second label on a bus entry's wire end is named `A` against KiCad's `/D0`. No join changes. Evidence: L214.

**Harness check (`bd61b912`):** Confirmed (run): 18 of 165 synthetic cases have KiCad's pins and another name, 17 of them the `D[0..1]` family; two of those are `__unnamed_N` in ours, not a plain label. The second label (`A` against `/D0`) is KH-690.

### KH-1629: bus geometry corner cases read differently from KiCad (`bus-geometry-residuals`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Cases no corpus file is known to hold: a sheet pin on several bus wires takes the first in the file; bus ends within 0.05 mm; a label up to about 1.8 units off a slanted bus wire (L244); a coordinate ending in an exact half, rounded the other way (L245).

**Harness check (`bd61b912`):** Confirmed (run). A sheet pin inside one bus wire and at the end of another: ours depends on file order, 10.0.8 never joins, 11 RC1 always does, so check again at RC2. Bus ends 0.03 mm apart join in ours only (same rule as KH-1582). Slanted wire: 10 of 147 placements differ. A label at y = 50.00015 is split in ours and joined in KiCad (`schematic/reader.py:1339`).

### KH-1628: directive labels are looked for as `directive_label`; KiCad writes `netclass_flag` (`netclass-flag-not-read`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** KiCad writes a directive label as `netclass_flag`; the reader looks for `directive_label` only. 567 corpus schematics hold the first, none the second. Evidence: L156; `schematic/reader.py:1323`.

**Harness check (`bd61b912`):** Confirmed: 567 corpus schematics hold `netclass_flag`; code `schematic/reader.py:1323`. **Warning for the fix:** adding the token alone makes wrong joins. `build_net_map` treats these items as local labels, so two flags with the same or empty text become one net, which KiCad 10.0.8 and 11 RC1 keep apart (run).

### KH-1627: a chain of about 1,000 bus aliases ends in RecursionError, and a shared member is counted twice (`bus-alias-limits`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A chain of about 1,000 aliases ends in RecursionError; `bus_topology` counts a shared member twice; a vector label that drives a `{DATA}` pin whose alias now has more members gives `bus_width_mismatch` where RC1 maps by position. Evidence: L512.

**Harness check (`bd61b912`):** Confirmed (run): 900 levels pass, 1,100 fail; `DATA = D0 EX`, `EX = D0 D1` expands to `D0 D0 D1` and `member_count` says 3. The third item above, the width mismatch, needs no alias: it is on KH-689.

### KH-1626: a bus alias defined in two ways: we take another definition than KiCad (`bus-alias-order`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** An alias defined in two ways: KiCad 10 takes another definition than we do (probe `order_direct`: KiCad joins F0, we join E0). Until this is fixed KiCad 11 alias members are not expanded in such a design. Evidence: L505.

**Harness check (`bd61b912`):** Confirmed (run, `order_direct`): ours joins `E0`, 10.0.8 and 11.0.0-rc1 join `F0`. `build_net_map` keeps the last definition read; `expand_alias_members` (`schematic/connectivity.py:234`) returns every list unexpanded when two definitions differ.

### KH-1625: `bus_topology.aliases[].resolved_nets` misses members whose net has a prefix (`alias-statistic-bare-name`)

**Severity:** LOW
**Placement:** v3.0.5 (product ruling E-2)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** `bus_topology.aliases[].resolved_nets` misses alias members whose net has a prefix. rosalyn power-board `I2C` 2 -> 0; 73 units at the base. Evidence: L96, RULINGS-12e E-2.

**Harness check (`bd61b912`):** Confirmed on rosalyntg/ultrasound `pcb/power-board/power-board.kicad_sch`: alias `I2C` goes 2 -> 0 while `HV+.SCL`, `HV+.SDA`, `HV-.SCL`, `HV-.SDA` exist. Code: `schematic/audits.py:952`; `unresolved_members` is wrong the same way. The 73 units were not recounted.

### KH-1624: a sheet net renamed by a stronger driver still meets the bus member of its old name (`bus-member-renamed-net`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A sheet net renamed by a stronger driver should no longer meet the bus member of its old name. xDuinoRail Breakout-Railcom8x50: 1 net, and one false VD-DET with bottom net `GND`. Evidence: `survey-12e-BUS.md:42`, `:179`.

**Harness check (`bd61b912`):** Confirmed (run, xDuinoRail-Breakout-Railcom8x50): `GND` holds Q201.3 and R306.1, which KiCad has on `/DCC1`; it is the only merged net on the board. The false VD-DET is R307 / R306, info, `deterministic`.

### KH-1623: with several bus labels on one wire, members of the secondary labels are merged (`secondary-bus-label`)

**Severity:** LOW
**Placement:** 3.1 (product)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** Several bus labels on one wire: only KiCad's driver names the members, the others map onto it. xDuinoRail Debug: 2 merged groups. Evidence: `$W5/surveys/survey-12e-BUS.md:41`, `:180`.

**Harness check (`bd61b912`):** Confirmed (run, xDuinoRail-Debug): `ADC1` holds KiCad's `/M_GPIO8`, `/X_A1` and `/X_A2`; `ADC0` holds `/M_GPIO9`, `/X_A0` and `/X_A3`. Code: `member_aliases` (`schematic/connectivity.py:666`). Duplicate references on that design make other nets look merged; do not count those.

### KH-1622: a bus wire turned into a net by a plain label still joins the buses it touches (`net-typed-bus-wire-passes-buses`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A bus wire that a plain label turned into a net still passes buses through: `D[0..1]` on two sheet pins, joined by a wire labelled `X`, joins `/a/D0` with `/b/D0`; kicad-cli keeps them apart. The base joined more. No corpus unit found. Evidence: kicad6 M1.

**Harness check (`bd61b912`):** Confirmed (run, six variants with a label, global and hierarchical label): ours joins both members across the wire, kicad-cli 10.0.8 keeps all four nets apart. "The base joined more" is not true of every shape: the product's review lists generated designs where the base was exact.

### KH-1621: the name of a hidden power-input pin does not name the net (`hidden-power-pin-net-name`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** A hidden power-input pin's name does not name the net. KiCad 5: 17 nets on fresh netlists (L371). KiCad 6+: hidden pin `VCC` and local label `C7`: we say `C7`, KiCad `VCC` (L246).

**Harness check (`bd61b912`):** Confirmed (run, KiCad 6+): hidden `power_in` pin `VCC` with local label `C7` gives `C7`, kicad-cli gives `VCC`, same pins; the base does the same. The naming loop of `build_net_map` never sees `global_power_pins` (`schematic/connectivity.py`; KiCad 5: `_kicad5_driver_rank`, `:1923`). Related: KH-1580.

### KH-1620: a KiCad 5 net joined through a bus does not always get KiCad's name (`legacy-bus-net-names`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-25, product v3.0.4 Wave 12e handoff; numbered and checked by the harness at `bd61b912`
**Symptom (product):** The name of a KiCad 5 net joined through a bus is not always KiCad's. The joins are right. Two causes:
  1. **A global bus member's spelling.** KiCad 5 names a net after a global bus member; we keep the local spelling. Raemixx500: 459 nets on 11 units. On 42 units with a current netlist, 673 of 1,999 moved nets have KiCad's exact name. Evidence: L409, legacy M-1.
  2. **A name that only one net has loses its sheet path.** datamaskinprosjekt `main_schematic`: the joined net is `HDMI_D2_P`, the board says `/HDMI/HDMI_D2_P`. **11 EMC records are lost** there (205 -> 194): DP-002 error x3, DP-003 warning x6, DP-004 warning x2. No differential-pair record is left on the unit, and the silence is false. Named nets found on the board: 142 of 491 -> 105 of 291. Evidence: kicad6 I1; cause corrected by the fix wave (ledger, "Filing correction").

**Harness check (`bd61b912`):** Confirmed on gate outputs. Raemixx500 root sheet against its own `.net`: the last name part differs on 89 pin-identical nets (1 at the base), 86 of them by case only; `legacy_bus_ties` (`schematic/legacy_reader.py:1144`) joins label keys but offers no name. datamaskinprosjekt: the loss is 11 EMC records in the gate too, 76 -> 65 (the 205 -> 194 above is the run with `--full` board data). It is the only design of 2,042 with full board data that loses differential-pair records. Not recounted: 459 nets on 11 units, 673 of 1,999. Related: KH-690, KH-487.

### KH-1619: `bom_lock` and `missing_mpn` count any non-empty MPN text (`bom-lock-any-mpn`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/schematic/presentation.py:402`; `schematic/audits.py:529`
**Symptom:** they don't use the shared part-number test. Output-changing.
**Harness check:** code read.

### KH-1618: the docs disagree on Xyce (`xyce-docs`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `spice-integration.md:26`, `:198`; `skills/emc/SKILL.md:40`; `spice_simulator.py:550`
**Symptom:** Xyce is 'complete decks only' in one file and offered for PDN checks in the other; `XYCE_PATH` is described for external decks only, but the EMC sweep reads it. Needs a Xyce run.
**Harness check:** the three lines read as stated.

### KH-1617: the Action's PCB search counts directories and AppleDouble files (`action-pcb-search`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `action/detect_project.sh:60-66` (no `-type f`)
**Symptom:** a directory named `*.kicad_pcb` or a `._a.kicad_pcb` counts, and can now trigger the several-PCBs stop; `dirname "$SCHEMATIC"` fails on a path that starts with `-`.
**Harness check:** code read.

### KH-1616: `what_if --suggest-fixes` proposes a fix that rests on a heuristic Vref (`whatif-heuristic-vref`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/what_if.py:1052`
**Symptom:** TPS72301 with a correct -5.03 V design gets 'error 3.4 %' (heuristic 1.22 V, datasheet 1.186 V); positive rails do the same. The suggestion carries `confidence: heuristic`. Product evidence.

### KH-1615: the fab gate's hidden-reference row counts mechanical references and has no waiver under `--strict` (`hidden-refs-mechanical`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** 62 of 439 sampled warnings exist only through H / MH / FID / TP / JP / NT / logo references. The waiver needs a flag or a config key (3.1). The warning itself ships as ruled 2026-12-22.

### KH-1614: a number read as 0 from garbage still feeds DFM-001 and the post-machining distance (`garbage-number-zero`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** `(segment … (width nan))` gives 'Track width 0.0mm' and tier challenging; a stackup `(thickness nan)` adds a false RT-001 and `(depth nan)` removes a true one. A diagnostic is there, except for `(depth deep)`. KiCad refuses such files; corpus 0.
**Related:** KH-1183.
**Harness check:** the width case reproduced at the tip.

### KH-1613: the cross_verify decoupling distance: a nearer IC whose reference is not U overrides a measured pad distance, a nearer connector does not (`cross-decoupling-non-u-ic`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** a cap 1 mm from a connector still warns against an IC 7 mm away by pads. Product evidence.
**Related:** KH-1188 (closed).

### KH-1612: AM-001 drops limit rows with the unit written 'VDC', 'v' or 'Volts', and can print 'exceeds absolute_max nanV' (`limit-units-and-nan`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/lookup_detectors.py:150-163`; `datasheet_verify.py:66`
**Symptom:** the schema allows only `V`; normalise at extraction, or warn. The NaN text appears when no trusted row has a finite maximum. Product evidence.

### KH-1611: `condition_matches` reads 'for 1 s', '10 seconds' and 'load dump' as DC, and '125 degC' as no temperature (`limit-condition-words`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/datasheets/datasheet_types/trust_gating.py:123`
**Harness check:** all four return True at the tip; `125 °C` and `pulse` return False.

### KH-1610: AM-001 / TJ-001 read the 25 °C row even when a steady-state row at another temperature is lower (`limit-row-steady-state`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Ruled 2026-12-22 (maintainer):** v3.0.4 ships the 25 °C row first; this is for a later release, both pickers together (see `two-limit-pickers`).
**Fix direction:** the 25 °C DC pick, lowered by any trusted steady-state row. 0 in the corpus; 558 / 603 of 20,000 synthetic lists.

### KH-1609: two functions pick a datasheet limit row and can disagree in one run (`two-limit-pickers`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/datasheets/datasheet_types/trust_gating.py:140` `best_for_design`; `skills/datasheets/scripts/datasheet_verify.py:56` `_pick_spec_max`
**Symptom:** they differ on six input classes (low-confidence rows, only such rows, NaN / infinite first, unit, pin against domain, stale extraction). The five lookups that still read the first entry (KH-799) go with this.
**Harness check:** code read.

### KH-1608: EX-001 prints 'Add a NoneF' when a capacitor row gives only a typical value (`ex001-nonef`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/lookup_detectors.py:645-657` (`sv.min` printed without a check)
**Harness check:** code read.

### KH-1607: `verify_datasheet` raises IndexError on a manufacturer of only spaces (`blank-manufacturer`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/datasheets/distributor_core/verify.py` (`mfg_upper.split()[0]`)
**Harness check:** reproduced, base and tip. Split from KH-1169.

### KH-1606: `datasheet_page_selector.py` decodes pdftotext output in the locale encoding (`pdftotext-locale`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/datasheets/scripts/datasheet_page_selector.py:188`, `:224`
**Symptom:** the gap KH-1169 fixed in `verify.py`. Also: `distributor_core/verify.py:188-191` decodes UTF-8 without passing `-enc UTF-8`, which an xpdf build needs (MPN matching is ASCII).
**Harness check:** code read.

### KH-1605: `same_part` strips `TR` / `G4` from the requested number (`same-part-suffix-strip`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Harness check:** `same_part("TPS62130RGTR", "TPS62130RG")` and `same_part("STM32G4", "STM32")` are True.
**Related:** KH-808.

### KH-1604: `-o <directory>` ends in a traceback and `-o -` writes a file named `-` (`output-path-directory`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** the traceback comes after `analysis/capability_mode.json` is written. Also: the fab gate without `--text` and with an unwritable `--output` prints no verdict (exit 2, one error line).
**Fix direction:** a clean error before any write.
**Harness check:** `analyze_pcb.py`: rc 1 IsADirectoryError with the capability file written; `-o -` rc 0 and a file `-`.

### KH-1603: `is_negative_rail_name` misses common negative names and accepts two positive ones (`negative-rail-names`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/kicad_core/netnames.py`; used by the regulator detector (`signal_detectors.py:2592`) and LR-001
**Harness check:** False for `VDC-`, `V_MINUS`, `AVEE`, `VBB`, `VCC_N`, `5V-`; True for `VEEPROM` and `VBUS_NEGOTIATED`. Output-changing at the regulator site.

### KH-1602: LR-001 on a negative rail of unknown voltage misses LEDs (`lr001-negative-unknown-voltage`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/validation_detectors.py:1864`
**Symptom:** a single LED on VEE / V- is silent, the rail-end LED of a string is missed, and a backwards string there is not recognised. The polarity should come from the rail name when the voltage is unknown.

### KH-1601: `provider_digikey.py` stores a non-string `access_token` (`digikey-token-type`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/digikey/scripts/provider_digikey.py:88-94`
**Symptom:** the value is stored and rejected on read, so each run asks again.
**Harness check:** code read.

### KH-1600: `is_real_mpn` reads a part number with a `/` as two values (`mpn-with-slash`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** `20.101M/10`, `20.101M/4` (IMO connectors; NilujePerchut/doppelganger_hardware P1 / P2 / P6) are skipped by the datasheet sync and, since the lifecycle audit shares the test, by the audit. 2 of 15,351 distinct corpus MPN strings.
**Harness check:** both return False at the tip; `BAV99/215` returns True.

### KH-1599: the shared number test reads `1_0` as 10.0 (`number-underscore`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/kicad_core/sexp.py` (Python `float` takes underscores, KiCad's lexer does not)
**Reach:** 0 corpus files under all 50 number heads (product census).

### KH-1598: a stackup that does not match the board's copper layers gives other layer distances than KiCad's (`stackup-board-mismatch`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** hand-edited files (an enabled layer missing, or an empty `(stackup)`): DRC 1 / 2 islands against our 1. Product evidence; not re-run here.

### KH-1597: a track that touches only the ring outside a post-machining or back-drill cut stays connected (`ring-contact-after-cut`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** PCB contact model; KiCad `pad.cpp:872-905`, `pcb_track.cpp:2753`
**Symptom:** on a cut layer KiCad's pad shape is the cut circle. Missed RT-001. Goes with the contact-model work (KH-751).
**Harness check:** board `track_annulus_In2_back_cb_0.16`: DRC 1 unconnected in 10.0.8 and 10.0.9, analyzer `unrouted_count` 0.

### KH-1596: a CRLF schematic is written back with LF line ends (`edit-properties-crlf`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/bom/scripts/edit_properties.py:486`, `skills/bom/scripts/sync_datasheet_urls.py:303`
**Harness check:** `edit_properties.py` on a CRLF schematic: 0 CRLF left in 1,097 lines after a one-property edit.

### KH-1595: LTspice gives an inductor 1 mΩ series resistance unless `Rser=0`, so its results can differ from ngspice (`ltspice-inductor-rser`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**Symptom:** from LTspice's documentation, not run: 0.3-6.7 % on the product's decks. SPICE 'pass' means measured and in tolerance, so one deck can pass on one engine and fail on the other.
**Severity note:** the product proposed MEDIUM; LOW until a native log shows it (the #71 reporter's `check_a.log`).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** a native LTspice 26.2.1 log shows `z_f1` at 1.142 and `z_min` at 1.200 times theory; the 1 mOhm default explains both to 0.01 % (recomputed). Placement: v3.0.4, wave 13b (user's ruling).

### KH-1594: a footprint Reference without text puts a list into `silkscreen.hidden_refs`, and a second hidden reference crashes `analyze_pcb.py` (`hidden-refs-list`)

**Severity:** LOW
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/pcb/reader.py:2167-2206`, sorted at `:2394`
**Symptom:** `(fp_text reference (at …))` is read as a reference that is a list; with a named hidden reference beside it the sort raises TypeError.
**Harness check:** reproduced at base and tip. The product proposed MEDIUM; filed LOW because kicad-cli 10.0.8 and 10.0.9 both refuse such a board (rc 3; the same board with a name loads) and 0 of 21,350 corpus outputs have it.

### KH-1593: one over-long manifest `file` or citation `mpn` aborts the whole Deep Review gate (`deep-review-long-name`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/review/scripts/deep_review_gate.py` `find_pdf`
**Symptom:** OSError 'File name too long' ends the run instead of quarantining one finding.
**Harness check:** `find_pdf(dir, 5000-character mpn)` and an over-long manifest `file` both raise, base and tip.

### KH-1592: RS-001 does not check the input of a load switch whose output pin is typed `power_out` (`rs001-switch-power-out`)

**Severity:** MEDIUM
**Placement:** v3.0.5 (harness default; the product places it)
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff; numbered and checked by the harness at `d77d869d`
**File:** `skills/kicad/scripts/signal_detectors.py:5438-5441` (only `mux_refs` are exempt)
**Symptom:** TPS22917 / 22918 / 22919, RT9742, FPF2002, AP22814 and most TPS2051C / MIC2026 stock symbols type VOUT `power_out`, so the switched rail counts as sourced although the switch input has no source.
**Harness check (`d77d869d`):** synthetic TPS22918 with VIN on an unsourced +5V: VOUT typed `output` or `passive` gives RS-001 on the switched rail and on +5V; typed `power_out` only on +5V. Corpus reach not measured. Output-changing.

### KH-1591: `merge_results.py` resolves a relative PDF path against the cwd (`merge-local-path-cwd`)

**Severity:** LOW
**Placement:** v3.0.5
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff §4; numbered and checked by the harness at `d77d869d`
**File:** `skills/datasheets/scripts/merge_results.py:151-157` `_local_path`
**Symptom:** the stored `local_path` depends on the folder the merge runs in.
**Harness check:** code read. Placement ours: the product left it open.

### KH-1590: a hidden Reference that a `${REFERENCE}` silkscreen text shows counts as hidden (`silk-ref-text`)

**Severity:** LOW
**Placement:** v3.0.5
**Discovered:** 2026-12-22, product v3.0.4 Wave 13a handoff §4; numbered and checked by the harness at `d77d869d`
**Symptom:** `silkscreen.hidden_refs` and the fab gate's new row look only at the Reference field.
**Related:** KH-1114 (closed).

### KH-1588: the tokenizer's `#` line-start test is quadratic on one-line files; octal `\400` wraps to NUL (`tokenizer-line-start`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (l), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1587: cross-references stay literal on `merge_top_level_sheets` peers; title-block text gets six expansion passes (KiCad: one) (`peer-cross-references`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (k), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1586: the project name comes from the schematic stem, not the `.kicad_pro` stem; mixed path normalisation; a single-entry `top_level_sheets` with a non-nil uuid is not applied (`project-name-from-stem`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (j), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** the single-entry uuid is not a defect (survey HP). **Open:** the project name taken from the schematic stem (`schematic/hierarchy.py:341`) and mixed path normalisation.

### KH-1585: a multi-unit line takes DNP / exclusion from its first in-BOM unit in parse order; duplicate single-unit refs keep one copy's fields where KiCad's BOM merges them; `compute_statistics` takes the first record per ref (`multi-unit-bom-first-unit`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (i), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1584: the `.pro` `LibName` / `LibDir` regexes scan the whole file including `[pcbnew/libraries]` (487 `.pro`); a bare name with no cache falls back to the first table row; the last of duplicate table nicknames wins (`pro-libname-scope`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (g), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1583: legacy instance rules not modelled: an unshared screen up to format 20200310 uses the field (24 files); the KiCad 6 first-instance fallback follows `symbol_instances` order; a duplicate path keeps the last entry (KiCad: the first); a uuid group mixing `""` and a value takes the fast path (`legacy-instance-rules`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (f), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1582: the junction union uses the 0.05 mm bus tolerance where KiCad is exact; the unterminated range `D[1..3` is not reproduced (`junction-union-tolerance`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (e), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** bus ends 0.03 mm apart join in ours and not in KiCad (run; `_build_clusters`, `schematic/connectivity.py:396`). Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1581: duplicate-number jumpers are grouped by the expanded pin number; KiCad uses the raw number and the first pin only (`duplicate-number-jumper`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (d), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1580: a hidden power-in pin with an alternate names its net from the alternate; KiCad uses the base name (`schematic/connectivity.py`) (`hidden-power-pin-alternate`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (c), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1579: `power_symbol_drives` checks only `pins[0]`; KiCad decides per pin (`power-symbol-first-pin`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (b), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Not in wave 12e: v3.0.5 or its own lane (product).

### KH-1578: PCB, EMC and cross callers read net `0` as a signal: `0` as ground needs the schematic rails (`ground-zero-net`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** product 3.0.x Wave 3b Part A (2026-10-27); split from KH-695 per the v3.0.4 rulings handoff §5
**Symptom:** as titled. Split from the umbrella KH-695, item (a), at the product's request; the text and history of the umbrella are in FIXED.md. Not re-verified at the split.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: wave 12g (product, 12e plan).

### KH-1577: PR-DET names an unfitted inductor (`prdet-unfitted-inductor`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-22, product v3.0.4 rulings handoff N-e; numbered and checked by the harness at `d77d869d`
**Symptom:** 65 records in 39 units (product count) name a DNP inductor; `af6ace0d` dropped unfitted caps only. Not judged per record.
**Harness check:** 6 records in 4 units of a 3,000-output sample, e.g. asynthosc U2 / L1.

### KH-1576: PD-002 can never fire (`pd002-unreachable`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-22, product v3.0.4 rulings handoff N-d; numbered and checked by the harness at `d77d869d`
**File:** `skills/emc/scripts/emc_formulas.py:675` `find_anti_resonances`; `skills/emc/scripts/emc_rules.py:3848`, `:3946`
**Symptom:** called with a target, the function returns only the peaks over it, so the branch for peaks within the target never runs.
**Fix direction:** make it reachable (adds info findings, count not measured) or remove the branch.
**Harness check:** code read, confirmed.

### KH-1575: SPICE divider and feedback `error_pct` ignores the sign of the expected value (`spice-error-pct-sign`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-22, product v3.0.4 rulings handoff N-c; numbered and checked by the harness at `d77d869d`
**File:** `skills/spice/scripts/spice_templates.py:360`, `:1019`
**Symptom:** the benches compute `abs(sim - exp) / exp * 100`, so a negative expected value gives a negative error and always passes. Reach 0 today: Vin is never negative.
**Fix direction:** divide by `abs(exp)` in the same commit as any fix that makes Vin signed (KH-719, KH-1561).
**Harness check:** code read, both lines as stated.

### KH-1572: a second property that claims a mandatory field name — KiCad 10.0.9 and 11.0.0-rc1 keep the first, we keep the last as 10.0.8 did, and the `duplicate_value_field` note says "KiCad 10 reads the last" (`mandatory-field-first-wins`)

**Severity:** MEDIUM (a part's Value, Datasheet or Description differs from what current KiCad shows; the note that explains it names the wrong behaviour)
**Placement:** v3.0.4, wave 13b (after 12e)
**File:** `skills/kicad/scripts/schematic/reader.py:483-491` `mandatory_property` (case-folded name match, the last one wins; KH-711), callers `:223`, `:226`, `:950`, `:961-963`; `:1169` `_dropped_values`; `skills/kicad/scripts/schematic/audits.py:1175-1185` (the `duplicate_value_field` message). At `84dd153f`.
**Discovered:** 2026-12-21, harness, v3.0.4 kickoff ask 2(b): kicad-cli 10.0.8 → 10.0.9 on the quick_200 roots (`results/v304_k1009/README.md`, section (b), class F)
**Target:** v3.0.4 (the product rules which reading to follow)

**KiCad change:** `db68fe6344` in 10.0.9 ("eeschema: keep a symbol's value when a field name differs only in case", `sch_io_kicad_sexpr_parser.cpp` `parseSchField`; cherry-pick of master `4e08eaed7d`, which 11.0.0-rc1 `0e262c7df6` contains). When a placed symbol holds a second property whose name matches a mandatory field name without regard to case (`Value` + `Value`, `Datasheet` + `DATASHEET`, `Description` + `DESCRIPTION`), 10.0.8 let the later one take the field over. 10.0.9 keeps the first and stores the later one as a user field `<name>_<n>` (`Value_1`, `DATASHEET_1`). The commit message says KiCad 9 kept a case variant as a separate field, so 10.0.0..10.0.8 are the odd ones out.

**Observed:** 72 of 3,170 quick_200 netlists differ between 10.0.8 and 10.0.9, all by this change (1,881 components, 0 residual, `classify_fields.py`); connectivity is identical. The shown text changes on 1,857 components in 17 repos: Datasheet 1,758 (1,754 from a URL to empty: `Datasheet ""` first, `DATASHEET "<url>"` later, SnapEDA / Ultra Librarian style; 33 of the 44 units are gingerologist/am64x), Value 75 (GoodEarthWeather myKicadProjects: `Value "0.22uF"` then `Value "710-885012206073"`), Description 24. The analyzer at `84dd153f` shows the 10.0.8 text on all 1,857 (`analyzer_vs_fields.py`), and its 75 `duplicate_value_field` notes read "KiCad 10 reads the last and shows '710-885012206073', ignoring '0.22uF'", which 10.0.9 contradicts. KH-1039's whole-corpus census of the exact-name Value case was 995 notes on 38 units (`6138b126`); there the last copy is often the empty hidden one from Eagle imports, and 10.0.9 shows a value where 10.0.8 and we show none. Checked on two of KH-1039's boards outside quick_200: BelaPlatform bela-hardware `cape/bela_cape_rev_C1/bela_cape_3.kicad_sch` 31 of 36 components (C16 `~` → `47uf`), CapableRobot capable_jetson_carrier `fpga.kicad_sch` 3 of 66 (U13 `~` → `LP5907MFX-1.2/NOPB`).

**Corpus reach (source scan, 2026-12-21, `results/v304_k1009/corpus_dup_fields.py` → `corpus_dup_fields.json`):** 31,223 `.kicad_sch` files in the corpus clones; **336 files in 134 repos** hold a placed symbol with two properties that claim one mandatory name. Symbols whose first and last text differ, so 10.0.8 and 10.0.9 show different text:
- Description 1,932 (exact name 1,284, case variant 648): 416 gain a text in 10.0.9 (the last copy is empty), 568 lose it (the first is empty), the rest swap texts. embeddedos-org/www.embeddedos.org has the largest group: every part carries the library text first and the designer's own text second, so 10.0.9 shows "Unpolarized capacitor, small symbol" where 10.0.8 and we show the designer's line (eos-kl25-board: 82 of 82 components, checked with both binaries).
- Datasheet 1,179 (case variant 1,169, all `Datasheet ""` then `DATASHEET "<url>"`: 10.0.9 shows none; gingerologist/am64x, horychen/ProjectEureka).
- Value 595 (exact 174, case 421): **485 gain a value in 10.0.9** (the last copy is empty: Arty100T, bela-hardware), the rest swap texts (GoodEarthWeather: `0.22uF` first, an order code last). Another 85 sit in KiCad 6 files with a root `symbol_instances` block, which may write the Value back in both versions (it does on GoodEarthWeather powerAmp_RevB, it doesn't on bela_cape_rev_C1); not resolved per symbol.
- Footprint 19 and Reference 28 (in KiCad 7+ files the `instances` block sets the reference, so the property text rarely shows).
The 2(b) netlist set covers only schematics with a `.kicad_pro` (72 units). The embeddedos boards have none, which is why its Description count (24) is so far below the scan's.

**Fix direction:** follow 10.0.9 / 11: the first property to claim a mandatory name keeps it; a later one becomes a user field `<name>_<n>` (first free n in 1..9), so the later Value text and a `DATASHEET` URL stay readable. Reword the note (which KiCad versions show which text). A KiCad 6 file's root `symbol_instances` still writes Value and Footprint back after the properties are read. This reverses the KH-711 / KH-1039 ruling "keep the KiCad 10 reading" only in that KiCad 10 itself changed at 10.0.9; the 2026-11-07 ruling was made against 10.0.8.

**Ruling 2026-12-22 (user):** follow KiCad 10.0.9 / 11.0.0-rc1: the first property that claims a mandatory field name keeps it, a later one becomes the user field `<name>_<n>`. This replaces the 2026-11-07 ruling on KH-1039, and the `duplicate_value_field` text changes with it. The netlist oracle moves to 10.0.9 with this fix; until then it stays 10.0.8, and field-level comparisons name the binary. Not ruled: reading `Datasheet_<n>` as a fallback (the 13b survey measures it). Extra case: CapableRobot `fpga.kicad_sch` U13 (from KH-1226, closed as a duplicate).

### KH-1567: a file that is not read as a board still gets `trust_level` "high" and a TE-001 "Test point coverage: 0/0 nets (100%)" (`unread-input-trust-high`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** At `84dd153f`: the PCB analyzer's trust summary and TE-001 run on an empty board model after `pcb.pipeline.read_board` refuses the input (the run exits 0 by ruling R14, KH-482).
**Discovered:** 2026-12-20, product v3.0.4 fork survey (`F/kh-filings-forks.md` N1, `F/report-B.md` S1, from MaximGorbunov/kicad-happy-dsh `c3ad8447`, whose exit-2 change is declined by R14); checked by the harness at `84dd153f`
**Target:** v3.0.4

**Observed** (`results/v304_forks/n1_*.json`, `product_5274641` on copies):
- `hello.kicad_pcb` (the text "hello"):
  - exit 0;
  - `diagnostics`: "hello.kicad_pcb is not a KiCad board (.kicad_pcb): it starts with 'hello'", effect "file not read as a board";
  - `trust_summary.trust_level` high;
  - one finding: TE-001 info "Test point coverage: 0/0 nets (100%)".
- A schematic renamed `.kicad_pcb` (BlueJayRacing AD7175-8) gives the same, with "it starts with 'kicad_sch'".
- `hello.kicad_sch` through the schematic analyzer: trust high and only LC-007 info. Harmless.

**Fix direction:** no TE-001 when there are zero nets, and no "high" trust when the input was not read. Values change, no keys are added.
**Gate budget (when fixed):** reach not measured; the corpus holds few unreadable `.kicad_pcb` files.

**Ruling 2026-12-22 (v3.0.4):** (R6) no TE-001 when a board has zero signal nets (4,050 units); unread inputs (21 units) get a trust level other than high.

### KH-1566: a feedback divider whose top resistor sits on the regulator's switch node is taken as the output divider, and nothing flags the wiring (`fb-divider-top-on-sw`)

**Severity:** LOW (1 board checked; each such board hides a wiring error behind a plausible `estimated_vout`)
**Placement:** v3.0.4, wave 13b (estimate dropped); 3.1 (wiring finding)
**File:** `skills/kicad/scripts/signal_detectors.py:2532-2545`: the regulator's divider pick sorts a divider topped by the output rail first, but accepts any divider on the FB net whose top has a DC path (`_top_has_dc_path`), including one topped by the switch node. At `84dd153f`.
**Discovered:** 2026-12-20, harness, side find while verifying the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 5, Gokasimov U7)
**Target:** v3.0.4

**Observed:**
- Gokasimov/STM32-Sensorless-BLDC-Control U7 MP1482. The kicad-cli 10.0.8 netlist has:
  - `Net-(U7-FB)` = R24.1, R29.1, U7.5;
  - `Net-(U7-SW)` = C14.2, C28.2, L1.2, R24.2, U7.3;
  - `+3V3` = L1.1, R25.2 and the loads.
- The analyzer's divider record has `top_net` `__unnamed_4` (the SW net). The regulator gets `feedback_divider` R24 / R29, `sw_net` `__unnamed_4`, `output_rail` `+3V3`, an estimate (2.888 V, see KH-1552), and no finding.
- **Candidates:** a scan of the v3.0.3 regen outputs for records whose divider top has a pin on the record's own `sw_net` gives 10 records from 7 owners (scan: `results/v304_kh_candidates/E/rtop_sw.py`, output `rtop_sw.out`).
  - Gokasimov ×2 (Board2 and PowerRegulation sheets) is the checked case.
  - On CausticLime1 VPSUBoard XL6019E1, Fife 18650-BMS TPS61040, justsem RP2040-868 SD8942 and nikhilsudhir midi2BLE MT3608 ×2, `sw_net` equals `output_rail`. That is a switch-node / output mix-up, not checked.
  - GoodEarthWeather LMR51430 ×2 and borzeman AP2971: not checked.

**Fix direction:**
- A divider whose top is on the switch node (or on any net other than the output rail or a pass-through to it) is a wiring-error finding, and no estimate is made from it.
- Check the 4 `sw_net == output_rail` records separately.

**Gate budget (when fixed):** a new finding and a dropped `estimated_vout` on those regulators.

### KH-1565: the lifecycle audit drops a part number with no digit (`USB-A-S-RA-TSMT`) before it reads the part's distributor PN, and counts the part as "without MPN" (`lifecycle-letter-only-mpn`)

**Severity:** LOW (a few connector and switch parts lose their lifecycle check)
**Placement:** 3.1 (JSON list)
**File:** At `84dd153f`.
- `skills/kicad/scripts/lifecycle_engine.py:259-266`: `_is_real_mpn` needs a letter and a digit.
- `:973-975`: the skip runs before the DigiKey / Mouser PN is read, so a part that has one is dropped too.
- The datasheet sync keeps such parts (`skills/datasheets/distributor_core/inputs.py:180`).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 17). The sacmap-rev2 board is not on the harness box and was not re-run.
**Target:** v3.0.4

**Observed:**
- In an offline probe (`results/v304_kh_candidates/D/`), J1 `USB-A-S-RA-TSMT` is counted in `components_without_mpn` and gets no row.
- In the corpus MPN snapshot (`results/extracted_mpns.json`), 58 of 16,332 rows (46 distinct values) have no digit. Most are placeholders ("DNP", "Generic"). Some are real, e.g. Adam Tech `USB-A-S-RA` (QuokkADB) and `USB-AP-S-RA-SMT` (STM32WLE5_RF_dongle).

**Fix direction:**
- Accept a letter-only MPN when the row has a manufacturer or a distributor PN.
- Otherwise list the refs as skipped, not as "without MPN".

**Gate budget (when fixed):** none in the offline lanes (lifecycle needs the network).

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** a letter-only MPN is looked up when a DigiKey / Mouser number stands beside it (afbc00e4). Open: such parts still count in `components_without_mpn`; a manufacturer alone is not enough (ruled).

### KH-1563: the datasheet sync never re-checks a stored verdict, and treats a comma list of MPNs ("1012, 1012C") as one MPN (`datasheet-verdict-recheck`)

**Severity:** LOW (an index written before the FIXED KH-605 identity fix keeps a "verified" mark that the current checker would not give)
**Placement:** v3.0.5
**File:** At `84dd153f`.
- `skills/datasheets/distributor_core/verify.py:194-195`, `:241-242`: the MPN is searched for in the text of the first 3 pages.
- `verify.py:293`: the verdict is stored once, at download.
- `skills/datasheets/distributor_core/sync.py:344-364`: an `ok` entry whose file is present goes to `already_present` and keeps its `verification`; only `--force-all` refreshes it.
- `inputs.py:53-66`: `is_real_mpn` passes "1012, 1012C", and the field is never split. The lifecycle code does split it (`lifecycle_engine.py:269-288`, FIXED KH-898).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 2: BT1 "verified" against a 1013 / 1012C page; index from March 2026).
- The sacmap-rev2 index and PDF are not on the harness box, so whether that PDF is the wrong part is unsettled.
- At `aedb369c` (2026-03-13) the sync verified against DigiKey's returned MPN: KH-605's root cause.

**Target:** v3.0.4

**Observed:** synthetic page naming Keystone 1013 / 1012C (`results/v304_kh_candidates/D/d1_probe.py`):

| Checked against | Result | Note |
|---|---|---|
| "1012, 1012C" (what 3.0.3 uses) | `likely` | |
| "1012C" (the March code's DigiKey MPN) | `verified` | |
| "1012" | `verified` | a substring of 1012C |

`same_part("1012, 1012C", "1012C")` is False.

**Fix direction:**
- Re-run `verify_datasheet` on already-present entries (local, no download).
- Split MPN fields as `_mpn_alternatives` does and verify against each alternative.

**Gate budget (when fixed):** none in the offline lanes.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** stored verdicts are re-checked and each listed MPN is verified (88cd36cf). Open, reproduced: `same_part("1012, 1012C", "1012C")` is False, and `1012` still verifies inside `1012C` (substring test).

### KH-1562: capacitor dielectric defaults to X7R when the value and description name none; the MPN is never decoded, and the PR-DET derating still reads as deterministic (`cap-dielectric-default`)

**Severity:** LOW (derived fields, but EMC reads `derating_factor`, `skills/emc/scripts/emc_rules.py:3436`)
**Placement:** v3.0.4, wave 13c
**File:** At `84dd153f`.
- `skills/kicad/scripts/kicad_core/passives.py:130-156`: `classify_dielectric` reads value + description and returns `'X7R'` at `:156`.
- `skills/kicad/scripts/schematic/pipeline.py:689-692`: only value and description are passed.
- `pipeline.py:739-748`: the rated voltage comes from the value, else 6.3 V.

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 15, LMK212BBJ226MG-T). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:**
- A copy of Cris080 with C5 given the MPN LMK212BBJ226MG-T: `dielectric` X7R, `derating_factor` 0.927, PR-DET `confidence: deterministic`, and no source on the capacitor fields.
- Taiyo Yuden (TY-COMPAS, MSASL21GBB5226MTNA01 = LMK212BBJ226MG-T) lists the part as X5R, 10 V, 22 µF, 0805.
- Corpus: asmr-systems eurorack_to_3v3 TMK105BJ104KV8F (BJ = X5R) is read as X7R, derating 0.626.
- Size of the error for 0603 at 3.3 V on 6.3 V: X7R 0.726 vs X5R 0.576.

**Fix direction:**
- Decode dielectric and rated voltage from cited maker part-number schemes (Taiyo Yuden, Murata, Samsung, TDK).
- Otherwise mark the dielectric as assumed and lower the derating confidence.

**Reach:** at most 52 repos carry a Taiyo Yuden `*MK***BJ` MPN. Boards whose description says X5R are already read right.
**Gate budget (when fixed):** capacitor `dielectric` / `derating_factor` on X5R-by-MPN parts; EMC downstream.

### KH-1561: the SPICE divider bench drives a battery-topped divider at a guessed 3.3 V or 3.7 V, ignores the analyzer's rail voltage, and does not report the stimulus (`spice-divider-stimulus`)

**Severity:** LOW (status unaffected, since the bench compares the ideal divider with itself (KH-716), but the reported `vout_V` is wrong for the design)
**Placement:** v3.0.4, wave 12g
**File:** At `84dd153f`.
- `skills/spice/scripts/spice_templates.py:308`: `generate_voltage_divider`, default `vin=3.3`.
- `:340`: `_infer_voltage(top_net)`.
- `:923-948`: `_infer_voltage` reads a leading number, VBUS / USB as 5, "VBAT" / "BATTERY" as 3.7, otherwise 3.3.
- The analysis JSON with `rail_voltages` is passed in (`simulate_subcircuits.py:243`) but not read by this generator.
- `spice_results.py:186-233` writes only `expected.ratio`, `expected.vout_V` and `simulated.vout_V`; the stimulus appears only in the deck comment.

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 18, R17 / R18 sense of a 3.0 V pack driven at 3.3 V). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:**
- Probe: `BAT+`, `+BATT`, `BATT`, `V_BAT`, `BAT_3V` give 3.3; `VBAT_3V0` gives 3.7.
- In a corpus sample of 400 battery-topped dividers, 201 `+BATT` benches run at 3.3 V.
- theBrutzler/IndiaNavi has `rail_voltages['+BATT']` = 4.14, and its bench still runs at 3.3 V.

**Related:** KH-716, KH-1482 (another bench on a default 3.3 V), KH-719 (`_infer_voltage` loses a rail's sign).
**Fix direction:**
- Take Vin from `context['rail_voltages']` first, then the name.
- Record `expected.vin_V` and its source (rail map / name / default).
- A defaulted stimulus is `info`.

**Gate budget (when fixed):** spice-offline divider benches on battery-topped dividers (`vout_V`, new `vin_V`).

**Ruling 2026-12-22 (v3.0.4):** (R18) no real criterion gives info / skipped with a reason.

### KH-1559: routing and assembly counters mix populations: the fab gate's "All nets routed (61/61)" counts single-pad nets, the schematic counts a through-hole part as SMD unless its footprint name says through-hole, and `unique_footprints` counts package classes (`counter-populations`)

**Severity:** LOW (report counters; no finding moves)
**Placement:** v3.0.4, wave 13c
**File:** At `84dd153f`.
- **Gate routing:** `skills/kicad/scripts/fab_release_gate.py:64`, `:66`, `:81` print `total_nets_with_pads` over itself. `pcb/routing.py:34-40` and `:92` count every net with at least one pad.
- **Schematic SMD / THT:** `schematic/system_analyses.py:2464`, `:2499-2507` (`assembly_complexity.smd_count` / `tht_count`) count any footprint without "tht", "through_hole", "dip" or "to-" in its name as SMD.
- **Schematic `unique_footprints`:** `:2537-2553` counts package classes.
- **PCB SMD:** `statistics.smd_count` (`pcb/presentation.py:62`, the footprint `smd` attribute) and FD-001 `smd_component_count` (`pcb/assembly.py:991-994`, any footprint with an SMD pad) are two definitions, neither labelled.

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 20: routing 60 / 60 with 21 NC nets; SMD 48 / 50 / 52 / 53; `unique_footprints = 3`). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed (a copy of JD-Engineering-UK talky-toaster):**
- "All nets routed (61/61)", with 28 single-pad `unconnected-*` nets among the 61 and `routed_nets` 33. On ping-dev-kit, 121 of 350 nets are single-pad.
- SMD counts:
  - 32 in PCB statistics;
  - 34 in FD-001, which adds TP3 / TP4 and J1 (through-hole with SMD pads);
  - 37 in the schematic, with `tht_count` 0: the PinSocket parts TP2 / J3 count as SMD.
- `assembly_complexity.unique_footprints` 5 (0402, other_SMD, 0603, QFN, 1812) vs `bom_optimization.total_unique_footprints` 15.

**Fix direction:**
- The gate prints routed nets over multi-pad nets.
- The schematic takes through-hole / SMD from the library footprint (or the PCB attribute when cross-checked).
- Rename `unique_footprints` to what it counts, or count footprints.
- Name the two PCB SMD definitions.

**Gate budget (when fixed):** schematic `assembly_complexity` counts; gate text.

### KH-1558: DP-005 skips a differential pair whose nets have no P/N-style names, says no pair was classified, and measures only up to the first in-line part (`dp005-unnamed-pair`)

**Severity:** LOW (a silent skip with a wrong reason on a common USB layout; the length check is warning-level)
**Placement:** v3.0.4, wave 12i
**File:** At `84dd153f`.
- `skills/kicad/scripts/cross_analysis.py:1212-1260`: `_find_diff_pairs` pairs only nets that are marked differential and match a name suffix.
- `:1273-1276`: the skip reason "no differential pairs classified in schematic net_classifications".
- `:1277-1284`: lengths per net only.
- The same name pairing is in EMC DP-001 / 002 (`skills/emc/scripts/emc_rules.py:2306-2318`), `cross_verify.py:251-274` and the schematic `differential_pairs` (`schematic/net_analysis.py:1621-1650`).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 13: USB D+ / D− on `__unnamed_11/12`, the path through U4 USBLC6-2SC6, full U1 → J1 skew 6.34 mm). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:** a direct call with two classified nets, 10 mm and 16.34 mm long (`results/v304_kh_candidates/C/c4/`):
- Named `__unnamed_11` / `__unnamed_12`: no pair, the skip reason above, no finding.
- The same data named `USB_D+` / `USB_D-`: "Diff pair USB_D+/USB_D-: length mismatch 6.3mm (48%)".
- Nothing follows a path through an in-line part. A flow-through ESD array (USBLC6-2: I/O1 on pins 1 / 6, I/O2 on pins 3 / 4, harness `datasheets/USBLC6_2-d62be247.pdf` p1) makes two nets per line, so each net is measured only up to the array.

**Related:** FIXED KH-567 (DP / DM suffixes), KH-1350 (net class building).
**Fix direction:**
- Pair from the record that classified the nets (connector pin pairs, interface P / N fields), not from names.
- Measure through pass-through parts (ESD arrays with paired pins, series resistors, common-mode chokes).
- Say "unpaired" in the skip reason.

**Gate budget (when fixed):** new DP-005 / DP-00x findings on unnamed or through-part USB pairs.

### KH-1557: the sleep audit's always-on total counts loads on rails it marks as off in sleep, and never treats a load-switched rail as switchable (`sleep-audit-always-on-total`)

**Severity:** LOW (an estimate section)
**Placement:** v3.0.4, wave 13c
**File:** At `84dd153f`.
- `skills/kicad/scripts/schematic/system_analyses.py:763-778`: every non-pull-up entry goes into `always_on_uA`, `total_estimated_sleep_uA` and the "Always-on current" line, whatever its `likely_state`.
- `:676-685`: a regulator-EN-switched rail counts only in the realistic figure, and only when EN reads `controlled`.
- `:705-709`: pull-ups on a disabled rail stay worst-case.
- Load switches:
  - PR-DET drops them (`signal_detectors.py:2164-2176`);
  - `build_power_sequencing_graph` knows them (`domain_detectors.py:5508`), but the sleep audit does not read it (`schematic/pipeline.py:1299-1301`).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 8: "always-on" includes +5V, which is off in sleep). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:**
- Insight-Wisconsin FES_Hardware: "Always-on current: 20020.6 uA". That includes D6 (20 mA) and R9, both "rail disabled during sleep", and U2 (15 µA, "can be disabled via EN"), while `realistic_total_uA` is 1454.
- Bergi84/GrowOMatic +3V3: the same pattern.
- On both boards EN is in fact tied to VIN (the KH-439 2026-12-08 addendum). The contradiction between the headline and the entries is this KH.

**Related:** KH-439.
**Fix direction:**
- Build the always-on total from the entries that still conduct.
- Add load-switch outputs with a controlled enable to the switchable rails.
- Zero the pull-ups on a disabled rail.

**Gate budget (when fixed):** `sleep_current_audit` totals and observations.

### KH-1556: LD-DET checks only pins 1 and 2 of an LED, so transistors that drive the other channels of an RGB LED get no `led_driver` (`ld-det-multi-pin-led`)

**Severity:** LOW (an info detector; the power budget has modelled multi-die LEDs since KH-1360)
**Placement:** v3.0.4, wave 13b
**File:** `skills/kicad/scripts/signal_detectors.py:4387-4389`: an LED counts only if `get_two_pin_nets` (`kicad_types.py:294-304`, pins "1" / "2") puts it on the resistor's far net. At `84dd153f`.
**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 5: Q1 of three identical drivers found, Q2 / Q3 `led_driver: None`). FIXED KH-432 records sacmap's RGB LED with three cathode resistors, which fits; the sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:**
- Synthetic (`results/v304_kh_candidates/B/b4/`, connectivity checked against the kicad-cli netlist): three NPN + 330 Ω drivers into one LED_ARGB (A = 1, RK = 2, GK = 3, BK = 4).
  - Q1 is LD-DET; Q2 / Q3 are only TR-DET.
  - The same drivers into three discrete LEDs: 3 / 3 detected.
- Corpus: bad-alloc-heavy-industries/SPIFlashProgrammer Processor. Q3 (R15 to RK, pin 2) is LD-DET; Q4 (R18 to BK, pin 4) gets nothing.

**Fix direction:** match against all of the LED's pins (`ref_pins`) and take the anode / common pin of the same die for `power_rail`.
**Reach:** about 62 transistor records / 35 units / 12 repos (harness agent filter on the v3.0.3 regen outputs).
**Gate budget (when fixed):** LD-DET records added on multi-pin LEDs.

### KH-1555: UC-001 gives the device-side VBUS capacitor advice on USB host ports (a Type-A receptacle fed from a rail) (`uc001-host-port-role`)

**Severity:** LOW (wrong advice on a warning)
**Placement:** v3.0.4, wave 13c
**File:** At `84dd153f`.
- `skills/kicad/scripts/schematic/system_analyses.py:3019-3065`: UC-001 looks only for capacitors on the connector's VBUS net and never decides host or device. Wording at `:3119-3126`.
- `is_device_port` (`:2722`) and `vbus_driven` (`:3029`) feed only UC-004 (`:3081-3092`).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 4, a USB-A host port). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:**
- CapnKernel/openkayo J6 / J7 (USB_A, VBUS from +5V through F2 / F1): "USB 2.0 recommends >=1uF bulk + 100nF…", "Add bulk (>=1uF) + 100nF".
- Twisted-Fields/acorn-robot-electronics J7 "USB HOSTING OUT": the same advice.

**Expected:** on a downstream port, the host-side bulk rule (USB 2.0 §7.2.4.1, 120 µF low-ESR; per port vs per hub is read differently), or role-neutral wording.
**Fix direction:**
- Decide the port role first:
  - host: a Type-A receptacle, or VBUS fed from a rail through a fuse / switch / regulator;
  - device: B, micro-B or a sink;
  - otherwise unknown.
- Word UC-001 and UC-004 by role.

**Reach:** UC-001 on Type-A connectors: 177 records / 119 units (regex, includes some plugs); 15 have a fuse on VBUS.
**Gate budget (when fixed):** UC-001 text / severity on host ports.

### KH-1554: the power budget adds no load for a USB host port, so a rail that feeds a Type-A receptacle (directly or through a fuse) is under-counted (`power-budget-usb-host-load`)

**Severity:** MEDIUM (thermal and TW-001 read the budget). This is the half of FIXED KH-432 that named "the VBUS consumer behind the PTC". Its fix made a fuse a pass-through, but only for IC and LED loads.
**Placement:** v3.0.4, wave 13c
**File:** At `84dd153f`.
- `skills/kicad/scripts/schematic/system_analyses.py:1696-1734`: IC loads.
- `:1786-1864`: LED loads.
- `:1685-1694`: the fuse pass-through.
- Connectors are never loads.

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 14: the +5V budget has no load for J1, a USB-A host port behind F1). The sacmap-rev2 board was not re-run.
**Target:** v3.0.4

**Observed:** CapnKernel/openkayo, re-run on a copy: the +5V budget is 10 mA (VR2 only), although the J6 / J7 USB_A downstream ports hang off +5V through F2 / F1.
**Expected:** a host port draws up to what it may supply: USB 2.0 §7.2.1 gives five unit loads (500 mA) for a high-power port, USB 3.x gives 900 mA, or the limit of a current-limited switch in the path.
**Fix direction:**
- Give a host port (a Type-A receptacle or a Type-C source whose VBUS comes from a rail, directly or through a fuse or switch) an assumed load.
- Mark it as an assumption that project config can override.
- If the product rules off-board loads out of the budget, this becomes roadmap and the KH-432 close note should say so.

**Gate budget (when fixed):** `power_budget.rails[*].estimated_load_mA` up on boards with host ports; thermal / TW-001 downstream.

**2026-12-20 ruling (user, v3.0.4 kickoff; product `SCOPE-v3.0.4.md`): in scope, fixed in v3.0.4.**
- A USB host port counts in the power budget at what it must supply: USB 2.0 500 mA, USB 3.x 900 mA, or the limit of a current-limit switch in its path. A host port is a Type-A receptacle, or a Type-C source whose VBUS comes from a rail directly or through a fuse or switch.
- It uses the same `{ref, value, estimated_mA}` entry shape as IC loads (`system_analyses.py:1718-1733` at `84dd153f`), so no key is added.
- KH-432's close note needs no amendment. The "becomes roadmap" branch of the fix direction above is void.
- The product's survey budgets the downstream thermal / TW-001 moves.

### KH-1553: VD-003 takes the voltage across a resistor from a net's name or from a raw regulator estimate: the bottom resistor of a divider whose tap is named `24V_Vsens` reads as 24 V across it (`vd003-voltage-from-name`)

**Severity:** MEDIUM (false errors: 14 of the 30 VD-003 records on the v3.0.3 regen outputs)
**Placement:** v3.0.4, wave 13b
**File:** At `84dd153f`.
- `skills/kicad/scripts/schematic/system_analyses.py:856-863`: `_estimated_rail_voltage` tries a regulator's `estimated_vout` on the net, then `ctx.rail_by_net`, then the name.
- `:1077-1092`: a resistor with one end on a "power" net and the other on ground gets |V(net)| across it.

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 2)
**Target:** v3.0.4

**Observed (copies, `results/v304_kh_candidates/B/b1/`):**
- **Bergi84/GrowOMatic mainControl R7:** 1k, the bottom of 10k / 1k from +24V, tap `24V_Vsens`. Reported: "R7 (1k) exceeds power derating (576mW on 100mW 0603)", 24.0 V across, error. The divider detector already has R6 / R7 at ratio 0.0909, which gives 2.18 V and 4.8 mW.
- **bluesatunsw/owr-502 regulators R247:** 1k5, a feedback divider bottom on `24V_{FBLM}`. Reported: "384mW on 62mW 0402", 24.0 V, error. `rail_voltages['24V_{FBLM}']` = 24.0, from the name alone.
- **hackclub/OnBoard uTesla R1:** 470R across +5V / GND. Reported: "479mW", 15.0 V across. The regulator list is read first, and U1's `estimated_vout` is 15.0 (KH-1552), although `rail_voltages['+5V']` = 5.0. Expected 53 mW: a VD-003 warning (over 50 %), not an error.

**Related:** KH-717 (a): names such as `24V_Vsens`, `24V_{FBLM}`, `12V_ADC` pass `is_power_net_name`.
**Fix direction:**
- For a resistor whose live end is a detected divider tap or feedback node, use top rail × ratio.
- Never take a voltage known only from a net name for a power check.
- Read the reconciled `rail_by_net` before a regulator's raw `estimated_vout`.

**Reach:** 12 records / 12 units on a divider tap (owr-502 ×2, GrowOMatic ×2, bhorst519/bluecar ×2, Josnell09 ×6); 2 / 2 from a regulator estimate (uTesla).
**Gate budget (when fixed):** VD-003 records on those units (severity down, or removed).

### KH-1552: the regulator Vref table gives MP1482 0.8 V (data sheet 0.923 V), reads the fixed-output AP63203 / AP63205 as adjustable 0.8 V parts, and gives the hysteretic MP9486A the 0.6 V heuristic (data sheet about 0.2 V) (`regulator-vref-table-entries`)

**Severity:** MEDIUM (the wrong `estimated_vout` feeds `rail_voltages`, capacitor derating and the power budget)
**Placement:** v3.0.4, wave 13b
**File:** At `84dd153f`.
- `skills/kicad/scripts/kicad_core/parts.py:191`: `"MP1": 0.8`, commented MP1584.
- `:209`: `"AP632": 0.8`; its comment wrongly lists AP63203 / AP63205.
- `:364-371`: `_FIXED_OUTPUT_PARTS` has neither part.
- Matched by `_longest_vref_key` (`:712`).

**Discovered:** 2026-12-20, harness, verifying the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 5; the MP9486A case from item 2's uTesla board)
**Target:** v3.0.4

**Observed (copies, `results/v304_kh_candidates/A/`, `B/b1/`):**
- **MP1482** (Gokasimov/STM32-Sensorless-BLDC-Control U7, 26.1k / 10k):
  - `assumed_vref` 0.8, `vref_source` lookup, `estimated_vout` 2.888 on `+3V3`; `rail_voltages['+3V3']` = 2.888, and the derating uses it.
  - MPS MP1482 Rev 1.31 p3 gives VFB 0.900 / 0.923 / 0.946 V, and p7 gives exactly this divider for 3.3 V. Expected 3.33 V.
  - `vout_net_mismatch` stays silent (12.5 %, under its 15 % line). The divider top on this board is on the SW node: KH-1566.
- **AP63203WU** (Cris080/Cistopher_Fernandez_Electiva_2_C2 U2, 22k / 22k on `+3.3V`):
  - read as adjustable, `estimated_vout` 1.6.
  - Diodes DS41326 Rev 3-2 p5 gives VFB 3.30 V (AP63203) and 5.00 V (AP63205); p12 §9 says "AP63203 and AP63205 have fixed output voltages".
- **MP9486A** (hackclub/OnBoard uTesla U1, 240k / 10k):
  - the heuristic 0.6 V gives 15.0 V.
  - MP9486A Rev 1.1 p4 gives VFBH 215 mV and VFBL 185 mV (about 0.2 V), so 5.0 V.
  - `build_rail_map` already prefers the name (+5V = 5.0), but the 15 V reaches VD-003 (KH-1553).

**Fix direction:**
- One cited key per part instead of the `MP1` family key (MP1584 0.8 V, MP1482 0.923 V).
- AP63200 / AP63201 at 0.8 V, and AP63203 = 3.3 V / AP63205 = 5.0 V in `_FIXED_OUTPUT_PARTS`, so the fixed-part path lists the divider without using it.
- A cited MP9486 entry (hysteretic, about 0.2 V).

**Reach (harness agent counts on the v3.0.3 regen outputs):**
- MP1482: 3 records on 2 repos.
- AP63203 / 05 with a divider: 21 records on 5 repos.
- AP63203 / 05 with no `estimated_vout`: 118 records on 55 repos (probably the same cause, not probed).

**Gate budget (when fixed):** `estimated_vout` / `assumed_vref` / `vref_source` on those regulators, plus `rail_voltages`, derating and power-budget values downstream.

### KH-1551: the custom-rules check does not know KiCad 11's constraint types, so a KiCad 11 `.kicad_dru` that uses one reads as "Unrecognized constraint type." (`dru-kicad11-constraint-types`)

**Severity:** LOW (corpus: 0 of 878 `.kicad_dru` files use them)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/project.py:1136-1146` (`_DRU_CONSTRAINT_TYPES`); the check at `:1216-1220`. At `f0ef3927`.
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (product §1, DRC A/B)
**Target:** v3.0.4

**Observed:**
- KiCad 11 `parseConstraint` adds six constraint types that the `10.0.8` tag lacks:
  - `line_width` (new in RC1 `0e262c7df6`; `text_thickness` is now its alias, and `drc_test_provider_text_dims.cpp` is gone);
  - `hole_aspect_ratio`, `microvia_stack_depth`, `net_chain_length`, `return_path`, `stub_length` (all already in the October nightly `4fe1ca2060`).
- RC1 `pcb drc` accepts each of them. Ours sets `project_settings.custom_rules_error` = "Unrecognized constraint type." and so drops the file's rules.

**Synthetic repro:** `results/v303_k11rc1/kh1551_repro/` (the simple-project fixture plus a one-rule `.kicad_dru`; README has every build's result).

**Fix direction:**
- Accept the six types for KiCad 11 projects (by the board's file version), keeping the KiCad 10 list for KiCad 10 files.
- Treat `text_thickness` and `line_width` as one constraint there, as RC1 does ("Rule already has a ... constraint").
- Bound checks: `hole_aspect_ratio` and `microvia_stack_depth` take unitless values.

**Gate budget (when fixed):** none on the current corpus.

### KH-1550: capped lists keep the first N in file order: CC-002 `narrow_signal_nets[:20]` (sorted by width only) and BV-001 `findings[:50]` (not sorted). The same board saved in another item order reports different nets and vias (`capped-lists-file-order`)

**Severity:** LOW (no wrong value, but the reported set depends on item order in the file)
**Placement:** v3.0.4, wave 12f
**File:**
- `skills/kicad/scripts/pcb/routing.py:1183-1260`: nets in first-track order, `signal_narrow.sort(key=min_track_width_mm)`, `[:20]`; CC-002 findings follow that list.
- `skills/kicad/scripts/pcb/copper.py:1416-1445`: one BV-001 per via in file order, `return findings[:50]`.

At `f0ef3927`.
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (product §1)
**Target:** v3.0.4

**Observed (quick_200, boards re-saved by the October nightly and by RC1, analyzed by `f0ef3927`):**
- **CC-002:** 3,674 findings swap each way, on 375 of 5,267 boards. On 231 of those boards the two files hold the same items in another order (`results/v303_k11rc1/pcb_items.py`).
- **BV-001:** 49 of 50 findings swap on tetraethylmethane/NIDAR-RescueSwarm OpenESC (2,604 vias, the same vias on both sides).

**Related:** KH-1282 (PM-001 / PM-002 truncation keeps file-order ties) and KH-588 (file-order spacing sample).

**Fix direction:** a total order before each cap: width, then net name for CC-002; distance to the edge, then position for BV-001. With that, the cap keeps the same set whatever the file order.
**Gate budget (when fixed):** PCB findings on boards with more than 20 narrow nets or 50 edge vias (CC-002 / BV-001 identity changes, counts unchanged).

### KH-1549: KiCad 11 RC1 leaves the pins on a wire labelled with a bus name (`{INT1}`, `FXD[0..15]`) out of every net; KiCad 10 and we make the label a net (`k11-bus-named-wire-label`)

**Severity:** LOW (corpus: 0 KiCad 11 files; 3 KiCad 6-8 roots that read this way once re-saved by KiCad 11)
**Placement:** v3.0.4, wave 12e
**File:** schematic label / net building, at `f0ef3927`
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (product §2)
**Target:** v3.0.4

**Observed:** a local or global label whose name is a bus (`FXD[0..15]`, `{INT1}`) sits on a plain wire.
- 10.0.8: the label makes a net with that name, e.g. `{INT1}` = C53.2 + J5.1 + Q13.2.
- RC1: those pins are in no multi-pin net.
- Ours follows 10.0.8.

**Corpus roots:**
- jonathan-tooley/903 `KiCad/Real903/Control Panel/Control Panel.kicad_sch` and `Control Panel1.kicad_sch`: global labels `{INT1}`, `{ACTIVE1}`, ...
- jotego/jtcores `cores/fround/sch/fround.kicad_sch`: local label `FXD[0..15]` on `GFX-Fixed layer`.

**RC1 check method (harness, `results/v303_k11rc1/`, local):** `k11_oracle.py` compares the KiCad XML netlist with ours (`f0ef3927`, hierarchy on) on nets of 2+ pins, over every project root of the quick_200 lane (3,221 roots). It runs on the original files with 10.0.8 and with RC1 (`11.0.0-rc1-0e262c7df6`), and on the RC1 re-saves with RC1. `classify_rc1.py` and `onwire_features.py` sort the 83 roots where ours matches 10.0.8 but not RC1 on the same file. The RC1 re-save adds no junction and leaves all 83 apart from RC1.

**Fix direction:**
- KiCad 10 files: keep the KiCad 10 reading.
- KiCad 11 formats: follow KiCad 11 once the product rules it intended; RC1 may carry it as a regression.
- Add a synthetic fixture with RC1 truth.

**Gate budget (when fixed):** none on the current corpus (no KiCad 11 file has it).

**RC1 check addendum (harness, 2026-12-19):** the October nightly (`10.99.0-unknown-4fe1ca2060`) already reads this way. On its own re-saves of the same inputs it gives the same netlist as RC1 on its re-saves, on every differing root (quick_200 183 / 183, K11-dev the same). So the rule dates from at least that build and is not new in RC1. Records: `results/v303_k11rc1/{q200,k11dev}_oracle_octsave_octcli.jsonl`.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: held for KiCad 11 RC2 or final (product, 12e plan).

### KH-1548: KiCad 11 RC1 keeps a local label named like a global label on another sheet out of the global net; KiCad 10 and we join them (`k11-local-label-vs-global-name`)

**Severity:** LOW (corpus: 0 KiCad 11 files; 3 KiCad 7-8 roots that read this way once re-saved by KiCad 11)
**Placement:** v3.0.4, wave 12e
**File:** schematic net naming / global join, at `f0ef3927`
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (product §2)
**Target:** v3.0.4

**Observed:**
- 10.0.8 joins a local label `LCD_DB10` (`lcd.kicad_sch`) with a global label `LCD_DB10` on another sheet (`fpga_io_14.kicad_sch`): `LCD_DB10` = J1201.22 + U501.L18.
- RC1 keeps them apart: `LCD_DB10` = U501.L18, `LCD_DB10_1` = J1201.22.
- Ours follows 10.0.8.

**Corpus roots:**
- elipsitz/gamebub `pcb/handheld_rev1/handheld.kicad_sch` and `handheld_rev2` (2 nets each).
- jotego/jtcores `cores/exed/sch/exed.kicad_sch` (55 nets, e.g. local `XH2` on 7 sheets vs global `XH2` on `rom_olut` / `video_timings`).

**RC1 check method (harness, `results/v303_k11rc1/`, local):** `k11_oracle.py` compares the KiCad XML netlist with ours (`f0ef3927`, hierarchy on) on nets of 2+ pins, over every project root of the quick_200 lane (3,221 roots). It runs on the original files with 10.0.8 and with RC1 (`11.0.0-rc1-0e262c7df6`), and on the RC1 re-saves with RC1. `classify_rc1.py` and `onwire_features.py` sort the 83 roots where ours matches 10.0.8 but not RC1 on the same file. The RC1 re-save adds no junction and leaves all 83 apart from RC1.

**Fix direction:**
- KiCad 10 files: keep the KiCad 10 reading.
- KiCad 11 formats: follow KiCad 11 once the product rules it intended.
- Add a two-sheet synthetic fixture with RC1 truth.

**Gate budget (when fixed):** none on the current corpus.

**RC1 check addendum (harness, 2026-12-19):** the October nightly (`10.99.0-unknown-4fe1ca2060`) already reads this way. On its own re-saves of the same inputs it gives the same netlist as RC1 on its re-saves, on every differing root (quick_200 183 / 183, K11-dev the same). So the rule dates from at least that build and is not new in RC1. Records: `results/v303_k11rc1/{q200,k11dev}_oracle_octsave_octcli.jsonl`.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: held for KiCad 11 RC2 or final (product, 12e plan).

### KH-1547: KiCad 11 RC1 connects a pin tip, a wire end (T) or a no-connect marker lying inside a wire segment with no junction; KiCad 10 and we keep them apart (`k11-point-on-wire-interior`)

**Severity:** MEDIUM. It changes connectivity:
**Placement:** v3.0.4, wave 12e
- RC1 joins whole nets when a wire runs over pin tips (doctea usb_midi_clocker: J1 pins 1-6 become one net).
- RC1 joins two wires that cross under a no-connect marker.
- Corpus: 1 KiCad 11 file (mpinnuck PiRCS2Updater, 20260326, J9.7). 38 quick_200 roots read this way once re-saved by KiCad 11.

**File:** schematic connectivity (`schematic/connectivity.py`; KH-206 removed the mid-wire pin union to match KiCad), at `f0ef3927`
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (product §2)
**Target:** v3.0.4

**Synthetic repro (`results/v303_k11rc1/kh1547_repro/`, `mk.py`, `joinprobe/mk2.py`):** Device:R pairs, KiCad 10 format, joined pairs per case:

| case | 10.0.8 | RC1 | ours |
|---|---|---|---|
| wire crosses a pin tip mid-segment | apart | joined | apart |
| wire runs through a pin tip and ends on the pin body | apart | joined | apart |
| wire ends on the pin body only | apart | apart | apart |
| T: a wire end inside another wire, no junction | apart | joined | apart |
| X: two wires cross, no junction | apart | apart | apart |
| X with a no-connect on the crossing | apart | **joined** | apart |
| X with a label on the crossing | joined | joined | joined |

**Corpus (quick_200, the 83 roots where ours matches 10.0.8 but not RC1 on the same file):** 38 roots fall here.
- `onwire_features.py` counts pin tips, wire ends and no-connects lying inside a wire segment with no junction there.
- Each of the 38 roots has at least one such point, and no other cause was found: only no-connects on crossings in 16 roots, only pin tips in 11, only T's in 8, a mix in 3. The features are counted per design, not tied to each join.
- Examples: SCFormulaElectric USC-Electrical-Systems (16 roots with no-connects on crossings, e.g. TSALv2 `/HV-` + `Net-(D1-K)`); doctea usb_midi_clocker (J1 pins 1-6); flypie Ace-2019 VGAGAL (U13 Q1 + Q7); halbritt fome-mc (GND + VR_1 / VR_2).
- K11-dev lane: mpinnuck PiRCS2Updater: J9.7 (local symbol `Conn_01x02_2`) lies inside the wire to D3 / R4.

**RC1 check method (harness, `results/v303_k11rc1/`, local):** `k11_oracle.py` compares the KiCad XML netlist with ours (`f0ef3927`, hierarchy on) on nets of 2+ pins, over every project root of the quick_200 lane (3,221 roots). It runs on the original files with 10.0.8 and with RC1 (`11.0.0-rc1-0e262c7df6`), and on the RC1 re-saves with RC1. `classify_rc1.py` and `onwire_features.py` sort the 83 roots where ours matches 10.0.8 but not RC1 on the same file. The RC1 re-save adds no junction and leaves all 83 apart from RC1.

**Fix direction:**
- KiCad 10 files: keep the KiCad 10 rule.
- KiCad 11 formats: connect what RC1 connects, once the product rules it intended.
- The no-connect-on-a-crossing join looks like an RC1 regression; worth an upstream check before following it.
- Add the synthetic repro as a fixture with RC1 truth.

**Gate budget (when fixed):** PiRCS2Updater (schematic nets), then downstream.

**RC1 check addendum (harness, 2026-12-19):** the October nightly (`10.99.0-unknown-4fe1ca2060`) already reads this way. On its own re-saves of the same inputs it gives the same netlist as RC1 on its re-saves, on every differing root (quick_200 183 / 183, K11-dev the same). So the rule dates from at least that build and is not new in RC1. Records: `results/v303_k11rc1/{q200,k11dev}_oracle_octsave_octcli.jsonl`.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** with the sheet pin off the wire KiCad splits the nets (KH-1148, closed; confirmed by the harness with kicad-cli 10.0.8).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: held for KiCad 11 RC2 or final (product, 12e plan).

### KH-1545: KiCad 11 reads a bus-alias member that names an alias as that alias; we keep it a net, so on KiCad 11 files we join nets KiCad splits (`alias-member-names-alias`)

**Severity:** LOW (corpus: moritzheinzle/atlas-electronics `hw/atlas-electronics.kicad_sch` and its `_restore_backup_2026-10-01T07-45-20-214` copy, format 20260830, 10 nets each)
**Placement:** v3.0.4, wave 12e
**File:** schematic bus-alias expansion (the KH-1129 project-table code), at `f0ef3927`
**Discovered:** 2026-12-19, harness, KiCad 11 RC1 check (the Wave 12h "RC1 re-check" residue: atlas-electronics, 10 nets, nightly reading)
**Target:** v3.0.4

**KiCad 11 RC1 (11.0.0-rc1-0e262c7df6):** `SCH_CONNECTION::configureFromLabel` (`eeschema/sch_connection.cpp:200-235`) expands a bus-group member that names an alias into that alias's members; a repeated alias stays one net. KiCad 10.0.8 keeps every member a net.

**Synthetic repro (harness, `results/v303_k11rc1/kh1545_repro/`, local):** the `tests/fixtures/sch-bus-aliases/proj` design: the root's bus joins sheet A's and sheet B's `{DATA}`, and each sheet taps D0, D1, E0, E1. Only the project table changes. `kicad-cli sch export netlist`, joined pairs:

| project table | 10.0.8 | RC1 | ours (`f0ef3927`) |
|---|---|---|---|
| `DATA = D0 D1` | R1-R11, R2-R12 | same | same |
| `DATA = DATA D0 D1` (names itself) | R1-R11, R2-R12 | **nothing** | R1-R11, R2-R12 |
| `DATA = D0 D1 EX`, `EX = E0 E1` | R1-R11, R2-R12 | **+ R3-R13, R4-R14** | R1-R11, R2-R12 |
| `DATA = DATA EX D0 D1`, `EX = E0` | R1-R11, R2-R12 | **nothing** | R1-R11, R2-R12 |

**Corpus (atlas-electronics):**
- Alias `AUX1 = AUX1 AUX2 AUX3 AUX4 AUX5` names itself and the alias `AUX2`.
- RC1 splits all five members of `{AUX1}` between "Interface - Interconnects" and "MCU - IO Domain" (10 nets), the reading of the 12h nightly. Ours joins them.
- `{AUX2}` (`I2C4_PULLUP AUX6 AUX7 AUX8 AUX9`) joins in both.
- 10.0.8 cannot load the file (11-dev format).

On the 35 KiCad 10 projects with a project alias table that 10.0.8 loads, 10.0.8 and RC1 give the same nets on 34; the 35th differs by one off-board pin (RC1's XML netlist leaves out `on_board no` pins).

**Fix direction:** keep the KiCad 10 reading for files at KiCad 10 formats; on KiCad 11 formats, expand an alias-named member as KiCad 11 does. Two open questions:
- At which file version the reading starts: atlas is 20260830, and RC1 also reads KiCad 10 files this way.
- What a self-named member does to the bus: RC1 joins nothing over it. Ask the product to rule whether to follow that or wait for a KiCad fix.

Add the repro as a fixture with the RC1 netlists as truth, and name the build in its README.
**Gate budget (when fixed):** atlas-electronics x2 (schematic nets, then emc / cross_analysis downstream).

**RC1 check addendum (harness, 2026-12-19):** the October nightly (`10.99.0-unknown-4fe1ca2060`) already reads this way. On its own re-saves of the same inputs it gives the same netlist as RC1 on its re-saves (atlas-electronics x2: 5 / 5 nets each way on both builds). So the rule dates from at least that build and is not new in RC1. Records: `results/v303_k11rc1/{q200,k11dev}_oracle_octsave_octcli.jsonl`. The project-table-wins rule (`75d893fadf`, the 12h alias fixtures) is newer: it is not in `4fe1ca2060`.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`977de36a`). **Open:** an alias that names itself: RC1 joins nothing, we keep the members as written (ruled). One such alias, or one defined in two ways, stops the expansion of every alias in the design (run).

### KH-1542: VD-001 derates a capacitor between a negative supply and a VSS-family net fed from it (AVSS / VSSA) as if that net were 0 V (`vd001-cap-negative-to-avss`)

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, product v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4 `vd001-cap-negative-to-avss`; found by the CHANGELOG pass, reviewer slice 5, `K/reviews/changelog-slice-5.md`); checked by the harness at `52746413`
**Target:** v3.0.4

A capacitor between a negative supply and an AVSS / VSSA net is still derated as if that net were 0 V (VD-001 warning as at v3.0.2; reviewer run). v3.0.3 fixed the resistor case only, and the CHANGELOG now says so.

**Harness check (`52746413`):** Code at `52746413`: `_find_power_net` (`schematic/system_analyses.py:868-882`) clears `gnd_net` for a VSS net fed from a negative rail (`vss_fed_from_negative_rail`, `kicad_types.py:346-352`). The resistor path then needs two rail voltages or skips the part (:1077-1090). The capacitor path (:931-947) takes the other pin's voltage only when `is_power_net` accepts that net, so for an AVSS / VSSA net outside `vss_supply_rails` `v_other` stays None and the cap is derated at |V(negative rail)|. Tip corpus (`W3/corpus-tip-a7ede80`): 0 VD-001 records on a capacitor with a pin on a VSS-family net other than plain VSS (91 units carry both VD-001 and such a net); reach today is the reviewer's synthetic case only.

### KH-1541: A VSS-family net that a label or power symbol names as a negative voltage is a negative supply (`vss_supply_rails`) but gets no voltage (`vss-negative-label-no-voltage`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, product v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4 `vss-negative-label-no-voltage`; found by the CHANGELOG pass, reviewer slice 2, `K/reviews/changelog-slice-2.md`); checked by the harness at `52746413`
**Target:** v3.0.4

A VSS-family net named by a label or power symbol as a negative voltage (VSSA with a `-5VA` label) is now a negative supply (in `vss_supply_rails`) but gets no voltage: `build_rail_map` skips it (reviewer run). Consumers that need its voltage get none.

**Harness check (`52746413`):** Code at `52746413`: `vss_supply_rail_nets` (`kicad_types.py:355-399`) adds a VSS-family net whose label or `#PWR` pin name parses to a negative voltage (:378-382). `build_rail_map` (`schematic/pipeline.py:335`) skips every net in `vss_supply_rails` in its name pass (:389); only the regulator passes (:351-381) can set one. Its docstring covers a regulator-driven VSS net, not the label case. Tip corpus: 2 units carry a VSS-family net with a negative label or power symbol, both skumlos bkm-129x-compatible `VSSA` labelled `-5VA`. The root `bkm-129x.sch` reads VSSA = -5.0 V (IC050 `VO` drives it). The sub-sheet `AnalogVideo.sch`, analysed alone, has no VSSA in `rail_voltages`: its 12 parts on VSSA get no voltage. Related: KH-1433 (`#PWR` pin name, 3.1).

### KH-1540: RS-001's open-jumper sentence stays singular when several jumpers reach a source (`rs001-open-jumper-text-singular`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, product v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4 `rs001-open-jumper-text-singular`; found by the CHANGELOG pass, reviewer slice 2); checked by the harness at `52746413`
**Target:** v3.0.4 (text only)

The RS-001 description reads "An open solder jumper also reaches a source (+1V8 via JP4, +3V3 via JP5)", singular with two jumpers (`signal_detectors.py:5702`; `tools/tests/test_bridge_audits.py:97` asserts the text). Text only.

**Harness check (`52746413`):** Code at `52746413`: `signal_detectors.py:5700-5706` writes the head sentence for any jumper count; only the tail switches to "one of these jumpers". **Precision:** the test that pins the two-jumper text is `test_bridge_audits.py:112-114` (`test_two_open_jumpers_ask_for_one_of_them`); :97 is the one-jumper case. Tip corpus: 67 RS-001 records carry the sentence, 2 of them on 1 unit name two jumpers: CRImier MyKiCad `Breakouts_ptn3222_breakout` "(+3V3 via JP9, +1V8 via JP8)".

### KH-1539: Named SN74LVC single gates (1G00, 1G04, 1G08, 1G14 …) are still listed as level translators on the cross-domain signals they carry (`lvc-single-gate-level-translator`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, product v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4 `lvc-single-gate-level-translator`; found by the CHANGELOG pass, reviewer slice 2, code read); checked by the harness at `52746413`
**Target:** v3.0.4

Named SN74LVC single gates (1G00, 1G04, 1G08, 1G14 …) fall through `is_single_supply_lvc` (`_LOGIC_GATE_PATTERNS` returns False), so an SN74LVC1G08 is still listed as a level translator on the cross-domain signals it carries (unchanged since v3.0.2).

**Harness check (`52746413`):** Code at `52746413`: `schematic/net_analysis.py:653-677` puts any IC whose Value / lib_id holds `sn74lvc` / `sn74avc` in `level_translator_refs`. It is kept out of the listing (`tolerant_buffers`) only when `is_single_supply_lvc` accepts it, and that returns False for a `_LOGIC_GATE_PATTERNS` match (`domain_detectors.py:4256-4259`, :4313). So the gate lands in `level_translators` (:742-743) and the net reads as translated (`needs_level_shifter` false). The level-shifter detector itself drops gates (:4362-4364), so the two outputs disagree. Tip corpus: 62 cross-domain signal records / 31 units / 38 parts list an SN74LVC / AVC gate as a level translator (SN74LVC1G04 ×29, SN74LVC1G08 ×16, 2G32, 1G14, 2G02, 1G32; e.g. Aylo6061 PCBHotplate `HPcontroller_HeaterDrive` U5 SN74LVC1G08 on `EN`, gingerologist am64x U54 on `RESETSTATz`).

### KH-1538: VM-001's single-supply SN74LVC / SN74AVC exemption also drops the 3.3 V-into-5 V under-drive warning, so the prefix spelling decides it (`vm001-sn74lvc-exempt-underdrive`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, product v3.0.3 Wave 12k handoff (`12k/handoff-wave12k.md` §4 `vm001-sn74lvc-exempt-underdrive`; found by the CHANGELOG pass, reviewer slice 1, `K/reviews/changelog-slice-1.md`; code read by the product, `K/kh-candidates.md`); checked by the harness at `52746413`
**Target:** v3.0.4, with the VM-001 residue (KH-1526, KH-1348)

`validation_detectors.py:1161-1166` adds every non-power net of a single-supply SN74LVC / SN74AVC part (`domain_detectors.py:4293` `is_single_supply_lvc`, family read from Value + MPN) to `shifted_nets`, which VM-001 skips. That is right for overvoltage (5 V-tolerant inputs), but it also drops the new under-drive warning when the part runs at 5 V from a 3.3 V output. An unprefixed `74LVC1G125` at 5 V warns; `SN74LVC1G125` and `SN74LVC04A` do not (synthetic, reviewer run).

**Harness check (`52746413`):** Repro on a corpus copy: adeboni/electronics `halloween_2025/hardware/ir_receiver/ir_receiver.kicad_sch`, U7 74LVC1G34 on 5 V, `NEOPIXEL_OUT` from U3 on 3.3 V. The candidate gives VM-001 'Net NEOPIXEL_OUT: 5.0V / 3.3V domain crossing without level shifter' ('… may not meet the 5.0V input VIH threshold (3.5V) of U7'). The same copy with U7's Value `SN74LVC1G34`, nothing else changed, gives no VM-001. Tip corpus, heuristic count (pin types and rail voltages from the output, not read by hand): 22 single-supply SN74LVC / AVC buffers on a ≥ 4.5 V rail; 3 parts on 2 units take an input from an IC output on ≤ 3.6 V with no VM-001: Twisted-Fields acorn-robot-electronics `cm4-robot` U29 SN74LVC1G07 (`5V_CAN_ENABLE`), CrashOverride85 zc95 `MainBoard` U12 / U18 SN74LVC1G3157 (`MIC_PREAMP_EN`; also an uncited switch family, KH-1491). This carries the KH-1449 2026-12-11 addendum (moved from KH-1469: single-supply SN74LVC / SN74AVC nets left out, reach unmeasured), now with a repro and a v3.0.4 target. Related: KH-1526 (same lines; there the exempt net hides other parts' over-voltage).

### KH-1537: DC-003's 2-layer skip counts only layers typed `signal` / `power`, so a 2-layer board whose copper is typed `mixed` / `jumper`, or one declaring unused inner layers, gets the via-to-plane check (`dc003-layer-gate-declared-count`)

**Severity:** LOW-MEDIUM
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` B item 1 `dc003-layer-gate-declared-count`; PR #74 review; pre-existing; v3.0.4 with KH-1451; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4, with KH-1451

`check_decoupling_via_distance` returns early only when the board declares exactly 2 copper layers, so boards that declare 0, 1 or 16 layers while using two pass the gate. With the per-net rule 980 added findings sit on boards declaring 0 or 1 layers; synthetic case s in `G/runs/pr74/synth_cases.out` (16 declared, 2 used).

**Harness check (`a7ede805`):** Code: `check_decoupling_via_distance` (emc_rules.py:827) returns early only when `len([l for l in pcb['layers'] if l['type'] in ('signal', 'power')]) == 2` (:852-856). **Precision:** the boards 'declaring 0 or 1 layers' are 2-layer boards whose F.Cu / B.Cu are typed `mixed` or `jumper`, which the count leaves out. Scan of all 21,167 harness PCB outputs (v3.0.2 regen) with the `a7ede805` emc code: boards whose used copper is exactly F.Cu + B.Cu while the gate counts 0 = 134, 1 = 160, 3 = 2, 4 = 137, 6 = 37, 8 = 2, 11 = 1, 16 = 6 (479); the 0 / 1 ones are typed jumper + signal 133, mixed ×2 129, mixed + signal 19, mixed + power 7. Of the 479, 239 reach the check (decoupling placement and vias) and the tip already reports 665 DC-003 findings there (0: 64, 1: 31, 3: 11, 4: 424, 6: 135, 16: 0). Synthetic `G/runs/pr74/synth_cases.py` at the tip: s2 (16 declared, 2 used, no pour) and v0 / v1 (F.Cu + B.Cu typed mixed) fire, v2 (both typed signal) does not; case s fires only with PR #74's rule (the tip's whole-pour suppression hides it). The 980 added with the PR's rule was not re-measured. Not a duplicate: KH-341 (FIXED; added the 2-layer skip), KH-1451 (open; per-net pour), KH-1450 (open; reference prefixes).

### KH-1536: PM-002 says "courtyard overhangs board edge" for a footprint with no courtyard, measured from its anchor (`pm002-no-courtyard-anchor-text`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 12 `pm002-no-courtyard-anchor-text`; found while checking #78.2; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

PM-002 says "courtyard overhangs board edge" for a footprint with no courtyard whose anchor falls in a board cut-out (`_clearance_points` falls back to the anchor). Repro: intechstudio PCBA-BU16 SW804, 39 records of that footprint alone.

**Harness check (`a7ede805`):** Code: `_clearance_points` (pcb/assembly.py:241-249) returns the courtyard polygon, else the courtyard box, else the anchor `(x, y)`; a negative clearance gets the summary '<ref> courtyard overhangs board edge by N mm' (:517) whatever the points were. Corpus (harness `results/outputs/pcb`, v3.0.2 regen): intechstudio grid-hardware PCBA-BU16 SW804 (`suku_basics:gateron-low-profile`, `courtyard` null) 'SW804 courtyard overhangs board edge by 2.6mm' (error). **Correction:** that footprint carries 41 such records on 4 boards in these outputs (the filing says 39). Wider reach of the wording: 1,247 'courtyard overhangs' PM-002 records / 604 boards sit on footprints with no courtyard (v3.0.2 outputs; tip not re-run). Not a duplicate: KH-753 (open; edge-mount exemption, the grading half), KH-344 (FIXED; introduced the overhang wording), KH-1510 / KH-1511 (other PM-002 geometry).

### KH-1535: XV-003 skips a part whose schematic footprint is blank and says nothing, while `checks_run` reports the check as run (`xv003-blank-footprint-uncounted`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 11 `xv003-blank-footprint-uncounted`; GitHub #78.6, first half; twin of KH-971; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

XV-003 skips a paired part whose schematic footprint is blank (`cross_analysis.py:701`, tested by `test_xv_path_join.py::test_blank_footprint_not_compared`) and says nothing; `checks_run` reports the check as run with 0 findings. KiCad's parity test has no blank exemption (`pcbnew/drc/drc_test_provider_schematic_parity.cpp:130`). Repro: `G/runs/i78/item6/` (KiCad 10.0.8 `pcb drc --schematic-parity`: 7 items; ours: none). Fix direction: an XV-004-style count of parts not compared, or one rollup finding; a finding per part is noise on legacy projects (the netlist held the assignment). Corpus reach not counted.

**Harness check (`a7ede805`):** Code: cross_analysis.py:701 `if not isinstance(board_fp, str) or not sch_fp or not board_fp: continue`; `tools/tests/test_xv_path_join.py:194` `test_blank_footprint_not_compared` asserts it. KiCad (local source 6fbb4b0f5f): `drc_test_provider_schematic_parity.cpp:130` compares the two FPID strings with no blank exemption. Repro `G/runs/i78/item6/designs/shifted` (12 of 13 symbols carry `(property "Footprint" "")`; outputs made with the triage tip tree, whose `skills/` equal `a7ede805`): KiCad 10.0.8 DRC parity 7 items (2 `footprint_symbol_mismatch` '... doesn't match footprint given by symbol ()', 5 `net_conflict`); `cross_analysis` `checks_run` 'XV-001..003' ran, items_examined 3, findings 0. Reach not counted. Not a duplicate: KH-971 (open; XV-004 skips a blank MPN on either side, the MPN twin), KH-487 (pad / pin net parity, the other half of #78.6).

### KH-1534: MD-DET's `driver_type` defaults to `dc_brushed_h_bridge` when no output pin name matches, so A4988 / TMC stepper drivers and DRV830x gate drivers are typed H-bridges (`mddet-fallthrough-default-h-bridge`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 10 `mddet-fallthrough-default-h-bridge`; found while checking #78.5; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

When no output pin name matches, MD-DET's type defaults to `dc_brushed_h_bridge`: 264 records besides the ULN ones, among them stepper drivers (A4988 18, TMC5160 13, TMC2209 11, TMC2208 5) and three-phase gate drivers (DRV8301 / 8302 / 8305: 29). List `G/runs/i78/item5/census.tsv`.

**Harness check (`a7ede805`):** Code: domain_detectors.py:2229-2237, the `else` branch sets `dc_brushed_h_bridge`. Corpus (tip outputs): non-ULN MD-DET records typed `dc_brushed_h_bridge` with no `motor_outputs` = 264 / 205 u (exact): A4988 18, TMC5160 13, TMC2209 11, TMC2208 5, DRV830x 29, as stated. **Precision:** of the 264, 188 are H-bridge parts whose type is right and only `motor_outputs` is empty (TB6612 77, DRV883x 51, L293 39, L298 14, L620x 3, TB67H 2, L9110 2); the mistyped ones are the 47 stepper and 29 gate-driver records. Not a duplicate: no MD-DET KH; KH-1533 (`mddet-sink-array-typed-h-bridge`) is the ULN case of the same line.

### KH-1533: MD-DET types a ULN2003 / ULN2803 sink array as `dc_brushed_h_bridge` with no motor outputs, whatever it drives (`mddet-sink-array-typed-h-bridge`)

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 9 `mddet-sink-array-typed-h-bridge`; GitHub #78.5; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

`uln2003` / `uln2803` are on the motor-driver keyword list (tip `domain_detectors.py:2133`), their outputs match no motor output name, and the type falls through to `dc_brushed_h_bridge` with `motor_outputs: []`, whatever the part drives. Repro: `G/runs/i78/item5/designs/`. Corpus at the tip: **394 records / 237 units, all 394 typed `dc_brushed_h_bridge`** (outputs: a connector 150, nothing found 108, relays 56, resistors 30, a motor or stepper 20, LEDs 16, other 14; `census.tsv`). Fix direction: its own `driver_type` before the fall-through, a summary that does not say "Motor driver", loads read from the output nets. Separate budget line, not this KH's fix: ULN2001-2004, ULQ, TPL7407, MC1413, TBD62x83 get no MD-DET at all today.

**Harness check (`a7ede805`):** Repros `G/runs/i78/item5/designs/` at `a7ede805`: `uln2003a_kicad_relays`, `uln2003a_stepper_28byj48` and `uln2803a_leds` each give MD-DET 'Motor driver U1 (ULN2003A) [dc_brushed_h_bridge]' (ULN2803A for the LEDs) with `motor_outputs` []; `neighbour_uln2004a` and `neighbour_tpl7407l` give no MD-DET. Code: `uln2003` / `uln2803` are on the motor-driver keyword list (domain_detectors.py:2133); the type falls through to `dc_brushed_h_bridge` at :2236-2237 when no gate-driver, stepper or 3-phase rule matched. Corpus (tip outputs, one pass over the MD-DET records of 772 units): ULN2003 / ULN2803 records = 394 / 237 u, all `dc_brushed_h_bridge`, 1 with `motor_outputs` (exact). Not a duplicate: no MD-DET / motor-driver KH open or fixed. One fall-through line with KH-1534 (`mddet-fallthrough-default-h-bridge`); this KH is the ULN family's own type.

### KH-1532: CG-AUD reports "has no ground pins" on a connector whose nets reach only relay contacts (`cgaud-relay-contact-connector`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 8 `cgaud-relay-contact-connector`; GitHub #78.4; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

CG-AUD "Connector J1 has no ground pins (8 pins)" on a connector whose every net reaches only relay pins. Repro: `G/runs/i78/item4/`. Corpus at the tip: 63 records / 41 units (+8 / 5 with a snubber, varistor or fuse on the net; `census.tsv`). Fix direction: a net that reaches only relay pins (and other connectors) is not a signal pin; skip the connector when none is left (`domain_detectors.py` `audit_connector_ground_distribution`).

**Harness check (`a7ede805`):** Repros `G/runs/i78/item4/designs/` at `a7ede805`: `relay_contacts_only`, `relay_contacts_with_snubber`, `mixed_contacts_and_logic` and `logic_only` all give 'Connector J1 has no ground pins (8 pins)' (warning). Code: `audit_connector_ground_distribution` (domain_detectors.py:5736) counts every non-ground, non-power net of a connector with 5 or more pins as a signal pin (:5757-5765), with no test of what the net reaches. Corpus: `G/runs/i78/item4/census.tsv` class `strict` (every net reaches only relay pins besides connectors) = 63 records / 41 u, `passive` (snubber, varistor or fuse on the net) 8 (exact); not re-walked. Not a duplicate: KH-694 (FIXED; ground found by net name only), no open CG-AUD KH.

### KH-1531: DS-001 / DS-002 look only for the folder names `datasheets` / `Datasheets` / `datasheet` / `Datasheet` (and lower-case `docs/datasheets`, `documentation/datasheets`) (`ds-folder-name-variants`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 7 `ds-folder-name-variants`; GitHub #78.3; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

DS-001 / DS-002 look only for the exact names `datasheets`, `Datasheets`, `datasheet`, `Datasheet` (+ `docs/datasheets`, `documentation/datasheets`) in the project folder, its parent and its grandparent (tip `schematic/audits.py:318-331`). Repro: `G/runs/i78/item3/`. Corpus walk (`G/runs/i78/item3/census.json`; 694 schematic folders found today): +37 folders / 86 files by the reporter's pattern `(?i)(^|[-_ ])datasheets?$` (`DataSheets` 18, `30_Datasheets` 6, ...), +59 / 122 with "data sheets" spellings, +85 / 289 one level under `doc` / `docs` / `documentation` / `documents`. `docs/Datasheets` is missed on a case-sensitive filesystem although `docs/datasheets` is listed. Must not match `15_lr_p3a_datasheet_design`. Note for the fix: only this audit looks beyond `<project>/datasheets` (the extraction cache, `datasheet_verify`, the deep-review gate default, the SPICE spec fetcher, thermal, lifecycle and the sync scripts use that exact path), so the finding keeps naming the folder it found.

**Harness check (`a7ede805`):** Repros `G/runs/i78/item3/designs/` at `a7ede805`: `exact_datasheets` no DS finding; `docs_Datasheets`, `doc_datasheets`, `underscore_02_datasheets`, `datasheet_pdfs` and `none` all DS-002 warning 'No datasheets directory found'. Code: schematic/audits.py:317-331 builds the candidates (`_DS_DIR_NAMES` :317-320 in project, parent and grandparent; `docs/datasheets` and `documentation/datasheets` lower case only); :364 keeps a candidate only when `os.path.isdir` of its literal path is true, and only then does `_on_disk` (:333-345) re-spell it from the directory listing, so on a case-sensitive filesystem `docs/Datasheets` is never found. Census numbers read from `G/runs/i78/item3/census.json` match the filing (reporter pattern 37 folders / 86 files, other direct names 59 / 122, under a docs folder 85 / 289, exact list 694 / 1,855); the corpus walk was not repeated. Not a duplicate: KH-1004 (FIXED; an empty folder reported as absent), no open DS KH.

### KH-1530: a CAN terminator switched in by a jumper, solder jumper, header or switch is not read as termination, so PR-003 says none was found (`pr003-switchable-termination`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c (text only); 3.1 (state field)
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 6 `pr003-switchable-termination`; GitHub #78.1; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

A 100-150 ohm resistor in series with a jumper, header, solder jumper or switch across CANH / CANL is not read as termination: `bus_analysis.can[].termination` null, `has_termination` false, PR-003 says "no termination found on this board" (info at the tip since d15d0492; warning at base). Repro: `G/runs/i78/item1/designs/`. Corpus at the tip: **124 of 410 PR-003 records / 116 units / 50 repos** (`census-series.tsv`): jumper 75, switch 31, connector 15, resistor 3. Fix direction: one helper beside `can_split_termination` (`detector_helpers.py`) for `validate_can_bus`, `_detect_can_buses` and the protocol-compliance row; a third state ("switchable", with the jumper's default) rather than `has_termination: true`; take switches; do not take a second resistor as the link (120 + 120 is 240 ohm). Same KH: a 120 ohm resistor in series with a 0 ohm link is a fitted terminator the tool misses (guidodehek InterfaceS88GleisboxRPi).

**Harness check (`a7ede805`):** Repros `G/runs/i78/item1/designs/` at `a7ede805` and base: `series_jumper`, `series_solder`, `series_header`, `series_jheader`, `series_switch` and `none`: PR-003 info 'CAN transceiver U1: no termination found on this board' at the tip (warning 'no 120R termination' at base; d15d0492 is after v3.0.2), protocol-compliance `has_termination` false; `direct` (120 ohm across the bus): no PR-003, 'CAN 120Ω termination present'. Code: `validate_can_bus` (validation_detectors.py:1556) takes a fitted 100-150 ohm resistor whose two pins sit on CANH and CANL (:1577-1589), else `can_split_termination` (detector_helpers.py:237-277: two 50-75 ohm legs to a shared midpoint); `_detect_can_buses` (schematic/net_analysis.py:1245, split at :1332) and the protocol-compliance row (schematic/system_analyses.py ~:1496) follow the same reading. Corpus (tip outputs): PR-003 = 410 records / 378 u, all info (exact); the series subset (`census-series.tsv`, recounted) = 124 / 116 u / 50 repos. Not a duplicate: KH-720 (FIXED; split and off-board termination), KH-735 (open; SPI / CAN residue umbrella, no series-switch item), KH-1483 / KH-1474 (transceiver lists).

### KH-1529: PP-001 takes a PWR_FLAG beside any diode as a fed rail, whatever the diode's direction, kind or far side, so a faulty diode feed goes silent (`pp001-flag-beside-diode-fault-blind`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 5 `pp001-flag-beside-diode-fault-blind`; found while checking #77; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4 (survey first)

The 12d-2 rule "a PWR_FLAG beside a part that can bring the supply in" does not look at the diode's direction, its kind or its far side. On a flagged diode-fed rail with the part a complete regulator the tip is silent on 13 of 15 synthetic fault rows (diode reversed, anode on GND or -5 V directly or through a fuse, anode on a bare label, on a flagged rail or on a flag pin, TVS or zener clamp only, bleed resistor only, the part's own bypass diode; rows `f_*__full__flag` in `G/runs/i77/case-table.md`). v3.0.2 reported PP-001 on every row, fed or not. Lost findings on synthetic faults, not added ones. Do not tighten blindly: with "diode" taken out of `_DC_FEED_PART_TYPES`, 226 PP-001 errors / 157 units come back; 98 / 77 units of them the reporter's rule would also report, and **26 of 26 read are fed** (bridge rectifiers, a BAT54C, negative regulators fed with the diode the other way round, a hot-swap controller on a negative rail, a voltage doubler, a zener dropper, a PTC typed `thermistor`, a choke typed `filter`). Fix direction: a direction- and source-aware flag rule that knows negative supplies. Survey first.

**Harness check (`a7ede805`):** Fault rows `G/runs/i77/cases/f_*__full__flag` at `a7ede805` and base: base PP-001 error + PU-001 on all 9 I ran; tip silent on 8 (diode reversed, anode on GND, anode on GND through a fuse, anode on -5 V, bleed resistor only, TVS clamp only, the part's own bypass diode, a bare global-label rail) and PP-001 on 1 (`f_diode_missing`). The filing's 15-row table was not re-run in full. Code: `_DC_FEED_PART_TYPES` (signal_detectors.py:6029-6030) holds `diode`; `_flag_beside_feed` (:6081-6089) accepts a flag when any non-`via` part on the net has such a type, or a `power_out` / `output` pin, or a global / hierarchical label: no direction, kind or far-side test. The 226 / 157 u census with `diode` removed was not re-measured. Not a duplicate: KH-1311 (FIXED; introduced the flagged diode-fed credit), KH-1398 (open; output-pin credit), KH-1074 (pointer added there); KH-1528 (`pp001-diode-fed-unflagged-rail`) is the unflagged twin.

**Ruling 2026-12-22 (v3.0.4):** (R10) only a direction-aware rule lands, and only if it adds none on the 26-row sample (all 26 were fed); otherwise v3.0.5.

### KH-1528: PP-001 does not cross a forward diode, so an IC supply pin fed through a diode from a supply entry is "no DC path to a power rail" unless its net carries a PWR_FLAG (`pp001-diode-fed-unflagged-rail`)

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 4 `pp001-diode-fed-unflagged-rail`; GitHub #77.1b, 1c, 2; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4 (survey first)

PP-001's walk crosses only bridges, so an IC supply pin on a net fed through a forward diode from a supply entry is "no DC path to a power rail" unless the net carries a PWR_FLAG (the flagged form was fixed by 16b3429b). Repro: `G/runs/i77/cases/i1_table__full__noflag` (tip: PP-001 error + RS-001), `i1_table__min__flag` (tip: PU-001 warning, the part not being a recorded regulator); table `G/runs/i77/case-table.md`. Corpus at the tip (`G/runs/i77/corpus/summary.txt`, `records.tsv`): **349 PP-001 errors / 301 units** on an unflagged net fed through a forward A / K diode from a net (or one bridge away) with a connector pin, a real `power_out` pin or a regulator output; 7 of 7 read are false (apxco L7812 IN, DavidMFlynn 78L05 IN, hackclub sam_sung TLV1117 VI, devfabiosilva IC506 VCC, Alberta2514640 NCP1117 VI, dubnubdubnub U12 VDD, michpro AMS1117 VI). PU-001 on a pin strapped to such a rail: 12 warnings / 12 units (siderakb Calcite60, rp-micro: RT9013 EN tied to VIN). Fix direction: beside `_feeds_from_rail` / `_switch_to_rail` (`signal_detectors.py:6252`) a `_diode_from_rail`: fitted, two pins named A / K, not a clamp diode, cathode on the net, anode net not ground and a rail or a connector net directly or across one bridge, **not the audited part's own output** (16 of the 349 are proven only by the part's own output-to-input protection diode: the KH-1398 family), mirrored for a negative supply pin. Survey first; ruling owed there: anode evidence = the reporter's narrow set or the tip's `_is_dc_rail` (a named rail counts, which also covers two diodes in series). The tip's flag rule stays; this only adds.

**Harness check (`a7ede805`):** Repros `G/runs/i77/cases/` at `a7ede805` and base: `i1_table__full__noflag` PP-001 error 'IC power pin U1.4 (VIN) has no DC path to a power rail (net 'OR_5V')' + RS-001 warning at the tip, PP-001 + PU-001 at base; `i1_table__min__flag` PU-001 warning 'U1 pin EN (OR_5V)' only at the tip (PP-001 + PU-001 at base). Code: the walk in `audit_power_pin_dc_paths` (signal_detectors.py:6033) goes on only through `_bridges_dc` parts and stops on `_feeds_from_rail` (a 1-1000 ohm resistor to a rail, :6142-6156) or `_switch_to_rail` (:6158-6165), tested at :6252; no diode test exists beside them. Corpus: `G/runs/i77/corpus/records.tsv` rows `pp_tip` / `proven` / no flag = 349 / 301 u (exact). Spot-read michpro mikroBUS BluePill_base in the tip outputs: U1 AMS1117-5.0 VI on `__unnamed_8` with D1 SS34 cathode; anode net `__unnamed_5` = J8 '7-12V DC' only; no flag; PP-001 error: false, as stated. Not a duplicate: KH-1074 (open; ORing diodes in no detector: pointer added there), KH-1311 (FIXED; the flagged form and a regulator `power_out` rail), KH-1310 (FIXED; the switch pass-through, the same shape for switches), KH-1398 (open; a part's own output credited as its source: the guard this fix needs), KH-1460 (charge-pump pins).

**Ruling 2026-12-22 (v3.0.4):** (R10) only a direction-aware rule lands, and only if it adds none on the 26-row sample (all 26 were fed).

### KH-1527: VM-001 reads bidirectional pins on a net pulled up to the lower rail (an open-drain I2C bus) at their own supply, so a 5 V + 3.3 V bus is an over-voltage error (`vm001-bidirectional-pulled-to-lower-rail`)

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 3 `vm001-bidirectional-pulled-to-lower-rail`; GitHub #76, "also seen"; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

Bidirectional pins of a 5 V part and a 3.3 V part on a net pulled up to the lower rail (an open-drain I2C bus) give the over-voltage error; nothing drives 5 V. Base and tip alike. Corpus at the tip: 48 errors / 32 units on I2C-named nets (71 / 44 for any bidirectional pin pulled to the lower level). KH-1348's remainder (a) is the VIH side of the same nets; nothing covers the over-voltage wording.

**Harness check (`a7ede805`):** Code: the pull level replaces a pin's level only for `_is_open_drain_endpoint` pins (validation_detectors.py:886-908: `open_collector` type, opto outputs, status / PG / fault names) at :1239-1247; a `bidirectional` SDA / SCL is none of these, so it keeps its IC's supply and the net's v_max is the higher supply. Corpus (tip outputs): eylolaycan stm32-f042f6-board `I2C_SDA`: U7 MCP23008 SDA (bidirectional, 5 V), U1 STM32F042 PF0 and U4 ICM-20602 SDA/SDI (bidirectional, 3.3 V), R9 4.7k to 3.3 V, error '5.0V / 3.3V'. Re-count over the tip VM-001 errors with my own filter (a top-level pin typed bidirectional, every pull-up on the lower level): 43 / 29 u on I2C-named nets, 67 / 42 u on any net; the filing's 48 / 32 and 71 / 44 come from a slightly wider filter, same order. Not a duplicate: KH-1348 (open; its remainder (a) is the VIH side of these nets), KH-1484 (cross-domain pass, open-drain pull level), KH-1457 (FIXED; an optocoupler open-collector output pulled to the lower rail).

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** new cases from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 3).
- hackclub/OnBoard MiniMorse SCL / SDA: ATmega328P at +5V, OLED DS1 at 3.3 V, 4.7k to +3.3V.
- AlexSniper/ATmega328_control_Board IC_SDA / IC_SCL: ATmega328PB at 5VDC, MCP23017 at 3.3VDC, 4K7 to 3.3VDC.
- Insight-Wisconsin/FES_Hardware ESP32_SDA / SCL: also KH-1468, since the DevKitC is read at 5 V from EXT_5V.
- The real issue on these nets is the KH-1348 (a) under-drive side. The ATmega328P TWI VIH is 0.7 VCC = 3.5 V at 5 V (Atmel-42735B §32.7 p372), above the 3.3 V pull-up.

### KH-1526: VM-001 skips every signal net of a detected level shifter or single-supply LVC / AVC buffer, so a 5 V output into a 3.3 V-only input on such a net goes silent (`vm001-exempt-net-hides-peers`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 2 `vm001-exempt-net-hides-peers`; GitHub #76.4; after KH-1466 and KH-1468; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4, after KH-1466 and KH-1468

Every signal net of a detected level shifter or tolerant buffer is skipped whole, so a 5 V output into a 3.3 V-only input goes silent once an SN74LVC1G17 input or an SN74LVC1T45 A port sits on the net. Base and tip alike: 2c06a289 took the SN74LVC1G17 off the level-shifter list and the same commit exempts its nets as a tolerant buffer (`validation_detectors.py:1160-1166`). Repro: `G/runs/i76/cli/c4_control.*` (error), `c4_lvc1g17.*`, `c4_lvc1t45.*` (silent). Corpus, instrumented tip on 1,949 units with the part left out as an endpoint and its nets judged: **+20 errors / 12 units, 0 true** in the 8 designs read (they are KH-1468 modules, KH-1466 passive pins, an optocoupler LED input, a regulator output on an unrecognised rail, and KH-1527 (`vm001-bidirectional-pulled-to-lower-rail`)). So the fix lands 20 false errors unless those go first. Fix direction: `:1160-1174`, collect the parts instead of their nets and leave those parts out of `ic_domains`. Side find for the same KH: SN74LVC gates on `_LOGIC_GATE_PATTERNS` (1G08, 1G14, ...) are judged as 3.6 V-maximum inputs (259 ICs / 140 units) while 1G17, 1G125 and 245A are exempt. Lists: `G/runs/i76/modes_added.json`, `list-lsdet.txt`, `list-sn74lvc.txt`.

**Harness check (`a7ede805`):** Repros `G/runs/i76/sch/c4_*` at `a7ede805` and base: `c4_control` VM-001 error '5.0V / 3.3V' at both; `c4_lvc1g17` and `c4_lvc1t45` silent at both. Code: validation_detectors.py:1160-1174 adds every non-power net of an `is_single_supply_lvc` part (:1162-1166) and of each level-shifter record (:1167-1174) to `shifted_nets`, and the net loop skips them whole (`if net_name in shifted_nets: continue`). 2c06a289 (2026-11-23, after v3.0.2) added the single-supply LVC branch (`domain_detectors.py` `is_single_supply_lvc`, :4293), so the 1G17's nets moved from the level-shifter exemption to the buffer one: silent at base and tip by two routes. Side find confirmed in code: `is_single_supply_lvc` returns False for a part matching `_LOGIC_GATE_PATTERNS` (domain_detectors.py:4256-4259), so SN74LVC1G08 / 1G14 gates stay judged while 1G17 / 1G125 buffers are exempt. The +20 errors / 12 u (instrumented copy) and the 259 / 140 u gate count were not re-measured. Not a duplicate: KH-1449 (open, 3.1; the opposite direction, a buffer that does translate), KH-1484 (cross-domain open-drain level), KH-1348 (VIH side).

### KH-1525: VM-001 takes a sink array's (ULN2003 / ULN2803) logic level from COM, the clamp-diode common, when its symbol types no `power_in` pin (`vm001-sink-array-com-level`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-18, the product's GitHub triage of #76 / #77 / #78 / PR #74 / PR #75 (`kh-filings-triage.md` A item 1 `vm001-sink-array-com-level`; GitHub #76.1; placement ruled by the user 2026-12-18); checked by the harness at `a7ede805`
**Target:** v3.0.4

A Darlington / sink array (ULN200x, ULN280x; same family: ULQ, TPL7407, MC1413, DS2003, TBD62xxx) takes a logic level from COM (the clamp-diode common) when its symbol types no `power_in`, so a 3.3 V input on it is a "12.0V / 3.3V" or "5.0V / 3.3V" VM-001 error. Fixed at the tip for a symbol that types its pins (88e16627); still an error for an all-passive or all-input symbol (mechanism of KH-1466: `_rail_pins`, `validation_detectors.py:545-592`, and `cannot_drive`, `:1189-1195`). Repro: `G/runs/i76/cli/c1_uln_generated.bb3071a0.json` (error) vs `c1_uln_stock.bb3071a0.json` (none). Corpus at the tip: 16 errors / 2 units, one design: Gninnorg/ThePreamp `ThePreamp-Analogue.kicad_sch` and its `(Copy)`, MCP23008 GP0-GP7 into a vendor ULN2803CDWR symbol with every pin passive, COM on +12V. Fix direction: by part number, a sink array gets no logic level where `ic_domains` is built (`:1139-1158`); pins typed `open_collector` stay endpoints. Facts checked: ULN2003A (SLRS027T) and ULN2803C (SLRS076B): COM = flyback-diode common, VI absolute maximum 30 V. Not checked: ULN2003LV (SLRS059B: COM powers the gate drive, inputs 5.5 V); its per-part input rating is a second line of the same KH (2 corpus units carry the part).

**Harness check (`a7ede805`):** Repros `G/runs/i76/sch/` run at `a7ede805` and the base export: `c1_uln_generated` (a generated ULN2003LVDR symbol, every pin passive, COM on +5V) VM-001 error 'Net SIG: 5.0V / 3.3V' at base and tip; `c1_uln_stock` (KiCad's ULN2003A symbol) error at base, none at tip (88e16627). Code: `_rail_pins` (validation_detectors.py:545-592) makes any rail pin of a symbol that types no `power_in` a rank-0 supply, so COM sets the level; `ic_domains` is built at :1139-1158; `cannot_drive` (:1189-1195) exempts only an `input` pin of a symbol that types outputs, so passive inputs drive. Corpus (tip outputs, the product's `corpus-tip-a7ede80` run): VM-001 errors with a ULN2803 on the net = 16 / 2 u, 8 each in Gninnorg/ThePreamp `ThePreamp-Analogue.kicad_sch` and its `(Copy)`; IC1 ULN2803CDWR has 20 pins, all typed passive, COM on +12V; the errors read '12.0V / 3.3V' on the MCP23008 GP lines. Not a duplicate: KH-1466 (open; passive / unspecified inputs read as drivers, the driver half of this case; this KH is the part-number rule for the COM level), KH-1347 (cross-domain table, 3.1), KH-1301 (FIXED; ULN2003 COM in RS-001's strap list, another rule).

### KH-1519: legacy multi-unit op-amps without library unit pin lists can take named pins of several units into one record (latent: 0 corpus records) (`legacy-multi-unit-pin-mixing`)

**Severity:** LOW
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 18 `legacy-multi-unit-pin-mixing`; Task 9, T9-B3; pre-existing); checked by the harness at `a7ede805`
**Target:** 3.1 (was v3.0.4; product + user, 2026-12-13 12h acceptance)

On legacy multi-unit op-amps without library unit pin lists, named pins of every unit land in one record (HAGIWOs 2044vcf U2 unit 1 read pin 6 of unit 2 as its non-inverting input). 85 of 356 dual records / 58 u were mixed at `16b7fd3d` (lane `a9877d93`); the guard `887e308f` stops the unnamed-pin half; the named-pin half is pre-existing, reach to be measured in v3.0.4.

**Harness check (`a7ede805`):** The cited repro does not reproduce at the tip. ijnekenamay/HAGIWOs_Module V2044_VCF_2044vcf.sch U2 (TL072CP from a dk_ library, unnamed in / out pins) reads `unknown` for units 1 and 2 at both base and tip: guard 887e308f skips unnamed pins when unit_pins is None and more than one unit is placed (signal_detectors.py:3328-3348). Named-pin half: I walked all 11,102 legacy .sch units at base and tip. OA-DET records of one reference whose units share identical (out, -IN, +IN) nets: base 0, tip 0. Records of 8- or 14-pin duals / quads that take out / -IN / +IN from different channels: base 0, tip 1, and that one is jrleeman U2, an LF356 single op-amp on pins 2 / 3 / 6, so not mixing. The walk had material: 68 (base) / 235 (tip) legacy multi-unit references with 2 or more classified unit records. The code path still exists: unit_pins is None when the library draws only one unit (legacy_reader.py:379-384), and named pins of every unit then match at :3350-3359. No duplicate: KH-1277 (FIXED) is the KiCad 6+ missing-(unit) case. **Correction:** The named-pin half is latent: 0 records at base and at the tip. If it is filed, it needs a synthetic legacy repro and must not cite HAGIWOs U2, which 887e308f fixed (base = tip = `unknown`).

**2026-12-13 note (product 12h acceptance §4):** moved to 3.1: latent, 0 records at base and tip. If it is ever worked, it needs a synthetic legacy repro, not HAGIWOs U2.

### KH-1518: the op-amp exclusion set hides real RC filters at an op-amp input and output (`rc-det-opamp-input-resistor-exclusion`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b (stretch)
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 16 `rc-det-opamp-input-resistor-exclusion`; Task 9, T9-B2 / T9-I2); checked by the harness at `a7ede805`
**Target:** v3.0.4

The input-resistor exclusion drops a real input RC whose cap sits on the source side of Ri (series coupling, shunt to a rail), RC at an open-loop inverting input, follower output RC and output isolation R + C. Now applies to the op-amps Task 9 detects: 238 real filters / 121 u hidden (`H/runs/task-9/rc-input-side-hidden-4081c1a9.tsv`, per-role columns). Same rule as for named-pin op-amps; narrowing it needs its own survey.

**Harness check (`a7ede805`):** rc-input-side-hidden-4081c1a9.tsv: 238 rows / 121 u. All 238 RC-DET (R, C) pairs are present at base and absent at the tip. In 222 rows / 120 u the R is the op-amp record's input_resistor at the tip. In the other 16 rows / 11 u (Filip83 x3, brandonbraun653 OrbitESC x2, Windfisch, oats-center x2, ...) the R is the record's feedback_resistor: an output isolation R read by the 2-hop path. The TSV itself marks those 16 rests_on_known_false = two-hop-feedback. The exclusion covers the whole opamp_exclude_refs set (feedback R, feedback C and input R; signal_detectors.py:721-733). Related, not duplicates: KH-1364 (open; RC pairing of a series input R with a source-side cap, the opposite error) and KH-145 (FIXED; introduced the exclusion). Note: 238 / 121 u of real filters hidden (RC-DET at base, none at the tip). 222 / 120 u are hidden by the input-resistor entry of opamp_exclude_refs (signal_detectors.py:721-733). The other 16 are hidden by the feedback-resistor entry on two-hop records and belong with opamp-two-hop-feedback-gain.

### KH-1517: with both inputs unnamed and typed input, OA-DET picks +IN / -IN by pin order (`opamp-unnamed-input-order`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 15 `opamp-unnamed-input-order`; Task 9, T9-I1); checked by the harness at `a7ede805`
**Target:** v3.0.4

When both inputs are unnamed and typed input, which one is inverting is decided by pin order. 3 / 3 u (`unnamed-input-order.tsv`).

**Harness check (`a7ede805`):** unnamed-input-order.tsv: 3 / 3 u (EdwardNatasaputra powerBoard ACW_First_{ACW_First,Controller,LDR_Circuit}, U14 unit 1, MCP6002). At base these were `unknown` records, so the tip changes them; it does not add them. Code: signal_detectors.py:3371-3375 takes the first input-typed unnamed pin as +IN and the second as -IN, in ctx.ref_pins order. In the LDR_Circuit snap, pin 2 (-IN A on an MCP6002) sits on the output net LDR_Output (a follower) but is read as +IN, and pin 3 is read as -IN, so the record says comparator_or_open_loop. Not a duplicate: no tracker hit.

### KH-1516: fully differential amplifiers (THS4521) are read as single-ended op-amps (`fda-read-as-opamp`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 14 `fda-read-as-opamp`; Task 9, T9-I1); checked by the harness at `a7ede805`
**Target:** v3.0.4

Fully differential amplifiers (THS45xx / THS41xx / LMH655x / ADA49xx / AD8138 / AD8139 / OPA1632 / LTC6362) are read as single-ended op-amps. 9 / 7 u (`fda-read-as-opamp.tsv`).

**Harness check (`a7ede805`):** fda-read-as-opamp.tsv: 9 / 7 u present at the tip, none at base. Every row is THS4521 (library Amplifier_Difference:THS4521ID / THS4521IDGK; values THS4521ID, THS4521IDGKR, THS4561), admitted by the value keyword 'ths' (signal_detectors.py:3279). Tip configurations: comparator_or_open_loop x7, transimpedance_or_buffer x2. THS41xx, LMH655x, ADA49xx, AD8138 / 9, OPA1632 and LTC6362 have no corpus record. Related but not a duplicate: KH-1223 (open, Wave 3.1) covers difference amps in the same Amplifier_Difference library (AD8276), but that is a different topology. An FDA has external feedback on each of its two outputs.

### KH-1515: transconductance amplifiers (LM13700, CA3080) are read as op-amps (`ota-read-as-opamp`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 13 `ota-read-as-opamp`; Task 9, T9-I1); checked by the harness at `a7ede805`
**Target:** v3.0.4

LM13700 / LM13600 / CA3080 / CA3280 / CA3094 / NE5517 transconductance amplifiers are read as op-amps (gain from resistors). 39 / 17 u (`ota-read-as-opamp.tsv`).

**Harness check (`a7ede805`):** ota-read-as-opamp.tsv: 39 / 17 u present at the tip, none at base (new with the `~` reading). Values: LM13700 x34 and CA3080 x5, all with library Amplifier_Operational:*, which opamp_lib_keywords admits (signal_detectors.py:3277). LM13600 / CA3280 / CA3094 / NE5517 are a family list with no corpus record. 8 of the 39 are also in ground-tied-inverting-input.tsv. Not a duplicate: no tracker hit for LM13700 / CA3080 / OTA / transconductance.

### KH-1514: an op-amp whose inverting input sits on a ground rail still gets a feedback resistor or a gain class (`opamp-ground-tied-inverting-input`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 12 `opamp-ground-tied-inverting-input`; Task 9, T9-I1); checked by the harness at `a7ede805`
**Target:** v3.0.4

A record whose inverting input sits on a ground / supply / reference rail still gets a feedback resistor or a gain class. 17 / 10 u (`ground-tied-inverting-input.tsv`).

**Harness check (`a7ede805`):** ground-tied-inverting-input.tsv: 17 / 10 u present at the tip with the stated Rf / gain, none at base. The -IN net is GNDREF on 13 rows and GND on 4. No row has a supply or reference rail. Code: no rail test on neg_net before the feedback search (signal_detectors.py:3415) or before the configuration (:3523). Overlap: every one of the 17 rows is also on another list. 9 are in two-hop-feedback.tsv (Desval27 FormantKO U1.3 x4 with R25 to SQUARE; lennartquerter TL074 U2 x5), and 8 are in ota-read-as-opamp.tsv (lennartquerter LM13700 U5 / U6). Not a duplicate: no tracker hit. Note: 17 / 10 u, all with -IN on GND (4) or GNDREF (13). Each record is also listed under opamp-two-hop-feedback-gain (9) or ota-read-as-opamp (8), so fixing those two removes every listed record. The mechanism (no rail test on -IN, signal_detectors.py:3415) has no corpus record of its own.

### KH-1513: OA-DET takes a feedback resistor on a two-hop path (not across the output and -IN) and states a gain from it (`opamp-two-hop-feedback-gain`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 11 `opamp-two-hop-feedback-gain`; Task 9, T9-I1); checked by the harness at `a7ede805`
**Target:** v3.0.4

OA-DET takes a feedback resistor that is not on both the output and the inverting-input net (a two-hop path, often an output isolation or load resistor) and states a gain from it. 75 records / 40 u (list `H/runs/task-9/known-false/two-hop-feedback.tsv`). The parent reads `~` pins the same way.

**Harness check (`a7ede805`):** two-hop-feedback.tsv: 75 rows / 40 u. All 75 OA-DET (ref, unit) records are present at the tip and none at base: the `~` reading adds them all. Mechanism: signal_detectors.py:3447-3479 (2-hop path: an R or C from the output to a mid net, then a part from the mid net to -IN; an output-side resistor becomes Rf at :3467-3471). The same code is at base (f029b285 :3433), so the parent applies it to named-pin op-amps. At the tip, Rf's two nets differ from {output, -IN} on 73 / 75 rows. The 2 clectric-diy Spark-AE rows (U6.2 R62 on VREF_1V65, U8.2 R74 on VREF_2V5) have Rf directly across output and -IN, with the feedback taken after an isolation resistor. What is wrong there is the input resistor (a rail load), as the TSV's own note says. 9 of the 75 are also in ground-tied-inverting-input.tsv. Not a duplicate: KH-149 and KH-655 (both FIXED) cover the 2-hop degenerate case and set order. Note: 75 records / 40 u. 73 of them take an Rf that is not across output and -IN (signal_detectors.py:3447-3479). The 2 clectric-diy Spark-AE rows (U6 unit 2, U8 unit 2) have a direct Rf and read a load on a reference rail as Ri: they are a different fault.

### KH-1511: an outline footprint that does not close is measured against its own box, so PM-002 puts it 0.0 mm from the edge (`pm002-open-outline-owner`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 9 `pm002-open-outline-owner`; Task 3, T3-EU160, R-H2); checked by the harness at `a7ede805`
**Target:** v3.0.4

An outline footprint that does not close is checked against its own box, so PM-002 reports it on its own edge. Repro: mbouyer marine_chartplotter `hardware/marine_gps.kicad_pcb`: "EU160 is 0.0mm from board edge" (error). The parent gives the same on an open board `gr_line` outline.

**Harness check (`a7ede805`):** Gate pcb plain tip, mbouyer marine_chartplotter hardware_marine_gps: PM-002 error 'EU160 is 0.0mm from board edge' present; base 0. Code: the open outline makes outline_loops None (pcb/assembly.py:441), so every footprint, the owner included, is measured against the bounding box (:464 _bbox_clearance). The box is drawn by EU160's own open outline, so EU160 sits at 0.0 mm. No existing KH (KH-666 closing, KH-657 is GR-005).

### KH-1510: PM-002 measures a courtyard against another footprint's Edge.Cuts window (reverse-mount LEDs get a false overhang) (`courtyard-in-foreign-footprint-cutout`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 8 `courtyard-in-foreign-footprint-cutout`; Task 3, T3-I1, R-H2); checked by the harness at `a7ede805`
**Target:** v3.0.4

A reverse-mount LED whose courtyard spans a window another footprint draws on Edge.Cuts gets PM-002 "courtyard overhangs board edge". Repro: Bastardkb Charybdis-PCB-thumbs `flex.kicad_pcb` "D11 courtyard overhangs board edge by 1.45mm" (window of D10 `SK6812_mini_e_corners`); 14 errors on 3 boards (dactyl-pcb-single-col D7-D12, Scylla flex, Charybdis flex). The parent gives the same record for an LED in a board-drawn cut-out. KiCad has no courtyard-to-edge DRC.

**Harness check (`a7ede805`):** Gate pcb plain tip: all 14 rows of H/runs/task-3/hand/known-false-foreign-cutout.jsonl present, all error, on 3 u: Bastardkb Charybdis-PCB-thumbs flex D3 / D11 / D13; Scylla-PCB-thumb-cluster flex D3 / D6 / D8 / D11 / D13; dactyl-pcb-single-col D7-D12. Base 0 (footprint cut-outs unread before KH-666). Code: pcb/assembly.py:450-461 exempts only the footprint that owns an Edge.Cuts cut-out; every other footprint is measured against loops that include the foreign window (:462-463). KiCad has no courtyard-to-edge DRC (drc_item.h). No existing KH.

### KH-1509: a zero-radius Edge.Cuts `gr_circle` makes the outline loops unusable; KiCad ignores it (`outline-zero-radius-circle`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 6 `outline-zero-radius-circle`; Task 3, T3-KH2; pre-existing); checked by the harness at `a7ede805`
**Target:** v3.0.4

A zero-radius `gr_circle` on Edge.Cuts makes our loops unusable; KiCad ignores it. Repro: Jetsama MUX, SWITCHES; PlummersSoftwareLLC Pong (width / height still match kicad-cli).

**Harness check (`a7ede805`):** Gate pcb plain: Jetsama DigitalLogicProject PCBS_MUX_MUX and PCBS_SWITCHES_SWITCHES 30.0 x 15.0 at base and tip (edges 3 -> 5). kicad-cli 10.0 stats on a MUX copy: 30.0000 x 15.0000 mm. Tip outline_loops on the snap edges returns None: the Edge.Cuts circle has center == end (165.1, 81.28), and _outline_shape_points returns None for r <= 0 (geometry.py:194), which makes the whole outline unusable. PlummersSoftwareLLC Pong was not checked. No existing KH.

### KH-1508: the board box takes Bezier control points; KiCad takes the curve (`outline-bezier-bbox`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 5 `outline-bezier-bbox`; Task 3, T3-KF; pre-existing on 8 more boards); checked by the harness at `a7ede805`
**Target:** v3.0.4

The board box takes Bezier control points, KiCad the curve. Repro: Pips801 minibadges `Camera.kicad_pcb`: 25.837 × 18.981 vs kicad-cli 25.8038 × 18.9622 (sampled curve 25.809 × 18.9657). Pre-existing: EanNewton torn_left / torn_right, GEIGEIGEIST KLOR / TOTEM, hackclub totem, HandHeldLegend UGC_Main, idank corne-cherry, markstory ursa-minor: the sampled points give kicad-cli within 0.005 mm on all 8.

**Harness check (`a7ede805`):** Gate pcb plain tip: Pips801 minibadges Camera 25.837 x 18.981 (89 edges), base none. kicad-cli 10.0 stats on a copy: 25.8038 x 18.9622 mm. Code: pcb/reader.py:2039-2043 adds every curve point, control points included, to the board bounding box, while outline_loops samples the curve (geometry.py:183 via _bezier_points :131). The 8 pre-existing boards were not checked. No existing KH (no tracker hit for bezier / gr_curve / control points).

### KH-1507: crossing, duplicate or folding Edge.Cuts loops are sized as an outline; KiCad rejects them (`outline-overlapping-loops`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 4 `outline-overlapping-loops`; Task 3, T3-KF; pre-existing on 7 more boards); checked by the harness at `a7ede805`
**Target:** v3.0.4

KiCad rejects intersecting or folding outlines ("malformed outline (self-intersecting)") and builds no outline (or drops a rail); we size the board from the loops. Repro: ibnuda alicia-cook `switch-hole.kicad_pcb` (50 rotated pad-less footprint squares overlap): we print 279.69 × 86.408, kicad-cli no outline. Pre-existing: skysedge RUST panel mock-ups ×3 (6 abutting `gr_rect` rails; KiCad 288.5 × 111.5 without the top rail, we 121.5), efogtech paw3395-bb / paw3805-bb and both @3bdcb82 copies (collinear segments fold back at the lower edge; KiCad no outline). Folds the KH-666 addendum's "a self-intersecting outline is not detected".

**Harness check (`a7ede805`):** Gate pcb plain tip: ibnuda alicia-cook switch-hole 279.69 x 86.408 (200 edges), base none. kicad-cli 10.0 stats on a copy: has_outline false. KiCad rejects crossing or duplicate segments in checkSelfIntersections (convert_shape_list_to_polygon.cpp:569-643, called at :1142) and a chain that runs into a consumed shape (:964-970, 'self-intersecting'). Tip: _loops_intersect (geometry.py:299) is used only by outline_board_area (:353); outline_loops, the board box and PM-002 ignore crossings. Pre-existing, base = tip: skysedge RUST PanelDesign units read 288.5 x 121.5. There are 4 of them (Rev1.0 FirstProduction, TOBY, Mainboard-BGA, Nov10_2022) where the product says x3; not checked against kicad-cli. efogtech paw3395-bb / paw3805-bb (+ @3bdcb82) read 15 x 27.5. KH-666 (closing) addendum 'self-intersecting outline is not detected' folds here. Note: Say that the fold-back case (efogtech paw: collinear segments fold back, KiCad's chain hits a consumed shape) is the 'consumed -> reject' step of the KiCad chaining port that open KH-1278 already asks for. Cross-reference KH-1278. The crossing-loops case (alicia-cook, skysedge) is checkSelfIntersections and is new. Recount the skysedge panel mock-ups: 4 PanelDesign units read 288.5 x 121.5. Harness note (KH-666 close): this KH also carries the second item of KH-666's 2026-10-29 addendum: the duplicate-outline guard matches exact vertices only (a circle redrawn as arcs, or an offset copy, still cancels).

### KH-1506: a zero-length `fp_line` at an outline vertex makes the footprint a hole in KiCad; we drop it and keep the outline (`outline-zero-length-edge-hole`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 3 `outline-zero-length-edge-hole`; Task 3, T3-KF); checked by the harness at `a7ede805`
**Target:** v3.0.4

A zero-length `fp_line` at a vertex of an outline becomes a second closed contour in KiCad, which makes the footprint a hole; we drop it and keep the outline. Repro: pdp7 art `flower-v2.kicad_pcb`: we print 25.885 × 50.79, kicad-cli gives an outline of 0 × 0 (25.8846 × 50.7902 with the line deleted); `pumpkin-medium.kicad_pcb`: 176.401 × 45.744 vs kicad-cli 53.4755 × 45.7438. Known-false, 2 boards.

**Harness check (`a7ede805`):** Gate pcb plain tip: pdp7/art flower-v2 25.885 x 50.79 (450 edges), pumpkin-medium 176.401 x 45.744; base: no outline (footprint Edge.Cuts unread, KH-666). kicad-cli 10.0 'pcb export stats' on a copy of flower-v2: has_outline true, 0.0000 x 0.0000 mm. Code: pcb/geometry.py:226 drops a zero-length open shape before chaining, and outline_board_area (:342) gives up on any zero-length line. KiCad: a footprint with more than one closed contour becomes a hole (convert_shape_list_to_polygon.cpp:1434-1437). The product notes that KiCad's handling depends on chain order (absorbed at a plain square's vertex), so a fix rides on the KH-1278 chaining port. No existing KH.

### KH-1505: a zone outline written as one full-circle arc (`start == end`) reads as a zero-area outline (`zone-full-circle-arc`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 2 `zone-full-circle-arc`; v3.0.4; Task 2, T2-C2..C4); checked by the harness at `a7ede805`
**Target:** v3.0.4

A zone outline written as one arc with `start == end` (a full circle) reads as a zero-area two-point outline (the shared `pts_coords`); KiCad takes the midpoint of start and mid as the centre (`trigo.cpp` `degenerateArcCenter`). Reach: 32 newly read footprint keepouts on 9 u and 20 board keepouts (already so at base). Misses only (the chord lies inside the disc). Related, different object: KH-1145 (full-circle `gr_arc` read as a point).

**Harness check (`a7ede805`):** Probe of tip pcb/geometry.py:49-73 pts_coords on (pts (arc (start 10 0) (mid 0 0) (end 10 0))) -> [(10,0),(0,0),(10,0)]: zero area, because arc_points (:18-46) sees a zero determinant (start == end) and returns the 3 points. Base gives the same. KiCad: trigo.cpp:398-430 degenerateArcCenter takes the midpoint of start and mid when start ~ end (:422-426), and shape_arc.cpp:971-977 GetCentralAngle returns 360 deg for start == end, so the outline is a full circle. Reach: walk of gate pcb snaps, keepout_zones with area_mm2 <= 0: base 226 on 43 u -> tip 258 on 52 u (+32 / +9 u, which matches the '32 newly read footprint keepouts on 9 u'). Source parse of the 51 mappable tip units with zero-area keepouts: single-arc start == end keepouts at board level 175 on 22 u (e.g. the OPL XIAO library board, 4 copies x 24; intechstudio FP-XX16_jlc_order 31), in footprints 27 on 7 u (+4 zero-area on 1 Amronos unit not mapped). Different object from KH-1145 (gr_arc) and KH-1283 (legacy Edge.Cuts arc). Note: Reach: board keepouts drawn as one full-circle arc number 175 on 22 u (harness source count), not 20. The footprint count, 32 newly read on 9 u, matches the snap delta.

### KH-1504: the ESD-bypass placement entry pairs an ESD array with a cap on any shared non-ground net, and DC-001 reads it as decoupling (`decoupling-parts-without-supply-pin`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` B item 1 `decoupling-parts-without-supply-pin`; v3.0.4; Task 1, R-H2); checked by the harness at `a7ede805`
**Target:** v3.0.4

EMC without a schematic reads parts that take no decoupling as decoupling targets: the ESD-bypass branch takes any shared non-ground net, and an optocoupler / shunt reference is judged like an IC. Repro (emc `--no-schematic` and its `_full` lane): hookprobe `hardware_hookprobe-sbc_schematic_hookprobe-sbc.kicad_pcb` "Decoupling cap too far from U24" / "U26" (TPD4E05U06, no supply pin; C534 / C542 are USB AC-coupling caps); alxgmpr sierra-to-usb `hardware_appliance.kicad_pcb` "No decoupling cap found near U1703" (FOD817AS) / "U1704" (TL431): 8 errors, all false. Debatable: DC-002 on ESD arrays with a VCC pin (Giris TMR2615F U1 / U9, MicroKey8 U2, sprocket rp2350 U4, Atlas2350 U8): 14 errors. KiCad has no such rule; the parent gives the same records on the boards rewritten with `(at)`.

**Harness check (`a7ede805`):** ESD half: pcb/assembly.py:157-176 pairs ESD-array 'ICs' with caps through _nearby_decoupling_caps(ic, caps) with no signal-net filter (:163), so any shared non-ground net counts. emc_rules.py:720-748 check_decoupling_distance then emits DC-001 on those entries without looking at category 'esd_bypass'. Gate pcb plain tip, hookprobe hardware_hookprobe-sbc_schematic_hookprobe-sbc: decoupling_placement U24 TPD4E05U06 esd_bypass, closest 8.39 mm C534 on USBC1_TX2C_N; U26 9.45 mm C542 on USBC2_TX1C_P (base has no entry: KH-1133). The product's kept emc_nosch records (H/runs/task-1/checks/recs-emc_nosch.jsonl) show DC-001 error 'Decoupling cap too far from U24' / 'U26' added. DC-002 half: emc_rules.py:788-790 checks a U/IC part whenever the schematic type is None, i.e. with no schematic. Tip pcb sierra-to-usb hardware_appliance: U1703 FOD817AS and U1704 TL431LIAIDBZR are not in decoupling_placement, and recs-emc_nosch.jsonl has DC-002 for both. Gate emc snaps for these units were not yet written when checked. Note: Split it. File the ESD-bypass half new: the esd_bypass branch takes any shared non-ground net (assembly.py:157-176), and DC-001 reads esd_bypass entries as decoupling (emc_rules.py:720-748). Then KH-167's ESD exclusion is undone through this side branch. The no-schematic DC-002 half (FOD817AS optocoupler, TL431 shunt reference, and the 14 'debatable' ESD arrays with a VCC pin) is KH-943's open half ('With no schematic ... the type is None and the part is still checked; the require-a-supply-pad half for PCB-only runs is not done'). Make it an addendum to KH-943. Harness split: this KH keeps the ESD-bypass half (DC-001 on U24 / U26). The no-schematic DC-002 half (FOD817AS U1703, TL431 U1704 and the 14 debatable ESD arrays with a VCC pin) is the open half of KH-943 (addendum there).

### KH-1503: bom_manager takes the first-written unit's DNP flag; KiCad's BOM marks a reference DNP when any of its units is (`multi-unit-dnp-split`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b (the analyzer twin)
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` A item 10 `multi-unit-dnp-split`; v3.0.4; Task 10, SK harness ask 3); checked by the harness at `a7ede805`
**Target:** v3.0.4

KiCad's BOM marks a reference DNP when any of its units is DNP; we keep per-unit flags, so bom_manager lists the reference fitted. Repro: `O/sch-SK/fixtures/rulearea/ra_flags.kicad_sch` U2 (unit 2 inside a DNP area): kicad-cli 10.0.8 BOM omits U2; ours keeps it (BOM 15 / 17, Task 10). Pre-existing (any DNP source); corpus reach not measured.

**Harness check (`a7ede805`):** KiCad 10.0.8 BOM (O/sch-SK/runs/rulearea/bom10.csv, ungrouped, 17 rows; R11 / R41 excluded-from-BOM are left out) lists U1, U2 and U3 all marked 'DNP'. U2 has only unit 2 inside DNP area L, and KiCad's netlist (net10.xml, racmp 'U2 kicad=-') keeps U2 not-DNP, so only the BOM merges by 'any unit'. Ran tip bom_manager analyze --recursive --json on a copy of the fixture: one DNP line [U1, U3] and U2 on its own fitted line (10 lines / 17 components). Base: one fitted line [U1, U2, U3] (rule-area flags not read, KH-1131). Mechanism: generate_bom keeps the first-written unit's flag (seen_refs, bom_manager.py:319-322; dnp = bool(sym['dnp']) at :386-387; base same code at :321 / :386), so any per-unit DNP source splits the same way (pre-existing). No existing KH (KH-707 unit counts, KH-1131 rule-area flags, KH-594 on_board are different). Note: Repro: kicad-cli 10.0.8 BOM lists U2 marked DNP (bom10.csv), it does not omit it (only --exclude-dnp would). We list U2 as a fitted line, because bom_manager takes the first-written unit's DNP flag (bom_manager.py:319-322, :386-387). KiCad's netlist keeps per-symbol flags (U2 not DNP in net10.xml), so the fix belongs in bom_manager (a reference is DNP when any unit is), not in the schematic reader. Drop 'BOM 15 / 17' (the tip output has 10 lines / 17 components).

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** bom_manager marks a reference DNP when any unit is (1edc4afc), as 10.0.8 and 10.0.9 do; the contract test's xfail is gone. Open: the analyzer's `bom[]` still splits by unit (U2 fitted on `ra_flags`). By design: for a duplicated reference KiCad marks DNP when any copy is, bom_manager keeps each copy's flag.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** the twin (`schematic/bom_stats.py:62-67`) needs the `?` / unit-count guard, or 136 refs on 82 standard units turn DNP wrongly; without it the twin stays out of v3.0.4.

### KH-1502: `check_instance_consistency` passes two unit-1 placements of one reference (more instances than distinct units reads as fine) (`ref-collision-unit-check`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` A item 9 `ref-collision-unit-check`; v3.0.4; R-SN6, KH-1277 residue); checked by the harness at `a7ede805`
**Target:** v3.0.4

`check_instance_consistency` (`schematic/audits.py:1404-1418`) treats "more instances than distinct units" as fine, so two unit-1 placements of one reference pass. A reader default of unit 1 for a symbol with no `(unit)` (KiCad's reading; `components[].unit` stays `null` today on 1,108 components / 44 u) would remove the one true warning on PySpice electrolab U5301 unless this check counts placements per unit first. Fix both together.

**Harness check (`a7ede805`):** Tip schematic/audits.py:1345 check_instance_consistency; the collision block is :1399-1423, with 'if len(uuids) > len(units) and len(units) > 0: pass' at :1414-1415 and a warning only when no unit is set (:1416). Base the same (:1412-1413). Gate schematic snaps, base and tip, PySpice-org/kicad-rw electrolab-cta-control-board_Analog_inputs: instance_consistency_warnings 'U5301: appears on 2 sheets with different UUIDs (reference collision?)'. U5301 (NCS2325D) has 6 component rows, all unit null, 3 uuids x _sheet 1/2. A unit-1 default gives units {1} and 3 uuids > 1, so the check passes and the warning is lost, as claimed. 1,108 components / 44 u with null unit: not measured (a 28 GB schematic walk). Not a duplicate: the KH-1277 FIXED.md entry (2026-12-11) names exactly this residue for the 12h list.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** skip refs already in `annotation_issues.duplicate_references`, or 1,667 refs in 296 units are reported twice.

### KH-1499: a KiCad 11 footprint `(scale)` leaves pad and drill sizes at the library size; KiCad scales them (`footprint-scaled-geometry`)

**Severity:** LOW
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` A item 5 `footprint-scaled-geometry`; **3.1**; Task 1, plan); checked by the harness at `a7ede805`
**Target:** 3.1

A KiCad 11 `(transform (scale sx sy))` scales positions and courtyards (read as KiCad does), but pad and drill sizes stay the library sizes. Repro: LimesKey parsnip-node `parsnip.kicad_pcb`: 4 diagnostics "REF**: footprint scaled 0.75 x 0.75" / "positions and courtyards scaled; pad and drill sizes are the unscaled library sizes" (31 lines on 8 u, scales 0.03-1.1, all logo / artwork footprints). KiCad scales the pads too.

**Harness check (`a7ede805`):** Walk of all gate pcb snaps (21,224 tip / 21,222 base, plain): diagnostics 'footprint scaled' at tip 31 lines on 8 u, scales 0.03-1.1; base 0. Units: LimesKey parsnip-node parsnip (4) + 7 lennartquerter euro-rack-synth panels / brain (27). Every one of the 31 footprints has pad_count 0 (synth-gfx QR / half-tone patterns, WEEE logo, Smolhaj, LOGO). Code: pcb/reader.py:916-920. KiCad scales the pads: footprint.cpp:3710-3737 SetTransformScale -> pad->OnFootprintRescaled; pad.cpp:2494-2508 ('Pad size, drill, and offset auto-derive from lib-frame padstack values through the parent transform'). Not a duplicate: KH-1133 (closing) asked to read scale, and this is its pad residue. Note: parsnip's 4 diagnostics are REF** 0.75, smolhaj 0.2, BOYKISSER 0.45 and REF** 0.7, not four 'REF**: footprint scaled 0.75 x 0.75'. Add that all 31 scaled footprints in the corpus have no pads, so no output moves today. Target 3.1 stands.

### KH-1498: PM-002 reports every part on a switch plate or panel file as off-board or too close to an edge (the plate's cut-outs are holes of the board) (`pm002-plate-panel`)

**Severity:** MEDIUM (285 false PM-002 records, 152 of them error, on 45 plate / panel boards)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` A item 3 `pm002-plate-panel`; v3.0.4; Task 3, R-PLATE); checked by the harness at `a7ede805`
**Target:** v3.0.4

With KiCad's outline taken as is, a switch plate or panel file's cut-outs are holes of the board, so PM-002 reports every part on the plate as off-board, overhanging or too close to an edge. Repro: ArchieAtkinson Inflorescent `eCAD_Plate_Plate.kicad_pcb`: "H2 is 0.16mm from board edge" against the SW5 `MX_Plate_Hole` outline; KiCad has no courtyard-to-edge DRC. 285 records (152 error) on 45 plate / panel boards in the plain output (4 real boards with plate-like names kept out), plus the same records in `pcbfull` on the 21 of them in the `--full` census: 177 (122 error), listed by ruling CL-PCB5. Fix direction: recognise a plate / panel file (no copper, switch-hole footprints) and skip PM-002, or read only the outer loop for PM-002 there.

**Harness check (`a7ede805`):** Gate pcb plain, tip: all 285 rows of H/runs/task-3/hand/known-false-plate-K.jsonl are present, matched by unit + PM-002 summary, on 45 units: 152 error / 75 warning / 58 info. At base 4 of them exist (AxelVoitier keebs Lergo TopPlate x4, 'REF** is 0.0mm from board edge'); the other 281 come with the footprint-outline reading (KH-666). The repro row (ArchieAtkinson Inflorescent eCAD_Plate_Plate H2, 'H2 is 0.16mm from board edge (edge-mount footprint ...)') is present; note it is info grade. KiCad has no courtyard-to-edge DRC: drc_item.h has DRCE_EDGE_CLEARANCE for copper only, and the courtyard items are missing / malformed / overlap / PTH / NPTH. pcbfull 177 (122 error) on 21 u: not measured (fc gate not ready). No existing KH (searched PM-002, plate, panel, MX_Plate; KH-1050 / KH-1120 / KH-753 are other PM-002 shapes).

### KH-1497: KO-001 tests every closed outline on a footprint's courtyard layer; KiCad tests only the first (`ko001-every-courtyard-outline`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-12-13, product v3.0.3 Wave 12h handoff (`kh-filings-wave12h.md` A item 2 `ko001-every-courtyard-outline`; v3.0.4; Task 2, T2-C1b, R-KO-PADS note); checked by the harness at `a7ede805`
**Target:** v3.0.4

KO-001 tests every closed outline on a footprint's courtyard layer; KiCad tests only the first. Repro: jet1971 logger_2_kicad `Data Logger 2.kicad_pcb`: "Keepout violation: TC1 inside keepout zone " (error; TC1's B.CrtYd has 4 outlines); KiCad DRC does not flag TC1's courtyard and instead flags TC1's NPTH pads against U1's area. Note (R-KO-PADS): KiCad flags the owner's pads inside its own keepout (jet1971 TC2); KO-001 tests no pads, so that record is missed (follow KiCad when KO-001 tests pads).

**Harness check (`a7ede805`):** Gate pcb plain jet1971/logger_2_kicad 'Data Logger 2.kicad_pcb': KO-001 base 0 -> tip 1 'Keepout violation: TC1 inside keepout zone ' (U1's footprint keepout, newly read by Task 2). TC1 has 4 fp_poly on B.CrtYd; tip reads 4 polys and tests all of them: pcb/assembly.py:1242-1258 _courtyard_meets_area, courtyards_collide(polys, side['polys']) at :1257 (base same at :1244). KiCad tests only the first outline: pcbexpr_functions.cpp:611-645 collidesWithArea, areaOutline.Collide(&courtyard.Outline(0)); several closed outlines are not malformed (footprint.cpp:4334-4430 BuildCourtyardCaches). kicad-cli 10.0 DRC on a copy: no footprint record for TC1; 'NPTH pad of TC1' x5 in 'keepout area of U1'; own-keepout pad records TC1 x6 and TC2 x6. No existing KH (KH-958 is a doubled identical outline, not this). Note: R-KO-PADS note: KiCad flags the owner's pads inside its own keepout on both TC1 (x6) and TC2 (x6), not TC2 only. 'KO-001 tests no pads' is already open as KH-1102 (KO-001 never checks a rule area's pads / tracks restriction), so put the owner-pad note on KH-1102 instead of this KH. Harness note: the R-KO-PADS owner-pad note moves to KH-1102 (KO-001 tests no pads), as an addendum there.

### KH-1493: PU-001's open-drain suffix test matches `FORCE-` because it ends in `CE` (MAX31865) (`pu001-force-suffix`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, harness agent verifying the Wave 12d-3 close of KH-1314 at `16113275`
**Target:** v3.0.4

**Symptom:** the pin-name suffix test in `validation_detectors.py` ~:321-324 reads `FORCE-` as an enable (`…CE`), so PU-001 asks for a pull-up on the MAX31865 RTD force pin: 22 false PU-001 / 13 u, base = tip. Same mechanism as KH-1314's `…OD` clause; no open KH names it.
**Harness check (`16113275`):** corpus walk of both gate trees: 22 PU-001 records / 13 u on MAX31865 `FORCE-`, identical at `02768499` and `16113275`.

**2026-12-18 addendum (GitHub triage filing `pu001-int-suffix-supply-name` (found while checking #77), `kh-filings-triage.md` A item 13, folded in by the harness: this KH already covers it):**
PU-001 reads the supply net `VCCINT` as an interrupt line by its `INT` suffix and asks for a pull-up (ehbc-project, EPF6016). Reach not counted; it sits inside the 377 PU-001 records / 254 units whose net also carries the same part's supply pin (`G/runs/i77/pu_same_part.py`).

Harness check (`a7ede805`): Fold into KH-1493: the same suffix test, validation_detectors.py:321-324 `pin_upper.endswith(pn)` over `_PULLUP_PIN_NAMES` (:173-184, which holds `INT`), reads `VCCINT` as `…INT` the way it reads `FORCE-` as `…CE`. **Correction:** it is the pin name, not the net: EPF6016QC240 pins named `VCCINT`, typed `power_in`, on unnamed single-pin nets ('U29 pin VCCINT (__unnamed_15) missing pull-up resistor'). Tip outputs: 54 PU-001 records / 8 u, all ehbc-project ehbc-proto1-board, all EPF6016QC240.

**2026-12-18 addendum (product → harness, reach of the `VCCINT` case at the tip; corrects the 54 / 8 u in the addendum above):**
Over the product's tip run `W3/corpus-tip-a7ede80` (`a7ede805`): 82 PU-001 "missing pull-up" records / 13 u / 5 repos on pins named `VCCINT*`: ehbc-project 54 / 8, hdlguy 16 / 2 (incl. `VCCINT_1` / `VCCINT_2`), tpecar 9 / 1, Hyiger-Designs 2 / 1, es-ude 1 / 1. Also es-ude elastic-ai.hardware `v6_board_main_env`: "U8 pin VCCINT: pull-up R21 value too low (1R)" on `FPGA_VCC_1V`.
  Harness check (`a7ede805`, same run): 102 "missing pull-up" records / 15 u / 6 repos. The product's five repos match one for one; the product's count misses arsanysamir AES-HW 20 / 2 u (U4 XC7S50-FTGB196, units `Hardware Engneering_Project_schematic_FPGA.kicad_sch` and `…_schematic_calculator.kicad_sch`, both rc 0 in the run's `rows.jsonl`). The value-too-low record is the only other `VCCINT` PU-001 (1 / 1 u; its `pins` list is empty, so a walk on `pins[].pin` misses it). Its R21 is not a pull-up: Value `0.82R`, from `VCC_1V` (also on U5 `SENSE3+`, so a current-sense shunt) to `FPGA_VCC_1V`, the net of U8's ten `VCCINT` pins (SPARTAN7-LX15). PU-001 reads the supply shunt as a pull-up and prints 0.82 Ω as "1R". The 54 / 8 u in the addendum above counted the ehbc board only.

### KH-1492: PU-001 still asks for a pull-up on an MCP73831 `STAT` pin whose Value does not name the part (`pu001-tristate-stat-by-value`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, harness agent verifying the Wave 12d-3 close of KH-1378 at `16113275`
**Target:** v3.0.4

**Symptom:** `_is_tristate_status` (`validation_detectors.py` ~:858-861) reads the Value / MPN only, so an MCP73831 drawn with Value "Charge Mgmt. IC" keeps its PU-001 on the tri-state `STAT` pin: skysedge RUST ×12 units, base = tip. KH-1378's fix covers the 194 records / 181 u whose Value names the part.
**Harness check (`16113275`):** 74th/74th-oshw-projects TEST-test-lipo_battery 'U2 pin STAT (__unnamed_8) missing pull-up' 1 -> 0. Corpus PU-001 on STAT of an MCP7383x part (Value / lib), base -> tip: 194 / 181 u removed (the KH's census, exact); PU-001 STAT overall 405 -> 211. Code at tip: validation_detectors.py:343 (validate_pullups now asks _is_tristate_status). Residue at the tip, not in the KH's 194 (base = tip): 12 PU-001 / 12 u on skysedge/RUST_Hardware (Value 'Charge Mgmt. IC' on Battery_Management:MCP73831-2-OT, *_PowerManagement / *_Mainboard sheets) because _is_tristate_status (:858-861) reads Value / MPN only, not the lib symbol; plus Apoll011 / mohamedboubaker 'MCP73031' (typo Value on an MCP73831/2 symbol, ambiguous) x2. pfork MCP73832-2 x2 are right (MCP73832 STAT is open drain).

### KH-1491: VM-001 under-drive judges an analog switch's control pins only for the cited families; 74HC405x parts drawn with CD4051 names and uncited families lose them (`analog-switch-control-families`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c (stretch)
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 21 `analog-switch-control-families`); checked by the harness at `16113275`
**Target:** v3.0.4; fix-wave B4 `ce2d848f`, controller ruling; the under-drive check on switch control pins is new in this range, 0 records today

VM-001 under-drive judges an analog switch's control pins only for the cited families in `_SWITCH_CONTROL_PINS` (`validation_detectors.py`): CD4051B / 52B / 53B A / B / C / INH (+ S1-S3 on KiCad's CD4053B symbol), 74HC(T)405x / 4067 S0-S3 / E, ADG / TMUX IN / IN1-IN4 / EN / A0-A2. Latent false negatives (fix-wave report "Concerns" 1-2, `W3/runs/fixwave/sw-latent.txt`): (a) 35 parts / 27 u of a cited 74HC405x family drawn with CD4051-style names (A / B / C / INH, or EN on a CD4053B / CD74HC4051 symbol) lose their selects: Value 74HC4051 on KiCad's `4xxx:4051`, `suku_basics:74HC4051`, SparkFun 74HC4052D, YAKB CD74HC4051M96; (b) 123 parts / 87 u of uncited families get no pin judged: bare 4051 / 4052 / 4053 / 4067 in KiCad's `4xxx` library, SN74LV405x, 74HC4851, HEF4053B, MC14053, 74LVC1G66, 74LVC1G3157. Together 559 pins on parts with a VIH row are no longer read as controls (this includes the 74LVC1G3157 commons that were wrongly read before). Fix: cite those families (ON Semi MC74HC4051A also names its selects A / B / C; not read) and read a cited family's selects from the symbol's own pin names.

**Harness check (`16113275`):** Tip validation_detectors.py:1077-1081 _SWITCH_CONTROL_PINS (CD405[123] A/B/C/INH/S1-S3; 74HCT?405[123]/4067 S0-S3/E; ADG/TMUX IN/IN1-4/EN/A0-A2) and _switch_control_pin :1115-1131. Gate tip recount (analog switch by names_analog_switch, family VIH row, control-like names A/B/C/INH/EN/E/S0-S3 that are not a channel common): (a) cited family with control names outside its set 32 parts / 24 u (74HC4051 on 74HC4051 / 4051 symbols, 74HC4053 on 4053, CD74HC4051, 74HC4052D, CD4053B); (b) uncited family 135 parts / 94 u (4051 x33, 4052 x16, SN74LVC1G3157 x20, 74LVC1G66 x12, SN74LV4051A x15, CD4067 x9, 74HC4851 x4, HEF4053B x2); 509 pins (without the 74LVC1G3157 commons). Same order as the filing's 35 / 27, 123 / 87, 559. '0 records today' not re-measured. No duplicate. Target v3.0.4.

### KH-1490: EMC, thermal, SPICE and BOM text still print a part with an empty Value as `<ref> ()` (`empty-value-labels-other-analyzers`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 20 `empty-value-labels-other-analyzers`); checked by the harness at `16113275`
**Target:** v3.0.4; continues from KH-1353, which closes at this gate; a separate fix group: ruling P5 kept these sites out of scope on purpose

EMC, thermal, SPICE and BOM text still prints a part with an empty Value as `<ref> ()`: those analyzers read the PCB footprint or the BOM Value, which carry no symbol name, so the schematic's `part_label` (Task 32) does not reach them. Measured on the step-7a chained set at `c93d3d94` (938 census u + 200 control; `E/probe-out-extra.txt`): EMC 66 strings / 13 u (SW-001 48, EE-002 16, SW-003 2; RICCIARDI-Adrien Cyclope `Power_Supply` "U1 () switching at 0.5 MHz"), thermal 14 / 1 u (TP-001, Seeed reCamera `B4_CAN` "MLCC C8 is 6.7mm from U4 ()"); SPICE and BOM text not measured. Fix: carry the schematic label into the PCB-side readers (cross-analysis input) or print the footprint name.

**Harness check (`16113275`):** Gate std trees: emc RICCIARDI-Adrien/Cyclope Hardware_Power_Supply.kicad_sch: 9 strings 'U1 () switching at 0.5 MHz has 117 harmonics ...', 'U1 () harmonics 60-176', base = tip; thermal Seeed-Studio/OSHW-reCamera-Series 'reCamera_Base_Board_B4_CAN_PCB_B4_v0.1_reCamera B101_B4_Gyro v0.1.kicad_sch': 7 strings 'MLCC C10 is 4.4mm from U4 () (Tj=87C)', base = tip. Continues from KH-1353 (closes; P5 scope); no other KH. Counts (66 / 13 u, 14 / 1 u) are on the product's chained set, not re-counted. Target v3.0.4.

### KH-1489: RS-002 and the open-jumper RS-001 (V3b) read a rail's feed: fuse / 0 Ω / ferrite / PNP / P-FET feeds, non-supply connectors and unfitted entries (`rs002-feed-shapes-left`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c (stretch)
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 19 `rs002-feed-shapes-left`); checked by the harness at `16113275`
**Target:** v3.0.4; continues from KH-1405, which closes at this gate

How RS-002 ("rail has no source unless a jumper is soldered", error) and V3b (Task 13, `cf0f7abf`, ruling R-S2: an open jumper beside a supply entry → RS-001 "close the jumper") read a rail's feed. (a) False RS-002 left, feeds V3b does not read: fuse / 0 Ω / ferrite / PNP / P-FET feeds, 3-pin selectors, sub-sheets read alone (survey S §S4). Reach: RS-002 corpus-wide 167 findings / 142 u at base → 100 / 80 u at the tip (`E/probe-out-extra.txt`; V3b moved 67 / 65 u), not classified further. (b) a part typed `connector` that is not a supply entry: OpenLogicEFI `Engine Simulation_8 Channel_RevD` `+5V` (potentiometers `POT1` / `POT6`, RS-002 was plausibly right, now RS-001), and williamhaarhoff foc8313 `ISO5V` (the isolated DC-DC module PS1 MIE1W0505BGLVH, whose `VOUT` sources the rail: the RS-002 before and the RS-001 now are both wrong) (`W3/oracle-scripts/S/runs/ab-final/hand-1405.txt` lines 24, 57); and the entry test reads no fit: Pakequis `VCC` and Mage `USB_5V` have a DNP connector as their only supply entry (ledger Task 13 concern 2). (c) The 6 true RS-002 that V3b reports as RS-001 (Govish `+3V3`, Pakequis `VCC`, ashton `+3.3V`, kamilix `VCC` ×2, SirNano `VCC`; 4 unclear: pipad, ewfuentes ×2, iorodeo), declared known false negatives (R-S2, user). Fix: count only a fitted, real supply entry for V3b, and read the feed parts in (a) as sources before RS-002 fires.

**Harness check (`16113275`):** Gate-wide RS-002: base 167 / 142 u -> tip 100 / 80 u (exactly the filing's numbers, so fix-wave B3 0798a02a moved none). Named, base -> tip: OpenLogicEFI 'Engine Simulation_8 Channel_RevD_Simulator.kicad_sch' +5V RS-002 error -> RS-001 warning; williamhaarhoff/foc8313 hw_foc8313.kicad_sch ISO5V RS-002 -> RS-001; Pakequis/Chaos_papagali hardware-basic VCC RS-002 -> RS-001; Mage-Control-Systems-Ltd/KiABOM test-project1.kicad_sch USB_5V RS-002 -> RS-001. Continues from KH-1405 (closes); no other open KH (KH-1300, KH-1207 FIXED). Target v3.0.4; R-S2's 6 declared false negatives as stated.

### KH-1488: the same pin-name sets live in separate copies (enable names, the CE tuple, two `_SUPPLY_NAMED_PIN` patterns) (`name-list-copies`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 18 `name-list-copies`); checked by the harness at `16113275`
**Target:** v3.0.4, code hygiene; final-TD Minor 4, final-LM M4

The same name sets live in separate copies: enable names in a third copy at `signal_detectors.py` ~:2052 (not `ACTIVE_LOW_ENABLE_NAMES`; `nEN` / `CE#` do not match there), the CE tuple literal at `system_analyses.py` ~:1987, and two module-private `_SUPPLY_NAMED_PIN` patterns with different spellings (`validation_detectors.py` ~:536 `VSUP` / `VPWR` vs `signal_detectors.py` ~:5920 `VM` / `PVIN`). No behaviour change measured.

**Harness check (`16113275`):** Tip: signal_detectors.py:2054-2055 enable names ('EN', 'ENABLE', 'ON', '~{SHDN}', 'SHDN', '~{EN}') or pn_base == 'EN' (pn_base strips only trailing digits / '_', so NEN, CE#, EN# miss); schematic/system_analyses.py:1987 CE tuple ('~{CE}', 'CE#', 'CE_N', '/CE', 'NCE') beside kicad_core/classify.py:40 ACTIVE_LOW_ENABLE_NAMES; validation_detectors.py:536 _SUPPLY_NAMED_PIN (= _SUPPLY_INPUT_PIN | _SUPPLY_PIN_NAME) vs signal_detectors.py:5924 (own pattern with VM / PVIN). Lines match (~:2052 -> :2054, ~:5920 -> :5924). Related open KH-1432 (regulator-role-pins-copies, v3.0.4) is a neighbouring copy (_REGULATOR_ROLE_PINS / the screen's VIN set at :2056), not these sets; KH-1376 / KH-1377 close. Target v3.0.4.

### KH-1487: after KH-1447, a P-FET with its source on a rail and its drain on a ground-named net still reads `drain_is_power` true through the second term (`tr-pfet-ground-drain-second-term`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 17 `tr-pfet-ground-drain-second-term`); checked by the harness at `16113275`
**Target:** v3.0.4; final-BTT Task 30 (b)

After KH-1447, a P-FET with its source on a rail and its drain on GND still reads `drain_is_power` true through the unchanged second term. Reach 0.

**Harness check (`16113275`):** Tip signal_detectors.py:4139-4140: drain_is_power = (is_power(drain) and not is_ground(drain)) or (is_pchannel and is_power(source) and not is_ground(source)); the second term ignores the drain, so a P-FET with source on a rail and drain on ground reads True. Gate tip walk (every TR-DET P-FET whose drain net is classed ground and whose source is a non-ground rail): 1 record, labtroll/KiCad-Simulations Q17_Q17ng.kicad_sch Q4 IRF9610 (source v-, drain vss, drain_is_power true at base and tip, through the second term). There vss is a regulated rail (Q12 emitter + D5 zener) that only reads as ground by name; C13 already calls it right. So 'Reach 0' holds for wrong records; suggest the KH add that the fix must keep labtroll Q17ng Q4 (a ground-named regulated rail) as power. Continues from KH-1447 (closes; C13 points here); no other KH. Target v3.0.4. Harness note: reach 1, and that record is right: labtroll Q17_Q17ng Q4 IRF9610 (source `v-`, drain `vss`) is the pass device of the amplifier's negative rail (`vss` also feeds Q12 / Q14 / D4 / D5); it reads power only through this second term (`is_ground('vss')` True, no `vss` supply rail), so a fix must keep it.

### KH-1485: BZ-DET sets `direct_gpio_drive` for a buzzer driven by an audio amplifier's output (`bzdet-amp-output-direct-gpio`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 15 `bzdet-amp-output-direct-gpio`); checked by the harness at `16113275`
**Target:** v3.0.4; final-LM M5

BZ-DET sets `direct_gpio_drive` for a buzzer driven by an audio amplifier's output: galopago iot-badge ×3 (SSM2211S `VoutB`) and mentalDetector Quansheng (LN4898), 4 of Task 18's 8 records. Info grade, no code consumer.

**Harness check (`16113275`):** galopago/iot-badge-legacy x3 (iot-badge, old_iot-badge-433, old_iot-badge-915) LS1 and mentalDetector Quansheng UV-K5 SP1: BZ-DET direct_gpio_drive absent (base) -> true (tip); iot-badge driver_ic U8 SSM2211S, the speaker net holds only LS1.2 and U8 VoutB. Continues from KH-1374 (closes with Task 18); no other KH. Target v3.0.4.

### KH-1484: `cross_domain_signals.needs_level_shifter` reads an open-drain net at the pull-up rail, while VM-001 reads the pull-up / pull-down Thevenin level (`xdom-open-drain-pull-level`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 14 `xdom-open-drain-pull-level`); checked by the harness at `16113275`
**Target:** v3.0.4; final-LM M1

VM-001 reads an open-drain level as the pull-up / pull-down Thevenin (`_pull_level`, Task 20); `cross_domain_signals.needs_level_shifter` still reads the pull-up rail only (`_pull_up_rails`, `schematic/net_analysis.py` ~:720): drewsum Stopwatch rev a `POS12_PGOOD` (TPS26600 `~{FLT}` via 13k to +12V, 5.11k to GND = 3.39 V into a 3.3 V input) and the other 4 drewsum nets: VM-001 gone (right), `needs_level_shifter` true. The 12d-2 CHANGELOG words "as VM-001 does" were dropped in `26560d7b`.

**Harness check (`16113275`):** drewsum x5 (Nixie_Clock rev_b Core POS24_PGOOD; Stopwatch hdw_rev_a / hdw_rev_b POS12_PGOOD; Thermal_Camera rev_a POS12_PGOOD; USB_Hub POS12_PGOOD): VM-001 error (base) -> none (tip); cross_domain_signals needs_level_shifter true at both. Tip schematic/net_analysis.py:720 reads _pull_up_rails; VM-001 uses _pull_level (validation_detectors.py:915). Continues from KH-1346 (closes); no other KH. Target v3.0.4.

### KH-1483: two CAN transceiver lists drift: `can_transceiver_kw` gained 14 stems, PR-003's `_CAN_IC_KEYWORDS` did not (`can-transceiver-two-lists`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 13 `can-transceiver-two-lists`); checked by the harness at `16113275`
**Target:** v3.0.4; final-BTT M2

Two CAN transceiver lists drift: `schematic/net_analysis.py` ~:1254 `can_transceiver_kw` gained Task 26's 14 stems; PR-003's `_CAN_IC_KEYWORDS` (`validation_detectors.py` ~:1403, keyword-based) did not. 38 tip units have a fitted new-stem transceiver with CANH / CANL pins that PR-003 does not recognise (10 get a PR-003 from another part). Also: 9 of the 14 stems' cites lack a page / table (final-BTT M4). Fix: one shared list.

**Harness check (`16113275`):** Tip schematic/net_analysis.py:1254-1262 (14 stems) vs validation_detectors.py:1418-1424 _CAN_IC_KEYWORDS (unchanged; PR-003 matches it at :1564 through match_ic_keywords). Gate tip: 272 u / 75 repos hold a fitted new-stem transceiver with CANH / CANL pins that _CAN_IC_KEYWORDS does not match (267 with it in bus_analysis.can); 10 of them get a PR-003 from another part (RobertPHeller RPi-RRCircuits 31 u, Gregification BeeMS@020894b 13, mjbots moteus 12, bluesatunsw owr-502 11, oresat solar 10; TCAN332DR 33 parts, MCP2542FDxMF 23, ISO1044BD 21, MCP2542FDT 20, TCAN1051HGV 18). The 'tja1' stem of _CAN_IC_KEYWORDS already matches TJA14xx: CogniPilot spinali_mcxn_t1_hub U12 / U13 TJA1462ATK get PR-003 'no termination' at base and tip, so 13 stems are missing, not 14 (final-BTT M2's example TJA1462 is wrong). Cites (tools/tests/test_bus_cs_can_i2c.py:767-776): 10 stems in 9 rows lack a page / table. No duplicate (KH-735 (2) closes). Target v3.0.4. **Correction:** PR-003's _CAN_IC_KEYWORDS (validation_detectors.py:1418 at the tip) did not gain them; its 'tja1' already covers TJA14xx, so 13 stems are missing. 272 tip units (75 repos) have a fitted new-stem transceiver with CANH / CANL pins that PR-003 does not recognise (267 with it in bus_analysis.can); 10 get a PR-003 from another part. Also: 10 of the 14 stems (9 cite rows) lack a page / table. Harness note (KH-735 (2) close check): MCP2557FD (embeddedalpha IMU_V100, 3 u) and ISOW1044 (amrelk framework-canfd, 1 u) are in neither list and still give CAN results with `nets []`.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** LIN transceivers TJA1021 / TJA1027 are read as CAN; same one-list change.

### KH-1482: a power-path P-FET returned to TR-DET gets the generic switch bench at a default 3.3 V (`spice-generic-bench-power-path-fet`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 12 `spice-generic-bench-power-path-fet`); checked by the harness at `16113275`
**Target:** v3.0.4

A power-path P-FET returned to TR-DET (Task 17) gets the generic switch bench at a default 3.3 V: +21 benches / 21 u (19 info, 2 skip: a pre-existing gate-on-GND voltage-source loop, as 74th Q3 at base) (L291, L300, L302).

**Harness check (`16113275`):** GenerateNU/MuscleRecovery-ECAD production_ecad_MuscleRecoveryV1_MusclePower.kicad_sch Q1 FDN340P: LD-DET (base) -> TR-DET (tip). One tip SPICE run (skills/spice/scripts/simulate_subcircuits.py --offline on the gate tip snap): transistor_circuit Q1 info 'FET turns on in the generic model; not compared against the part', deck 'VDD vdd 0 DC 3.3', generic PMOS Vth -1.5 V. The SPICE lane is not in the gate trees, so the +21 / 21 u count is not re-measured. No existing KH (searched generic bench / transistor_circuit / gate-on-GND). Target v3.0.4.

**Ruling 2026-12-22 (v3.0.4):** (R18) no real criterion gives info / skipped with a reason.

### KH-1481: the I2C voltage check reads each device's own supply rail; the pad's I/O supply (VDDIO, VLOGIC, a pad domain) should decide (`i2c-vcompat-io-domain-decides`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 11 `i2c-vcompat-io-domain-decides`); checked by the harness at `16113275`
**Target:** v3.0.4

B-R1 reads each device's own supply rail; the I2C pad's own I/O supply should decide (VDDIO / VLOGIC, a SoC pad domain like NVCC_I2C, VDD(PAD), a module's 3.3 V I/O; not a fit through VREF / EN / FB, nor pins named by voltage). 11 true mismatches / 10 u lost: ESP32-DevKitC, XIAO-ESP32-C3, OpenTMS (AD5693R VLOGIC on +3V3; a Teensy 4.1 on a 5 V pull-up), Cesium (2 × ICM-20948, VDDIO on +1V8, on a 3.3 V pull-up), PICUINO (PIC18F46Q24 VDDIO2, likely) and the rest of the Task 29 list (L316, L330). Against 711 false fails fixed.

**Harness check (`16113275`):** colin-skinner/Cesium 'Electronics_Stage 0_Flight Computer V1_Flight Computer V1.kicad_sch' SDA voltage_compatibility (pull-up +3V3, device_voltages [1.8, 3.3]) fail (base) -> pass (tip). Continues from KH-1352 (closes, ruling B-R1; C6 moves its known false negatives here); no other KH (KH-736 is VOL). Target v3.0.4.

### KH-1480: VM-001 counts a 3.3 V pin that is only an output (MISO, SO, `~DRDY`, an address output) as a reader of a 5 V net (`vm001-output-pin-counted-as-reader`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 10 `vm001-output-pin-counted-as-reader`); checked by the harness at `16113275`
**Target:** v3.0.4

VM-001 counts a 3.3 V pin that is only an output (MISO / SO / `~DRDY` / an address output) as a reader of a 5 V net: 6 false errors added with the module table: Oerdna ×2, agsb eepromgrammer `A18` ×2, djean032 `MISO`, ajm27pdx RC522 `MISO` (Task 22 review I2, L229).

**Harness check (`16113275`):** agsb/eepromgrammer kicad_eeprogrammer.kicad_sch and kicad_eeprogram.chips.kicad_sch: VM-001 'Net A18: 5.0V / 3.3V' error added (A18 = Arduino Nano D12 + 25LCxxx MISO typed tri_state, an output); djean032/MAX31855 autosave unit 'Net MISO' added (MAX31855 SO tri_state x5 + Arduino Micro D14); ajm27pdx/ece411-group10 CAD_CAD adds 5 errors. Tip validation_detectors.py:1290 readers = every endpoint not open-drain, an output included. The product's KH-1349 row declares these 6 known-false. No duplicate: KH-1080 (closes) is the mirror (an input counted as a driver); section A's passive-input-driver / typed-bidirectional-oe / module-io-level are other pins. Target v3.0.4. Harness note (VM-001 error census): Oerdna TEC2 `MOSI` sits on the Nano's A6 pin (analog input only), so nothing on that net can drive 5 V; that error is false too.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** new cases from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 3).
- AlexSniper/ATmega328_control_Board INTA / INTB: MCP23017 `tri_state` outputs at 3.3 V (10k to 3.3VDC) into ATmega PD2 / PD3.
- Insight-Wisconsin/FES_Hardware `__unnamed_56`: DS4432 OUT1 (a current DAC output) into the LM2586 FB pin. That FB pin is typed passive, so it is read as a 5 V driver (KH-1466).

**2026-12-20 addendum (product v3.0.4 fork survey (`F/kh-filings-forks.md`, user-approved 2026-12-20; `F/` = the product's `.superpowers/sdd/2026-12-20-v3.0.4-planning/forks/`), `F/report-C.md`; fork evidence, checked by the harness at `84dd153f`):**
- anyasabo/kicad-happy `bb69e91616` (June 2026) hit the same class: VM-001 counts an output pin as a reader.
- Repro at `84dd153f` (harness re-run on a copy of `repos/agsb/eepromgrammer/kicad/`, `eeprogram.chips.kicad_sch`; `results/v304_forks/kh1480_a18_vm001.json`): VM-001 error "Net A16 / A17 / A18: 5.0V / 3.3V domain crossing without level shifter". The tip still keeps every endpoint that is not open-drain as a reader (`validation_detectors.py:1290`).
- Don't port the fork's change: it skips the whole net, hiding a real overdrive into another 3.3 V input, and it misses `tri_state`.
- **Fix per pin:** an output-only endpoint, push-pull or tri-state, is never a reader. Crediting Anya Sabo is optional (the trailer is in `F/kh-filings-forks.md`).

### KH-1479: the pull-up readers in VM-001 and DO-DET ignore resistor networks (`pullup-reader-skips-resistor-networks`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 9 `pullup-reader-skips-resistor-networks`); checked by the harness at `16113275`
**Target:** v3.0.4

The pull-up readers in VM-001 and DO-DET ignore resistor networks: UzixLS rev.A `CLKCPU` (bussed 10k RN3 to +5V) gets a false under-drive warning (and 33 pre-existing errors sit on the same reader); Adafruit PCA9685's pack on SDA / SCL reads `has_pullup` False ×2 (L265, L317).

**Harness check (`16113275`):** UzixLS/zx-sizif-512 pcb_rev.A_sizif512.sch CLKCPU (U1 input, U7 ~CLK~ input, U10 IO bidirectional, RN3 10k resistor_network pin R5): VM-001 none at base -> 'Net CLKCPU: 5.0V / 3.3V domain crossing without level shifter' warning at the tip. No existing KH for resistor networks in the pull-up readers (searched resistor network / R_Pack / bussed / RN; KH-1318 FIXED is the LED scan). The Adafruit PCA9685 example was not located in the gate tree. Target v3.0.4.

### KH-1478: the SDA / SCL pairing takes the first SCL that shares a device with the SDA, so buses on one MCU cross (`i2c-sda-scl-first-shared-device`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 8 `i2c-sda-scl-first-shared-device`); checked by the harness at `16113275`
**Target:** v3.0.4

The pre-existing pairing takes the first SCL that shares a device with the SDA: of Task 28's 89 re-keyed entries, ≥ 25 pair with another bus's SCL on the same MCU, and 5 of its 24 new pairs cross buses (~30 info records, no issues on them) (Task 28 I-1, L254).

**Harness check (`16113275`):** Tip schematic/system_analyses.py:1193-1203: each SDA takes the first SCL entry sharing any device, then break. freudenthal/I2CTCA9548Multiplexer TCA9548AI2CMultiplexer.kicad_sch at the tip: 9 SDA nets (the mux channels and the upstream SDA) all paired with one SCL (/bb50843c-.../SCL). Pre-existing; no existing KH (searched first SCL / scl_net / pairing). Target v3.0.4.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** 1,169-1,302 mispaired SDA records in 653-748 units (two scans, different denominators).

### KH-1477: the I2C name-line reading loses true lines named by mux channel pins, Pico `I2C0_1`, `I2C_D` / `I2C_C`, `SDIN` and similar (`i2c-name-line-pin-gaps`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 7 `i2c-name-line-pin-gaps`); checked by the harness at `16113275`
**Target:** v3.0.4

The name-line reading (Task 28) loses 34 true I2C lines: RoboDojo TCA9548A mux channel pins `SD#` / `SC#` ×16, Pico GP8-11 `I2C0_1` ×8, `I2C_D` / `I2C_C`, `I2C_SDIO`, `I2C_SCA`, justraven `I2C_+` / `I2C_-` (ATmega PC4 / PC5), juliancoy `SDIN` (Zynq MIO13 = I2C1 SDA) (L244, L255).

**Harness check (`16113275`):** KabitaShahu/Circuit New_pi_pico_New_pi_pico.kicad_sch (bus_analysis.i2c 6 -> 2) and New_pi_pico.kicad_sch (4 -> 0): I2C0_1 / I2C0_2 / I2C1_1 / I2C1_2 (all read SCL at base) gone at the tip; juliancoy/zynqPCB SD_USB.sch I2C3v3_SDIN (SCL at base) gone. Base read every one as SCL (half wrongly), so the loss is the line's presence. Continues from KH-1351 (closes at this gate with Task 28 9f8fc325); no other KH (searched TCA9548 / I2C0_1 / SDIN). Target v3.0.4.

### KH-1476: PP-DET `power_mux` reads only `IN` / `VIN*`, so TPS2112A / TPS2113A `IN1` / `IN2` give empty `input_rails` (`power-mux-numbered-inputs`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 6 `power-mux-numbered-inputs`); checked by the harness at `16113275`
**Target:** v3.0.4

PP-DET `power_mux` reads only `IN` / `VIN*`; TPS2112A / TPS2113A name their inputs `IN1` / `IN2`, so the new records on Foalyy silver-kicad U6 and etrommer ultramote U2 ×2 have empty `input_rails` (Task 15, L213).

**Harness check (`16113275`):** Foalyy/silver-kicad silver.sch U6, etrommer/ultramote pcb_ultramote.kicad_sch U2 and pcb_power.kicad_sch U2: PP-DET power_mux new at the tip (none at base), input_rails [] (output LDO_IN / __unnamed_32 / __unnamed_0). Tip domain_detectors.py:3031-3043 takes inputs only from _POWER_IN_PINS (:2931 VIN, IN, V_IN, VINA, VINB, VIN1, VIN2, SUP, VS) or VIN*; IN1 / IN2 are not read. No duplicate (KH-1420 closes: RS-001 sourcing; KH-1313 FIXED). Target v3.0.4.

### KH-1475: the Ethernet detector does not recognise a 1000BASE-T1 jack, a plain RJ45 such as the RJCSE-5381-01, or a discrete transformer named only in its description (`eth-jack-not-recognised`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 5 `eth-jack-not-recognised`); checked by the harness at `16113275`
**Target:** v3.0.4

The Ethernet detector does not recognise a 1000BASE-T1 jack or the MagJack RJCSE-5381-01 (4 moved units of Task 27; the old "no magnetics" warning was false there too). With B-R3 (no advisory without a connector) a PHY whose MDI leaves on a plain header gets no advisory (E 0-5) (Task 27 review, L182).

**Harness check (`16113275`):** getpwnam/diseqc_cntrl x3 (hardware_kicad-project_diseqc_cntrl, _mcu, _w5500): ET-DET IC6 W5500 magnetics [] connectors [] at base and tip; impedance_advisory 'No magnetics' warning (base) -> omitted (tip). J8 RJCSE538101 (lib diseqc_cntrl:RJCSE-5381-01, description 'Modular Connectors / Ethernet Connectors RJ45;8 contacts;sh RA TH;SMT w/LEDs') is a plain RJ45, not a MagJack; the board's magnetics are a discrete T1 H1102NL ('PULSE ELECTRONICS - H1102NL - TRANSFORMER, 1:1, 1PORT, 100BASE-TX'), wired J8 pins 1/2/3/6 -> T1 16/14/11/9, T1 TD+-/RD+- -> W5500. Neither is found: domain_detectors.py:560-563 (magnetics keywords) and :582-584 (connector keywords) read value + lib_id only; 'RJ45' and 'PULSE' sit in the description. ben5049 MSPE-J2L0-x00 (1000BASE-T1) moves on 4 units (cm-carrier-hardware cm5-carrier-v1 pcie-to-1000base-t1, cm5-carrier-v2 1000base-t1-phy, jabr-cm5-carrier jabr-control-v1 pcie-to-1000base-t1, jabr-control-v2 1000base-t1-phy): advisory warning -> omitted. So 7 moved units, not 4 (the review counted one ben5049 unit). No duplicate: KH-545 (FIXED) is integrated-magnetics jacks, KH-1355 (closes) the no-connector status. Target v3.0.4, no RULINGS conflict (B-R3 cost E 0-5 as stated). **Correction:** The Ethernet detector recognises neither a 1000BASE-T1 connector (ben5049 MSPE-J2L0, 4 moved units) nor the plain RJ45 jack Amphenol RJCSE-5381-01 (getpwnam diseqc_cntrl x3; no integrated magnetics, 'RJ45' only in its description), nor that design's discrete Pulse H1102NL transformer T1 ('PULSE' only in its description): the magnetics and connector keywords (domain_detectors.py:560-563, :582-584) read value + lib_id only, so magnetics [] and connectors []. 7 moved units (advisory warning -> omitted under B-R3); the old 'No magnetics' warning was false on getpwnam (T1 is wired between W5500 and J8) and does not apply to 1000BASE-T1 (no transformer). With B-R3 a PHY whose MDI leaves on a plain header gets no advisory (E 0-5).

### KH-1474: the CAN stem `tja11` reads TJA1103 Ethernet PHYs as CAN transceivers (`can-stem-tja11-ethernet-phy`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 4 `can-stem-tja11-ethernet-phy`); checked by the harness at `16113275`
**Target:** v3.0.4

The CAN stem `tja11` reads TJA1103 Ethernet PHYs as CAN transceivers (pre-existing; Task 26 concern 3, L147).

**Harness check (`16113275`):** Tip schematic/net_analysis.py:1255 has 'tja11' in can_transceiver_kw (base :1225 too: pre-existing). CogniPilot spinali_mcxn_t1_hub kicad_ethernet_phy.kicad_sch: U15 TJA1103AHN gives the bus_analysis.can placeholder {net CAN, transceiver U15} at base and tip; the root unit's placeholder is replaced by the TJA1462 pairs at the tip (right). Gate tip: 4 units hold a TJA110x (CogniPilot x2 TJA1103AHN, faoziaziz FMU_tampantech x2 TJA1100HNZ), 1 read as CAN today. PR-003's 'tja1' (validation_detectors.py:1418-1424) would match a TJA110x too (no PR-003 fires on these units). No existing KH (searched TJA110 / tja11 / BASE-T1). Overlaps can-transceiver-two-lists (B13): one shared list should guard tja110x. Target v3.0.4, no RULINGS conflict.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** LIN transceivers TJA1021 / TJA1027 are read as CAN; same one-list change.

### KH-1473: `has_nofit_value` misses `N/F`, `N.C.`, `N/P`, underscore-joined words, `n.f.`, `DNE` and a mark after the first word (`nofit-value-spelling-gaps`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` B item 1 `nofit-value-spelling-gaps`); checked by the harness at `16113275`
**Target:** v3.0.4

`has_nofit_value` (D3-R2's word list) misses `N/F` ×48, `N.C.` ×44, `N/P` ×11, underscore-joined words ×33 (all really unfitted; the `DNP_10k` guard protects nothing in the corpus), `n.f.`, `DNE`, a mark after the first word (`(NF)` / `(NC)`). Base behaviour kept (no signal added); widening is a re-rule of D3-R2 for the user (Task 4 review M3, L81).

**Harness check (`16113275`):** Code at tip 16113275: detector_helpers.py:416-438 has_nofit_value splits the Value on [\s/,;()\-] and takes a two-letter mark only as the first word, '_' not a separator: 'N/F' -> N, F; 'N.C.' / 'n.f.' / 'N.P.' stay one word; 'N/P' -> N, P; 'DNE' is in no list; 'R_0402_DNP' is one word. All read fitted. Gate tip, all 42,104 schematic units, parts with dnp false, on_board true, has_nofit_value false: N/F 220 parts / 21 u, all ohdsp (DSP-ADAU1452 96, CoreOne-xCORE200-Original 70, DAC-ADAU1966 20, ADC-PCM4202 16, ADC-PCM4202-SE 16, AmpOne 2); N.C. / n.c. 26 / 13 u (114 such parts in all, the other 88 already carry the dnp attribute, mostly eez-open); N.P. 11 / 7 u (kicad cb-* caps) + N/P 4 / 2 u (Board-Folk PC-Engine; 18 more are off-board); n.f. 11 / 3 u (git4dcc RTB_*); DNE 2 / 1 u (Jan2121 bewaesserung-Sensor); N/C 1; underscore-joined DNP-class words 30 / 13 u (R_0402_DNP x12, R_DNP_0402 x6, DNI_C_0603 x4, R_DNP_0603 x2, DNI_R_0603 x2, DNP_RF_SHUNT x2, Conn_02x03_Male_DNI, ISP_Header_NoPop) = the filing's ~33. A mark after the first word: 129 / 47 u, but it holds normally-closed contacts too (relay 'PNC113BDA (NC)' x17). The filing's N/F x48 and N.C. x44 do not reproduce corpus-wide (the filing states no scope; likely a survey-census subset). Duplicate check: KH-1411 (nofit-value-words) is the parent and closes at this gate; no other KH (searched NOFIT / N/F / DNE / (NF) / has_nofit_value). Target v3.0.4 needs the user's re-rule of D3-R2 (as the filing says); no RULINGS conflict. **Correction:** Counts (harness gate tip, all units, parts that read fitted): N/F 220 / 21 u (all ohdsp), N.C. 26 / 13 u (114 in all; 88 already carry the dnp attribute), N.P. 11 / 7 u and N/P 4 / 2 u, n.f. 11 / 3 u, DNE 2 / 1 u, underscore-joined DNP-class words 30 / 13 u. A mark after the first word ('(NF)' / '(NC)') also names normally-closed relay / switch contacts (PNC113BDA (NC) x17), so the NC-contact exception must apply there too. Continues from KH-1411 (closes at this gate). Harness note (KH-483 close check): the reverse error exists too: phodina openwrt-one's last `U?` ("N~{C}XT25F16BDFIGT") reads unfitted only because the overbar markup turns its Value into "NC XT25F16…".

### KH-1472: `CAN_H` / `CAN_L` at the chip and `CAN_HIGH` / `CAN_LOW` past a common-mode choke judge the connector pair alone (`can-choke-named-pair`)

**Severity:** LOW
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 21 `can-choke-named-pair`); checked by the harness at `16113275`
**Target:** 3.1

`CAN_H` / `CAN_L` at the chip and `CAN_HIGH` / `CAN_LOW` past a common-mode choke judge the connector pair alone. Reach 0 (survey B §8).

**Harness check (`16113275`):** Synthetic only, reach 0 (survey B §8: after KH-1383, a choke-split named bus CAN_H / CAN_L at the chip and CAN_HIGH / CAN_LOW at the connector judges the connector pair alone: 1 terminated result + 1 'No CAN termination' vs base's 3). Not re-run. Tip code: net_analysis.py:1309-1353 term_by_net per pair, can_bus_pairs :1384. Nothing like KH-1386(a)'s _reached credit exists for named pairs. No duplicate: KH-1386 (FIXED, unnamed bus), KH-1383 (closing), KH-735 (open, other CAN residue). Target 3.1 matches §4.

### KH-1471: rails named only by an unannotated (`#PWR?`) or missing-library power symbol are missing from `nets`, so LR-001 does not see them (`pwr-unannotated-rail-reader`)

**Severity:** LOW
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 19 `pwr-unannotated-rail-reader`); checked by the harness at `16113275`
**Target:** 3.1

Rails named only by an unannotated (`#PWR?`) or missing-library power symbol are missing from `nets`, so LR-001 does not see them: 64 records / 9 u removed, ~2-4 true (premise corrected: most of the 64 are false; includes the missing-library phantom-path note, R-L3).

**Harness check (`16113275`):** The reader gap is real at the tip. curtisseizert/Nanovoltmeter nV-Meter_rev_b_PS.sch: net '+5V' holds no power-symbol pin (only D8 / D7 / D11 / D14 / D10 / C44 / C39 / C15), base and tip. LR-001 10 -> 0 there; the survey says 7 / 1 u lost. The review reads them as false (D8 has R51 22k in series, a missing-library phantom; the 3 pairs are strings fed through 5k). The count is misattributed. '64 records / 9 u removed, ~2-4 true' is ruling R-L2's class: name-only rails with no power symbol at all, whose rails reach the sheet only as labels (survey L 'rail by name only 64 / 9 u'; review: the true pair is SBC). A #PWR? reader fix would not restore those. The SBC pair is already in lr001-path-not-shown-losses. R-L3's own numbers: 7 records / 1 u lost, all false; 263 of 754 LR units have a power-symbol rail absent from known_power_rails. **Correction:** Replace '64 records / 9 u removed, ~2-4 true' with the R-L3 numbers: 'LR-001 lost 7 / 1 u (curtisseizert nV-Meter_rev_b_PS; 10 records at the gate), all false per the review. The reader gap: 263 of 754 LR units have a power-symbol rail missing from known_power_rails'. Leave the name-only-rail count (64 / 9 u, R-L2) in lr001-path-not-shown-losses. Keep the ruled note: N1 and a missing-library guard must land before a reader fix.

### KH-1470: the true LR-001 errors the "string across a shown rail" rule loses (`lr001-path-not-shown-losses`)

**Severity:** LOW
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 18 `lr001-path-not-shown-losses`); checked by the harness at `16113275`
**Target:** 3.1

The 23 true LR-001 errors / 9 u that the "string across a shown rail" rule loses (10 strict / 4 u + 13 slide-switch badge LEDs / 5 u; R-L1 / R-L4 list in survey L and the Task 16 report).

**Harness check (`16113275`):** Gate units.jsonl, LR-001 disappeared base -> tip: uxabix/UVExpose UV_Expose 6 (LED1/2/4/7/8/9); SBC-Collaboration piezo_amp_box_back_panel 2 and piezo_amp_box 2 (D1 / D2); odobot ESP32 MOTOR KIT PRINT 1; MakersAsylumIndia M19O2 wiring 1. Badges: AlpenglowIndustries HappyRainCloud Blinky.kicad_sch 3 + Blinky.sch 3, angelisidro FIT-Basic 2 + Badge Balam 3, josefadamcik squid sepiapcb2 3. The SBC pair is lost on 2 gate units, so strict = 12 / 5 u if both SBC sheets count (the filing's 10 / 4 u counts one). Gate total LR-001 removed: 5,037 / 746 u. KH-1356 and KH-740 close at this gate; no other open LR-001 KH. Target 3.1 matches RULINGS §2 L.

### KH-1468: modules missing from the module table are read at their supply pin (ILI9341 TFT, ESP32-DevKitC, NodeMCU, Pro Micro) (`module-io-level`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 15 `module-io-level`); checked by the harness at `16113275`
**Target:** v3.0.4, from R-M1

Modules not in the module table are read at their supply pin: the ILI9341 TFT module (gitbabel Teensy_Grovebox ×7 false errors), ESP32-DevKitC / NodeMCU and Pro Micro boards (OxeBots ×3 under-drive warnings missed; edrumulus). Addendum (controller "Declared limit" 2): a Nano with only its `3V3` pin wired reads 3.3 V (a pre-existing error no variant moves); leaving `power_out` out of the table's own-rail check is unmeasured.

**Harness check (`16113275`):** The Teensy_Grovebox repo in the corpus is jerry20091103/Teensy_Grovebox (repos.md:1916). No gitbabel owner exists in repos/ or in the gate. Teensy_Grovebox_Hardware_Teensy_Grovebox.kicad_sch VM-001: base 9 (different nets) -> tip 7 errors on __unnamed_121..127. Each is U1 'ILI9431_32_TFT' (T_CLK/SCK, T_CS, T_DIN/SDI, T_DO/SDO, T_IRQ, CS, DC, all typed bidirectional) against U3 Teensy4.1, 5.0V / 3.3V: x7 true. OxeBots x3 missed and edrumulus not checked. No duplicate: KH-1349 (module table) closes at this gate, and this filing continues past it. **Correction:** 'gitbabel Teensy_Grovebox x7' -> 'jerry20091103 Teensy_Grovebox x7 (the TFT's Value is spelled ILI9431_32_TFT)'.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (`module-io-level`, open): + rosalyntg ultrasound `pcb_ultrasound_ultrasound.kicad_sch` U4 AXAU15 (Alinx AU15 SOM, only power pins VCCIN on +12V ×8) read as a 12 V driver once KH-1129 joins its nets: 16 VM-001 errors (U7 / U8 ADC34J22 1.8 V ×6 each, U11 SI5338 ×2, U17 MCP4017 ×2), declared known-false (R-SN2). RULINGS named KH-1349, which is closed.
  Harness check (`a7ede805`): Gate rosalyntg/ultrasound pcb_ultrasound_ultrasound.kicad_sch VM-001 22 -> 38 errors: +16, 0 removed: SCL / SDA (U4-U11), RAMP.SCL / RAMP.SDA (U4-U17) '12.0V / 3.3V'; /adc/{MISO,MOSI,SCLK,SYNC.N,SYNC.P,~{CS}} (U4-U8) and /adc#2/... (U4-U7) '12.0V / 1.8V'. Only VM-001 error add in the corpus (walk; apuder TRS-IO x4 are 10 E->E text changes). Cause holds: U4 AXAU15 power pins at base and tip = GND x68 + VCCIN x8 on +12V, nothing else; at base its bank pins sat on split nets (ADC0.MISO, ADC1.MISO), at tip they join /adc/MISO (U8.16 + U4 1x57) and SCL (U11.12 + U4 3x43). KH-1349 is in FIXED.md (2026-12-11), so KH-1468 is the right home.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** new cases from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 3: 5 V modules with 3.3 V UARTs).
- nrwiersma/sentinel `UART_RX`: LD2450 TX into ESP32-C3 U0RXD.
  - The symbol's 3V3 `power_out` pin is on an unconnected net, so it is dropped at `skills/kicad/scripts/validation_detectors.py:579`.
  - The HLK-LD2450 manual V1.00 §5.1 p10 says: "The module power supply voltage is 5V … The module IO output level is 3.3 V."
- gunaltay-havacilik/valkyrie-v3-pcb `ESP_RXD1` / `LORA_AUX`: E22-400T33S TXD / AUX into ESP32-S3.
  - The EBYTE E22-400T33S spec v1.0 §2.2 p5 gives a 3.3 V communication level, and warns that 5 V levels risk damage. p7 calls for a level shifter with a 5 V MCU.
- Insight-Wisconsin/FES_Hardware ESP32-DevKitC: read at 5 V from EXT_5V while its 3V3 pin sits on an unnamed net.

### KH-1467: an output-enable pin typed bidirectional is read as a driver (VM-001) (`typed-bidirectional-oe`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 14 `typed-bidirectional-oe`); checked by the harness at `16113275`
**Target:** v3.0.4, from R-M1

An output-enable pin typed bidirectional is read as a driver: Jack-p-hammer 2.009-Green-Team ×2 false VM-001 errors.

**Harness check (`16113275`):** Jack-p-hammer/2.009-Green-Team 'M6_CPR Machine Single-Pager' VM-001 0 -> 3 errors at the tip. Two of them are SPI_CS2 and SPI_CS3, where IC1 'SPI Tri-State Buffer' 1OE / 2OE are typed bidirectional beside Teensy4.1 pins and U9 / U10 CS inputs. The third (SDO) is a different net (1Y / 2Y + MCP2517FD SDO). That is x2, as stated. No duplicate found.

### KH-1466: an input typed passive or unspecified by its symbol (ADS1256, DAC8814, AD5626) is read as a driver of the net (`passive-input-driver`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 13 `passive-input-driver`); checked by the harness at `16113275`
**Target:** v3.0.4, from R-M1

An input typed passive by its symbol (ADS1256, DAC8814, AD5626) is read as a driver of the module's net: 8 false VM-001 errors (K-Eckert15 ADS1256 ×4, annegautham DAC8814 ×3, BlueJayRacing AD5626 ×1; annegautham `CS_DAC` is true and stays) (L217).

**Harness check (`16113275`):** VM-001 base -> tip: K-Eckert15/RockSAT LMP_Circuit 0 -> 4 errors (CS, MISO, MOSI, SCLK, 5.0V / 3.3V); annegautham IEEE_TechnicalProgram_2026 KiCAD_Example_PCB_2_Mainboard +4 (CS_DAC, LDAC_DAC, MOSI_DAC, SCK_ADC = 3 false + CS_DAC, which has R39 10k); BlueJayRacing 23xt_kicad 05-shock dyno +1 (!LDAC). That is 8 false, as stated. Pin types: DAC8814 ~{CS} / ~{LDAC} / SDI / CLK passive, AD5626 LDAC* passive, but ADS1256 CS / DOUT pins are typed 'unspecified', not passive (RULINGS M1 says 'passive / unspecified-typed'). No duplicate: KH-1347 (cross-domain pass), KH-1401 (display modules typed passive) and KH-735 (SPI passive CS) are other mechanisms. **Correction:** 'An input typed passive by its symbol' -> 'an input typed passive or unspecified by its symbol (DAC8814 and AD5626 passive, ADS1256 unspecified)'.

**2026-12-18 addendum (GitHub #76, `kh-filings-triage.md` C):** size at the tip: 612 VM-001 errors take their top level from a passive (350) or unspecified (262) pin, of 850 / 214 u with no typed driver at the top level. The generated all-passive symbol of GitHub #76 ("also seen") is this KH; KH-1525 (`vm001-sink-array-com-level`) is its sink-array case.

### KH-1465: addressable LEDs named `XL-…2812B` or `IN-PI55*` are not recognised (`led-addressable-name-gaps`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 12 `led-addressable-name-gaps`); checked by the harness at `16113275`
**Target:** v3.0.4

Addressable LEDs named `XL-…2812B`, `IN-PI55*` (IN-PI55TAT, XL-1010RGBC-2812B) are not recognised: 250 records / 17 u at base (RULINGS §4; survey L census artefact 11 / 5 u in the LR-001 set).

**Harness check (`16113275`):** Base count true: on the 36 units holding XL-xxxx-2812B / IN-PI55 parts that detector_helpers.py:708 is_addressable_led rejects (621 parts: XL-0807RGBC-2812B-S 286, Inolux_IN-PI554FCH 207, XL-1010RGBC-2812B-S 90, IN-PI55TATPRPGPB 16, ...), base has exactly 250 LR-001 records on 17 u. At the tip those LR-001 records are 0 (the multi-terminal rule, R-L4, removed all 250). _ADDRESSABLE_LED_WORDS (detector_helpers.py:703-704) still lacks the names (probe: 'XL-1010RGBC-2812B' / 'IN-PI55TATPRPGPB' -> False). The other readers at the tip are LA-AUD (domain_detectors.py:5046, which already skips multi-pin LEDs) and the power budget (system_analyses.py:1811-1815, which has a numbered multi-pin fallback). Tip reach is unmeasured and may be 0. No duplicate: KH-1203 (FIXED) added the word list; this is its residue. **Correction:** Add the tip state: '250 LR-001 / 17 u at base; 0 at the tip (removed by the multi-terminal rule). The names are still unrecognised by is_addressable_led (detector_helpers.py:703-708). Remaining readers: LA-AUD skip (domain_detectors.py:5046) and power budget (system_analyses.py:1811-1815); tip reach unmeasured'. Optionally name KH-1203 as the closed KH it continues from.

### KH-1464: OA-DET does not read a feedback leg with a 0 Ω part in parallel as a short (`oadet-zero-ohm-feedback-short`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 11 `oadet-zero-ohm-feedback-short`); checked by the harness at `16113275`
**Target:** v3.0.4; replaces `opamp-summing-node-first-input-resistor`

AnalogDragon Taiko ×2: 10 inverting stages with one 3.3K input and a 100K feedback shorted by a 0R (R19 ‖ 0R). Base gain −30.303 (wrong), tip −0.5 (wrong; Tasks 4 / 5 changed which input resistor is read), true ≈ −60.6; the 10 SPICE opamp records go info → pass (added false passes). Fix: a feedback leg with a 0 Ω part in parallel is a short. Reach 10 / 2 u.

**Harness check (`16113275`):** AnalogDragon/Taiko-Input HW_taiko-io_frontend + HW_taiko-io_new_io, OA-DET inverting: base 8 stages per unit all -30.303 (16 / 2 u); tip 5 per unit -0.5 (R11/R19, R13/R21, R47/R55, R49/R57, R51/R59 = 10 / 2 u) and 3 per unit still -30.303 (R5/R17, R8/R23, R41/R53 = 6 / 2 u). All 8 stages per unit have the same shape (frontend nets): 3.3K input (R6) -> inverting node __unnamed_39; 200K R11 (parallel NC R12, unfitted) to __unnamed_5; 100K R19 parallel 0R R20 to the output. U1A is the same with R5 / R9 200K (parallel NC R10) / R17 100K parallel 0R R18. True gain = -200K / 3.3K = -60.6 for all 16. So the 6 that read -30.303 at the tip are wrong too (base = tip), by the same mechanism. The 10 moved stages read the 200K as the input resistor. The SPICE 'info -> pass' claim was not checked (std gate only). **Correction:** Reach 10 / 2 u -> 16 / 2 u: 10 moved (-30.303 -> -0.5) plus 6 unchanged at -30.303, all wrong. Shape: '3.3K input; feedback = 200K (with an unfitted NC in parallel) in series with 100K shorted by a 0R; true gain -200K/3.3K = -60.6'. The current text says 'one 3.3K input and a 100K feedback shorted by a 0R', which leaves out the 200K leg that sets the true gain.

### KH-1463: a jumper's state is read from its symbol; the footprint can disagree (`jumper-symbol-vs-footprint-state`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 10 `jumper-symbol-vs-footprint-state`); checked by the harness at `16113275`
**Target:** v3.0.4, needs a policy

A jumper's state is read from its symbol; the footprint can disagree: a `0R` on an R_0402 footprint under a `SolderJumper_2_Open` symbol (review-S-rs002 `[3]`, `[64]`), and a Bridged symbol on an Open footprint (alexander-armitage AURA-Hardware JP101; cormoran PMW3610-breakout JP1) (`W3/reviews/review-S-rs002.md`).

**Harness check (`16113275`):** Tip components: alexander-armitage/AURA-Hardware MCU_AURA_MCU_AURA + MCU_AURA_Power JP101 lib Jumper:SolderJumper_2_Bridged on footprint Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm. cormoran/PMW3610-breakout v3 JP1 Jumper:Jumper_2_Bridged on ..._Open_RoundedPad (v2 uses the Bridged2Bar footprint, consistent). CIRCUITSTATE/Mitayi-Pico-D1 and vishnumaiea/KiExport Mitayi-Pico-RP2040 JP1 Jumper:SolderJumper_2_Open, value 0R, footprint R_0402. AREF: base RS-002 error 'no source unless user solders a jumper (+3V3 via JP1)' -> tip RS-001 warning 'AREF has no declared source', still false. No duplicate in ISSUES / FIXED (KH-1300 / KH-1405 are the RS-002 rule, not the jumper-state reader).

### KH-1462: `DIFF_SDATA±` is read as SDA: the SDA word matches inside `SDATA` (`i2c-sdata-substring`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 9 `i2c-sdata-substring`); checked by the harness at `16113275`
**Target:** v3.0.4

`DIFF_SDATA±` (gildobjanschi LVDS, 2 u) is read as SDA: the SDA word matches inside `SDATA` (base behaviour).

**Harness check (`16113275`):** gildobjanschi/ECP5_BGA381_FT2232HQ_FIFO_EXT kicad_ECP5.kicad_sch and kicad_Extension.kicad_sch: design_analysis.bus_analysis.i2c lists DIFF_SDATA+ and DIFF_SDATA- at base and tip (2 u, base behaviour). Cause at the tip: schematic/net_analysis.py:797 and :805-806 use a plain substring test ('SDA' in nu). No duplicate: KH-1351 (the I2C word, closing), KH-976 / KH-878 (FIXED) and KH-1234 (a net named GND read as SDA, open) are other spellings.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** BLUEPILL UART1_TX / RX are read as SCL / SDA (the SDA substring test).

### KH-1461: PU-001 asks for a pull-up on a lone open-drain pin (no other pin on the net, no no-connect flag) (`pu001-lone-pin`)

**Severity:** MEDIUM (7,640 of 18,123 PU-001 records / 3,698 u at base sit on lone-pin nets)
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 4 `pu001-lone-pin`); checked by the harness at `16113275`
**Target:** v3.0.4

PU-001 trusts a lone open-drain pin (no other pin on the net, no no-connect flag) and asks for a pull-up. At `$BEFORE` 7,626 of 18,084 PU-001 records (3,690 u) sit on lone-pin nets (survey TG, `census/pu001-lone-before.json`). This wave exposes 2 more (esden mcHF U10 MCP9801 `Alert`, known-false). Fix needs a policy: an unused open-drain output needs no pull-up.

**Harness check (`16113275`):** Corpus walk (PU-001 whose net has exactly one pin and no no_connect): base 02768499 = 18,123 PU-001, of them 7,640 lone / 3,698 u (filing at $BEFORE: 18,084 / 7,626 / 3,690 u; my test is slightly looser); tip 17,670 / 7,535 / 3,650 u. The 2 exposures reproduce: esden/mcHF-kicad v0.6.3_rf_rf_lo and v0.6.3_rf_rf_main PU-001 0 -> 1 'U10 pin Alert (__unnamed_6 / __unnamed_79) missing pull-up'; net __unnamed_6 holds only U10.3 Alert (output), no_connect false. No duplicate in ISSUES / FIXED (KH-556, KH-1314, KH-1378, KH-1413 are other PU-001 mechanisms).

### KH-1460: charge-pump pins typed `power_in` (VCP, CP1 / CP2, CPH / CPL, VHS, VGD) raise PP-001 "no DC path" errors (`charge-pump-pins-typed-power-in`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 3 `charge-pump-pins-typed-power-in`); checked by the harness at `16113275`
**Target:** v3.0.4

Charge-pump pins typed `power_in` raise PP-001 "no DC path" errors. Census errors at base: VCP 71, CP1 / CP2 21, CPH / CPL 17, VHS 14, VGD 12 (DRV88xx, A4910, TMC5160 `CPI` / `CPO` / `VCP`, DRV8302; survey S §3). Kept right as a separate class by Task 11 (not bootstrap pins). Fix: a cited charge-pump pin set beside the bootstrap set.

**Harness check (`16113275`):** Corpus walk of PP-001 errors by pin name (pins field 'Ux.n (NAME)'): base = tip exactly, VCP 71, CP1 21, CP2 21, CPH 17, CPL 17, VHS 14, VGD 12 (filing: VCP 71, CP1 / CP2 21, CPH / CPL 17, VHS 14, VGD 12). The tip also has CPI 3 / CPO 2 (TMC5160, e.g. eranknafo2001 stepper-motor-controller U5.32 CPI 'no DC path') and bare CP 10 / CN 9. No duplicate: KH-1446 (bootstrap names, closing) and KH-1363 / KH-1362 (FIXED, bootstrap) are a different pin class. No open KH names charge-pump pins.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 4).
- bluerobotics/ping-dev-kit U1601 DRV8426RGER gets three PP-001 errors, each "IC power pin … has no DC path to a power rail": CPH (23), CPL (22) and VCP (24).
- The wiring follows TI SLOSE55C Table 5-1 (C1605 22 nF CPH–CPL, C1604 220 nF VCP–VM).
- `skills/kicad/scripts/signal_detectors.py:6033` skips only bootstrap pins (`:6216`); the error is raised at `:6290`.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** the product's `pp001-internal-rails` filing names `VHS` again; already here.

### KH-1459: readers that still read an unfitted part (DNP, off-board or a Value word) after Wave 12d-3 moved the rest to `is_fitted` (`dnp-readers-left`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c (stretch)
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 2 `dnp-readers-left`); checked by the harness at `16113275`
**Target:** v3.0.4

Readers that still read an unfitted part (DNP, off-board, or a Value word), after Tasks 4-9 moved the rest to `is_fitted` (ruling D3-R11). One KH, one fix group:
- PP-001 `_flag_beside_feed`: a fit test alone adds +13 PP-001 errors, 11 false (OLIMEX ESP32-EVB U6 VDD ×8 behind a 3-pin selector typed `other` with R48 `NA`; ESP32-P4 U1 pin `NC(VDD_HP_1)` ×3); it needs the selector-jumper shape first (survey D §2);
- RS-001 `power_out` / `mux_refs` / `_divider_tap`: Dodokamel2005 EPS- `bac-hardware_sbc_cm5-carrier-board_ecad_*` DNP U503 TPS2116 still passes its inputs on (RS-001 lists base = tip, `E/probe-out-D.txt`);
- the rail-voltage map; DO-DET §4 / 5 / 7; the EMC PCB footprint `dnp`; BOM vocabulary parity;
- LA-AUD audits unfitted LEDs (44 at the prototype; 58 by the final TD review; unchanged from base);
- `_far_nets` lacks `_bootstrap_capacitor`'s fit test (final-TD Minor 1); with an unfitted bootstrap cap, D's fit test puts PP-001 / RS-001 on a gate driver's HB pin while S exempts BOOT / PH (final-S Minor 2: synthetic, reach 0; do not add a fit test to S's exemption);
- an unfitted VBUS cap / ESD part still passes `vbus_decoupling` / `vbus_esd_protection` (final-TD Minor 3; moving the credits adds true UC warnings, needs a census);
- `_pull_up_rails` / `_pull_up_voltage` (`validation_detectors.py` ~:910, ~:948) count an unfitted pull-up: a DNP 10k to +5V hides a 3.3 V → 74HC04 under-drive (final-LM M2; ledger L173);
- the LED-audit under-10 Ω sense exception counts an unfitted IC (`domain_detectors.py` ~:5118; final-LM M3);
- the USB-C shared-CC guard counts an unfitted IC and the protector walk can pick an unfitted controller (`system_analyses.py` ~:2618, ~:2922; reach 0, every changed `pd_controller` is fitted);
- the I2C voltage check reads unfitted devices and an unfitted first pull-up (`system_analyses.py` ~:1249-1266; final-BTT M3);
- the power tree reads `always_on` while power sequencing reads `floating` when only unfitted drivers sit on EN (Task 9 review; not worse than base);
Not in this KH: KiCad 10 / 11 rule-area and variant DNP flags must land in `dnp` or feed `is_fitted`; that is Wave 12h's reading work (survey D).
KH-1412 closes with these moved here.

**Harness check (`16113275`):** Code sites at the tip (16113275) have no fit test, as claimed: validation_detectors.py:948-962 _pull_up_rails (and _pull_up_voltage :910); domain_detectors.py:5116-5117 the under-10-ohm sense guard counts any IC; LA-AUD loop domain_detectors.py:5036-5047 skips no unfitted LED; system_analyses.py:2618-2637 _cc_controller_behind_protector and :2922-2925 shared_cc count any IC; I2C voltage check system_analyses.py:1248-1272 takes sda_pullups[0] and every device with no fit test (filing ~:1249-1266); signal_detectors.py:5460-5463 mux_refs and :5426 power_out with no fit test. OLIMEX ESP32-EVB R48 = 'NA/R0603' on all 11 revisions, and U6 has no PP-001 at the tip (consistent with the counterfactual). Two problems. (1) The Dodokamel unit name is wrong. In the bac-hardware_sbc_cm5-carrier-board_ecad_* units U503 is an ASEK-32.768KHZ oscillator and the TPS2116 is U1 / U501, both fitted. The DNP U503 TPS2116 sits in Dodokamel2005/EPS- bac-hardware_mcu_micromod-main-board_dual-function-single-bacbus_ecad_power-mux.kicad_sch and ..._bac-mcu-micromod-main-board-dual-function-single-bacbus-v1.kicad_sch (RS-001 12 and 13 warnings, base = tip). The product's own E/probe-out-D.txt:50-53 shows the same. (2) The 'EMC PCB footprint dnp' sub-item (survey D: emc_rules.py :320, :573, :3265) is the open KH-1068: emc_rules.py:316-321 _connector_refs reads only fp['dnp'] and never the schematic side. KH-1065 (ES-001 / ES-002 evaluate a DNP protection device) is a sibling EMC reader. The 'checked against ISSUES.md, no open KH covers these' line missed both. **Correction:** RS-001 sub-item: replace 'Dodokamel2005 EPS- bac-hardware_sbc_cm5-carrier-board_ecad_*' with 'Dodokamel2005 EPS- bac-hardware_mcu_micromod-main-board_dual-function-single-bacbus_ecad_{power-mux, bac-mcu-micromod-main-board-dual-function-single-bacbus-v1}.kicad_sch'. EMC sub-item: say it is KH-1068's mechanism (emc_rules.py:316-321 _connector_refs reads only the footprint dnp, plus :573 / :3265). Put it in KH-1068 (or cross-reference it) so it is not tracked twice. Name KH-1065 as the related EMC DNP reader. Harness note: the EMC footprint-DNP sub-item is open KH-1068 (KH-1065 is its sibling).

### KH-1458: a charger's `~{CE}` / `CE#` is read as the enable of its output, but it gates charging only (`charger-ce-does-not-gate-output`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-11, product v3.0.3 Wave 12d-3 handoff (`kh-filings-wave12d-3.md` A item 1 `charger-ce-does-not-gate-output`); checked by the harness at `16113275`
**Target:** v3.0.4

A charger's `~{CE}` / `CE#` disables charging only; its OUT / SYS output stays powered (TI pin tables), so a power tree that reads `~{CE}` as the regulator's enable models the wrong thing. Evidence: KH-1306 (c), ruling D3-R10: 4 dependencies / 3 parts read `always_on` at base and tip, all right in effect: dhruv1859 CARVanta Sentinel v2 ×2 U1 BQ24075 `~{CE}` (VSYS_FILTERED), 1vers1on ht_better U38 BQ25798 (`+5V`), Illuminux U1 `~{EN}` (`+12V`; TPS560430 EN is active-high, the symbol's overbar is wrong) (`E/probe-out-D.txt`). Fixing KH-1306 (c) as written turns 4 / 4 wrong. Fix: model a charger's CE as a charge enable, not an output enable. Reach: 4 today.

**Harness check (`16113275`):** The 4 named dependencies reproduce at base and tip (G/{baseline,candidate}/schematic power_sequencing.dependencies): dhruv1859/CARVanta Sentinel_v2 _CARVanta_Sentinel_v2 + _Power U1 BQ24075 ~{CE} on VSYS_FILTERED always_on; 1vers1on/ht ht_better U38 BQ25798 ~{CE} on +5V always_on; Illuminux Schrankbeleuchtung U1 ~{EN} on +12V always_on. The mechanism (a charger's CE read as the enable of its output rail) is far wider than 4. Corpus walk, dependencies whose en_pin is CE / ~{CE} / CE# / CE_N on a charger (Battery_Management lib or BQ24/BQ25, MCP738xx, SY69xx...): base 135 -> tip 149 on 147 u (always_on 97 -> 105, controlled 32 -> 38, floating 5 -> 5, tied_to_ground 1 -> 1). The 44 controlled / floating / tied_to_ground ones say a GPIO or a float gates the charger's output, which is wrong because OUT / SYS stays powered. Examples: MAS500_Drone_Arena pcb_drone_bms U8 BQ25792 ~{CE} on ~{CH_CE} controlled; MCP73871 CE floating (esp32-sensorboard, OpenAirStation x2); classroom-exo BQ25886 CE on Earth tied_to_ground. Illuminux U1 is a TPS560430 buck, not a charger, so a charger-CE fix never reaches it. No duplicate: KH-1306 keeps only (e) open (3.1); KH-1435 closes at this gate. The v3.0.4 target matches D3-R10 (v3.0.4 / 3.1). **Correction:** Reach: replace 'Reach: 4 today' with: 149 charger CE dependencies on 147 u at the tip read CE as the output enable. 105 are always_on (right in effect). 38 controlled, 5 floating and 1 tied_to_ground are wrong in effect: OUT / SYS stays powered. The 4 named are the always_on cases that a fix of KH-1306 (c) would flip. Move Illuminux U1 (TPS560430, an active-high EN drawn with an overbar) out of the charger evidence. It is a symbol-polarity case and the reason KH-1306 (c) is not fixed, not a charger. (The 74TH-G070 CH217K `EN#` note moved to KH-1288 on 2026-12-11.)

### KH-1451: DC-003 is suppressed when the decap's center falls in the bounding box of a pour on any of its nets, so a board-wide pour hides every DC-003 (`dc003-per-net-pour`)

**Severity:** LOW
**Placement:** 3.1 (ruling R2)
**Discovered:** 2026-12-08, GitHub #72, deferred in the product's public reply; filed by the harness from the product's 12d-2 acceptance (§7)
**Target:** v3.0.4
**Symptom:** `_cap_in_same_net_pour` (`skills/emc/scripts/emc_rules.py:862`) returns true when the cap's center lies inside the `filled_bbox` (else `outline_bbox`) of a same-layer zone on any one of the cap's nets. A board-wide ground pour therefore covers every decoupling cap, and DC-003 ("no via") never fires on that layer.
**Fix direction:** judge per net: a decap needs a via on each of its nets unless that net's own pour covers it. `tests/contract/test_kh341_dc003_suppression.py` changes with it; the product names the new expectation when it lands.
**Harness check (`02768499`):** code read at `emc_rules.py:862-890`: loop over the cap's nets, bounding-box containment, `return True` on the first hit.

**2026-12-18 addendum (PR #74 reviewed, `kh-filings-triage.md` C; review `G/reports/pr74.md`; target stays v3.0.4):** the PR's rule applies to the tip with `git apply` (3-line offset; `G/runs/pr74/rule.diff`). Direct call on all 21,167 PCB outputs (3,024 reach the check): DC-003 14,173 → 33,280 findings, 1,004 → 2,356 boards (20,485 added, 1,378 removed). Of 629 sampled added findings read against the board files, 13.7 % are clearly true; 45 % of all added name a net with no zone on any layer; 32 % of the sample are caps wired to the IC pin by a short track; 15.7 % have a via or plated-hole pad within 3 mm of track; 13.5 % have the pad in its own net's real fill; 1,396 added are through-hole caps. Removed findings are right (8 of 9 read). Port plan (product's, with the contributor credited): pad-level facts from the PCB analyzer per cap and net (pad in own fill, pad to nearest same-net via or plated hole, net has a zone on another layer); a via is asked only of a net with a plane to reach; plated holes count; vias with net 0 count for any net; the "~N nH" figure is capped or dropped (added findings reach 275 mm, "~193 nH"). Ruling 2026-12-18: a cap wired to the IC pin by a short track with the plane via further away is not a DC-003 finding (info at most). If these do not fit v3.0.4, the whole change is held. Order: after KH-1450's `ref_prefix()`, one census for both. The layer gate is KH-1537 (`dc003-layer-gate-declared-count`). Harness side when it lands: `tests/contract/test_kh341_dc003_suppression.py::test_same_layer_same_net_pour_suppresses` is the only one of the four cases that fails on the PR's rule; new expectation: GND pour only + supply via far → 1 finding; both nets poured → 0; GND pour + tagged supply via near → 0 (`G/runs/pr74/kh341_replay.py`).

### KH-1450: PCB decoupling placement and DC-002 take only `U` / `IC` + digit and `C` + digit references, so a `U_MCU_1` / `C_EMMC_1` board loses the check silently (`pcb-decap-ref-prefix`)

**Severity:** LOW-MEDIUM (a check is silently lost)
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-12-08, GitHub #72 / PR #73 (Ace2932), deferred in the product's public reply; filed by the harness from the product's 12d-2 acceptance (§7)
**Target:** v3.0.4
**Symptom:** `skills/kicad/scripts/pcb/assembly.py:132` / `:158` select ICs with `^(U|IC)\d` and `:135` caps with `^C\d`, so a board whose references read `U_MCU_1` or `C_EMMC_1` gets an empty `decoupling_placement` and no diagnostic. DC-002 (`skills/emc/scripts/emc_rules.py:786`) reads ICs the same way.
**Fix direction:** one shared `ref_prefix()` (PR #73's hunk) for both readers, with a corpus census of the references it newly admits.
**Harness check (`02768499`):** code read: `assembly.py:132` / `:158` `re.match(r'^(U|IC)\d', ...)`, `:135` `re.match(r'^C\d', ...)`; `emc_rules.py:786` `re.match(r'^(U|IC)\d', ref)`; no `ref_prefix` helper in `skills/` at the tip.

**2026-12-18 addendum (PR #74 review, `kh-filings-triage.md` C; target stays v3.0.4):** order with KH-1451: port `ref_prefix()` first, then the per-net rule, one census for both (it widens `decoupling_placement`, so more caps reach DC-003).

### KH-1449: A single-supply buffer whose input is driven from a rail above its VCC is not read as a level shifter (`level-shifter-input-above-vcc`)

**Severity:** LOW
**Discovered:** 2026-12-08, the KH-547 keep moved to 3.1 by ruling C3-P2 (`fixes-wave12d-2.md` Task 20 row, `kh-filings-wave12d-2.md` C14); filed by the harness so it keeps an open entry when KH-547 closes
**Target:** 3.1
**Symptom:** thomasshanks copico-board `copico.kicad_sch` LS-DET lists U5 only; U4 / U6, driven from a rail above their VCC, stay missing (base = tip). Wave 12d keeps a single-supply `sn74lvc` as a shifter only when an input is pulled above VCC + 0.3 V.
**Harness check (`02768499`):** max9: tip codec table drops 'max9' (domain_detectors.py:6345 keeps 'max98'), _MAX97_AMP at :4544. Corpus-wide AU-DET on MAX9xxx: audio_codec 98 -> 43, audio_amplifier 70 -> 77 (55 moved = 48 removed + 7 retyped amp: max97220 x3, MAX97220C x2, MAX9717x x2; = product's figures). TF-001 optocoupler type gate (domain_detectors.py:6047): probe OK1 typed optocoupler on the controller's FB net not found -> found; U5 Isolator:PC817 found at both; a plain U6 'X' not found at both; corpus TF-001 70 / 62 u at both (reach 0). Overlaps fixed before 12d by 116d1014: test_family_precedence.py passes at the tip (with the opto and oscillator keyword tests: 41 passed). LVC single-supply fixed in 12d. 'Driven from a rail above VCC' keep -> 3.1 by ruling C3-P2: thomasshanks copico-board copico.kicad_sch LS-DET = [U5] at base and tip (U4/U6 still missing, as declared).

**2026-12-11 addendum (moved from KH-1469, closed as not reproduced):** the Wave 12d-3 under-drive check leaves out the nets of single-supply `SN74LVC` / `SN74AVC` buffers (a declared limit: running it there widens the rule past its measured reach). Reach unmeasured.

**2026-12-18 addendum:** the single-supply SN74LVC / SN74AVC under-drive note above moves to KH-1538 (`vm001-sn74lvc-exempt-underdrive`, v3.0.4), which now has a repro and a heuristic corpus reach (3 parts / 2 units). This KH keeps its own subject (a buffer driven from above its VCC read as a level shifter, 3.1).

### KH-1448: Output pins that no pin-name rule separates from real sources still source their rail in RS-001 (`rs001-output-strap-residue`)

**Severity:** LOW
**Discovered:** 2026-12-08, the KH-1301 residue (ruling SK-P5: "its residue → 3.1"; `kh-filings-wave12d-2.md` C15); filed by the harness so the residue keeps an open entry when KH-1301 closes
**Target:** 3.1
**Symptom:** MCP2551 Vref ×7 (RobertPHeller RPi-RRCircuits legacy units), DS90C385A `PLL_VCC` / `LVDS_VCC` (2 u), unused gate outputs tied to a rail ×2, opto / SSR terminals ×2 (survey SK §SK-9; about 13 records once EECLK is fixed; RULINGS SK-P5 says ~9, the fixes file ~19). A REF rule would also drop INA125 `VREF_5` / `VREF_10` and Arduino `IOREF`; a supply-token rule drops SIM808 `SIM_VDD` ×17 and LAN7431 `VDD25_REG_OUT`. Survey SK §SK-9 read axp209 `LDO3IN` ×2 and Teensy GND ×2 (the harness's 12d correction) as not false.
**Harness check (`02768499`):** Ruling SK-P5 (RULINGS-12d-2.md §SK). Fixed parts still fixed at the tip: Kris-Sekula/mgh80 KiCad_v1.1 / v1.2 RS-002 0, jotego/jtcores cores_kiwi_sch_insectx_cpu RS-002 0, Churrosoft uEFI-v6.x hw_v1_connector / hw_v1_hw_v1 RS-002 0 (base = tip). 12d-2 part: _strap_output_pin (signal_detectors.py:4434) also takes a token ending in CLK: probe 'EECLK' False -> True; CapnKernel/openkayo hub.kicad_sch RS-001 '+5V' -> '+3V3' + '+5V' ('+3V3 has no declared source' added; EECLK no longer sources +3V3). Residue real: RobertPHeller/RPi-RRCircuits units have no RS-001 move base -> tip (MCP2551 Vref still sources). Residue goes to 3.1 with the folded rs001-output-strap-residue.

### KH-1444: `_divider_tap` (`signal_detectors.py` ~:5425, Task 11) takes a resistor whose two pins share the net as "≥ 1 kΩ to a rail" (its far end is the net itself) (`divider-tap-self-looped-resistor`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 61 `divider-tap-self-looped-resistor` (close A/B, `reconcile-wave12d-2.md` "Two hand-checked moves"; controller ruling 2026-12-08)); checked by the harness at `02768499`

 - Severity: LOW (right outcome, wrong reason; 4 records).
 - Symptom: `_divider_tap` (`signal_detectors.py` ~:5425, Task 11) takes a resistor whose two pins share the net as "≥ 1 kΩ to a rail" (its far end is the net itself). OLIMEX ESP32-PoE legacy `.sch` ×4 (Rev E BackupFiles, Rev M, Rev M1, ISO Rev D BackupFiles): the legacy parse puts both pins of R39 (10 k) on `+3.3V` (the KiCad twin `Rev_M.kicad_sch` has R39 `+3.3V` → `GPIO15`); with R29 to GND the net reads as a bias tap and RS-001 "`+3.3V` has no declared source" is removed. The removal is right only because the base warning was itself a legacy-parse artefact (the twin's U7 TPS62A02 sources `+3.3V`). These are the only self-looped cases among lane S's 213 RS-001 removals. `sk-rail-divider-tap` restated −194 (−190 + these 4).
 - Fix direction: skip a resistor whose two pins are on the same net.
 - Wave: v3.0.4 (was 12d-3; fixed together with the legacy reader: alone it brings back 4 false RS-001 on the OLIMEX ESP32-PoE legacy units).
**Count:** A 25 + B 36 = **61 new open KHs** (the harness may fold the notes 54-59 into fewer).

**Harness check (`02768499`):** Gate units.jsonl: RS-001 '+3.3V has no declared source' disappears on OLIMEX/ESP32-POE HARDWARE_ESP32-PoE-hardware-revision-E_BackupFiles_ESP32-PoE_Rev_E.sch, -revision-M_ESP32-PoE_Rev_M.sch, -revision-M1_ESP32-PoE_Rev_M1.sch and OLIMEX/ESP32-POE-ISO HARDWARE_ESP32-PoE-ISO-Rev.D_BackupFiles_ESP32-PoE-ISO_Rev_D.sch. Tip snaps: legacy R39 pins 1 and 2 both on +3.3V; the KiCad twins Rev_M.kicad_sch / Rev_M1.kicad_sch have R39 +3.3V -> GPIO15\HS2_CMD. Code signal_detectors.py:5425-5452 _divider_tap: with n1 == n2 == net_name, far = the net itself, a power net, so to_rail = True. Tip walk over every RS-001 disappearance in the gate (262 records / 231 u, all lanes): a resistor with both pins on the removed rail occurs only on these 4 (R39), so 'the only self-looped cases' holds wave-wide. No existing KH.

**2026-12-11 addendum (Wave 12d-3, untouched):** the code moved: the tap test is now `_divider_tap_net` (`signal_detectors.py` ~:4470) at `16113275`; the self-looped resistor shape is unchanged.
  Harness check (`16113275`): No fix in 1974fa1d..16113275, but the code moved: the nested _divider_tap (base signal_detectors.py:5425) is now module-level _divider_tap_net (tip :4470, commit 79277308) and gained the _lower_named_voltage / _sense_node exception (18f18319). The self-loop shape is unchanged (n1 == n2 == net_name -> far = the net, a power net -> to_rail). OLIMEX ESP32-PoE / -ISO legacy x4 RS-001 '+3.3V' absent at base and tip.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: wave 13c (product, 12e plan).

### KH-1443: (a) a VR / RV part whose only evidence is a "Trimmer capacitor" or "IC DGTL POT" description reads resistor (`classify-notes-lane-p`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 59 `classify-notes-lane-p` (Task 1 / 3 / 4 deferred minors; final-P triage "KH note")); checked by the harness at `02768499`

 - Severity: LOW (reach 0 each).
 - Symptom: (a) a VR / RV part whose only evidence is a "Trimmer capacitor" or "IC DGTL POT" description reads resistor; (b) `breakout` in a footprint library name would demote a real Espressif module to `other` (0 parts); (c) the value-text fallback reads an N × 1 token like `a2x1` on a connector symbol as single (was other; only `connector_layout` reads it); (d) the rescue-name strip exists twice (`classify._symbol_name`, `detector_helpers.symbol_name`); they agree where they overlap and differ on purpose (Task 20 reads the `-<library>` suffix as category text).
 - Wave: 3.1.

**Harness check (`02768499`):** Probes a9d1168 -> 02768499: (a) classify_component VR1 desc 'Trimmer capacitor 5-30pF' other -> resistor, VR1 'IC DGTL POT 10KOHM' (X9C103) other -> resistor, RV1 'Trimmer capacitor' varistor -> resistor (_POT_DESCRIPTION classify.py:142 matches 'trimmer' / 'pot'); (b) M401 'WROOM32' on myLib:ESP32-WROOM-32: footprint RF_Module:... other -> ic, footprint 'MyBreakouts:...' other -> other (_DEV_BOARD :159-160 'breakout' tested with the footprint at :560); (c) classify_connector('Connector:Conn', 'a2x1', 2) (False,'other') -> (False,'single'); (d) detector_helpers.symbol_name('proj-rescue:R-Device') = 'R-Device' vs classify._symbol_name -> 'r' (the two strips differ on the -<library> suffix, as stated). Reach 0 for each not re-measured. No existing KH.

### KH-1442: the full-prefix capacitor-symbol rule makes 312 non-capacitor parts on `Capacitor_*` footprint libraries capacitors for the EMC caller (which passes … (`latent-emc-capacitor-footprint`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 58 `latent-emc-capacitor-footprint` (U4, Task 1 concern 3)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: the full-prefix capacitor-symbol rule makes 312 non-capacitor parts on `Capacitor_*` footprint libraries capacitors for the EMC caller (which passes footprint libraries to the classifier); EMC delta 0 on all 63 units. Latent path: D / TH / RT designators on capacitor footprints.
 - Wave: 3.1.

**Harness check (`02768499`):** Probe classify_component(ref, '<Capacitor_* footprint id>', value, footprint=...) a9d1168 -> 02768499: D1 on Capacitor_SMD:C_0805 diode -> capacitor; TH1 / RT1 thermistor -> capacitor; RN1 resistor_network -> capacitor; R1 resistor both (classify.py:346-351, _symbol_designator 'C' from the c_0805 symbol part). EMC caller emc_rules.py:563-575 passes fp['library'] (the full footprint id) as lib_id. Tip walk of all 21,222 gate PCB snaps: footprints on Capacitor_* libraries whose full prefix is a resistor / network / thermistor / diode prefix other than R and that now classify capacitor: 153 / 53 PCB units (D 98, CR 30, TH 21, RT 4); i.e. 123 non-capacitors (D/TH/RT) + 30 CR, vs the product's 312 non-capacitors (D 287) + 31 real caps on 63 units (task-1-report concern 3, a different census base). EMC: no GP-001 moves among the gate's moved EMC units (TH-001, SW-001/003, EE-002, ML-001, ES-001 only; 9,533 EMC units done at the time of the check). Latent, reach 0 output. **Correction:** Reach (tip, gate PCB tree): 153 footprints / 53 PCB units classify capacitor through this rule (D 98, CR 30, TH 21, RT 4), not 312 / 63; the 312 (D 287) figure was not reproduced on the gate's 21,222 PCB units. EMC delta 0 holds on the gate so far (no GP-001 move).

### KH-1441: `tsr` is read on the value / symbol name while `traco` also reads the lib_id (a TSR with "tsr" only in its lib_id would count) (`traco-isolation-families`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 56 `traco-isolation-families` (Task 20 deferred minor; fix-wave re-review out-of-scope note)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: `tsr` is read on the value / symbol name while `traco` also reads the lib_id (a TSR with "tsr" only in its lib_id would count); other non-isolated TRACO lines (TSD, TCL, TOS point-of-load) count as isolation-barrier evidence (`domain_detectors.py:338` exempts only `tsr`; TOS not censused).
 - Wave: 3.1 (was 12d-3; no wrong record in the corpus).

**Harness check (`02768499`):** Tip code domain_detectors.py:296 _TRACO_NON_ISOLATED = (?<![a-z])tsr; :331-339: 'tsr' is tested on part = value + symbol name, 'traco' on val = value + whole lib_id (rescue nickname dropped), so a TSR whose only 'tsr' is in the lib nickname still counts, and every other TRACO line counts as isolation evidence. Product evidence: TOS (non-isolated POL) comes from final-fixwave-rereview N2 via a DigiKey search summary, no datasheet read; TSD / TCL come from task-20-rereview-1 as 'e.g.' with no citation. From memory (not datasheet-checked) TCL is a DIN-rail AC/DC line, i.e. isolated. Reach 0 (reviewer census; not re-measured). Residue of KH-1369 (closing in 12d-2: TSR exempted, TMUX dropped). **Correction:** Name only cited non-isolated families: TOS (point-of-load; cite a TRACO TOS datasheet before relying on it). Drop TSD / TCL until cited (TCL is believed to be a DIN-rail AC/DC, isolated, line). Note it as the residue of KH-1369.

### KH-1440: the underscore-decimal suffix rule reads non-regulator names (`10KOHM-1_10W-1%` 1.1 V, `TP-1_5mm` 1.5 V, `MIC2004-0_5YM5` 0.5 V) (`suffix-reads-non-regulators`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 55 `suffix-reads-non-regulators` (Task 7 deferred minor; the "load-switch suffix reach")); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: the underscore-decimal suffix rule reads non-regulator names (`10KOHM-1_10W-1%` 1.1 V, `TP-1_5mm` 1.5 V, `MIC2004-0_5YM5` 0.5 V); only `detect_power_regulators`, two keyword-gated callers and `fixed_vout_is_explicit` read it, and the regulator screen has no load-switch exclusion, so an IC with a VOUT pin (a load switch) could reach it (Droid-MAX ffp IC3 MIC2004 has no PR-DET at base or tip). Also `R_16A_30mA` / `J_40A_30mA` read 3.0 V from `30mA` (wrong before and after, unconsumed).
 - Wave: 3.1.

**Harness check (`02768499`):** Probe lookup_regulator_vref a9d1168 -> 02768499: '10KOHM-1_10W-1%' None -> 1.1 fixed_suffix; 'TP-1_5mm' None -> 1.5; 'MIC2004-0_5YM5' None -> 0.5 (fixed_vout_is_explicit False -> True for all three); 'R_16A_30mA' 1.6 -> 3.0, 'J_40A_30mA' 4.0 -> 3.0 (wrong both sides). Readers at tip: signal_detectors.py:2469 / :2508 (detect_power_regulators), :2513 fixed_vout_is_explicit, domain_detectors.py:3269 (VREF keyword gate) and :3558 (supervisor keyword gate), plus validation_detectors.py:1869 (regulator feedback-divider min-load check, tests == 'fixed_suffix'), which the item omits. The regulator screen DOES exclude load switches: signal_detectors.py:2155-2167 (power_mux / load_switch / ideal_diode library words, a part table, is_load_switch_part, names_load_switch); is_load_switch_part('MIC2004-0_5YM5') = True, which is why Droid-MAX/ffp hardware_ffp.sch IC3 (VIN / EN / VOUT / GND) has only PP-DET, no PR-DET, at base and tip. No existing KH. **Correction:** Replace 'the regulator screen has no load-switch exclusion, so an IC with a VOUT pin (a load switch) could reach it' with: the regulator screen excludes load switches only by library words, a part table and description (signal_detectors.py:2155-2167; MIC2004 is caught there, so Droid-MAX ffp IC3 has no PR-DET), so a load switch outside that table with a VOUT pin and a suffix-shaped value could still reach it. Add validation_detectors.py:1869 (feedback-divider min-load check) to the readers.

### KH-1438: a project symbol whose pin names contradict the part's datasheet pinout is read by its names (`symbol-pinout-vs-datasheet`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 53 `symbol-pinout-vs-datasheet` (U10, Task 5)); checked by the harness at `02768499`

 - Severity: LOW (info).
 - Symptom: a project symbol whose pin names contradict the part's datasheet pinout is read by its names: Danakil-Industries x399_Burn_In v0_0_6LC and v0_0_7LC (Power sheet and root), U2 `78L15` on SOIC-8 with pin 1 `Vin` / pin 8 `Vout` (TI SLVS010X Fig 5-1: pin 1 OUTPUT, pin 8 INPUT): the right 15 V Vout is recorded on the input net `+18` (`rail_voltages["+18"] = 15.0`, DO-DET info ×4).
 - Wave: 3.1.

**Harness check (`02768499`):** Gate: Danakil-Industries/x399_Burn_In 'PCBs_x399 Burn In v0_0_6LC_Power', '..._x399 Burn In v0_0_6LC', and the two v0_0_7LC twins: U2 78L15 on ICs:SOIC-8 with pin 1 'Vin' on +15, pin 8 'Vout' on +18, pins 2/3/6/7 Gnd. PR-DET input_rail +15 / output_rail +18 at both; estimated_vout None -> 15.0; rail_voltages['+18'] absent -> 15.0; DO-DET 'Regulator U2 estimated Vout=15.0V' 0 -> 1 on each of the 4 units. The pin numbering matches the TI uA78L SO-8 package (pin 1 OUTPUT, pin 8 INPUT, as cited), so the project symbol swaps the names. No existing KH.

### KH-1437: AD-DET `output_voltage` has no sign (`ad-det-reference-sign`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 52 `ad-det-reference-sign` (U10, Task 5)); checked by the harness at `02768499`

 - Severity: LOW (info field).
 - Symptom: AD-DET `output_voltage` has no sign: 25 LM4040 readings wired as negative references (`AREF_-10` …) read +10; the parent read LM4040DBZ-2.5 as +2.5 however wired; only the ADC `vref_source` link reads it (2 changed, both positive 2.5 V).
 - Wave: 3.1.

**Harness check (`02768499`):** Tip walk of AD-DET voltage_reference records with LM4040 values: 206 / 173 u. Wired as a negative reference (anode pin on output_net, cathode on GND): 30 records / 30 u; 25 of them carry a positive output_voltage (+10.0 x23: mort13 mutable_eurorack AREF_-10 x14, wntrblm VREF_-10 / VREF-10 x3, hallmar Fjol x4, davidstalnaker x2; adeboni VREF-5V +5.0; mort13 stages AREF_-2.5 +2.5) = the claimed 25 exactly; the other 5 read None (mort13 grids/branches/ripples 'LM4040 5.0V' on REF_-5, edges x2 'LM4040 10V'). 0 records have a negative output_voltage. The vref_source consumer claim (2 changed, both +2.5) was not re-checked. No existing KH.

### KH-1436: OKI-78SR switching modules are typed LDO (3 OKI parts, base), so thermal applies LDO dissipation (`switching-module-typed-ldo`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 51 `switching-module-typed-ldo` (U10, Task 5)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: OKI-78SR switching modules are typed LDO (3 OKI parts, base), so thermal applies LDO dissipation: menelaos TS-001 info Tj 130 °C (the module is ~89 % efficient), newly reached by Task 5's OKI-78SR decode.
 - Wave: v3.0.4 (was 12d-3; one module-topology task, KH-1430 + KH-1436).

**Harness check (`02768499`):** Gate PR-DET: acastles91/menelaos menelaos_menelaos-v1.sch U18 OKI-78SR-5v (ariadne-rescue symbol) topology LDO at base and tip, Vout 7.8 -> 5.0. Thermal (gate thermal tree has no acastles91 unit yet; single-unit analyze_thermal on the gate snaps): base TS-003 info 'Tj 88C'; tip TS-001 info 'U18 (OKI-78SR-5v) estimated Tj 130C exceeds abs max 125C' + TS-004 info 0.70 W. Probe: match_known_switching / is_r78_module False for OKI-78SR-5v and OKI-78SR-5/1.5-W36H-C, so signal_detectors.py:2372-2386 sets LDO when the symbol carries no switching keyword (stock Converter_DCDC:OKI-78SR symbols escape through their description: 26 other OKI PR-DET records read switching). Tip walk: OKI-78SR parts typed LDO = 4 / 4 u, all LDO at base too: menelaos-v1 U18, mikelawrence RPi-HAT-RGBW-LED-Controller U3 (murata-ml:OKI-78SR-5), ChipCE juice-plus-pcb car-bluetooth U3 (value OKI-78SR-5/1.5-W36H-C on dk L7805CV), computergeek1507 KiCad_Designs ESP32_Shift_Test U4 (OKI-78SR-5 on Regulator_Linear:LM7805_TO220, Vout 5.0 at both). Related KH-1304 (closing; the Vout read). **Correction:** 4 OKI-78SR parts are typed LDO at base and tip, not 3: menelaos-v1 U18, mikelawrence RPi-HAT U3, ChipCE car-bluetooth U3, and computergeek1507 KiCad_Designs ESP32_Shift_Test U4 (OKI-78SR-5 on an LM7805_TO220 symbol). Cause: OKI-78SR is in neither match_known_switching nor the R-78 rule, so a symbol without a switching keyword falls to LDO (signal_detectors.py:2385-2386).

### KH-1434: the negative-supply dash rule needs a `V` suffix or two digits (`V-5` no longer inverting), and the supply-word P-notation matches inside other words (`neg-supply-dash-and-supply-word`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 49 `neg-supply-dash-and-supply-word` (Task 8 / 8b; user ruling 2026-12-08: accept + note)); checked by the harness at `02768499`

 - Severity: LOW (latent; 0 in corpus).
 - Symptom:
   - `_NEG_SUPPLY_DASH` (`signal_detectors.py:1880`) now needs a `V` suffix or ≥ 2 digits after the dash, so `V-5`, `VEE-5`, `VSS-5`, `V-3.3`, `V-12.5` no longer mark a regulator output inverting (`V-5V`, `V-12V`, `VEE-12`, `VSS-15` still do). 15 names / 6 u lose the match (channel names V-1..V-3, V-1.1..V-3.3, GND_V-1..3, the intended drops); 0 regulator outputs named so.
   - The supply-word P-notation test (`netnames.py` `_SUPPLY_WORD`, the user-adopted variant) matches a word inside another word: `PREVIOUS_2P0` → 2.0 (through `VIO`), `USB_VBUS_2P0` → 2.0 (both 2.0 at base too). 0 such names in the 247,981-name census.
   - `DDR_1P5`, `SW_1P2`, `FPGA_1P0` read None (no supply word).
 - Fix direction: whole-token supply words; the dash rule keyed on a negative-supply part, not the name alone.
 - Wave: 3.1.

**Harness check (`02768499`):** Probes a9d1168 -> 02768499. _NEG_SUPPLY_DASH (signal_detectors.py:1880 at tip; base :1860 '-\d'): V-5, VEE-5, VSS-5, V-3.3, V-12.5, V-1, VSS-1, AVSS-0, V-1.1, GND_V-1 True -> False; V-5V, V-12V, VEE-12, VSS-15 True -> True. Tip walk over all net names and labels: names that lose the match = 15 leaves (V-1..V-3, V-1.1..V-3.3, GND_V-1..3) / 6 u (Electrooptical cap-multiplier-tile, SBC-Collaboration led_driver_box), 0 of them a PR-DET output_rail: matches '15 names / 6 u, 0 regulator outputs'. parse_voltage_from_net_name: PREVIOUS_2P0 2.0 -> 2.0, USB_VBUS_2P0 2.0 -> 2.0, DVDD_1P2 1.2 -> 1.2, DDR_1P5 1.5 -> None, SW_1P2 1.2 -> None, FPGA_1P0 1.0 -> None, V-5 / VEE-5 None both, V-12V +12.0 both. _SUPPLY_WORD at netnames.py:86, used at :97. Tip corpus census: 0 net names whose P-notation reading passes only through _SUPPLY_WORD (so 0 'inside a word' names, as claimed). But 9 names / 6 u read a P-notation voltage at base and None at tip, 3 of them real rails: AR_1P2, AR_1P0_RF1, AR_1P0_RF2 on baxter-barlow/open-mmwave kicad_soc_core, kicad_open_mmwave, kicad_pmic (1.2 / 1.0 -> None); no output moved (none of them in rail_voltages at base or tip; gate PASS). The rest are intended drops (PMOD_6P2_1..4, IIC1_SCL_1p8 / IIC1_SDA_1p8). USB_VBUS_2P0: VBUS is a whole token there, so the issue is a supply word anywhere in the name, not 'a word inside another word'. A whole-token fix would also drop DVDD_1P2 (VDD inside DVDD), which bcd29c89 keeps on purpose. Declared cost of KH-1326 / KH-1330 (both closing); wave 3.1 valid. **Correction:** Bullet 2: the supply-word test passes when a supply word appears anywhere in the name: inside another word (PREVIOUS_2P0 via VIO) or apart from the number (USB_VBUS_2P0, VBUS a whole token): both 2.0, as at base; 0 such names in the corpus. Bullet 3: DDR_1P5, SW_1P2, FPGA_1P0 read None at the tip (1.5 / 1.2 / 1.0 at base); in the corpus the real rails AR_1P2, AR_1P0_RF1, AR_1P0_RF2 (baxter-barlow/open-mmwave, 3 u) lose their 1.2 / 1.0 name reading, with no output move (the known-false '0 corpus names change' misses these 3). Fix direction: whole-token supply words would drop DVDD_1P2 (kept on purpose by bcd29c89) and would not fix USB_VBUS_2P0; the rule must key on the token before the number (a supply word ending it) plus a USB-version guard. Harness note: the `AR_1P2` / `AR_1P0_RF*` loss on baxter-barlow/open-mmwave contradicts the known-false "0 corpus names change" for Task 8b; no output moved.

### KH-1433: Task 12's power-symbol half reads the `#PWR` pin name (`kicad_types.py:379-380`) (`vss-power-symbol-pin-name`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 48 `vss-power-symbol-pin-name` (final-S M4)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: Task 12's power-symbol half reads the `#PWR` pin name (`kicad_types.py:379-380`); KiCad 8 power symbols name that pin `~` (Dodokamel `power-mux.kicad_sch`, version 20231120, `power:+3.3V`), so a `power:-5V` symbol on a VSS net is seen only with libraries whose hidden pin carries the voltage. The survey census found 0 VSS nets with a negative power symbol. Also (Task 12 deferred minor): `parse_voltage_from_net_name("VSS-5V")` returns +5.0 (pre-existing parser, 0 units; fails toward base).
 - Fix direction: read the power symbol's Value.
 - Wave: 3.1.

**Harness check (`02768499`):** Tip code kicad_types.py:378-381: vss_supply_rail_nets takes negative evidence from label names and from the pin_name of #PWR pins only. Dodokamel2005/EPS- bac-hardware/sbc/cm5-carrier-board/ecad/power-mux.kicad_sch (version 20231120): lib symbol power:+3.3V hidden pin (name "~"); gate snap pins of #PWR0517 etc. carry pin_name '~'. So a KiCad 8 power:-5V on a VSS net gives no evidence. Probe parse_voltage_from_net_name('VSS-5V') = +5.0 at a9d1168 and 02768499. Residue of KH-964 (closing in 12d-2, fb64208e). Survey census of VSS nets with a negative power symbol (0) not re-measured.

### KH-1432: `_REGULATOR_ROLE_PINS` (`signal_detectors.py:2218`) hard-codes copies of the screen's VIN set (`:2050`), `_VOUT_PIN_NAMES` and three of … (`regulator-role-pins-copies`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 47 `regulator-role-pins-copies` (final-S M3; Task 26 deferred minor)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: `_REGULATOR_ROLE_PINS` (`signal_detectors.py:2218`) hard-codes copies of the screen's VIN set (`:2050`), `_VOUT_PIN_NAMES` and three of `_BOOTSTRAP_PIN_TOKENS`, and misses Task 10's names (BTST, VBST, CBOOT, CB, BS, HB, BOOST, VB); it misses PHASE / VSW / L1 / L2 (as the screen does) and catches MCU SWDIO / SWCLK / SWO and STM32 PH0-PH15 (the search only narrows, so this can only keep a false regulator).
 - Fix direction: build the set from the existing constants (moves output; own A/B).
 - Wave: v3.0.4 (was 12d-3; the PR-DET switch-node task with KH-1240).

**Harness check (`02768499`):** Tip code: signal_detectors.py:2218-2219 _REGULATOR_ROLE_PINS = {SW, LX, PH, VLX, VIN, IN, VI, PVIN, AVIN, INPUT, VOUT, VO, OUT, OUTPUT, FB, VFB, BST, BOOT, CBST}: copies the screen's VIN set (:2050 {VIN, VI, IN, PVIN, AVIN, INPUT}), _VOUT_PIN_NAMES (:78) and 3 of the 4 _BOOTSTRAP_PIN_TOKENS (:58, BOOTSTRAP missing); no BTST/VBST/CBOOT (:62) or CB/BS/HB/BOOST/VB (:70); no PHASE/VSW/L1/L2. _other_switch_pin_nets (:2222-2237) also accepts base.startswith(('SW','LX')) (SWDIO, SWCLK, SWO) and base 'PH' after stripping digits (STM32 PH0-PH15). The set only widens the switch-node search, so the effect is keeping a false regulator; reach 0 not re-measured. No existing KH.

### KH-1431: the op-amp "AC-coupled with no DC bias path" check (`signal_detectors.py:3553-3576`) skips every pin of the same reference, including another unit's output … (`opamp-bias-other-units`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 46 `opamp-bias-other-units` (final-P M5; U10 at the close)); checked by the harness at `02768499`

 - Severity: LOW (info).
 - Symptom: the op-amp "AC-coupled with no DC bias path" check (`signal_detectors.py:3553-3576`) skips every pin of the same reference, including another unit's output that drives the input: GoodEarthWeather myKicadProjects `1BandCWTransceiver_powerAmp_powerAmp.kicad_sch` U$2 unit 3 (+IN `__unnamed_3` driven by U$2 unit 2 OUT), newly reached when Task 1 typed VR3 a resistor. Base shape: mort13 tides_v40 IC6 (1 hit in 5,982 units).
 - Wave: v3.0.4 (was 12d-3; the text is a warning line inside an info-grade OA-DET record). Product correction 2026-12-08: its known-false row `c1-trimmer-resistor` should have declared 6, not 1 (the GoodEarthWeather units newly reached by Task 1's VR → resistor typing).

**Harness check (`02768499`):** Gate: GoodEarthWeather/myKicadProjects 1BandCWTransceiver_powerAmp_powerAmp.kicad_sch U$2 unit 3: no warning at base, OA-DET transimpedance_or_buffer + 'Non-inverting input AC-coupled with no DC bias path' at tip; net __unnamed_3 = U$2 pin 10 +IN, pin 6 -IN, pin 7 OUT, C18; VR3 other -> resistor. Code signal_detectors.py:3553-3576 skips every pin with component == ref. Tip walk (all units): 103 such warnings / 68 u, of which 15 / 15 u have a same-reference output pin on the +IN net. Base for those 15 units: 9 (GoodEarthWeather 5BandCWTranceiver RevB U$2 and QEX_PowerAmp_Experiment U8, each in myKicadProjects and myKicadProjects@e5c5bb2; jotego/jtcores s18 IC93 x4 units; mort13 tides_v40 IC6); new at tip 6: 1BandCWTransceiver_powerAmp, fieldRadio_fieldRadio (VR1) and fieldRadio_powerAmp (VR3), each in both GoodEarthWeather snapshots, all from Task 1's VR -> resistor typing. known-false row c1-trimmer-resistor (final-P M5) declares 1. **Correction:** Reach: at the tip 15 records / 15 u carry the warning with another unit's output of the same reference on +IN; 9 at base (GoodEarthWeather 5BandCW RevB + QEX x2 snapshots, jotego jtcores s18 IC93 x4, mort13 tides IC6) and 6 newly reached by Task 1 (GoodEarthWeather 1BandCWTransceiver_powerAmp, fieldRadio_fieldRadio, fieldRadio_powerAmp, each in myKicadProjects and myKicadProjects@e5c5bb2), not 1. The known-false declaration (1) is short by 5.

### KH-1430: `is_r78_module` (`parts.py:496`) uses the older `is_label_like_value`, while `_names_another_part` uses `_DESIGNATOR_VALUE` (`r78-designator-value`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 45 `r78-designator-value` (final-P M4)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: `is_r78_module` (`parts.py:496`) uses the older `is_label_like_value`, while `_names_another_part` uses `_DESIGNATOR_VALUE`: an R-78 module on a custom symbol with Value `IC1` / `REG1` / `PS1` gets Vout 5.0 but is not recognised as an R-78, so the topology falls to LDO (`signal_detectors.py:2383`) and thermal applies LDO dissipation to a switcher (the OKI-78SR shape).
 - Wave: v3.0.4 (was 12d-3; one module-topology task, KH-1430 + KH-1436).

**Harness check (`02768499`):** Probe at a9d1168 and 02768499: is_r78_module('IC1'|'REG1'|'PS1'|'VR1', 'myLib:R-78E5.0-0.5') = False at both; lookup_regulator_vref same inputs (None,'') at base -> (5.0,'fixed_suffix') at tip; match_known_switching False. So at the tip the part gets Vout 5.0 but, without a switching keyword, signal_detectors.py:2383-2386 falls to topology LDO. Code: is_r78_module is at kicad_core/parts.py:498 (item says :496) and uses is_label_like_value (:506); _names_another_part (:521-528) adds _DESIGNATOR_VALUE (:512). Reach 0 confirmed: tip walk found 0 components on an R-78 symbol with a value matching _DESIGNATOR_VALUE in 42,100 units. No open/closed KH covers it (KH-1254 is the FB-pin branch, a different path).

### KH-1429: a dotted reference (`RS.U1`, `RS.U2`) is typed by its first segment's prefix (`RS` → resistor) (`dotted-reference-prefix`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 44 `dotted-reference-prefix` (final-VT note)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: Antigo89 KiCAD-libraries `Modules_module_RS485.kicad_sch`: `RS.U1` (74HC04) and `RS.U2` (MAX485E) are typed `resistor` from the dotted reference's `RS` prefix (base = tip, single-unit run); Task 1 fixed only the capacitors `RS.C2` / `RS.C3`.
 - Fix direction: a dotted reference is read by its last segment's letters.
 - Wave: v3.0.4 (was 12d-3; the classify-residue task with KH-1208: an upstream retype, and a bare last-segment rule misreads some parts; reach 738 parts / 42 u, agreed by the product).

**Harness check (`02768499`):** Gate: Antigo89/KiCAD-libraries/Modules_module_RS485.kicad_sch RS.U1 (74xx:74HC04) and RS.U2 (Interface_UART:MAX485E) type resistor at base and tip; RS.C2/RS.C3 resistor -> capacitor (KH-654 fix). Probe classify_component: RS.U1/RS.U2 resistor at a9d1168 and 02768499. Cause: classify.py:275-279 stops the prefix at the first non-letter, so 'RS' hits type_map 'RS': resistor (:283); only the capacitor-symbol override (:346-351) runs. Reach (tip walk of all 42,100 schematic snaps, deduped per unit): 3,001 dotted references; 738 parts / 42 u are typed by the dotted prefix where classifying the last segment gives another real type (Adept666/stompboxes 474, block prefixes A./C./D./F.; drpykachu/Sonar-Watch 205; sparkfun/SparkFun_GNSSDO 32; Antigo89 8; others 19), and 43 / 21 u are typed other (KH-1208 class, e.g. MT.C1). A plain last-segment rule would itself misread some of these: Sonar-Watch DA.A107 (diode array on WL-SMCC LED, last segment A -> ic), antongale/ARCADEPCB DS.A / DS.C (SW_DIP sections -> ic / capacitor), arjenhiemstra/ithowifi_hardware R-78E5.0 (a decimal point in the reference). Related: KH-654 (closing in 12d-2; this is its non-passive residue) and KH-1208 (open; unmapped dotted prefixes such as MT.C1). Wave 12d-3 is a valid target. **Correction:** Add reach: the class reaches 738 parts / 42 u at the tip (Adept666/stompboxes 474, drpykachu/Sonar-Watch 205, SparkFun_GNSSDO 32, Antigo89 8), not one unit. Fix direction: read the last segment only when it is a letter-plus-digit designator and the symbol does not disagree; a bare last-segment rule misreads DA.A107 (Sonar-Watch LED arrays), DS.A / DS.C (ARCADEPCB DIP-switch sections) and R-78E5.0 (ithowifi). Cross-reference KH-1208 (dotted unmapped prefixes, MT.C1) and KH-654.

### KH-1428: `_MAX97_AMP` makes MAX97xx parts amplifiers, but `_CLASS_D_KEYWORDS` (`domain_detectors.py:4552`) has no MAX97xx stem, so MAX9744 / MAX9700 / MAX9705 (class … (`class-d-max97`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 43 `class-d-max97` (final-VT M3)); checked by the harness at `02768499`

 - Severity: LOW (reach 0).
 - Symptom: `_MAX97_AMP` makes MAX97xx parts amplifiers, but `_CLASS_D_KEYWORDS` (`domain_detectors.py:4552`) has no MAX97xx stem, so MAX9744 / MAX9700 / MAX9705 (class D, reviewer's reading, not datasheet-checked) report `class_ab` and skip the class-D output-filter check. Corpus: only MAX97220 ×11 and MAX9717 ×2 (class AB, right).
 - Fix direction: cited class-D stems.
 - Wave: 3.1 (was 12d-3; no wrong record in the corpus).

**Harness check (`02768499`):** _MAX97_AMP = re.compile(r'max97\d\d') at domain_detectors.py:4544 (introduced in this wave: 7e343da7 / e7e73790); _CLASS_D_KEYWORDS ('tpa31','tpa32','max983','tas57','tas58','sta3','ssm23') at domain_detectors.py:4556, not :4552; amp_class defaults to class_ab (:4625-4627). Gate corpus: AU-DET MAX97 records base 7 (no amplifier_class) -> tip 7 all class_ab: max97220 / MAX97220C x5 (DeepSOIC/uberamp1 dsp, line_out, uberamp1; wntrblm/Speak_to_Me board, headphone-amp) and MAX9717x x2 (Speak_to_Me board, speaker-amp) - not 'MAX97220 x11'. Reach 0 confirmed. The MAX9744 / MAX9700 / MAX9705 class-D reading needs a datasheet citation before stems are added. **Correction:** Cite domain_detectors.py:4556. Corpus: 'MAX97220 x5 / 5 u and MAX9717 x2 (class AB, right)'. Harness (KH-547 close check): the codec stem `max98` left in the codec table types MAX9814 (a microphone amplifier with AGC, not a codec) as `audio_codec`, 7 records, base = tip; same keyword lists.

### KH-1427: an op-amp whose feedback group has a member with no readable value reads `comparator_or_open_loop` (`opamp-feedback-group-unreadable-member`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 42 `opamp-feedback-group-unreadable-member` (final-VT M1; U10 at the close)); checked by the harness at `02768499`

 - Severity: LOW (info).
 - Symptom: an op-amp whose feedback group has a member with no readable value reads `comparator_or_open_loop`: EmilsSturitis FluxSens_V2 `Hardware_FluxSens_V2_FluxSens_V2.kicad_sch` and its MasterThesis copy, U2 RC4558: `82nF` on a `Device:R_Small` now reads None (right, Task 13); `group_value` (`detector_helpers.py:562`) returns None for the whole parallel group, R19 51k is skipped (`signal_detectors.py:3402-3403`), the configuration falls to `comparator_or_open_loop` (`:3521-3522`). Base was `non_inverting` with a wrong gain.
 - Fix direction: an unreadable member makes the group `unknown`, not absent; the configuration reads `unknown`.
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** EmilsSturitis/FluxSens_V2 and EmilsSturitis/MasterThesis Hardware_FluxSens_V2_FluxSens_V2.kicad_sch: OA-DET U2 RC4558 unit 2 base non_inverting gain 1.0 (feedback 'R17/C17' 82nF read as 8.2e-08 ohm, parallel R19) -> tip comparator_or_open_loop (x2). 'R17/C17' 82nF on Device:R_Small parsed_value None at the tip; R19 51k in parallel (Vo / __unnamed_15). Lines exact at the tip: group_value detector_helpers.py:562; skip signal_detectors.py:3402-3403; config :3521-3522. No existing KH (KH-1223 / KH-1018 are difference / instrumentation amps).

**2026-12-13 addendum (Wave 12h filing `opamp-feedback-part-unread` (close, CL-F1 at ledger L188, U10), `kh-filings-wave12h.md` B item 19, folded in by the harness: this KH already covers it):**
OA-DET calls a closed-loop op-amp `comparator_or_open_loop` when its feedback part is not read: a two-pin resistor whose Value does not parse (Value `R` ×131, `100 KOm`, `R_{breme}`, `LDR`), a cap without an input resistor, a pot (RV, P) or a resistor network. 201 info records / 79 u (`H/close/known-false-opamp-feedback-part-unread.jsonl`); 90 more with a diode / LED / connector / jumper / transistor across the loop counted, not listed.
  Harness check (`a7ede805`): known-false-opamp-feedback-part-unread.jsonl: 201 rows / 79 u, all present at the tip as comparator_or_open_loop with the listed finding_id, none at base (new with the `~` reading). Kinds: unvalued R 136 (Value `R` 131, `100 KOm` 2, `R_{breme}`, `R_{1}`, `LDR`), C or C+R 45, RV 9, RN 7, P 4 (typed connector). Code paths: (1) a resistor whose value is not in ctx.parsed_values is skipped (signal_detectors.py:3421), and an unreadable group (group_value None) is skipped at :3425-3426; with no Rf, the configuration chain ends at comparator_or_open_loop (:3542-3543). (2) A cap-only loop needs Ri for `integrator` (:3526), so without Ri it ends at comparator_or_open_loop too. (3) Pots (RV, P) and RN fail the resistor type / two-pin test at :3421-3424. KH-1427 (open, v3.0.4) is the same outcome for an unreadable member of a parallel feedback group, with the fix direction 'unknown, not absent'. Note: Addendum that widens KH-1427 to 'a feedback part OA-DET does not read': a lone resistor whose Value does not parse (136; signal_detectors.py:3421), a cap-only loop with no input resistor (45; :3526-3543), pots RV / P and resistor networks RN (20). 201 / 79 u at the gate. The '90 more' (diode / LED / connector / jumper / transistor) were not measured.

### KH-1426: two ESD / TVS name lists sit side by side in `detector_helpers.py` (`esd-array-keyword-lists`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 41 `esd-array-keyword-lists` (final-D M5; Task 25 deferred minor)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: two ESD / TVS name lists sit side by side in `detector_helpers.py`: `_PROTECTION_KEYWORDS` (`:359`; srv05, sm712, usbuf, cm121 …) and `ESD_ARRAY_IC_KEYWORDS` (`:378`, the moved PD-DET tuple). The budget charges a project-library SRV05-4 / SM712 / CM1213 IC the 10 mA default while `is_protection_part` calls it ESD. And the PD-DET keyword already reads STEF4S e-fuses (dynamium sbms U58 / U59), TPD3S014, TPD6S300A, TPD4S480, TPD2S017, TPD12S521 (load switches / port protectors) as ESD arrays, so they are now charged 0.005 mA (4 records / 1 u; effect nil, their downstream loads count on their own rails).
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** Both lists confirmed: detector_helpers.py:359 _PROTECTION_KEYWORDS (srv05, sm712, cm121, usbuf ...) and :378 ESD_ARRAY_IC_KEYWORDS (no srv05 / sm712 / cm121); is_esd_array_ic :383-389 (power_protection: library OR keyword) feeds the budget's 0.005 mA leakage (schematic/system_analyses.py:1616, :1721). dynamium/sbms U58 / U59 STEF4S: power_budget estimated_mA 10 -> 0.005 on kicad_PowerManagement.kicad_sch AND kicad_sBMS.kicad_sch = 4 records / 2 u (not 1 u); PD-DET esd_ic U58 / U59 at base and tip on both units. The STEF4S reading comes from the `power_protection:` library clause, not the keyword list, and is open KH-1236 ('STEF4S recorded as PD-DET esd_ic through the Power_Protection: library rule', still reproduces at 02768499; not dispositioned by the product). 'tpd' in ESD_ARRAY_IC_KEYWORDS does match TPD3S014 / TPD6S300A / TPD4S480 / TPD2S017 / TPD12S521. Related: KH-1271 (is_protection_part vs is_tvs_diode list split). **Correction:** Move the STEF4S part to an addendum on KH-1236 ('since a39d1b1b the budget charges the same is_esd_array_ic reading: STEF4S U58 / U59 10 -> 0.005 mA, 4 records / 2 u'). Keep this KH for the two lists (detector_helpers.py:359 / :378): SRV05-4 / SM712 / CM1213 project-library ICs charged the 10 mA default, and TPD-family load switches / port protectors read as ESD arrays. Cross-reference KH-1271.

### KH-1424: a floating-EN warning ignores a hierarchical / global label on a sheet read alone (`en-floating-ignores-labels`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 38 `en-floating-ignores-labels` (U10; Task 27 review)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: a floating-EN warning ignores a hierarchical / global label on a sheet read alone: 4 added by Task 27 (Jaxc TLV61046 `VAA_EN`, Wet-Lettuce AP64501 `5VEN`, HandHeldLegend HAL4395 ×2); base 29 of this shape.
 - Wave: 3.1 (beside `en-floating-internal-pull`).

**Harness check (`02768499`):** The 4 added warnings reproduce exactly (floating_en_warnings on an EN net with a hierarchical / global label, new at the tip): Jaxc/Magna PCB_Magna_audio_daughterboard_AudioPower U? TLV61046ADBVR VAA_EN; Wet-Lettuce-Robocup/robot_pcb regulators.kicad_sch U3 AP64501SP-13 5VEN; HandHeldLegend/Latte-Jr-HW 'PCB_Projects_Trigger FPC_FPCJr_Trigger_Board' U1 / U2 HAL4395 (~{EN}, TRIGGER_EN_L / _R; HAL4395 is a Hall sensor, the KH-1312 non-regulator class). Cause: the floating branch (schematic/system_analyses.py:2015-2024) does not consult labels; `labelled` (:2053) is used only in the driven branch. Corpus-wide, floating-EN warnings on a labelled EN net: base 152 / 125 u, tip 146 / 121 u (+4, -10) - the '29' is Task 27's run-unit subset. Wave 3.1 as written. **Correction:** 'base 29 of this shape' -> 'base 152 / 125 u corpus-wide (29 in Task 27's run units); tip 146 / 121 u'. Cite schematic/system_analyses.py:2015-2024 vs :2053.

**2026-12-11 addendum (harness, `kh-filings-wave12d-3.md` C3 check):** rh1tech frank_zx_usb_a_port U27 CH217K `EN#` ×2 (power_tree `floating_enable` and power_sequencing) sits on the hierarchical label `PWREN`, driven by U19 in the parent sheet: this KH's mechanism, not KH-1414's.
  Harness check (`16113275`): All 9 records reproduce, 0 at base: power_sequencing_validation.issues floating_enable on doigdaniels/Tiny-Board power + tiny-board U2 (EN_N, net __unnamed_14), conroy-cheers/tailwind-bms tailwind-bms.kicad_sch U1 (CE#, __unnamed_34), rh1tech/frank-lab frank_zx_usb_a_port U27 (EN#, PWREN); power_sequencing.floating_en_warnings on doigdaniels x2, rh1tech U27, jackbrad1ey/neptune_v2 neptune_power + neptune_neptune U3 TPS54331D. But only 6 are KH-1414's mechanism (the part pulls its own EN): BQ25303J x4 (SLUSDT8 Table 7-1, oracle-scripts/D/datasheets/bq25303j.txt:300: enabled with EN floating; EN_N carries a no-connect flag) and TPS54331 x2 (EN on R6 Value 'NC' to VCC, Value-unfitted; datasheets/TPS54331DR-1b9baace.pdf pin table: 'Float to enable'). rh1tech U27 x2: EN# sits on hierarchical label PWREN; in the parent units frank_zx_usb / frank_zx_frank_zx the net is driven by U19 ~{PWREN}, so the reading is a sheet read alone ignoring its label = open KH-1424 `en-floating-ignores-labels` (the product's own known-false row 36 says 'sub-sheet label'). tailwind U1 BQ25756RRVR CE#: a lone pin, no NC flag; the BQ25756E sibling datasheet (datasheets/BQ25756E-b28ec848.pdf, SLUSFF4 pin table) says 'CE pin must be pulled HIGH or LOW, do not leave floating', no internal pull: the warning is true, not known-false.

### KH-1422: `is_fitted` reads "exclude from board" (`on_board` no) as not built (`excluded-from-board-panel-parts`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 36 `excluded-from-board-panel-parts` (Task 24 review M6)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: `is_fitted` reads "exclude from board" (`on_board` no) as not built: 279 moved records rest only on off-board, not DNP, parts (VD-DET 229, VD-004 18, DO-DET 12, PR-DET 8, CS-DET 6, XL-DET 4, RM-DET 2); 191 VD-DET name panel pots or sibling-board parts in 8 synth / audio projects (DeMarco DMH ×4 repos, FormantKO, MFOS-NoiseToaster, flavian112 preamp, gehel synth). Right for a sibling board's part (reported in that board's unit), lost everywhere for panel-wired pots no PCB holds (FormantKO `PanelConnector_1x03`, MFOS, gehel).
 - Wave: 3.1.

**Harness check (`02768499`):** is_fitted (detector_helpers.py:392-394) treats on_board false as unfitted. Corpus walk: base records that disappear at the tip (by finding_id) and whose only unfitted components are off-board-not-DNP: 267 = VD-DET 229, VD-004 18, DO-DET 12, CS-DET 6, PP-001 2 (the product's PR-DET 8 / XL-DET 4 / RM-DET 2 are not disappearances - presumably changed records); 279 is within 10 %. The lost VD-DET sit mostly in synth / audio repos: Desval27/FormantKO 146, DeMarco DMH 52 (Dual-VCF-Diode-Ladder 19, VCF-Diode-Ladder 18, Mixer 4 + pinned copy 4, Tripple-VCA 3, Dual-VCA-Mk2 2, Transistor-VCA 2 = 6 repos + 1 pinned copy, not 4), gehel/synth 11, flavian112 3, Tom_Obvious/MFOS-NoiseToaster 1 = 213; the reviewer's 191 is a hand classification, not re-read. Not KH-594 (opposite direction).

**2026-12-11 addendum (Wave 12d-3, `kh-filings-wave12d-3.md` C2):** (3.1, `on_board` = not built): with D3-R4 off-board parts count as unfitted for checks too; the off-board share of the checks this wave skips: LR-001 89 (gehel/electronics 76 panel LEDs), PU-001 40, UC 25, VM-001 12, PR-001 9, DO-DET 8, PP-001 6, PR-004 4, SP-001 4, XT-001 4, EMC IO-001 12 info (survey D §8). (C2) [harness correction: Split the list: off-board share of removed checks LR-001 89 (gehel/electronics 76 panel LEDs), PU-001 40, UC 25, VM-001 12, PR-001 9, DO-DET 8, PP-001 6, PR-004 4, SP-001 4; off-board share of ADDED records: EMC IO-001 +12 info (atharvap8 STSPIN32G4_Breakout J11, its filter parts are off-board) and XT-001 +4 (load caps off-board; not located in the gate).]
  Harness check (`16113275`): Target open (ISSUES.md:414), same mechanism (on_board false read as not built). Gate walk of every schematic disappearance in units.jsonl, classified by the named parts in the base snap (dnp first, then on_board false): off-board-only removals LR-001 89 / 10 u (gehel/electronics a320_overhead_lights x3 sheets 24+32+20 = 76 -> 0, all naming on_board-false LEDs), PU-001 40 / 17 u, UC-001 12 + UC-002 12 + UC-004 1 = 25, VM-001 12 / 6 u, PR-001 9 / 5 u, DO-DET 8 / 3 u, PP-001 6 / 1 u, PR-004 4 / 2 u, SP-001 4 / 3 u: all nine counts exact. But EMC IO-001 12 info is an ADDITION, not a skipped check: emc base -> tip IO-001 0 removed, +24 added (atharvap8/PCBProjects STSPIN32G4_Breakout 'No EMC filtering near J11' x12 info, the unit has 158 on_board-false parts incl. its ESD diodes, so J11 loses its filtering credit). XT-001 is also an added class (crystal load caps not fitted); on the units the gate lists with a new XT-001, 0 of 43 records name an off-board part (28 dnp, 15 Value), so the '4' was not located. Also off-board-classified removals not listed: LA-AUD 13 / 6 u, CS-DET 1 (dodotronix hotswap_tb R4/U1).

### KH-1418: a drain-source flyback credit is read through a sibling FET's same-named pin (dj1encore, 12 credits) (`flyback-sibling-pin-name`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 31 `flyback-sibling-pin-name` (Task 17 review M1)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: dj1encore: 12 wrong drain-source flyback credits read through a sibling's same-named pin (not caused by Task 17; base = tip).
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** dj1encore/PLC_Connector: 12 D-S credits on DMP6023LE P-FETs Q5/Q6/Q10 (BAT54J D9/D10/D13 across D-S) in 4 files: 14.1.5 and 14.1.6 x {'..._12.2.1.a' sub-sheet, '..._Combined' root}; present at base and tip (base = tip for these 12). All share source net __unnamed_1 (J318 pin 1 supply, not a recognised rail) with Q8's S pin. Q8's own credit (D14 ground -> drain catch diode) is right. Cause: _is_bridge_leg (signal_detectors.py:3805-3820) accepts any other transistor's D or S pin on the FET's non-rail drain/source net, including a same-channel sibling's same-named S pin. Task 17 removed the other 24 dj1encore base credits (2N7002 Q1-Q4 etc.). KH-540 is closing in 12d-2; no other KH covers it.

### KH-1417: `_is_bridge_leg` (R-C2-1) does not see real bridge legs joined through a shunt (Dsmannight HDD-Payload-ESC IR2101 legs via 47 mΩ ×12), the other FET of the … (`bridge-leg-shapes`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 30 `bridge-leg-shapes` (U9; Task 17 review I1)); checked by the harness at `02768499`

 - Severity: LOW (info credits lost).
 - Symptom: `_is_bridge_leg` (R-C2-1) does not see real bridge legs joined through a shunt (Dsmannight HDD-Payload-ESC IR2101 legs via 47 mΩ ×12), the other FET of the same dual package (jediminer phase_drive ×4), a fuse between the legs (8n1 JohbGCC Q2 brake FET ×1; gamebub the same circuit without the fuse keeps it), or a BJT + FET push-pull (hackclub PourCup Q3 / Q4 ×2): 19 credits, declared lost. A < 1 Ω-resistor variant restores exactly the 12 Dsmannight; a same-package reading the 4 jediminer; PourCup needs a BJT-pin reading (unsafe: it would restore ilkercosar Q3 wrongly).
 - Wave: 3.1.

**Harness check (`02768499`):** 19 lost has_flyback_diode credits reproduce base True -> tip False: Dsmannight/HDD-Payload-ESC Q1-Q6 on HDD_Payload_ESC.kicad_sch + Q1-Q6 on GateToFet__1/2/3 = 12; jediminer543/animated-robot 4 = Q1/Q2/Q3 on hardware_initial-driver_initial-driver.kicad_sch + Q1 on hardware_initial-driver_phase_drive.kicad_sch; 8n1/JohbGCC 'KICAD FILES_JohbGCC v1.3_JohbGCC' Q2 (Q_PMOS_GDS) 1; hackclub/OnBoard projects_pourcup_src_PourCup Q3/Q4 2N7000 = 2. elipsitz/gamebub: 0 lost. _is_bridge_leg at signal_detectors.py:3805-3820. KH-540 is closed by the product in 12d-2 with these 19 declared lost, so this is its residue, not a duplicate. Not verified: the product's variant claims (<1 ohm variant restores exactly the 12 Dsmannight; same-package restores the 4 jediminer; BJT-pin reading would restore ilkercosar Q3 wrongly) - product scratch runs, not re-run. **Correction:** 'jediminer phase_drive x4' -> 'jediminer543/animated-robot x4 (initial-driver Q1-Q3, phase_drive Q1)'. Name the units: Dsmannight HDD_Payload_ESC + GateToFet__1/2/3 (12), hackclub/OnBoard projects_pourcup PourCup Q3/Q4 (2).

### KH-1416: TR-DET `gate_pulldown` names the drive resistor (`gate-pull-choice`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 29 `gate-pull-choice` (U3; Task 16 review M1)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: TR-DET `gate_pulldown` names the drive resistor: freznel10 Chunky2040_rev3 Q1 SSM6J507NU → R101 (Q6 → R76 to VBUS is right).
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** freznel10/Chunky2040_rev2 Chunky2040_rev3.kicad_sch: Q1 SSM6J507NU is_pchannel false -> true; gate_pulldown None -> R101 18k (R101: /Left2040/VBUS_EN_SINK -> gate __unnamed_127; the real pull is R100 100k gate -> VBUS_L = Q1 source). Q6 -> R76 100k to VBUS (its source): right. Cause (not named in the item): signal_detectors.py:3988-3997 takes the first gate resistor whose far net is any power net for a P-FET; `is_power_net_name('/Left2040/VBUS_EN_SINK')` is True at the tip (probe), so R101 (sorted first) wins over R100. No existing KH for gate_pulldown.

### KH-1415: PR-DET takes the inductor's far side as the output (`signal_detectors.py` ~:2314-2320, `out_rail = ind_n2 if ind_n1 == sw_net else ind_n1`) even when that … (`inductor-output-rail-end`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` B item 27 `inductor-output-rail-end` (U3; U10 Task 26)); checked by the harness at `02768499`

 - Severity: LOW (info).
 - Symptom: PR-DET takes the inductor's far side as the output (`signal_detectors.py` ~:2314-2320, `out_rail = ind_n2 if ind_n1 == sw_net else ind_n1`) even when that end is one of the part's own switch pins or a sense node:
   - buck-boost chargers (dmanla BQ25730 U17 ×3, faoziaziz BQ25703A U4 ×2, ferret BQ25792 U302, polecat BQ25713 U?): `output_rail` = the second switch node + DO-DET "missing capacitors" there, 7 + 7;
   - kaminaris GigaESC `PowerBoard_LTC7801_LTC7801` U1: output `SENSE+` (L1 → R5 6 mΩ → `+12V`), DO-DET "missing capacitors", Vout 9.171 V placed on `SENSE+`;
   - DLPA2005 (output rail `L2` at base, SWC at the tip) and LA1314HD (`__unnamed_0` at base, `__unnamed_131` at the tip), base shape the same; j4nkr LTC3119 U6 "missing capacitors" on `__unnamed_23` (a mis-wired sheet; `PVout` not in `_VOUT_PIN_NAMES`).
 - Fix direction: the output is the inductor end that is not on the part; a 4-switch buck-boost's second switch node is not an output; a milliohm sense resistor between the inductor and the output caps is crossed.
 - Wave: v3.0.4 (was 12d-3; the PR-DET switch-node task with KH-1240).

**Harness check (`02768499`):** All named cases reproduce at the tip (base -> tip): dmanla ModularPSU BQ25730RSNR U17 x3 units (out SWITCH_HI, sw SWITCH_LO), faoziaziz par_pmx BQ25703ARSNT U4 x2 (pg_hw_BMS, pg_hw_pg_hw), fullyautomated/ferret ferret.sch BQ25792 U302 (SW_N -> SW_P), ferret polecat_polecat.sch BQ25713 U?: no PR-DET at base -> PR-DET output = second switch node + DO-DET 'missing capacitors' (7 + 7). kaminaris GigaESC PowerBoard_LTC7801 U1: base switching with no inductor -> tip inductor L1, output SENSE+ (L1 __unnamed_13 -> SENSE+, R5 0.006 ohm SENSE+ -> +12V), DO-DET missing capacitors, rail_voltages['SENSE+'] None -> 9.171. annegautham DLPA2005 U24 output L2 -> SWC; phodina/openwrt-one 05_MT7976C_DBDC LA1314HD UP11 __unnamed_0 -> __unnamed_131. j4nkr kicad_file5A71BCC7.sch LTC3119 U6 output None -> __unnamed_23 + DO-DET; j4nkr kicad_pimpmysolarcells.sch U6 has the same shape at base and tip (__unnamed_41). Reach is understated: corpus-wide, PR-DET records whose output_rail net carries another of the same part's SW*/LX* pins (output != sw_net): base 49 / 48 u -> tip 57 / 56 u; the 9 new at the tip are exactly the 7 chargers + DLPA2005 + LA1314HD; the other 48 are base (BQ25798 x9 e.g. LimesKey parsnip-node SW1 -> SW2, BQ25792RQMR x4, BQ25703ARSNR x4, BQ25756E x3, MAX77960 x2, AXP209 x2, IP2368 x2, ...). Code: the rule is at signal_detectors.py:2362-2369 (first pass, `out_rail = ind_n2 if ind_n1 == sw_net else ind_n1` :2365) and :2443-2452 (retry, :2448) at 02768499; ~:2314-2320 are the base (a9d1168) lines. No existing KH (KH-521, closed, was the boost far-side = input case). **Correction:** Cite signal_detectors.py:2362-2369 and :2443-2452 (02768499). Add reach: 'At the tip 57 PR-DET records / 56 u read a second switch node (a net holding another of the part's own SW / LX pins) as the output (base 49 / 48 u: BQ25798 x9, BQ25792 x4, BQ25703A x4, BQ25756E x3, MAX77960, AXP209, IP2368 ...); the 9 listed are the ones new at the tip.' Add j4nkr kicad_pimpmysolarcells.sch U6 (__unnamed_41, base = tip) beside the LTC3119 unit.

### KH-1414: a floating-EN warning on a part with an internal EN pull ("floating is default low" on the XL family (`en-floating-internal-pull`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 25 `en-floating-internal-pull` (survey D §D3)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: a floating-EN warning on a part with an internal EN pull ("floating is default low" on the XL family; PDSU XL6019 EN ×5 newly reached by Task 2) says "may not start" wrongly; 9 warnings on PR-DET non-regulators (LT1818 / LTC6228 / HAL4395, the KH-1312 class).
 - Wave: 3.1.

**Harness check (`02768499`):** power_sequencing.floating_en_warnings and the observation '<n> regulator(s) with floating EN pin — may not start' (schematic/system_analyses.py:2133). Base -> tip: Badbird5907/PDSU PDSU.kicad_sch VR1-VR4 + PowerInput.kicad_sch VR2 XL6019 0 -> 5 (also PU-001 'EN missing pull-up' x5 at tip). XL6009 0 -> 3 (AsmitKumar321 Boost Converter V1, hammadurrehman2006 07_dc_boost_converter, srinivasanayaka Boost-converter). Non-regulators: LTC6228 ~{SHDN} 2 -> 8 (TU-Darmstadt x2 as at base; eegan/albatross_fee x6), LT1818 ~{SHDN} 0 -> 3 (eegan), HAL4395 ~{EN} 0 -> 2 (HandHeldLegend Latte-Jr): 13 at tip, 11 new. These parts are PR-DET at both base and tip (the KH-1312 class), so the adds come from the polarity-aware EN reading. 'Floating is default low' is the XL1509 citation (classify.py:32); XL6019 / XL6009 EN wording not verified (no datasheet in the tree). No existing KH. **Correction:** Counts: XL family 8 newly reached (PDSU XL6019 x5 and XL6009 x3); non-regulator warnings are 13 at the tip (LTC6228 x8, LT1818 x3, HAL4395 x2), 11 of them new in the range, not 9.

**2026-12-11 addendum (Wave 12d-3, `kh-filings-wave12d-3.md` C3):** `en-floating-internal-pull` (open): 9 more records declared known-false: power-tree `floating_enable` issues ×4 (doigdaniels Tiny-Board U2 BQ25303J `EN_N` ×2, conroy-cheers tailwind-bms U1 BQ25756 `CE#`, rh1tech frank_zx_usb_a_port U27 CH217K `EN#`) and power_sequencing `floating_en_warnings` ×5 (doigdaniels ×2, rh1tech U27, jackbrad1ey neptune ×2 TPS54331). BQ25303J is enabled when floating (SLUSDT8 Table 7-1). (C3) [harness correction: KH-1414 addendum: 6 records (doigdaniels Tiny-Board U2 BQ25303J EN_N: power-tree floating_enable x2 + floating_en_warnings x2; jackbrad1ey neptune U3 TPS54331 floating_en_warnings x2, EN floats once R6 'NC' reads unfitted). rh1tech frank_zx_usb_a_port U27 CH217K EN# x2 (PWREN hierarchical label, driven by U19 ~{PWREN} in the parent) -> addendum to KH-1424. conroy-cheers tailwind-bms U1 BQ25756 CE#: true warning (CE must not float), drop it from known-false.]
  Harness check (`16113275`): All 9 records reproduce, 0 at base: power_sequencing_validation.issues floating_enable on doigdaniels/Tiny-Board power + tiny-board U2 (EN_N, net __unnamed_14), conroy-cheers/tailwind-bms tailwind-bms.kicad_sch U1 (CE#, __unnamed_34), rh1tech/frank-lab frank_zx_usb_a_port U27 (EN#, PWREN); power_sequencing.floating_en_warnings on doigdaniels x2, rh1tech U27, jackbrad1ey/neptune_v2 neptune_power + neptune_neptune U3 TPS54331D. But only 6 are KH-1414's mechanism (the part pulls its own EN): BQ25303J x4 (SLUSDT8 Table 7-1, oracle-scripts/D/datasheets/bq25303j.txt:300: enabled with EN floating; EN_N carries a no-connect flag) and TPS54331 x2 (EN on R6 Value 'NC' to VCC, Value-unfitted; datasheets/TPS54331DR-1b9baace.pdf pin table: 'Float to enable'). rh1tech U27 x2: EN# sits on hierarchical label PWREN; in the parent units frank_zx_usb / frank_zx_frank_zx the net is driven by U19 ~{PWREN}, so the reading is a sheet read alone ignoring its label = open KH-1424 `en-floating-ignores-labels` (the product's own known-false row 36 says 'sub-sheet label'). tailwind U1 BQ25756RRVR CE#: a lone pin, no NC flag; the BQ25756E sibling datasheet (datasheets/BQ25756E-b28ec848.pdf, SLUSFF4 pin table) says 'CE pin must be pulled HIGH or LOW, do not leave floating', no internal pull: the warning is true, not known-false.

### KH-1410: an N-channel part on a P symbol or with a "P-CH" description reads P: IRF7458 on `Transistor_FET:IRF7404` (6 records / 4 u (`n-part-on-p-symbol`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 21 `n-part-on-p-symbol` (survey C2 ask 4; U3)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: an N-channel part on a P symbol or with a "P-CH" description reads P: IRF7458 on `Transistor_FET:IRF7404` (6 records / 4 u; 8 SPICE benches model it as PMOS), 2N7002 with a "P-CH" description (7 benches) (ruling F-P6 reads the symbol). Declared in `c2-spice-transistor-benches`.
 - Fix direction: a cited N-channel part table that outranks the symbol.
 - Wave: 3.1.

**Harness check (`02768499`):** Gate base = tip: IRF7458 on Transistor_FET:IRF7404 is TR-DET is_pchannel True on 16 records / 8 u, all aati106/Part-Four-Project battery boards (4 boards x root + batterycells sheet, 2 each). The same part on william_fets / mainboard_SLI symbols reads N (15 records). 2N7002 on Transistor_FET:2N7002 with a 'P-CH' description reads P: 7 records / 1 u. SPICE bench counts (8 / 7) not checked (no SPICE lane in the gate). Not KH-1019 (opposite direction). **Correction:** Reach: IRF7458 on IRF7404 is 16 TR-DET records / 8 u (aati106 Part-Four-Project, base = tip), not 6 / 4.

### KH-1409: dual N + P parts carry one channel for both units (`complementary-pair-channel`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 20 `complementary-pair-channel` (survey C2 ask 4; Task 16 review M3; KH-1227 residue)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: dual N + P parts carry one channel for both units: Si1016X, DMC3028LSD, SIL2308, praline NMOS / PMOS, SE4625, NTZD3155C, QS6M4, ~25 records; on `units_1227` DMC3028LSD ×6 and SIL2308 ×3 keep `drain_is_power` with the source on ground. The widened `_PCH_NAME` reads `MOSFET_P_N` / `MOSFET P/N` as P (base N; both half wrong for a pair; reach 0).
 - Wave: 3.1.

**Harness check (`02768499`):** TR-DET at base and tip (unchanged): DMC3028LSD 8 all P, Si1016 6 all P, SIL2308 4 all P, SE4625 8 all N, QS6M4 6 all N, NTZD3155C 2 all N, praline 'NMOS/PMOS' Q_Dual_NMOS_PMOS 2 all P (greatscottgadgets): 36 records for the listed parts (claim ~25). P with source on ground and drain_is_power true, base -> tip: DMC3028 8 -> 6, SIL2308 4 -> 3, Si1016 6 -> 0 (matches 'DMC3028LSD x6 and SIL2308 x3'). _PCH_NAME (signal_detectors.py:3868) matches 'mosfet_p_n' and 'mosfet p/n' at tip; no _PCH_NAME at base. **Correction:** Reach: about 36 TR-DET records for the named parts (Si1016 6, DMC3028LSD 8, SIL2308 4, SE4625 8, NTZD3155C 2, QS6M4 6, praline NMOS/PMOS 2), base = tip, not ~25.

### KH-1408: BR-DET never pairs a P high side (source on a rail) with an N low side on its drain (`bridge-complementary-pair`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 19 `bridge-complementary-pair` (survey C2 ask 4)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: BR-DET never pairs a P high side (source on a rail) with an N low side on its drain: 203 candidate pairs / 53 u at `547f00a` (aTaylor60 ESC IRLML2244 / IRLML6244, 0Prashant). FND-00002474-AST-01 (0Prashant H-Bridge) asks for exactly these bridges (harness ask §3). Also (final-VT M5, base = tip): BR-DET's `high_side_type` / `low_side_type` (`signal_detectors.py:3763-3764`) read P-channel from "pmos" / "pch" in the lib_id only, while TR-DET uses the cited P-channel table; make the table the only P reader when pairing is fixed.
 - Wave: 3.1.

**Harness check (`02768499`):** detect_bridge_circuits (signal_detectors.py:3666) pairs only hi['source'] == lo['drain'] (:3705), so a P high side (drain on the output) never pairs with an N low side. signal_detectors.py:3763-3764 set high_side_type / low_side_type from 'pmos'/'pch' in the lib_id only (exact lines). Gate count (TR-DET P with source_is_power and N with source_is_ground sharing a drain net): 181 pairs / 53 u at base and tip (claim 203 / 53 u measured at 547f00a; units equal). FND-00002474-AST-01 is in reference/0Prashant/Kicad/H-Bridge/assertions/schematic/H-Bridge.sch_finding.json (min_count 1 on detect_bridge_circuits).

### KH-1407: `_pchannel_switch_pins` counts a P-FET as a high-side switch when its gate shows no evidence at all (no GATE pin, pull-down, ground or rail) (`pchannel-switch-offsheet-gate`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 18 `pchannel-switch-offsheet-gate` (SK-P8, departed from the survey)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: `_pchannel_switch_pins` counts a P-FET as a high-side switch when its gate shows no evidence at all (no GATE pin, pull-down, ground or rail); its docstring asks for positive evidence. After KH-1019's P reading: guatek Dual-Mag `CameraPower.sch` Q3, `LTC4412HV.sch` Q3, `HighSideSwitch_LTC4412HV.sch` Q9 (Si7463DP; legacy `.sch` copies whose gate net holds no other pin) move RS-001: 2 of the 3 removals are wrong-reason, 1 right. Census: 89 P-FETs / 60 u at base with such a gate, 0 moves today.
 - Wave: 3.1.

**Harness check (`02768499`):** _pchannel_switch_pins at signal_detectors.py:5228. The docstring says only a gate driven by a logic output or pulled up to the source counts, but the code (5251-5264) only excludes negative evidence, so a gate net with no other pin passes. Gate RS-001 base -> tip on guatek/KiCAD-Dual-Mag: Dual-Mag-Camera-Control_CameraPower.sch 2 -> 1 (Q3 Si7463DP is_pchannel False -> True), LTC4412HV.sch 1 -> 0 (Q3), HighSideSwitch_LTC4412HV.sch 1 -> 0 (Q9); the .kicad_sch twins are unchanged. Census (P-channel TR-DET whose gate net holds no other component pin): base 89 / 60 u (exact), tip 92 / 63 u (the 3 guatek FETs now read P). Related, not a duplicate: KH-1262 is the same function, opposite direction (the guard skips FETs: missed credits). Cross-reference it.

### KH-1406: ADP150 (and MAX77650 / MAX77658 with `BST`) VIN / VOUT on nets not named as rails give no PR-DET record (`adp150-vin-vout-unrecorded`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 17 `adp150-vin-vout-unrecorded` (KH-1312 residue; survey SK)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: richardhosking Spectrum-analyser `SpectrumAnalyser.sch` U14 and `SpecAnFrontEnd.sch` U1 ADP150: VIN / VOUT typed input / output on nets not named as rails, no PR-DET (base = tip; single-unit run). Also MAX77650 / MAX77658 PMICs with `BST` are not regulator records.
 - Wave: v3.0.4 (was 12d-3, regulator recognition).

**Harness check (`02768499`):** Gate base = tip: richardhosking/Spectrum-analyser-Front-End-KICAD ADP150 U1 and U14 have no PR-DET on all three legacy units: SpectrumAnalyser.sch, SpecAnFrontEnd.sch and 'Second LO.sch' (6 parts / 3 u). SpectrumAnalyser.sch: U14 VIN (input) on +5.5V, EN on +5.5V, VOUT (output) on AVDD2LO. U1 VIN on +5.5V, VOUT on AVDDOSC; U1 shares its reference with an AD8310. Other ADP150s are recorded (AissaBouzaied ADP150AUJZ-3.3 LDO x2; apertus ADP150-2.8 'unknown'). MAX77650 (antoniog11 balsamic 2 U4) and MAX77658 (esl-epfl VersaSens x2) have no PR-DET at base or tip. **Correction:** Reach: U1 and U14 on SpectrumAnalyser.sch, SpecAnFrontEnd.sch and Second LO.sch (6 parts / 3 u), not 'U14 on one and U1 on the other'. VIN sits on the rail-named `+5.5V` (EN too); only VOUT is on a non-rail name (AVDDOSC / AVDD2LO). Note U1 duplicates an AD8310's reference (KH-483 shape).

### KH-1404: Task 9 keeps 221 error + 28 info PP-001 records on 157 u (full census) (`pp001-internal-regulator-pin-names`)

**Severity:** LOW-MEDIUM
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 15 `pp001-internal-regulator-pin-names` (the SK-P1 review's note on KH-1311; U7)); checked by the harness at `02768499`

 - Severity: LOW-MEDIUM (error grade, ≈ 195 false kept).
 - Symptom: Task 9 keeps 221 error + 28 info PP-001 records on 157 u (full census); 135 sit on internal regulator / reference / bias pins: LAN8720 VDDCR ×26, DCPL, VCCD, VREF / VREFIO / VREFL / VREFR, VR_ANA / VR_DIG / VR_PA, VDD18, VDDI, VDDM, REG / REGN, CAP / VCAP, CP2102N VDD with VREGIN on VBUS, CH343 V3, ADuM4160 VDD1, USB33xx VDD33.
 - Fix direction: add these names to `_is_internal_regulator_pin` (the record becomes the internal-LDO info); guard: the Frayzen shape (`/5V` – C – {VCC power_in, PWR_FLAG}) keeps PP-001.
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** _is_internal_regulator_pin at signal_detectors.py:5751 (regex _INTERNAL_REG_PIN :5748 = VCAP*/VDD_?CORE*/VDD_DR/VREG*) has no VDDCR, DCPL, VCCD, VREF*, VR_*, VDD18, VDDI, VDDM, REG/REGN or CAP. Gate tip approximation (PP-001 whose start net has a PWR_FLAG and holds only capacitors and IC pins): 205 error + 28 info / 147 u (claim 221 + 28 / 157 u from the Task 9 census). Pins: VDDCR 49, VDD18 10, VDDM 5, DCPL* 12, VREF* 7, VR_ANA/VR_DIG 4, V3 3, VDD33 3, VDD1 2, CAP/2.5V 2, REG 1, VCCD 1. Corpus-wide at tip: VDDCR 75 errors, REGN 22, CAP 18 errors. VCAP / VCAP1 / VCAP_1 / VCAP2 / VCAP_2 records are already info (VCAP* matches _INTERNAL_REG_PIN); they are the 28 info. KH-1311 closes with this note moved here; no other KH. **Correction:** Drop VCAP from the names to add: VCAP* already matches `_INTERNAL_REG_PIN` (signal_detectors.py:5748), and those records are the 28 info. Add bare CAP and REG / REGN. Give the file:line: `_is_internal_regulator_pin` signal_detectors.py:5751.

**2026-12-11 addendum (Wave 12d-3, `b43cb937`, stays open; target v3.0.4 (was 12d-3)):** stays open (partial). Fixed (ruling R-S1): name-only internal-regulator outputs (`VDDCR*`, `DCOUPL*`, `DCPL*`, `VR_ANA` / `VR_DIG` / `VR_PA`, `REGN`, `REG`, `CAP`) and the cited part-qualified pins (CP2102N VDD, CH340 V3, ADuM4160 / 3160 VDD1 / VDD2, USB3320 VDD33, USB2244 / 2517 VDD18(PLL), TPSI3050 VDDM, PSoC 4000 VCCD, ATM90E32 VDD18) move PP-001 error → the internal-LDO info: `s-pp001-internal-reg-names` + `-parts`, PP-001 249 error → info / 200 u (reconcile step 4). Open (no cite, or the name is also a supply input): CH343 V3, FT232H VCCD, eMMC VDDi, AK4454 / USB2512-14 VDD18, VREF*, the internal-LDO VCC of TI converters (LM5118, LM76005, TPS552892), DRV8305 AVDD / DVDD, TMS320 VDD; MX8315MC `CAP` ×2 moved uncited (declared).
  Handoff note (`kh-filings-wave12d-3.md` C): (stays open): residue names (no cite, or the name is also a supply input): CH343 V3, FT232H VCCD, eMMC VDDi, AK4454 / USB2512-14 VDD18, VREF*, the internal-LDO VCC of TI converters (LM5118, LM76005, TPS552892), DRV8305 AVDD / DVDD, TMS320 VDD; MX8315MC `CAP` ×2 moved to info uncited (no datasheet found). (C7) [harness note: Wording: no PP-001 record sits on a USB2512 / USB2514 at gate base or tip; the VDD18 errors left are AK4454 x3 and SL2.1S x4 (plus USB2524 VDDPLL18 x2). Replace 'USB2512-14 VDD18' with those names.]
  Harness check (`16113275`): units.jsonl: PP-001 error -> info 249 records / 200 u (= claim); full walk of both trees, base error -> tip info: VDDCR 75 (LAN87xx), REGN 22 (BQ24650 / BQ257xx / BQ258xx / RT9466 / MP3429), CAP 18 (MMC5983MA 9, BNO086 4, LTC6373 2, MX8315MC 2, LTC3588 1), CAP/2.5V 3 (AD9833), VR_ANA / VR_DIG / VR_PA (SX127x / SX128x), DCOUPL / DCPL* (CC1101 / CC2500 / CC2538 / CC1120), REG (DRV2605L), CH340C/E/G/K/T V3 12, CP2102N VDD 26, ADuM4160 / 3160 VDD1 / VDD2, USB3320 VDD33 4, USB2244 / USB2517 VDD18 + VDD18PLL, USB2524 VDDCR18, TPSI3050 VDDM 5, CY8C4013 VCCD 1, ATM90E32 VDD18 4. Still error at the tip, base = tip (the product's open list): CH343G / CH343P V3 5 / 4 u, FT232H VCCD 1 (perehinik), AK4454 VDD18 3 / 2 u, eMMC VDDI 8 / 8 u (EMMC5.1, THGBMNG5D1, EM32VSUKN, FEMC064G; plus MTFC VDDIM 4), VREF* many (TPS63700 14, PCM1803 VREF1/2 20, PCA9306 VREF2, DDR VREFCA/VREFDQ, ...), LM5118 VCC 2, LM76005 VCC 4, TPS552892 VCC 1, DRV8305 AVDD / DVDD 2 + 2, TMS320F28027 VDD 4. Not on the product's list and same shape (uncited): SL2.1S VDD18 / VDD33 4 + 4 / 4 u (dynamicx-circuit USB2XXX), CYPD3175 VDDD 14 / 6 u on fitted parts (hackclub reflow usb-charging-hub; 6 more went by the unfitted fix). USB2512-14 VDD18: 0 PP-001 records in the std gate at base and tip (not measurable here). **Correction to the product's remainder:** Open list: add SL2.1S `VDD18` / `VDD33` (4 + 4 errors / 4 u, dynamicx-circuit USB2XXX) and CYPD3175 `VDDD` (14 errors / 6 u, hackclub reflow) as uncited candidates; note USB2512-14 `VDD18` has no PP-001 record in the standard-profile gate (base and tip).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** three more internal-regulator pins the name list misses (`signal_detectors.py:5863`): `PMID` (V3lectronics/SPIRIT `cm5-carrier` U7.29, an error), `VDD_SNVS_CAP`, `VDD_USB_CAP` (from the product; no example read).

### KH-1403: a GND net whose power symbols carry no name is not read as ground (alocsong) (`unnamed-ground-power-symbol`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 14 `unnamed-ground-power-symbol` (the SK-P1 review)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: a GND net whose power symbols carry no name is not read as ground (alocsong); PP-001's switch rule treats the net as a rail.
 - Wave: v3.0.4 (was 12d-3).

**Harness check (`02768499`):** alocsong/6502-board crtc.kicad_sch at tip: power_symbols with lib_id power:GNDREF and net_name '' (112 instances). Their net is __unnamed_230 (U6/U3/U30/U4/U5 GND pins, U29 VSS) and is not named or read as ground. SW3 PW_ON (Switch:SW_SPDT) pin 3 is on __unnamed_230, and pin 1 on U51 VIN's net __unnamed_368. No existing KH: KH-925 is is_ground_name holes, not empty power-symbol names. Wave 12d-3 is valid, though the fix may sit with connectivity / net naming.

### KH-1402: connector-like parts typed `switch` (efogtech trackball FFC AFH34 ×4, llegoff bobuino ARDUINO_SHIELD_R3 ×1) (`connector-typed-switch`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 13 `connector-typed-switch` (the SK-P1 review, `W2/reviews/review-SK-pp001.md`)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: connector-like parts typed `switch` (efogtech trackball FFC AFH34 ×4, llegoff bobuino ARDUINO_SHIELD_R3 ×1); PP-001's power-switch rule credits a supply through them (5 records, FED by luck).
 - Wave: v3.0.4 (was 12d-3; the classify-residue task with KH-1208).

**Harness check (`02768499`):** Gate base = tip: efogtech/endgame-trackball-hardware (+@3bdcb82) AFH34-S08FIA-1H FFC on SENS.ANY.1/2, SENS.L1, SENS.R1 typed switch (8 parts / 2 u); the same part on J1/J2 is connector and on ENC.* is other. llegoff bobuino SHIELD1 ARDUINO_SHIELD_R3 typed switch (4 parts / 4 u). Cause (probe): reference letter S (SENS.R1, SHIELD1 -> switch; J9 on the same symbol -> connector). The 5 PP-001 credits (FFC x4, shield x1) come from the review census (review-SK-pp001.md:104/97/159) and were not re-measured.

### KH-1401: display modules get passive types (`classify-display-modules`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 12 `classify-display-modules` (survey C2 ask 4 + U10 Task 18)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: display modules get passive types: Gigahawk reprapdiscount_smart_controller `LCD1` typed inductor, so the freed TR-DET Q3 reads `load_type: inductive` (U10); GoodEarthWeather `DS1` NHD LCD and akhodeir `Display1` SSD1306 typed diode and credited as flyback diodes.
 - Wave: v3.0.4 (was 12d-3; the classify-residue task with KH-1208).

**Harness check (`02768499`):** Gigahawk/reprapdiscount_smart_controller display.kicad_sch and reprapdiscount_smart_controller.kicad_sch: LCD1 'Character lcd' typed inductor (reference letter L). TR-DET Q3 DMN2005K-7 load_type 'inductive' at tip; no Q3 record at base. GoodEarthWeather/myKicadProjects@e5c5bb2 N7WMN_QRP5A_buttonSelector__restore_backup_2026-08-15: DS1 NHD-0216K1Z typed diode, TR-DET Q44 flyback_diode DS1 (base = tip; 1 of 3 copies). akhodeir/Pi-Fly PCB_PCB: Display1 SSD1306 typed diode, TR-DET Q2 flyback_diode Display1 (base = tip). Probe at tip: LCD1 -> inductor, DS1 / Display1 -> diode. No existing KH.

### KH-1400: a mixlib `VPWM` simulation source on a V reference is typed `oscillator` by the library word (1 part (`vpwm-source-typed-oscillator`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 11 `vpwm-source-typed-oscillator` (C1; KH-1358 leftover)); checked by the harness at `02768499`

 - Severity: LOW.
 - Symptom: a mixlib `VPWM` simulation source on a V reference is typed `oscillator` by the library word (1 part; base = tip).
 - Wave: v3.0.4 (was 12d-3 with C1-P5; the classify-residue task with KH-1208).

**Harness check (`02768499`):** Gate base = tip: flisboac/mixlib-kicad mixlib-kicad.kicad_sch V10 value VPWM, lib mixlib-sim-vsource:VPWM, description 'Fixed PWM oscillator', typed oscillator, with an XL-DET type active_oscillator record (1 part). Probe at tip: classify_component('V10','mixlib-sim-vsource:VPWM','VPWM') = other. With description='Fixed PWM oscillator' it is oscillator. _SPICE_SOURCE_SYMBOL (classify.py:113) lists vdc/vac/vsin/vpulse/vpwl/... but not vpwm. The close-record probe (fn-cmp.txt cc(V1,'mixlib:VPWM')) passed no description and so read other. No existing KH; KH-1358 closes and names it. **Correction:** Cause: the description word 'Fixed PWM oscillator' types it, not the library word (the symbol alone reads `other`). `_SPICE_SOURCE_SYMBOL` (classify.py:113) lacks `vpwm`. Name the unit: flisboac/mixlib-kicad mixlib-kicad.kicad_sch V10, with 1 XL-DET active_oscillator record (base = tip).

**2026-12-11 addendum (Wave 12d-3, `kh-filings-wave12d-3.md` C12):** (open, v3.0.4; the classify oscillator typing): the fix-wave B1 residuals (`73e96b94`, controller ruling; fix-wave report "Concerns" 3, `W3/runs/fixwave/osc-symprobe.txt`; reach 0 by the final-BTT scan): (a) Value "25MHz" on `Custom:SiT8008` (description "1-110 MHz LVCMOS output") on an oscillator-named sheet: detected at `1974fa1d`, not at `c93d3d94` or `16113275`, because the B1 skip reads the Value only, not the symbol-name stem; (b) SiT8008 on the Altium sheet library (`rf_main-altium-import:Local Oscillator_0_SiT8008_0`): typed `oscillator` at `1974fa1d`, `ic` at `c93d3d94` and `16113275`, while XL-DET reports it again after B1: classify's override reads only the library word, never the Value. (C12) [harness note: KH-1400's title and slug are VPWM-only; widen them to 'classify's oscillator typing (VPWM description word, Value-only B1 skip, library-word override)' if this lands there.]
  Harness check (`16113275`): Target open (ISSUES.md:672), v3.0.4. Own probe: classify_component at 02768499 / 16113275: 'rf_main-altium-import:Local Oscillator_0_SiT8008_0' SiT8008BI... = oscillator -> ic; 'Custom:SiT8008' 25MHz = ic at both. XL-DET detection per W3/runs/fixwave/osc-symprobe.txt (1974fa1 / c93d3d9 / 26560d7; 16113275 changes only spice_templates.py, 26560d7 is docs). Both shapes are synthetic (no SiT8008 under these libraries in repos/), reach 0.

**2026-12-11 addendum (harness, KH-1358 close check):** two KH-1358 leftovers have no other home and land here: LoRa1280F27-TCXO ×1 and ECS-96SMF45A30 ×6 (base = tip). The title (a `VPWM` source) is narrower than this entry now is.
  Harness check (`16113275`): Typing half: esden/mcHF-kicad v0.6.3_rf_rf_lo.kicad_sch and v0.6.3_rf_rf_main.kicad_sch, U10 MCP9801 and U11 PO74G74A type oscillator -> ic, and XL-DET active_oscillator {U8, U10, U11} -> {U8} on each (-4 / 2 u); U8 SI570 stays oscillator. Corpus walk, 42,100 units base -> tip: these are the only changes to the active_oscillator reference sets and the only component type changes into or out of `oscillator`. The keyword half was closed at 12d-2 (harness check at 02768499: SKY13453 87 / 15 u -> 0, GSG-library ICs -> 0). So both halves of the title are fixed and KH-1358 can close as a whole once its named leftovers have homes. Leftovers, base = tip: BeeEvolved Kicad_bm1370.kicad_sch U? 25MHz x2 and azonenberg/starshipraider boards_old-prototypes_pmod-prbs_pmod-prbs.sch U? ASG-D-V-A-100.000MHZ x1 (duplicate refs); stanford-ssi `...LoRa1280F27-TCXO.kicad_sch` U2 LORA1280F27-TCXO x1; GSG-XTAL4PIN typed oscillator, 37 / 37 u (KH-1399, corrected); mixlib VPWM (KH-1400).

### KH-1399: 10 GSG-XTAL4PIN crystals (hackrf forks) on a legacy symbol with no pins (`pin_nets` empty) lose their wrong-kind XL-DET record (Task 19) and now have none (`legacy-crystal-no-pins`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 9 `legacy-crystal-no-pins` (survey C3)); checked by the harness at `02768499`

- Severity: LOW.
- Symptom: 10 GSG-XTAL4PIN crystals (hackrf forks) on a legacy symbol with no pins (`pin_nets` empty) lose their wrong-kind XL-DET record (Task 19) and now have none; the passive crystal path cannot see them. Separately, 11 GSG-XTAL4PIN parts typed `oscillator` keep an active_oscillator record (base = tip, probe `E/corpus-resid.txt`).
- Wave: v3.0.4 (was 12e; legacy reader).

**Harness check (`02768499`):** GSG-XTAL4PIN parts, base -> tip: crystal-typed with no pins and no pin_nets carrying an XL-DET type active_oscillator record: 10 / 10 u -> 0 (alexmfz, arsscriptum, deepin-community, greatscottgadgets hackrf, greearb hackrf-ct; 2 each). No record at tip (12 such parts have none). Oscillator-typed GSG-XTAL4PIN keeping an active_oscillator record: 37 parts / 37 u at base and tip (22 with pins, 15 pinless). The '11' is the C3 374-unit sample (corpus-resid.txt). Target written 'v3.0.4 (was 12e)': valid. **Correction:** Second sentence: corpus-wide, 37 GSG-XTAL4PIN parts / 37 u typed `oscillator` keep an active_oscillator record (22 with pins, 15 pinless; base = tip). The 11 counts only C3's census units.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`18f25997`): the 10 pinless crystals have pins and an XL-DET record. **Open:** the parts typed `oscillator` still carry `active_oscillator`; 37 parts corpus-wide (11 in the product's sample), all with 4 pins now.

### KH-1398: SK-P2 credits an IC output pin as a PP-001 source, including the part's own output feeding its own supply pin (`pp001-own-output-feeds-own-supply`)

**Severity:** LOW-MEDIUM
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 8 `pp001-own-output-feeds-own-supply` (survey V `pp001-ic-output-feeds-own-supply` + U6, merged: one rule)); checked by the harness at `02768499`

- Severity: LOW-MEDIUM (error grade, false negatives).
- Symptom: SK-P2 credits an IC output pin as a PP-001 source, including the part's own output feeding its own supply pin: Dsmannight HDD-Payload-ESC GateToFet__1 / 2 / 3 + root (IR2101 COM tied to its own LO) ×6 and immortalserg Ass-shield `ass_shield` + v2 (Si4432 VDD only through its own TX choke L23) ×4 lose true errors (kicad-cli netlist + ERC confirmed, Task 9 review I2); ctayupanta NT3H1101 VCC ← R1 0 Ω ← its own VOUT is the same shape (here the base error was false). Each guard measured on the census brings back ~30 false errors.
- Fix direction: a part's own output cannot feed its own supply pin unless the output is a supply output (`VOUT`, `power_out`) of a regulator-like part.
- Wave: 3.1.

**Harness check (`02768499`):** PP-001 base -> tip: Dsmannight/HDD-Payload-ESC GateToFet__1/2/3 1+1+1 and HDD_Payload_ESC 3 COM errors -> 0 (x6). U5 IR2101 pin 4 COM (power_in) and pin 5 LO (output) both on __unnamed_3. immortalserg/Ass-shield kicad_ass_shield.sch and kicad_v2_ass_shield.sch U7 SI4432 VDD_RF (1) / VDD_DIG (12) 2 + 2 -> 0 (x4); VDD on __unnamed_130 reaches TX (pin 2) only through L23 270 nH. The same units also lose D29.29 DVDD errors (6 records across the ass_shield / analog_mic copies); these are not named in this item. ctayupanta/NFC-PCB-KICAD9 'TARJETA DE PRESENTACION 2' has PP-001 0 at base and 0 at tip. The error existed only in lane V (task-14-report.md:37; final-VT.md:108/122). 'Each guard brings back ~30 false errors' was not re-measured. No existing KH; KH-1311 closes. **Correction:** ctayupanta clause: the NT3H1101 error was lane-V only (false). Gate base and tip have no PP-001 there: at base `0E` was unread, and at the tip Task 9's output-pin source credits U2's own VOUT. Write it as 'the same shape, where the credit is right (field-powered VOUT to VCC)', not 'the base error was false'.

### KH-1396: a resistor Value that is a manufacturer part number reads none (`resistor-order-code-value`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 6 `resistor-order-code-value` (survey V; with KH-1359)); checked by the harness at `02768499`

- Severity: LOW.
- Symptom: a resistor Value that is a manufacturer part number reads none: Yageo RC / AC / RL / RT 714 parts / 83 u (`RC0402FR-0710KL` ×177, `RL0805FR-070R25L`), Uniroyal `0603WAF1002T5E` 239 / 29, Panasonic `ERJ-3EKF1001V` 170 / 22, Bourns `CR1206-FX-1002ELF` 84 / 12, Vishay `CRCW060375R0FKEA` 73 / 12, KOA 9 / 7: ≈ 1,290 parts in ≤ 165 u (SCFormula VCU `AC0805FR-0760R4L` = 60.4 Ω).
- Notes from 12d-2: R-V2's 7 European shunts without a leading zero now read 1000× high (ligra R33 ×2, mini-motor R250 ×2, Keithley R43 / R47, ble-numpad R100) and c04022004/ble-numpad-pathfinder R6 loses its INA219 CS-DET (declared); `R1206` / `R2512` / `R18 5.1k` / `R3/R4_VAL` now read as ohms (both readings wrong, 0 in the moved set; Task 15 review); `R_05` reads 5 Ω and `R_007` 7 Ω while `R05` reads 0.05 (final-VT, reach 0).
- Fix direction: per-family decoders, each cited.
- Wave: 3.1.

**Harness check (`02768499`):** Tip parse_value -> None: RC0402FR-0710KL, RL0805FR-070R25L, 0603WAF1002T5E, ERJ-3EKF1001V, CR1206-FX-1002ELF, CRCW060375R0FKEA, AC0805FR-0760R4L. Recount (resistor values read None, by prefix): Yageo RC/AC/RL/RT 777 / 95 u (RC0402FR-0710KL x177), Uniroyal 242 / 40 u, Panasonic ERJ 183 / 27 u, Bourns CR 84 / 12 u, Vishay CRCW 79 / 13 u, KOA 9 / 7 u; total 1,374 / 155 u (claim about 1,290 / <= 165 u: within about 7 %). Notes check, base -> tip parse_value: R33 0.33 -> 33, R43 0.43 -> 43, R47 0.47 -> 47 (100x high); R250 0.25 -> 250, R100 0.1 -> 100 (1000x high). Corpus: Jana-Marie/ligra ligra_back R1/R9 'R33', Jana-Marie/mini-motor-controller R14/R15 'R250', openscopeproject/Keithley1950 R15 'R43' / R14 'R47', c04022004/ble-numpad-pathfinder numpad-test R6 'R100'. CS-DET R6+U2 INA219 present at base, gone at tip. R1206 -> 1206, R2512 -> 2512, 'R18 5.1k' -> 18, 'R3/R4_VAL' -> 3, R_05 -> 5, R_007 -> 7, R05 -> 0.05 at tip. No existing KH. **Correction:** The 7 European shunts now read 100x to 1000x high, not 1000x: R33 / R43 / R47 are 100x (33 ohm for 0.33 ohm); R250 / R100 are 1000x. Harness (KH-1296 close check), R-V2 cost not in the declared list: joaomariolago/ifsc-pi3-eletronic-load `hardware_load_load` and `hardware_load_power` R501-R504 `R10 5W` (8 parts / 2 u, emitter resistors of 2STC4468 power BJTs in an electronic load, almost certainly 0.1 Ω) now read 10 Ω (stored value only, no finding moves).

### KH-1395: 437 inductor parts / 212 u read ≥ 0.5 H: plain `600`, Würth part numbers `78438313015`, `1K`, `220 @ 100MHz, 2A`, `103` (`inductor-henry-scale-reads`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 5 `inductor-henry-scale-reads` (R-V3; Task 13 review Minor 2)); checked by the harness at `02768499`

- Severity: LOW.
- Symptom: 437 inductor parts / 212 u read ≥ 0.5 H: plain `600`, Würth part numbers `78438313015`, `1K`, `220 @ 100MHz, 2A`, `103`; and `4R7` on an inductor reads 4.7 H (base = tip). The ohm-suffix form (`220r 700mA`, KH-1365) is fixed.
- Wave: 3.1.

**Harness check (`02768499`):** Tip parse_value over every inductor in G/candidate: 437 parts / 212 u read >= 0.5 H (exact match). Top values: '600' 55 (icebreaker-fpga 47), '960mH' 48, '10/500uH' 26, 78438313015 18, '220' 16, '440' 14, '103' 13, '1K' 13. Of the 437, 54 parts / 29 u carry an explicit henry unit and read right: '960mH' x48 (jj5/kicad-bench Maxitronix 30in1), '3.3H', '1H', '39h', '1h'. Misreads: 383 parts / 183 u. Probe: parse_value('4R7', inductor) = 4.7 at base and tip; no xRy value >= 0.5 H in the corpus except one '2R2'. '220r 700mA' -> None at tip (KH-1365 fixed). FIXED.md KH-028 (ferrite values parsed as henries) closed with this exact limitation: 'rescue-library ferrite beads with generic symbol names and bare numeric values (icebreaker L1/L2 = pkl_L_Small value 600)'. **Correction:** Reach: 383 parts / 183 u misread. The 437 / 212 u figure includes 54 parts / 29 u whose henry value is written and read right (960mH x48 jj5 Maxitronix, 3.3H, 1H, 39h). Cross-reference FIXED KH-028, which closed with the plain-'600' icebreaker limitation that this KH now tracks.

### KH-1394: a resistor / capacitor / inductor Value whose number sits after a package or name field reads none (`value-in-a-later-field`)

**Severity:** LOW-MEDIUM
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 4 `value-in-a-later-field` (R-V3)); checked by the harness at `02768499`

- Severity: LOW-MEDIUM (values unread).
- Symptom: a resistor / capacitor / inductor Value whose number sits after a package or name field reads none: R 1,347 parts / 245 u, C 1,085 / 122 u, L 108 / 68 u, `C_u47` 230 / 10 u (e.g. BerkeleyLab Obsidian `R0402_4K7_1%_0.0625W_100PPM`, ConnorRigby `R_0402_10k`, perehinik `R_240r_0402_1%`, `CC0402_100NF_…`). About 2,770 parts in at most 445 u (E, union not deduplicated).
- Wave: 3.1.

**Harness check (`02768499`):** parse_value at tip -> None for R0402_4K7_1%_0.0625W_100PPM, R_0402_10k, R_240r_0402_1%, CC0402_100NF_50V, C_u47 (also None at base). Harness recount over G/candidate with the tip's parse_value. Rule: the value reads None; the first '_'/space field is not a unit-bearing number or a fit word; a later field reads with a unit. Result: R 2,047 / 234 u (R0402_-style 1,100; R_ 361; RES_ 151), C 2,514 / 161 u (Yageo-style CC0201_100NF_... 1,618) plus C_u47 230 / 10 u (exact), L 119 / 73 u. Union 4,910 parts / 361 u. A stricter rule (first field must itself read None) gives R 924 / 191 u, C 2,407, L 114 / 72 u. The filed per-type split (R 1,347 / 245 u, C 1,085 / 122 u) does not reproduce under either rule. L and C_u47 agree. Related closed KH-1297 (plain-number fields, R_100) is a different form. **Correction:** State the counting rule and use the tip recount: R about 2,000 / 234 u (R0402_<value>_... is half of it), C about 2,500 / 161 u (Yageo-style CC0201_100NF_... 1,618), L 119 / 73 u, C_u47 230 / 10 u; union about 4,900 parts in 361 u (E). The '1,347 / 1,085 / about 2,770 in at most 445 u' figures do not reproduce. Harness (KH-1296 close check): the reverse order also stays unread: shishir-dey/pcb-dev-dsPIC30F6010A (`.sch` and the `.kicad_sch`) R1 `10E,1206` / R3 `470E,1206` (4 parts / 2 u) read none while `10R,1206` reads 10.

### KH-1393: the `/` of a Microchip order code (`MCP1700T-2002E/TT`) makes the Value label-like, so the borrowed symbol's fixed voltage counts (`slash-order-code-is-label`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 3 `slash-order-code-is-label` (survey R ask 4)); checked by the harness at `02768499`

- Severity: LOW.
- Symptom: `MCP1700T-2002E/TT`: the `/` makes a Microchip order code label-like, so the AMS1117-1.5 symbol's voltage counts. jkominek sensorboard, 2 records.
- Wave: 3.1 (with `ldo-voltage-code-families-2`).

**Harness check (`02768499`):** Probe at tip: lookup_regulator_vref('MCP1700T-2002E/TT','Regulator_Linear:AMS1117-1.5') = (1.5,'fixed_suffix'); 'MCP1700T-2002E' on the same symbol = (None,''). The '/' is the trigger. Gate: jkominek/piano-conversion hardware_sensorboard-tester_sensorboard-tester.sch U3 PR-DET estimated_vout 1.5 on /5FC566FE/OP+ (base = tip). hardware_sensorboard-tester_Transimpedance.sch U3 is a PR-DET record with no output rail and no Vout. MCP1700T-2002E is a 2.0 V part. No existing KH (KH-1303 is the opposite shape). **Correction:** Reach: 1 record carries the wrong Vout (jkominek sensorboard-tester.sch U3 1.5 V on a 2.0 V part, base = tip). The Transimpedance.sch copy of U3 has no output rail and no Vout; it is not 2 records.

### KH-1392: a label Value that states no voltage on a borrowed fixed symbol lets the symbol's voltage count (`label-voltage-without-a-number`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 2 `label-voltage-without-a-number` (KH-1303 residue, R-R1)); checked by the harness at `02768499`

- Severity: LOW.
- Symptom: a label Value that states no voltage on a borrowed fixed symbol lets the symbol's voltage count: Akku-Craft `Schaltplan.kicad_sch` U8 `Amperemeter` (an ACS712) on LM2596S-5 → 5.0 on `__unnamed_53` (base = tip); zmcginty OpenTMS U8 / U9 `Non-Isolated DC-DC Converter` on `OKI-78SR-5_1.5-W36H-C` 1.5 → 5.0 on `+3V3` / `+7V5`; supermileage motor-controller UrbanMC U4 `Linear Regulator` on uA7810 → 10.0 on `+12V` (Vin `+48V`), with a TS-001 error (R-R6, declared).
- Fix direction: a Value that names no part and states no voltage gives no symbol voltage unless the symbol's own name is the Value; needs a "names a part" test the R-R1 veto avoided.
- Wave: 3.1.

**Harness check (`02768499`):** Reproduces at tip. PR-DET estimated_vout base -> tip: Akku-Craft/schematics Schaltplan.kicad_sch U8 'Amperemeter' on Regulator_Switching:LM2596S-5 5.0 -> 5.0 on __unnamed_53; zmcginty/OpenTMS ..._TMS_IGBT_And_Gate_Drive.kicad_sch U8 / U9 'Non-Isolated DC-DC Converter' on OKI-78SR-5_1.5-W36H-C 1.5 -> 5.0 on +3V3 / +7V5; supermileage/motor-controller-kicad-circuits UrbanMC-Schematic U4 'Linear Regulator' on uA7810 None -> 10.0 on +12V (input_rail +48V); thermal U4 TS-001 error 'estimated Tj 196 C' at tip, none at base. Probe lookup_regulator_vref('Amperemeter','Regulator_Switching:LM2596S-5') = (5.0,'fixed_suffix') base and tip. ISSUES.md KH-1303 (open) is titled 'a label Value that names no part lets the symbol's decoded fixed voltage count' and lists the Amperemeter record. It is the same function (_regulator_candidates / lookup_regulator_vref) and the same symptom. Note: Do not close KH-1303 and refile. Keep KH-1303 open (retarget 3.1) with an addendum: 8 of the 9 declared records are fixed (R-R1, 859f2328). Akku-Craft 'Amperemeter' stays (base = tip). New in the range from R1: zmcginty U8 / U9 (1.5 -> 5.0) and supermileage U4 (None -> 10.0, plus TS-001 Tj 196 C). Filed new under the ruled split R-R1 (KH-1303 closes with 8 of its 9 records fixed); the harness agent proposed keeping KH-1303 open instead.

### KH-1391: fixed-output order codes with no cited decoder (`ldo-voltage-code-families-2`)

**Severity:** LOW
**Discovered:** 2026-12-08, product v3.0.3 Wave 12d-2 handoff (`kh-filings-wave12d-2.md` A item 1 `ldo-voltage-code-families-2` (R-R7; the residue of KH-1302, KH-1327 and KH-1267)); checked by the harness at `02768499`

- Severity: LOW (no Vout on fixed regulators whose code no table reads).
- Symptom: fixed-output order codes with no cited decoder: MCP1700 139 / MCP1702 25 / MCP1703 81 / MCP1824 109, TLV700 109 / TLV713 21 / other TLV7xx ~266, HT75xx 49, TPS7A 197, LDK 14, LN 28 (PR-DET census, survey R ask 4); HX6306 (7 records / 2 u; no datasheet on DigiKey or LCSC); K78xx (Mornsun, ~10 records), CJ78, NJM78L, AiP78M, KA79 / NJM79 (no citable table). Probe at the tip: `K7805-1000R3`, `CJ7805`, `NJM78L05`, `AiP78M05`, `KA7905`, `HX6306` → `(None, '')` (`E/fn-cmp.txt`). On V references the same gap leaves KH-1267's parts `other`: AP7384-50, AP1231-33 ×3 (lachlanA OLINUXINO), LM3940IMP-3.3/NOPB ×4 (SOT-223, no description), TPSM861253, HT7533-1, TPS72325, LT1129 ×6.
- Fix direction: one cited decoder per family (the R1 pattern of `2bdf3b6d`); the V-reference recognizer picks them up through `_names_regulator`.
- Wave: 3.1 (with KH-1267, the same cited-decoder fix).

**Harness check (`02768499`):** Probe lookup_regulator_vref at a9d1168 and 0276849: K7805-1000R3, CJ7805, NJM78L05, AiP78M05, KA7905, HX6306, MCP1700T-3302E/TT, MCP1702T-3302E/CB, MCP1703T-3302E/CB, MCP1824T-3302E/OT, TLV70033DDCR, TLV71333PDBVR, HT7550, TPS7A0533PDBVR, LDK130M33R, LN1134A332MR -> (None,'') on both sides. PR-DET with no estimated_vout, family matched in the value or symbol name, gate base -> tip: MCP1700 139 -> 139 (126 u), MCP1702 23 -> 23, MCP1703 76 -> 72, MCP1824 109 -> 109 (25 u), TLV700 63 -> 61 (TLV70x 105 at tip: TLV700 61, TLV702 35, 703/704/705/707 9), TLV713 21 -> 19, other TLV7xx 339 -> 188 / 156 u (TLV755/757/743/733 decode at the tip), HT753+HT755 45, TPS7A 197 -> 195, LDK 14, LN 28; HX6306 7 / 2 u, K78 12 / 8 u, CJ78 3, NJM78L 1, AiP78M 1, KA79/NJM79 0. V references: classify_component(VR1, x:<part>) = other at tip for AP7384-50, AP1231-33, AP1231-2.5V(SOT23-5), LM3940IMP-3.3/NOPB, TPSM861253RDXR, HT7533-1, TPS72325, LT1129_QPACK. But lookup_regulator_vref already reads AP7384-50 5.0, AP1231-33 3.3, AP1231-2.5V 2.5, LM3940IMP-3.3/NOPB 3.3 (bare suffix). They stay other because _names_regulator (kicad_core/classify.py:173-191) accepts only regulator_vref_key / fixed_vout_is_table_code (False for a bare suffix) / is_r78_module / match_known_switching. KH-1267 stays open on these same parts (fixes-wave12d-2.md row KH-1267; filings C7). KH-1302 and KH-1327 close with their residue (HX6306; K78/CJ78/NJM78L/AiP78M/KA79) moved here, which is consistent. Wave 3.1 is valid. **Correction:** Census numbers are base figures; give the tip residue: TLV70x 105 PR-DET (TLV700 61, TLV702 35; '109' reads as the TLV70x family), other TLV7xx 188 / 156 u at the tip (339 at base; TLV755/757/743/733 now decode), MCP1703 72, HT75xx 45 (HT753 35, HT755 10). V-reference sentence: AP7384-50, AP1231-33 / -2.5V and LM3940IMP-3.3/NOPB already read a Vout from the bare suffix. They stay `other` because `_names_regulator` (classify.py:173) takes only table codes (`fixed_vout_is_table_code` is False for a bare suffix). These parts are KH-1267's open residue (C7), so keep them in one tracker: close KH-1267 into this KH, or drop the sentence here and cross-reference KH-1267.

### KH-1382: a transceiver pin alone on a named net whose label leaves the sheet (a sub-sheet read alone) now forms no bare bus, so that sheet loses its bare-bus result (`can-bare-bus-subsheet-label`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b (with KH-1474 / KH-1483)
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` B item 43 `can-bare-bus-subsheet-label` (rerev-t23 note; ledger Task 23 ruling)); checked by the harness at `a9d11680`

 - Severity: LOW (reach 0).
 - Symptom: a transceiver pin alone on a named net whose label leaves the sheet (a sub-sheet read alone) now forms no bare bus, so that sheet loses its bare-bus result. Errs toward no bus.
 - Wave: v3.0.4 (was 12d-3; user ruling B-R5, `RULINGS-12d-3.md`)

**Harness check (`a9d11680`):** Tip detector_helpers.py:193-204 `can_pin_pair` returns None when either pin net has fewer than 2 pins, with no check for a global or hierarchical label. `_detect_can_buses` (net_analysis.py:1243-1262) builds a bare bus only from `can_pin_pair`, else one placeholder (`net: 'CAN'`, no pair). A transceiver pin alone on a non-CAN-named net that leaves the sheet by a label therefore gives no bare-bus pair on a sub-sheet read alone, as stated (errs toward no bus). Reach 0 as stated (not re-measured). Related, not a duplicate: KH-735 ('a CAN transceiver with no bus nets reports nets: []').

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** moved out of 13a: 5 units move.

### KH-1381: `_CS_PIN_WORD` (Task 24) lacks `SYNC` and `~{EN}`, so a DAC whose select pin is named `SYNC` (AD5xxx) or an active-low `~{EN}` is no CS-conflict slave (`spi-cs-word-sync-en`)

**Severity:** LOW
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` B item 41 `spi-cs-word-sync-en` (rev-t24 Minor 2)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: `_CS_PIN_WORD` (Task 24) lacks `SYNC` and `~{EN}`, so a DAC whose select pin is named `SYNC` (AD5xxx) or an active-low `~{EN}` is no CS-conflict slave. `SYNC` also names clock pins, so widening needs its own census. None of the 17 dropped conflicts is this case.
 - Wave: 12d-2 or 3.1 (with KH-735 item (6)).

**Harness check (`a9d11680`):** Tip schematic/net_analysis.py:1421 `_CS_PIN_WORD = ^N?(CS|SS|NSS|CSN|CSB|NCS|SCS|SSEL|CSEL|CE)\d*N?B?$`. Probe of `_is_chip_select_pin`: '~{SYNC}' False, 'SYNC' False, '~{EN}' False, 'EN' False ('~{CS}' and 'CE' True). The 17 dropped conflicts were not re-measured. Related: KH-735 (SPI/CAN residue, item 6 is SS/CS tokens), FIXED KH-097 (CSYNC as chip select), which shows the SYNC false-positive risk the item names. Not a duplicate.

### KH-1372: ES-002's skip for a discrete diode / varistor decides its ground by name, so a `-BATT` return is not checked (`es002-discrete-ground-by-name`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` B item 32 `es002-discrete-ground-by-name` (rev-t29 Minor 2)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: ES-002's skip for a discrete diode / varistor decides its ground by name, so a `-BATT` return is not checked; Task 29(b) fixed only the ESD-IC record path (`clamp_net` classed `ground`).
 - Wave: v3.0.4 (was 12g).

**Harness check (`a9d11680`):** Tip emc/scripts/emc_rules.py:3297-3304: `clamp_is_ground` (net_classification == 'ground') is used only in the via-net match at :3316-3317. The skip guard at :3303-3304 is still `ptype in ('diode','varistor') and clamp_net and not is_emc_ground_name(clamp_net)`. Probe: is_emc_ground_name('-BATT') = False, 'GLV-' = False, 'AVSS' = False. So a discrete TVS or varistor whose ground-classed return is named -BATT is skipped and gets no ES-002 check (an under-report). Task 29 review Minor 2 says the same. Reach 0 (the review saw no corpus case; not re-measured). Not a duplicate: KH-1128 (ES-002 on devices with no ground pad) is an over-report, and KH-934 (pour vs via) is a different issue.

### KH-1368: the pin map is keyed by (reference, pin number), so two pins with one number (3,369 rows) or two parts with one reference show one net for both (`pinout-duplicate-pin-numbers`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e (stretch)
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 27 `pinout-duplicate-pin-numbers` (survey E2)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: the pin map is keyed by (reference, pin number), so two pins with one number (3,369 rows) or two parts with one reference show one net for both. Check for an existing id first (KH-483 covers the shared-reference half).
 - Wave: v3.0.4 (was 12e).

**Harness check (`a9d11680`):** Wave asked: 12e. Code: TIP/kicad_core/netquery.py:12-15 pin_net keyed by (component, pin_number). ic_pin_analysis rows with a repeated pin_number: base 3,369 / 582 u, tip 3,369 / 582 u (exact). The 'two parts with one reference' half is KH-483 (open: 'unannotated duplicate references collapse in the detector context'); KH-1136 (KiCad 11 stacked-pin notation) is different. **Correction:** Scope the new KH to repeated pin numbers on one symbol (3,369 pinout rows / 582 u); the two-parts-one-reference half is KH-483 (addendum there, as section C already does for U?/R?/#FLG?).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`01279957`): stage 1, stacked pins count as one contact. Corrected size: 3,902 groups, 19,154 rows, 582 units; 658 groups on different nets. **Open:** stage 2 (v3.0.5), re-key of the pin map (3.1; `netquery.py:15`).

### KH-1366: legacy labels that hold `/` are split by the 13 direct `rsplit("/")` sites and, behind a sheet name, by string-only `net_leaf` callers (`legacy-label-slash-readers`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 25 `legacy-label-slash-readers` (survey E2)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: legacy labels that hold `/` are split by the 13 direct `rsplit("/")` sites and, behind a sheet name, by string-only `net_leaf` callers: `GND/11.6A` not ground (2 u), `TDIS/GND` listed as a power rail (4 u), one SPI bus record. The whole fix is KH-1017's wide form (renames 2,435 nets on 328 legacy units).
 - Wave: v3.0.4 (was 12e; the direct `rsplit` readers see the wide form since Wave 12h `5487f6cb`; the emc and `is_ground_name` sites remain).

**Harness check (`a9d11680`):** Wave asked: 12e (or 12h with KH-1017's wide form). Tip: 1bitsquared/1b2-adapter-collection ti_20pin_50mil_jtag_smd v1.0a/b/c/d (4 u) net 'TDIS/GND' in statistics.power_rails (voltage null) and net_classification ground; lachlanA/eagle-to-kicad PX4FMUv2.4.sch and PX4FMUv2.4_SS_12.sch (2 u) 'GND/11.6A' net_classification signal, not in power_rails (not ground). Same at base. rsplit('/') sites in skills/*/scripts at tip: 16 (12 under kicad/scripts, 2 of them not net names: project_config.py:523, export_issues.py:799), consistent with ~13 net readers. Related KH-1017 (open, retag 12h): its net_leaf helper is a different code path; the item's 'whole fix is KH-1017's wide form' means they could share one fix, but KH-1017 does not cover the direct rsplit readers. Not a duplicate.

**2026-12-13 addendum (Wave 12h, `5487f6cb`, stays open; target v3.0.4):** partial, stays open → v3.0.4 (ledger R8-M1; the plan listed it under "close at gate", the ledger overrides)
  Product check: TDIS/GND gone from `power_rails` on the 4 1bitsquared units (probe 14). Open: `emc_rules.py:124-127` / `:107` `is_emc_ground_name` unescapes before the last-`/` split; and (probe 14) `is_ground_name` (`kicad_core/netnames.py:453-467`, via `shown_leaf`) still classifies `TDIS{slash}GND` as `ground` (base the same). Addendum in `kh-filings-wave12h.md` C.
  Handoff note (`kh-filings-wave12h.md` C): (partial, stays open, v3.0.4, L117 R8-M1): with KH-1017's wide form the direct `rsplit("/")` readers see `TDIS{slash}GND` whole, and TDIS/GND left `power_rails` on the 4 1bitsquared units. Still open: `emc_rules.py:124-127` and `:107` `is_emc_ground_name` unescape before splitting at the last `/` (`TDIS{slash}GND`, `/Sheet/SENSE{slash}VSS` read as ground in emc; 0 verdict changes over the 2,435 renamed nets); and the schematic `is_ground_name` (`kicad_core/netnames.py:453-467`, via `shown_leaf`) still classifies `TDIS{slash}GND` as `ground` (`design_analysis.net_classification`, base and tip; probe 14 in `H/close/fixes-probes.md`).
  Harness check (`a7ede805`): KH-1366: Direct '/'-split sites at tip (rsplit/rpartition): netnames.py:16 (net_leaf), :33 (shown_leaf), :593; net_analysis.py:352, :1661; emc_rules.py:128; spice_templates.py:796, :907, :959 (+ non-net project_config.py:523, export_issues.py:801, hierarchy/reader/bom uuid paths). With KH-1017's wide form these see 'TDIS{slash}GND' whole. Fixed: TDIS/GND no longer in power_rails (4 u), GND/11.6A ground in net_classification (2 u). Still open (code probe, base = tip): emc_rules.py:125 unescape_string then :127-128 rsplit in is_emc_ground_name: 'TDIS{slash}GND' -> True, '/Sheet/SENSE{slash}VSS' -> True, and 'GND{slash}11.6A' -> False (the reverse error at the same site); emc_rules.py:108 _is_power_or_ground: net_leaf(unescape_string(name)); netnames.py:467 is_ground_name via shown_leaf: 'TDIS{slash}GND' -> ground (gate: design_analysis.net_classification ground on the 4 1bitsquared units at base and tip; the net holds only P1.4). The KH symptom's 'one SPI bus record' was not located: PX4 SPIEXT chip_select_count 3 / 2 unchanged base -> tip. KH-1366 addendum: TDIS/GND out of power_rails on the 4 1bitsquared units; emc and is_ground_name sites still misread (probe above). **Harness correction:** KH-1366: Cite the a7ede805 lines: emc_rules.py:108 and :125-128 (the :107 / :124-127 numbers are 688378fb; 009d7c92 shifted them by one). Add: is_emc_ground_name reads 'GND{slash}11.6A' as not ground (it splits the unescaped 'GND/11.6A' to '11.6A'). KH-1366 addendum: Lines at a7ede805: emc_rules.py:108 and :125-128 (not :107 / :124-127). Add GND{slash}11.6A -> is_emc_ground_name False to the open list.

### KH-1364: RC pairing takes a resistor into an IC input with a capacitor on its source side (about 30 % of 28 read) (`rcdet-series-input-resistor`)

**Severity:** LOW
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 20 `rcdet-series-input-resistor` (survey L2)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: RC pairing takes a resistor into an IC input with a capacitor on its source side (about 30 % of 28 read). It would surface if the D7 resistors were freed (they stay claimed).
 - Wave: 12d-2 or 3.1.

**Harness check (`a9d11680`):** Wave asked: 12d-2 or 3.1. Latent at the tip, not visible in any output: TIP/signal_detectors.py:495-499 drop_series_input_pairs runs after detect_rc_filters (pipeline.py:460), so the series-input resistors stay claimed and RC pairing never sees them (as the item says). The '~30 % of 28 read' figure comes from the survey's A/B with the alt diff (oracle-scripts/L2/alt-divider-drop-frees-resistors.diff) and was not re-run here. No existing KH (KH-1315 closes in 12d).

**2026-12-08 addendum (Wave 12d-2, `kh-filings-wave12d-2.md` C9):** 18 of the 58 RC-DET records freed by Task 24 (resistors from dividers whose other leg is unfitted) pair a resistor with a capacitor that shares only the resistor's driven or supply end (+2 borderline, torvalds; list in `W2/reports/task-24-report.md` concern 3; base shape FormantKO R5 / C2); ~17 SPICE `rc_filter` benches pass on these non-filters. Declared known-false in `d1-rcdet-freed`. (C9)
  Harness check (`02768499`): D units-dnp-all on the gate: RC-DET records added at tip whose resistor sat in a base VD-DET with an unfitted part = 58 / 28 u (Gloeidraad 8, bread-modular 8 + 8 pinned copy, BehrensG ADC7177 6, GoodEarthWeather 6 + 6 pinned copy, Desval27/FormantKO 3, greatscottgadgets misc 3, HELIOS 2, RespiraWorks 2, bike-front-light 2, torvalds 1590A 2, dragonlock2 1, greatfet 1). FormantKO STEREOMIX x3 add R15/C2 where the base already had R5/C2 (the 'base shape'). The 18-doubtful split is the task-24 report's hand read (FormantKO 3, Gloeidraad 8, GoodEarthWeather 6, solarFRAM 1); not re-read record by record. The ~17 SPICE rc_filter benches are not in the gate (not checked). Note: task-24-report lists torvalds 1590A x2 among the 40 real filters while known-false calls them '+2 borderline'.

**2026-12-08 addendum (harness, KH-1297 close check):** the 8 RC-DET records KH-1297's fix restores on plan44 p44ttngw (`p44ttngw-kicad_p44ttngw.sch` R11-R14 `49.9_1%` with C10 / C11) and pixelboard (`electronics_controlboard_controlboard.sch` R1-R4 with C6 / C7) are Ethernet termination networks (49.9 Ω on TX± / RX± to a centre node with 100 nF to GND), read as 31.9 kHz filters. Another RC-DET pairing of a non-filter; no other open KH covers termination networks.

### KH-1361: the LC detector reports only shunt-capacitor filters (`lcdet-other-topologies`)

**Severity:** LOW
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 17 `lcdet-other-topologies` (survey L2; rulings L2-1; rev-t39 M1, M4)); checked by the harness at `a9d11680`

 - Severity: LOW (info records lost or wrong).
 - Symptom: the LC detector reports only shunt-capacitor filters. Since 12d it stops listing (known false negatives): balanced filters with equal inductors, series-C / shunt-L high-pass sections, series resonators, band-switched tanks (the cap reaches ground through a switching diode or relay contact); and grounds the predicates do not read: SPICE net `0`, `G_Batt` (ISSUIUC drone_power ×3), `HGND_Z` (oihdesigns Micro-DMM ×4), `Earth(chassis)` (henrysg1 solar-car-dcdc ×2, `is_earth_name` rejects it), `BATT+` (cester-ino OTTO ×2), bec5 `-9` / `-24`; damped shunt caps (~10-15).
 - Also: a balanced pair is reported at 1/(2π√(LC)) per inductor, √2 above the differential corner 1/(2π√(2LC)).
 - Declared wrong adds that this KH carries: bec5-group/pid-controller `power_power.sch` L4 / L5 / L9 + C16 (net `0`, 3) and L8 + C16 (√2 high); weak sense-line adds rover-mppt L1 + C6, DavidRajchman SmartMPPT ×2 L1 + C42.
 - Reach: E ~280 real networks (100-700) among the 5,301 removals (L2 review ~5 %).
 - Fix direction: a topology field (shunt / series / balanced / tank), net `0` as ground.
 - Wave: **3.1**.

**Harness check (`a9d11680`):** Wave asked: 3.1. bec5-group/pid-controller power_power.sch LC-DET added at tip: L4/L5/L8/L9 (10uH, one end on net '0') + C16 (330uF, net 0 to +9) at 2770.5 Hz (4 adds; kept from base: L4/L5/L8/L9/L15 + C14). Removals spot: henrysg1 DCDC unit 8 -> 4, oihdesigns IsoOpAmpShield 5 -> 1 (HGND_Z x4). KH-1241 (cap far node) closes in 12d; KH-1317 closes; no duplicate.

### KH-1359: 378 crystal records carry the frequency only in an MPN code that is not read (`X322512MSB4SI`, `XRCGB25M000F3A16R0`, `7M-25.000MAAJ-T`) (`crystal-mpn-frequency-code`)

**Severity:** LOW
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 15 `crystal-mpn-frequency-code` (survey L1; roadmap)); checked by the harness at `a9d11680`

 - Severity: LOW.
 - Symptom: 378 crystal records carry the frequency only in an MPN code that is not read (`X322512MSB4SI`, `XRCGB25M000F3A16R0`, `7M-25.000MAAJ-T`).
 - Wave: 3.1 roadmap.

**Harness check (`a9d11680`):** Wave asked: 3.1 roadmap. Tip XL-DET with frequency null on crystal (non-active) records: 1,696 (all causes). The 3 named MPNs all read null at tip: X322512MSB4SI 25 records (e.g. ArthorH/ModuCard-OrangePie Audio Codec X1), XRCGB25M000F3A16R0 14 (ben5049 cm5-carrier 1000base-t1-phy Y8001), 7M-25.000MAAJ-T 9 (EPFLXplore Power_HW Y1101). The 378 figure needs an MPN-code oracle and was not re-measured. No existing KH.

### KH-1350: `net_classifications` is built from PR-001 / PR-003 / PR-004 findings (`schematic/pipeline.py:285-300`) (`net-class-from-protocol-findings`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 5 `net-class-from-protocol-findings` (survey B headline 2; ruling B-5)); checked by the harness at `a9d11680`

- Severity: LOW.
- Symptom: `net_classifications` is built from PR-001 / PR-003 / PR-004 findings (`schematic/pipeline.py:285-300`): a net is classed `i2c` / `can` only while such a finding exists, and cross NR-001 / DP-005 (`cross_analysis.py:197`, `:1239`) read it.
- Reach in 12d: `b4-netclass-cross` −56 / +22, DP-005 ran → skipped on 2 u; `b3-jumper-netclass` −46 / 23 u.
- Wave: **v3.0.4 (was 12g)** (with DP-005).

**Harness check (`a9d11680`):** Wave asked: 12g (with DP-005). Code: TIP/schematic/pipeline.py:285-300 builds net_classifications i2c/can/usb only from PR-001/PR-003/PR-004 findings; readers TIP/cross_analysis.py:197 (_get_net_classification) and :1239 (DP-005 diff nets). Corpus (top-level net_classifications, source=protocol_detection): base 6,545 (i2c 2,072 / can 852 / usb 3,621) -> tip 6,465 (i2c 2,026 / can 818 / usb 3,621); per unit -102 removed / +22 added on 49 u = the item's -56 (b4) + -46 (b3) / +22 exactly. DP-005 ran->skipped not re-checked. No existing KH.

**2026-12-08 addendum (Wave 12d-2, `kh-filings-wave12d-2.md` C2):** V's lost cross DP-005: sirboard SirNanoV2 "D+/D- length mismatch 0.4 mm" (a real check). With `27e` read (Task 14), PR-004 "missing series resistor" goes, and with it the USB net class built from that failure finding (`schematic/pipeline.py` ~:299); 11 units lose a `net_classifications` entry (USB / CAN). (C2)
  Harness check (`02768499`): sirboard/SirNano `SirNanoV2_SirNanoV2.sch`: PR-004 'D+/D- missing series resistor' 2 -> 0 (R1/R2 `27e`), net_classifications D+/D- usb (source protocol_detection) removed. Cross DP-005 is not in the gate (PCB plain mode, no tracks): re-run here with the tip analyze_pcb.py --full on the PCB + each side's cross_analysis.py on the gate schematic snap: base 'Diff pair D+/D-: length mismatch 0.4mm (6%)' (ran, 1 item), tip skipped 'no differential pairs classified in schematic net_classifications'. Corpus: units losing a usb/can net_classifications entry base -> tip = 11 u / 26 entries (Asapgiri kbb-keyboard x8, ConnorRigby GD32-Devboard x2, sirboard x1); 0 added. Code at tip schematic/pipeline.py:286-301 (PR-004 -> usb at :298-301).

**2026-12-11 addendum (Wave 12d-3 filing `net-class-usb-from-ic-pins` (v3.0.4), `kh-filings-wave12d-3.md` B item 3, folded in by the harness: this KH already covers it):**
A `usb` / differential net class that came only from a PR-004 / protocol record on an unfitted connector is lost when the connector is skipped, although the pair still reaches the IC: chatelao `USB_DP` / `USB_DM` (U1701 through a jumper); the same shape on 19 of the 31 `net_classifications` units, including 4 of the 5 cross DP-005 units (`schematic/pipeline.py` ~:286-301; Task 6 review, L167, L189).
  Harness check (`16113275`): chatelao/xDuinoRail-Decoder kicad_xDuinoRailShield_mcu / _mcu_rp2040-onboard / _rp2040-proto / _xDuinoRail-Debug: net_classifications USB_DP / USB_DM usb (source protocol_detection, from PR-004 on J1701 / J201, dnp) base -> none at tip. Gate-wide: 30 u lose a protocol-derived class base -> tip, 16 of them because the base PR-003 / PR-004 record named a part unfitted at the tip (14 usb: chatelao x4, Mage KiABOM x2, alexian79 simpleCarrier x2, everedero asynth2osc x2, Glaubinator Radio-Telescope x2 (J6 off-board), cedarhacks HIDMorph, obsilab Quanta75; 2 can: Dodokamel2005 EPS- U1002 MCP2562FD dnp); the other 14 are i2c with no PR record (other cause). Same order as the filing's 19 of 31. Code at tip schematic/pipeline.py:286-301 = the mechanism of KH-1350 (open, v3.0.4: net_classifications built from PR-001 / PR-003 / PR-004 findings), whose 2026-12-08 addendum (12d-2 C2) already records this shape (PR-004 goes -> usb class lost, 11 u). Target v3.0.4 = KH-1350's. Note: File as a KH-1350 addendum: Wave 12d-3 Task 6 skips PR-004 on unfitted connectors, so the usb class built from it goes while the pair still reaches the IC: 16 u at the gate (14 usb incl. chatelao J1701 / J201 x4, 2 can Dodokamel2005 U1002).

### KH-1348: VM-001 compares only over-voltage (`vih-vs-drive-level`)

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 3 `vih-vs-drive-level` (ruling M1-8; the M2 review; KH-1080's VIH branch)); checked by the harness at `a9d11680`

- Severity: MEDIUM (right "add a level shifter" advice lost on 142 nets).
- Symptom: VM-001 compares only over-voltage. A 3.3 V (or 5 V) output into a 5 V (or 9 V) CMOS-threshold input (74HC, 74AHC, CD4000), or a 3.3 V pull-up on a 5 V part with a 0.7·VDD input threshold, is not judged against the input's VIH.
- Evidence: `O/M1/underdrive-142.tsv` (142 driver removals / 38 u, 14 % of the `logic_5v_input` kind; all removed by Task 3); the M2 review's 2 true I2C removals; ieb/CanDiagnose `CAN-TX` (3.3 V into a 5 V TXD, worded as over-voltage; declared).
- Fix direction: a warning when the driver's VOH (or the pull-up rail) is below the reader's VIH; part thresholds by family (not 0.7 × VCC for TTL-level gate-driver inputs, KH-1080).
- Wave: v3.0.4 (was 12d-3); the harness keeps it open after the 12d-3 gate.

**Harness check (`a9d11680`):** Wave asked: 12d-2. Code: TIP/validation_detectors.py:998-1040: v_max is taken from drivers only and the check runs only when min(readers) < v_max, so a low driver into a higher-VIH reader is never judged (the VOH<VIH warning branch at :1029-1038 only covers v_max above the reader). underdrive-142.tsv: 141 of 142 rows (38 u) have VM-001 at base and none at tip (one row is a duplicate net). ieb/CanDiagnose pcb_ESP32CanBoard.sch CAN-TX (U1 ESP32Dev GPIO23 bidirectional -> U102 TJA1050 TXD input): no VM-001 at base, tip 'Net CAN-TX: 5.0V / 3.3V ... The 5.0V output may exceed the 3.3V input' (the over-voltage wording on an under-drive net, as declared). Related KH-1080 (open; gate-driver input as driver; its fix direction mentions the VIH branch only for gate drivers) - distinct, the new KH is the general under-drive rule.

**2026-12-11 addendum (Wave 12d-3, `421d5859` + `9d8135c8`; the product closes it, the harness keeps it open; target v3.0.4 (was 12d-3)):** the under-drive warning for logic-family readers is fixed; the KH's non-logic-part half and the CAN-TX wording are not.
  Product disposition: close. An under-drive warning when the driver's level is below the reader's VIH, by logic family (cited rows; ruling R-M4): VM-001 +157 warnings / 41 u (after the Task 23 fix round). Of the 141 distinct nets on the 12d oracle list (`underdrive-142.tsv`), 115 / 22 u carry a VM-001 record at the tip; the 26 without one (listed in `E/probe-out-extra.txt`) include survey M's named leftovers (ESP32-DevKitC driving 74HC595 at OxeBots ×3 → `module-io-level`; 89Mods SN74LV1T34 into 74HC74 → `shifted-net-underdrive`; MC14504 level shifter ×2, a 4067 channel pin ×2, flypie HC74 at 3.3 V: right to leave out).
  Harness check (`16113275`): Fixed half: VM-001 warnings 0 -> 157 / 41 u (base has 0 VM-001 warnings; content-paired adds = 157 / 41 u, the product's count). underdrive-142.tsv: 141 distinct nets, 115 / 22 u carry a VM-001 warning at the tip, 26 without (the same 26 as E/probe-out-extra.txt; spot-read 8: Binary-Kitchen mosi = Nano now read at 5 V, flypie SCREENX0+1 = no driver on the net, SCFormula HEF4071 = LM358 at 12 V into a 12 V gate, boscoverysat LS_SELECT = Nano A7 at 5 V, clubrobot PF4 = NUCLEO pin typed input, jblang ~{BANK} = AVR PF0 on VDD 5 V, kmahabeer = all at 3.3 V: right to leave out). Not fixed: (a) the KH's second symptom, 'a 3.3 V pull-up on a 5 V part with a 0.7*VDD input threshold' (the M2 review's 2 true I2C nets): MissouriMRDT/Science_Board_Hardware Science_Board_Science_Board.kicad_sch I2C1_SDA / SCL into a PCA9685 at +5V and OLIMEX/iCE40-DIO ICE40-DIO_Rev_A.sch UEXT SDA / SCL into an MCP47A1 at +5V: 0 VM-001 records at base and at tip. The VIH table (_VIH_CMOS / _VIH_TTL / _VIH_4000, validation_detectors.py:1051-1053) holds logic families only. (b) ieb/CanDiagnose pcb_ESP32CanBoard.sch CAN-TX: still an error at the tip with the over-voltage wording ('The 5.0V output may exceed the 3.3V input absolute maximum'), base = tip; 3.3 V ESP32 GPIO23 into a TJA1050 TXD at 5 V (legacy symbol types no output, TJA1050 not in the VIH table). Neither (a) nor (b) is named in the close row, the known-false file or kh-filings-wave12d-3.md. **Remainder:** Fixed: under-drive warning for logic-family readers (74HC / AHC / AC / VHC / LV / LVC, HCT-class, CD4000): +157 warnings / 41 u; 115 of the 141 oracle nets / 22 u. Open (move to a new KH or keep here): a 3.3 V drive or pull-up into a non-logic 5 V part whose VIH is 0.7*VDD is not judged (MissouriMRDT Science_Board I2C1_SDA / SCL into PCA9685 at +5V; OLIMEX iCE40-DIO UEXT SDA / SCL into MCP47A1 at +5V: 0 records base and tip); ieb/CanDiagnose CAN-TX keeps its error with the over-voltage wording (3.3 V into a TJA1050 TXD at 5 V). (c) The new VIH table applies 0.7 × VCC at every supply (`_family_vih`): the TI sheets give 74LVC VIH 2.0 V at 3-3.6 V (0.7 × VCC only at 4.5-5.5 V) and 74HC 1.5 V at 2 V, so a 2.5 V driver into a 3.3 V LVC input is warned (constants check: Families read as VIH = 0.7 x VCC. PDF on disk: 74LVC = TI SN74LVC1G125 Recommended Operating Conditions, VIH = 0.7 x VCC at VCC 4.5-5.5 V (SCES223T on disk, datasheets/SN74LVC1G125-34b4e23d.pdf; code cites SCES223U, the product's U excerpt has the same row). Product excerpts only (W3/oracle-scripts/M/datasheets): 74HC = SN74HC04 SCLS078H §6.3 VIH 1.5 / 3.15 / 4.2 V at 2 / 4.5 / 6 V; 74AHC = SN74AH…).

**2026-12-11 addendum (moved from KH-1469, closed as not reproduced):** Schmitt inputs are judged at 0.7 · VCC, not VT+; cited VT+ rows exist only for `74LVC1G(17|57|58|97|98|99)`. This is part of the open per-part VIH half. Reach unmeasured.

**2026-12-18 addendum (GitHub #76.3, `kh-filings-triage.md` C; remainder (b); target stays v3.0.4):** at the tip a typed `input` of a symbol that types no output keeps driving (`test_vm001_endpoints.DriverPins.test_symbol_that_types_every_pin_input_keeps_its_finding`), so 3.3 V into such a 5 V part is still the over-voltage error: 238 errors / 78 u (141 / 54 in the reporter's shape). 14 read: 11 inputs by function, 2 a real output typed `input` (74hct125d `3Y`, one design in two forks), 1 unclear. Proposed rule for the survey: in `cannot_drive`, an `input` pin does not drive when another part on the net has a typed driver. Rulings 2026-12-18 (user): keep known-VIH at warning (157 / 41 u stay warnings); no unknown-VIH warning (+2,003 nets / 483 u of the kind Wave 12d removed). `test_validation_w4.LoadSwitchFamilyEnable.test_gpio_into_an_mcu_enable_is_still_checked` and `test_a_buck_describing_light_load_switching_is_not_a_load_switch` assert `error` and pass only because their 5 V part types no output: re-rule them with the fix. Evidence `G/runs/i76/claim3_class.json`, `modes_report.py`. The three tests exist at `a7ede805` (`tools/tests/test_vm001_endpoints.py:92`, `tools/tests/test_validation_w4.py:351` / `:355`). Related: KH-1527 (`vm001-bidirectional-pulled-to-lower-rail`) (the over-voltage wording on I2C nets pulled to the lower rail; remainder (a) is their VIH side).

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 3: an MCU output into a 5 V part).
- bluerobotics/ping-dev-kit SD0 / SD1: U1501 / U1502 EPC23104 type no output pin, so their `input` STB pin counts as a 5 V driver against STM32H563 PG2 / PG3. This is remainder (b) of the 2026-12-18 addendum.
- It is not under-driven either. The EPC23104 datasheet gives "3.3 V or 5 V CMOS input logic levels" (p1), VSTB_H 2.4 V (p4) and STB abs max 5.5 V (p3).

### KH-1347: the cross-domain pass (`schematic/net_analysis.py:569-577` `_rails_voltage_compatible`, `:544-566` `_get_io_domains_for_refs`) does not use VM-001's … (`crossdomain-driver-pins`)

**Severity:** LOW-MEDIUM
**Discovered:** 2026-11-24, product v3.0.3 Wave 12d handoff (`kh-filings-wave12d.md` A item 2 `crossdomain-driver-pins` (survey M1; **widened** by final-V Minor 1)); checked by the harness at `a9d11680`

- Severity: LOW-MEDIUM (`needs_level_shifter` disagrees with VM-001).
- Symptom: the cross-domain pass (`schematic/net_analysis.py:569-577` `_rails_voltage_compatible`, `:544-566` `_get_io_domains_for_refs`) does not use VM-001's endpoint and supply model: the driver rule, analog-switch channels, supply-named endpoints, the I/O supply pin, VIN-class inputs dropped, per-unit banks. It still pairs `io_rails`, else every power rail, by set overlap.
- Reach (integrated, final-V): 3,868 nets / 823 u lose their VM-001 and keep `needs_level_shifter: true` (the survey's 3,254 / 721 u for the driver rule alone + ~614 / ~100 u from the supply model, switches and supply-named pins). 15 nets the other way: a VM-001 error while the flag says false (gk977246 Openmower_Brushed `cur_charge`: the PicoW's VSYS 5 V puts it on the INA139's rail by overlap; also Radar_xm125 ×4, menelaos, Oxikit, carte; Polyg ×8 declared). The flag did not move on these nets (same value at base).
- Fix direction: one endpoint and supply model for both passes. It moves the flag on thousands of nets.
- Wave: 3.1 (or a dedicated 12d-2 task with its own census).

**Harness check (`a9d11680`):** Wave asked: 3.1 (or dedicated 12d-2 task). Code at tip matches: TIP/schematic/net_analysis.py:546-566 _get_io_domains_for_refs (io_rails else all power rails), :569-577 _rails_voltage_compatible (set overlap). Corpus both trees, schematic: nets with VM-001 at base, no VM-001 at tip, needs_level_shifter true at tip = 3,868 nets / 823 u (exact). Other way (VM-001 new at tip, flag false at base and tip) = 15 nets / 6 u: Polyg v2 boards + boards_1 x8 (LRCLK/MCLK/SCLK/SDATA), Radar_xm125 x4 (CH340-*), menelaos _save, Oxikit Oxy-out, gk977246 Openmower cur_charge (spot-checked: cds needs_level_shifter false base and tip, ics U1/U17, domains +3.3VA/+5V/vin; tip VM-001 '5.0V / 3.3V'). No 'carte' unit is in that set. Total tip VM-001-with-flag-false = 105 nets / 43 u (90 pre-existing at base). KH-1036 (PG exemption, same pass divergence) closes in 12d; not a duplicate. **Correction:** Drop 'carte' from the 15-net list: the 15 nets / 6 u are Polyg x8, Radar_xm125 x4, menelaos, Oxikit, Openmower. Note that 105 nets / 43 u carry VM-001 with the flag false at the tip in total (15 new in 12d).

**2026-12-18 addendum (GitHub #76, `kh-filings-triage.md` C; target stays 3.1):** 729 `needs_level_shifter: true` rows / 71 u have a sink array on the net (712 / 69 u are two-IC nets; 4 read, each true only because COM sits on the relay rail, VM-001 silent). GitHub #76 also reports that the table takes a dual-supply translator as compatible with both sides; at the tip the two passes agree on a correctly wired translator. A port wired to the wrong side is silent in both (no pin-to-side map; 3.1).

### KH-1336: the SPICE regulator_feedback `out_adj` record reports `vfb_V` as the ADJ voltage while the delta is OUT-ADJ against Vref (`spice-out-adj-vfb-presentation`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 54 `spice-out-adj-vfb-presentation`); checked by the harness at `ea5f7fd1`

 - Symptom: the SPICE regulator_feedback `out_adj` record reports `vfb_V` as the ADJ voltage while the delta is OUT-ADJ against Vref. Jaxc Magna U803 LM350 shows `vfb_V` 1.25 beside a 200 % delta (the fail itself is true). Presentation only, pre-existing.
 - Evidence: `X/task-33-report.md`.

**Harness check (`ea5f7fd1`):** spice_results.py:809/818 report vfb_V as V(ADJ) while :849-852 compute the delta from Vin - V(ADJ) for out_adj. No spice output in D to check Jaxc U803 numbers; code matches the statement.

### KH-1334: RS-001's wording split (`signal_detectors.py:5301`) finds power symbols by a `#` reference prefix (`power-symbol-identified-two-ways`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 52 `power-symbol-identified-two-ways`); checked by the harness at `ea5f7fd1`

 - Symptom: RS-001's wording split (`signal_detectors.py:5301`) finds power symbols by a `#` reference prefix; the PWR_FLAG audit finds them by `type == "power_symbol"`. A power symbol whose reference does not start with `#` counts in RS-001 as a part's power input ("carries power_in pins", deterministic). Pre-existing.
 - Fix direction: test the component type in RS-001 too (12j predicate consolidation).
 - Evidence: `D/reviews/final-S.md` M3.

**Harness check (`ea5f7fd1`):** signal_detectors.py:5309-5311 part_power_in excludes components whose ref starts with '#'; audits.py:139 uses type == 'power_symbol'. This is the residue of the KH-1024 close (b58da404 keyed the fix on the '#' prefix); cite KH-1024 in the filing. Note: Line :5311 (part_power_in filter), not :5301.

### KH-1325: a `<v>_NEG` / `<v>_POS` or `<word>-<v>` / `<word>+<v>` pair can name the two terminals of one input, not a split supply (`neg-pos-terminal-names`)

**Severity:** LOW
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 41 `neg-pos-terminal-names`); checked by the harness at `ea5f7fd1`

 - Symptom: a `<v>_NEG` / `<v>_POS` or `<word>-<v>` / `<word>+<v>` pair can name the two terminals of one input, not a split supply.
   - mfkiwl/KiwiSDR_PCB `kiwi.sch` and `kiwi.BeagleBone.sch` `5V_NEG` is the DC jack's GND / GNDBK return before a choke; it reads +5 (as at base) because the `_NEG` / `_POS` form was dropped (ledger ruling).
   - ExoFlex-Inc/Electrique `CNC-12V` beside `CNC+12V` reads −12 in `split_rail_voltages` (a connector return; not a rail, so no output moves).
   - `V10N` / `V10P` would read ±10 (reach 0).
 - Fix considered: a negative half carrying a ground-named connector pin is a return (needs pin data in `split_rail_voltages`). Waited.
 - Evidence: `X/task-35-report.md` concern 1; `D/reviews/task-35-review.md` M-3, M-4.

**Harness check (`ea5f7fd1`):** Probe at ea5f7fd1: split_rail_voltages(['CNC-12V','CNC+12V']) = {'CNC-12V': -12.0}; ['5V_NEG','5V_POS'] = {} and parse_voltage_from_net_name('5V_NEG') = 5.0 (KiwiSDR ruling); ['V10N','V10P'] = +/-10. Residue of the KH-967 close.

**2026-12-08 (Wave 12d-2 move, target 3.1):** moves whole to 3.1 (ruling R-R5).
  Handoff note (`kh-filings-wave12d-2.md` C): KH-1325 (R-R5: KiwiSDR `5V_NEG` rail_voltages +5.0 on 2 u stays); KH-1231 (C2: needs a new NPN / PNP field; no new keys in 3.0.3). (C16)
  Harness check (`02768499`): Ruling R-R5 in W2/RULINGS-12d-2.md §1 R ('KH-1325 -> 3.1'). Gate: mfkiwl/KiwiSDR_PCB `KiwiSDR_kiwi.sch` and `KiwiSDR_kiwi.BeagleBone.sch` rail_voltages 5V_NEG 5.0 / 5V_POS 5.0 at base and tip (2 u). Code probe kicad_core/netnames.py at base and tip: split_rail_voltages(['CNC-12V','CNC+12V']) = {'CNC-12V': -12.0}; (['5V_NEG','5V_POS']) = {}; (['V10N','V10P']) = +/-10; parse_voltage_from_net_name('5V_NEG') = 5.0. No commit in the range touches it.

### KH-1324: the power budget's per-IC default currents inflate rail loads, which 12c's thermal and TW-001 now read (`budget-per-ic-default-current`)

**Severity:** LOW
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 40 `budget-per-ic-default-current`); checked by the harness at `ea5f7fd1`

 - Symptom: the power budget's per-IC default currents inflate rail loads, which 12c's thermal and TW-001 now read:
   - tengigabytes/MokyaLora `VCC_1V8` at 0.9 A from 8 ICs budgeted 120 mA each (7 of Task 31's 35 TW-001 adds rest on such inflation);
   - Bulion/MIDI2PWMv2 U35, mahmoud-elghamry thermo40 U402, jumpstarter-dev dutlink U2 thermal errors (flat 10 / 50 mA);
   - the TW-001 max-of-both measurement (KH-1083 addendum): Duet3D Duet2 785 mA (ATSAM4E8E + 74HC125 + 74HCT02 at 250 mA), Churrosoft OpenEFI 13 sensor-connector symbols at 80 mA (1,065 mA), espena doorbell 74LVC2G14 / DS3231M at 200 mA.
 - Evidence: ledger Tasks 30, 31, 39; `D/patches/tw001-budget-fix.patch`.

**Harness check (`ea5f7fd1`):** tengigabytes/MokyaLora hardware_kicad_MokyaLora.kicad_sch power_budget VCC_1V8 = 900 mA, 8 ICs: 7 x 120 (IM69D130, APS6404L, W25Q128JW, TESEO-LIV3FL, LPS22HH, LSM6DSV16X, LIS2MDL) + RP2350B 60. Not KH-1083 (cap proxy) nor KH-432; other examples not re-checked.

**2026-12-08 (Wave 12d-2 move, target 3.1):** moves whole to 3.1 (ruling D-R4); nothing changed in the range.
  Handoff note (`kh-filings-wave12d-2.md` C): 12,361 / 4,973 u take their current from a keyword found only in the library nickname (199 A above the 10 mA default; about 324 A in total) ... parkside-adapter 100W-Bick `buckboost_ic` sub-sheet U3 PR-DET current 0.023 -> 0.1 A (on the root `Parkside-100W-Brick` sheet, C27 100 nF stays and the current goes 0.023 -> 0.001 A) ... (C4, as reworded by the harness check)
  Harness check (`02768499`): Ruling D-R4 in W2/RULINGS-12d-2.md §1 D ('KH-1324 -> 3.1', ruled 'all as recommended'). Symptom at the tip: tengigabytes/MokyaLora hardware_kicad_MokyaLora.kicad_sch power_budget VCC_1V8 = 900 mA from 8 ICs (7 x 120 mA from the `MokyaLora` nickname 'lora', RP2350B 60) at base and tip, identical. The ic_current_estimates table and the 10 mA default (schematic/system_analyses.py:1646 at tip) are unchanged in 8991649f..02768499; the only budget change, a39d1b1b (KH-1305), charges ESD arrays 0.005 mA and drops unfitted ICs. Gate base -> tip: budget IC loads 78,690 -> 78,075, at 10 mA 58,080 -> 57,450.

### KH-1309: our net-level `no_connect` on multi-pin nets does not match KiCad's grouping (`pwrflag-no-connect-grouping`)

**Severity:** LOW
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 22 `pwrflag-no-connect-grouping`); checked by the harness at `ea5f7fd1`

 - Symptom: our net-level `no_connect` on multi-pin nets does not match KiCad's grouping. kicad-cli 10.0.8 still flags 18 of the survey's 49 checkable no-connect nets (e.g. BerkeleyLab Obsidian `+3V3_USB`, BeeMS `+3.3V` / `GND`, CM5 carriers `GND`). The audit therefore skips per pin (−16 / 12 units, not −50), and non-rail no-connect nets stay unreported (16 multi-pin adds held back). KiCad master's `erc.cpp` skips any net with a no-connect subgraph, yet 10.0.8 flags these; cause not identified.
 - Evidence: `X/task-26-report.md` concern 1.

**Harness check (`ea5f7fd1`):** audits.py:149-176 at ea5f7fd1 matches: non-rail no_connect nets skipped, rail NC nets still checked, NC power_in pins skipped per pin. Obsidian +3V3_USB (no_connect, 21 pins) still warns on the root unit (1 base, 1 tip). kicad-cli 18/49 not re-run. Near KH-738 (ERC NC-suppression residue) but different surface (pwr_flag audit); keep separate.

**2026-11-24 (Wave 12d move):** moves whole to 3.1 with its cause recorded (ruling E1-4); nothing changed in the range.
  Cause (`kh-filings-wave12d.md` C): (move to 3.1): record the cause (survey E1 §D): KiCad drops the `m_no_connect` of an absorbed sub-net (`CONNECTION_SUBGRAPH::Absorb`, `connection_graph.cpp:500-535`; dropped at `:2375`; net map rebuilt at `:2795-2803`); which sub-net survives follows item order in the file (`O/E1/synth_nc3.py`). Agreement: non-rail root nets KiCad 0 / ours 0; rail root nets ours 25, KiCad 12 (precision 0.48, recall 1.00); sub-sheets alone ours 0, KiCad 7.
  Harness check (`a9d11680`): KiCad 10.0.7 source (kicad-happy docs/audit/06-kicad-conformance/reference/kicad-10.0.7-eeschema/connection_graph.cpp): CONNECTION_SUBGRAPH::Absorb :502-535 moves items via AddItem (:539-550), which never sets m_no_connect (set only at :1631, :1693, :1705); absorbed subgraphs dropped at :2374-2378 (std::erase_if m_absorbed); net maps rebuilt from survivors at :2795-2803. Reran D/oracle-scripts/E1/synth_nc3.py against the tip tree with kicad-cli 10.0.8: main-first gives no_connect_connected and no drive error, nc-first gives power_pin_not_driven and no NC record, same at x = 40 and 120; three islands with the NC on island 0 / 1 / 2 all give no_connect_connected; our pwr_flag_warnings flag +3V3 in all 7 cases. Agreement from D/oracle-scripts/E1/cmp1309.json (98 nets / 80 u): non-rail root 46 nets, KiCad 0 / ours 0; rail root 25 warned, KiCad 12 (0.48 / 1.00); sub-sheet 27 nets, ours 0, KiCad 7. No change in the range: audit_pwr_flags untouched (git diff f88a78e7..a9d11680 audits.py touches only audit_datasheet_coverage); gate pwr_flag_warnings on no_connect nets 25 -> 25, 0 units differ.

### KH-1307: `detect_sub_sheet` (`schematic/reader.py:1445`) reads two kinds of sub-sheet as roots (`sub-sheet-read-as-root`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` B item 20 `sub-sheet-read-as-root`); checked by the harness at `ea5f7fd1`

 - Symptom: `detect_sub_sheet` (`schematic/reader.py:1445`) reads two kinds of sub-sheet as roots:
   - KiCad 6 sub-sheets saved with `symbol_instances` (williamweatherholtz/kicad_subs `DRV602_3V3.kicad_sch`);
   - leaf sheets with only global labels and no same-stem `.kicad_pro` (NexusGPT openring `ring_controls.kicad_sch`, KiCad 10).
   So `standalone_sheet` is False there, and the PWR_FLAG audit warns on nets that leave the sheet.
 - Reach: ~148 units / 450 adds from files another sheet names as a Sheetfile; 171 on labelled nets; ≥ 5 / 14 sampled not flagged by root ERC.
 - Fix considered: fix the detection. Waited: it moves `hierarchy_warning` output (out of scope).
 - Evidence: `D/reviews/task-26-review.md` I-1.

**Harness check (`ea5f7fd1`):** detect_sub_sheet probe at ea5f7fd1 (schematic/reader.py:1445): kicad_subs/DRV602_3V3.kicad_sch (version 20211123, has symbol_instances, 18 hier labels, named as Sheetfile by RN52_.kicad_sch) -> False (root, tier 1); pwr_flag_warnings 0 -> 3 (3V3, GND, __unnamed_2). openring live ring/ring_controls.kicad_sch -> True (sub-sheet: ring.kicad_pro in the dir, tier 3) and gets 0 warnings; only the evidence copies with NO .kicad_pro in their dir read root: evidence/v7/before/ring_controls and pcb/evidence/r3/before/sch/ring_controls (2 warnings each: GND, VBAT). Not in ISSUES/FIXED; residue of the KH-459 close. **Correction:** Kind 2 is a leaf sheet in a directory with no .kicad_pro at all (tier 5 default); a different-stem .kicad_pro already makes tier 3 say sub-sheet. Example: NexusGPT openring evidence copies design/ecad/ring/evidence/v7/before/ring_controls.kicad_sch and ring/pcb/evidence/r3/before/sch/ring_controls.kicad_sch (GND, VBAT); the live ring/ring_controls.kicad_sch is read as a sub-sheet. Also tier 1's docstring says 'KiCad 7+ roots always have symbol_instances', but it is a KiCad 6 key that a reusable sub-sheet saved as root also keeps.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`48aa44bd`); reach 143 units, `pwr_flag_warnings` -222. **Open:** `DRV602_3V3` (its user names it through `../subs/`, the corpus folder is `kicad_subs`) and openring `evidence/v7/before` (no schematic beside it uses it).

### KH-1295: a primary-side or shield return is read as a supply rail, so its IC return pins get "missing decoupling" (`primary-return-rail`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` A item 8 `primary-return-rail`); checked by the harness at `ea5f7fd1`

- Symptom: a primary-side or shield return is read as a supply rail, so its IC return pins get "missing decoupling".
  - SimMonitor `-Vin` (REC5A primary 0 V): 3 adds + 2 changes;
  - AnotherMike KiCadBlocks Si3402 `VNEG` / `VNEG_EP` (PoE PD primary return): 4;
  - Gherkin netdaq `ETH_SHIELD`: 1 change.
  All are declared known-false in `d2-exposed-ground-rails`. Before 12c, the Y-cap across the barrier made them look decoupled.
- Also: Earth used as circuit ground (0xPolybit LM7805 VI ×2 via a 1k bleeder to Earth; outcome right; rev-t24).
- Reach: base 492 / 173 units carry "missing decoupling on Earth" (KH-925 earth addendum count); 12c adds 26 / changes 3.
- Fix considered: none in 12c: G2 keeps Earth out of grounds (R6). → 12j.
- Evidence: `D/surveys/survey-D.md`; `X/task-18-report.md` d2-exposed-ground-rails.

**Harness check (`ea5f7fd1`):** corpus base vs tip: Demetrius-Ross/SimMonitor board_MKIV / signal-board / legacy optocoupler / Mk2: base already has DO-DET 'IC U2 missing decoupling on -Vin' on signal-board and 'Decoupling coverage on -Vin' elsewhere; tip turns board_MKIV and legacy_schematic_vers into 'IC U2 missing decoupling on -Vin'. AnotherMike-exe/KiCadBlocks Si3402 units: base 'Decoupling coverage on VNEG' -> tip 'IC U1/U2/U5 missing decoupling on VNEG' (4 units). Gherkin ETH_SHIELD not checked. KH-1093 (Y-cap) closed in 12c; KH-1090 is COM; not a duplicate of KH-925 (Earth names).

### KH-1294: `spice_results.py:745` `evaluate_decoupling` always writes `model_note` "generic ESR + parasitic L …", even when the bench took ESR / ESL from `pdn_impedance` (`decoupling-bench-model-note`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` A item 7 `decoupling-bench-model-note` (12g)); checked by the harness at `ea5f7fd1`

- Symptom: `spice_results.py:745` `evaluate_decoupling` always writes `model_note` "generic ESR + parasitic L …", even when the bench took ESR / ESL from `pdn_impedance`. It moves `model_note` on most decoupling sims.
- Waited: 12g, with KH-716.
- Evidence: `D/surveys/survey-D.md`.

**Harness check (`ea5f7fd1`):** spice_results.py:745 evaluate_decoupling hard-codes result['model_note'] = 'generic ESR + parasitic L from self-resonant frequency' (ea5f7fd1); the bench template computes the real note at spice_templates.py:1461-1467 ('ESR/ESL from pdn_impedance ...' / mixed / estimated) and only writes it into the netlist comment (:1472). Not a duplicate: KH-1003 (closed) covered the netlist note; KH-716 is presence-only criteria. **Correction:** Say: the decoupling result record's model_note is a constant 'generic ESR + parasitic L from self-resonant frequency' even when the bench took ESR / ESL from pdn_impedance (the template's own note, spice_templates.py:1461-1467, reaches only the netlist comment). A fix would change model_note on every decoupling record whose caps come from pdn_impedance. ('It moves model_note on most decoupling sims' reads as a current movement.)

### KH-1289: in some legacy `.sch` files every ground symbol sits on its own `__unnamed` net, and no net is named GND: Sierra-Lobo revA-proto (#GND0124), 4ms … (`legacy-stranded-power-symbol`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12e
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` A item 2 `legacy-stranded-power-symbol` (12e)); checked by the harness at `ea5f7fd1`

- Symptom: in some legacy `.sch` files every ground symbol sits on its own `__unnamed` net, and no net is named GND: Sierra-Lobo revA-proto (#GND0124), 4ms openventilator (`#U$` refs), LibreSolar mppt-2420-hc, GeeWizWow Jalapeno, eez-open. 12c's evidence rule (G2-1) makes those nets ground, but their naming stays wrong (910 stranded evidence nets, rev-t8).
- Addendum case, a ground symbol on the wrong net: ISSUIUC/ISS-PCB `archive_TARS-MK2_COTS.sch` places #PWR03 (GND) on `TM_POWER_POSITIVE` (KiCad's COTS.net: A2.1 + J9.1), so the battery positive reads ground and gets a 0 V key (declared known-false, 1 unit).
- Reach: ~37 union units + E ~53.
- Fix considered: none in 12c; needs the legacy reader. Check against the corpus `.net` files.
- Evidence: `D/surveys/survey-G2.md` ask 4; `D/reviews/task-8-review.md` I1.

**Harness check (`ea5f7fd1`):** Reproduced the mechanism: Sierra-Lobo/mainboard-hardware revA-proto_mainboard.sch has 71 __unnamed nets carrying a #GND symbol pin, its KiCad 6 twin revA-proto_mainboard.kicad_sch 0; LibreSolar/mppt-2420-hc kicad_dcdc.sch 10 and kicad_power-supply.sch 13 such nets and no GND-named net. But Sierra-Lobo's legacy units DO have a GND net (116 pins on mainboard.sch), and #GND0124 sits on the label-named '/61D3502C/SW_COM' with SW200.2, not on an __unnamed net. GeeWizWow/Jalapeno matrix/logos/underglow.sch: 0 such nets (other Jalapeno units not checked). Addendum case confirmed: ISSUIUC/ISS-PCB archive_TARS-MK2_COTS.sch TM_POWER_POSITIVE = A2.1 (POSITIVE) + #PWR03.1 (GND), rail_voltages TM_POWER_POSITIVE 0. No existing KH covers it (KH-1073/1031/879 are other legacy reader gaps). **Correction:** Say 'in some legacy .sch files many ground symbols each sit on their own __unnamed net (Sierra-Lobo revA-proto mainboard.sch 71 such nets beside a 116-pin GND net; the .kicad_sch twin has 0; LibreSolar mppt-2420-hc kicad_dcdc.sch 10 with no GND-named net)'. Drop 'no net is named GND' as a general statement. #GND0124 sits on the label net /61D3502C/SW_COM (a ground symbol on a labelled switch net: the item-3 / TARS-MK2 shape), not on an unnamed net.

**Ruling 2026-12-22 (v3.0.4):** (R3) a legacy sub-sheet analysed alone reads its folder project's cache library only if that project's root sheet references it. 2,780 units / 67,448 parts / 439 repos.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`18f25997`, `e2887d1a`). Two mechanisms: the project cache and the symbol's origin. Fixed: Sierra-Lobo, LibreSolar mppt-2420-hc, eez-open `r1B2`. **Open:** GeeWizWow Jalapeno (its cause is KH-1638); ISSUIUC TARS-MK2 COTS (#PWR03 on `TM_POWER_POSITIVE`); six eez-open units by stranded nets: `r1B1` 137, I/O connectors 38, TFT 31, Ethernet_PHY 23, STM32F7_MCU 23, SDRAM 22, which wait for a rule on a symbol-table definition no cache backs.

### KH-1288: signal tails that R6 did not name still read as rails (`power-name-signal-tail-residue`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**Discovered:** 2026-11-19, product v3.0.3 Wave 12c handoff (`kh-filings-wave12c.md` A item 1 `power-name-signal-tail-residue`); checked by the harness at `ea5f7fd1`

- Symptom: signal tails that R6 did not name still read as rails: `PWR_BUT` 40, `PWR_BUTTON` 20, `PWR_BTN` 11, `PWR_KEY` 14, `PWR_HOLD` 15, `PWR_WAKEUP` / `WKUP` 19, `VBAT_ALRT` 43, `5V_SCL` / `SDA` 44, `VBUS_INHIBIT` 15, `VIN_UVLO` 10, efuse pin nets `ITIMER` / `DVDT` / `ILM` / `PGTH` 72, `10V_ADC` / `32V_ADC` ESP32 taps 20 (about 330 unit-nets, almost all without power pins; survey P ask 3).
- Exposed in 12c (declared known-false):
  - P-notation switch and status nodes: daisho `V1P1_SW` / `V1P2_SW` / `V1P8_SW` / `V1P8_PH` (10 rail values), drewsum `POS1P2_PGOOD_VREG` (2), Lucas-Poulos `V1P8_SEL` (2 + VD-004 ×2), Gherkin netdaq `V3P3_VIN` (3 rail values + 6 VD-004: it is the buck input at ~5 V);
  - names read as pull-up rails: Duet3D Duet2 `5venjump` (2 units), kmahabeer `3V3_~{SHDN}` / `28V_~{SHDN}` (4 records, 2 units);
  - descriptive spaced phrases (P-R3's 5-8 % share): `2.5v unbuffered`, `12V AC (L)`, `vout AND potentiometer…`, `5v to 3v3`, `3.3V PIN`, `120VAC H` / `N` (~6 RS-001 / DO-DET). AC-mains names (`120VAC H/N`, `12V AC (L)`) also deserve a mains-name rule;
  - names right by rule but carrying a supply pin: `VIN_DIV` (underglow2 ×2, 1 true DO-DET lost) and `12V_SENSED` (berkeleyauv).
- Also: annegautham `P*P*V_VCC` LMR33610 bias-pin nets read the name literally (2.0 / 8.0 / 3.0 → 1.2 / 1.8 / 3.3; wrong before and after, 12 records). `cross_analysis.py:29` keeps its own `RAIL_SIGNAL_SUFFIXES` copy, so `VBAT_ADC` / `5V_FAULT` still read as power there (rev-t3 deferred; the 12j retire-the-copies item).
- Fix considered: widen the tail words. Waited: R6 named its words, and widening removes ~330 unit-nets unmeasured (P-R5).
- Evidence: `D/surveys/survey-P.md` ask 3; `X/task-3-report.md` concerns 3; `X/task-5-report.md`; `X/task-27-report.md` concern 1; `X/task-35-report.md` known-false.
- Wave: v3.0.4 (was 12j with R7), or a later 3.0.3 name wave.

**Harness check (`ea5f7fd1`):** is_power_net_name at ea5f7fd1 (base 7ed10f3 same): PWR_BUT/PWR_BUTTON/PWR_BTN/PWR_KEY/PWR_HOLD/PWR_WAKEUP/PWR_WKUP/VBAT_ALRT/5V_SCL/5V_SDA/VBUS_INHIBIT/VIN_UVLO/10V_ADC/32V_ADC True both sides. 12c exposures: V1P1_SW/V1P8_PH/V1P8_SEL/V3P3_VIN/POS1P2_PGOOD_VREG parse_voltage None -> 1.1/1.8/1.8/3.3/1.2 (P-notation, new in range); spaced phrases '2.5v unbuffered','12V AC (L)','5v to 3v3','3.3V PIN','120VAC H' is_power False -> True; VIN_DIV/12V_SENSED True -> False. BUT efuse pin nets: bare ITIMER/DVDT/PGTH and the corpus forms SENSOR_POWER_AUX_DVDT, /power-in/DVDT are is_power_net_name False on both sides, and a scan of 60 tip units carrying them finds no RS-001/DO-DET/rail_voltages entry on those nets (only VD-DET/NT-001 records). 3V3_~{SHDN} is power True at base, False at tip (its pull-up-rail reading comes from the 3.3 V name parse, not the rail predicate). Not a duplicate: KH-717 (a) (the six named suffixes) is closed by 12c and KH-1139 is the glued no-underscore branch. **Correction:** Drop 'efuse pin nets ITIMER / DVDT / ILM / PGTH 72' from the tail list (not power names on either side; their reach must come from another path, not measured) or say how they read as rails; say kmahabeer 3V3_~{SHDN} / 28V_~{SHDN} are no longer power names at tip and read as pull-up rails through the name voltage (3.3 / 28). Note the P-notation and spaced-phrase cases are new in the range (name readers widened by 12c). Related: KH-717 (b)/(c), KH-1139.

**2026-12-11 addendum (harness; moved from KH-1458 on the product's correction):** 74th 74TH-G070-USB_Power_Adapter U1 CH217K `EN#` on `PWR_SW` reads `always_on` with `en_driven_by` = `PWR_SW`, because `is_power_net_name("PWR_SW")` is True and the dependency takes the power-net branch. `PWR_SW` is SW1's switch node, not a rail. Added by Wave 12d-3 Task 9 (`f63565ae`); reach 1; not declared in `known-false-wave12d-3.md`.
  Harness check (`16113275`): `kicad_core/netnames.py` `is_power_net_name('PWR_SW')` True (`'PWR_VBUS'` True too). `--no-hierarchy` run: `PWR_SW` = C3.1, Q1.1 G, U1.4 `EN#`, SW1.1 B, SW1.4 E; `PWR_VBUS` = Q1.3 D, U1.6 VIN, JP2.2, D2.1 K, SW1.3 A, SW1.6 D; power_sequencing `EN#` en_source always_on, en_driven_by `PWR_SW`.

### KH-1283: KiCad 5 Edge.Cuts arc with a near-zero sweep reads as a zero-length arc; KiCad makes it a full circle

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H9`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/reader.py:236-248` (`_legacy_arc_points`), at `de28149d`.
**Symptom:** kb_snak `snak_30.kicad_pcb:6219-6221` (`angle -0.0000032`); the upgrade writes 360° arcs, and PM-002 adds TP1.
**Reach:** 16 arcs in 5 boards.

**KH-NEW-H10 (LOW, or a KH-1129 addendum): an undefined bus alias used as a `{X}` group label**
On the alias-stripped 007785, KiCad joins M25 with S30 and V20 in `/Registers/HSIZE`; we don't. 1 lane unit; corpus reach unknown. To settle, use a kicad-cli fixture.

**KH-1129 addendum:** reach is now 40 non-empty `schematic.bus_aliases` projects (not 2). 22 of them use project-only aliases on ≥ 20250925 sheets (heuristic). Fixture confirmed: `wavenumber-eng/kicad_monkey/tests/cases/project_bus_alias_hierarchy` (2 kicad-cli nets → 4 of ours, +2 false NT-001).

**KH-1050 addendum:** apply the same predicate to PM-002. The H2 fix otherwise adds 204 false PM-002 errors on KiKit / mousebite footprints and 19 on net-less NPTH footprints (prototype, 62 boards).

**KH-687 addendum:** the pin *number* `~` → `""` half (`sch_io_kicad_sexpr_parser.cpp:2172`). It accounts for 5 of the 16 "KiCad same, partition moves" lane units (AlexCAB ×3, Churrosoft, gregdavill). R13 should name it.

**TH-NEW (harness): `lane_oracle.py` reports `kicad_same` where the netlist is blind**
`regression/netlist_oracle.py:38-40` `NODE_RE` needs a non-empty pin, so every `(pin "")` node is dropped (jotego: all 4 units vacuous, while KiCad's netlist really changed by 24-30 nets). The board netlist also omits `on_board no` symbols (baldengineer, chatelao: 0 nets). Fix: accept `(pin "")` and key such nodes by `pinfunction`, and mark units whose KiCad netlist has 0 nodes, or drops symbols our output has, as `oracle_blind` rather than `kicad_same`.
**Harness check (`7ed10f3e`):** pcb/reader.py:236-249 _legacy_arc_points: angle -3.2e-6 gives start = mid = end; snak_30.kicad_pcb:6219-6221 hold three such Edge.Cuts arcs (-2.87e-6, -1.23e-6, -3.20e-6).

### KH-1282: PM-002 / PM-001 truncation keeps file-order ties

**Severity:** LOW (output depends on footprint order)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H8`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/assembly.py:531, :554` (`[:20]`), `:433, :551` (`[:50]`), at `de28149d`.
**Symptom:** thpoll83 poly_kb keeps 20 different 0.18 mm references after the upgrade re-sorts footprints. Seen on 6 lane units.
**Reach:** 1,402 outputs at the PM-002 cap, 253 at the PM-001 cap. Fix: a deterministic tie-break.
**Harness check (`7ed10f3e`):** pcb/assembly.py:433 sorts overlaps by overlap_mm2 only and :531 edge_close by edge_clearance_mm only; truncations [:50] :551 and [:20] :554. Related, not dup: KH-957 (PM-001 pair layer chosen by file order).

### KH-1281: KiCad 5 overbar notation `~X~` in board net names is not converted to `~{X}`

**Severity:** LOW (names; misses active-low readings)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H7`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/reader.py` net table / pads / texts (no conversion), at `de28149d`. KiCad: `pcb_io_kicad_sexpr_parser.cpp:331-334`.
**Symptom:** `/LVL_~SHDN~` (UAH-IREC); 1:1 renames on 5 lane units.
**Reach (static):** 566 boards / 251 repos / 3,777 names. Check the schematic side (< 20210606 and legacy `.sch`) in the same task.
**Harness check (`7ed10f3e`):** No overbar conversion anywhere in the candidate's PCB reader (grep 'overbar' finds only pin-name helpers); classify.py:27-30 expects ~{...}. No dup.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (open): schematic side, 8 legacy names / 6 u keep KiCad 5 overbar notation `~CS~/CFG3` (tommag Farfadet ×2, dabridgham QSIC ×2, dabridgham wirewrap, ohdsp ADAU1966), so the chip-select word is not seen; no output moves today (no SPI bus on those units). KiCad converts `~X~` on import (T8-C1).
  Harness check (`a7ede805`): Gate tip names: tommag Farfadet_hardware Farfadet_stepper_driver_TMC5130 and Farfadet_XLR_extension '~CS~{slash}CFG3'; dabridgham QSIC-verilog board-smt_io and board-smt_qsic 'SD0_~CS~{slash}CD' + 'SD1_~CS~{slash}CD'; board-wirewrap_proto '~CS~{slash}CD'; ohdsp DAC-ADAU1966 KiCad_ADAU1966.sch '~SS~{slash}ADDR0' = 8 names / 6 u; bus_analysis.spi empty on all 6. KiCad converts on import (kicad-src sch_io_kicad_legacy.cpp:600, :1117 ConvertToNewOverbarNotation). **Harness note:** Repo name: the 3 dabridgham units are in dabridgham/QSIC-verilog (board-smt_io, board-smt_qsic, board-wirewrap_proto), not 'QSIC x2 + wirewrap'.

### KH-1280: NPTH pads, aperture (non-copper) pads and non-copper zones keep their nets; KiCad clears them on load

**Severity:** MEDIUM (false RT-001 / TS-DET)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H5`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/reader.py:447-539` (pads), `:1288-1292` (zones); RT-001 at `pcb/routing.py:44-67`; at `de28149d`. KiCad: `pad.cpp:1602-1605`, `pcb_io_kicad_sexpr_parser.cpp:7997-8002, :10358`, `connectivity_algo.cpp:145`.
**Symptom:** Secalot BGA balls (copper + mask-only + paste-only pads on one net) give `Unrouted net … (3 pads)` ×96/99; MountingHole NPTH pads on GND give `Unrouted net GND (6 pads)`; `B.Mask` zones with a net give TS-DET.
**Reach (static):** aperture 252 boards / 69,149 pads; NPTH 63 / 317; non-copper zones ≥ 252 / 2,159. Prototype (pads only): 26 boards, RT-001 −220 nets, 0 added, 89 pad-count rewordings.
**Fix:** no number and no net for NPTH and aperture pads; no net for non-copper zones.
**Harness check (`7ed10f3e`):** pcb/routing.py:36-41 counts every pad with net_number > 0 for RT-001; reader keeps nets on np_thru_hole and non-copper pads (:514 only adds NPTH copper props). KH-417 (fixed) and KH-156 are different. No open dup.

### KH-1279: legacy bare `locked` before an `fp_text` / `gr_text` value is read as the text

**Severity:** LOW-MEDIUM (wrong references)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H3`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/reader.py:392, 394, 1752, 1811, 2084` (+ `gr_text` at `:1710, :1727`), at `de28149d`. KiCad: `pcb_io_kicad_sexpr_parser.cpp:4625-4630`.
**Symptom:** `(fp_text reference locked "RV7")` gives the reference `locked` (adeboni synth, freznel10 Chunky2040); horychen dimensions read `"locked"`.
**Reach (measured):** 58 boards / 46 repos; 76 references, 35 values and 161 user texts. The prototype changes findings on 17 boards (renames; CP-002 −12 net).
**Fix:** skip the token. Budget: renames.

**KH-590 addendum (H4): signed-integer KiCad 10 net names are taken as net ids**
`_net_id("+12")` = 12 (`pcb/reader.py:286-289`, pads `:538-539`), and `-12` passes the `lstrip("-").isdigit()` tests (`:855, :878, :1084, :1202, :1413`). Native corpus case: `cristobalcuevas/Kicad@be9ed64/HornSystem/MainBoard.kicad_pcb`, where the 54 `+5` segments are reported on `+5V` (64 tracks). Corpus: 5 KiCad 10 boards / 2 repos (`+5` ×4, `0` ×1). Upgrade lane: 11 horychen boards (CC-DET −10, RT-001 and TS-DET moves). The KH-590 fix has to treat every ≥ 20251028 `(net X)` as a name, signed or not.
**Harness check (`7ed10f3e`):** pcb/reader.py:386-394 takes ft[2] as the text; adeboni math-camp-synth synth.kicad_pcb has 6 '(fp_text reference locked' and the baseline output has 6 footprints with reference 'locked' ('No opposite-layer copper under locked'). No dup.

### KH-1278: `outline_loops` closes a chain before extending it; near-coincident Edge.Cuts ends make the outline depend on edge order

**Severity:** MEDIUM (bbox fallback on panels; results change when KiCad re-sorts)
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (Track H survey `survey-H-lane-triage.md` section 3, `KH-NEW-H2`; ruled RULINGS-12b section 4); checked by the harness at `7ed10f3e`
**File:** `skills/kicad/scripts/pcb/geometry.py:245-262` (closure test at `:254` precedes `_nearest`), at `de28149d`. KiCad: `convert_shape_list_to_polygon.cpp:936-962`.
**Symptom:** the KiKit LED BAr Panel (tab ends 0.002 mm apart) gives None on file order and 31 loops after the upgrade's re-sort; KiCad's area is 5,964.714 mm² either way.
**Reach (measured):** 62 boards / 42 repos differ between the current and an extend-first prototype. The prototype is KiCad-exact on 35, wrong on 1 (pwm-esc-littlebee), and 21 boards have no KiCad outline at all. PM-002 net +300 on 35 boards, including 223 false adds on mousebite or net-less NPTH footprints (needs the KH-1050 predicate on PM-002).
**Fix:** port KiCad's chaining (available-first, both directions, consumed → reject). Oracle: `kicad-cli pcb export stats` area.
**Harness check (`7ed10f3e`):** pcb/geometry.py:252-262 at 7ed10f3: closure test (:254) runs before _nearest and the chain grows only from the tail. ISSUES 'outline_loops' hit is the EMC area KH, not this.

**2026-12-13 addendum (Wave 12h filing `outline-short-segment-chaining` (Task 3, T3-KH2; pre-existing), `kh-filings-wave12h.md` B item 7, folded in by the harness: this KH already covers it):**
A segment shorter than the chaining epsilon is left over after its loop closes without it, and the outline reads as not closing. Repro: idank corne-light (copy), efogtech dongle (width 17.997 → KiCad's 31.997 with Task 3's first commit).
  Harness check (`a7ede805`): Gate pcb plain tip: idank keyboards corne-light copy (148 Edge.Cuts lines shorter than 0.01 mm) and efogtech dongle (2): outline_loops returns None at the tip. The cause is KH-1278's mechanism, still present at the tip: pcb/geometry.py:267-270 tests closure (gap <= eps) before _nearest, so a chain closes before it takes the short segment, which is then left over and cannot close. 4f84bce3 changed only the nm arithmetic and growth from both ends. KiCad extends first and tests closure only when no shape is available (convert_shape_list_to_polygon.cpp:927-972). In a scratch copy of the tip's outline_loops, swapping to extend-first closes both: dongle 1 loop, 31.997 x 12.0; corne-light copy 48 loops, 275.508 x 105.595. The product records never mention KH-1278. Note: File as an addendum to KH-1278 (outline_loops closes a chain before extending it) with these two repros; not a new KH.

### KH-1274: NC pins count toward the `ic_with_internal_regulator` pin ratio (`signal_detectors.py`)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 71 `internal-regulator-ratio-counts-nc-pins`); checked by the harness at `7ed10f3e`

- Symptom: NC pins count toward the `ic_with_internal_regulator` pin ratio (`signal_detectors.py`). LM2574HVM-5.0 (SO-14, 8 NC; RobertPHeller CommonMCULCCBoard) lands as `ic_with_internal_regulator`, so it has no switching frequency and no SW-001; LM2675-5-WSON-16 (acastles91 x3) stays there too, so Task 22's 260 kHz never applies.
- Reach: 4 units (pre-existing logic exposed by the switch-output rule).
- Evidence: `D/reviews/final-R.md` M5.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** signal_detectors.py:2218-2228 counts every pin (NC included) in total_pins. acastles91 LM2675-5-WSON-16 x3 is ic_with_internal_regulator at base. But RobertPHeller CommonMCULCCBoard U? (LM2574N-3.3 on LM2574HVM-5.0, SO-14) is switching 52 kHz in a --no-hierarchy run of PowerSupply.sch; it turns ic_with_internal_regulator only in the hierarchical root run, where it shares 'U?' with TCAN332DR and ic_pins (keyed by ref + pin number) collide. **Correction:** Drop the RobertPHeller case (that one is KH-483 unannotated-duplicate merging, not NC pins: VIN/OUT/FB = 3 of 14 passes the 20 % test on its own). Reach is the 3 acastles91 units.

### KH-1271: a diode named by a TVS series (`SMF5.0A`, `SM6T...`, `P4KE...`) or described "TVS" is a TVS for PD-DET, EP-AUD, EG-001 and UC-002, but not for the diff-pair …

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 68 `protection-part-tvs-diode`); checked by the harness at `7ed10f3e`

- Symptom: a diode named by a TVS series (`SMF5.0A`, `SM6T...`, `P4KE...`) or described "TVS" is a TVS for PD-DET, EP-AUD, EG-001 and UC-002, but not for the diff-pair ESD check, which uses `detector_helpers.is_protection_part` (`_PROTECTION_KEYWORDS` only). The Task 9 commit subject ("recognised the same way by every protection check") over-claims; the CHANGELOG bullet is scoped correctly.
- Fix direction: `is_protection_part` accepts `is_tvs_diode` for diodes. Output-changing on diff-pair records. Related: item 8.
- Evidence: `D/reviews/final-P.md` Minor 7.
- Wave: 12d.

**Harness check (`7ed10f3e`):** detector_helpers.py:175-197 is_protection_part matches only _PROTECTION_KEYWORDS (no _TVS_FAMILIES, no description words), while is_tvs_diode (:412) has both. Related KH-733 (diff-pair ESD over-credit, opposite direction). KH-1075's close should be scoped to PD-DET/EP-AUD/EG-001/UC-002.

### KH-1270: `_symbol_designator` reads a transistor word anywhere in the symbol name (a search, not a match): `DRV1 MyLib:IR2110_MOSFET_Driver` -> `transistor` (diode …

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 67 `symbol-designator-transistor-word-anywhere`); checked by the harness at `7ed10f3e`

- Symptom: `_symbol_designator` reads a transistor word anywhere in the symbol name (a search, not a match): `DRV1 MyLib:IR2110_MOSFET_Driver` -> `transistor` (diode at base; wrong both ways).
- Reach: 0 in the 7,801 units.
- Fix direction: anchor the word forms to the start, or skip names containing `driver` / `array`.
- Evidence: `D/reviews/final-P.md` Minor 6.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** Probe: DRV1 MyLib:IR2110_MOSFET_Driver 'IR2110' = transistor at BOTH f254cb2 and 7ed10f3. **Correction:** It is not diode at base: the base also gives transistor, so this is pre-existing, not a 12b change.

### KH-1269: a two-pin TVS on a bare V reference with a custom symbol loses its protection record: `V1 MyLib:SMAJ5.0A` -> `other`; `V1 MyLib:ESD5Z5.0T1G` / `PESD5V0S1BL` …

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 66 `tvs-on-bare-v-reference`); checked by the harness at `7ed10f3e`

- Symptom: a two-pin TVS on a bare V reference with a custom symbol loses its protection record: `V1 MyLib:SMAJ5.0A` -> `other`; `V1 MyLib:ESD5Z5.0T1G` / `PESD5V0S1BL` -> `ic`. Neither type enters the PD-DET diode loop, and `esd5z` is not in the IC loop's keywords.
- Reach: 0 in the 7,801 units.
- Fix direction: in `_v_letter_part`, a part that `is_tvs_diode` names with at most 2 pins -> `D`; keep ESD arrays `ic`.
- Evidence: `D/reviews/final-P.md` Minor 5.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** Probe at candidate: V1 MyLib:SMAJ5.0A = other, V1 MyLib:ESD5Z5.0T1G = ic, V1 MyLib:PESD5V0S1BL = ic (all varistor at base).

### KH-1267: a regulator on a bare V reference is typed `other`: `78L05`, `KA78L05`, `AP7384-50`, `AP1231-33` (OLinuXino x3), `LM3940IMP-3.3` (jeevan9s, GiovanniRaseraF …

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 64 `vr-regulator-typed-other`); checked by the harness at `7ed10f3e`

- Symptom: a regulator on a bare V reference is typed `other`: `78L05`, `KA78L05`, `AP7384-50`, `AP1231-33` (OLinuXino x3), `LM3940IMP-3.3` (jeevan9s, GiovanniRaseraF x4), `LM320K-5`, `TPSM861253RDXR`. They were varistors at base, so the false PD-DET record goes, and none was a regulator before.
- Fix direction: `_v_letter_part`: VR + a regulator value, or a VREG footprint, gives `ic`.
- Evidence: `D/reviews/final-P.md` Minor 2.
- Wave: 3.1 (was 12c; with KH-1391, the same cited-decoder fix).

**Harness check (`7ed10f3e`):** Probe: VR1 MyLib:KA78L05, x:AP7384-50, x:LM320K-5 varistor -> other at candidate; on Regulator_Linear: lib they are ic. This is KH-1033's 11c addendum (KH-new-vr-regulator-varistor: map VR to a regulator), which the KH-1033 fix b66c8bae does not deliver.

**2026-12-08 addendum (Wave 12d-2, `659be5da` + `e82dae31` + `2bdf3b6d` + `083f33c1`, stays open):** stays open (partial). Fixed: `KA78L05`, `78L05`, `MC78M08CDTRKG` ×6, `ME6211A33` → ic; `LM3940IMP-3.3` with an LDO description or VREG footprint and `LM320K-5` by description → ic; Lefty-MOBO VR801 other → ic on all 6 units, with PR-DET, and PP-001 on `P5V0` 2 → 0 on `top` and `trx_mobo_concept_2`. Open: AP7384-50, AP1231-33 ×3 (also `AP1231-2.5V(SOT23-5)`; lachlanA OLINUXINO ×3 stay other), LM3940IMP-3.3/NOPB ×4 on SOT-223 with no description, TPSM861253, HT7533-1, TPS72325, LT1129 ×6: no regulator table names these families (R-R7; new KH `ldo-voltage-code-families-2`, 3.1)
  Handoff note (`kh-filings-wave12d-2.md` C): open for AP7384-50, AP1231-33 x3 (one valued AP1231-2.5V(SOT23-5)), LM3940IMP-3.3/NOPB x4 without a description, HT7533-1, TPS72325, LT1129 x6 (`ldo-voltage-code-families-2`). TPSM861253 reads `other` only on a VR with no VREG footprint or LDO description (no corpus instance left: bramble VR1 is ic). (C7, as reworded by the harness check)
  Harness check (`02768499`): Gate schematic, components on V references, base -> tip type: fixed other -> ic: 78L05 on VR `Discret:LM78XXV` 2 u, KA78L05 (4ms V?) 1, LM320K-5 VR 2 u, LM3940IMP-3.3_NOPB VR with `VREG_LM3940` footprint 2 u, MC78M08CDTRKG VR 6 u, ME6211A33 VR 3 u, hwstar Lefty-MOBO VR801 NCP1117ST50 on all 6 units, and erikbeerepoot/bramble `schematics_bramble_bramble-main_bramble.kicad_sch` VR1 TPSM861253RDXR (footprint `Bramble:VREG_TPSM861253RDXR`) other -> ic. Still `other` at the tip (same at base): AP7384-50 x1 (4ms `ADR_VREF` symbol, V?), AP1231 x3 (lachlanA OLinuXino on `OLIMEX_DISCRET_AP1231-33`: iMX233 Micro Rev D, iMX233 NANO Rev B, and A10-A20 valued `AP1231-2.5V(SOT23-5)`), LM3940IMP-3.3/NOPB x4 / 4 u (SOT-223, no description), HT7533-1 x1 (AerospaceVillage avBadge_2022), TPS72325 x1 (Couby OpenBCI.sch), LT1129_QPACK x6 / 6 u = 16 parts / 16 u. A scan of every V-reference part typed `other` with a regulator word finds no other regulator family (only a Mean_Well RSD-60G-5 chassis DC/DC module and a SPICE VPULSE). Code probe classify_component at tip: VR1 TPSM861253RDXR with the VREG footprint -> ic; with no footprint -> other (base other in both). **Correction to the product's remainder:** Stays open (corpus at 02768499): AP7384-50 (1), AP1231 x3 (lachlanA OLinuXino, symbol AP1231-33, one valued AP1231-2.5V(SOT23-5)), LM3940IMP-3.3/NOPB x4 (SOT-223, no description), HT7533-1 (1), TPS72325 (1), LT1129 x6: 16 parts / 16 u; no regulator table names these families (R-R7, `ldo-voltage-code-families-2`, 3.1). TPSM861253 is no longer open in the corpus: bramble VR1 TPSM861253RDXR reads ic through its VREG footprint; a VR TPSM861253 with no VREG footprint or LDO description still reads `other` (code only, reach 0).

### KH-1264: the LD-DET pull-up guard treats the far net of a drain pull-up as a supply only when it has a power name

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 60 `lddet-pullup-unnamed-supply`); checked by the harness at `7ed10f3e`

- Symptom: the LD-DET pull-up guard treats the far net of a drain pull-up as a supply only when it has a power name. A supply rail without one is missed: cbwhickstein Flipper_Zero_DIY VT5 (DMN313DLT) has R44 10k from its drain to SYS and is credited with VD4, the SYS power LED; VT5 really drives DD6.8.
- Reach: 1 record.
- Fix direction: count the IC power-input pins on the net (a net with an IC VDD / VCC pin is a supply).
- Evidence: `D/reconcile-wave12b.md` (LD-DET).
- Wave: 12d.

**Harness check (`7ed10f3e`):** Candidate hierarchical run of Flipper_Zero_DIY root: 'LD-DET LED driver VT5' with led_ref VD4 via R44 10k; R44 goes from VT5 drain to SYS, which is neither power-named nor a topology rail, so the pull-up guard (:4103-4107) passes it.

### KH-1262: RS-001 did not credit a rail switched by a high-side P-FET as sourced

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 58 `rs001-pfet-switched-rail`); checked by the harness at `7ed10f3e`

- Symptom: RS-001 did not credit a rail switched by a high-side P-FET as sourced. Charading Saturn60 `+5V_LED_RAIL` via Q4 AO3401A; LC* caps typed inductor used to bridge it.
- Fixed half (`bab60583`, class `fix-rs-pfet-drain-source`): a P-channel MOSFET whose source rail is sourced now sources its drain rail. RS-001 -54 / 35 units and RS-002 -2 / 1 unit (Twisted-Fields cm4) removed. Measured reach is 54 + 2, not the brief's ~507: only drains whose source rail is itself sourced can change.
- Open half: the input-side guard skips a FET (its drain stays unsourced, so RS-001 stays) when its gate is tied or pulled to ground or a rail, an IC pin named GATE drives the gate, or the drain is USB VBUS. The guard keeps all 16 hand-checked reverse-polarity / ideal-diode / USB-selector FETs and costs about 20 right removals: Benjamin-girard VBUS_USB_SW x2, greatscott hackrf VBUS_SAFE x2, frank_pga2 VBUS_USB_F x2, siderakb EXT_VCC, the gate-on-rail power muxes (tor1kk, brainsmoke, henriknelson), joeheinz Q9 x2, Jaxc x2, Wet-Lettuce, dddrrreee, tzarc x2 (direction ambiguous). Fix direction: read the gate drive (a pull-up to the source rail means a high-side switch; a pull-down to ground means a default-on input FET).
- Charading Saturn60 `+5V_LED_RAIL`: not moved. Q4's source rail `+5V_LED_SRC` is itself unsourced, so the rail keeps its RS-001.
- Evidence: `E/task-6-report.md` Minor 2; `E/fixwave-report.md` (b), with the census at `/tmp/claude-1000/w12b-fix/b/census.tsv`.
- Wave: 12c (RS-001 evidence).

**Harness check (`7ed10f3e`):** bab60583 adds the P-FET drain-source rule with the input-side guard as described (gate on ground/rail, pulled down, IC GATE pin, VBUS drain). The open half (gate-drive reading) stands; the ~20 right removals not re-measured. File alongside the straight-to-FIXED rs001-pfet-drain-source.

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, :):**
the gate-drive rule moves 0 records over all 1,796 candidate units: none of the ~20 cases has a pull-up to the source without a pull-down (dividers, gates on a rail, GPIO + pull-down). A default-on high-side switch and a reverse-polarity FET have the same gate drive. Seed line for 3.1: "P-FET direction needs an input-side model (connector / battery / fuse side), not gate drive alone." (Survey S §D.)
  Harness check (`ea5f7fd1`): Not re-measured (needs the RS-001 census). Consistent with KH-1262's text; note it refutes KH-1262's own fix direction ('read the gate drive'), so the entry's fix-direction line should be superseded rather than kept beside it.

**2026-11-19 (Wave 12c plan move, handoff ask 5):** the open half → 3.1 (section C addendum above).

**2026-12-08 addendum (Wave 12d-2 filing `pfet-ideal-diode-paths`, `kh-filings-wave12d-2.md` B item 32, folded in by the harness as a duplicate):**
 - Severity: LOW (warning grade, false).
 - Symptom: amachronic echoplayer `power_vsys` (r1-rev1, r1-rev1.1, r1-rev2): RS-001 "no declared source" ×3 added. An LM66100 ST pin drives a P-FET from a sourced battery; `_pchannel_switch_pins` reads source → drain only, so the reverse / ideal-diode path is not seen (an older limit the mux rule exposed).
 - Wave: 3.1 (the forward guard; was 12d-3).
  Harness check (`02768499`): Reproduces: amachronic/echoplayer r1-rev1_power_supply, r1-rev1.1_power_supply, r1-rev2_power_supply: RS-001 'power_vsys has no declared source' 0 -> 1 each (3); power_vbus RS-001 at base and tip. power_vsys = U4 LM66100 VOUT + Q3 AO3401A S (drain on power_vbat, gate __unnamed_5 = LM66100 ST). _pchannel_switch_pins (signal_detectors.py:5228-5262) returns (source, drain) = (power_vsys, power_vbat) only, so the battery -> VSYS path through Q3 is never credited; the new mux rule (eca09b22) stops U4 sourcing VSYS from the unsourced power_vbus. This is KH-1262's open half (open, moved to 3.1 in 12c): P-FET direction in RS-001 sourcing needs an input-side model (connector / battery / fuse side), and its list already holds the ideal-diode / reverse-polarity FETs. Same function, same symptom family (a rail fed through a P-FET whose real input is the drain stays unsourced). Note: Addendum to KH-1262 (open half): 'echoplayer power_vsys x3 (r1-rev1 / r1-rev1.1 / r1-rev2 power_supply): LM66100 ST drives Q3 AO3401A from the sourced power_vbat; _pchannel_switch_pins reads source -> drain only, so VSYS loses its source once the mux rule (eca09b22) stops crediting LM66100 VOUT from the unsourced VBUS: RS-001 +3.' Wave conflict: KH-1262's open half is 3.1; if the product wants this in 12d-3 it must pull that half forward or file the narrow rule (credit drain -> source when the drain rail is sourced and the source rail is not).

**2026-12-11 addendum (Wave 12d-3, `d1a2e310`: KH-1262 addendum `pfet-ideal-diode-paths` closes; the KH stays open, 3.1 (the forward guard; was 12d-3)):** close (the addendum). echoplayer `power_vsys` RS-001 ×3 gone: an LM66100-gated backup P-FET credits the mux output (ruling R-S5). The KH-1262 forward guard (the open half) stays open (3.1, unchanged).
  Handoff note (`kh-filings-wave12d-3.md` C): (open; forward guard 3.1): the addendum `pfet-ideal-diode-paths` closes (echoplayer `power_vsys` RS-001 ×3 gone, ruling R-S5). (C15)
  Harness check (`16113275`): KH-1262 addendum: Gate, amachronic/echoplayer r1-rev1 / r1-rev1.1 / r1-rev2 power_supply.kicad_sch: RS-001 'power_vsys has no declared source' 1 -> 0 each (3); RS-001 'power_vbus' stays (unsourced VBUS, right). Code: _pchannel_switch_pins also pairs (drain, source) when the gate is driven by a power-mux IC pin (signal_detectors.py:5351, LM66100 ORing). KH-1262 (whole): Closed parts: the fixed half (bab60583) and now the 12d-2 addendum (echoplayer power_vsys x3, d1a2e310). Still open, base = tip: the input-side half (P-FET direction needs an input-side model; the guard keeps its ~20 removals), e.g. Benjamin-girard VBUS_USB_SW RS-001 still on Digital_test_board and With_GL3224 sd_card_saving_usb_to_pc. Charading Saturn60 '+5V_LED_RAIL' RS-001 x2 unchanged by design ('+5V_LED_SRC' itself unsourced). Nothing else in the entry is open. **Harness correction:** KH-1262 (whole): Keep open as 3.1 for the input-side model only. The entry's original fix-direction line ('read the gate drive') should be marked superseded by the 2026-11-19 addendum (the gate-drive rule moves 0 records).

### KH-1261: the multi-FB pin choice in `fb_divided` (`signal_detectors.py:2289`) and the boost `output_rail` from the first FB divider (`:2371`) still use every FB …

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 57 `fb-reader-dc-path-neighbours`); checked by the harness at `7ed10f3e`

- Symptom: the multi-FB pin choice in `fb_divided` (`signal_detectors.py:2289`) and the boost `output_rail` from the first FB divider (`:2371`) still use every FB divider, without Task 17's DC-path filter. A compensation leg could pick the pin or name a boost's rail.
- Reach: 0 measured.
- Evidence: `D/reviews/task-17-review.md` Minor 3.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** At candidate fb_divided (signal_detectors.py:2301-2307) and the boost output_rail loop (:2384-2392) match any divider on the FB net; only fb_vds (:2332-2334) applies _top_has_dc_path. **Correction:** Lines at 7ed10f3 are :2301 and :2384, not :2289 / :2371.

### KH-1260: an in-amp recognised only by an RG pin pair leaves OA-DET but does not join ML-001's sensitive set, because analyzer `components` carry no pin names

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 55 `inamp-predicate-residue`); checked by the harness at `7ed10f3e`

- Symptom (a): an in-amp recognised only by an RG pin pair leaves OA-DET but does not join ML-001's sensitive set, because analyzer `components` carry no pin names.
- Symptom (b): the description words match an op amp described as *for* in-amps, and `\bin-amp\b` matches "built-in-amp".
- Reach: 0.
- Evidence: `E/task-30-report.md` Fix round 1 Minors 1-2.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** parts.py:850 _INAMP_WORDS: 'built-in-amp' and 'op amp for instrumentation amplifiers' both match. (a) not re-run.

### KH-1259: the ferrite regex never accepts `kOhm`, so `FB 1kOhm@100MHz` stays an inductor (a miss)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 54 `ferrite-kohm`); checked by the harness at `7ed10f3e`

- Symptom: the ferrite regex never accepts `kOhm`, so `FB 1kOhm@100MHz` stays an inductor (a miss).
- Evidence: ledger Task 5 deferred minor.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** classify at candidate: L3 Device:L '600Ohm@100MHz' = ferrite_bead (KH-1022 fix b0bf44c8) but '1kOhm@100MHz' and '1KOHM@100MHZ' = inductor; an FB reference still gives ferrite_bead. Remainder of KH-1022 (closing).

### KH-1256: a positive buck part wired as an inverting buck-boost (GND pin on Vout, FB on GND, L from OUT to GND) gets no output rail and is not marked inverting

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 51 `inverting-buck-boost-output`); checked by the harness at `7ed10f3e`

- Symptom: a positive buck part wired as an inverting buck-boost (GND pin on Vout, FB on GND, L from OUT to GND) gets no output rail and is not marked inverting. Task 14 removed the wrong switch-node rail; the true negative output is not inferred. Case: Erhannis U1_IR12V1 LM2575HVS-12 ×2.
- Evidence: `E/task-14-report.md` hand-checks, `E/task-19-report.md` families.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** Candidate run on Erhannis inverted_regulator_12v.kicad_sch: U1_IR12V1 switching, output_rail None, inverting None, estimated_vout +12.0; U1 GND pin on net 'Vout', FB on GND, L1 OUT->GND.

### KH-1254: R-78 modules on symbols with an FB pin are typed `unknown`, because they take the FB-pin branch and the R-78 switching rule is only on the vout-pin branch

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 49 `r78-fb-pin-unknown`); checked by the harness at `7ed10f3e`

- Symptom: R-78 modules on symbols with an FB pin are typed `unknown`, because they take the FB-pin branch and the R-78 switching rule is only on the vout-pin branch. Cases: GKeyMaster regulator-daisy, williamweatherholtz 24V_to_3v3 / 24V_to_5V, entropia VXO7803-1000 on an R-78C symbol.
- Reach: 4 records.
- Evidence: `E/task-19-report.md` Fix round 1.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** signal_detectors.py:2212-2213: the 'fb_pin and not sw_pin' branch sets 'unknown' with no is_r78_module test (that test is only on the vout branch, :2199). Baseline outputs: GKeyMaster regulator-daisy U1, williamweatherholtz U4/U2, sublimelight-5g U5 VXO7803-1000 all topology unknown (4).

### KH-1250: no finding names an LDO whose set point exceeds its input rail (or VSUP − 100 mV for the HX711, datasheet p.4)

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 44 `regulator-vout-vs-input-sanity`); checked by the harness at `7ed10f3e`

- Symptom (a): no finding names an LDO whose set point exceeds its input rail (or VSUP − 100 mV for the HX711, datasheet p.4). Eleven HX711 records: DPIclimate ×3 at 4.157 V, houseofbigseals ×2 and janc18 ×6 at 4.299 V, all from a 3.3 V VSUP.
- Symptom (b): no finding names a boost whose fixed Vout is at or below its input. FES_Hardware LM2586S ×2 on an `LM2586S-5.0_NOPB` symbol, boosting from +5V, now reads a deterministic 5.0 V.
- This would be new behaviour.
- Evidence: `D/reviews/task-16-review.md` Minor 3, `D/reviews/task-17-review.md` Minor 2.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** No Vout >= Vin (LDO) or Vout <= Vin (boost) check exists at 7ed10f3; the dropout block (signal_detectors.py:2636) only skips such parts. A new-behaviour request.

### KH-1249: sense amps and monitors named by neither the old keyword list nor `_SENSE_AMP_PN`:

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 43 `sense-amp-families-missing`); checked by the harness at `7ed10f3e`

- Symptom: sense amps and monitors named by neither the old keyword list nor `_SENSE_AMP_PN`:
  - AD8418 / AD8410
  - LT6106
  - MAX9918
  - MAX4372
  - NCS21671 / NCS214
  - TSC101
  - MCP6C02
  - PAC19xx (≈ 23)
  - LTC294x (≈ 11)
  - ACS37xxx (7)
- Fix direction: widen with one datasheet citation per family.
- Evidence: `D/reviews/task-29-review.md`.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** names_sense_amp() False at 7ed10f3 for AD8418, AD8410, LT6106, MAX9918, MAX4372, NCS21671, NCS214, TSC101, MCP6C02, PAC1934, LTC2944, ACS37002 (INA219/INA240 True).

### KH-1248: RF-DET types HMC1001 / HMC1002 (Honeywell magnetoresistive sensors) as `power_detector`

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 42 `rfdet-magnetometer-power-detector`); checked by the harness at `7ed10f3e`

- Symptom: RF-DET types HMC1001 / HMC1002 (Honeywell magnetoresistive sensors) as `power_detector`. The FCC suggestion on Benjamin-girard magnetometer-node ×2 now names them (Task 27 made the list visible).
- Evidence: `E/task-27-report.md` Unexpected.
- Wave: 12d.

**Harness check (`7ed10f3e`):** rf_power_detector_keywords (domain_detectors.py:1067-1068) holds 'hmc10', meant for Hittite HMC1010/1020/1030, and it also matches Honeywell HMC1001/HMC1002.

### KH-1247: a diode lib_id named after its SMA package (`D_SMA`, `1SMA…`, `SMA6J`) still seeds RM-DET by the `sma` word

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 41 `rmdet-sma-package-diode-seed`); checked by the harness at `7ed10f3e`

- Symptom: a diode lib_id named after its SMA package (`D_SMA`, `1SMA…`, `SMA6J`) still seeds RM-DET by the `sma` word.
- Reach: 0 in the corpus.
- Fix direction: require `type == connector` for the word seed.
- Evidence: `D/reviews/task-3-review.md` Minor 2.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** _SMA_WORD (domain_detectors.py:1340) matches 'd_sma', 'diode:1sma5913', 'sma6j' (probe True); the seed has no type test.

### KH-1246: RM-DET labels GNSS active-antenna bias tees (27 nH + 10 nF / 47 p from VCC_RF at MAX-M8Q / M10S / NEO-M8/M9) as `L_match`

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 40 `rmdet-bias-tee`); checked by the harness at `7ed10f3e`

- Symptom: RM-DET labels GNSS active-antenna bias tees (27 nH + 10 nF / 47 p from VCC_RF at MAX-M8Q / M10S / NEO-M8/M9) as `L_match`. The classifier has no bias-feed notion.
- Reach: 16 of the 106 coax-seed adds, plus the same shape on existing seeds.
- Evidence: `D/reviews/task-3-review.md` Minor 1.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** RM-DET topology labels (domain_detectors.py:~1501) have no bias-feed case; an L to a power net counts as a matching element. Count not re-measured.

### KH-1244: the snubber detector reads a gate RC delay as a snubber (Flipper DIY R44 10 k / C68 10 µF on VT5; the R603/C602 τ 0.47 s warn in Task 2's A/B), so SPICE warns

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 38 `snubber-on-gate-rc`); checked by the harness at `7ed10f3e`

- Symptom: the snubber detector reads a gate RC delay as a snubber (Flipper DIY R44 10 k / C68 10 µF on VT5; the R603/C602 τ 0.47 s warn in Task 2's A/B), so SPICE warns.
- Evidence: `E/task-7-report.md` known-weak 3, `E/task-2-report.md` SPICE hand-check.
- Wave: v3.0.4 (was 12g).

**Harness check (`7ed10f3e`):** signal_detectors.py:3806-3830: any R from the drain to a node with a C to the source is a snubber, with no value or tau bound. **Correction:** R44/C68 is not a gate RC delay: it is a drain pull-up to the unnamed SYS supply plus that supply's bulk cap. The defect is that the snubber test accepts an R to any non-power-named net (a supply rail) and a cap from there to the source.

### KH-1243: the `VC` full prefix types grid-referenced 74LS chips as capacitors; their VA/VB/VD neighbours are now ic

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 37 `vc-prefix-logic-as-cap`); checked by the harness at `7ed10f3e`

- Symptom: the `VC` full prefix types grid-referenced 74LS chips as capacitors; their VA/VB/VD neighbours are now ic. They show up as fake caps in DO-DET decoupling lists.
- Reach: 162 parts / 11 jotego units.
- Evidence: `E/task-7-report.md` KH (a).
- Wave: later 3.0.3 (with the V-letter follow-ups).

**Harness check (`7ed10f3e`):** cc('VC4','74xx:74LS00','74LS00') = capacitor; VA1/VB2/VD3 on the same symbol = ic at 7ed10f3 (type_map 'VC': capacitor, classify.py:193).

### KH-1242: RC-DET pairs a gate resistor with a cap whose far node is not ground (SOLENOIDR4/C1 "5.3 MHz")

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 36 `rcdet-nonground-cap`); checked by the harness at `7ed10f3e`

- Symptom: RC-DET pairs a gate resistor with a cap whose far node is not ground (SOLENOIDR4/C1 "5.3 MHz").
- Related: KH-1108 and H1's output-pin guard.
- Evidence: `E/task-6-report.md` known-false 8.
- Wave: v3.0.4 (was 12j).

**Harness check (`7ed10f3e`):** detect_rc_filters emits a cap with a non-ground far end on purpose as filter_type 'RC-network' (signal_detectors.py:713-719). The R4/C1 record is not in the 365aea9 solenoid outputs (candidate-side only). **Correction:** A non-ground far node alone is by design; the KH must say what is wrong (a gate resistor paired with a gate-to-drain/source cap) and give the repo and file (SOLENOIDR4 reads like a run-together repo + ref). Frame it as the 'RC-network' branch accepting any non-ground cap far node (gate R + cap, op-amp output), not as a missing ground check in the low-pass path.

### KH-1240: the regulator inductor pick does not require the inductor to sit on the switch net

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 34 `regulator-inductor-off-sw-net`); checked by the harness at `7ed10f3e`

- Symptom: the regulator inductor pick does not require the inductor to sit on the switch net. Obsidian U11/U4/U6 (no-hierarchy) moved from LED LD2 to ferrite L11, which is not on the sw net; wrong before and after.
- Reach: 3 records.
- Evidence: `E/task-6-report.md` known-false 7.
- Wave: v3.0.4 (was later 3.0.3; the PR-DET switch-node task with KH-1415 / 1432).

**Harness check (`7ed10f3e`):** signal_detectors.py:2162-2167: when the sw net has no inductor, the fallback calls ctx.nq.trace_through(sw_net, ref) with the regulator's own ref, which returns every other net of the regulator (netlist_queries.py:109-116), and takes the first one with an inductor. **Correction:** Name the cause: the '1-hop through connectors' fallback traces through the regulator itself, so any inductor/ferrite on any of its nets (VIN filter) is picked. Name the mechanism: the '1-hop through connectors' fallback passes the regulator itself to trace_through, so it scans all the regulator's pin nets, not a connector hop.

**2026-12-08 addendum (Wave 12d-2 filing `prdet-ic-trace`, `kh-filings-wave12d-2.md` B item 26, folded in by the harness as a duplicate):**
 - Severity: LOW (info records, false).
 - Symptom: PR-DET traces the switch node through the IC itself: `ctx.nq.trace_through(sw_net, ref)` with `ref` = the IC (`signal_detectors.py` ~:2301; `netlist_queries.py:109` returns every other net of that part), so an inductor on any pin of the IC becomes its switch inductor. Gloeidraad AMFM-modulator-with-ESP32-module U12 KT0803L (FM transmitter) on V1.5 HF, V1.5 PLL, V1.7 HF, V1.7 PLL: PR-DET `ic_with_internal_regulator` (output `FMOUT2`) ×4 and DO-DET "Regulator U12 missing capacitors" ×4; base hid it only because L5 was typed ferrite_bead. Still present at `9d1b1a5b` after Task 26's role-pin search (the reconcile's tip run).
 - Fix direction: trace from the switch pin's own net only; an RF / audio part with no switch pin is not a regulator.
 - Wave: v3.0.4 (was 12d-3; with the whole entry).
  Harness check (`02768499`): Reproduces at the tip: Gloeidraad/AMFM-modulator-with-ESP32-module `V1.5_2 - HF AM_FM`, `V1.5_PLL_AM_OSC_1_5a`, `V1.7_2 - HF AM_FM`, `V1.7_PLL_AM_OSC_1_7`: PR-DET U12 KT0803L ic_with_internal_regulator (inductor L5, sw_net FM-SW, output FMOUT2) + DO-DET 'Regulator U12 missing capacitors' 0 -> 1 each (4 + 4); base L5 typed ferrite_bead. The cited cause is the BASE code: `ctx.nq.trace_through(sw_net, ref)` is at a9d1168 signal_detectors.py:2301 and is gone from signal_detectors.py at 02768499 (5260c827). At the tip the path is: sw_pin = KT0803L pin 8 `SW` on FM-SW (only R43 there); `_other_switch_pin_nets` (signal_detectors.py:2222-2237) searches every other net carrying a `_REGULATOR_ROLE_PINS` pin (:2218-2219, includes OUT/VOUT/VIN) and finds L5 on the OUT (pin 16) net FMOUT2; output_rail = FMOUT2 from the OUT pin. L5 is also DNP (dnp true, in_bom false): the only 4 PR-DET records at the tip whose inductor is unfitted. Same defect as open KH-1240 ('the regulator inductor pick does not require the inductor to sit on the switch net', whose harness check names the trace_through-through-the-regulator fallback). KH-1240's own Obsidian case (U4/U6/U11 TPSM863257, inductor L11) is fixed at the tip (inductor None, base L11) but the product did not disposition KH-1240. Corpus PR-DET records whose inductor is not on their sw_net: base 180 -> tip 108. Related: KH-1312 (ADF4351 RF output read as regulator output; closing in 12d-2). Note: File as an addendum to KH-1240, not a new KH: 'At 02768499 the trace_through fallback is replaced by `_other_switch_pin_nets` (signal_detectors.py:2222-2237, 5260c827); Obsidian TPSM863257 x3 is fixed. Residue: the role-pin search accepts an inductor on any OUT / VOUT / VIN net of the part: Gloeidraad KT0803L U12 (FM transmitter; pin 8 `SW` is not a switch node) takes DNP L5 on its OUT net FMOUT2 -> PR-DET ic_with_internal_regulator + DO-DET missing capacitors x4 units. PR-DET with the inductor off sw_net: 108 records at the tip (180 at base). Fix direction: the inductor must sit on a switch-pin net; skip unfitted inductors; an RF / audio part is not a regulator. Wave 12d-3.'

### KH-1239: the full-prefix `A` map types `A_`-prefixed passives on `Device` R/C symbols as ic (jotego twin16 A_C43 100 nF, A_R52 / A_R53 3.3 k), so they count as ICs …

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 33 `full-prefix-a-passives-ic`); checked by the harness at `7ed10f3e`

- Symptom: the full-prefix `A` map types `A_`-prefixed passives on `Device` R/C symbols as ic (jotego twin16 A_C43 100 nF, A_R52 / A_R53 3.3 k), so they count as ICs in DA-001 and DO-DET.
- Reach: 2 DA-001 records measured.
- Evidence: `E/task-6-report.md` Minor 2.
- Wave: later 3.0.3 (with unmapped-letter-symbol).

**Harness check (`7ed10f3e`):** cc('A_C43','Device:C','100nF') and cc('A_R52','Device:R','3.3k') = ic at 7ed10f3 (type_map 'A': 'ic', classify.py:209).

### KH-1238: PU-001 reads a 0 Ω strap to a rail (Board-Folk NeoGeoAES PAL1 tying INT to VCC) as a "pull-up value too low (0R)"

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 32 `pu001-zero-ohm-tie`); checked by the harness at `7ed10f3e`

- Symptom: PU-001 reads a 0 Ω strap to a rail (Board-Folk NeoGeoAES PAL1 tying INT to VCC) as a "pull-up value too low (0R)".
- Reach: 4 records.
- Evidence: `E/task-6-report.md` Minor 2.
- Wave: 12d.

**Harness check (`7ed10f3e`):** validation_detectors.py:366-372: pu['ohms'] < pu_min with ohms 0 gives 'value too low (0R)'; no zero-ohm skip.

### KH-1236: STEF4S (ST eFuse) is recorded as PD-DET `esd_ic` through the `Power_Protection:` library rule (dynamium sBMS ×2)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 30 `efuse-as-esd-ic`); checked by the harness at `7ed10f3e`

- Symptom: STEF4S (ST eFuse) is recorded as PD-DET `esd_ic` through the `Power_Protection:` library rule (dynamium sBMS ×2).
- Evidence: `E/task-10-report.md` "still null".
- Wave: 12d.

**Harness check (`7ed10f3e`):** signal_detectors.py:3011 is_protection_lib = 'power_protection:' in lib admits any IC. 365aea9: dynamium/sbms U58/U59 STEF4S = esd_ic on kicad_sBMS and kicad_PowerManagement (2 per unit).

### KH-1235: an SD103AWS Schottky ("Schottky Barrier Diode") drawn on `Diode:1.5KExxA` is read as a TVS by the `1.5ke` protection name in the lib_id, so it credits VBUS …

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 29 `protection-name-from-lib-over-value`); checked by the harness at `7ed10f3e`

- Symptom: an SD103AWS Schottky ("Schottky Barrier Diode") drawn on `Diode:1.5KExxA` is read as a TVS by the `1.5ke` protection name in the lib_id, so it credits VBUS ESD protection.
- Reach: 1 record (known-false).
- Evidence: `D/reviews/task-9-review.md` Minor 1.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** is_tvs_diode({'value':'SD103AWS','lib_id':'Diode:1.5KExxA','description':'Schottky Barrier Diode'}) = True at 7ed10f3 (detector_helpers.py:412-420 reads value + full lib_id).

### KH-1234: bcflight's `bus_analysis` lists a net named GND as an I2C SDA / SPI MOSI line

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 28 `bus-net-ground`); checked by the harness at `7ed10f3e`

- Symptom: bcflight's `bus_analysis` lists a net named GND as an I2C SDA / SPI MOSI line. It also lists antennas AE1/AE2 as bus devices, and after Task 4 DC1 as well.
- Reach: pre-existing, not sized.
- Evidence: `E/task-4-report.md` bus_analysis.
- Wave: 12d (I2C names).

**Harness check (`7ed10f3e`):** 365aea9 dridri/bcflight cm4_drone: design_analysis.bus_analysis.i2c has net 'GND' line SDA with devices incl. AE1/AE2 (each device once per pin, 68 entries); spi lists AE1/AE2. Not covered by KH-976/878/735.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** BLUEPILL UART1_TX / RX are read as SCL / SDA (the SDA substring test).

### KH-1233: LD-DET credits a P-channel reverse-polarity, power-path or ORing FET whose drain is the input rail as the driver of that rail's power LED. The netlist alone …

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 27 `lddet-pfet-input-rail`); checked by the harness at `7ed10f3e`

- Symptom: LD-DET credits a P-channel reverse-polarity, power-path or ORing FET whose drain is the input rail as the driver of that rail's power LED. The netlist alone cannot tell it from a high-side switch; the gate drive can.
- Reach: 31 listed records, plus an estimated 20-25 of the 73 unclassified P-channel rail-drain records.
- Evidence: `E/task-26-report.md` known-false 3-4.
- Wave: 3.1 (was 12d; Wave 12d-3 Task 17 `4f469878` adds the guard; the shapes it keeps are ruled 3.1, R-L6).

**Harness check (`7ed10f3e`):** The guard at signal_detectors.py:4071-4073 exempts P-channel drains on a rail; no gate-drive or input-rail test follows.

**2026-12-11 addendum (Wave 12d-3 filing `pfet-guard-gate-named-like-rail` (3.1; KH-1263's kept shapes), `kh-filings-wave12d-3.md` A item 20, folded in by the harness: this KH already covers it):**
The shared P-FET power-path guard reads a gate net named like a rail as a rail: dmitrystu nuco-v Q3 (gate `PWR_BR`, an STM32 pin) loses its LD-DET credit; the shapes Task 17 keeps: UAH-IREC LTC4417 FETs ×5 (gate on a controller `G1`-`G3` pin), cristobalcuevas LM358 USB / VIN selector ×2, aresta / sclmoss CN3791, tcpaiva Q103, the LM66100 mux-gated backup FET's drain LED (R-L6; final-LM I2).
  Harness check (`16113275`): Reproduces: dmitrystu/nuco-v nuco-v.sch LD-DET 'LED driver Q3' at base -> gone at the tip; Q3 NTS4173 (COMMON:PMOS), gate PWR_BR, drain +3V3BM. The kept shapes are still credited at the tip: UAH-IREC/Avionics-Hardware 'Power Board.sch' LD-DET Q1-Q7 (LTC4417 power-path FETs). Duplicate: open KH-1233 'LD-DET credits a P-channel reverse-polarity, power-path or ORing FET whose drain is the input rail as the driver of that rail's power LED; the gate drive can tell' (Wave line still '12d'). The guard that 4f469878 adds (signal_detectors.py, _pchannel_switch_pins; its comment: 'A reverse-polarity, ideal-diode or power-path FET drives no LED') is KH-1233's fix direction. So the kept shapes are KH-1233's residue, and the gate-name misread is the same guard erring the other way. fixes-wave12d-3 and the filing never mention KH-1233. Ruling R-L6 asked for a new KH on the shared guard. Folding it into KH-1233 (retargeted to 3.1, with 4f469878 recorded as a partial fix) meets that without double tracking. Flag for the lead.

**2026-12-11 addendum (harness, KH-1263 close check):** the shapes Task 17's guard keeps, beyond the filing's list: Kept shapes: UAH-IREC Power Board is 7 records (Q1-Q6 on LTC4417 G1 / G2 / G3, plus Q7 DMG2305UX gated by the BQ2057 CC pin), not 'LTC4417 FETs x5'. Add hackrf neapolitan_mcu Q6 / Q7 x5 forks (10 records; gate pulled up to the drain rail VCC, so the FET does not switch the LED's rail; D7 is VCC's power LED) to the kept shapes of the 3.1 KH pfet-guard-gate-named-like-rail. That KH's title names only the loss (nuco-v Q3); it should also say it carries the false-positive kept shapes.

### KH-1232: an LED sitting directly on a transistor's drain, collector or emitter (no resistor on that net) is not credited as transistor-driven, because the enrichment …

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 26 `led-on-transistor-terminal-not-credited`); checked by the harness at `7ed10f3e`

- Symptom: an LED sitting directly on a transistor's drain, collector or emitter (no resistor on that net) is not credited as transistor-driven, because the enrichment follows only a resistor on the drain net. The LED audit then calls the drive `ic_direct`.
- Reach: 22 LA-AUD records (listed in known-false).
- Related: KH-740.
- Evidence: `E/task-26-report.md` known-false 1.
- Wave: 12d.

**Harness check (`7ed10f3e`):** enrich_transistor_led_drivers (signal_detectors.py:4079-4115) only follows a resistor on the load net to an LED; an LED pin directly on the drain/collector/emitter is never credited. Distinct from KH-740.

### KH-1231: TR-DET records carry no NPN/PNP reading, although lib_id, keywords and description carry it (on the remainder: 74 NPN / 9 PNP / 34 unread)

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 25 `bjt-polarity-unread`); checked by the harness at `7ed10f3e`

- Symptom: TR-DET records carry no NPN/PNP reading, although lib_id, keywords and description carry it (on the remainder: 74 NPN / 9 PNP / 34 unread). With it, the Task 26 N/NPN-on-rail rule would remove about 74 more false LD-DET: jotego TR1-3, emitter followers, phototransistors.
- Reach: 117 BJT LD-DET with a collector on a rail (198-unit census).
- Partly fixed in this wave (`35e61947`, class `fix-lddet-npn-collector`): a BJT that reads NPN from the symbol, keywords, description or one of 50 cited part numbers, with its collector on a supply rail, is an emitter follower. 102 LD-DET records are relabelled TR-DET. Open: BJTs whose polarity is not read, and the PNP side (which keeps today's reading).
- Evidence: `E/task-26-report.md` known-false item 5, Fix round 2 KH 2.
- Wave: 12d.

**Harness check (`7ed10f3e`):** 35e61947/7ed10f3e add _names_npn (signal_detectors.py:3659-3671, 50 NPN part numbers in parts.py:789) used only in the LED enrichment; TR-DET records still carry no NPN/PNP field. Wording matches.

**2026-11-19 addendum (Wave 12c filing `spice-pnp-by-part-name`, `kh-filings-wave12c.md` B item 43, folded in by the harness as a duplicate):** Symptom: the SPICE transistor bench treats a PNP named only by its part number (BC857, 2N3906) as NPN. Pre-existing. Check KH-1231 first. Evidence: `D/reviews/task-37-review.md`.
  Harness check (`ea5f7fd1`): spice_templates.py:1193 is_pnp = 'PNP' in lib_id only (also spice_results.py:541); Transistor_BJT:BC857 / 2N3906 lib_ids carry no 'PNP', so the bench uses NPN_GENERIC. KH-1231 (open) is the missing NPN/PNP reading on TR-DET; the bench is its consumer and would take the TR-DET field once it exists. Addendum to KH-1231: the SPICE transistor bench (spice_templates.py:1193, spice_results.py:541) reads polarity from 'PNP' in lib_id only, so a PNP on a part-number symbol (Transistor_BJT:BC857, 2N3906) is benched as NPN; it should read the TR-DET polarity once KH-1231 adds it.

**2026-12-08 (Wave 12d-2 move, target 3.1):** moves whole to 3.1 (it needs a new NPN / PNP field; no new keys in 3.0.3).
  Handoff note (`kh-filings-wave12d-2.md` C): KH-1325 (R-R5: KiwiSDR `5V_NEG` rail_voltages +5.0 on 2 u stays); KH-1231 (C2: needs a new NPN / PNP field; no new keys in 3.0.3). (C16)
  Harness check (`02768499`): Ruling: W2/RULINGS-12d-2.md §2 'To 3.1: ... KH-1231 (C2: needs a new field)'. Gate tip: 12,947 BJT TR-DET records, keys = reference, value, lib_id, type, base/collector/emitter nets, collector_is_power, emitter_is_ground, load_type, base_resistors, base_driver_ics, base_pulldown, emitter_resistor: no NPN/PNP field. _names_npn (signal_detectors.py:3889) still feeds only the LED emitter-follower rule (:4322). SPICE still reads polarity from lib_id only: spice_templates.py:1193, spice_results.py:527. No commit in 8991649f..02768499 adds the field.

### KH-1225: CERT-001 suggests CE RED only for an RF chain, never for a wireless module

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 19 `cert-ce-red-modules`); checked by the harness at `7ed10f3e`

- Symptom: CERT-001 suggests CE RED only for an RF chain, never for a wireless module. A lone ESP32-WROOM board (LoRa-PV after Task 1) gets FCC Part 15 without CE RED.
- The CE RED `reason` also says "RF transceiver detected" for a chain with no transceiver.
- Evidence: `E/task-1-report.md` Concern 2, `D/reviews/task-27-review.md`.
- Wave: 12d.

**Harness check (`7ed10f3e`):** domain_detectors.py:5626-5675 at 7ed10f3: CE RED only in the rf_chains branch, with reason 'RF transceiver detected' even when parts come from chain components (no transceivers); the module branch adds FCC Part 15 only. Residue of KH-999/1000 (closed in 12b).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** the fix adds 2,182 info findings (CE RED on every wireless-module board); accepted after a 30-row sample.

### KH-1224: the Fanstel BT840 / BT840F nRF52840 module is in no WL-001 / CERT-001 radio list

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` B item 18 `bt840-radio-family`); checked by the harness at `7ed10f3e`

- Symptom: the Fanstel BT840 / BT840F nRF52840 module is in no WL-001 / CERT-001 radio list. On FreeSK8 NRF52 dongle U1, the board's only FCC hint came from a crystal's rescue name, and Task 1 removed that.
- Evidence: `E/task-1-report.md` Concern 1.
- Wave: 12d.

**Harness check (`7ed10f3e`):** No 'bt840'/'fanstel' in any product list. FreeSK8 NRF52 Dongle at 365aea9: CERT-001 'Wireless module detected: Y1' (crystal's rescue name carries the project's nRF52); symbol_name now strips that suffix, so U1 BT840F leaves no hint.

### KH-1223: difference amps (`Amplifier_Difference:AD8276`, INA105/117/13x/14x) fall to `comparator_or_open_loop` in OA-DET, for the same reason as KH-1018

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 17 `difference-amp-opamp`); checked by the harness at `7ed10f3e`

- Symptom: difference amps (`Amplifier_Difference:AD8276`, INA105/117/13x/14x) fall to `comparator_or_open_loop` in OA-DET, for the same reason as KH-1018.
- Reach: E 15-40 records.
- Evidence: `D/surveys/survey-E.md`.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** is_instrumentation_amp('AD8276', library='Amplifier_Difference') and INA105/117/133/149 = False at 7ed10f3 (parts.py:841-866 cover Amplifier_Instrumentation and in-amp PNs only). Same shape as KH-1018 (closed in 12b).

**2026-12-13 addendum (Wave 12h filing `current-monitor-read-as-opamp` (Task 9 exposure, final-S M3, ledger CL-S, U10; the sixth T9-I1 list), `kh-filings-wave12h.md` B item 24, folded in by the harness: this KH already covers it):**
The op-amp value keyword `"ina13"` (`signal_detectors.py:3279`, older than the range, meant for INA13x difference amplifiers) also matches the INA138 / INA139 high-side current-shunt monitors, so OA-DET reads one as an op-amp once its `~` pins are read. Repro: skalidindi3 kicad-colors `example_project/example.sch` U1 `Amplifier_Current:INA138` (pins `~` 1 out, `+` 3, `-` 4): "Op-amp U1 comparator_or_open_loop" (info), not at base; a current monitor has a transconductance input stage and its gain is set by the output load resistor. 1 record (`H/close/known-false-current-monitor-read-as-opamp.tsv`).
  Harness check (`a7ede805`): skalidindi3/kicad-colors example_project_example.sch U1 INA138 (Amplifier_Current:INA138): at the tip, OA-DET comparator_or_open_loop, info (-IN +5V, +IN __unnamed_4, out /5C185A01/TRIP); none at base. It is admitted by the keyword 'ina13' (signal_detectors.py:3280 at a7ede805; :3279 at 688378fb). The ina2 / ina8 / ina90 exclusion (:3302) and is_instrumentation_amp (library Amplifier_Current) do not stop it. KH-1223 (open, Wave 3.1) covers OA-DET admitting INA105 / 117 / 13x / 14x and reading them as comparator_or_open_loop through the same keyword family, and INA138 / INA139 are INA13x by name. Note: Addendum to KH-1223: INA138 / INA139 are high-side current-shunt monitors (library Amplifier_Current) that the 'ina13' keyword also admits, so a fix keyed only on the Amplifier_Difference library would miss them. 1 info record, new at the tip through the `~` reading.

### KH-1222: a feedback chain with a two-resistor bottom arm, or FB behind a series resistor, is not read as a divider

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 16 `fb-series-chain`); checked by the harness at `7ed10f3e`

- Symptom: a feedback chain with a two-resistor bottom arm, or FB behind a series resistor, is not read as a divider. KH-1007 removed the 82 partial series-arm records; reading the full chain would add divider records and estimates. KH-1005 (`_merge_series_dividers`) is its home.
- Evidence: `D/surveys/survey-D1.md`, `E/task-20-report.md` reach split.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** _merge_series_dividers (signal_detectors.py:399) extends only through pass-through nodes with no IC pin, so a bottom arm whose junction is the FB pin, or FB behind a series R, is not chained. task-20 report items 6-13 list the shapes. Distinct from KH-1005 (duplicate sub-pair record), which is only the fix site.

### KH-1221: some real RF networks were found only from a wrong `sma`-in-word seed, and the seed fix loses them

**Severity:** LOW
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 15 `rm-det-seed-gaps`); checked by the harness at `7ed10f3e`

- Symptom: some real RF networks were found only from a wrong `sma`-in-word seed, and the seed fix loses them. Causes:
  - an antenna typed `ic` becomes the walk's target IC (OtterCam AE1 U.FL);
  - a 0R series resistor stops the walk (mikoto R11);
  - the RF-IC word list lacks AP62xx;
  - CONSMA / BWSMA connector part numbers are missed.
- Reach: E 300-370 lost true records. Examples: brendose RFM69, JFI12 nRF24, OLIMEX SX1276, EnhancedRadioDevices RFM95, GoodEarthWeather HF LPF.
- Evidence: `D/surveys/survey-E.md`, `E/task-3-report.md` hand-checks.
- Wave: 3.1.

**Harness check (`7ed10f3e`):** detect_rf_matching (domain_detectors.py:1346-1460): the BFS admits only capacitor/inductor/ferrite_bead (the 'ohms' field is dead); the first `ic` met becomes target_ic; _rf_keywords lack ap62; _SMA_WORD misses 'consma' / 'bwsma-kwe' (probe False). **Correction:** Any series resistor stops the walk, not only a 0R one (resistors are never admitted).

### KH-1219: these detectors still build `combined = value + full lib_id`, so a library nickname can admit a part:

**Severity:** LOW
**Placement:** v3.0.4, wave 13c (stretch)
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 13 `nickname-readers`); checked by the harness at `7ed10f3e`

- Symptom: these detectors still build `combined = value + full lib_id`, so a library nickname can admit a part:
  - eleven domain detectors (`domain_detectors.py:2416, 2605, 2827, 3647, 3834, 4148, 4255, 4382, 4557, 4685, 5136` at `de28149d`);
  - RS-001's load-switch set;
  - the PR power-dissipation sub-topology;
  - `_non_reg_ic_keywords`;
  - PS-001's `match_ic_keywords`. Task 13 measured AP2112 in an `Adafruit ESP32 Feather` library listed as its own sequencing load; Task 15's self-load guard hides it but does not remove the nickname read.
- Also: the prefix rescue form `<proj>-rescue_<sym>-<lib>` (about 100 parts) is not stripped by `symbol_name`.
- Evidence: `D/surveys/survey-D2.md`, `E/task-13-report.md` Concern 1, `D/reviews/task-1-review.md` Minor 3.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** The 11 cited lines at f254cb2 are all 'combined = val + " " + lib' with lib = full lib_id (at 7ed10f3 they sit at :2431, :2621, :2843, ...). symbol_name('x-rescue:x-rescue_AMS1117-Regulator_Linear') is returned unchanged (detector_helpers.py:106-120). **Correction:** The list is not complete: domain_detectors.py at 7ed10f3 has at least 14 more value + full-lib_id reads (val_lib at :311, 456, 623, 693, 721, 886, 943, 1097, 1234, 1568, 1779, 1851, 1906, 2053). symbol_name also leaves the once-rescued '<name>-<library>' form in a '<project>-rescue' library that its own docstring claims to strip.

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, :):**
`power_budget` keyword matching also reads project-library nicknames (`RetroWiFiModem`, `Custom_ESP32`). The KiCad stock nicknames (`Amplifier_Operational`, `Interface_USB`) are useful category words there: 11,669 estimates / 4,729 units use them. Strip only non-stock nicknames. (Survey B.)
  Harness check (`ea5f7fd1`): system_analyses.py:1630-1637 (analyze_power_budget): search_str = value.lower() + ' ' + lib_id.lower() (full lib_id incl. nickname) matched against ic_current_estimates. KH-1219's list does not name power_budget, so this adds a consumer; no contradiction. 11,669 / 4,729 not re-measured.

**2026-11-24 addendum (Wave 12d note D4, `kh-filings-wave12d.md` D, filed here by the harness):** Tip detector_helpers.py:739-746 reads `value + ' ' + lib_id` (the whole lib_id). Probe: {'value':'AMS1117','lib_id':'husb238_board:AMS1117'} -> True (PD controller), 'Regulator_Linear:AMS1117' -> None. Latent, reach 0 as stated. Do not file a new KH: add an addendum to KH-1219 (value + full lib_id lets a library nickname admit a part), naming `type_c_cc_controller` (detector_helpers.py:739) as another reader.

**2026-12-08 addendum (Wave 12d-2, `kh-filings-wave12d-2.md` C18):** 5 of Task 5's 30 added thermal errors rest on nickname-keyword loads (sneakylizard123-4 STM32H743 x3: U4 TLV75733 with LAN8742A at 150 mA; Churrosoft OpenEFI-Wideband wideband_v2 U10 XC6206P332MR, whose +3V3 load holds U12 TJA1042 at 80 mA; xboxoneresearch ASPECT2-PCB U15 TLV75533, FT4232H + 93LC56B 55 mA). (C18, as reworded by the harness check)
  Harness check (`02768499`): Gate tip power_budget: sneakylizard123-4/STM32H743 kicad_STM32H743 + 2 restore_backup copies, U4 TLV75733PDBV +3.3V 410 mA with U8 LAN8742A at 150 mA ('ethernet' only in `Interface_Ethernet`); Churrosoft/OpenEFI-Wideband pcb_wideband_v2_wideband_v2 thermal TS-002 error 'U10 (XC6206P332MR) Tj 118 C' added (none at base), its +3V3 load 220 mA holds U12 TJA1042T3118 at 80 mA ('stm32' only in `OpenEFI-STM32-rev3`); xboxoneresearch ASPECT2-PCB ASPECT2.kicad_sch U15 TLV75533PDBVR (Vout None -> 3.3) +3.3V 225 mA with FT4232H 50 mA (`Interface_USB`) + 93LC56B 5 mA (`Memory_EEPROM`) = 55 mA of nickname keywords. sneakylizard and xboxoneresearch have no thermal unit in the gate, so their thermal errors are not checked here. TJA1042 is U12, not U10: U10 is the regulator that carries the error.

**2026-12-08 addendum (harness, the KH-1021 residue):** the isolation reader still reads a project library nickname by its category words (`domain_detectors.py:331-339`): oihdesigns Micro-DMM `KiCad_Backplane_Isolated_ADS1256` IB-DET lists U2 / U3 TPS7A4901 and U6 ADS1256 (3 entries / 1 u, base = tip; PS1 MEJ1S0509SC is a real isolated DC-DC). KH-1021 closes with this as a declared residual (`RULINGS-12d-2.md` §2); it is the same nickname shape as this entry.

### KH-1217: thermal TP-001 reports "0.0 mm from Ux" for every MLCC on a PCB whose footprints all sit at the origin

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 11 `thermal-unplaced-tp001`); checked by the harness at `7ed10f3e`

- Symptom: thermal TP-001 reports "0.0 mm from Ux" for every MLCC on a PCB whose footprints all sit at the origin. oihdesigns Isolated_ADS1256 gives 73 records in 2 units; Task 13's restored TPS7A4901 adds 62 of them.
- Evidence: `D/surveys/survey-D2.md`, `E/task-13-report.md` thermal.
- Wave: v3.0.4 (was 12f).

**Harness check (`7ed10f3e`):** analyze_thermal.py:695-745 has no unplaced-board test. Micro-DMM Isolated_ADS1256: 75/75 footprints at (0,0); 7ed10f3 sch+pcb+thermal run gives 62 TP-001, all 'is 0.0mm from U2 (TPS7A4901DGNR)' (0 at 365aea9).

### KH-1216: DRV8874 / DRV8876 / DRV8245 motor-driver pins `OUT1`/`OUT2` strip to `OUT` and read as a regulator output (PR-DET `ic_with_internal_regulator` on a motor net)

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 10 `motor-driver-out-pins`); checked by the harness at `7ed10f3e`; part list corrected by the product's 12b acceptance reply (2026-11-17)

- Symptom: the pin-role parse strips trailing digits (`signal_detectors.py:1877`), so `OUT1`/`OUT2` read as `OUT` (Vout) and `IN1`/`IN2` as `IN` (Vin). DRV8874 / DRV8876 / DRV8245 motor drivers then get a PR-DET `ic_with_internal_regulator` record whose rail is a motor output net, plus a DO-DET "missing capacitors" twin.
- Reach (product list, re-counted by the harness on the 12b std candidate snaps): 17 PR-DET records + 17 DO-DET twins in 10 units: edwindertien/foundscape anarchitechno-box U11/U12/U20/U21 (DRV8245); humanlab-network/bionico U5; bismarx-v1/Sumec-MiniSumo-HW MK IV IC2/IC3, MK V Pro U2/U3, MK V IC2/IC3 (DRV8874); airsoftak25/NeoSumec MK3 v1.5 IC1/IC2 (DRV8874); brown-studios/minuet v3 + v4 U6 and MadsRudolph/curtain-drive (both revs) U2 (DRV8876). Also Filip83 BuildingBlocks U45 DRV8837 (PR-DET LDO, input rail `IN1`). DRV8301 / DRV8302 / DRV8323 records on +5V / VDD / VCC are right (real internal regulators) and stay.
- Evidence: `D/surveys/survey-D2.md` "New KHs" (it named DRV8871 / DRV8243 / DRV883x, the wrong parts: 0 PR-DET on 63 such files).
- Wave: 12d.

### KH-1214: `usb_esd_ic` (`schematic/system_analyses.py:2652`) and EMC IO-001's PCB value list (`emc_rules.py:966`) keep their own ESD word lists, separate from the new …

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 8 `usb-esd-ic-list`); checked by the harness at `7ed10f3e`

- Symptom: `usb_esd_ic` (`schematic/system_analyses.py:2652`) and EMC IO-001's PCB value list (`emc_rules.py:966`) keep their own ESD word lists, separate from the new `detector_helpers.is_tvs_diode`.
- Evidence: `D/surveys/survey-F.md`.
- Wave: later 3.0.3.

**Harness check (`7ed10f3e`):** system_analyses.py:2651-2662 at 7ed10f3 (usb_esd_ic loop over esd_keywords, value + full lib_id) and emc_rules.py:966-968 (own ESD word tuple) do not call detector_helpers.is_tvs_diode (:412). No open KH covers it (KH-1075 lists other word lists).

### KH-1213: LM2676 and LM2678 run at 260 kHz (SNVS031N / SNVS029L p1) but have no `_KNOWN_FREQS` row

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 6 `lm2676-lm2678-frequency`); checked by the harness at `7ed10f3e`

- Symptom: LM2676 and LM2678 run at 260 kHz (SNVS031N / SNVS029L p1) but have no `_KNOWN_FREQS` row. 1 LM2676 is typed LDO, and about 7 LM2678 records sit at the 500 kHz default.
- Evidence: `D/surveys/survey-C.md` C-P5.
- Wave: v3.0.4 (was 12g), or a table follow-up.

**Harness check (`7ed10f3e`):** lookup_switching_freq('LM2676'/'LM2678'/'LM2678S-12') = None at 7ed10f3 (no _KNOWN_FREQS row, parts.py:500). 365aea9 outputs: LM2678 x6 at 500 kHz topology_default (SAP-Extended x2, Medulla x4) + LM2676SX-12 x1; 7 more LM2678 records are topology unknown with no frequency. alorenzo175 isensor_olinuxino LM2676: LDO at 365aea9, switching/500 kHz default at 7ed10f3 (run). **Correction:** '1 LM2676 is typed LDO' is stale at the candidate (now switching at the 500 kHz default). The 500 kHz count is 6 LM2678 + 1 LM2676, plus 7 LM2678 typed unknown.

### KH-1211: stepper/bridge-driver sense pins `BRA`/`BRB` (TMC7300, TMC22xx) are not read as sense pins

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 4 `driver-bridge-sense`); checked by the harness at `7ed10f3e`

- Symptom: stepper/bridge-driver sense pins `BRA`/`BRB` (TMC7300, TMC22xx) are not read as sense pins. Their shunts are real sense resistors, but they only matched by luck before; RCMgames RCM-Hardware-BYTE R3-R10 (−8 CS-DET) is lost by design under E-P4.
- Reach: 95 units carry BRA/BRB pins (rg).
- Evidence: `D/surveys/survey-E.md`, `E/task-29-report.md`.
- Wave: 12d.

**Harness check (`7ed10f3e`):** BRA/BRB in neither _SENSE_PIN_PREFIXES (signal_detectors.py:1433) nor _integrated_csa_pins (:1614). Follow-on to KH-1025 (closed in 12b; its Corpus note ISSUES.md:1076 already records the BRA/BRB luck). Reach 95 units not re-measured.

### KH-1208: a part whose reference starts with an unmapped first letter (`MT.C1`, `BC1`, `bC*`), drawn on a `Device` R/C/L/D/Q symbol, is typed `other`

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**Discovered:** 2026-11-17, product v3.0.3 Wave 12b handoff (`kh-filings-wave12b.md` A item 1 `unmapped-letter-symbol`); checked by the harness at `7ed10f3e`

- Symptom: a part whose reference starts with an unmapped first letter (`MT.C1`, `BC1`, `bC*`), drawn on a `Device` R/C/L/D/Q symbol, is typed `other`. The passives next to correctly typed regulators therefore vanish. Task 4 produced about 12 false DO-DET "missing capacitors / decoupling" and 1 false PU-001 this way: Antigo89 MT.U1, Charading Saturn60 BU1, FEASTorg / williamweatherholtz R-78 blocks.
- Reach: 3,242 parts / 380 units, adds-dominant.
- Evidence: `D/surveys/survey-B.md`, `E/task-4-report.md` Concerns 2.
- Wave: v3.0.4 (was a later 3.0.3 wave; the classify-residue task with KH-1400 / 1401 / 1402 / 1429 / 733).

**Harness check (`7ed10f3e`):** kicad_core/classify.py:156-340 at 7ed10f3: classify_component('MT.C1'|'BC1'|'bC3','Device:C',...) = other on both sides; no full-prefix row, no Device-symbol fallback. Distinct from KH-1084 (Regulator_Switching on unmapped prefix, closed in 12b) and KH-1054/1033 (closed). Reach 3,242/380 not re-measured.

**2026-12-08 addendum (Wave 12d-2 filing `classify-unmapped-letter-symbol`, `kh-filings-wave12d-2.md` A item 10, folded in by the harness as a duplicate):**
 - Severity: LOW.
 - Symptom: a single unmapped reference letter (`E_RTS_R1`, `N…` on `Q_*`, `Z…` on `R` / `D` symbols) stays `other` although the symbol names the part: 556 parts / 87 u (49 on new entries). Declared known-false: aeonSolutions `CHIP_PU` PU-001 (pull-up `E_RTS_R1` on letter E).
 - Wave: v3.0.4 (was 12d-3; with the whole entry).
  Harness check (`02768499`): Reproduces. Probe at tip: classify_component E_RTS_R1/E1 on Device:R, N1 on Device:Q_NMOS_GSD and Q_NPN_BEC, Z1 on Device:R / Device:D / D_Zener -> other. Also MT.C1 / BC1 / bC3 on Device:C -> other. Gate tip recount (type other, single-letter reference prefix, a symbol with a designator letter): 552 parts / 87 u (N 226, M 83, Z 69, B 60, E 57), against the claim of 556 / 87. ISSUES.md KH-1208 (open, Wave 12b) has the same function and symptom: 'a part whose reference starts with an unmapped first letter (MT.C1, BC1, bC*), drawn on a Device R/C/L/D/Q symbol, is typed other', reach 3,242 parts / 380 u. KH-1239 is also queued 'with unmapped-letter-symbol'. Note: File as a KH-1208 addendum (the single-letter subset: E_RTS_R1, N on Q_*, Z on R / D; 552 parts / 87 u; aeonSolutions CHIP_PU PU-001 known-false) and set KH-1208's wave to 12d-3. Do not file a new KH.

### KH-1191: `.kicad_dru` text variables whose value holds `${…}`, nested empty values and nested built-ins load where KiCad refuses

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/project.py:1093-1101` (`resolve()` returns `'\0'`, read as resolved, for built-in names and for any value containing `${` / `@{`)
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** kicad-cli 10.0.8 refuses, ours loads: `${${FOO}}` with `FOO=${BAR}`; `${${FOO}}` with `FOO=""`; `${${TITLE}}` with title "T" and with no title block; also a plain `${FOO}` with `FOO=${BAR}` (not in the handoff; the product's own `nested2.tsv` shows it). Control: `FOO=BAR`, `BAR=x` loads in both.
**Fix direction:** follow KiCad's single expansion pass. Related KH-924.

### KH-1187: DS-003's datasheet walk counts PDFs in dot-folders, including a `.sync-*` stage left by a killed sync

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**File:** `skills/kicad/scripts/schematic/audits.py:308-309` (`os.walk` prunes only `extracted`); stage made at `datasheets/distributor_core/sync.py:435`, removed in `finally` at `:441-442`
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** code read: a SIGKILLed sync leaves the stage, and its files feed the DS-003 summary "(N files)" (`:349`) and `datasheet_file_count` (`:357`); any other dot-folder is counted too.
**Fix direction:** prune dot-folders in the walk.

### KH-1183: non-finite PCB numeric fields write NaN / Infinity into the JSON; `1.2.3` (and a schematic `1e400`) still trace back

**Severity:** LOW
**Placement:** v3.0.5
**File:** `skills/kicad/scripts/pcb/reader.py:849-851` (no finiteness guard on `float(width)` / point coordinates); `kicad_core/sexp.py:227`, `:256-262` (`_fix_point` skips tokens ending in a digit or `.`); `kicad_core/coords.py:14`
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** `(width nan)`: rc 0, `width_distribution {"NaN": 1}`, `min_track_width_mm: NaN`. PCB point `1e400`: rc 0, writes `Infinity` (`total_track_length_mm` …). `1.2.3`: ValueError traceback on the PCB (`reader.py:849`) and the schematic. Schematic `1e400`: OverflowError at `coords.py:14`. (The handoff said `1e400` traces back on the PCB; it writes Infinity there.)
**Fix direction:** the rest of KH-494 item 1: one finiteness check on every numeric field the readers keep.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** the named cases are fixed (f08baeb6). Open, reproduced at the tip: a symbol `(unit nan)` and a zone `(priority nan)` end in a ValueError traceback; a legacy `(dimension nan)` writes NaN into the JSON with no diagnostic. The last breaks JSON consumers.

### KH-1181: `.kicad_dru` grammar check skipped for a condition or bound holding `${` / `@{`; `(min "")` says "Syntax error" where KiCad says "Missing min value."

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/project.py:1191-1193` (condition), `:872` (bounds), `:974-975` (`(min "")`)
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** `A.NetClass == '${FOO}' &&` with `FOO=x`: KiCad refuses, ours loads (the same condition without a variable gives "Could not parse expression."), so the exemption can only under-refuse. `(min "")`: KiCad 10.0.7 `drc_rule_parser.cpp:728-732` reports "Missing min value." when the expression parses empty; ours "Syntax error".
**Fix direction:** check the grammar after variable expansion; match KiCad's message for an empty bound.

### KH-1180: `.kicad_dru` quoted `(layer "outer")` / `(layer "inner")` loads where kicad-cli 10.0.8 refuses it

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/project.py:1142-1147` (`_dru_layer_known` accepts `outer` / `inner` without knowing they were quoted)
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** quoted forms: KiCad refuses, ours loads; unquoted `(layer outer)` loads in both. Corpus reach 0 of 727 `.kicad_dru` files.
**Fix direction:** keep the quoted flag through to the layer check.

### KH-1179: `.kicad_dru` conditions naming an unknown property, function or item load where KiCad refuses the file

**Severity:** LOW
**Placement:** v3.0.4, wave 12f (stretch)
**File:** `skills/kicad/scripts/kicad_core/project.py:1002-1007` (`_dru_condition_error`: "Property and function names are not judged")
**Discovered:** 2026-11-16, product v3.0.3 Wave 12a handoff (product verified); re-verified by the harness at `08879e2d`
**Symptom:** `A.Bogus == 'x'`, `A.bogusFn('x')`, `Q.Type == 'track'`: kicad-cli 10.0.8 refuses the file, ours loads (`custom_rules_error` None).
**Fix direction:** needs KiCad's property / function registry (product R-B4). Related KH-924.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** see the sentinel-rule oracle on KH-924.

### KH-1124: DP-001 gives an untyped differential pair the 50 ps default skew budget

**Severity:** MEDIUM (false errors once the #61 pair fix widens reach)
**Placement:** v3.0.4, wave 12i
**File:** `skills/emc/scripts/emc_rules.py:2324` (default budget); `emc_formulas.py:739` (USB-FS = 10,000 ps), at `6b9767e1`
**Discovered:** 2026-11-15, product v3.0.3 triage survey (guarded A/B with the #61 fix)
**Symptom:** bare USB D+/D- DP-001 goes 4 → 40 after the #61 fix; generic pairs 30 → 439.
**Fix direction:** skip pairs typed only `differential` with no protocol and no budget (ruling R2 (a)); give USB D+/D- the USB-FS budget. With KH-487.
**Gate budget (when fixed):** DP-001 on the #61-widened pairs.

### KH-1125: `power_budget` ignores net ties (GitHub #50 gaps A + B)

**Severity:** LOW-MEDIUM
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/system_analyses.py:1462-1507`, at `6b9767e1`
**Discovered:** 2026-11-15, product v3.0.3 triage survey (issue #50)
**Symptom:** (A) a regulator is not attributed across a net tie: 20 regulators / 18 units / 11 repos; (B) an IC is counted on every tied rail: 30 units / 18 repos.
**Fix direction:** treat a net-tie group as one rail through the shared `conductor_of` predicate (ruling R3 (a)).
**Gate budget (when fixed):** `power_budget` values on ≤ 48 units.

### KH-1126: rail voltages are not shared across a net tie (GitHub #50 gap C)

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/schematic/pipeline.py:323-375` (`build_rail_map`), at `6b9767e1`
**Discovered:** 2026-11-15, product v3.0.3 triage survey (issue #50)
**Symptom:** 180 tie groups / 156 units / 74 repos, 376 nets miss the voltage of their tied rail; 13 groups conflict.
**Fix direction:** propagate a rail voltage across a tie group; report the 13 conflicting groups instead of picking one.
**Gate budget (when fixed):** `rail_voltages` gains on 376 nets / 156 units.

### KH-1127: 1,926 single-layer zones report `fill_ratio` > 1.0

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2
**File:** `skills/kicad/scripts/pcb/` zone fill area (PCB `--full`), at `6b9767e1`
**Discovered:** 2026-11-15, product v3.0.3 triage survey (PCB `--full` outputs dated 2026-11-14)
**Symptom:** 1,926 single-layer zones with `fill_ratio` above 1.0 (silk / mask ~1,660, copper ~266). A different cause from KH-644 (multi-layer zones).
**Fix direction:** find why the filled area exceeds the outline area on one layer (overlapping fill polygons counted twice, or outline area of the wrong layer).
**Gate budget (when fixed):** `fill_ratio` values on those zones; GP-004 where it reads them.

### KH-1128: ES-002 reports errors on devices that have no ground pad at all

**Severity:** LOW-MEDIUM (22 false errors)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py` (ES-002), at `6b9767e1`
**Discovered:** 2026-11-15, product v3.0.3 triage survey (EMC regen 2)
**Symptom:** 22 ES-002 errors on devices with no ground pad.
**Fix direction:** skip (or report as not applicable) a device with no ground pad instead of measuring a ground distance.
**Gate budget (when fixed):** 22 ES-002 removals.

### KH-1120: PM-002 emits a finding for an edge-mount part the rule itself calls by-design

**Severity:** LOW (v3.0.3; finding noise)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/assembly.py:472-474` (`elif is_edge_mount: severity = 'info'`, suffix "edge-mount footprint — by-design at board edge"; the RF-module branch at `:468` is the same), `:510-527` (the part is still added to `edge_close` and emitted), at `365aea94`
**Discovered:** 2026-11-15, SacMap rev2 soak runs 12 (Claude Opus 5.5) + 13 (Codex) at the v3.0.2 release (`2c645996`, analyzer code = `365aea94`; product report), verified by code read at `365aea94`
**Symptom:** the soak's PM-002 reads as a by-design info finding on a part inside the outline; it pads the finding counts with something the rule already knows is intended.
**Caveat:** if the soak's part is not in the edge-mount keyword list, this is KH-753 instead.
**Fix direction:** for an edge-mount / RF part at clearance >= 0, record a placement observation (or count) instead of a finding; keep a finding for an overhang or an antenna-clearance problem.
**Gate budget (when fixed):** PM-002 info findings removed on edge-mount / RF parts inside the outline (measure).

### KH-1121: DC-002 passes an IC when any of its pins has a cap, so a supply pin that is not recognised as one (U4 `VBUS`, typed `passive`) loses its check

**Severity:** LOW-MEDIUM (v3.0.3; missed decoupling; mechanism inferred from code)
**Placement:** v3.0.4, wave 12g (stretch)
**File:** `skills/emc/scripts/emc_rules.py:774` (`ics_with_caps = {e.get('ic', '') for e in decoupling}`, per IC) and `:797`; `skills/kicad/scripts/pcb/assembly.py:85-92` (`_ic_signal_nets`: a pad is a rail only by power-like net name, `power_in` / `power_out` type or `_SUPPLY_PIN_NAME` `:15-16`, which has no `VBUS`), at `365aea94`
**Discovered:** 2026-11-15, SacMap rev2 soak runs 12 (Claude Opus 5.5) + 13 (Codex) at the v3.0.2 release (`2c645996`, analyzer code = `365aea94`; product report), verified by code read at `365aea94`
**Symptom:** SacMap U4: DC-002 does not flag its passive-typed VBUS supply pin. Reading the code, the check is satisfied for the whole part by a cap on any other pin, and a `passive` VBUS pin is neither rail nor signal. Not reproduced (design not accessible).
**Fix direction:** check coverage per supply pin and recognise a `passive` pin as a supply by full name (the schematic's `_SUPPLY_PIN_FULL_NAME`, `schematic/net_analysis.py:302`, already matches VBUS; sharing it would also help KH-926).
**Gate budget (when fixed):** DC-002 additions on ICs with an uncovered supply pin (measure).

**Ruling 2026-12-22 (v3.0.4):** (R16) lands only if the exempt-pin list brings a 50-row sample under 5 % false.

### KH-1108: RC junction-load rule trusts library pin types; RC direction wrong when the resistor's far end is the source

**Severity:** LOW (v3.0.3)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/signal_detectors.py:527-542` (`_feeds_inputs_only`: an IC pin counts as a filtered input when its library `pin_type` reads `input`), `:719-727` (`detect_rc_filters` direction: `in_net, out_net` assigned from the R and C far ends without asking which end is driven), at 365aea94
**Discovered:** 2026-11-13, product v3.0.2 Wave 11e handoff (peer review of the junction-load rule, item 4), re-read by the harness at `365aea94`
**Symptom:** (1) Wave 11e frees a divider top resistor for RC pairing when its far net holds only caps and IC pins typed `input`. A reference or output pin that a library types `input` (VREF, TS, RFout) passes the same test, so the feeding resistor of a reference or output node is freed and paired as an input filter. (2) Pre-existing, for every non-divider resistor: when the resistor's far end is the source, the filter is reported backwards. Example: Quansheng UV-K5 R20, reported as a low-pass with input `__unnamed_130` and output `LM2904A_OUT` (the op-amp output). The handoff named R77, but R77 pairs no RC filter at 206403e, at the A / A+C steps or at 365aea94.
**Measured at the Wave 11e gate (2026-11-13):** 132 B additions on 65 units in the std gate: 125 real, 7 false. The 7 false ones land on a pin the library types `input` that is not a filtered input. These are BQ24650 VREF (R9 / C16, Dodokamel2005/EPS-, "low-pass -> VREF" at 30 Hz: C16 is the reference's bypass cap) and MAAM-011100 RFout x1 / RFin x5 (loxodes/vna, R + C "RC-network" at 15.9 MHz on an RF amplifier's ports: bias / match parts). The other 125 read as real filters (76 on op-amp + inputs, ADC AIN, enable / reset / standby delays, INA219 IN-). Record: `results/v302_w11e_gate_aux/b_adds_review.json`.
**Fix direction:** (1) require the pin's name or role to read as a signal input (not REF / TS / OUT / RF*), or check that no other pin on the node drives it; (2) orient the filter from the driving side (an IC output / power pin on one end) before naming input and output.
**Gate budget (when fixed):** RC-DET removals on junction-load pairs whose far pin is a reference or output (expected few); RC-DET input_net / output_net swaps on the source-at-far-end class (measure).

**2026-12-11 addendum (product 12h survey; Wave 12d `023e591d`, the KH-1277 fix):** 16 RC-DET records that `023e591d` added are false: the cap's far node is an op-amp output (asmr `cv_to_3v3` C13 / C14, mort13 `braids_v50_2` C13 / C14 and the rest), so these are feedback caps, not filters. 12d's survey judged them right; the product now declares them known-false (info grade). A guard that rejects an RC pair whose cap far node holds an IC output reaches 4,489 records / 1,271 u at `16113275`, unjudged (product's count). Wave: v3.0.4.
  Harness check (`16113275`, `--no-hierarchy`): asmr-systems development-boards `eurorack_to_3v3/cv_to_3v3.kicad_sch` RC-DET 0 at v3.0.2 (`6b9767e1`) → 8 at the tip, 4 of them on C13 / C14: R19 / R20 + C13 with ground net `cv_3v3_1`, R21 / R22 + C14 with `cv_3v3_3`; each net holds U9's output pin. mort13 mutable_eurorack_kicad `braids_v50_2.kicad_sch` RC-DET 7 → 15, 4 on C13 / C14: R28 / R30 + C13 on `PARAM1_CV`, R31 / R32 + C14 on `PARAM2_CV`; each holds IC7 `OUT`. The guard's 4,489 / 1,271 u reach is not measured here.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (open; the harness took the 16 RC-DET addendum at the 12d-3 acceptance): exact list at the 12h tip, `H/close/known-false-extra-12h.jsonl` set `R-SN6`: asmr `eurorack_to_3v3_cv_to_3v3` R19 / R20 / R21 / R22 / R25 / R26 / R27 / R28 (U9 `~` output on the cap far node), mort13 `braids_hardware_design_pcb_KiCad_braids_v50_2` R28 / R30 / R31 / R32 / R39 / R40 / R41 / R42 (IC7 OUT). 12h does not move these units.
  Harness check (`a7ede805`): Gate, base and tip identical: asmr-systems eurorack_to_3v3_cv_to_3v3.kicad_sch RC-DET 8 = R19/R20+C13, R21/R22+C14, R25/R26+C15, R27/R28+C16; each cap joins U9 pin 1 (output, pin name '~') and U9 pin 2 (-). mort13 braids_hardware_design_pcb_KiCad_braids_v50_2.kicad_sch RC-DET 15 incl. R28/R30+C13 (PARAM1_CV), R31/R32+C14 (PARAM2_CV), R39/R41+C16 (PITCH_CV), R40/R42+C17 (FM_CV); each cap joins IC7 OUT and IC7 -IN. Both units: OA-DET / RC-DET / NT-001 counts unmoved, nets unchanged.

### KH-1102: KO-001 never checks a rule area's `pads` or `tracks` restriction
**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/assembly.py:1287`, `:1311` (only `footprints` and `vias` are tested; `_prohibits` at `:1210`)
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (survey K §1 "out of scope, noted")
**Symptom:** kicad-cli reports 725 track and 87 pad items on the KO A/B boards that KO-001 does not report. A pad is judged by its own shape in KiCad, not by its footprint's courtyard.
**Fix direction:** add pad-shape and track-segment tests against the area outline for areas that prohibit them; measure against kicad-cli on the same boards.
**Gate budget (when fixed):** KO-001 additions (new reach), pcb lanes.

**2026-12-13 addendum (harness; the R-KO-PADS note of the Wave 12h filing `ko001-every-courtyard-outline`):** KiCad flags the owner's own pads inside its footprint keepout; KO-001 tests no pads, so those records are missed. jet1971 logger_2_kicad `Data Logger 2.kicad_pcb`: kicad-cli 10.0 DRC gives own-keepout pad records on TC1 ×6 and TC2 ×6 (the filing names TC2 only), and 'NPTH pad of TC1' ×5 in 'keepout area of U1'. Follow KiCad when KO-001 tests pads.
  Harness check (`a7ede805`): Gate pcb plain jet1971/logger_2_kicad 'Data Logger 2.kicad_pcb': KO-001 base 0 -> tip 1 'Keepout violation: TC1 inside keepout zone ' (U1's footprint keepout, newly read by Task 2). TC1 has 4 fp_poly on B.CrtYd; tip reads 4 polys and tests all of them: pcb/assembly.py:1242-1258 _courtyard_meets_area, courtyards_collide(polys, side['polys']) at :1257 (base same at :1244). KiCad tests only the first outline: pcbexpr_functions.cpp:611-645 collidesWithArea, areaOutline.Collide(&courtyard.Outline(0)); several closed outlines are not malformed (footprint.cpp:4334-4430 BuildCourtyardCaches). kicad-cli 10.0 DRC on a copy: no footprint record for TC1; 'NPTH pad of TC1' x5 in 'keepout area of U1'; own-keepout pad records TC1 x6 and TC2 x6. No existing KH (KH-958 is a doubled identical outline, not this).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** the v3.0.3 plan line 'the owner rule must cover the owner's pads' is wrong: KiCad 10.0.8 spares only the footprint item and flags its pads (`drc_engine.cpp:1662`). Scope since 12h: 9,237 areas / 1,863 units.

### KH-1100: pcb top-level `board_thickness_mm` appears only when current-capacity findings exist

**Severity:** LOW (output-shape instability; the value stays in `setup.board_thickness_mm`)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/presentation.py:336-337` (`current_capacity` kept only with entries), `:507-512` (`board_thickness_mm` copied from it); default `pcb/routing.py:1179`, `:1257-1258`, at db551674
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (N1 report item 3, ruling R6; also named KH-new-board-thickness-follows-cc-findings)

**Symptom:** a board loses the key when its last power or narrow net leaves the CC list. Solstrejf modmatrix-pots lost it in 11c because its only CC entries were V-number signals. apfaudio tiliqua-panel never has it.

**Fix direction:** emit `board_thickness_mm` from `setup` unconditionally (or retire the duplicate key), with null when the file has none.
**Gate budget (when fixed):** `board_thickness_mm` additions on every pcb unit without CC findings (std + fc); a schema decision first.

### KH-1099: PS-002 reports raw islands of an unfilled zone as a deterministic plane split

**Severity:** LOW (info-heavy; 26 PS-002 on 19 full-chain units at 6138b126)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/cross_analysis.py:1029-1106` (`check_plane_splits`: islands from the connectivity graph; `confidence` `deterministic` at `:1093` when no crossing), at db551674; RT-001's per-net caveat is `pcb/presentation.py:148-149`, `:438-443`
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (N6b review minor)

**Symptom:** GoodEarthWeather/myKicadProjects QEX_PowerAmp_Experiment_v2: "GND plane split: 127 islands" (deterministic, info) on a GND zone saved without its fill. RT-001 on the same board says "Its zones are not filled in the saved file: refill zones before trusting this count". PS-002 only has the generic "if zones were modified" hint.

**Fix direction:** when every zone on the net has `is_filled` False, skip PS-002 or emit it as heuristic with RT-001's caveat in the description.
**Gate budget (when fixed):** PS-002 removals or description/confidence changes on ~19 fc units.

### KH-1098: one unreadable courtyard arc drops the footprint's courtyard on both sides

**Severity:** LOW (KO-001 and courtyard-overlap false negatives on footprints with one malformed courtyard arc)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py:601`, `:680-681` (per-footprint `crtyd_unchainable`), `:692`, `:800`, `:812-813` (all sides dropped); consumer `pcb/assembly.py:1235-1238`, at db551674
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (K2 review minor)

**Symptom:** a footprint with a valid F.CrtYd and an arc without `mid`/`angle` on B.CrtYd is judged on neither side, so a front-side keep-out or courtyard overlap is not reported. KiCad rejects only the malformed side.

**Fix direction:** keep the flag per courtyard layer (`side_unchainable[layer]`) and drop only that side's polygons and box.
**Gate budget (when fixed):** KO-001 / courtyard-overlap additions on affected footprints; measure first (expected few).

### KH-1097: KO-001 summary of an unnamed rule area ends in a stray space

**Severity:** LOW (cosmetic)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/assembly.py:1281` (`kz_name = kz.get("name", "unnamed")` is `''`), `:1301`, `:1332` (summary f-strings), at db551674
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (K1 review minor, ruling R11)

**Symptom:** "Keepout violation: via at (103.7, 55.5) inside keepout " / "… REF** inside keepout zone " on every unnamed area (119 descriptions on 36 boards per the product).

**Fix direction:** test `if kz_name` in the summary. Because the summary is the via finding_id hash input, do it together with a finding_id re-key, or hash a summary-independent key.
**Gate budget (when fixed):** KO-001 `summary` values on unnamed-area boards, and finding_id changes if the hash input is not decoupled.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (open): footprint keepouts (Task 2) carry no name, so 72 of the 96 added footprint-area KO-001 records read "Keepout violation: R1 inside keepout zone " (trailing space) / "… keepout zone unnamed." KiCad says "keepout area of U1". Fix direction: name the owning footprint (the area carries its owner).
  Harness check (`a7ede805`): Gate walk (all 21,228 pcb snaps): 96 KO-001 component records added in tip-only (footprint) keepout areas on 57 units: 72 end 'inside keepout zone ' (unnamed area; description '... keepout zone unnamed.'), 24 name the area (Antenna x9, 'antenna keepout' x3, hedong 'KEEP-OUT ZONE' x3, ...). Also 114 via records added, 103 of them ending 'inside keepout '. KiCad's text 'keepout area of %s' confirmed at kicad-src drc_engine.cpp:611. **Harness correction:** 72 of 96 is exact, but 'footprint keepouts (Task 2) carry no name' is wrong: footprint rule areas keep their library name (24 of the 96 records name it). Say 'unnamed footprint keepouts'.

### KH-1096: KO-001 reports a via or footprint once per overlapping rule area

**Severity:** LOW (duplicate KO-001 errors, `#n` finding_id suffixes)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/assembly.py:1274-1345` (`analyze_keepout_violations`: one finding per item per area, no merge), at db551674
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (K1/K2 reviews, rulings R4)

**Symptom:** flosimn/Cyton-Mod `Cyton Mod.kicad_pcb`: via (103.70, 55.54) under four overlapping unnamed `In2.Cu` areas → 4 identical KO-001 errors (`…f8f4242245c8`, `#1`..`#3`); via (103.70, 56.54) → 2. apfaudio/tiliqua-panel: REF** at (4.21, 111.89) → 2. The product reports that kicad-cli lists each item once (not re-checked).

**Fix direction:** merge findings per item (via position or footprint uuid) and list the area names in one finding. Keep the first finding's identity so finding_ids stay stable.
**Gate budget (when fixed):** KO-001 removals of `#n` duplicates on boards with overlapping areas (std + fc), plus summary/trust/audience rollups.

### KH-1085: a virtual-ground pour (VGND, HP_VGND) is no longer a reference plane on the PCB side, so GP-001 checks traces over it as a plane split

**Severity:** LOW (GP-001 error moves on ~8 full-chain units, E 12-16 corpus fc units, accepted under ruling P-G2)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/pcb/routing.py:418-421` (return-path `ref_idxs`: ground or power by name only), `:437`; `skills/kicad/scripts/kicad_core/netnames.py:341-342` (virtual ground is not ground); divergent EMC rule `skills/emc/scripts/emc_rules.py:130` (`is_emc_ground_name` still takes `*gnd`)
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (survey G §3b, ruling P-G2)

**Symptom:** after P-G2, `VGND` / `HP_VGND` zones leave the PCB reference-plane set (`analyze_return_path_continuity`), and VGND tracks are checked as signals. Survey G measured fc GP-001 +32 / −27 errors on 8 units. The EMC ground rule still calls VGND ground, so the PCB and EMC sides now disagree on the same net.
**Fix direction:** a PCB-only rule: a zone on a virtual-ground net that fills like a plane (the `_reference_plane_layers` fill test) and connects to bypass capacitors is a reference plane. Keep the schematic reading (neither ground nor power). Make `is_emc_ground_name` follow the shared rule for virtual grounds. Same family as the plane-identity half of KH-717.
**Gate budget (when fixed):** full-chain GP-001 / RP-001 / RP-002 moves on VGND boards (the survey's 8 units restored); PCB `reference_plane_changes` entries.

### KH-1083: regulator current is estimated from output capacitance (10 mA per µF, cap 1 A / 2 A), so bulk caps make a 7 W LDO and a TS-001 Tj 445 °C error

**Severity:** MEDIUM (error-severity thermal false positive; the schematic output contradicts its own power_budget)
**Placement:** v3.0.4, wave 13c
**File:** `skills/kicad/scripts/signal_detectors.py:2445-2448` (LDO: `min(total_cout * 1e4, 1.0)`), `:2466-2468` (switching: cap 2.0 A); consumer `skills/kicad/scripts/analyze_thermal.py:239-260` (LDO `estimated_pdiss_W` taken as is)
**Discovered:** 2026-11-13, harness, verifying the Wave 11c handoff at db551674 (survey G ask 3; exposed by KH-925's `DVSS` ground)

**Symptom:** HelveticaScenario/eurorack-kicad teensy_dc_interface U10 NCP1117-5.0 (+12 V → AVDD): once `DVSS` reads as ground, C52-C55 (4 × 47 µF) count as output capacitors. `estimated_iout_A` goes 0.1 → 1.0 and `estimated_pdiss_W` 0.7 → 7.0. Thermal then reports TS-001 error "estimated Tj 445°C exceeds abs max 125°C", plus TS-004 7.00 W and TP-001 ×2. The same output's `power_budget.rails.AVDD` gives 10 mA and 70 mW for U10.
**Fix direction:** estimate a regulator's load from the rail's `power_budget` load (as thermal already does for switchers), not from its capacitance. When there is no load estimate, give no dissipation (thermal `skipped: no_load_estimate`) rather than an error-grade Tj. If a proxy stays, it should only be able to raise an info.
**Gate budget (when fixed):** `power_dissipation.estimated_iout_A` / `estimated_pdiss_W` on every regulator with output caps; thermal TS-001..005 / TP-001 / TH-DET moves; power_tree / inrush where they read it.

**2026-11-17 addendum (Wave 12b handoff, `kh-filings-wave12b.md` section C):** (regulator current from output capacitance). This is the survey A `ldo-iout-cap-proxy` slug. 12b drags: dtnking MIC5219 Tj 68 → 110 °C (TS-002 + TP-001 ×10, Task 2); roybaer sduino_mb / sduino_uno NCP1117 0.80 W (TS-004, TS-005, TP-001 ×2 each, Task 6); Task 19's TS-001 ×3 / TS-004 ×7 on now-known Vouts.

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, load model):**
Thermal is fixed (thermal reads the budget; the proxy is capped at info), so KH-1083 stays open for the other consumers:
- **TW-001 prefers the cap guess.** When a regulator's Iout is the output-cap proxy, TW-001 takes it over the rail's power-budget load (`cross_analysis` `check_trace_width_power`, pre-existing precedence). AL-255/Flora2 `+3.3V` shows it: a true TW-001 (0.13 mm for ~0.7 A), added by the budget fallback (`90a75cac`), is removed again once the LD1117S33 decodes and carries a 15 mA proxy (`4aad4d9d`). Against `ca59d562` the net change is 0 (a transient), but the warning stays hidden.
- The max-of-both fix was measured and held. Of 5,835 PCB units, 399 could move (100-unit control 0). TW-001 +13 / −8 in 13 units: 5 new warnings, 8 changed. Of the 13 hand-checked, 2 were wrong and 1 doubtful: OpenEFI 13 sensor connectors at 80 mA, Duet2 74HC logic at 250 mA, doorbell 74LVC2G14 / DS3231M at 200 mA. All are the budget's per-IC defaults (`budget-per-ic-default-current`).
- Patch: `D/patches/tw001-budget-fix.patch`. It waits for the per-IC default currents.
- **EMC PD-001 reads the proxy with no info cap.** jasonsbeer/Amiga-2000-EATX `2000ATX` `-5V`: PD-001 error, transient 0.952 A, `transient_source: output_cap_proxy` (2 × 0.476 A).
- **Thermal at info.** On a 0 mA budget rail the proxy remains as an info fallback. anchorz Olivetti M20 VR2 79L05 ×2 (Tj 683 °C, TS-001 ×2, TS-004 ×2) and the same Amiga U9000 MC7905 (TS-002, TS-004 ×2), each with an info TH-DET. 411 census units have no `power_budget` block and always take the proxy (dtnking MIC5219 10 TP-001, info).
- **Budget notes from Task 30:**
- a shared output rail charges each regulator the full load (30 rails);
- a dual-rail IC is charged in full on each rail (dutlink, Twisted-Fields);
- `ic_with_internal_regulator` also holds MCUs, chargers and eFuses, so costing it as a downstream LDO is latent beyond LT304x / LT3094 / MPM3840.
- The PR-DET `power_dissipation.estimated_iout_A` field itself still comes from the capacitance.
- Evidence: ledger Tasks 30, 39, 40; `D/reviews/task-39-review.md` I-1; `D/reviews/task-40-review.md` I1.
  Harness check (`ea5f7fd1`): cross_analysis.py:991-1008 check_trace_width_power: a regulator's _reg_iout (cap proxy) sets net_current first; the power-budget load is used only for regulators in `unestimated` (iout <= 0), so the proxy wins whenever present. emc_rules.py:3781-3787 PD-001: i_transient = min(estimated_iout_A * 2, 5.0), transient_source 'output_cap_proxy', no severity cap. signal_detectors.py:2683/2739 still tag power_dissipation source 'output_cap_proxy'. No contradiction with KH-1083's text (it asks for budget-first + info-only proxy). Amiga / OpenEFI / Duet2 numbers not re-measured.

**2026-11-19 addendum (Wave 12c, stays open):** Thermal fixed in Wave 12c (`125b0a02`, `c336e6a5`); open for TW-001 and EMC PD-001 (section C above).
  Harness check (`ea5f7fd1`): Thermal fixed. Filed HelveticaScenario teensy_dc_interface U10: base TS-001 error 445 C + TS-004 7.00 W + TP-001 x2 -> cand none, budget AVDD 10 mA. Remainder confirmed: schematic PR-DET U10 still {estimated_iout_A 1.0, estimated_pdiss_W 7.0, source output_cap_proxy} on both sides (signal_detectors.py:2675 / :2695 caps 1 A / 2 A). cross_analysis _reg_iout :117 prefers it, and the budget is used only for regulators with no estimate (:1001-1008). EMC emc_rules.py:3781-3784 makes i_transient = 2 x proxy ('output_cap_proxy'), and PD-001 emits HIGH (= error) at :3838. Harness asks section 8 re-run with each clone's analyze_thermal on the gate's own schematic + pcb snaps: mickdassive reflow U5 TS-001 error 137 C + TS-004 2.79 W + TP-001 x2 -> none; U4 TS-001 error 242 C / 5.43 W -> TS-002 error 116 C / 2.26 W, TS-004 warning, TP-001 x3 info; dtnking MIC5219 U1 TS-002 error -> info, 10 TP-001 info; roybaer sduino_mb + sduino_uno U2 TS-004 warning -> info, TS-005 + TP-001 x2 info; TS-001 error -> info on Anteater FOCB U11 / PCC U8 / ROC U2, jasonalexander PicoChainReference U3, forGGe demo U1; their TS-004 now info. All 5 rows match section 8. **Correction to the product's remainder:** Remainder text is right. Optional precision: the PR-DET record keeps estimated_pdiss_W as well as estimated_iout_A (teensy U10 1.0 A / 7.0 W at ea5f7fd). Note for the gate: Anteater 26-27 PCC U8 TS-001 is info at ea5f7fd but its proxy reading went 0.70 W / 130 C -> 3.99 W / 624 C (the info still says it exceeds abs max).

**2026-11-19 addendum (Wave 12c gate, harness check):** Anteater PCC U8 TS-001 is now info, but its estimate rose from 0.70 W / 130 °C to 3.99 W / 624 °C and the info text still says it exceeds abs max. The PR-DET record also keeps the capacitance-proxy `estimated_pdiss_W` beside `estimated_iout_A`.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** psylink `circuit9.sch` U1 TPS61220 reads 345.6 °C and 2.14 W with 7 info findings, all false (product filing `thermal-guessed-regulator-load`, MEDIUM). The 2 A is this entry's output-capacitor proxy (`total_cout_600uF`). New: Vout (6.055 V) comes from a guessed 0.6 V reference, and TS-004 / TP-001 say `deterministic` although they rest on that estimate. Gate: it is the highest of the estimates the wave adds or changes; the next is davemuscle/10band_nixie U2 (L7805, 7 W, 200 °C at 1.0 A).

### KH-1074: discrete ORing, steering and backfeed-blocking diodes appear in no detector; PD-DET takes only rail-to-rail or rail-to-ground Schottkys and labels them `reverse_polarity`

**Severity:** LOW (no review output names the diode-OR / battery-backup topology)
**File:** `skills/kicad/scripts/signal_detectors.py:2637-2643` (the Schottky branch of `detect_protection_devices` needs a power net on one side and ground or power on the other); `domain_detectors.py:2813-2819` (`detect_power_path` looks at `type == "ic"` only)
**Discovered:** 2026-11-11, harness, from the product's TH-109 rulings (locks FND-00000399-AST-06, FND-00001445-AST-12, FND-00001481-AST-15); verified at `6138b126`

**Symptom:**
- BT_DC_motor_board D1 (BAT85, `Device:D_Schottky_Small`) has K on `+5V` and A on `__unnamed_17` (SW13 common), and no detector reports it. Its twin D2 (+5VBUCK → +5V) is in PD-DET as `reverse_polarity`, although the pair is a diode-OR.
- SparkFun LG290P and RTK Postcard D5 (PMEG4005EJ) has A on `3.3V` and K on a net that reaches V_BCKP / BT1 through R7. It blocks the backup cell from backfeeding 3.3 V, and no detector reports it. The cathode net is not a named rail, so the Schottky branch skips it.

**Ruling asked:** in our view this is a real gap but not a protection device. PD-DET records are read as ESD / surge protection by EG-001 (KH-1043: reverse-polarity records already give false ESD credit), ES-001 and design_observations `protected_nets`. Adding ORing diodes there would widen KH-1043. The suggested home is `detect_power_path`, with a discrete `diode_or` / `backfeed_block` entry: a Schottky or diode whose cathode reaches a rail directly or through one series R, with a second source on the same rail or a battery on the far side. If the product chooses that home, the three locks must be re-anchored to it. As written (`detect_protection_devices` contains D1 / D5) they would stay failing after the fix.

**2026-12-18 addendum (GitHub #77, `kh-filings-triage.md` C):** pointer only: KH-1528 (`pp001-diode-fed-unflagged-rail`) and KH-1529 (`pp001-flag-beside-diode-fault-blind`) are the PP-001 side of the same circuits.

### KH-1073: KiCad 5 schematics whose stock-library symbols are neither cached nor in the project table lose every pin, so regulators become keyword-only records with null rails

**Severity:** LOW (the loss is diagnosed, but every topology check on those parts is blind; 515 units / 262 repos carry a keyword-only regulator record at `4c2a0d6`)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/schematic/legacy_reader.py:69` `_STANDARD_LIB_PINS` (passives, diodes, LED, crystals, switches and discrete transistors only); `schematic/pipeline.py:895-916` (the per-library "not available to the analyzer" diagnostic); `signal_detectors.py:1765-1798` (the keyword-only `PR-DET` record with `input_rail` / `output_rail` null)
**Discovered:** 2026-11-11, harness, from the product's TH-109 rulings (lock FND-00001647-AST-04); verified at `6138b126`

**Symptom:** Jana-Marie/USB-LED-Otter `USB-LED-Otter.sch` has no `-cache.lib`, and its `sym-lib-table` lists only `otter`. U1 `Regulator_Linear:MCP1700-3302E_SOT23` is reported as `topology: unknown`, `input_rail: null`, `output_rail: null` ("Power regulator detected by keyword match (no pin data)"). No net carries a U1 pin, and the diagnostic reads `library 'Regulator_Linear': 1 placed symbol(s) … no pins; the part is left unconnected`. The lock's claim that the rails are "traceable from the net data" is false at this commit. The pins exist only in KiCad's stock library (SOT-23 MCP1700: 1 GND, 2 VOUT, 3 VIN) and in the board's pad nets (`USB-LED-Otter.kicad_pcb` is present). The same file also loses the J1–J5, U2 (STM32F0) and SW1 pins. C-Beeper loses D1, Q1–Q3 and J1 the same way.

**Fix direction (product to choose):** (a) built-in pin maps for the common stock regulator symbols (`Regulator_Linear` SOT-23 / SOT-223 LDOs), in the way `_STANDARD_LIB_PINS` covers passives; (b) recover pin→net from the PCB pad nets when a board is next to the schematic; (c) rule this an input limitation and keep the lock aspirational.

**2026-11-24 addendum (Wave 12d note D7, `kh-filings-wave12d.md` D, filed here by the harness):** Gate tip OLIMEX/AgonLight2 Rev_A. 'Power Supply,USB.sch': POWER1.1 alone on __unnamed_9, CHARGING1.1 alone on __unnamed_13; R51 and R47 each have both pins on one-pin nets. The project .net (Net-(POWER1-Pad1) = R51.1 + POWER1.1; Net-(CHARGING1-Pad1) = CHARGING1.1 + R47.1) disagrees. Same at base. Scale: Rev_A units have 110 / 25 / 17 / 43 one-pin nets (root / ESP32 / Extension / Power) against Rev_B 0 / 16 / 0 / 1. The whole Rev_A .net has 56 one-node nets in total. Cause: the diagnostic reads 'library AgonLight2_Rev_A: 58 placed symbol(s) not available to the analyzer; built-in pin table used for 43; 15 left unconnected'. Rev_A has no sym-lib-table (Rev_B does), and its -cache.lib names symbols OLIMEX_* rather than AgonLight2_Rev_A_*, although AgonLight2_Rev_A.lib with `DEF R` / `DEF LED` sits beside the schematic. The built-in pin geometry misses the wires. File as an addendum to KH-1073 (unresolved legacy library -> built-in pin table / unconnected parts), with a new fix option: resolve a lib nickname with no table entry to a same-named `<nickname>.lib` beside the project. 4 Rev_A units, about 195 one-pin nets. Placement: 12e (legacy reader).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL. Fixed: libraries beside the project, the stock regulators, `PWR_FLAG`, some built-in rows (`608db504`, `7e7ce428`, `61069f26`, `ee1284c3`, `8f0d2406`, `40d3672c`, `c27a725d`, `5ebc6e16`); AgonLight2 Rev_A has 0 unread parts. **Open (product filing `stock-symbols-without-library`, MEDIUM):** every other stock symbol, for example `Connector:TestPoint` (942 parts, 130 units), `Device:R_US` (862, 120), `Device:D_Small` (465, 33), `LED_ARGB`, `D_ALT`, `R_Pack04`. USB-LED-Otter J1 and U2 and C-Beeper (8 parts) still have no pins.

### KH-1070: `kicad_version` is `unknown` for every file without a `generator_version` token (KiCad 6 / 7 files and KiCad 5 boards), about a third of schematic and two thirds of PCB outputs

**Severity:** LOW (metadata; any consumer that keys on `kicad_version` loses the version for those files, while legacy `.sch` reports `5 (legacy)`)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/pipeline.py:332` and `schematic/hierarchy.py:230` (`get_value(root, "generator_version") or "unknown"`), surfaced as `kicad_version` in `pcb/presentation.py:268` / `schematic/presentation.py:280`
**Discovered:** 2026-11-11, harness, TH-109 triage (FND-00001904-AST-05, FND-00002289-AST-03); corpus census of today's outputs

**Symptom:** only KiCad 8+ writes `(generator_version ...)`. Corpus: schematic 11,146 / 36,463 outputs `unknown` (file_version 20230121 5,807, 20211123 4,511, ...); pcb 12,114 / 18,684 (20171130 4,127, 20221018 2,730, 20211014 2,521, legacy `4` 1,950, `3` 252, ...). The file's `version` token is in the output as `file_version` and identifies the KiCad major version.

**Fix direction:** when `generator_version` is absent, derive `kicad_version` from `file_version` (the KiCad format-date table: 2017xxxx → 5, 2020-2021 → 6, 2022-2023 → 7, ...; pcb `3` / `4` → legacy), or rename the field to what it holds. Output-changing on ~23 k units; budget class at the gate.

### KH-1068: EMC reads DNP only from the PCB footprint, so a connector marked DNP only in the schematic is still listed by IO-001 and the test plan

**Severity:** LOW (KiCad 6/7 boards whose DNP lives only on the schematic symbol; reach not measured)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/pcb/reader.py:414` (`is_dnp` from the footprint `(attr ... dnp)` flag only); `skills/emc/scripts/emc_rules.py:312-317` `_connector_refs` (skips `fp['dnp']`; the schematic's `dnp` is not consulted), feeding IO-001, IO-002, ES-001 / ES-002, CK-003 and `test_plan.interface_risks`
**Discovered:** 2026-11-08, harness, verifying the KH-755 closure at `6138b126` (code read)

**Symptom:** KH-755 made EMC skip DNP connectors, using the PCB footprint flag. KiCad 7 added the footprint DNP attribute; on older boards, and wherever the user marks DNP on the schematic symbol only, the footprint carries no flag, so the connector still counts as a fitted external connector. The opposite case also exists in the gate: DavidRajchman SmartMPPTSolarCharger BCHW has connectors DNP on the board but not in the schematic, and those are skipped correctly.

**Fix direction:** when a schematic is given, treat a connector as DNP if either side says so (the schematic `dnp` by reference). Budget IO-001 / IO-002 / test-plan removals on those boards.

### KH-1066: the op-amp bench clamps its measuring point to 1 Hz, so an Rf‖Cf pole below about 10 Hz is measured less than a decade below the pole, or above it

**Severity:** LOW (a false SP-FAIL / SP-WARN on stages with a very low feedback pole; corpus reach not measured)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_templates.py:541` (`f_meas = max(1, min(f_meas, 1000))`, after the KH-713 pole cap at `:537-540`); pinned by the product test `tools/tests/test_spice_opamp_bias.py:340` `test_measurement_point_keeps_the_1_hz_floor`
**Discovered:** 2026-11-08, harness, verifying the KH-713 closure at `6138b126` (code read)

**Symptom:** S1 measures the gain a decade below 1/(2π Rf Cf), then clamps the frequency to [1, 1000] Hz. A pole below 10 Hz is measured less than a decade below it, and a pole below 1 Hz is measured above it. Example: 66.5 kΩ ‖ 100 µF (0.024 Hz) is measured at 1 Hz, about 32 dB below the resistive gain, which reads as a gain error. The KH-713 examples are fine (Colossus −0.17 dB, ovobot about −0.04 dB).

**Fix direction:** lower the floor (ngspice's AC sweep has no 1 Hz limit), or report "pole below the bench range; gain not measured" when 0.1 × f_pole < 1 Hz. Budget opamp status / gain moves on those stages.

**2026-12-13 addendum (Wave 12h filing `spice-opamp-high-gain-bench` (Task 9 SPICE, R-H2), `kh-filings-wave12h.md` B item 17, folded in by the harness: this KH already covers it):**
The generic op-amp bench cannot model a feedback cap, a 100 MΩ feedback resistor or the part's GBW. Repro: Benjamin-girard magnetometer `Simulation_mag_v2` U3 inverting Rf 100 MΩ / Ri 20 kΩ: expected −5000, simulated 0.8 (SP-FAIL); jrleeman NSSL_EFM U2 expected −1e6, simulated 15,882. 6 SP-FAIL (4 u) + 12 SP-WARN (10 u), list `H/runs/task-9/spice-fail-warn.tsv` (10 KiCad 6+ rows trace to the T9-I1 readings; 8 legacy single op-amps to this bench).
  Harness check (`a7ede805`): The op-amp bench does place Cf across Rf (spice_templates.py:441-445) and measures a decade below 1/(2 pi Rf Cf) (:540-541). It then floors the frequency at 1 Hz (:542), which is KH-1066's mechanism. The 18 rows of spice-fail-warn.tsv (= reconcile-pcb.md section 6; statuses and notes checked in the kept /tmp/claude-1000/w12h-close/spice/cand spice.json; tip records from the gate snaps) split as follows. (a) Benjamin-girard Simulation_mag_v2 U3, magnetic_expension_v2 U12 / U6 / U9 and ANALOG_BALANCING U6: Rf 100 MOhm || Cf ~10 uF, pole 0.0002 Hz, SP-FAIL x5. jrleeman U2: 100 MOhm || 100 nF, pole 0.016 Hz, SP-FAIL. ThyFriendlyFox U3 (1.59 Hz), dodotronix U2 (0.019 Hz) and iandouglas96 U3 / U4 (0.34 Hz): SP-WARN x4. These 10 are KH-1066. (b) 1vers1on U19 x2: OPA1612, 'supply 5 V below the part's minimum 9 V', expected 20.1 = simulated 20.1. That is KH-744 (open; OPA1612 supply_min 9 V against the datasheet's 4.5 V). (c) cristobalcuevas U1: ADA4610-2, 'below the part's minimum 10 V', 1.0 = 1.0. A supply warn, not a bench gain limit. (d) Windfisch analog-synth x5: pspice:OPAMP TL074, expected -500, simulated 11.86, no Cf or a 145 Hz pole, the same result with or without Cf. Neither KH-1066 nor the stated mechanism explains these; not diagnosed. The counts 6 SP-FAIL / 4 u + 12 SP-WARN / 10 u match the TSV. Note: Add to KH-1066 as an addendum: the 10 Rf || Cf rows whose pole is below 10 Hz (6 SP-FAIL / 4 u, 4 SP-WARN / 3 u). 'The bench cannot model a feedback cap / a 100 MOhm Rf' is wrong: the bench models Cf, and the fault is the 1 Hz floor (spice_templates.py:542). The 2 OPA1612 rows go to KH-744. The cristobalcuevas row is not a bench fault. Windfisch x5 is undiagnosed and needs its own look before any KH.

### KH-1065: ES-001 / ES-002 evaluate a DNP protection device

**Severity:** LOW (latent at `6138b126`: the fix wave made ES-001 removal-only, so the ruled ~11 false adds do not occur at the tip)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:3196` `check_esd_protection_path` (`:3237-3246` iterate PD-DET records with no DNP test on the device; only connectors carry `dnp`); `skills/kicad/scripts/signal_detectors.py:2571` `detect_protection_devices` (no DNP test)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (ruling M1 concern 1 and the budget text "KH-1033 addendum + KH-new-es001-dnp-protection (v3.0.3)"; the slug is missing from the handoff's file list)
**Target:** v3.0.3

**Symptom:** bobbycar-graz Bobbycar-FOC-hardware: D39 (`Device:D_Zener`, "51V TVS C310059") is `dnp: true` in the schematic and in the PCB footprint (`Diode_SMD:D_SMC`), yet it is an ES-001 candidate. Before the fix wave, the KH-755 fix gave it a false ES-001, and the ruling counted it with the 10 BSP89 adds (KH-1033 addendum) as ~11 false ES-001 on the board. At `6138b126` (after `3ac0ec6e`, option A) the gate shows ES-001 removal-only: Bobbycontroller goes from 4 ES-001 to 0, none on D39 or a `V` reference. The missing DNP test on the device remains.

**Fix direction:** skip DNP / off-board protection devices in ES-001 / ES-002 (and arguably in PD-DET's EMC consumers). Measure the reach first: this is a new rule with unmeasured reach (ruling).

### KH-1063: `_plane_fill_board_area` computes a multi-board area of its own instead of reading `statistics.board_area_mm2`

**Severity:** LOW (two board-area rules for one board; the plane decision can disagree with VS-001 / density)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:1594-1618` (`outline_loops` + depth parity, subtracts holes, clamps to `max(fill)`); the PCB area `skills/kicad/scripts/pcb/pipeline.py:174-184` `_board_area` → `pcb/geometry.py:315-336` `outline_board_area`
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-plane-fill-area-twin`)

**Symptom:** after D2 (#69), `statistics.board_area_mm2` is already the summed outer-outline area that KiCad's Board Statistics reports. The EMC helper re-derives it from `board_outline.edges` with different rules:
- it subtracts inner loops (KiCad does not);
- it has no zero-length-line or touching-loop guard;
- it has no footprint Edge.Cuts guard;
- it uses a different polygon area routine.

It then takes `min(board, max(area, max fill))`. VS-001 (`:1547-1550`) reads the statistics value. No corpus delta was measured at this gate; the integrated A/B reports D2 × M2 consistent on the 9 plane boards.

**Fix direction:** read `board_area_mm2` and keep only the fill clamp. Budget any plane-layer change on multi-outline boards.

### KH-1062: VS-001 with exactly one (ground) via says "Board has 1 vias … (no vias detected)"

**Severity:** LOW (finding text contradicts itself)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:1557-1564` (`avg_spacing` only when `via_count > 1`; otherwise the note says `no {via_noun} detected`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-vs001-one-via-wording`)

**Symptom:** both branches show it. 11b-1 EMC snaps: std (count branch) 270 units "Board has 1 vias across 1404 mm² (no vias detected)" (bluepylons A-Thinkpad-USB-keyboard); full-chain (via-list branch) 115 units "Board has 1 ground vias across 24821 mm² (no ground vias detected)" (Fihdi Eurorack Kick-Drum). The plural is also wrong.

**Fix direction:** say "1 ground via, spacing not estimable" and fix the plural. Text-only budget on ~385 units. Sibling of KH-960 (same function, branch disagreement).

### KH-1061: EMC's connector set takes every footprint whose reference starts with `P`, so power switches, power LEDs, pushbuttons, potentiometers and pads are external connectors

**Severity:** MEDIUM (feeds IO-001, IO-002, ES-001 / ES-002, CK-003, shielding and the test plan on ~1,000 std units)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:312-332` `_connector_refs` (`ref.startswith('J') or ref.startswith('P') or ref.startswith('CN')`, excluded only by value words `test`/`tp`/`jumper`/`solder` and `JP`/`SJ`; `'usb' in lib` also admits USB ESD ICs such as `PESD4USB3BTTSQX` on a `U` ref)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-emc-pwr-prefix-switch-connector`; snak_28)

**Symptom:** JackMatanky kb_snak `28_nice_nano_view_03_pcb_snak_28.kicad_pcb` (candidate PCB snap): `PWR1` `ceoloide:power_switch_smd_side` and `PAD1` `pads` are both connectors. The 11b-1 std PCB snaps have 3,747 footprints on 991 units with a multi-letter `P` reference: `PILE` test pads 1,166, `PS` 352 (converters, caps, resistors), `PWR` 344 (109 `LED_0603_KA`), `PB` 128 (pushbuttons, test pads), `PAD`/`Pad` 227, `POT` 83. In the ES-001 sample, ConnectBox U9 is paired with pushbutton PB1.

**Fix direction:** use the schematic `type` when the board has a schematic. Otherwise require `P` followed by a digit, or a connector library / footprint, as the cross-analysis checks do. Budget EMC connector-derived findings and the test plan.

### KH-1057: when a job file decides completeness, F.Paste / F.SilkS are never recommended, even on boards with SMD pads

**Severity:** LOW (2 true info findings lost at this gate, ruled; the gap covers every job-judged set)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_gerbers.py:1206-1218` (job path returns `missing` from the job list only), `:1224` (`recommended = {"F.SilkS", "F.Paste"}` on the defaults path only), GR-001 `:2040-2043`
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-job-completeness-skips-paste-check`; ruling D10 review minor 2)

**Symptom:** D10 reads Gerber-form job layer lists, so 5 more units are judged by their job. 2 of the 3 removed "Missing layer: F.Paste" info findings were true (otterprotect antispark, 68 SMD pads; usb_alien, 42). In the 11b-1 gerber snaps, 1,992 of 5,502 gerber units are already job-judged, and 307 of them have no F.Paste (108 no F.SilkS) with no note. The defaults path recommends F.Paste on 1,487 units regardless of SMD content.

**Fix direction:** after the job check, still recommend paste when the copper layers flash SMD pads (and silk when the job lists none), on both paths. Budget GR-001 info additions on job-judged sets.

### KH-1056: `is_touch_pad` matches "touch" anywhere in the footprint string, so every part in a library nicknamed `Touch…` is a touch electrode

**Severity:** LOW (FD-001 SMD counts low; visible only when the side has < 3 fiducials)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/classify.py:37-45` (`is_touch_pad`: `_TOUCH_MARKERS` `:24` tested over the whole `nick:name` string); callers `pcb/assembly.py:979` (FD-001 SMD count), `:949` (TP references), `pcb/copper.py:1266`, `schematic/system_analyses.py:1963`
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-touch-pad-library-nickname`; ruling D6 concern)

**Symptom:** the ruling names one part: hackclub ESP Drone SW1 `ESP32_TouchDown_lib:slide switch spdt` drops from the FD-001 SMD count (72→71). In the 11b-1 std PCB snaps, 503 footprints on 11 units have "touch" only in the nickname. NLoy Touch_Keyboard_10x12 alone has 417 (`Touch_Keyboard_Footprints:C_0402_1005Metric` 159, `SK6812-MINI-E_ROTATED` 117, `SW_MX_1u` 109; 168 of its SMD footprints), but the board has 4 fiducials, so FD-001 does not change there. Others: ESP Drone 57, cnlohr usbtouch 8, socfpga CapSense ×6.

**Fix direction:** match the nickname only together with an electrode-like footprint name or pad shape, or keep the nickname test for net-less / single-pad footprints. Ruling P3 kept the nickname to avoid losing real electrodes. Budget FD-001 count text.

### KH-1055: EG-001's series-clamp credit tests the far net for power or ground by name only, so an unnamed VBUS passes as a signal

**Severity:** LOW (up to 4 EG-001 info findings lost, ruled)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/cross_analysis.py:378-395` (far side: `not _is_power_net(far) and not is_ground_name(far) and not is_power_net_name(far)`); `rails` (nets with a `#PWR` / `#FLG` symbol) is built at `:396` but not used for the far side
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-eg001-far-side-name-only`; ruling X5 doubtful credits)

**Symptom:** Spark-AE ×2: USB-C CC lines with 56 kΩ pull-ups to an unnamed VBUS net are credited as protected through the "series part" path. Also AgonLight2 (CC2 via 5.1 kΩ to a clamped D+) and LibreSolar pwm-2420 `SOLAR-` (12 kΩ to a varistor-clamped `BAT+`).

**Fix direction:** reject a far net that carries a power symbol, a rail voltage, or a power pin, and add a value ceiling for the series part. Budget EG-001 info additions. KH-656 (b) follow-up.

### KH-1053: a design net named VCC / VDD becomes the bench's own supply node (ngspice node names fold case)

**Severity:** LOW (info results with impossible values: 632 A on-current)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_templates.py:1200` / `:1229` (`VCC vcc 0`), `:1102` / `:1131` (`VDD vdd 0`) with design nets from `_sanitize_net` (`spice_models.py:165`, `VCC` / `Vcc` / `VDD` pass through unchanged)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-spice-bench-supply-node-collision`; ruling S2 concern)

**Symptom:** baseline quick_200 counts match the handoff exactly. NPN collector on `VCC`: 166 info results, the load resistor shorted (`RLOAD vcc VCC`), reporting `ic_on_mA: 632043.0` (0Prashant edc Q1, daveho DIY8bit Q701). NMOS drain on `VDD`: 1 (embeddedalpha BLCx_XESCv2 `Q?`, 1,673 mA). PMOS drain on `VDD`: 2 (ovobot XCS-03A Q3 ×2, drain shorted to source, `vth_V: 0.0`; the candidate removes that value under sp-transistor-failed-sweep).

**Fix direction:** give bench-internal nodes names a design net cannot take (e.g. `_bench_vcc`), or rename a colliding design net. Budget value changes on the ~169 results.

### KH-1052: an NPN collector or NMOS drain on ground benches the load resistor alone and reports its 3.3 mA as the on-current

**Severity:** LOW (info-status values that measure the bench, not the part)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_templates.py:1232` (`RLOAD vcc {collector} 1k`, NPN), `:1134` (`RLOAD vdd {drain} 1k`, NMOS); the load-on-ground guard exists only for PNP (`:1171`) and PMOS (`:1052`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-spice-npn-nmos-load-on-ground`; ruling S2 finding)

**Symptom:** with the collector / drain sanitized to node `0`, `RLOAD` runs from the supply straight to ground, so `i(VCC)` is 3.3 V / 1 kΩ at every drive level. Baseline quick_200 (`f53d107e`): NPN with collector on ground, 58 results (34 info reporting `ic_on_mA: 3.3`, 18 skip, 6 warn), e.g. Fihdi Eurorack Voice Q11 and Apple II CPU Q5. NMOS with drain on ground, 25 info reporting `i_on_mA: 3.3`, e.g. EBOThor LedDimmer Q5 / Q6. The handoff's NPN 64 is a candidate-side count that this draft could not check, because the candidate spice-offline lane had not run.

**Fix direction:** apply the same "load on ground: no switching bench" skip to NPN and NMOS (ruling S2 budgets the rule for all four polarities if the reach stays small). Budget info→skip on ~60 + 25 results.

### KH-1051: SPICE benches fail on duplicate element names (decoupling `R_esr_<ref>`, inrush capacitor cards) and on a design net named after an ngspice keyword (`OFF`)

**Severity:** LOW (each failure is a skipped bench, now visible as a diagnostics record after KH-480)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_templates.py:1422-1424` (decoupling: `R_esr_{spice_ident(ref)}`, `L_par_…`, `C…` from the reference alone), `:1638` (inrush: one `C` card per output cap reference); `skills/spice/scripts/spice_models.py:165-186` `_sanitize_net` (no keyword escape: `OFF` stays `OFF`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-spice-duplicate-or-keyword-elements`; ruling S3; survey E3 named the first cause `KH-new-spice-decoupling-duplicate-esr`)

**Symptom:** the 108 failed runs that S3 now records are 99 decoupling benches with a repeated or `?` capacitor reference ("r_esr_c? rail n_esr_1 10m device already exists, bail out"), 5 inrush benches with a repeated cap card, and 4 PNP benches whose base net is `OFF`. The baseline quick_200 payload shows the last group: sPyOpenSource TeslaCoil Q6 / Q7 (base `OFF`) skip as "Simulation failed". ngspice reads `OFF` on a device line as the initial-condition keyword.

**Fix direction:** make element names unique per bench (suffix an index when a reference repeats or is `?`), and prefix design nets that collide with ngspice keywords (`off`, `on` …) in `_sanitize_net`. Budget spice-offline skip→measured moves and diagnostics removals.

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, :):**
easy-smart `poe.kicad_sch` (duplicate C1 / C133 in the sheet read alone): the decoupling bench reports "device already exists", on both sides of Task 18's A/B. Only the message text moved with the record.
  Harness check (`ea5f7fd1`): Tip easy-smart/stm32f4_uno_poe poe.kicad_sch: C1 x4, C133 x10, C125 x2, C? x12 references; DC-DET VDD_PRI+ capacitors ['C1','C1'], so the bench emits R_esr_C1 twice. SPICE output not checked (not in the corpus dirs). Same mechanism as KH-1051's symptom (99 decoupling benches with a repeated reference); this is an instance, no new mechanism.

### KH-1050: CP-002 reports "no opposite-layer copper" on mousebite / panel footprints that carry only holes

**Severity:** LOW (info noise on panels)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/copper.py:1051` `analyze_copper_presence` (every footprint with pads is classified, `:1082-1133`; no test for `board_only` / `virtual`, NPTH-only pads or net-less footprints), CP-002 `:1222-1229` (only the passive-ref regex is excluded)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-cp002-virtual-footprints`; ruling D1 concern 2)

**Symptom:** D1 (mixed-token footprints read) adds 68 CP-002 on KiKit mousebites on 2 panels. The class is older and wider. The 11b-1 std PCB snaps already have 318 CP-002 on mousebite footprints on 42 units (fc 86 / 6), from Keebio-Parts `breakaway-mousebites` 70, a `10-My-Footprints:mousebite` 56, `Panelization:MouseBite3-2mm` 48, `local-libraries:mousebite` 28 and others. Of the 318, 268 are typed `through_hole` with no `board_only` / `exclude_from_pos` flag, and none has a pad net. The attribute test alone would miss them.

**Fix direction:** skip footprints with no copper pad (NPTH only) or no pad net, plus `board_only` / virtual ones. Budget CP-002 removals.

**2026-11-17 addendum (Wave 12b Track H, survey-H; ruled RULINGS-12b section 4):** apply the predicate to PM-002 (otherwise the H2 fix adds 204 + 19 false PM-002). Harness check: KH-1050 (open) asks to skip NPTH-only / net-less / board_only footprints in CP-002; PM-002 (pcb/assembly.py:445-447) skips only reference-less footprints, so the same predicate applies.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** since 12b PM-002 fires on mousebites: 102 errors on 36 units and 144 warnings. The tight library regex (`mouse.?bite|breakaway|kikit`) gives CP-002 774, not 8,545. KH-1278 must land after this one (223 of its +300 PM-002 are false otherwise).

### KH-1048: VS-002 replaces its 100 MHz default with any known frequency, however low, so a 500 kHz default or a 32.768 kHz crystal sets a stitching spacing of metres

**Severity:** LOW (recommendation text and the sparse-grid finding on `--full` boards)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/cross_analysis.py:215-230` `_get_highest_frequency` (max over crystal `frequency` and PR-DET `switching_frequency_hz`, including `topology_default` 500 kHz), `:1123` `check_via_stitching_density`, `:1141-1145` (100 MHz only when nothing is known)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-vs002-low-frequency-spacing`; ruling G1 concern 1)

**Symptom:** the slug says "lowest known frequency". The code takes the highest known one, but any known value wins over the 100 MHz default even when it is far below it. λ/20 then grows with it: 500 kHz gives 14,639 mm, a 32.768 kHz crystal 223,366 mm. 11b-1 full-chain cross snaps: 682 VS-002, 44 with a recommended spacing > 73 mm (λ/20 at 100 MHz), 22 > 1 m, most on "No ground stitching vias found". Examples: farmerbriantee Ace ×3, kaminaris GigaESC at 14,639 mm, the hackpad Wio LR1121 module at 223,366 mm. IMU_V100 moves 73 → 14,639 mm at this gate when its MIC23050 becomes a PR-DET (see KH-1049). EMC VS-001 does the opposite: it starts at 50 MHz and only raises it (`emc_rules.py:1505-1514`).

**Fix direction:** take `max(default, known)`, as VS-001 does, and ignore `topology_default` frequencies. Budget VS-002 recommendation text and sparse-grid findings on full-chain units.

**2026-11-17 addendum (Wave 12b filing `vs002-lost-large-stitching-grid`, folded in by the harness):** Symptom: VS-002 ("via stitching sparse") disappears when the switching frequency found for a board makes the lambda/20 stitching grid larger than the board. Task 14 now finds the 260-500 kHz switch frequency of regulators, which becomes `_get_highest_frequency` (`cross_analysis.py`). Lost: horychen inverter x4, robotbits featheresc, BeanBike (7 records). Reach: 7 records (pre-existing logic exposed by a right change). Fix direction: bound the highest frequency used for the grid by the board's fast edges / clocks, not a regulator switch frequency, or cap the grid at the board size and still report. Evidence: `D/reconcile-wave12b.md` section 5. Wave: 12g. Harness check (`7ed10f3e`): cross_analysis.py:205-220 + :1136-1140: any known crystal or PR-DET switching frequency replaces the 100 MHz default, so lambda/20 grows past the board. KH-1048 is exactly this defect (open, not in the close list). Not new: 12b's frequency reads (Task 14/22) widen KH-1048's reach by these 7 records.

**2026-12-08 addendum (Wave 12d-2 filing `vs002-spacing-formula`, `kh-filings-wave12d-2.md` B item 60, folded in by the harness as a duplicate):**
 - Severity: LOW (recommendation text).
 - Symptom: the cross VS-002 stitching-spacing recommendation is wavelength-based, so a 400 kHz switcher gets metres: kicad_lab `07_dc_boost_converter` "<= 73mm" → "<= 18298mm spacing" once Task 2 recognised its XL6009 (the existing formula fed the new switching frequency; path declared in `c1-v-letter-regulator-chained`). The text was already poor at base.
 - Wave: v3.0.4 (was 12g; cross / EMC).
  Harness check (`02768499`): kicad_lab is hammadurrehman2006/kicad_lab 07_dc_boost_converter; the standard gate has no cross_analysis unit for it and VS-002 needs vias (plain PCB gives 0 findings). Single-unit run: analyze_pcb --full --proximity on the repo PCB, then cross_analysis on each side's gate schematic snap: base VS-002 warning 'No ground stitching vias found' rec 'Add ground stitching vias at <= 73mm spacing.'; tip same finding '<= 18298mm spacing.'. Tip cross_analysis.py:206-221 _get_highest_frequency takes any PR-DET switching_frequency_hz, :1135-1204 check_via_stitching_density. Open KH-1048 is exactly this defect (VS-002 replaces its 100 MHz default with any known frequency however low; metres of spacing; fix max(default, known); its 2026-11-17 addendum already targets 12g = v3.0.4 by the 2026-12-08 ruling). Note: File as a KH-1048 addendum: Wave 12d-2 Task 2 recognises kicad_lab 07_dc_boost_converter's XL6009 (400 kHz), so its VS-002 recommendation moves '<= 73mm' -> '<= 18298mm' (full-chain); declared in c1-v-letter-regulator-chained. Target v3.0.4 (was 12g).

### KH-1047: a regulator enable without a datasheet threshold is accepted for any driving voltage, so a 1.8 V output into an EN with VIH ≈ 2 V is not reported

**Severity:** LOW (missed weak-drive case; needs datasheet data to judge)
**File:** `skills/kicad/scripts/validation_detectors.py:547-565` `_en_endpoint_compatible` (datasheet path `:556-563`; otherwise an EN-named pin on a regulator-like part is compatible whatever `v_min` is, `:564-566`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-en-vih-low-drive`; survey G2 item 5)
**Target:** 3.1 (datasheet-backed)

**Symptom:** after G2, VM-001 correctly drops "overdrive" on load-switch enables. On 4 of the removed nets, though, the driver is a 1.8 V output (TUSB1210 / USB3320 CPEN) into an enable whose VIH is about 2 V (TPS2051B, MIC2025). With no extraction the code returns compatible from the pin name alone, so the under-drive goes unseen.

**Fix direction:** when the lowest domain on the net is below a conservative EN VIH (or below the extracted `en_v_ih_max`), emit an info / warning for under-drive instead of accepting by name. Datasheet-backed in 3.1.

**2026-12-11 addendum (Wave 12d-3 filing `vm001-enable-abs-max` (v3.0.4), `kh-filings-wave12d-3.md` B item 2, folded in by the harness: this KH already covers it):**
Enable pins are accepted at any driver level (`_en_endpoint_compatible`); abs max is never compared. hoellwerth: TJA1145 INH ≈ VBAT 12 V straight onto MP8715 `EN/SYNC` (abs max 6.5 V) loses its true `needs_level_shifter` hint once `EN/SYNC` reads as an enable (Task 19 review I1, L113). MYMGK `ON/OFF` is rated −0.3..6.3 V (its 12 corpus removals are true: 3.3 V drivers).
  Harness check (`16113275`): Tip: hoellwerth/Anchor-Control Anchor-Control.kicad_sch cross_domain_signals INH (IC2 TJA1145 INH open_emitter, U2 MP8715DN-LF-Z) needs_level_shifter true (base) -> false (tip). validation_detectors.py:809-834 _en_endpoint_compatible: with no trusted extraction, an _en_name pin (:786-791, reads EN/SYNC by its '/' parts) on a _is_regulator_like part returns True whatever the drive (:832-833); VM-001 drops those endpoints (:1266-1269) and net_analysis.py:594 uses the same predicate for needs_level_shifter. No upper bound or abs max is read. KH-1047 (open, 3.1: 'a regulator enable without a datasheet threshold is accepted for any driving voltage', same function and line) is this accept-by-name rule seen from the under-drive side; the fix is one (a voltage window on the name-only accept: VIH floor and abs-max ceiling). Target: the filing says v3.0.4, KH-1047 says 3.1; both need per-part datasheet limits (MP8715 EN/SYNC 6.5 V, MYMGK ON/OFF 6.3 V). No RULINGS conflict. Note: File as a KH-1047 addendum: the over-drive side (TJA1145 INH ~12 V onto MP8715 EN/SYNC, abs max 6.5 V; hoellwerth Anchor-Control INH needs_level_shifter true -> false); the harness picks one target (KH-1047 3.1 vs the filing's v3.0.4).
  Product 2026-12-11: stays folded. KH-1047 keeps target 3.1 with this item inside it: no supply-referenced rule catches `EN/SYNC` on INH ≈ VBAT with `VIN` on `+BATT`; only the part's EN abs max (6.5 V) does, which is datasheet data, the same fix as the VIH half.

### KH-1042: the thermal assessment reads Tj max only from v1.3 extractions, while TJ-001 reads the v1.4 `absolute_max.TJ_max`

**Severity:** LOW (needs a trusted v1.4 extraction; no corpus extractions)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_thermal.py:173-205` `_get_datasheet_thermal` (`absolute_maximum_ratings.junction_temp_max_c` only, `:194-198`; `find_extraction(..., v14_first=False)`), `:435-436` (`tj_max` / `tj_max_source` fall back to `default_125`); TJ-001 `skills/kicad/scripts/lookup_detectors.py:308`, `:344-350` (`_resolve_key(am_block, TJ_SYNONYMS)`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-thermal-v14-tjmax`; survey E10)
**Target:** 3.1 or v3.0.3 (survey)

**Symptom:** the slug says the v1.4 `TJ_max` "is still not read". That is half right. TJ-001 reads it, but the per-part assessment (`tj_max_c`, `margin_c`, TS-001/TS-002/TS-003 and the `default_tj_max` missing-info list) does not. With only a v1.4 extraction, one part is judged against 125 °C by TS-00x and against the datasheet value by TJ-001, and it is listed as missing a Tj max. Corpus reach is 0 (no `datasheets/extracted` in the corpus).

**Fix direction:** read Tj max through the same v1.4 facts path as TJ-001 (fall back to v1.3), and mark `tj_max_source: datasheet`. KH-430 is the θJA half of the same reader gap.

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present: U3 TPS61023 reads `tj_max` `default_125` with a cached extraction (`_get_datasheet_thermal`, `analyze_thermal.py:173-205`, `find_extraction(..., v14_first=False)` reads only the v1.3 `junction_temp_max_c`). Package / RθJA half: KH-430.

### KH-1041: ES-001 pairs a protection device with the nearest connector by distance only, even when they share no net

**Severity:** MEDIUM (an ES-001 warning that names the wrong connector. It is the majority case on the baseline, though the count is an upper bound.)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:3196` `check_esd_protection_path`, nearest-connector loop `:3248-3258` (Euclidean distance between footprint origins, no net test); connector set `_connector_refs` `:312`
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-es001-shared-net`; survey E4, ruling P3)
**Target:** v3.0.3

**Symptom:** the survey framed this as 33 re-picks after the KH-755 DNP fix (example: candykingdom D1/D5 on `/SW1`/`/SW2` reported "far from J1", the USB connector 25 mm away). The gap is older and wider. In the 11b-1 trees, 671 of 1,046 std ES-001 findings (321 units) and 64 of 103 fc (35 units) name a connector whose PCB `connected_nets` share no non-ground net with the device. Pin headers (82) and sockets (54) lead. That count is an upper bound, because a device behind a series resistor also shares no net. A sample also shows non-connectors picked through the P-prefix rule: ConnectBox U9 paired with pushbutton PB1 (see KH-1061).

**Fix direction:** prefer a connector that shares a signal net with the device, or reaches it through one series part (the EG-001 KH-656 (b) rule). Use distance only to rank those candidates. Budget ES-001 component / text changes and removals.

### KH-1040: board net classes use `trace_width` / `via_dia`, project classes `track_width` / `via_diameter`; the impedance signal and the net-class summary read only `track_width`

**Severity:** LOW (one design-intent signal and one informational summary miss KiCad 5 board classes; no finding)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py:2128` (`extract_net_classes` keys `clearance`, `trace_width`, `via_dia`, `via_drill`, `uvia_dia`, `uvia_drill`); `skills/kicad/scripts/kicad_core/project.py:630-631` (`.kicad_pro` classes: `track_width`, `via_diameter`); consumers `skills/kicad/scripts/design_intent.py:186-192` ("controlled impedance net classes present"), `skills/kicad/scripts/pcb/dfm.py:1127-1128` (`net_class_summary.track_width_mm`)
**Discovered:** 2026-11-08, harness, v3.0.2 Wave 11b-2 gate (from the product handoff slug `KH-new-netclass-keys`; survey D)
**Target:** 3.1 (renaming the keys is an output shape change)

**Symptom:** the top-level `net_classes` holds project classes on KiCad 6+ boards and board classes on KiCad 5 boards, under different key names for the same values. `design_intent` tests `nc.get('track_width')`, so a KiCad 5 board class never counts. Census of the 11b-1 std PCB snaps: 1,481 units carry a non-Default board class with `trace_width`, and none of them has the impedance signal. 2,693 units carry project classes with `track_width`.

**Fix direction:** one key set for both sources (3.1), or read both spellings in the two consumers now. Budget `design_intent` signals and confidence on the ~1,481 units. This interacts with KH-763's full form (board classes in `net_classes`), which is also 3.1.

### KH-1033: the `V` reference prefix types parts varistor over their library symbol: GOST-style `VD` diodes / bridges, `VT` transistors and even ICs (650 parts / 101 corpus units)

**Severity:** MEDIUM (diodes, transistors and ICs vanish from every type-keyed detector and appear as varistors in protection / ES-002)
**Placement:** v3.0.4, wave 13b
**File:** `skills/kicad/scripts/kicad_core/classify.py:108` (`"V": "varistor"`), varistor overrides `:196-206` (pot, jumper / connector, regulator only)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b survey C1 (harness ask, named as the `VD100` D_Bridge); verified by the harness at `f53d107e` (probe + corpus)

**Symptom:** probe: `classify_component("VD100", "Device:D_Bridge_+-AA", "DB107")`, `("VD1", "Device:D", "1N4148")`, `("VD2", "Device:D_Zener", "BZX84")` and `("VT1", "Device:Q_NPN_BEC", "BC847")` all return `varistor`. Corpus census of the candidate snaps (36,463 schematic units): 650 parts on 101 units with a `V[DTSU]n` reference typed varistor: VD + diode symbols 257 (realizator/stereopi `VD4` `Device:D_Schottky_Small`), VT + BJT 117, VT + `gost_common:VT_NPN_EBC` 51, VT + `Q_NPN` 35, jotego/jtcores 74LS ICs on VD refs (~80), `Device:LED_RGBA` VD4 (E440QF/FOSSerZero), `1N4007`.

**Fix direction:** add the GOST prefixes (`VD` diode, `VT` transistor, `VS` thyristor, `VU` IC) and let a library symbol that names a diode / transistor / LED / IC outrank the single-letter `V` fallback. Budget `components[].type` and downstream detectors with a corpus census.

**2026-11-08 (v3.0.2 Wave 11b-2 gate, ruling M1 concern 1):** the plain `V<n>` prefix has the same fault outside the `V[DTSU]n` census. bobbycar-graz Bobbycontroller V1..V13 are `Transistor_FET:BSP89` MOSFETs (CRSS042N10N / NCE0115K), all typed `varistor`. PD-DET then lists them as protection. Before the fix wave the KH-755 fix made 10 of them false ES-001 adds; at `6138b126` ES-001 is removal-only and none fires on them, but they are still protection devices to every PD-DET consumer. Gate candidate census of plain `V<n>` references typed varistor on a transistor / diode / LED / IC symbol: 39 parts on 9 units (BSP89 16, `Device:D` 6, BC546 / 2N3904, `Device:Q_NMOS_SGD`, `Device:LED`, 74LS ICs). The fix direction already covers it: a library symbol naming a transistor / diode / LED / IC outranks `V`.

**Addendum 2026-11-13 (v3.0.2 Wave 11c, candidate db551674; slug KH-new-vr-regulator-varistor):** `VR` is not in the prefix map, so a `VR<n>` reference falls back to `V` → varistor (`kicad_core/classify.py:395`). The override returns `ic` only for a "regulator" lib / footprint or six value families (`:431-438`). Couby/OpenBCI_hardware_KiCAD `OpenBCI.sch` VR1 TPS72325 (legacy lib_id `TPS72325`, footprint `SM`) is typed varistor and has no PR-DET record. Survey G's KH-964 rule had to drop its `type == ic` requirement because of this part. `VR` names a voltage regulator (US practice) or a variable resistor (Asian practice). Map it to a regulator, keep the potentiometer override, and let an IC-like value or pin set win over `varistor`. See also KH-1084: `VR` + `Regulator_Switching` is typed `switch`.

**2026-11-17 addendum (Wave 12b, `b66c8bae`): partly fixed, stays open.** classify.py:114 _v_letter_part (b66c8bae). Probe base→cand: VD100 D_Bridge, VD1 D, VD2 Zener, VD4 D_Schottky → diode; VT1 Q_NPN_BEC, gost VT_NPN_EBC, VT Q_NPN, V BSP89, V Q_NMOS → transistor; VD/V 74LS → ic; V Device:LED → led; varistor symbols/07D471K/RV stay varistor. Units: bobbycar-graz hh_bridge V3/V4 BSP89 varistor→transistor; stereopi StereoPi_Power.sch 3 varistor → 1 diode + 2 transistor. Still open: the 2026-11-13 VR addendum. Couby/OpenBCI_hardware_KiCAD OpenBCI.sch VR1 TPS72325 goes varistor → other and still has no PR-DET record (PR-DET is U3/U4 only on both sides). Still open: The VR-regulator addendum is not fixed. Ruling B-P2 (task-7-report:79) types a VR with no regulator word as 'other', so TPS72325/HT7533/ME6211/NCP1117 on a VR ref are still not regulators. Close the V[DTSU]/plain-V part and keep the VR addendum open (or file it new). (harness agents at `7ed10f3e` vs `f254cb23`.)

### KH-1031: a legacy symbol whose library is missing falls back to the built-in `D` (pin 1 = K), reversing a project diode whose pin 1 is the anode

**Severity:** LOW (diode A/K names swapped on legacy boards with a missing rescue / cache library; consumers that read pin names get the orientation backwards)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/schematic/legacy_reader.py:117-124` (built-in `D` / `D_Schottky`: 1 = K, 2 = A), `:584-600` (built-ins added for any missing name); `skills/kicad/scripts/schematic/pipeline.py:1016-1038` (`nick:D` → bare `D` → built-in, `_pin_source: builtin`)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b survey B1 (harness ask 5); verified by the harness at `f53d107e` (code read)

**Symptom:** crazyflie rescue-backup D1: the rescue cache library is not found, so `…-rescue:D` takes the built-in pin map and reads A on +BATT; the project's KiCad 5 `.net` and main `.sch` give pin 1 (A) on the drain, pin 2 (K) on +BATT. TR-DET now ignores built-in pin names for flyback orientation (Wave 11b-1), so that detector is unchanged; other pin-name readers are not guarded. Visible only as `legacy_analysis_quality` `builtin_fallback` counts.

**Fix direction:** for polarized built-in fallbacks, do not assert A/K names (leave the pins unnamed), or take the orientation from the project's `.net` when present.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`5cce0d36`): only the bare `LED` and `DIODESCH` lose their A / K names. **Open:** the title case. `x-rescue:D`, `D`, `D_Schottky`, `D_Zener`, `Device:LED` and `x-rescue:LED` keep pin 1 = K (ruling LR-P6).

### KH-1019: TR-DET reads P-channel MOSFETs as N-channel unless the lib_id, keywords, value or description spells out the channel

**Severity:** LOW (flyback, gate-drive and drain/source readings on P-FETs are inverted; about 100 TR-DET records on 58 units in a third of the corpus for a short list of common P-FET MPNs)
**Placement:** v3.0.4, wave 13c
**File:** `skills/kicad/scripts/signal_detectors.py:3433-3444` (transistor analysis, `is_pchannel`)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b-1 handoff (new-KH candidates); verified by the harness at `f53d107e` (code read + corpus read)

**Symptom:** P-channel is decided only from the words `pmos` / `p-channel` / `p_channel` / `pchannel` (plus `dmp` in the value and `p-mos` / `p-mosfet` in the description). An MPN on a part-named symbol is read N-channel:
- `alexreinert/PCB` HB-RF-USB.sch Q1/Q2 `Transistor_FET:IRLML6402` (source on +3V3), and `0Prashant/Kicad` H-Bridge Q4/Q7 IRF9540N.
- gitdoalberto dosimetro Q1 `DMG2305UX-13`, whose description "MOSFET P-CH 20V…" uses `P-CH`, which is not in the list.
- The survey's AO3401A cases are the same.

**Fix direction:** add a P-channel MPN family table (IRLML64, IRF9, AO340x, DMG23, SI23xx P parts…) and accept `p-ch` in descriptions, or read the symbol's pin order or arrow where available.

**2026-11-17 addendum (Wave 12b, `83bc936d`): partly fixed, stays open.** All named parts now read P: alexreinert HB-RF-USB Q1/Q2 IRLML6402, 0Prashant H-Bridge Q4/Q7 IRF9540N, gitdoalberto power Q1 DMG2305UX-13 (False -> True). Corpus scan of baseline TR-DET N records with P-looking names: candidate _names_pchannel recognises 513 of 584. About 56 true-P records stay N, e.g. DMG3415UFY/UQ, SSM3J358R/SSM3J133TU, PMV28XPEAR, AOD417/AOD403/AOD4185, SQJ407EP/SQJ479EP, SI2347DS. Run: fiskebolle30 Microcontroller Q1 SSM3J358R and dcuccia handbell Q3 still N at the candidate. Still open: The fix is a whole-PN table limited by ruling F-P4 (KiCad P symbols plus cited PNs), not a family table. Open and not filed: (1) uncited P MPNs (list above); (2) _PCH_NAME `mosfet[_-]p\b` misses generic symbols `MOSFET-P_DFN2015` and `MOSFET-PTO252`, because there is no word boundary before `_` or a letter. Only the onsemi orderable-tail gap is filed (new item `pchannel-onsemi-orderable-tail`). (harness agents at `7ed10f3e` vs `f254cb23`.)

**2026-12-08 addendum (Wave 12d-2, `f7590fed`, stays open):** stays open (partial). Fixed (each cited): SSM3J358R, SSM3J133TU, DMG3415UFY / UQ, PMV28XPEAR, AOD417, AOD403, AOD4185, SQJ407EP, SQJ479EP, SI2347DS, PMN30XP(X) → P; generic `MOSFET-P_DFN2015`, `MOSFET-PTO252`, `MOSFET_PCH-…`, `MOSFET P_…` → P; N neighbours stay N (`SI2302`, `AO3400`). Corpus: fiskebolle30 Microcontroller Q1 SSM3J358R and dcuccia handbell Q3 DMG3415UFY N → P; on C2's `units_1019` (78 u) TR-DET N 249 → 129, P 25 → 144. Open: WPM1481, HSBA100P04, SE7401U, WSP4409A, HSU6119 (no datasheet on DigiKey; 10 records, declared). Note: the AOD403 corpus records stay N (spartacus `AOD403AOD403`, value doubled; Task 16 review M4)
  Handoff note (`kh-filings-wave12d-2.md` C): open for WPM1481, HSBA100P04, SE7401U, WSP4409A, HSU6119 (10 records, no datasheet on DigiKey; R-C2-5): add each when a datasheet turns up. Also still N: FQT5P10TF (Govish FusIon-Pack, 4 records / 3 u) and NCE40P40K (hackclub OnBoard bms_v2, 1). spartacus-hf AOD403 on the symbol `Transistor_Power:AOD403AOD403` with an empty Value (4 records / 2 u) stays N although AOD403 is in the table. (C6, as reworded by the harness check)
  Harness check (`02768499`): Gate schematic, all units: TR-DET MOSFET is_pchannel flips base->tip = 137 records / 89 u, all N->P, 0 P->N (Si7463DP 23, BSS308PE 14, DMG3415UFY/UQ 15, SSM3J358R 7, PMV28XPEAR 6, AOD417 6, SQJ407EP/479EP 8, SI2347DS 4, PMN30XPX 4, SSM3J133TU 4, MOSFET-P_DFN2015 / MOSFET-PTO252 / MOSFET_PCH-* generic symbols, ...). C2 units_1019 (78 u): N 249 -> 129, P 25 -> 144 (= the claim). fiskebolle30 Microcontroller Q1 SSM3J358R and dcuccia handbell Q3 DMG3415UFY N -> P. Code probe kicad_core/parts.py:1072 names_pchannel_fet at tip: AOD403 True (False at base); FQT5P10TF, NCE40P40K, WPM1481, SE7401U, HSU6119, HSBA100P04, WSP4409A, AOD403AOD403 False at base and tip. Declared remainder still N at tip, exactly 10 records: WPM1481 4 / 4 u (OLIMEX DIY-LAPTOP x3, CRImier 4G MODEM), HSBA100P04 2 / 1 u (KPI-Rover), SE7401U 2 / 2 u (equipeantares), WSP4409A 1 (DerSpatz Heatplate_v1.0 on a Q_NMOS symbol; v1.1 on Q_PMOS reads P), HSU6119 1 (incend1um3). Scan of every tip N record for P-channel names/wording found two more uncited P-FETs read N at base and tip: Govish/FusIon-Pack FQT5P10TF 4 records / 3 u (`FusIon Pack.sch` x2, `LV_Regulation.sch`, `POWER_STAGE.sch`; onsemi -100 V P-channel QFET) and hackclub/OnBoard `projects_Mobile Power Station_bms_src_bms_v2.kicad_sch` QF2 NCE40P40K (the ghent360 PrntrBoardV2 copy on an IRF4905 symbol reads P). spartacus-hf: 4 records / 2 u (Transmitter.kicad_sch, v1sch.kicad_sch) stay N; their Value is empty and the doubled name is the lib symbol `Transistor_Power:AOD403AOD403`. hatlabs HALPI2 QS6M4 x6 (Pch + Nch in one package) also reads N, which is the complementary-pair shape (3.1), not this KH. **Correction to the product's remainder:** Stays open for: WPM1481 (4 records / 4 u), HSBA100P04 (2 / 1 u), SE7401U (2 / 2 u), WSP4409A (1, Heatplate v1.0 on a Q_NMOS symbol), HSU6119 (1): 10 records with no DigiKey datasheet (R-C2-5). Also still N and uncited: FQT5P10TF (onsemi P-channel; Govish FusIon-Pack 4 records / 3 u) and NCE40P40K (hackclub OnBoard bms_v2 QF2, 1 record). spartacus-hf AOD403 stays N on 4 records / 2 u (Transmitter, v1sch): the Value is empty and the lib symbol is `Transistor_Power:AOD403AOD403` (the name is doubled in the symbol, not the value).
- Wave: v3.0.4 (12d-3 scope ruling 2026-12-08); stays open until each P-FET has a cited datasheet.

**2026-12-11 addendum (Wave 12d-3, `37cd3546`, stays open):** stays open (partial). Fixed: WSP4409A (Rev1.0 cited): DerSpatz Heatplate v1.0 Q1 TR-DET N → P (v1.1 was already P); its wrong N-channel SPICE bench goes (−1, ledger U1 on Task 15). Open (no datasheet fetched): WPM1481 ×4 (CRImier zpn_devboard Q4), HSBA100P04 ×2, SE7401U ×2, HSU6119 ×1. Also still read N at the tip (measured, not in the plan's list): FQT5P10TF ×4 / 3 u, NCE40P40K ×1, spartacus AOD403 with an empty Value ×4 / 2 u.
  Handoff note (`kh-filings-wave12d-3.md` C): (stays open): still read N-channel at the tip: WPM1481 ×4 (CRImier zpn_devboard Q4), HSBA100P04 ×2, SE7401U ×2, HSU6119 ×1 (no datasheet fetched; LCSC per part), and, measured beyond the plan's list, FQT5P10TF ×4 / 3 u, NCE40P40K ×1, spartacus AOD403 with an empty Value ×4 / 2 u. (C8)
  Harness check (`16113275`): Gate TR-DET is_pchannel: DerSpatz PCB-reflow-solder-heat-plate 'Heatplate_v1.0' Q1 WSP4409A (User:Q_NMOS_SSSGDDDD) False -> True; v1.1 (Q_PMOS) True both. names_pchannel_fet('WSP4409A') True at the tip (kicad_core/parts.py:1065). Still N at base and tip: WPM1481 4 / 4 u (OLIMEX DIY-LAPTOP TERES Rev.B main T1, Rev.C main T1, Rev.C 'Power Supply, Extensions and MiPi-DSI' T1, CRImier MyKiCad 'zpn_devboard_4G MODEM' Q4), HSBA100P04 2 / 1 u (KPI-Rover kicad_dcdchat Q1 / Q2), SE7401U 2 / 2 u (equipeantares AvionicaArapacu Q2), HSU6119 1 (incend1um3 Reflow Plate Controller Q2), FQT5P10TF 4 / 3 u (Govish FusIon-Pack), NCE40P40K 1 (hackclub OnBoard bms_v2 QF2), spartacus-hf AOD403 4 / 2 u (Transmitter / v1sch Q20 / Q27, empty Value, lib Transistor_Power:AOD403AOD403). Not verified here: the dropped WSP4409A N-channel SPICE bench (no SPICE tree in the gate). **Correction to the product's remainder:** WPM1481 is 4 records / 4 u: OLIMEX DIY-LAPTOP T1 x3 and CRImier zpn_devboard 4G MODEM Q4 (the product's text names only the CRImier unit).

### KH-1009: KiCad 5 `.sch` analysis runs no system-level analyses: no inrush, power budget, PDN, voltage derating, sequencing, sleep, USB / protocol compliance, test coverage, BOM optimization or assembly complexity

**Severity:** MEDIUM (whole analysis families are silently absent on every legacy schematic; 10,843 of 36,433 corpus schematic units are `.sch`; SKILL.md / methodology do not say so)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/schematic/pipeline.py:930-1128` `analyze_legacy_schematic` (only `analyze_signal_paths` + `analyze_design_rules`, `:1096-1100`) vs `:1170-1281` `run_analyses` (the system-level calls, `:1227-1241`), which only the `.kicad_sch` path reaches (`:1427`)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b-1 handoff (new-KH candidates, filed as an inrush cap-to-ground gap); verified by the harness at `f53d107e` (code read + probe)

**Symptom:** probe: `analyze_schematic.py` on jherkenhoff/STM `Electronics/Supply-Board/Supply-Board.sch` (LM317 / LM337 ×2 each, output caps to `analog_gnd` / `piezo_gnd`) gives no `inrush_analysis`, `power_budget`, `pdn_impedance`, `power_sequencing`, `usb_compliance`, `protocol_compliance`. Findings carry no VD-001/002/004, DS-*, SS-*, ERC-label or PWR_FLAG audits. A wrapper on `analyze_inrush_current` is never called. The handoff's 7 regulators on 4 units (loxodes TPS72301 ×3, jherkenhoff LM337 ×2, blthree LM337, Fescron "DC/DC 5V out") are all `.sch`; their caps do resolve to ground.

**Fix direction:** run `run_analyses` (or the shared system-level subset) on the legacy context, behind its own corpus budget. Until then, document the reduced scope and record one `diagnostics` note.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`af47a3e5`): the output says which analyses do not run on KiCad 5. **Open:** the analyses themselves (3.1).

### KH-1005: a chained feedback divider's pre-chain sub-pair stays in `feedback_networks`; only the presentation dedupe hides it

**Severity:** LOW (latent: output is right today because the belt drops the copy; any in-run consumer of `feedback_networks` sees the wrong top net and ratio)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/signal_detectors.py:391-485` `_merge_series_dividers` (`:458` `new_vd = dict(vd)` replaces the record in `voltage_dividers` only); `schematic/pipeline.py:394-397`; mask `schematic/presentation.py:59-98` (`_vkey` = detector + components, `:94`)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b-1 handoff (new-KH candidates); verified by the harness at `f53d107e` (code read)

**Symptom:** for a divider extended through a series resistor (R10 3300 + R11 47 Ω, R133 51k + R144 3.9k, R2 3k + R30 210k …), `voltage_dividers` holds the chain record. `feedback_networks` keeps the original sub-pair, whose top is the junction between the chained resistors, with the sub-pair ratio. Output flattening drops the sub-pair only because the chain record still carries the sub-pair's two-ref `components` list, so the (detector, components) key collides. The product reverted a belt change after it restored 15 such duplicates (F6ITU PSU, piHPSDR, stmbl ×3, Beamer, alarmbuddy, Capibator ×2, …).

**Fix direction:** have `_merge_series_dividers` replace the matching `feedback_networks` record too (or rebuild `feedback_networks` from the merged list). Put the chain resistors in the chain record's `components`.

**Addendum 2026-11-13 (v3.0.2 Wave 11c, verified at `db551674`):** the KH-717 local-label chain merge (3ade0bb8) keeps the first resistor's `r_top.value` string ("47k") beside the summed `ohms` 147000 and lists only R221 (bluesatunsw/owr-502 U220). Same class: the merged record's resistor fields describe one part, the numbers the chain.

### KH-998: the headless-browser download fallback runs only with `datasheets.allow_private_hosts`; fetch through the pinned opener so it can run by default

**Severity:** LOW (about 2 % of downloads for users with Playwright, e.g. Broadcom `docs.broadcom.com` and Espressif, fall back to "give the user the URL")
**File:** `skills/datasheets/distributor_core/download.py:469` (`if _sync_playwright is not None and not addresses`), `:517-520` (once-per-process note), `:844-877` `_policy_route` (`route.fetch` resolves in the browser)
**Discovered:** 2026-11-07, product v3.0.2 Wave 11b-1 handoff (new-KH candidates); verified by the harness at `f53d107e` (code read)

**Symptom:** with the default policy (addresses checked), `download_pdf` never adds the Playwright method, because the browser would resolve each host itself (the DNS-rebinding gap KH-647 closed by refusal). Sites that need JavaScript no longer auto-download.

**Fix direction:** fetch each routed hop in Python through the pinned urllib opener and answer it with `route.fulfill(status, headers, body)`. Launch Chromium with `--host-resolver-rules="MAP * ~NOTFOUND"` so the browser resolves nothing itself. Cookies, encoding and redirects need a real-browser test (`RealPlaywrightTest`). Target 3.1.

### KH-644: PCB zone `fill_ratio` divides the filled area of every layer by one layer's outline — multi-layer zones report ratios above 1.0

**Severity:** LOW (a derived summary field; consumers that threshold `fill_ratio` misread multi-layer zones)
**Placement:** v3.0.4, wave 12f-2

**Symptom:** `db-ok/SofleChocWireless` `Case/PCBBottom/SofleKeyboardBottomPlate.kicad_pcb`, zone 0 on `F&B.Cu`: `outline_area_mm2` 14,225.71, `filled_area_mm2` 26,028.28, `fill_ratio` 1.83. A zone cannot be more than fully filled.

**Root cause:** the zone parser at `skills/kicad/scripts/pcb/reader.py:808-816` (product `07b7fb1`) accumulates `total_filled_area` over every filled layer (the per-layer split lands in `filled_layers`), then sets `fill_ratio = total_filled_area / outline_area`, where `outline_area` is one layer's polygon area. A zone on N layers can report up to N.

**File:** `skills/kicad/scripts/pcb/reader.py:808-816` (zone parse, `fill_ratio`); `:654` (docstring: "1.0 = fully filled").

**Repro:** the board above; the curated lock `FND-00001367-AST-02` (`zones[0].fill_ratio` ≤ 1.0) records it, now aspirational. The harness assertion engine had truncated 1.83 to 1 and passed the lock until code A2-F10 was fixed.

**Fix direction:** divide per layer (`fill_ratio` = filled area / (outline area × filled layer count), or report a per-layer ratio). Budget: `fill_ratio` changes on multi-layer zones only.

**Discovered:** 2026-10-25, harness audit fix wave 2 (code A2-F10 corpus measurement).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** re-ruled as R4: correct `fill_ratio` in the PCB output, keep GP-004 on `filled_area / outline_area` until the 3.1 per-layer key. Judging each layer adds 3,005 MEDIUM on 2,041 units (averaging: 2,126 / 1,482).

### KH-643: EMC SW-001 ignores `--standard` (always the FCC 30-960 MHz bands) and discards the harmonic amplitude it computes

**Severity:** MEDIUM (default EMC path, every board with a switching regulator; wrong bands for every non-FCC `--standard`)
**Placement:** v3.0.4, wave 12g (half-open bands); 3.1 (amplitude grading)
**File:** `skills/emc/scripts/emc_rules.py:1003` (`check_switching_harmonics(schematic, standard='fcc-class-b')`: `standard` never read in the body), `:1038-1042` (hard-coded bands `30-88` / `88-216` / `216-960` MHz), `:1048-1054` (`amp` from `trapezoidal_harmonic_amplitude`, spread-spectrum `amp *= 0.18`, never used afterwards), `:1056-1060` (severity from harmonic count and lowest order only); caller `:4562` passes the CLI `--standard` (`analyze_emc.py:322`, choices from `STANDARDS`)
**Discovered:** 2026-10-25, main-repo agent while answering the harness's SW-001 population-contract question (harness LOG 2026-10-25 item 3; harness code A4-F11), read at `07b7fb1`; not part of the external audit records

**Symptom:** `analyze_emc.py --standard cispr-class-b` (or `cispr-class-a`, `cispr-25`, `fcc-class-a`, `mil-std-461`) evaluates SW-001 against the FCC class B band edges 30/88/216/960 MHz, not the selected standard's own table in `emc_formulas.STANDARDS` (`:69-76`; e.g. `CISPR_25_CLASS5_RADIATED` `:55-59` is 30-68 / 68-108 / 108-230 / 230-1000 MHz). Nothing above 960 MHz is checked. The amplitude of the strongest in-band harmonic is computed, including the ~−15 dB spread-spectrum discount, and then dropped: severity is `HIGH` (→ `error`) if the lowest in-band harmonic is < 30, `MEDIUM` (→ `warning`) if more than 10 harmonics fall in the band and the lowest is < 100, else `INFO`, regardless of amplitude, the standard's limit, or spread spectrum. The switching frequency, harmonic range and envelope corner live only in `description` text; no structured field carries them, so a consumer (harness `validate/validate_emc.py`) cannot check band agreement without parsing prose.

**Fix direction / budget:** take the bands from the selected standard's limit table (`emc_formulas.get_emission_limit` / the `STANDARDS` tables) and grade severity from the amplitude against the limit at the harmonic frequency (spread spectrum included), optionally adding structured fields (`switching_frequency_hz`, `harmonic_range`, `band_hz`, `amplitude_dbuv_m`). Budget: output-changing — SW-001 band names, counts and severities move on every EMC unit with a switching regulator under the corpus's standard (size first; the harness EMC runner's `--standard` choice decides whether default-FCC units move at all beyond severity), and new structured keys are additive. Waits on ruling: whether `--standard` (and the EMC `--market` question in the skills record) selects the calculation standard or only the coverage labels; whether SW-001 gains structured fields (the harness needs an answer for A4-F11).

**Addendum 2026-11-03 (3.0.x Wave 8b handoff):** SW-001 also counts a harmonic that sits exactly on a band edge in both bands (6,479 of 11,817 SW-001 findings in stored outputs, product census). KH-864 fixed the limit lookup only; this double count is not in Wave 8b.

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** the band-edge double count is 9,887 of 11,883 SW-001 (ruling R10 (a): half-open bands now; `--standard` keeps selecting coverage labels only).

### KH-630: SPICE net-name sanitiser maps distinct nets to one node and does not reserve the testbench's own node names

**Severity:** LOW (rare collisions; usually a silently dropped run)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_models.py:166-167` (char-replace loop); guard `spice_templates.py:177-178`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/03-v3-skills-code/findings/VERIFICATION.md` sk/R2-F10)

**Symptom:** `IN/1` and `IN?1` map to the same node; nothing reserves `ac_in`, `sig_in`, `VCC`, `VEE`, `fb_net`, `port`; ngspice node names are case-insensitive. Result: a guarded `None` (run dropped without a record) or, rarely, a short between nets.

**Fix direction / budget:** an injective, case-folded name map with the reserved names excluded. Budget: changes only on colliding designs (size first; expected tiny).

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, :):**
`_sanitize_net` (`spice_models.py:165`) does not replace `-`. The bench writes `let vout_sim = v(usb1-vbus)`, which parses as `v(usb1) - vbus`; ngspice says `Error: RHS "v(usb1-vbus)" invalid`. 20 voltage_divider benches skip with "ngspice operating point failed" (1 at base). Their mid nets hold `-`, `/`, a space or parentheses (`usb1-vbus`, `ETH_CLK-`, UUID sheet paths, `UART_RX (HM-10)`). Newly reached by the read dividers; an honest skip. (`X/task-11-report.md` concern 2.)
  Harness check (`ea5f7fd1`): spice_models.py:177-180 _sanitize_net replace set ' (){}[]!@#$%^&*=+|\;:'",<>?/' has no '-'; spice_templates.py:358 / :1017 write ('vout_sim','let', f'v({mid_net})'). ngspice -b on a 3-line deck with net usb1-vbus: 'Error: RHS "v(usb1-vbus)" invalid' (reproduced). 20-bench count not re-measured. KH-630 is about collisions / reserved names, KH-1051 about duplicates / keywords; the '-' case is new content for either.

**2026-12-13 addendum (Wave 12h filing `spice-node-name-dash` (v3.0.4; pre-existing; found by the close SPICE lane, close-pcb F4, ruling CL-PCB4 at ledger L250), `kh-filings-wave12h.md` B item 26, folded in by the harness: this KH already covers it):**
`spice_models._sanitize_net` (`skills/spice/scripts/spice_models.py:165`) keeps `-` in a node name, and ngspice reads `v(_1000base-t1-phy_rx_d1)` as a subtraction ("vector _1000base is not available"), so the operating point fails and the divider is skipped. In the close's 1,324-unit tip sample, 128 of the 153 divider "operating point failed" skips (40 units) have `-` in the top or mid net. Task 7's rename exposes 4 of them as skip → pass on cm5-carrier-v2 (R1102-R1111, VD-DET `mid_net` `/1000base-t1-phy/RX_Dn` → `RX_Dn`): an improvement, and true. Exact data: `H/close/reconcile-pcb.md` §6 / §8 F4, `C/spice/` (`C` = `/tmp/claude-1000/w12h-close`). Fix direction: map `-` (and any other character ngspice reads as an operator) to one it keeps in a node name.
  Harness check (`a7ede805`): KH-630's 2026-11-19 addendum already describes this mechanism: _sanitize_net does not replace '-', `v(usb1-vbus)` parses as a subtraction, divider benches skip with 'ngspice operating point failed', and UUID sheet paths are among the causes. Tip spice_models.py:165-180: the replace set has no '-' (same at base). ngspice-42 probe: `let vout_sim = v(_1000base-t1-phy_rx_d1)` gives 'vector _1000base is not available' and 'Error: RHS ... invalid'. The op analysis itself runs; the reader reports the missing value as 'ngspice operating point failed' (spice_results.py:209). The kept close outputs hold only the 495 changed units, not the 1,324-unit sample: 102 divider op-point skips / 20 u at the tip. Of the 98 on 19 u that have a gate snap, all 98 have '-' in the top or mid net, including UUID sheet-path prefixes such as Tecnun-eRacing TeR_ECU `/3120aa2d-43f7-.../DO0`. 128 / 153 not re-measured. cm5-carrier-v2: R1108/R1102 .. R1111/R1105 go skip -> pass, and VD-DET mid_net /1000base-t1-phy/RX_D1 -> RX_D1 (confirmed in the gate snaps and the kept spice.json). Note: Addendum to KH-630. The op analysis runs; it is the `let` measurement v(<net with '->) that fails. Sheet-path UUIDs put a '-' into every hierarchical net of a sub-sheet read alone, which widens the reach.

### KH-629: SPICE LTspice and Xyce backends lose their measurements — the LTspice `.log` is overwritten by the capture, and `let` / `extra_vars` / rise-fall are never emitted

**Severity:** MEDIUM (LTspice is the auto-detected engine when ngspice is absent, common on Windows/macOS; results skip rather than mislead, except the crystal bench)
**Placement:** 3.1 (`let` / `extra_vars`); v3.0.5 (Xyce rise / fall, `.mt0`)
**File:** `skills/spice/scripts/simulate_subcircuits.py:238-239`, `:269` (`<label>.log` opened "w" after `run()`); `spice_simulator.py:304-305` (`parse_results` derives `<label>.log` from `<label>.out`), `:317` (`encoding="utf-8", errors="replace"`), `:288-290` and `:400-402` (`elif func == "let": pass`), `:416-417` (Xyce `<label>.mt0`), `:473-477` (auto-detect falls through to LTspice)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/03-v3-skills-code/findings/VERIFICATION.md` sk/R2-F7, sk/R2-F8)

**Symptom:** on LTspice the native `.meas` log is replaced by the subprocess capture before parsing, so every measurement is lost → skip; native logs are commonly UTF-16LE, which defeats the `^(\w+):` regex even after a rename. On both alt backends every `let`-only result (divider `vout_sim`, `error_pct`, LC `f_peak`, op-amp `target`, …) is absent, `extra_vars` is accepted and dropped, rise/fall is dropped, and `when … =target_lo` names undefined values. The crystal bench passes on `{}` (KH-612). Xyce names measure files `<netlist>.cir.mt0` (convention, unverified here). Static reading only — no LTspice/Xyce installed.

**Fix direction / budget:** write the capture to a different file and decode UTF-16; translate lets to `.meas … param=` or compute them outside the simulator; or reject the alt backends explicitly until fixed. Waits on ruling: fix or reject. Budget: LTspice/Xyce users only; outside the ngspice-only spice-offline gate.

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** e1357434 makes `simulate_subcircuits` (and `what_if --spice`, which goes through it) refuse LTspice / Xyce with exit 1, which removes the `.log` overwrite, the lost `let` / `extra_vars` / rise-fall values and the crystal bench passing on `{}` there. **Still open:** `spice_simulator.py` is unchanged in the range and `analyze_emc --spice` still auto-detects LTspice / Xyce or takes `SPICE_SIMULATOR` (`emc_spice.py:33`, `:182`, `:596`), running the generated PDN benches through `LtspiceBackend.parse_results`, which still reads the native log as UTF-8 (`spice_simulator.py:333`). The product's close-by-refusal covers the subcircuit benches only.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** LTspice log name, UTF-16 / UTF-8 and rise / fall fixed (8f6a3ba6; the 12 native corpus logs with results read right). Open: `let` / `extra_vars` on both engines, Xyce rise / fall and the `.mt0` name. From KH-1452 (closed): compound expressions (`vdb(a)-vdb(b)`) and `vp()` inside WHEN are still written in ngspice form; no caller sends either.

### KH-627: EMC DP-002 predicts cable radiation with a short-monopole model far outside its domain (≈20–35 dB high) and labels the table assumption `datasheet-backed`

**Severity:** MEDIUM (default EMC path on HS/SS/HDMI/Ethernet/LVDS pairs; the verdict direction often survives)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:2169-2213` (DP-002, `:2179`, `:2195`); `emc_formulas.py:170`, `:182`, `:800-819`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/03-v3-skills-code/findings/VERIFICATION.md` sk/R1-F5)

**Symptom:** USB-HS 20 ps skew → 8 mV → 87.0 dBµV/m at 1 GHz vs a 54 limit, using a 1 m cable against λ/4 = 0.075 m; the short-monopole field grows ∝ f·L while a real electrically long cable saturates. A half-wave-dipole bound (`E ≈ 60·I/r`) gives 60.6 (USB-HS), 57.3 (HDMI 1 mm), 53.2 vs 43.5 (Ethernet 5 mm), 54.2 (LVDS 2 mm) dBµV/m. The confidence label says `datasheet-backed` for a protocol-table assumption.

**Fix direction / budget:** a bounded radiation model, or report DP-002 as advisory. Waits on rulings: bounded model vs advisory; what `datasheet-backed` means (also TH-001/TH-002; KH-437 adjacent). Budget: DP-002 margin, description and confidence move (size first).

### KH-656: EG-001 follow-ups — keyword externality, protection through series parts, `VREG_*` / `VOUT_*` control names skipped as power

**Severity:** LOW (EG-001 is info since Wave 2)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/cross_analysis.py:61` (`_is_power_net`), `:297` (connector keywords incl. `molex`, `phoenix`, `din`), EG-001 protection test
**Discovered:** 2026-10-25, product 3.0.x Wave 2 review (handoff §Asks 4d)

**Symptom:** (1) a connector is "external" when its value / footprint carries a keyword such as `molex` / `din` / `phoenix`, which also matches on-board headers; (2) protection reached through a series resistor / ferrite is not credited; (3) since `is_power_net_name` drives the power-rail skip, bare control / sense names such as `VREG_EN` and `VOUT_SENSE` are skipped as power, so EG-001 misses them. Corpus scale for context: EG-001 +12,915 info findings on 18,653 standard-profile cross units at the Wave 2 gate.

**Fix direction / budget:** classify externality from connector type / mounting rather than vendor keywords, follow one series part for protection, and exclude enable / sense suffixes from the power-name skip. Budget: EG-001 (info) presence on cross_analysis units.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 343f27fb, e832698a):** fixed: Item 3: `_is_power_net` returns False for a rail name with a signal suffix (`cross_analysis.py:72-76`); probe: `VREG_EN`, `VOUT_SENSE`, `VBUS_DET`, `+5V_SENSE`, `5VEN` are signals for both `_is_power_net` and `is_power_net_name`. Item 2: a clamp one fitted series R / ferrite / L away is credited (`:378-395`, used at `:418`). Still open: Item 1, keyword externality, is unchanged: a connector is external when its value or lib_id holds `molex`, `din`, `phoenix` and the like (`cross_analysis.py:350-354`, `:404-406`), which also matches on-board headers. Scheduled for v3.0.3 (the handoff calls it (c)). The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

### KH-657: GR-005 follow-ups — an open outer outline masked by any closed loop; stray Edge.Cuts endpoints have no info finding

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_gerbers.py` (GR-005 closure test after KH-565)
**Discovered:** 2026-10-25, product 3.0.x Wave 2 review (handoff §Asks 4e, task-2 minors)

**Symptom:** any closed loop on Edge.Cuts (a cutout, a duplicated line) satisfies the closure test, so an open outer outline next to it passes; stray endpoints that close nothing get no finding. Related task-2 minors: a G74 arc with start == end is taken as a full circle, the GR-005 summary counts draws (undercounts modal-D draws), a `%` inside a G04 comment derails the outline parse.

**Fix direction / budget:** require the closed loop with the largest extent to enclose every other Edge.Cuts loop, add an info finding for unmatched endpoints. Budget: GR-005 presence on gerber units (Wave 2 gate moved GR-005 -66 / +64).

### KH-667: VM-001 voltage-domain heuristics misfire once connectivity is correct

**Severity:** MEDIUM
**File:** `validation_detectors.py` (`validate_voltage_levels`, `_estimate_rail_voltage_for_ic`)
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4); VM-001 findings moved +3,099 / −984 on legacy units and +310 / −164 on modern units in the Wave 3 gate (`results/v30x_w3_gate/`; not all of it is this class)

**Symptom:** the detector takes an IC's voltage from its first rail, treats FPGA per-bank rails as one domain, flags dual-supply level translators and op-amp reference rails, reads an SSR input as a logic domain, and parses a voltage out of a sheet path. Correct connectivity (KH-511/513/514) exposes these on designs that used to be mis-joined.

**Fix direction / budget:** per-pin supply mapping (bank / VCCA-VCCB), skip translators and isolators by function, strip sheet paths before the voltage parse; budget: VM-001 on the affected designs.

**Addendum (2026-10-27, product 3.0.x Wave 3b Part A):** VM-001 now fires on correctly joined nets: antmicro osm-l-bmc-som +18 (PCIe/REFCLK through an HD3SS3202, FPGA/SoC per-bank IO), HimaSava udimm +1, MAXI030 U35 EPF10K130 vs the 5 V bus / 74HCT245s +117, mort13 yarns +4, TVC +2. For Wave 4.

**Addendum 2026-10-28 (3.0.x Wave 4 Part A):** VM-001 now exempts USB D± (C1), takes regulator EN and PG endpoints as compatible (V5, C2), and judges each EN endpoint (`dda57cb`, `9b2f77f`, `6b671a0`, `b31d4ff`). Still open: a multi-supply IC's domain is its first positive supply (class A4c, james-l-key Esp32_patch_bay ADG419: logic set by VL 5 V, read at V+ 15 V); logic-supply pins (VL/VIO/VDDIO/VCCIO) should set the signal domain. The unconditional PG exemption is KH-721.

**2026-11-24 addendum (Wave 12d, `e1e88436` + `12a47ccb`, stays open):** stays open (partial), beyond the plan's partial list: the survey marks two sub-items "stay open" and no task fixed them. Fixed: logic-supply pins set the domain (ADG419 `U701_Q0` reads 5.0 V from VL, not 15 V); dual-supply translators with VCCA / VCCB (74LVC8T245 161, SN74ALVC164245 153, 74ALVC164245 75 + 148, 74LVC7T245 127 removed); 2026-10-27 boards antmicro osm-l-bmc-som 173 → 0, HimaSava udimm 21 → 1 (+ supply 3 → 1), EI2030 as above. The "voltage parsed from a sheet path" sub-item no longer reproduces (`parse_voltage_from_net_name('/5V_stuff/SIG')` → None): close it. Open: op-amp / reference outputs and SSR inputs read as logic domains at their supply (capstone-pcb ×7; hsetlik VoiceBoardR5 TL074 outputs into an MCP4451 terminal ×4); MAXI030 116 → 96 (5 V-tolerant FPGA I/O, part knowledge); legacy-symbol direction (daisho de2-115 `CLK_HDMI_OUT_P/M`)
  Handoff note (`kh-filings-wave12d.md` C): (stays open): close the "voltage parsed from a sheet path" sub-item (`parse_voltage_from_net_name('/5V_stuff/SIG')` → None at `f88a78e7`). The 12c acceptance's pin-direction bullet (Beehive `CAN_interrupt` / `TDX_CAN_output`) is fixed by Task 3's driver rule. Still open: op-amp / reference outputs and SSR inputs read as logic domains at their supply (kaitallaoua capstone-pcb `mcu_integration` ×7: AD844 / REF192 outputs into an STM32 ADC, moved here from KH-1123; hsetlik PolySynth VoiceBoardR5 TL074 outputs into an MCP4451 terminal ×4 per file), aslak3 MAXI030 (116 → 96; 5 V-tolerant FPGA I/O, part knowledge), legacy-symbol direction (daisho de2-115 `CLK_HDMI_OUT_P/M`, a 2.5 V clock output into a 3.3 V part).
  Harness check (`a9d11680`): Sheet-path sub-item: parse_voltage_from_net_name('/5V_stuff/SIG') -> None at both base (product_ea5f7fd) and tip (product_a9d1168), kicad_core/netnames.py:64 strips to net_leaf before parsing; '/Power/5V_stuff/SIG' and '/3V3_IO/SDA' also None: close it (no longer reproduces; not a 12d change). Fixed part: Esp32_patch_bay circuit.kicad_sch U701_Q0 '15.0V / 3.3V' gone at tip (ADG419 read from VL); dual-supply translators in VM-001 records base -> tip: 74LVC8T245 161 -> 0, 74LVC7T245 127 -> 0, ALVC164245 424 -> 8 (the 8 are 89Mods/LVDC KiCad_GPIO_GPIO.kicad_sch 6.0 V / 5.0 V nets where the ALVC164245 is just one endpoint); antmicro osm-l-bmc-som 173 -> 0; HimaSava udimm-ddr5-tester 21 -> 1, supply 3 -> 1; EI2030 Archer mainboard_pcb 56 -> 5, Caster 6 -> 0. Beehive 'New folder_Pins_config' 4 -> 2 (CAN_interrupt / TDX_CAN_output gone; RDX_CAN_input, Mic_CLK stay). Open part real at tip: kaitallaoua/capstone-pcb pcb_mcu_integration 7 -> 7 (6 nets AD844 OUTPUT / REF192 OUTPUT into STM32F103 PA1-PA6; the 7th, ADC1_IN0_SINE, has three AD844 +IN inputs, not an output, as the high endpoint); hsetlik/PolySynth VoiceBoardR5_DCO and VoiceBoardR5_VoiceBoardR5 4 each (SAW1_FULL, SAW2_FULL, O1_MIXF, O2_MIXF: TL074 output into MCP4451 P0B/P2B); aslak3/MAXI030 116 -> 96, all 96 with an EPF10K endpoint; daisho hw_de2-115-frontend_hdmi_hdmi.sch 4 -> 2, CLK_HDMI_OUT_P/M = SI5338 CLK2A/B (typed input) and PTN3360 IN_D4 (typed input), 3.3 V / 2.5 V. Capstone x7 now sits under KH-667 as stated.
- Wave: 3.1 (was 12d-3; ruled M3).

**2026-12-11 addendum (Wave 12d-3, `a2472182`, stays open; target 3.1 (was 12d-3; ruled M3)):** stays open (partial). Fixed: kaitallaoua capstone-pcb `mcu_integration` 7 → 4 (the REF192 outputs ×3 go); burgrp G3MB SSR inputs 8 → 0; HEXBERRY GAQY212 1 → 0 ×2 units. Open: the 4 capstone records left are AD844 op-amp outputs (`ADC1_IN0_SINE`, `ADC1_IN1..3_OPAMP_*`); hsetlik PolySynth VoiceBoardR5 TL074 outputs 4 → 4 per file ×2 (op-amp half → 3.1 `opamp-overrange-wording`, ruling M3); aslak3 MAXI030 96 → 96 and de2-115 `hdmi` 2 → 2 (3.1, ruled).
  Handoff note (`kh-filings-wave12d-3.md` C): (stays open): fixed: capstone REF192 outputs ×3, burgrp G3MB SSR inputs ×8, HEXBERRY GAQY212 ×2; open: the op-amp half (`opamp-overrange-wording`, 3.1), aslak3 MAXI030 96 and de2-115 `hdmi` 2 (3.1). (C10)
  Harness check (`16113275`): Fixed, base -> tip: kaitallaoua/capstone-pcb pcb_mcu_integration 7 -> 4 (ADC1_IN4/5/6_VREF_* REF192 outputs gone); burgrp/hw-SSR8A board_SSR8A 8 -> 0 (G3MB IN-); logitiles HEXBERRY-V-20Q100 and Power.kicad_sch PWR_EN (GAQY212) 1 -> 0 each. Open, base = tip: capstone 4 (ADC1_IN0_SINE, ADC1_IN1_OPAMP_NOSHD, ADC1_IN2_OPAMP_MEL, ADC1_IN3_OPAMP_AL); hsetlik/PolySynth VoiceBoardR5_DCO and VoiceBoardR5_VoiceBoardR5 4 -> 4 each; aslak3/MAXI030 MAXI030.kicad_sch 96 -> 96; greatscottgadgets/daisho hw_de2-115-frontend_hdmi_hdmi.sch 2 -> 2. **Correction to the product's remainder:** ADC1_IN0_SINE is not an AD844 output: its high endpoints are three AD844 +IN pins typed passive (IC6 / IC8 / IC10, read as 5 V drivers: the passive-input-driver mechanism). Only ADC1_IN1..3_OPAMP_* are AD844 OUTPUT pins. The same wording is in kh-filings B17 opamp-overrange-wording.

**2026-12-11 addendum (Wave 12d-3 filing `opamp-overrange-wording` (3.1; KH-667's op-amp half), `kh-filings-wave12d-3.md` A item 17, folded in by the harness: this KH already covers it):**
Op-amp outputs that swing past a reader's rail get the "level shifter" wording: kaitallaoua capstone-pcb AD844 ×4 (`ADC1_IN0_SINE`, `ADC1_IN1..3_OPAMP_*`), hsetlik PolySynth VoiceBoardR5 TL074 ×4 per file ×2 (ruling M3).
  Harness check (`16113275`): Reproduces: kaitallaoua/capstone-pcb pcb_mcu_integration VM-001 7 -> 4 (the REF192 nets ADC1_IN4..6_VREF_* go). Left: ADC1_IN0_SINE, ADC1_IN1_OPAMP_NOSHD, ADC1_IN2_OPAMP_MEL, ADC1_IN3_OPAMP_AL '5.0V / 3.3V domain crossing without level shifter'. hsetlik/PolySynth VoiceBoardR5_DCO and _VoiceBoardR5: 4 -> 4 each (SAW1_FULL, SAW2_FULL, O1_MIXF, O2_MIXF, 12.0V / 3.3V). KH-667 stays open (partial) at this gate, and its open list is exactly these records ('op-amp / reference outputs ... capstone-pcb ... hsetlik VoiceBoardR5 TL074 x4 per file') plus MAXI030 and de2-115. A new KH for the op-amp half double-tracks unless KH-667 drops it. Either add the wording direction (ruling M3: the over-range is real, only the 'level shifter' wording is wrong) to KH-667 as an addendum, or file it and narrow KH-667 to MAXI030 + de2-115 in the same edit. Target 3.1 matches M3.

### KH-1139: the no-underscore power-name branch (`5VEN`, `5VPGOOD`) still uses the old suffix set

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/kicad_core/netnames.py:229-231` (`_VOLTAGE_SIGNAL_SUFFIXES`)
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (b) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** the no-underscore branch uses the old suffix set, so `5VPGOOD` reads as a rail.
**Fix direction:** share `RAIL_SIGNAL_SUFFIXES` in the no-underscore branch.
**Status at `6b9767e1`:** probe `is_power_net_name('5VPGOOD')` True.

### KH-1143: inverting-regulator output rails stay positive in `rail_voltages`; what_if drops the fix suggestion for inverting rails

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**File:** see the item
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (f) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** `rail_voltages` sign is inconsistent across sources (inverting-regulator output rails stay positive); what_if drops the fix suggestion for inverting rails (see also KH-675 / KH-719).
**Status at `6b9767e1`:** the `/Analog/-5V` part is fixed (a0c24476: reads -5.0); the inverting-regulator and what_if parts not re-verified.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** what_if suggests fixes for inverting rails (de8d3319). Open: the `rail_voltages` sign.

### KH-1145: a full-circle `gr_arc` (|angle| ≥ 360) is treated as a point by bbox / NR-001 / EMC

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/`
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (h) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a full-circle `gr_arc` (|angle| ≥ 360) is treated as a point by bbox / NR-001 / EMC.
**Status at `6b9767e1`:** not individually re-verified.

### KH-1146: courtyard doubling: duplicate `fp_circle` / `fp_rect` not checked; F/B outlines interfere in PM-001; a side doubled on one layer drops both sides

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py`, PM-001
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (i) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** duplicate `fp_circle` / `fp_rect` courtyards are not checked for doubling; different F/B outlines still interfere in PM-001; a side doubled on one layer drops both sides.
**Status at `6b9767e1`:** not individually re-verified.

### KH-1147: contact model: trapezoid / chamfered pads measured as their full box; explicit F.Cu/B.Cu THT pads get no inner layers; slow track-track bbox query; unguarded `roundrect_rratio`

**Severity:** LOW
**Placement:** v3.0.5 with KH-751 / KH-702 (items 1-2); 3.1 (item 3)
**File:** `skills/kicad/scripts/pcb/connectivity.py`, `pcb/geometry.py`
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (j) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** trapezoid / chamfered pads are measured as their full box in the contact model; explicit `F.Cu` / `B.Cu` THT pads get no inner layers (unverified); the track-track overlap query scans a whole bbox (slow on long diagonals); `float(roundrect_rratio)` is unguarded.
**Status at `6b9767e1`:** not individually re-verified; contact-model items belong with the C14 wave (KH-751).

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** item 4 fixed (37e2a564): a bad corner ratio is reported. Open: items 1-3.

### KH-1149: three outline / pad distance helpers duplicate geometry

**Severity:** LOW (code health)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/geometry.py` and callers
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (l) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** the Wave 3 outline / pad distance helpers duplicate geometry.
**Fix direction:** consolidate.

### KH-1150: a courtyard side with only degenerate (< 0.01 mm) segments loses the whole `courtyard_poly`

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py:713` (tests `crtyd_segs[_side]`)
**Discovered:** 2026-10-26, product 3.0.x Wave 3 (handoff §Asks 4 a-l, r); split from KH-674 item (r) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a side with only degenerate segments gives an empty `_unique` and the whole courtyard is marked not closed; PM-001 falls back to the AABB.
**Fix direction:** `if not _unique: continue` (one token).
**Status at `6b9767e1`:** code read confirms.

**2026-11-19 (Wave 12c plan move, handoff ask 5):** → 12f.

### KH-680: `matchBusMember` flat-index-0 fallback for a group label on a group driver is not modelled

**Severity:** LOW (reach ≈ 0)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/connectivity.py` (bus member matching)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4, ruling R6)

**Symptom:** in kicad-cli `P{X Y}` + `Q{Y Z}` on one bus gives P.X = {R1, R2} (KiCad falls back to the member at flat index 0); the analyzer keeps them apart.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: 3.1 (product, 12e plan).

### KH-681: no check for a hierarchical label with no matching sheet pin

**Severity:** LOW
**File:** `schematic/audits.py` / `validate_hierarchical_labels`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4, entry 33)

**Symptom:** KiCad ERC reports a hierarchical label whose parent sheet has no matching pin. Since the Wave 3b false-signal fix (a hierarchical label on a net named by another driver is not "unconnected"), `hierarchical_labels.unconnected_hierarchical` effectively never fires, and nothing reports the missing pin.

**Fix direction / budget:** add the pin-less hierarchical label check; budget: new findings on boards with orphan hierarchical labels.

### KH-687: `~` as `pin_name` / pin number reads as a literal in files < 20250318

**Severity:** LOW (separately budgeted output change)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/reader.py` (`extract_lib_symbols`, pin fields)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4, ruling R14)

**Symptom:** KiCad reads a `~` pin name (and number) as empty below 20250318, as it does for fields (hb-N2); the analyzer keeps `~`. Changing it moves 5,763 entries in 38 quick outputs plus nets movement corpus-wide.

**Fix direction / budget:** apply the field rule to pin names/numbers in its own budgeted round.

**Addendum 2026-11-06 (v3.0.2 survey):** reaches 28.9 M pins in 24 k outputs.

**Addendum 2026-11-15 (v3.0.3 Track H synthetic upgrade lane, kicad-cli 10.0.8 over quick_200, record `results/v303_refresh/REPORT.md` §3e):** KiCad 10 itself writes an empty pin name as `""` (≤ 9 wrote `~`), so the same design re-saved by KiCad 10 already reads `""`. On units whose connectivity KiCad's own netlist shows unchanged, OA-DET loses 1,817 detections in 365 units when the op-amp output pin name goes `~` → `""` (verified dragonlock2/kicadboards `6wire/guard.kicad_sch` U6 MAX4238, pin 1), with RC-DET +874 / 147 units as the cascade, and NT-001 / EP-AUD / PU-001 / LR-001 / PP-001 / SJ-DET findings rename 1:1 (NT-001 14,401 in 757 units). The ruling R13 normalization (`~` → `""` everywhere) would move the OA-DET loss onto every pre-10 file too unless the op-amp detector stops depending on a non-empty output pin name; land both together and use the lane as the check (findings identical between a file and its KiCad 10 re-save).

**2026-11-17 addendum (Wave 12b Track H, survey-H; ruled RULINGS-12b section 4):** the pin *number* `~` → `""` half (`sch_io_kicad_sexpr_parser.cpp:2172`; 5 lane units: AlexCAB ×3, Churrosoft, gregdavill). R13 should name it. Harness check: KH-687 open, title names pin number; schematic/reader.py:99 keeps number verbatim, tilde_empty only on _alt_base name (:114) at 7ed10f3.

**2026-12-13 addendum (Wave 12h, untouched, stays open; target v3.0.4):** stays open → v3.0.4 (R-SN5); the op-amp gap it exposed is fixed as new slug `opamp-unnamed-pins` (below)
  Product check: —
  Handoff note (`kh-filings-wave12h.md` C): (stays open, v3.0.4, R-SN5): the op-amp gap it exposed is fixed separately as `opamp-unnamed-pins` (`16b7fd3d`, `887e308f`). The pin-name / number `~` → `""` change itself is not done.
  Harness check (`a7ede805`): KH-687: Claim (untouched, stays open v3.0.4) confirmed. Tip schematic/reader.py:151-153 keeps pin name / number verbatim; tilde_empty applies only to _alt_base (:168-169) and fields (:800-807). Gate asmr-systems/development-boards eurorack_to_3v3_cv_to_3v3.kicad_sch (version 20211123): 37 net pins with pin_name '~' at base and tip (U9 pin 1 output '~'). KH-687 addendum: Pin '~' -> '' not done (reader.py:151-153 verbatim; 37 '~' pin names on asmr cv_to_3v3 at tip); the op-amp gap is the separate opamp-unnamed-pins (16b7fd3d + 887e308f).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`0de4a019`): a pin name `~` reads empty in older files. **Open:** the pin number `~` (3.1).

### KH-689: KiCad's mixed vector ↔ group sheet-pin mapping is not modelled

**Severity:** LOW (an ERC-error construct)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/connectivity.py` (`match_ports`)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4, survey N4)

**2026-12-13 addendum (Wave 12h filing `bus-group-vector-pairing` (v3.0.4; R-SN7; the H10 residue), `kh-filings-wave12h.md` A item 6, folded in by the harness: this KH already covers it):**
A group bus member whose name is not found on the vector side is not paired by flat index (`schematic/connectivity.py` `pair_bus_members`, mixed kinds paired only at equal width); KiCad's `matchBusMember` (`connection_graph.cpp:3404-3487`) pairs by index. Fixtures `h10_undef_group_vs_vector`, `grp3_vs_vec2_nonames` (`O/sch-SN/runs/kh1129/fixtures-bus.tgz`); corpus jotego 007785 (upgraded) `/Registers/HSIZE`. Reproduces with no alias, so the harness's H10 addendum under KH-1129 moves here. Reach not measured (`bus_width_mismatch` is not surfaced in `bus_topology.unresolved`).
  Harness check (`a7ede805`): Ran tip and base analyze_schematic on copies of O/sch-SN/runs/kh1129/fixtures-bus.tgz. grp3_vs_vec2_nonames: kicad-cli 10 (k10.xml) joins /A/P = TPA1 + TPB1 and /A/Q = TPA2 + TPB2, but tip and base keep P / X0 and Q / X1 apart (5 nets). h10_undef_group_vs_vector (empty project alias table): kicad-cli /A/X = TPA1 + TPB1; tip keeps X and X0 apart. Pre-existing (base same nets). Code: schematic/connectivity.py:243-263 pair_bus_members; mixed kinds pair only at equal width (:261-263). KiCad matchBusMember at kicad-src 6fbb4b0f5f is connection_graph.cpp:3624-3706, with the flat-index fallback at :3668-3700 (if !match && aSearch->VectorIndex() >= 0). Group net members keep VectorIndex 0 (sch_connection.cpp:237), which is KH-680's 'flat index 0' case. Note: Cite connection_graph.cpp:3624-3706 (fallback :3668-3700) at kicad-src 6fbb4b0f5f; :3404-3487 does not match this tree. Add 'Related: KH-680 (open) is the same matchBusMember flat-index fallback for a group label on a group driver; ours has it in the group-group branch (connectivity.py:252-257), this KH in the mixed branch (:261-263). Fix both together.' It is not a duplicate: different input shape and a different branch of our code.
  Harness check (KH-1129 close, `a7ede805`): Fixture h10_undef_group_vs_vector (group sheet pin {X} on sheet A, vector sheet pin X[0..1] on sheet B, joined by a root bus, no alias anywhere): base and tip 1/2 exact, KiCad joins TPA1.1+TPB1.1 as /A/X, we keep X / X0 apart. grp3_vs_vec2_nonames: base and tip 1/3 (KiCad pairs P-X0, Q-X1). Equal-width grp2_vs_vec2_nonames 2/2 and named grp3_vs_vec2_names 3/3 exact at tip. Tip schematic/connectivity.py:243-263 pair_bus_members pairs mixed kinds only at equal width (else bus_width_mismatch). KiCad: matchBusMember flat-index fallback (kicad-src f78e44c4e1 'Add bus group to bus vector connection through hierarchical sheet pins', backported as d296b79c23, in 10.0.2..10.0.8). The upgraded 007785 copy (results/v303_refresh/kept_untriaged/e_upgrade_lane/tree/.../007785) has a null project bus_aliases and no sheet bus_alias, so KH-1129's fix cannot reach it: H10 is indeed not a KH-1129 residue. Note: This is the open KH-689 ('KiCad's mixed vector <-> group sheet-pin mapping is not modelled', match_ports; no symptom text yet). Put A6 and the 2026-11-17 H10 addendum under KH-689 as an addendum (equal-width mixed pairing is modelled; unequal width / name-not-found flat-index pairing is not) instead of filing a new KH.

**Moved here 2026-12-13 from KH-1129 (closed in Wave 12h), as `kh-filings-wave12h.md` C asks:**
**2026-11-17 addendum (Wave 12b Track H `H10`, folded in by the harness, LOW):** undefined bus alias used as a `{X}` group label reads differently from KiCad. In the original 007785 the alias is defined (registers.kicad_sch:802 bus_alias HSIZE); the residue appears only once that definition is gone, which natively happens exactly when a KiCad 10 project keeps its aliases in .kicad_pro (KH-1129). Not isolated; reach unknown.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`ca223da5`, `35534846`); both named fixtures are exact against 10.0.8. **Open:** a vector that drives a group. 10.0.8 puts every member on the driver's first member (run: `D[0..1]` on `P{A B}` gives `/D0` = R1, R11, R12); 11 RC1 pairs by position, as we do at equal width. At unequal width we join nothing and note `bus_width_mismatch`; RC1 pairs up to the narrower side.

### KH-690: a bus-member net is named after a plain label on the net; KiCad names it after the driver's member

**Severity:** MEDIUM (names; membership matches kicad-cli)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/connectivity.py` (naming candidates)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4, class C2)

**Symptom:** bus-member slot names are not naming candidates, for same-wire aliases (N1) and sheet-pin mappings. MAXI030 global `D[15..31]` + local `D[16..31]`: membership equals KiCad's but the name is `D16` vs KiCad `D31`; jotego ktiger has 18 nets with offset sheet-pin ranges (`/CPU_DB0` vs ours `/object/CPU_DB1`, `/MID12` vs `/object/MID28`). Reach: s_pwr 20 nets / 3 boards, s_f1r 1, and part of the s_busr residual.

**Fix direction / budget:** make the driver's member name a naming candidate at bus priority; budget: net renames on bus designs.

**Addendum 2026-11-07 (v3.0.2 Wave 11b-1, candidate `f53d107e`, partly fixed by 20fb4d5e):** fixed: a bus member slot is a naming candidate: a net joined through a bus label takes the member's name at that label's priority (`connectivity.py:992`, `:1210-1224`). Still open: the same-wire alias case (MAXI030, Printer+Sticks `D16` vs KiCad `D31`), previously parked under the closed KH-403, and other residual name diffs with no cause given (tehkanwch 18, wwfsstar 54, neotron 3). The fixed half is gated in the Wave 11b-1 gate (results/v302_w11b1_gate*).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** a second label on a bus entry's wire end is named `A` where KiCad says `/D0`, same pins (run; product filing `bus-named-net-label`, second part). Placement: v3.0.5 or 3.1 (product, 12e plan).

### KH-692: multi-root projects share no text variables, power renames or root instances across peers

**Severity:** LOW (0 corpus multi-root projects)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/hierarchy.py` (`merge_top_level_sheets`), `kicad_core/textvars.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4)

**Symptom:** `${REF:FIELD}` across top-level sheets stays literal (one `TextVarRegistry` per peer); the power rename and root instances are not shared across peers; sheet order follows the named file, not the declared order.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** reach is 67 projects in 13 repos (67 root and 335 peer units), not 0. Placement: v3.0.5.

### KH-693: text-variable tokens left unresolved

**Severity:** LOW
**Placement:** v3.0.4, wave 12e
**File:** `kicad_core/textvars.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4)

**Symptom:** `${#}` / `${##}` page numbers, net/pin functions (`${SHORT_NET_NAME(1)}`), `@{}` math, dates / VCS, `FILEPATH`, custom unit names and KiCad 10 variant overrides stay literal. On the tv sample this leaves 8 values (`${SHORT_NET_NAME(1)}` ×6, `${#}` ×2).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** it also joins nets wrongly: global `LDOO_${#}` on two sheet instances merges, where KiCad keeps `LDOO_2` and `LDOO_3` apart.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`30c3b0c8`): `${#}`, `${##}`, `${SHEETNAME}` and sheet fields resolve per instance. **Open:** `@{}` math, dates / VCS, `FILEPATH`, unit names, net and pin functions, variant overrides.

### KH-697: a vector driver over a group child pairs by name; KiCad gives group members VectorIndex 0

**Severity:** LOW (pre-existing)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/connectivity.py` (`match_ports`)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4)

**Symptom:** `X[0..1]` + `{X0 X1 Y}`: kicad-cli joins cpu X0 with io X0, X1 and Y.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: 3.1 (product, 12e plan).

### KH-698: a label-less cluster of ≥ 3 pins mixing kinds with two shifted-range vectors still unions `grp[0]` positionally

**Severity:** LOW (not seen)
**Placement:** v3.0.4, wave 12e
**File:** `schematic/connectivity.py` (sheet-pin clusters, the `6c488c2` C6 path)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part A (handoff 3b-A §Asks 4)

**Symptom:** could chain like the tnzs C1 case that `6c488c2` fixed for single-kind clusters.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: 3.1 (product, 12e plan).

### KH-701: net-less copper never takes a net — KiCad's `PropagateNets` joins pads through a net-less or `(net 0)` copper shape

**Severity:** LOW (pre-existing; conformance)
**Placement:** v3.0.4, wave 12f-2
**File:** `pcb/reader.py` (`read_board`), `pcb/connectivity.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B (ruling R25); filed by the harness from the handoff §Asks 4

**Symptom:** KiCad propagates nets onto net-less copper (`connectivity_algo.cpp:665-724`: net-agnostic clusters, zones excluded; tracks, arcs, `PCB_SHAPE` and non-free vias take the cluster's net unless the cluster has pads of two nets; it never merges nets). kicad-cli 10 joins two pads through a net-less or `(net 0)` copper `gr_poly` or segment with 0 unconnected. We keep "no net joins nothing". Reach upper bounds: ≈ 430 boards with net-less copper `gr_*`, ≈ 570 with net-0 tracks.

**Fix direction / budget:** the pass belongs in `read_board` (the graph is per net) and moves default-path track nets (`net_lengths`, RT-001), so it needs its own survey, oracle and budget. When it lands, flip the product tests `tools/tests/test_pcb_graphic_copper.py::test_graphic_without_net_joins_nothing` (:105) and `::test_graphic_net_zero_joins_nothing` (:110).

**Addendum 2026-10-29 (3.0.x Wave 4 Part B):** stays open; home is the C14 umbrella KH-751 (rerun Task 111's residual when it lands).

**2026-11-08 (v3.0.2 Wave 11b-2, ruling D1 concern 1):** the converse case. KiCad also re-nets a segment that carries a net in the file, taking the net of the pads it joins, while the analyzer keeps the file's net. JackMatanky kb_snak `snak_28` (2 boards) exposes it now that D1 reads its mixed-token footprints (the candidate PCB snap has 172 footprints, incl. `PWR1` / `JST1` / `PAD1`). The product reports fc CK-003 +2 and 4 RT-001 extras, false by KiCad's reading, budgeted under d6-mixed-tokens. Not re-run against kicad-cli here. Same `read_board` net pass; flip the snak_28 items when it lands.

**2026-11-17 addendum (Wave 12b Track H `KH-NEW-H6`, folded in by the harness):** KiCad's net propagation onto unnetted or mis-netted copper is not modelled. Severity: MEDIUM (false RT-001 on generated and imported boards; missing CC-DET / TS-DET). File: `skills/kicad/scripts/pcb/reader.py:845-853` (segments, arcs, vias keep the stored net), copper graphics, `pcb/routing.py:44-67`; at `de28149d`. KiCad: `connectivity_algo.cpp:684-736` (`propagateConnections`, skips conflicting clusters). Symptom: kb_snak (192 of 204 segments without a net) gives `Unrouted net C1 (9 pads)` ×46; Churrosoft tracks stored on net 144 touch C19 pad 1 (net 152); CRImier copper `gr_arc` traces with no net; a `(net 0)` via in a GND zone. Reach: lane 22 units (RT-001 −359 net, i.e. the lane −558 minus the 199 from H5; CC-DET +12, TS-DET +6); static upper bound 2,096 boards / 267,334 unnetted tracks and vias. Fix: assign single-net cluster nets at read time and leave conflicting clusters alone. Oracle: the board's own `kicad-cli pcb upgrade` output. Ruling H-3: fix in 12f with KiCad's conflicting-cluster rule; fallback 3.1 + declare.

### KH-702: custom-pad residue — zone probes, VP-001 and CP-003 use the anchor box; KiCad 9+ padstack primitives are not read

**Severity:** LOW
**Placement:** v3.0.5 (carried)
**File:** `pcb/geometry.py` (`copper_radius`, `_point_in_pad`), `pcb/copper.py` (VP-001, CP-003 sampling), `pcb/reader.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B (Task 20, survey-deferred); filed by the harness

**Symptom:** after `e44cafe` custom primitives take part in pad-track contact, but zone probes (`copper_radius`), VP-001 `_point_in_pad` and CP-003 sampling still use the custom pad's anchor box (residue e.g. BelaPlatform textile capelet, 1 split). KiCad 9+ per-layer custom primitives and anchors inside `(padstack (layer …) (primitives …))` are not read (front-layer geometry is used), and a hatched primitive fill counts as solid.

**Fix direction / budget:** one shape model for custom pads across contact, probes and sampling; budget `--full` graph + VP-001 / CP-003 on custom-pad boards (2,252 boards carry the construct).

**Addendum 2026-10-29 (3.0.x Wave 4 Part B):** stays open; home is the C14 umbrella KH-751 (one custom-pad shape model with A7-F1 / A7-F3).

### KH-704: JLCPCB CPL bottom-side rotation / X convention has no cited reference

**Severity:** LOW (waits on a reference)
**Placement:** 3.1 (translator half)
**File:** `skills/bom/scripts/translate_bom_pnp.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B (ruling 23); filed by the harness

**Symptom:** the translator's bottom-side rotation and X convention is unchanged. Ruling 23 requires JLCPCB's current published CPL convention, cited in code; no dated reference has been found yet.

**Fix direction:** find the dated JLCPCB reference, cite it, align the transform; oracle = a known-good JLCPCB bottom-side order.

**2026-12-18 addendum (GitHub triage filing `pnp-bottom-rotation-convention` (PR #75 review; cannot tell which side is right; target 3.1 with the verifier), `kh-filings-triage.md` B item 2, folded in by the harness: this KH already covers it):**
`skills/bom/scripts/translate_bom_pnp.py pnp` passes a bottom-side Rotation through unchanged (tip line 681). PR #75 solves bottom-side parts as (180 - KiCad angle) mod 360, the convention of the common KiCad JLCPCB plugin (`G/runs/pr75/geo_real_sot23.txt`: 92 real footprints). One of the two is wrong for JLCPCB. Needs a live answer (JLCPCB's placement preview for bottom-side parts at 90 / 270 degrees); no network request was made in the review.

Harness check (`a7ede805`): Fold into KH-704 ('JLCPCB CPL bottom-side rotation / X convention has no cited reference', `translate_bom_pnp.py`, open): the same open question. At `a7ede805` `translate_bom_pnp.py` normalises the layer (:680) and copies Rotation unchanged (:681, written at :689); no product doc states a bottom-side convention. PR #75 uses (180 - KiCad angle) mod 360 for bottom-side parts (`G/runs/pr75/geo_real_sot23.txt`: 92 real footprints from 1,501 boards). Not settled here: no network request was made. Target per the product's placement: 3.1, with the verifier.

**2026-12-20 addendum (PR #75 contributor comment 2026-12-20T19:44Z, aklofas/kicad-happy#75; product handoff `G/handoff-kh704-addendum-prompt.txt`; trackers only):**
New evidence: U1 = C1849431 OPA1656IDR SOIC-8, bottom side. The KiCad 10.0.8 `.pos` gives 180°, the CPL submitted to JLCPCB says 270°, and the PR #75 solver gives 270° on its own (0.125 mm RMS). All 5 boards were assembled right (pin-1 dimple on pad 1), and JLCPCB made no hold or edit. Caveat: not independent proof, because the CPL came from related solver code. This points against `translate_bom_pnp.py pnp` passing bottom-side Rotation through unchanged, but doesn't settle it. At KiCad 90° and 270°, 180 - θ ≡ θ (mod 360), so before the translator changes, one asymmetric part needs a four-angle check (0 / 90 / 180 / 270) in JLCPCB's viewer.

Verifier port (3.1), maintainer ruling 2026-12-20: the port does not call EasyEDA (EasyEDA's terms, Section VII, restrict bulk or systematic automated access). It reads pad and pin data that the user supplies, and its tests use synthetic fixtures only.

Port-list items from the same comment:
- `audit_board` tries only `fp.rot` and `180 - fp.rot` for parts off the 45° grid, so it misses +90 / +180 / +270 offsets in the supplier library.
- The `pad_number_identity` fallback ignores the `+` mark on electrolytic symbols.

Harness check (`84dd153f`; PR #75 at the 2026-12-16 triage snapshot `G/src-pr-75`):
- `translate_bom_pnp.py` still copies Rotation unchanged (:681, written at :689) and applies no rotation offset from a supplier library on either side.
- For this part, pass-through gives 180 and 180 - θ gives 0. Neither is 270, so the 270 includes a per-part library offset: +90 on top of pass-through, or +270 on top of 180 - θ. The translator's 180 would have been 90° off, but a missing library offset explains that by itself. This data point can't tell the two bottom-side conventions apart.
- `verify_jlc_orientation.py` `audit_board` (:776) builds its candidates as `range(0, 360, 45)` ∪ {`fp.rot`, `180 - fp.rot`}. At `fp.rot` = 30 the set is the 45° grid plus 30 and 150, which leaves out 120, 210 and 300.
- `normalize_library_pads` (:561) remaps only the `D_` / `LED_` packages (which accept `+` as the anode) and `TO-252-2`. Every other package, polarized capacitors included, falls back to `pad_number_identity` (:586).
- The PR may have changed since the snapshot.

**2026-12-20 addendum (product v3.0.4 fork survey (`F/kh-filings-forks.md`, user-approved 2026-12-20; `F/` = the product's `.superpowers/sdd/2026-12-20-v3.0.4-planning/forks/`); the uncited rotation table in the JLCPCB skill docs):**
- `skills/jlcpcb/SKILL.md:129-146` ("Rotation Offsets") gives per-family offsets with no source: SOT-23 / SOT-223 / SMA-SMC +180°, SOIC +90° or +270°, QFN +90°. b4bz `9696ff23` deletes the table.
- `translate_bom_pnp.py:681` / `:689` copies Rotation through, so the table is advice to the agent only.
- **Docs half, v3.0.4:** label the table, in our own wording, as an uncited offline heuristic ("verify in JLCPCB's placement preview") rather than delete it. That matches the PR #75 review.
- The translator half stays as above: 3.1 with the verifier, after the four-angle check.
- Harness check (`84dd153f`): the table is at `:129-146` as stated.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** docs half done (c2babe15): the offsets are labelled uncited. Open: translator and bottom-side rotation.

### KH-706: bom_manager has no report-level `diagnostics`

**Severity:** LOW (report shape change when fixed)
**File:** `skills/bom/scripts/bom_manager.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness

**Symptom:** on the `.kicad_sch` path a sheet that includes its ancestor is skipped silently; on the `.sch` path one stderr `Warning:` line is printed (pinned by `test_sheet_including_its_ancestor_is_skipped_with_a_warning`).

**Fix direction:** add a `diagnostics` list to both paths (a BOM report shape change; re-pin the product test).

### KH-707: unit-count semantics differ across cross_analysis, bom_manager and the analyzer

**Severity:** LOW
**File:** `cross_analysis.py` (`_multi_unit`), `skills/bom/scripts/bom_manager.py` (`_library_unit_counts`), schematic analyzer
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness

**Symptom:** cross_analysis `_multi_unit` infers a multi-unit part from placed unit numbers (the output has no library unit count), so a multi-unit part with only unit 1 placed twice, or with no unit number, compares as separate symbols where KiCad would merge (`GetUnitCount() > 1`, `netlist_exporter_base.cpp:113-119`). bom_manager counts distinct sub-symbol unit numbers, the analyzer counts units with pins, and KiCad uses the highest unit number (differs only for pinless units or gaps).

**Fix direction:** emit the library unit count in the schematic output and use KiCad's highest-unit rule everywhere.

**Addendum 2026-10-28 (3.0.x Wave 4 Part A):** after `be60a07` (missing units by library unit count): legacy symbols resolved through pipeline fallbacks get unit_count 1 (no missing-unit record); the footprint name is taken after the last `:` (KiCad: the first); an unparseable footprint string is not skipped; the pin-based `_unit_count` leftover remains at `reader.py:912`.

### KH-1151: CP-001 `layer` names the footprint's layer when only a cross-side SMD pad fires it

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (a) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** the CP-001 finding's `layer` field still names the footprint's layer when only a cross-side SMD pad fires it (0 seen in 100 boards).
**Fix direction:** fold into the next CP-001 edit.

### KH-1152: a hatch fill on a copper graphic counts as solid

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (b) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a hatch fill on a copper graphic counts as solid (KiCad's effective shape leaves holes; could join both ways). Reach 0.

### KH-1153: a zone with no `min_thickness` on a stroked-fill board is not inflated (KiCad uses 0.25 mm)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (c) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a zone with no `min_thickness` on a stroked-fill board is not inflated; KiCad uses the 0.25 mm default (corpus ≈ 0; harness fixture `tests/fixtures/kh392-antipad/board.kicad_pcb` has this shape and would move).

### KH-1154: VP-001 does not read KiCad 9 via `(filling)` / `(capping)` protection

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (e) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** VP-001 does not read KiCad 9 via `(filling)` / `(capping)` protection.
**Status at `6b9767e1`:** unreachable on the corpus (reach 0, AD-B9).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** reach is no longer 0: 3,400 VP-001 warnings on 67 boards. Ruled (R7): none for a via both filled and capped (IPC-4761 Type VII); filled only is graded as today.

### KH-1157: a modern board with drill-less vias and no `(net_class)` uses 0.3 / 0.1 mm, not the `.kicad_pro` Default class

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py:1152-1157`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (h) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a modern board with drill-less vias and no `(net_class)` uses KiCad's 0.3 / 0.1 mm default; KiCad would use the `.kicad_pro` Default class, which the reader does not read (1 corpus board).

### KH-1158: the connectivity graph places every pad's copper at the hole centre (KiCad uses `ShapePos`)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2
**File:** `skills/kicad/scripts/pcb/connectivity.py`
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (i) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** the pad drill offset decides NPTH copper only; the graph still places every pad's copper at the hole centre (KiCad uses `ShapePos`; pre-existing for all pads, W3-15).
**Fix direction:** contact-model change with the C14 wave (KH-751); rerun `rc_conf_g.py`.

### KH-1160: `copper._mask_opening_size` reads only the pad-local mask margin

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/copper.py` (`_mask_opening_size`)
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (rider 1) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** reads only the pad-local margin (KiCad: pad → footprint → board `pad_to_mask_clearance` → DRC rule) and its docstring overclaims.

### KH-1161: VP-001 `_via_exposed_by_pad` ignores a negative mask margin and one-side tenting (TV-001 and VP-001 disagree)

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (rider 2) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** VP-001 `_via_exposed_by_pad` ignores a negative margin and one-side tenting, so TV-001 and VP-001 disagree.

### KH-1162: a heatsink pad without a TV-001 entry gets no wicking feedback

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** see the item
**Discovered:** 2026-10-27, product 3.0.x Wave 3b Part B; filed by the harness; split from KH-710 item (rider 3) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** a heatsink pad without a TV-001 entry gets no wicking feedback (ruling R53 cost).

### KH-712: the PCB power-rail set is built from schematic power-symbol values and heuristic names, not board net names

**Severity:** LOW-MEDIUM
**Placement:** v3.0.4, wave 12f
**File:** PCB power-rail set (`pcb/*` power-net resolution)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** the rail set comes from schematic power-symbol values and heuristic names. These differ from board net names since power nets can be named from the pin (Wave 3b A2-F2), and KiCad 9+ local power symbols lose rail status on the board (product rails survey §6).

**Fix direction / budget:** derive the board rail set from board net names; budget pcb power-net consumers (its own survey).

### KH-716: SPICE benches that still pass on presence, not a design-derived criterion (entry 13)

**Severity:** MEDIUM (ruling R40 merged)
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/spice_templates.py`, `spice_results.py`
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness (KH-618 remainder)

**Symptom:** protection "diode present" (165 / 300 sample), decoupling below a generic 10 Ω at 1 MHz or "caps present" (1,061), inrush passes whenever `i_peak` is measured and never compares it with `estimated_inrush_A` (334), snubber τ-range (15), rf_chain warns outside −30..+40 dB on heuristic gains (should be info), divider/feedback-network self-comparison, transistor pass on `i_on` alone with a part-library model.

**Fix direction / budget:** each needs a criterion (estimate tolerance, IC-derived Z target) or `info`, with a corpus budget.

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present: three SacMap decoupling / PDN benches report `pass` with `expected: {}` (`skills/spice/scripts/spice_results.py:742`, `:762-773`: pass on a generic `z_at_1m < 10.0`, else pass "Decoupling caps present").

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 7, confirmed by the product).
- Decoupling benches at the tag:
  - `skills/spice/scripts/spice_results.py:708` (`evaluate_decoupling`) and `:728` (`"expected": {}`);
  - `:751-753` pass when Z < 10 Ω at 1 MHz;
  - `:757-759` pass "Decoupling caps present" with no 1 MHz value at all.
- On ping-dev-kit, all 13 decoupling benches are `pass` with `expected {}`.
- Neither ruling is applied at the tag: RULINGS entry 13 (`docs/audit/RULINGS-WAVES-0-2.md:107-109`) or ruling R4 (`.superpowers/sdd/2026-11-15-v3.0.3-planning/RULINGS-v3.0.3.md:10`, 2026-11-15: status → `info` where no design-derived criterion exists).

**Ruling 2026-12-22 (v3.0.4):** (R18) no real criterion gives info / skipped with a reason.

### KH-717: `is_power_net_name` admits signal suffixes (`PWR_OK2`, `5V_FAULT`, `VBAT_ADC`, `5V_ISENSE`, `12V_{FBM}`, `PWR_LED`), so divider chains stop at such a node

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 12j
**File:** `kicad_core/netnames.py` (`is_power_net_name`); `signal_detectors.py:411-425` (`_merge_series_dividers._is_passthrough`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness (pre-existing at base and tip)

**Symptom:** `_is_passthrough` stops at a power-by-name node, so bluesat owr-502 U220 MP2459 reads r_top 47k (4.617 V) instead of 147k (12.7 V); its SPICE fail (159.9 %) was false and is info since `1569ae9` (R39). The LR-001/LA-AUD `PWR_OK2` reading (R25 M6) is the same root.

**Fix direction / budget:** a node that is power by name only and carries exactly two resistors passes through. Moves VD-DET/PR-DET chains corpus-wide; needs a survey and budget.

**Addendum 2026-10-29 (3.0.x Wave 4 Part B, close-triage rider):** the classifier-missed planes of P12c (Earth, `3x2M_NM`, V_SUPPLY, `/ADAU1452/IOVDD`, `_GND_0`, VUSB, pin-named rails) give false return-path entries and RP-002 (m221 MCLK, m000 XTAL). m000's `3x2M_NM` GND needs identity by pin function. `/power/VCCINT` on an LDO `power_out` reads `signal` in net classification.

**Addendum 2026-11-13 (v3.0.2 Wave 11c handoff candidate, verified at `db551674`, partly fixed by 3ade0bb8):**
- **Fixed (local-label form, ruling C-R5):** `_merge_series_dividers._is_passthrough` (`signal_detectors.py:419-425`) lets a power-named node pass when `_local_label_only` holds (`:407-418`: not a known or pin-recognised rail, only local `label`s, and every IC in the design has pins, `:404-405`). bluesat owr-502 U220 MP2459 r_top 47k → 147k, Vout 4.617 → 12.717 V (4 sheets); TPS54560 U220 3.42 → 12.56 V (2 sheets).
- **Still open:** (a) the predicate in the title: `is_power_net_name` is still True for `PWR_OK2`, `5V_FAULT`, `VBAT_ADC`, `5V_ISENSE`, `12V_{FBM}`, `PWR_LED` (probe at db551674; unchanged from base), so the `PWR_OK2` LR-001 / LA-AUD reading stands (survey C assigned it to KH-939, whose fix does not cover it); (b) a rail-named node with a global or hierarchical label still stops a chain; (c) the 2026-10-29 plane-identity addendum (v3.0.3): only `_GND_0` moved (now ground); `Earth`, `3x2M_NM`, `V_SUPPLY`, `/ADAU1452/IOVDD`, `VUSB`, `/power/VCCINT` unchanged.
- **Note:** the merged chain keeps `r_top.value` "47k" beside `ohms` 147000 and lists only R221 (KH-1005 class: the chain record's resistor fields).

**2026-11-19 addendum (Wave 12c, stays open):** (a) fixed in Wave 12c (`7d62c136`): `PWR_OK2`, `5V_FAULT`, `VBAT_ADC`, `5V_ISENSE`, `12V_{FBM}`, `PWR_LED` are not power names; `VDD_ADC`, `3V3_LED`, `*_FLT` stay rails. Open: (b) a labelled rail-named node stops a divider chain → 3.1; (c) plane identity → 12j (R7).
  Harness check (`ea5f7fd1`): (a) is_power_net_name base->cand: PWR_OK2, 5V_FAULT, VBAT_ADC, 5V_ISENSE, 12V_{FBM}, PWR_LED T->F; VDD_ADC, 3V3_LED, 5V_FLT, 12V_{FLT} stay T (A1). Corpus mlab-modules/USBPDSINK01: LA-AUD D3 supply_net PWR_OK2 -> +3V3, RS-001 'PWR_OK2 has no declared source' and the DO-DET PWR_OK2 decoupling gone. (b) 3.1 and (c) 12j per RULINGS-12c D.

**2026-12-11 addendum (harness, KH-1419 close check):** `VBUS_DET_3V` (a divider tap) still reads as a power name, so the net keeps an RS-001 and a DO-DET record on 6 Benjamin-girard units, base = tip; KH-1419's fix restored the real rail's RS-001 without changing the name test.
  Harness check (`16113275`): Gate schematic, Benjamin-girard-1/magnetometer-node-old: RS-001 '+5VBUS has no declared source' 0 -> 1 (heuristic warning) on exactly the 4 units the KH names: '..Commande mars 2026_mainboard mars 2026 proto v1_schematics_sd_card_saving_usb_to_pc', '..geophys_mainboard_schematics_sd_card_saving_usb_to_pc', '..mainboard_v2_schematics_sd_card_saving_usb_to_pc', and '..mainboard_v2_mainboard_v2' ('/sd_card_saving_usb_to_pc/+5VBUS'); the other sd_card sheets keep their single RS-001 (base = tip). Code: _divider_tap_net skips a rail leg whose far net is a lower-named-voltage sense node (signal_detectors.py:4493, _lower_named_voltage + _sense_node). Not changed (and not part of the KH's symptom): the name predicate the KH names as the cause, is_power_net_name('VBUS_DET_3V') is still True at the tip (kicad_core/netnames.py:273, probe), so on the same 6 units 'VBUS_DET_3V' itself keeps RS-001 'VBUS_DET_3V has no declared source' and DO-DET 'IC U16/U17 missing decoupling on VBUS_DET_3V' (6 records / 6 u, base = tip; the net is U17 VBUS_DET input + R106 68k to +5VBUS only).

### KH-719: readers that lose a rail's sign (fixed 79xx estimate +5 V on `-5V`, boost with a negative divider top, `-VCC_5V`, op-amp `-VBAT`, SPICE `_infer_voltage`)

**Severity:** LOW-MEDIUM (KH-675 sibling)
**Placement:** v3.0.4, wave 12g
**File:** `signal_detectors.py` (`_lookup_vref` `LM7[89]…`, boost path, `_rail_name_voltage`), op-amp rail read, `skills/spice/scripts/spice_templates.py` (`_infer_voltage`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness (KH-675 remainder)

**Symptom:** fixed 79xx regulators estimate +5 V on `-5V` (james-l-key U204 LM7905, `rail_voltages['-5V'] = 5.0`); a boost path with a `V-`/`VEE`/leading-minus divider top reads positive (no test); `_rail_name_voltage` reads `-VCC_5V` as 5; op-amp `-VBAT` → +3.7; SPICE `_infer_voltage` has no sign (negative-rail transistor benches run at +3.3 V, results info/warn, never pass) and reads `0V…` names (`0VCC`, `0V_SENSE`) as 0 V (`test_spice_zero_span.py` pins the no-sign quirk and must flip with the fix); op-amp rails on sheet paths (`/sheet/-12V`) are not parsed (lost criterion → info).

**Fix direction / budget:** keep the sign in every reader; budget `rail_voltages` / regulator estimates and the affected benches.

**Addendum 2026-11-13 (v3.0.2 Wave 11c, candidate db551674; slug KH-new-negative-fixed-suffix):** the fixed-suffix reader keeps a sign only for `LM79xx` (`kicad_core/parts.py:238-240`). `[-_](\d+\.\d+)` (`:252-255`) reads other negative fixed parts as positive: `LM2990SX-5.0` → +5.0, `ADP7182AUJZ-5.0` → +5.0. `L7905CV` / `MC7912` → no value. skumlos bkm-129x IC050 LM2990SX-5.0 (input `-6V`) shows `estimated_vout` +5.0 beside `output_rail` `VSSA` now that KH-964 restored the output rail. `rail_voltages` is protected by the VSS guard (`schematic/pipeline.py:342`), but the regulator record is not. The `LM7905` example in the symptom is already −5.0 (fixed before 6138b126). Fix: a negative-regulator family or an input-rail sign (negative Vin, not `inverting`) negates the suffix.

**Addendum 2026-11-13 (Wave 11c, verified at db551674; handoff note "LM317 F+15V info vs LM337 F-15V fail"):** SPICE `_rail_name_voltage` (`skills/spice/scripts/spice_templates.py:894-912`) reads `F-15V` as +15 (a `-` after a letter is not a sign) and cannot read `F+15V` (a `+` inside the token). On jaromir-sukuba/nvm MARGE `nvm_pmain_fpsu`, U16/U17 LM337 are compared against |15| / |8| V and fail (6.7 %, true: the dividers set 16.08 / 7.5 V). U14/U15 LM317, with the same dividers on `F+15V` / `F+8V`, fall to info ("the rail's name carries no voltage"), so two true fails are missed. Fix with the KH-719 sign work: take a `+`/`-` before the number inside a token as the sign. Kicad-side half: KH-new-net-voltage-mid-minus. Gate budget: SPICE regulator_feedback info → fail on the nvm LM317 twins (2 per MARGE sheet).

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, stays open):):**
the `-VBAT` readers.
- An op-amp on `+5V` / `-VBAT` reads V− +3.7 V, unflagged and not repaired (3.7 < 5), at base and tip.
- `_signed_supply_voltage('-VBAT')` gives −3.7 for the MOSFET / BJT benches (added in the range by `e38f67a4`).
- Both disagree with `-VBAT` as a ground return (lane N, `c4c5fd11`). `VBAT` / `-VBAT` reads (3.7, 0) repaired, which agrees with the ground.
- Also: `-VCC_12V` reads (12, −12) with `rails_named` False.
- Reach 0 (no `-VBAT` net in the corpus). Fix direction: return the default for `is_ground_name(net)` in `_signed_supply_voltage` and in the op-amp fallback.
- Evidence: `D/reviews/final-fixwave-rereview.md` m2 and observations 2-3.
  Harness check (`ea5f7fd1`): spice_templates._infer_opamp_rails probe (V+ / V- pins) base -> tip: (+5V, -VBAT) (5.0, 3.7) unrepaired both; (VBAT, -VBAT) (3.7, 0) vee_repaired both; (+12V, -VCC_12V) (12, 0) repaired -> (12.0, -12.0) rails_named False (new in range). _signed_supply_voltage('-VBAT') = -3.7 at tip, function absent at base. is_ground_name('-VBAT') False -> True. Note: 'op-amp -VBAT -> +3.7' is already in KH-719's symptom; the new content is the bench reader, the ground conflict and -VCC_12V (which changed in the range).

**2026-11-19 addendum (Wave 12c, stays open):** Fixed in Wave 12c: L7905CV −5, MC7912 −12, 79L05 −5, MC79M05CDTG −5, bare-suffix fixed parts on a negative input negative, positive codes on a negative input no estimate, the negative-divider boost test, SPICE `_rail_name_voltage` `-VCC_5V` none, transistor benches on a negative supply skip with the reason. Open: the `-VBAT` readers (section C above).
  Harness check (`ea5f7fd1`): Fixed as claimed: L7905CV None->-5, MC7912 None->-12, 79L05 None->-5, MC79M05CDTG None->-5; LM7905 -5 both sides. skumlos bkm-129x IC050 LM2990SX-5.0 on -6V: estimated_vout +5.0 -> -5.0 and rail_voltages VSSA None -> -5.0 (R-G1-7); lookup_regulator_vref('LM2990SX-5.0') stays +5 as stated. james-l-key U204 -5V -5 both sides. SPICE _rail_name_voltage: '-VCC_5V' 5.0 -> None, 'F+15V' None -> 15, 'F+8V' None -> 8. _signed_supply_voltage: '-12V' -12, '-VBAT' -3.7, used by the MOSFET and BJT benches (spice_templates.py:1087/1090/1204). Op-amp rails on /s/+12V and /s/-12V give (12, -12) at both SHAs. Open as stated: _infer_opamp_rails with V+ = +5V and V- = -VBAT gives (5.0, 3.7) at both SHAs (unflagged). **Correction to the product's remainder:** The remainder text should also name two sub-items that are not fixed and not closed by a RULINGS-12c entry. (1) The filed '0V… names read 0 V' item: _infer_voltage('0VCC') and _infer_voltage('0V_SENSE') still give 0.0. It is closed only by the survey G1 recommendation, not by a RULINGS-12c row, and ruling G2-3 calls 0VCC a supply. (2) _infer_voltage is still unsigned at its other SPICE callers: the divider/RC top_net at :339 and :991, the protected_net at :1366 and the power_net at :1749. A '-12V' top net falls back to the default vin. The filed text names _infer_voltage in its title. Minor: SPICE _rail_name_voltage('F-15V') is still +15. This is consistent with R6 and has no effect on the magnitude-only feedback bench, so no action is needed.

### KH-724: reference and bias nodes named like rails get RS-001 "no declared source" and DO-DET "missing decoupling"

**Severity:** LOW
**Placement:** v3.0.4, wave 13c
**File:** RS-001 / DO-DET (power-net consumers)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff (class A4a, R6); filed by the harness

**Symptom:** `1.25V_REF`, `1.8V_REF`, `2.5V`, `REV2V5` read as rails (product legacy sample: RS-001 3 + DO-DET 5 per 80).

**Question / fix direction:** should DO-DET/RS-001 treat a reference node as a rail? Budget: RS-001 / DO-DET on reference nodes.

**Addendum 2026-11-13 (v3.0.2 Wave 11c handoff candidate, verified at `db551674`, partly fixed by 1a5ea052):**
- **Fixed:** a net with a REF token (a token ending in `REF` or starting with `VREF`: `1.25V_REF`, `2V5_REF`, `DDRVREF`; not `REFCLK` / `220V_REFRIG`) is left out of RS-001 unless an IC takes its supply from it, and out of DO-DET's IC power nets unless a regulator, IC or diode output drives it or an IC supply pin sits on it (rulings C-R1..C-R3; `signal_detectors.py:3856-3879`, `:3906`, `:4716`). Gate: RS-001 / RS-002 / RS-003 and DO-DET removals on REF-named nets, std lane.
- **Still open:** rail names without a REF token (`2.5V`, `REV2V5`). The product closes them by argument ("no name rule can tell them from a 2.5 V rail"), but the false RS-001 is a pin question: `_has_direct_source` (`signal_detectors.py:4648-4661`) counts only `power_out` pins, `PWR_FLAG` and regulator outputs, and the output-pin rule in `_reference_net` is applied only to REF-named nets. Fix direction: count an IC or reference-diode `output` pin as a source in RS-001 whatever the name; size it first, since logic outputs sit on rail-named nets too.

**2026-11-19 addendum (Wave 12c, `68f422cc + 9ce0d18f`): partly fixed, stays open.** harness agents at `ea5f7fd1` vs `ca59d562`: Output-pin rule landed (_has_direct_source :5111-5133; _SUPPLY_INPUT_PIN :4227). But the 11c addendum's open names are not all output-pin nets. REV2V5 at rjhelms/compe6502 Hardware_io_card_io_card.sch + Hardware_io_card_CassetteModem.sch is a divider tap (R9 to +5V, R10 + C6 to GND, VD-DET detects it), no IC/diode pin: RS-001 'no declared source' fires on both sides. Same for 2.5V divider/bias taps: adeboni drum_trigger_adapter (R1 +5V / R2 GND), bread-modular 4_mix (op-amp + input bias), kanengomibako Sodium: RS-001 unchanged. Only emdotnet/stmbl 11ua 2.5V went away. No 12c ruling closes divider-made bias nodes. **Still open:** Fixed: an IC or reference-diode output pin sources the rail (except load-switch outputs and supply-named output pins, S-P1). Still open: passive-only bias nodes named like rails (REV2V5 on rjhelms/compe6502 io_card + CassetteModem, a VD-DET +5V/GND divider tap; 2.5V on adeboni drum_trigger_adapter, bread-modular 4_mix, kanengomibako Sodium) still get RS-001. Keep KH-724 open for that (or file it as a new KH, e.g. rs001-divider-tap-bias-node: a net whose only part pins are passives and which is a VD-DET mid-point needs no declared source), or close it by an explicit ruling.

**2026-12-08 addendum (Wave 12d-2, `eca09b22` + `54d30a10`; the product closes it, the harness keeps it open; target 12d-3):** the RS-001 half is fixed; the DO-DET half of the title is not (below).
  Product disposition: close. Passive-only divider / bias taps named like rails need no source: rjhelms compe6502 `io_card` and `CassetteModem` RS-001 `REV2V5` → none; kanengomibako Sodium `2.5V` → none; bread-modular `4_mix` (both copies) `2.5V` → none. Left by design: adeboni drum_trigger_adapter `2.5V` (an audio jack on the net). Declared known false negatives: Benjamin-girard magnetometer `+5VBUS` ×4 (U12). Found by the close A/B outside the census: 4 OLIMEX ESP32-PoE legacy `.sch` units lose RS-001 on `+3.3V` through R39 parsed with both pins on that net (a self-looped resistor read as a tap): right outcome (the KiCad twin's TPS62A02 sources `+3.3V`), wrong reason; `sk-rail-divider-tap` restated −194; new KH `divider-tap-self-looped-resistor` (12d-3)
  Harness check (`02768499`): RS-001 half fixed (eca09b22 _divider_tap, signal_detectors.py:5425 / :5466): rjhelms/compe6502 Hardware_io_card_io_card.sch and Hardware_io_card_CassetteModem.sch 'REV2V5 has no declared source' 1 -> 0 each; kanengomibako/Sodium KiCad_Sodium.sch '2.5V' 1 -> 0; bread-modular 4_mix (both copies) '2.5V' 1 -> 0, plus '+2.5V' on base / line_out / head_out / v2ca / buff_mix / wave of both copies. Left: adeboni drum_trigger_adapter '2.5V' (J2 AudioJack on the net, by design); bread-modular jvca '+2.5V' x2 (JFET Q1 source on the net; not named in the KH). Declared: Benjamin-girard magnetometer '+5VBUS' x4 lost (rs001-rail-named-tap, 12d-3); OLIMEX ESP32-PoE legacy x4 (divider-tap-self-looped-resistor, 12d-3), both confirmed in the gate. DO-DET half NOT fixed: the title's 'DO-DET missing decoupling' on bias nodes without a REF token still fires, base = tip. E.g. bread-modular modules_v2ca_v2ca 'IC U2 missing decoupling on +2.5V' (net = R5, R6, U2 '+' inputs), x2 copies; modules__deprecated_buff_mix 'IC U1..U4 missing decoupling on +2.5V' x2 copies. Corpus: 97 DO-DET 'missing decoupling' records / 74 u at the tip sit on nets whose RS-001 the tip removed, all present at base. Most are passive-only taps: mahmoud-elghamry thermocouple VIN_UVLO x10 (R605, R606, U601 EN/UVLO input), Benjamin-girard *_EFUSE_PGTH x16, EdwardNatasaputra 1.65V x6, ben5049 0V6 x3, rosalyntg +/-10V_COMP_INV x4, semify 4V5, Benjamin-girard +4V5 x3. The 11c fix covered DO-DET only for REF-token names; the 12c 'still open' line spoke of RS-001 only, and 12d-2 closes the KH without the DO-DET half. **Remainder:** Close only the RS-001 half: passive-only divider / bias taps named like rails no longer get 'no declared source'. Keep KH-724 open for DO-DET, or file the DO-DET half new (e.g. dodet-bias-tap-decoupling): DO-DET still reports 'IC U missing decoupling on <tap>' on nets that hold only resistors, capacitors and IC input pins (~97 records / 74 u at 02768499, base = tip; bread-modular v2ca / buff_mix '+2.5V', thermocouple VIN_UVLO x10, *_EFUSE_PGTH x16). The fix is the same tap test DO-DET should share with _divider_tap.

**2026-12-11 addendum (Wave 12d-3, `79277308` + `18f18319`, stays open):** stays open (partial). Fixed: DO-DET "missing decoupling" on passive divider / bias taps, base → tip on the probe units: mahmoud-elghamry `VIN_UVLO` 10 → 0, Benjamin-girard `*_EFUSE_PGTH` 18 → 0, Benjamin-girard `+4V5` 3 → 0, EdwardNatasaputra `1.65V` 6 → 0, ben5049 `0V6` 3 → 0, rosalyntg `±10V_COMP_INV` 4 → 0, semify `4V5` 1 → 0, bread-modular `+2.5V` 10 → 0. Open: Benjamin-girard `ILM` resistor-to-ground nets, 18 records at base and tip; the plan's `EN_UVLO` name: 0 records on the probe units at base and tip (not re-found by name).
  Handoff note (`kh-filings-wave12d-3.md` C): (stays open): the DO-DET half is fixed on the named taps (`fixes-wave12d-3.md`); open: Benjamin-girard magnetometer-node-old `ILM` resistor-to-ground nets, 18 DO-DET "missing decoupling" records at base and tip; the plan's `EN_UVLO` name had 0 records on the probe units at base and tip. (C9) [harness correction: Open: magnetometer-node-old DO-DET 'missing decoupling' 18 / 13 u at base and tip on the TPS25210 eFuse nets: *_EFUSE_ILM (resistor to ground) and, in 16 of the 18, *_EFUSE_EN_ULVO (the design's spelling of the EN/UVLO divider tap, R55 / R58). Drop 'the EN_UVLO name had 0 records'.]
  Harness check (`16113275`): Fixed, base -> tip (units.jsonl rewrites + gate snaps): mahmoud-elghamry thermocouple VIN_UVLO 10 -> 0 (10 u), Benjamin-girard *_EFUSE_PGTH 18 -> 0 (3V3D 10, 5VDAT 6, 5VDEB 2), Benjamin-girard +4V5 3 -> 0, EdwardNatasaputra powerBoard 1.65V 6 -> 0, ben5049 jabr-cm5-carrier 0V6 3 -> 0, rosalyntg ultrasound +/-10V_COMP_INV 4 -> 0, semify motor-shield 4V5 1 -> 0, bread-modular (+@b47ff0a) +2.5V 10 -> 0 (incl. v2ca U2 and buff_mix U1-U4, the KH's named cases). The records stay with the tap dropped from rails_without_caps. Open, base = tip: *_EFUSE_ILM 18 / 13 u (TPS25210 ILM + one resistor to GND). ALSO open, contrary to the product's 'EN_UVLO: 0 records': the plan's name is spelled `EN_ULVO` in the design: `3V3D_EFUSE_EN_ULVO` 10 + `5VDAT_EFUSE_EN_ULVO` 6 = 16 records / 13 u at base and tip (e.g. With_GL3224_Untitled_Untitled U7: R22 470k to +5VBUS_DATA, R24 200k to GND, U7 EN/ULVO input, TP1 TestPoint). The TestPoint makes _divider_tap_net return False (signal_detectors.py:4481: any part other than R / C / IC input). The product's own lane-S A/B (oracle-scripts/S/runs/ab-final/deltas.jsonl) shows these records rewritten with EN_ULVO kept. Full tip walk: tap + test point 23 records / 14 u (EN_ULVO 16 / 13 u, formulaslug fs-2-schematics BSPD 0.26V / 4.5V / 0.5V 7 / 1 u); rail-named single-resistor-to-ground program pins (the ILM shape) 82 records / 55 u (EFUSE_ILM 18, VIN_FOSC 6, 3V3_M2_MODE 6, PWR_TMR 4, PWR_SAV 4, 19V_ILIMIT 2, ...; ground matched by name, some may be sub-sheet views); all 105 present at base. The same Benjamin-girard ILM / EN_ULVO / DVDT / ITIMER nets also keep RS-001 'no declared source' (heuristic), base = tip, through the name predicate (is_power_net_name True on '5VDAT_EFUSE_ILM', '3V3D_EFUSE_EN_ULVO'). **Correction to the product's remainder:** Open list: replace "the plan's `EN_UVLO` name: 0 records" with: `*_EFUSE_EN_ULVO` (the design's spelling) 16 records / 13 u at base and tip on Benjamin-girard magnetometer-node-old, a divider tap with a TestPoint on it (the tap test `_divider_tap_net`, signal_detectors.py:4481, returns False on a test point; same blocker: formulaslug fs-2-schematics BSPD 0.26V / 4.5V / 0.5V, 7 records / 1 u). Keep `*_EFUSE_ILM` 18 / 13 u and widen it to the shape: a rail-named net holding one resistor to ground and an IC input (program pins: ILM, VIN_FOSC, *_MODE, PWR_TMR, 19V_ILIMIT), about 82 records / 55 u at 16113275, base = tip.

- Wave: v3.0.4 (was 12d-3; product 2026-12-11). The open part is DO-DET "missing decoupling" on the TPS25210 `*_EFUSE_ILM` / `*_EFUSE_EN_ULVO` nets, 18 / 13 u: heuristic detector work, no datasheet needed.

### KH-731: DO-DET observations carry no `divider_plus_rail_name` provenance

**Severity:** LOW
**File:** DO-DET record provenance
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** only PR-DET carries the provenance, so what_if cannot tell a manufactured agreement.

**Fix direction:** carry the provenance on DO-DET observations.

### KH-733: diff-pair ESD credit residue — all-input clock buffer and a connector typed `ic` still credited; bare "protection" matched in descriptions

**Severity:** LOW
**Placement:** v3.0.4, wave 13b
**File:** `classify_ic_function`, diff-pair ESD credit (`schematic/net_analysis.py`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff (R13); filed by the harness

**Symptom:** an all-input clock buffer (Si53322) and a connector typed `ic` (SM05B) are still credited; `classify_ic_function` matches a bare "protection" in descriptions (regulators with overcurrent protection, transceivers with ESD protection).

**Fix direction / budget:** budget `differential_pairs[].has_esd`.

**2026-11-24 addendum (Wave 12d, `a620ad29`, stays open):** stays open (partial). Fixed at the credit: a bare "protection" in a description no longer makes a pair's clamp (51 pairs / 26 u true → false). Open: the tracker's Si53322 (3) and SM05B connector (4) are still credited, among 23 declared residual credits (+ FSUSB42 3, ADuM4160 in a project library 4, OB3225 2, T1-Conn 2, VTL5C 2, BALUN+FILTER 1, TP4056 1, ADR1399 1); `classify_ic_function`'s own bare "protection" (505 ICs) → new KH `classify-bare-protection` (12d-2)
  Handoff note (`kh-filings-wave12d.md` C): (stays open): the 23 residual credits by part: Si53322 3, SM05B connector 4, FSUSB42 3, ADuM4160 in a project library 4, OB3225 oscillator 2, T1-Conn 2, VTL5C 2, BALUN+FILTER 1, TP4056 1, ADR1399 1. The classifier's own bare "protection" → `classify-bare-protection`.
  Harness check (`a9d11680`): Gate std, all schematic units: differential_pairs has_esd true 3,927 -> 3,876; true->false 51 pairs / 26 u, false->true 0 (matches 'fixed at the credit: 51 pairs / 26 u'). Residual credits at tip (pair x credited part, from esd_protection): Si53322 (MLAB_IO) 3 / 1 u, SM05B-PASS-TBT connector typed ic 4 / 1 u, FSUSB42UMX 3 / 1 u, ADUM4160 (harp.device.quad.dac lib) 4 / 2 u, OB3225125MLDB6SI-00 2 / 1 u, T1-Conn 2 / 2 u, VTL5C 2 / 2 u, BALUN+FILTER 1, TP4056 (empty value, CustomSymbols:TP4056) 1, ADR1399 1 = 23, exactly as declared. Other non-TVS-named credits reviewed (NUF2221, USB6B1, STF202-22, USBUF02W6, AOZ8904, UCL0524P, H5VU25U, BDFN3310A056R, CG0603 varistors) are real ESD/filter parts. classify_ic_function still returns 'protection' on a bare 'protection' word: kicad_core/classify.py:624-627 (combined value/lib/description).

**2026-11-24 addendum (Wave 12d filing `classify-bare-protection`, `kh-filings-wave12d.md` A item 28, folded in by the harness as a duplicate):**
 - Severity: LOW.
 - Symptom: `classify_ic_function` (`kicad_core/classify.py:624-627`) returns `protection` for a bare "protection" in a description: 505 ICs / 352 u get the class from the description alone (regulators with overcurrent protection, transceivers with ESD protection).
 - Wave: v3.0.4 (was 12d-2, classifier residue; the classify-residue task with KH-1208; the 12 credits stay open).
  Harness check (`a9d11680`): Wave asked: 12d-2 (classifier residue). Code: TIP/kicad_core/classify.py:624-627 'protection' in the keyword tuple over the combined text. Tip corpus: ICs with functional_class protection whose class drops without the description (classify_ic_function(lib_id, value, '') != protection) = 506 / 353 u (base same); e.g. TMUX1511PWR, MAX485E, MAX481E, ADUM4160, THVD2450, TPS259803, LM5060. KH-733 (open) symptom: 'classify_ic_function matches a bare "protection" in descriptions (regulators with overcurrent protection, transceivers with ESD protection)'; fixes-wave12d.md row 30 keeps KH-733 open and also files this KH = double tracking. Note: Fold into KH-733 as an addendum (classifier half: 506 ICs / 353 u at a9d11680, 12d-2), or split KH-733 explicitly; not both open for the same sentence.

**2026-12-08 addendum (Wave 12d-2, `7d156a44`, stays open):** stays open (partial). Fixed: the classifier's bare "protection" (an RS-485 transceiver, level translator, TMUX multiplexer or regulator whose description mentions protection keeps its own class: MAX485E "…with ESD protection" protection → communication; TMUX1511 protection → interface; eFuses / OVP / battery protectors stay protection, P3); 11 of the 23 residual credits through cited keywords (Si53322 3, FSUSB42 3, ADuM4160 4, TP4056 1 → 0 on C3's `fcG.txt`). Open (12 credits, declared): SM05B connector typed ic 4, T1-Conn 2, OB3225 LVDS oscillator 2, VTL5C 2, BALUN+FILTER 1, ADR1399 1. Note: GT4227 "USB 2.0 Switch with ESD Protection" ×8 stays `protection` (base = tip; the CHANGELOG names TMUX only, fix-wave item 7)
  Handoff note (`kh-filings-wave12d-2.md` C): open for 12 credits: SM05B-PASS-TBT connector typed ic 4, T1-Conn 2, OB3225 LVDS oscillator 2, VTL5C 2, BALUN+FILTER 1, ADR1399 1. The classifier's bare 'protection' now yields to the part's own class (7d156a44), and the Si53322 / FSUSB42 / ADuM4160 / TP4056 credits are fixed; parts with no class of their own still take `protection` from the description: GT4227 x8, LMG2100R044 x6 / 2 u, UA78M33CDCYR (empty Value) x2 / 2 u. (C8, as reworded by the harness check)
  Harness check (`02768499`): Gate schematic, design_analysis.differential_pairs: has_esd true 3,876 -> 3,865; true -> false 11 pairs / 5 u, false -> true 0. Credits gone: Si53322 3, FSUSB42UMX 3, ADUM4160 (harp lib) 4, TP4056 (empty value) 1 = 11. Credits left on non-clamp parts, exactly the declared 12: SM05B-PASS-TBT connector typed ic 4 / 1 u (CausticLime1 DebuggingBoard), T1-Conn 2 / 2 u, OB3225125MLDB6SI-00 2 / 1 u (piotr-binkowski kintex-pcie), VTL5C 2 / 2 u, BALUN+FILTER 1, ADR1399 1. (CP2102N, FT234XD, LAN8710A, SN74LVC1G07, STM32F103 credits are `U?` duplicate references, KH-483.) Code probe classify_ic_function base -> tip: MAX485E protection -> communication, TMUX1511 protection -> interface, Si53322 other_ic -> clock, FSUSB42 / ADUM4160 -> interface, TPS259803 eFuse protection kept, GT4227 'USB 2.0 Switch with ESD Protection' protection at both. Classifier half (the folded `classify-bare-protection`), corpus walk of every ic-typed part whose description holds 'protection': classed `protection` only because of the description 536 / 367 u at base -> 341 / 231 u at tip; the rest are eFuse / OVP / battery-protector / ESD / ideal-diode parts (kept by P3), except GT4227 x8 / 8 u, LMG2100R044RARR GaN half-bridge 'with integrated driver and protection' x6 / 2 u (amrelk/projects evelinverter_pcb_drive and _evelinverter) and a custom-library UA78M33CDCYR LDO with an empty Value x2 / 2 u. **Correction to the product's remainder:** Stays open for 12 credits: SM05B-PASS-TBT connector typed ic 4, T1-Conn 2, OB3225 LVDS oscillator 2, VTL5C 2, BALUN+FILTER 1, ADR1399 1. Classifier half: parts with no class of their own still take `protection` from a bare word in the description: GT4227 USB switch x8 / 8 u, LMG2100R044 GaN half-bridge x6 / 2 u (amrelk evelinverter), UA78M33CDCYR on a custom symbol with an empty Value x2 / 2 u (description-only protection ICs 536 / 367 u -> 341 / 231 u; the rest are eFuse / OVP / battery / ESD parts kept by P3).

**2026-12-08 addendum (Wave 12d-2 filing `own-function-words`, `kh-filings-wave12d-2.md` B item 57, folded in by the harness as a duplicate):**
 - Severity: LOW.
 - Symptom: `_OWN_FUNCTION_WORDS` matches bare substrings (ldo, mux, buck, boost; 0 ESD parts hit); a plain analog switch whose text says "switch" but not "mux" (GT4227 "USB 2.0 Switch with ESD Protection" ×8, `Analog_Switch:TS5A3157`; ADG708 / CD74HC4051 / MAX4617 "analog multiplexer") stays `protection` (base = tip; the CHANGELOG names TMUX only). Adding "switch" would demote 26 TPS2592xx eFuses.
 - Wave: v3.0.4 (was 12d-3; with the rest of KH-733).
  Harness check (`02768499`): Tip code kicad_core/classify.py:671-672 _OWN_FUNCTION_WORDS (transceiver, rs-485, rs485, rs-422, translator, mux, isolator, regulator, ldo, buck, boost, load switch) tested as substrings at :753. Probe a9d1168 -> 02768499 classify_ic_function: GT4227 'USB 2.0 Switch with ESD Protection' protection -> protection; TS5A3157 'analog switch with ESD protection' protection both; ADG708 / CD74HC4051 with 'analog multiplexer ... protection' (synthetic) protection both; TMUX1574 'analog mux ...' protection -> interface; synthetic 'ESD protection diode array LDOx' protection -> power_management (the substring looseness). Tip walk: GT4227 x8 / 2 u (greatscottgadgets/hackrf-pro praline and adc-dac) functional_class protection; TPS2592xx x26 / 11 u protection (+22 non-IC records); corpus CD74HC4051 x18 and CD74HC4052/3 read interface, ADG708 x2 other_ic, MAX4617 0: none of the 'analog multiplexer' parts is protection in the corpus (they are the fix-wave report's synthetic probes). '0 ESD parts hit' by the substrings not re-measured. KH-733 (open, stays open partial at 12d-2) has the same function and symptom: 'classify_ic_function matches a bare "protection" in descriptions', with the folded classify-bare-protection addendum; fixes-wave12d-2 row 21 calls that half fixed by 7d156a44, but GT4227 still reads protection. Note: File as a KH-733 addendum (its classify-bare-protection half is only partly fixed by 7d156a44): a plain switch whose text says 'switch' but not 'mux' still reads protection (GT4227 'USB 2.0 Switch with ESD Protection' x8 / 2 u, base = tip); 'multiplexer' does not contain 'mux', so a multiplexer described as 'analog multiplexer ... protection' also stays protection (synthetic probes ADG708 / CD74HC4051 / MAX4617; the corpus copies of those parts read interface / other_ic); the own-function words match as bare substrings (ldo, mux, buck, boost). 'switch' cannot be added: 26 TPS2592xx eFuses must stay protection.

### KH-735: SPI/CAN bus-check residue (master select as CS conflict, empty CAN nets, `CAN1H`/`CAN1L`, terminator filter, passive CS pins, `SS`/`CS` tokens)

**Severity:** LOW
**File:** `schematic/net_analysis.py` (`_analyze_bus_protocols`, `_detect_differential_pairs`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** a master select typed input reads as a CS conflict (Dash BT817); a CAN transceiver with no bus nets reports `nets: []`; `CAN1H`/`CAN1L` names are not detected; a multi-transceiver placeholder can mask a second bare bus; the diff-pair terminator list takes any resistor (no 100-150 Ω filter); CS conflicts are lost when slave CS pins are typed passive/bidirectional or the slave is an FPGA/CPLD; `SS`/`CS` tokens match soft-start/current-sense nets in `chip_select_count`; an ambiguous unpaired CANH falls back to "present" with `nets: []`.

**Fix direction / budget:** per item; budget `bus_analysis`.

**2026-11-24 addendum (Wave 12d, `ff32b32c` + `df889dad` + `46603d10` + `76f665b9` + `a813c1da` + `47093b2f` + `ee7067ad` + `cbb1ccef` + `d66f5429` + `7f13bf10` + `94b9053b` + `184e7a37`, stays open):** stays open (partial). Fixed: (1) a master select typed input is no CS conflict (pin name must carry a select word: ECP5 `CSSPIN`, 74HC595 `RCLK` ×2, MAX7219 `LOAD`, … 20 read); (2) a transceiver with no bus nets is judged on its own pins (bare bus); (3) `CAN1H` / `CAN1L` / `CAN1_H` / `CAN_1_L` / `FDCAN1_H` are bus lines, `CAN1_HS` / `CAN0_LED` / `CAN2_LOAD` / `SCAN1_H` are not (code); (4) a second bare bus is judged (fix wave item 2: stensgrind, Polygonus, fome-mc); (5) terminator filter "parsed and < 1 kΩ", each part's own value (stensgrind `R?`); (7) `SS` / `SS/TR` soft-start and `SENSE*` pins are no chip select. Open: (2) rest, 166 results keep `nets: []` (KH `can-transceiver-list`, 12d-2); (6) passive / bidirectional slave CS pins and FPGA slaves → 3.1; (7) a current-sense `CS` typed output (2 u); (8) ambiguous unpaired CANH → 3.1 (reach 0). Plus the fix-wave re-review's synthetic gaps m-1, m-3, m-4 (filed new)
  Handoff note (`kh-filings-wave12d.md` C): (stays open): items (6) passive / bidirectional slave CS pins and FPGA slaves → 3.1 (a name-only rule adds false conflicts: module pins `D10/SS`, `PI1_CS`, Sierra-Lobo alternate radios); (8) ambiguous unpaired CANH → 3.1 (reach 0); a current-sense `CS` typed output (2 u) cannot be told from a slave `CS` typed output; (2) remainder → `can-transceiver-list`. The fix-wave re-review's synthetic gaps are new KHs / notes (B44, D1-D3).
  Harness check (`a9d11680`): Fixed part, gate std base->tip: (1) bus_analysis.spi[].cs_conflicts 54/43 u -> 35/26 u; 20 units move (17 removed: 46nori PointController SS, retro-keys SPI_CS1, AutoPilotPi, VhARIO, Voron pt100stick, intergalaktik ulx4m ...; 3 shortened: durangoretro x2 ~CS 3->2, TheGamepad FLASH_NCS 4->2); 0 added. (3) code probe at tip detector_helpers.can_line: CAN1H/CAN1L/CAN1_H/CAN_1_L/FDCAN1_H/CANH/CAN_H bus lines; CAN1_HS/CAN0_LED/CAN2_LOAD/SCAN1_H not. (4) protocol_compliance CAN results gain the second bare bus on Deltaphish/stensgrind stensgrind_pcb (left only -> left+right), FOME-Tech/Polygonus Shortage-Version (+CAN+/CAN-), halbritt/fome-mc (+CAN2+/CAN2-). (5) stensgrind_pcb_right differential_pairs CAN termination base 5 R? all 100000 ohm (issue 'termination is 100000 ohm') -> tip [R? 120 ohm], 'present'. (7) spi chip_select_count moves on 4 units (bask185 general_schematics 2->0, felixlu4725 CartDiem_STM 2->1, Benjamin-girard-1 x2 5->4). Remainder: (6) net_analysis.py:1496-1498 still requires pin_type 'input' and _ic_function not mcu/fpga; (7) _NOT_SELECT_PIN/_soft_start_or_sense_net (:1422, :1432) exempt only passive/power pins, so a CS typed output is not exempt: corpus cases cpeniche/hardware Stm_driverModule_motors + _driverModule (VNH5019A-E CS current-sense output on net CS, net_classification chip_select), but their spi chip_select_count is 0 at base and tip (bus_id pin_U1 admits no bare CS net), so no chip_select_count output carries it today. (2) protocol_compliance CAN results with nets [] : base 267 (267 u) -> tip 159 (159 u), not 166. Of the 159: 14 are placeholders of a listed transceiver whose pins resolve no pair; ~25 have an unlisted transceiver (on CAN nets: CAN_TRANSCIEVER generic 7, TCAN332DR 4, TCAN332 2, MCP2542FD 2, SIT1050T 2, TCAN330GD 1, TCAN334 1, TCAN1044 1, SN65HVD231 1; elsewhere in the unit: Tecnologic/unimoc_jacobi TCAN334 x4); ~118 have no CAN transceiver anywhere in the unit (MCU-only sheets: STM32/ESP32/RP2040 CAN_TX/RX, e.g. ClemensElflein/xESC PCB_MCU, Churrosoft OpenEFI-Wideband mcu). **Correction to the product's remainder:** Open: (2) 159 CAN results (159 units) keep nets: [] at a9d11680 (base 267). A wider transceiver list (can-transceiver-list, 12d-2) reaches only about 25 of them (TCAN33x, TCAN1044, MCP2542, SIT1050T, generic CAN_TRANSCIEVER symbols); 14 are listed-transceiver placeholders with no resolved pair; about 118 are files with no transceiver at all (MCU-side CAN_TX/RX only), where nets: [] is the expected outcome. (6) passive / bidirectional slave CS pins and FPGA slaves -> 3.1. (7) a current-sense CS typed output (cpeniche/hardware Stm_driverModule x2, VNH5019A-E) is not exempt (_soft_start_or_sense_net takes passive/power pins only); today it shows only as net_classification chip_select, chip_select_count there is 0. (8) ambiguous unpaired CANH -> 3.1 (reach 0).

**2026-11-24 addendum (Wave 12d filing `can-transceiver-list`, `kh-filings-wave12d.md` A item 8, folded in by the harness as a duplicate):**
- Severity: LOW.
- Symptom: `can_transceiver_kw` (`net_analysis.py:1165`) lacks TCAN33x / TCAN10xx, MCP2542 / MCP2544, NCV734x, so 166 CAN results keep `nets: []`.
- Wave: 12d-2 (each stem cited).
  Harness check (`a9d11680`): Wave asked: 12d-2. Code at tip: can_transceiver_kw at TIP/schematic/net_analysis.py:1224 (base :1165) lacks tcan, mcp2542/2544, ncv734 (confirmed). protocol_compliance CAN results with nets [] : base 267 -> tip 159 (not 166). Of the 159 tip units, only 26 have a TCAN33x/TCAN10xx/MCP2542/MCP2544/NCV734x part; 112 have no transceiver-like IC at all (logic-side CAN_TX/RX sheets). Of 209 tip units with such a part, 26 give nets [] and 69 give no CAN result. Example: Anteater-Electric-Racing 26-27_ROC_ROC_V1 (U3 TCAN330GD) nets []. KH-735 (open, stays partial) already names this symptom ('a CAN transceiver with no bus nets reports nets: []', item (2)); fixes-wave12d.md row 23/24 keeps KH-735 open for '(2) rest' and also files this KH = double tracking. Note: If kept: cite net_analysis.py:1224 at the tip; the list gap explains about 26 of the 159 nets:[] CAN results at the tip (most of the rest are sheets with no transceiver), and 69 units with these parts get no CAN result at all. Prefer an addendum to KH-735 item (2).
- Wave: (2) closed at the 12d-3 gate; (6)-(8) 3.1.

**2026-12-11 addendum (Wave 12d-3, `cf2fc315`: KH-735 sub-item (2) `can-transceiver-list` closes; the KH stays open, (2) closed at the 12d-3 gate; (6)-(8) 3.1):** close (the sub-item). 14 CAN transceiver stems (tcan33 / 34 / 10 / 14, iso1044, mcp2542 / 2544 / 2558, ncv734, tja14, tle925, adm305, sit104 / 105, each cited): `bus_analysis.can` +161 / 133 u, protocol +117 / 95 u. CAN results with `nets []` over the probe units 19 → 21: +6 BeeMS (the merged `U?` record, KH-483's mechanism, labelled there), −4 Tecnologic unimoc_jacobi (pairs found). KH-735 (6)-(8) stay open (3.1). PR-003 still reads its own `_CAN_IC_KEYWORDS` list: new KH `can-transceiver-two-lists`.
  Handoff note (`kh-filings-wave12d-3.md` C): (open; (6)-(8) → 3.1): sub-item (2) `can-transceiver-list` closes (Task 26); the CAN readers of KH-483's merged `U?` (C4 (d)) fold into KH-483's main fix (3.1). (C16) [harness correction: Sub-item (2) closes for the stems Task 26 cited. Record the remainder on KH-735 (stays open): 139 CAN results with nets [] at the tip (base 159): 109 on sheets with no transceiver, 6 KH-483 merged U? (C4 (d)), a listed transceiver whose bus nets are spelled 'CAN H' / 'CAN L' (BeeMS VoltageTap_A_HRLV x2), MCP2557FD and ISOW1044 still unlisted.]
  Harness check (`16113275`): KH-735 (2): protocol_compliance CAN results with nets [] corpus-wide: base 159 / 159 u -> tip 139 / 139 u (28 resolved, 8 added). All 28 resolved units carry a new-stem part (TCAN330GD, TCAN332/332DR, TCAN334, TCAN337G, TCAN1042, TCAN1044, TJA1462, SIT1050T, MCP2558FD; e.g. Tecnologic/unimoc_jacobi x4, RobertPHeller/RPi-RRCircuits x4, antoinehinary x7, ISSUIUC x3). The 8 added: Gregification/BeeMS x6 (merged U? record, KH-483, declared) plus 2 the product did not count: Jsnchg/Heavy-Operations-UI-Industry-System-EI-SSCB (U24 NCV7344, empty Value, CANH / CANL each alone on an unnamed net -> placeholder) and formulaslug/fs-4-schematics CAN_TRANSCEIVER design block (U? ISO1044BD, pins alone). Residue of the same mechanism (a transceiver missing from can_transceiver_kw, schematic/net_analysis.py:1254): embeddedalpha/IMU_V100 PCB_CAN_FD, PCB_IMU_V100, PCB_Project_Architecture U501 MCP2557FD-xMNY (CANH / CANL nets with 3 pins each, a resolvable pair) and amrelk/projects framework-canfd U3 ISOW1044 ('iso1044' does not match 'isow1044'): nets [] at base and at tip, 4 u. Other tip residue with a listed transceiver: CANH / CANL alone on a labelled net (BeeMS VoltageTap x2 'CAN H' / 'CAN L' MCP2542, JochiSt/OpenFlowMeter SN65HVD231, formulaslug fs-3 ISO1050 x2) = KH-1382's class. Whole-range bus_analysis.can 4,609 -> 4,762 (+153 net, 129 u), CAN protocol results 1,387 -> 1,472 (+85 net, 65 u): the product's +161 / 133 u and +117 / 95 u are per-commit A/B figures I cannot isolate from the gate trees (no step outputs yet); not contradicted. KH-735 (whole): Sub-items at the tip: (1), (3), (4), (5), (7) soft-start fixed in 12d; (2) list part fixed now (residue above). Still open, code unchanged base -> tip: (6) passive / bidirectional slave CS pins and FPGA slaves: schematic/net_analysis.py:1549-1551 still requires pin_type 'input' and _ic_function not mcu / fpga; (7) remainder, a current-sense CS typed output: _soft_start_or_sense_net (:1485-1493, identical to base) exempts only passive / power pins; cpeniche/hardware Stm_driverModule_motors and _driverModule keep net_classification CS = chip_select with spi chip_select_count 0 (no output carries it); (8) ambiguous unpaired CANH: reach 0, not touched. **Harness correction:** KH-735 (2): Close the list part of (2) (every stem the KH named is in and those results resolve). Record the residue before closing: MCP2557FD (embeddedalpha/IMU_V100 x3 u) and ISOW1044 (amrelk/projects framework-canfd) still give nets [] (same list-gap mechanism) -> addendum to the new can-transceiver-two-lists KH (v3.0.4), which makes the one shared list; lone CANH / CANL pins on labelled nets -> KH-1382; BeeMS U? -> KH-483. Corpus count on the gate: nets [] 159 -> 139 (-28 / +8); the +8 are BeeMS x6, Jsnchg NCV7344 and the formulaslug CAN_TRANSCEIVER block, not BeeMS only. KH-735 (whole): Keep KH-735 open, target 3.1, for (6), (7) remainder (current-sense CS typed output) and (8). (2) closes once its residue is moved (see KH-735 (2)).

### KH-736: I2C VOL checks SDA pull-ups only; Fm+ not modelled; no mixed-rail Thevenin test

**Severity:** LOW
**File:** `protocol_compliance[i2c].checks.vol_compatibility`
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** only SDA pull-ups are checked; Fm+ (IOL 20 mA) is not modelled; no mixed-rail Thevenin test.

**Fix direction / budget:** budget I2C `vol_compatibility`.

**2026-11-24 addendum (Wave 12d, `ad8a34e1`, stays open):** stays open, retag 3.1 (Fm+ needs a bus-speed input). Fixed: SCL judged, the worse line in `checks.vol_compatibility`, the mixed-rail Thevenin case tested (it was combined in code already). +31 issue strings / 22 u
  Harness check (`a9d11680`): protocol_compliance I2C VOL issue strings ('SDA|SCL pull-up N ohm to V is below') 33 -> 64 = +31 on 22 u, matching '+31 / 22 u'. Base system_analyses.py:1261-1287 judged SDA only but already combined fitted pull-ups as one Thevenin source; tip :1263-1297 loops ('sda','scl') and keeps the worse ratio in checks.vol_compatibility. Fm+ open: iol_ma = 3 fixed at :1266 (UM10204 Std/Fast). bus_analysis already labels speed_mode 'fast_plus' from the pull-up value (net_analysis.py:828), but that is inferred from the same resistor, so it cannot serve as the bus-speed input the 20 mA case needs.

### KH-738: ERC residue — hierarchical-port NC suppression not modelled; double PWR_FLAG and positionless PWR_FLAG marker misses

**Severity:** LOW-MEDIUM
**File:** `schematic/erc_pins.py`, `schematic/net_analysis.py` (`_check_erc_warnings`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** KiCad's hierarchical-port suppression of NC markers is not modelled (≈ 8 % of `no_connect_connected`); nets with two PWR_FLAGs and the positionless PWR_FLAG nearest-pin rule give the remaining pin_to_pin marker misses (recall 0.983 vs kicad-cli 10.0.7).

**Fix direction / budget:** model both rules; budget `erc_warnings`.

**2026-11-24 addendum (Wave 12d, `77418187` + `590169ea` + `97fd4dfe` + `977e96dc` + `6dd61ae2` + `e4688885` + `d32d3650`, stays open):** stays open (partial). Fixed: (b) two PWR_FLAGs on one net, (c) the positionless PWR_FLAG nearest-pin rule (pin_to_pin changed 1,122, added 138 error, 111 matched to a KiCad marker on the same two pins, 26 legacy with no oracle, 1 PatinhoFeio partial; agreement 0.79 → 0.984 root); (a) a no-connect marker on a hierarchical label or sheet pin (`no_connect_connected` −816 / 114 u; KiCad raises 0 of 802 with a verdict). Open: (a) the wire-stub form and KiCad's order-dependent loss (new KH `erc-nc-stub-off-port`; cause in KH-1309)
  Handoff note (`kh-filings-wave12d.md` C): (stays open): (b), (c) fixed; (a) partial (port marker fixed, stub form → `erc-nc-stub-off-port`).
  Harness check (`a9d11680`): Whole range base -> tip, design_analysis.erc_warnings: no_connect_connected 2,621 -> 1,805 (-816 / 114 u, matches); pin_to_pin 48,169 -> 48,307 (+138 net / 111 u, matches 'added 138'); the 0.79 -> 0.984 agreement not re-measured. Remainder real at the tip: kicad-cli 10.0.8 ERC on 13 root files with tip records; KiCad agrees on picocomputer rp6502, dj505 PicoFX, ezzatisawesome roamer, pashutk usb-shorts-tester, urti-mainboard tx / rx, CapnKernel openkayo, 0x544D kuro65; we report and KiCad does not on MR-DOS MWGEN-G1 (SYNC, SysRefReq), HumbleDeer WhisperDrive (MOS1_PWM, MOS2_PWM), fuad1502 open-running-watch (1V8, 3V_EN, 3V3_EN), F6ITU Alexandrie (+5V), bagnaram my-keyboard (COL0), erikbeerepoot bramble hub-carrier-board (GND). I did not classify which are the stub form and which are KiCad's merged-sub-net loss (KH-1309). Split (b), (c) fixed; (a) port-marker fixed; stub form -> erc-nc-stub-off-port as stated.

**2026-11-24 addendum (Wave 12d filing `erc-nc-stub-off-port`, `kh-filings-wave12d.md` A item 24, folded in by the harness as a duplicate):**
 - Severity: LOW.
 - Symptom: a no-connect on a wire stub off a hierarchical port is not modelled, and KiCad's order-dependent loss of a merged sub-net's no-connect (the KH-1309 cause) explains part of the rest.
 - Wave: 3.1 (connectivity parity, with KH-1309).
  Harness check (`a9d11680`): Wave asked: 3.1 (with KH-1309). Code at tip (commit 97fd4dfe, schematic/connectivity.py): nc_on_port is true only when every no-connect point is itself a hierarchical-label or sheet-pin point, so a marker on a wire stub off the port is not modelled (confirmed by reading; no corpus count re-run). KH-738 (open) symptom 'KiCad's hierarchical-port suppression of NC markers is not modelled'; fixes-wave12d.md rows 13/14/16 keep KH-738 open for '(a) the wire-stub form and KiCad's order-dependent loss' and also file this KH = double tracking. Cause of the order-dependent loss is recorded under KH-1309 (moved to 3.1). Note: Fold into KH-738 as an addendum (stub form + KiCad order-dependent loss, retag 3.1 with KH-1309), or close KH-738 and keep this one; not both open.

### KH-739: RC/high-pass residue — caps to different grounds merge onto one R, reversed high-pass nets, `claimed_components` inconsistency

**Severity:** LOW
**Placement:** v3.0.4, wave 12j
**File:** RC-DET / high-pass records (`signal_detectors.py`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff (R21, R22); filed by the harness

**Symptom:** caps to different grounds or far nodes still merge onto one R (unlabelled since R21); high-pass `input_net`/`output_net` read reversed when the resistor sits source-side; `claimed_components` is inconsistent between RC records (R22).

**Fix direction / budget:** budget RC-DET records.

### KH-743: alternate SPICE backends — Xyce/LTspice phase unit, LTspice parser misreads exponents and two-`=` lines, `let` skipped

**Severity:** LOW
**Placement:** 3.1 (`let`); v3.0.5 (Xyce phase unit)
**File:** `skills/spice/scripts/spice_simulator.py`, `spice_results.py`
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** Xyce/LTspice phase unit not established (only the ngspice read converts radians); the LTspice output parser misreads exponent numbers (`1.58e+04`) and lines with two `=`; LTspice/Xyce skip `let`, so the crystal note blames the sweep.

**Fix direction:** establish units per backend; fix the parser (see KH-629).

**Addendum 2026-11-06 (v3.0.2 survey, verified at `4c2a0d6`):** the misread is a crash: the LTspice `.meas` regex `^(\w+):\s+.*?=\s*([-+]?[\d.eE]+)` (`spice_simulator.py:340`) and the Xyce one (`:442`) stop at the exponent sign, so `1.58e+04` / `1.58e-04` capture `1.58e` and `float()` raises `ValueError`, uncaught at `simulate_subcircuits.py:263`. Fix with an exponent-aware number pattern (`[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?`).

**Addendum 2026-11-06 (v3.0.2 Wave 11a, candidate `5510006a`, partly fixed):**
- **Fixed:** product v3.0.x-dev 40a2d271 fix(spice): LTspice and Xyce measurement output with a signed exponent parses instead of crashing (v3.0.2 Wave 11a Task 14, unreleased; local and unpushed at the handoff).
- **Verification:** harness re-read at `5510006a`: a shared `_NUM` pattern (`skills/spice/scripts/spice_simulator.py:31`) is used by the LTspice (`:343`, `:348`) and Xyce (`:444`) parsers. Probe: `1.58e+04`, `-3.2E-05`, `1.5917e+04` and the Xyce `1.58e-04` all parse.
- **Left open:** the Xyce/LTspice phase unit; LTspice lines with two `=` (`.*?=` still takes the first `=`); `let` still skipped on LTspice/Xyce (`:305`, `:417`). All expected PARTIAL.

---
Tally: 33 checked — 27 FIXED, 6 PARTIAL (482, 554, 559, 743 as the maintainer expected; 634, 647 claimed FIXED but PARTIAL), 0 NOT-FIXED, 0 UNCLEAR.

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** the e1357434 refusal removes these from `simulate_subcircuits` only. **Still open** through EMC's PDN benches on LTspice / Xyce (`find` / `when` measures): the parser still takes the first `=` (`spice_simulator.py:343`), `let` is still skipped (`:304`, `:416`) and the phase unit is still not established. Same gap as KH-629.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** LTspice phase in degrees and two-`=` lines fixed (8f6a3ba6). Open: the Xyce phase unit, `let`.

### KH-744: op-amp library `supply_min` values look high (OPA1612, TL07x, NE5532)

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**File:** op-amp model library (`supply_min`)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff; filed by the harness

**Symptom:** OPA1612 9 V vs 4.5 V datasheet; TL07x vs TL07xH; NE5532. They decide S2's below-minimum warns/infos.

**Fix direction / budget:** verify against datasheets before editing; budget op-amp bench status.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 21f27d74):** fixed: TL072 / TL074 `supply_min` 7 -> 4.5 V (`spice_part_library.py:35-38`); confirmed harness-side against SLOS080W §5.3 (local datasheets/TL072-019ed851.pdf): VS min 4.5 V for all devices except NS/PS packages and TL07xM (10 V). Still open: OPA1612 `supply_min` 9 V (`spice_part_library.py:55`) against the 4.5 V the KH cites, and NE5532 8 V (`:41`) are unchanged; not scheduled in the handoff. TL082/TL084 also still carry 7 V (`:39-40`), outside the KH's list. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** NE5532 `supply_min` is too LOW (8 V in the table vs 10 V in the datasheet), not too high.

**2026-12-13 addendum (harness, from the Wave 12h filing `spice-opamp-high-gain-bench`):** 1vers1on U19 ×2 (OPA1612): SP-WARN 'supply 5 V below the part's minimum 9 V', expected 20.1 = simulated 20.1; the table's OPA1612 `supply_min` 9 V against the data sheet's 4.5 V is this KH.
  Harness check (`a7ede805`): The op-amp bench does place Cf across Rf (spice_templates.py:441-445) and measures a decade below 1/(2 pi Rf Cf) (:540-541). It then floors the frequency at 1 Hz (:542), which is KH-1066's mechanism. The 18 rows of spice-fail-warn.tsv (= reconcile-pcb.md section 6; statuses and notes checked in the kept /tmp/claude-1000/w12h-close/spice/cand spice.json; tip records from the gate snaps) split as follows. (a) Benjamin-girard Simulation_mag_v2 U3, magnetic_expension_v2 U12 / U6 / U9 and ANALOG_BALANCING U6: Rf 100 MOhm || Cf ~10 uF, pole 0.0002 Hz, SP-FAIL x5. jrleeman U2: 100 MOhm || 100 nF, pole 0.016 Hz, SP-FAIL. ThyFriendlyFox U3 (1.59 Hz), dodotronix U2 (0.019 Hz) and iandouglas96 U3 / U4 (0.34 Hz): SP-WARN x4. These 10 are KH-1066. (b) 1vers1on U19 x2: OPA1612, 'supply 5 V below the part's minimum 9 V', expected 20.1 = simulated 20.1. That is KH-744 (open; OPA1612 supply_min 9 V against the datasheet's 4.5 V). (c) cristobalcuevas U1: ADA4610-2, 'below the part's minimum 10 V', 1.0 = 1.0. A supply warn, not a bench gain limit. (d) Windfisch analog-synth x5: pspice:OPAMP TL074, expected -500, simulated 11.86, no Cf or a 145 Hz pole, the same result with or without Cf. Neither KH-1066 nor the stated mechanism explains these; not diagnosed. The counts 6 SP-FAIL / 4 u + 12 SP-WARN / 10 u match the TSV.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 1).
- bluerobotics/ping-dev-kit U402 OPA1612AIDR (V+ on `RX_5V`): both units are `status: warn`, "supply 5 V below the part's minimum 9 V".
  - The table has `skills/spice/scripts/spice_part_library.py:55` `supply_min: 9`; TI SBOS450C §6.3 p4 gives 4.5 V (±2.25 V) to 36 V.
  - Harness spice outputs: 14 warns on 2 repos (ping-dev-kit with its @a95dde0 copy, 1vers1on/ht).
- The model cache writes `supply_min: 9` into `spice/models/manifest.json` (source "lookup"), so a table fix should also refresh cached lookup entries.
- Same table:
  - TL082 / TL084 carry 7 V (`:39-40`). TI SLOS081O §5.3 gives 4.5 V, with 10 V only for the NS / PS packages and TL08xM. This gives 27 info results.
  - OPA4991 carries 4.5 V (`:83`). TI SBOS969F §6.3 gives 2.7 V. No corpus warn seen.

### KH-746: SPICE bench-input residue — a regulator divider holding a pot leaves no record; op-amp ground-leg filter matches refs by prefix

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**File:** `skills/spice/scripts/` (regulator pot guard, op-amp ground-leg filter)
**Discovered:** 2026-10-28, product 3.0.x Wave 4 Part A handoff (R34 M6, M8); filed by the harness

**Symptom:** a regulator whose divider holds a pot/trimmer (pot guard) leaves no SPICE record at all; the op-amp ground-leg filter matches refs by prefix (`R1` drops an `R10…` line).

**Fix direction / budget:** report the pot case as info/skip with a reason; match refs exactly.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 21f27d74):** fixed: (b) the op-amp ground-leg move drops the input resistor's line by exact element token, not prefix (`spice_templates.py:470-471`); product test `GroundLegElementTest` (R1 vs R10). Still open: (a) is not touched by this wave: an LM317-family (three-terminal ADJ) regulator with a trimmer in its divider still breaks out before a `feedback_divider` is set (`signal_detectors.py:2141-2145`), so `generate_regulator_feedback` returns None (`spice_templates.py:1469-1471`) and `simulate_subcircuits.py:238-239` / `:304-305` write no record at all. Non-three-terminal regulators with a trimmer already get the info 'divider arm X is adjustable' (`spice_results.py:845`, since 4438e8bd). No schedule in the handoff. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

### KH-751: C14 board contact-model umbrella — pad-to-fill contact misses make `--full` call 11/296 modern boards incompletely routed that kicad-cli reports fully routed

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 12f-2
**File:** `pcb/connectivity.py` (`--full` copper graph), `pcb/geometry.py` (pad contact)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** pad-to-fill contact misses (A10-F2) make `--full` call 11/296 modern sample boards incompletely routed that kicad-cli 10.0.7 reports with 0 unconnected items (m035 m110 m121 m123 m135 m158 m166 m170 m187 m207 m292; e.g. m110 `+BATT`: BT2 contacts 12.85 mm apart joined through the F.Cu fill). Each is a fab-gate FAIL (P17, R64).

**Items:**
- (a) pad-touch over-approximation for trapezoid / chamfer / padstack pads;
- (b) `REF:N#k` keys would collide with a pad literally numbered `1#2` (no corpus instance shown);
- (c) fill-only nodes (entry 50, KH-364);
- (d) A10-F1, A7-F4 (effect 0), A10-F3 / F4 / F6;
- (e) A7-F3: 19/1,116 roundrect VP-001 via centres outside the corner;
- (f) A9-F7: blind-via stub (101 files);
- (g) A9-F8: zone holes (with KH-644).

Home of KH-701, KH-702 and KH-710 (a)(b)(c)(i).

**Fix direction / budget:** each item lands with a rerun of `rc_conf_g.py` and its own budget; A10-F2 first.

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** KH-364 merged here as item (c) (fill-only zone nodes): `pcb/connectivity.py:567-592` joins a fill only to its member nodes (pads, vias, track ends, graphics); no fill-region node exists, so a fill touched by nothing else never counts. KH-364's arcs / track-track (6f99b5cb) and track-in-zone (1c71826e, f38aceb7) halves were already fixed. Carried in the C14 contact-model wave (ruling R1).

**2026-12-11 addendum (Wave 12d-3 filing `rt001-pad-fill-margin-contact` (v3.0.4, GitHub #72 G4), `kh-filings-wave12d-3.md` A item 5, folded in by the harness: this KH already covers it):**
RT-001's pad ↔ fill contact samples 9 points at 85 % of the pad radius and misses fill or thermal spokes that touch only the pad's margin (boards 7, 9, 11, and 13 on saved fills of the 29-board sample, `W3/surveys/` TG G4 evidence `runs/g4/`).
  Harness check (`16113275`): True at the tip: pcb/connectivity.py:25-37 _node_probe_points takes the centre plus 8 points at 0.85 x copper radius (9 probes). pcb/connectivity.py did not change from 1974fa1d to 16113275 (only pcb/assembly.py and pcb/copper.py did), so the survey's 02768499 probes hold. W3/oracle-scripts/TG/runs/g4/pernet.json: rt_only (DRC 0 saved / 0 refill) on boards 7, 9, 11 (GND), and board 13 rt_and_refill_only (saved 0, refill 1), as stated. Duplicate: open KH-751 (C14 board contact-model umbrella) has this mechanism as its headline: 'pad-to-fill contact misses (A10-F2) make --full call 11/296 modern boards incompletely routed that kicad-cli reports fully routed', fix A10-F2 first. Ruling P6 asks for v3.0.4 + 3 KHs. That can be met as 3 lettered items of KH-751 (flag for the lead).

**2026-12-11 addendum (Wave 12d-3 filing `rt001-zone-zone-same-net-contact` (v3.0.4), `kh-filings-wave12d-3.md` A item 6, folded in by the harness: this KH already covers it):**
Same-net zone ↔ zone fill that overlaps or touches is not joined (boards 1 and 20, KiCad 5 inflated fills).
  Harness check (`16113275`): True at the tip: pcb/connectivity.py:567-593 (Phase 3) unions only the member nodes of one fill_id. Two same-net fill regions that overlap or touch are never joined, because no fill-region node exists. pernet.json: board 1 GNDPWR and board 20 /LED_AX are rt_only (DRC 0 / 0). KH-751 is the open contact-model umbrella. Its item (c) (fill-only zone nodes, merged from KH-364: 'no fill-region node exists') has the same root. Add it as a new lettered item of KH-751 rather than a separate KH.

**2026-12-11 addendum (Wave 12d-3 filing `rt001-island-count-vs-drc` (v3.0.4), `kh-filings-wave12d-3.md` A item 7, folded in by the harness: this KH already covers it):**
KiCad DRC counts copper islands that hold no pad and RT-001 does not (board 19: 3 phase nets, 1 vs 2); RT-001 over-merges on board 21 (6 nets, 20-23 vs 24-32); board 10 off by one. Items 5-7 together: RT-001 disagrees with DRC on 7 of 476 sampled nets; E 300-1,000 boards carry at least one RT-001 error DRC does not report (5 of 29 sampled). The contact model is read by RT-001, PS-002, VS-002, RP-002, DP-005, NR-001.
  Harness check (`16113275`): pernet.json at 02768499 (the contact model is unchanged at the tip): board 19 /A_Phase, /B_Phase, /C_Phase RT edges 1 vs DRC 2 (both modes); board 21 A_COM0-6 RT 20-23 vs DRC 24-32; board 10 GND RT 205 vs DRC saved 206 / refill 205. Board 10 differs from saved fills only and agrees with refill. 'DRC counts copper islands that hold no pad, RT-001 does not' is KH-751 item (c): 'a fill touched by nothing else never counts' (pcb/connectivity.py has no fill-region node). Board 21's over-merge has no named cause yet: keep it as an open sub-item under KH-751.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (open): (1) probe-contact on a rotated LQFP, folded under the 2026-12-11 `rt001-pad-fill-margin-contact` addendum: lennartquerter euro-rack-synth `plaits_brain.kicad_pcb` GNDREF 6 islands (U6 STM32F411 LQFP-64 at 135°, pads 12 / 18 / 31 / 47 / 63 reach the pour only through spokes) and its cross_full RP-002 ×3 + PS-002 info → error (premise false; KiCad DRC 0 unconnected); Amronos opus rp2350-dev `+3V3` 16 → 2 islands (C8:1 + U4:49). (2) zone ↔ zone same-net contact, under `rt001-zone-zone-same-net-contact`: pmnlla neokey latch `GND` 2 islands (F.Cu zones 0 / 4 / 6 abut at x ≈ 140.86 / 142.52; U1 EP pad 9 in zone 6's fill). All exposed by Task 1's placement; same records on the `(at)`-form boards at base.
  Harness check (`a7ede805`): Probed pmnlla neokey latch/latch.kicad_pcb (K11, 19 transforms) --full: tip RT-001 'Incompletely routed net GND (2 copper islands hold its 6 pads)'; base gives 7 other RT-001 (all footprints stacked at the origin); product drccmp1.json (task-1 checks) marks it agrees:false vs nightly DRC. plaits_brain GNDREF 6 islands and Amronos opus rp2350-dev +3V3 cited from the product's runs (drccmp1.json row agrees:false; task-1 report L149-151), not re-run. '(at)-form board at base gives the same records' not re-checked.

**2026-12-18 addendum (product → harness, GitHub #72 item 4, a second RT-001 vs DRC sample at the tip; `W3/12h/runs/rt001-drc/FINDING.md` "For KH-751"):**
56 boards: 40 with an island RT-001 on a ground net whose zones all carry saved fills (the reporter's shape) + 20 with island RT-001 on other nets only, seed 20261218. Tip `analyze_pcb.py --full` vs kicad-cli 10.0.8 DRC on saved fills and with `--refill-zones`. 0 stale-fill cases. 21 false island RT-001 nets on 13 boards (G4: 5 on 5 of 29): same-net zone ↔ zone fill contact 12 nets / 9 boards (KiCad 7-9 files; G4 saw it only on KiCad 5 inflated fills, here it is the most common cause); pad-edge contact missed by the 9 probes 6 / 3 (long thin pads reached at their ends: USB-C A12 / B1, a card socket, solar-cell pads); not pinned 3 (026 GND, 037 +3V3 on a KiCad 5 segment fill, 053 Net-(D5-A)). Reach: about 1 in 4 sampled boards with an island RT-001 carries at least one false one (E ~800 of 3,643, wide; G4 said 300-1,000). DRC-only: 13 floating track pieces on board 028, which RT-001 does not count (islands that hold no pad).
  Harness check (`a7ede805`): re-running the product's `compare.py` on its `out/` from a scratch dir rewrites `compare.tsv` byte for byte: 56 judged (005 / 034 / 036 are KiCad 11 dev format 20260901 / 20261031, refused by kicad-cli 10.0.8; 043 refill timed out at 600 s), 573 agree, 21 tip-only nets / 13 boards (G 10 / 9, N 11 / 4), 0 stale-fill, 1 refill-only (008 GND), 1 DRC-refill-only (052 GND), 13 DRC-only (all 028). Two boards re-run from fresh copies with `product_a7ede80` skills and kicad-cli 10.0.8 give the product's records: 059 lg_hvac_esp32 (zone ↔ zone; KiCad path C1:1 → via → In2.Cu fill z5 → fill z6 → via → U1:2) RT-001 +12V / +3V3 2 islands each, DRC 0 unconnected on saved fills and refilled; 013 PicoMemcard (pad edge) RT-001 GND 2 islands, DRC 0 / 0. Census re-read: 27,031 island rows / 3,643 boards, 1,535 ground-net boards with all zones filled (21,167 PCB output files; the FINDING's 21,166 skips one it cannot parse). **Correction:** the 9 zone ↔ zone boards span KiCad 6-10 formats, not 7-9: 016 20211014 (K6), 039 20221018 (K7), 009 20240108 (K8), 008 / 053 / 056 / 059 20241229 (K9), 010 / 041 20260206 (K10). Code at the tip as in the 2026-12-11 addenda: `pcb/connectivity.py:24-37` (`_node_probe_points`, centre + 8 at `max(0.05, 0.85 × copper radius)`), Phase 3 at :577. Nothing new to file: the three causes are the `rt001-zone-zone-same-net-contact` and `rt001-pad-fill-margin-contact` addenda and item (c).

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 README-search candidates (`12k/kh-candidates-readme.md` item 7). Same-net zone-to-zone fill contact.
- bluerobotics/ping-dev-kit `--full` reports two nets as incompletely routed:
  - "Incompletely routed net 3V3 (2 copper islands hold its 84 pads)";
  - "/Power/5V Buck/PGND" (2 islands, 17 pads).
- kicad-cli 10.0.8 DRC on copies reports 0 unconnected, both on the saved fills and with `--refill-zones`. All 199 violations are `lib_footprint_issues`, far under the 499 cap.
- Each net has two touching same-net fills from different zones:
  - 3V3: zone 32 fill 92 and zone 33 fill 93 (In1.Cu), distance 0;
  - PGND: U801 pads 2 / 29 / 33 sit only in zone 1's fill and the other 14 pads in zone 18's.
- Phase 3 joins nodes only within one fill region (`skills/kicad/scripts/pcb/connectivity.py:576-606`), so the two fills are never joined.
- Evidence: `results/v304_kh_candidates/C/c7/`.

### KH-752: the inferred stackup is absent from the output and from EMC

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 12g
**File:** `pcb/pipeline.py` (`setup.stackup` / `stackup_source`); `emc/scripts/emc_rules.py` (`_rail_plane_cap_f`, ~:3393-3440)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** `setup.stackup` stays `[]` when `stackup_source` is `inferred` (18 multilayer boards of the 449). EMC `_rail_plane_cap_f` and its εr use no stackup there, while Task 112's return path uses the inferred one, so R51 parity does not hold in EMC. Reach today ≈ 1-2 boards (a 6-layer board infers ≈ 0.27 mm, under the 0.3 mm pair limit).

**Fix direction / budget:** output-shape decision (emit the inferred stackup and feed it to EMC); budget the EMC plane-capacitance consumers.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 3). The sacmap-rev2 board is not on the harness box and was not re-run; the evidence comes from code reads and corpus copies.
- **The fallback:** XT-001 takes H from the first core / prepreg in `setup.stackup`, else 0.2 mm (`skills/emc/scripts/emc_rules.py:2964-2977`, text at `:3057`). BE-001 (`~:2689`) and RP-001's `_stitch_radius_mm` (`:4212-4224`) use the same fallback.
- **Not passed on:** the PCB analyzer infers KiCad's default stackup (`pcb/pipeline.py:114-151`); for 2 layers at 1.6 mm that is a 1.51 mm dielectric. Only `stackup_source: "inferred"` is emitted (`:193-195`).
- **Example:** a copy of bluepylons Keyboard-connector-breakout gives "3H rule requires ≥0.6mm … H=0.20mm"; 1.51 mm would give ≥4.5 mm.
- **Reach (corpus EMC outputs, October / November runs):** 1,520 files (2 layers, no stackup) carry 7,179 XT-001 records at H = 0.20. Boards that save the default stackup read H = 1.51 (6,089 records).
- **Effect:** for XT-001 only the text changes; BE-001 and the RP-001 radius would change results.
- **Roadmap, not this KH:** RP-001 / GP-001 on slow nets. Both skip only power and ground (`emc_rules.py:4276`, `pcb/routing.py:435-440`), and `skills/emc/references/pcb-emc-rules.md:8-10` documents GP-001 "for any signal net". Speed-name misgrading is KH-885 / KH-959.

### KH-753: PM-002 edge-mount exemption keywords miss common mid-mount / edge-launch parts

**Severity:** MEDIUM
**Placement:** v3.0.4, wave 12f
**File:** `pcb/assembly.py` (`_EDGE_MOUNT_LIBRARY_KEYWORDS`, PM-002)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (class P9, ruling R52); filed by the harness

**Symptom:** the exemption misses TYPE-C-31-M-13C, PJ-398A, Molex 47272, Switchcraft 35RAPC, GSG-SMA, RJ45 and battery holders: ≈30 overhang errors on 18/300 sample boards. operacake PB0-PB4 edge-launch parts without a courtyard report error 0.0.

**Fix direction / budget:** widen `_EDGE_MOUNT_LIBRARY_KEYWORDS` / values; budget PM-002 disappearances on those parts.

**2026-12-18 addendum (GitHub #78.2, `kh-filings-triage.md` C; target v3.0.4):** the geometric fix replaces the keyword list. The tip reader over the v3.0.2 error-grade overhangs (`G/runs/i78/item2/all.tsv`, 14,818 judged): a Fab graphic past the outline 6,433 / 3,159 boards; only the courtyard 5,565 / 2,591; pads inside and no Fab graphics 2,084 / 1,102; a pad 723 / 325. In the courtyard-only group, body or pad copper is under 0.5 mm from the edge on 4,449 and at least 1.0 mm inside on 366 / 229 boards (the reporter's class; `reporter-class.tsv`). Ruling 2026-12-18 for the survey: when pads and Fab are inside, grade on min(body, pad copper) distance with the existing thresholds and name the courtyard overhang in the text; silk does not decide; pads only when there is no Fab. KiCad has no courtyard-to-edge check, so there is no oracle. `Connector_Phoenix_MC:...Horizontal` (KiCad's own pluggable family) is an error today while `TerminalBlock_Phoenix:...MSTBA...` is info by keyword. The text for a footprint with no courtyard is KH-1536 (`pm002-no-courtyard-anchor-text`).

**Ruling 2026-12-22 (v3.0.4):** (R5) by-design overhangs stay info; geometry decides which parts count as edge-mount.

### KH-756: IO-001 and the test plan compare schematic and PCB net names without the net-identity map

**Severity:** LOW
**Placement:** v3.0.4, wave 12i
**File:** `emc/scripts/emc_rules.py` (IO-001, test plan)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** schematic and PCB net names are compared literally, without the net-identity map; the effect is missed clears only.

**Fix direction / budget:** compare through the net-identity map; budget IO-001 clears.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 4eef6daf):** fixed: IO-001's schematic-protection test now adds the connector's schematic `pin_nets` to its board net names (`emc_rules.py:993-997`), so a protection device named by the schematic net clears it. Still open: The test plan's protocol lookup still compares the board's connector net names literally against the schematic `differential_pairs` names (`emc_rules.py:4424-4439`, `_connector_net_names(conn)`); KH-756 addendum, stays open (handoff ruling M1 concern 2). The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

### KH-757: a TVS on an unclassified VBUS rail clears IO-001

**Severity:** LOW (reach 0)
**Placement:** v3.0.4, wave 12j
**File:** `emc/scripts/emc_rules.py` (IO-001)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** a TVS on a VBUS rail that is not classified clears IO-001. Reach 0 in the sample.

**Fix direction / budget:** see Symptom; no corpus budget expected.

### KH-759: PDN residue — plane area is the smaller of the two fills, and both sweep grids under-read narrow anti-resonance peaks

**Severity:** LOW (missed direction)
**Placement:** v3.0.4, wave 12g
**File:** `emc/scripts/emc_rules.py` (PD-001 PDN sweep), `schematic/system_analyses.py` (`analyze_pdn_impedance`)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (class P14a); filed by the harness

**Symptom:** the plane area is the smaller of the two fills (an overlap bound; shapes are not intersected): m222 1V8 has bounding-box overlap 0 and still gets 0.5 pF. Both sweep grids under-read narrow anti-resonance peaks: a 2.431 Ω peak reads 1.96 Ω on the EMC grid and 0.52 Ω on the schematic grid, below its 1 Ω observation threshold.

**Fix direction / budget:** intersect the fill shapes; refine each grid maximum. Budget PD-001 / `pdn_impedance` additions.

### KH-761: EF input filter counts caps upstream of a rail tap

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**File:** `emc/scripts/emc_rules.py` (EF-001 / EF-002)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (Task 115 M2); filed by the harness

**Symptom:** capacitors upstream of a rail tap count toward the input filter (rail-tap direction).

**Fix direction / budget:** count only caps on the converter side of the tap; budget EF-001 / EF-002.

### KH-763: a legacy board with a `.kicad_pro` reports project rules it does not use

**Severity:** LOW
**File:** `pcb/dfm.py` (design-rule compliance), `project_settings` output
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** the minima ignore the project (correct), but `rules_source`, `net_class_*` and `project_settings.design_rules` still come from it.

**Fix direction / budget:** report the rules actually used; budget those fields on legacy boards with a project file.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by d3383359):** fixed: On a KiCad 5 board with a `.kicad_pro` (`pcb/pipeline.py:400-403`, `:417-418`), `project_settings` omits the project's `net_classes` and `design_rules`, `design_rule_compliance` omits `rules_source` (`pcb/dfm.py:1185`), and `net_class_summary` goes with the classes. Still open: Top-level `net_classes` still takes the project's classes on a KiCad 5 board (`pcb/pipeline.py:394-395`, set before the legacy test). Scheduled for 3.1 with KH-new-netclass-keys (ruling D P4). The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

### KH-765: custom-rule / annulus edge cases

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `pcb/dfm.py` (custom rules, annulus), `pcb/reader.py` (`_chamfer_ratio`)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** the annulus duplicate-number guard counts all same-number pads (SMD, non-overlapping); `_chamfer_ratio` is read without chamfer corners; `conditional_rules_skipped` lists names when the file is dropped. Unverified against kicad-cli: `6 mil` with a space; whether an unknown rule layer drops the whole file in KiCad; via padstacks (KiCad 9+) judged on F.Cu only.

**Fix direction / budget:** per item; verify the three open points against kicad-cli first.

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** the "6 mil" item is not a bug: kicad-cli 10.0.8 loads it.

### KH-766: KiCad flags F and B malformed courtyards separately and still tests the good side; we drop both

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `pcb/reader.py` (`courtyard_poly`), `pcb/assembly.py` (PM-001)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** a malformed courtyard on one side drops both sides; KiCad reports each side separately and still tests the good side.

**Fix direction / budget:** keep the good side; budget PM-001 / `diagnostics` on boards with one malformed side.

### KH-768: inferred-stackup edge cases

**Severity:** LOW
**Placement:** v3.0.4, wave 12g
**File:** `pcb/pipeline.py` (stackup inference)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** a board with no `(setup)` infers 1.6 mm, though KiCad builds the default from the general thickness (`board.cpp:3279-3287`; fixtures only); a B.Cu-only board gets no dielectric (its impedance may vanish), an F.Cu-only board a dangling one; loss tangent is not read. The sublayer εr docstring must not claim KiCad: the thickness-weighted εr is ruling 20's choice (KiCad writes sublayers separately and uses sublayer 0).

**Fix direction / budget:** per item; fix the docstring.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 7c3dc7ff):** fixed: `pcb/pipeline.py:129-134`: a single copper layer gets one dielectric on its inner side (B.Cu-only board now has one). The no-(setup) thickness item was already fixed by KH-851 (`pcb/reader.py:128-133` reads `(general (thickness))`). The docstring half needs no change: `_merged_sublayers` (`pcb/reader.py:104-107`) does not claim KiCad. Still open: The loss-tangent item is not addressed and no survey or handoff names it. KiCad's default stack sets loss tangent 0.02 on each dielectric (board_stackup.cpp:72); the inferred stack (`pcb/pipeline.py:129-143`) carries none, and a sublayered dielectric keeps the last sublayer's loss tangent (`pcb/reader.py:154-163`). No analyzer reads `loss_tangent`, so there is no output symptom; close by ruling or keep open. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

### KH-770: an adjacent layer carrying only a small ground/power patch becomes that layer's return-path reference board-wide

**Severity:** LOW (declared residue, class P12d)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `pcb/routing.py` (`analyze_return_path_continuity`)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff; filed by the harness

**Symptom:** 54 `return_path_continuity` entries on 2 boards take a small adjacent patch as the reference board-wide (pre-existing pick; 4 newly exposed now that tracks no longer cover).

**Fix direction / budget:** a bounded variant (reference only at ≥ 25 % of the largest such layer's area) was measured in the Task 112 review; budget `return_path_continuity` / GP-001 / RP-002.

### KH-771: KH-750 residue in `design_analysis.net_classification` — keyword matching still sees sheet-path and UUID tokens

**Severity:** LOW (no product reader)
**File:** `schematic/net_analysis.py` (`_classify_nets`)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (KH-750 residue); filed by the harness

**Symptom:** sheet-path and UUID tokens still match keywords (`central_railcom` → `CE` → chip_select; `_XRXW` ×2 data → chip_select). Real classes lost: `DOUTXBee` ×15 data → signal; `~{UCSE0..3}`, `~{LCSE0..3}`, `~{EXPUCSE*}`, `~{EXPLCSE*}` chip_select → signal (48 nets; a `CSE` keyword would also hit `CSENSE`). Older residue kept (R62): `SHUTDOWN` → debug, `Points` / `INTENSE` → interrupt.

**Fix direction / budget:** classify on `net_leaf`; budget `design_analysis.net_classification` (class P16 shape).

**Addendum 2026-11-07 (v3.0.2 Wave 11b-1, candidate `f53d107e`, partly fixed by ee7446b1):** fixed: net classification reads the net's leaf name (`net_analysis.py:414`), so sheet-path and UUID tokens no longer classify a net. Still open: classes lost to whole-token matching remain (`DOUTXBee`, `~{UCSE*}` / `~{LCSE*}` read signal, `_keyword_hit` `:233-249`); legacy `/` labels are newly exposed (filed separately). The fixed half is gated in the Wave 11b-1 gate (results/v302_w11b1_gate*).

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** `CSENSE` also classifies as `chip_select`.

**2026-11-24 addendum (Wave 12d, `59d74b25`, stays open):** stays open (3.1 seed, ruling E2-4). Fixed: `CSENSE`, `Csens`, `CSENS1` → analog; `SPI_CS`, `~{CSE}`, `CSE0`, `NRF_CSN` stay chip_select. Open: `DOUTXBee` ×15 → signal and `~{UCSE*}` / `~{LCSE*}` / `~{EXPUCSE*}` / `~{EXPLCSE*}` (48 nets) → signal
  Handoff note (`kh-filings-wave12d.md` C): (stays open): `DOUT` as a data keyword re-classes 2,818 values; a `…CSE` rule is 48 nets of one repo plus 8 false (survey E2, ruling E2-4): 3.1 seed. Note (rev-t2 Minor 2): `CSENS` hits inside any token (`SYNCSENSE`), as VSENSE / ISENSE already do (`_keyword_hit`); reach 0.
  Harness check (`a9d11680`): Gate std net_classification, base -> tip: CSENS-named nets 21 nets / 16 u move to analog (16 chip_select->analog: Bergi84 Csens x2, FEASTorg CSENS1/2 x4, Miceuz / cansat-ptl x2 / hackclub / o-gs x5 / webbbn CSENSE; 5 signal->analog inside a token: ECsens x2, ACsense, VDCsens x2, all sense nets), matching '21 / 16 u'. Code probe (_keyword_class) at tip: CSENSE/Csens/CSENS1 analog; SPI_CS, ~{CSE}, CSE0, NRF_CSN chip_select (as at base). Remainder at tip: DOUTXBee 15 nets / 15 u signal (base signal); ~{UCSE*} / ~{LCSE*} / ~{EXPUCSE*} / ~{EXPLCSE*} 48 nets / 4 u, all aslak3/MAXI030, signal at base and tip. SYNCSENSE reads analog at tip (signal at base): the rev-t2 Minor 2 note holds, no corpus SYNCSENSE net.

### KH-772: SK-001 sees only board `gr_text` and tests the pad unrotated

**Severity:** LOW-MEDIUM (plan; held by ruling 64)
**Placement:** v3.0.4, wave 12f (rotation half); v3.0.5 (text half)
**File:** `pcb/assembly.py` (SK-001)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (plan "Part B — Deferred / filed"); filed by the harness

**Symptom:** KiCad's `silk_over_copper` checks footprint fields/text against mask openings (`drc_test_provider.cpp:285-327`, `pad.cpp:1245`). A prototype with footprint silk text + rotated pads gave +224 findings, 89 uncorroborated (mostly mask-covered touch pads).

**Fix direction / budget:** add the mask-opening test first; share the rotated pad outline helper with TV-001. Budget SK-001 appearances ~5-15 % of boards.

**2026-12-13 addendum (Wave 12h, `kh-filings-wave12h.md` C):** (open): LimesKey parsnip-node `parsnip.kicad_pcb` SK-001 "Silkscreen overlaps pad on J1 (B.SilkS)" / "J15" (2 warnings, false: the text anchor tested against the unrotated pad box; same records on the `(at)`-form board at base). Declared known-false (T1-M1).
  Harness check (`a7ede805`): Tip parsnip.kicad_pcb SK-001 = F5 (F.SilkS), J1 (B.SilkS), J15 (B.SilkS); base 0 (footprints at the origin); SK-001 code (assembly.py:1158) unchanged in the range. J1: text 'SPI0' at (144.94, 147.75) vs pad 6 at (144.938, 146.315), 1.02 x 3.0 at 270 deg: inside the unrotated box, outside the rotated one (|dy| 1.435 > 0.51). J15: 'LED' at (98.95, 123.18) vs pad MP (98.15, 124.85), 1.8 x 3.9 at 90 deg: outside rotated. Both false as stated. The third record F5 (pad 2 at 180 deg, text '10A Hold\n20A Trip' anchor inside the pad) is true by the rule and rightly not listed. Not re-run on an (at)-form copy.

### KH-773: `.kicad_dru` `courtyard_clearance` constraints are not applied to PM-001

**Severity:** LOW (plan)
**Placement:** v3.0.4, wave 12f
**File:** `pcb/assembly.py` (PM-001)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (plan "Part B — Deferred / filed"); filed by the harness

**Symptom:** KiCad applies them (`drc_test_provider_courtyard_clearance.cpp:223-228`); we do not. 23 corpus files, mostly conditional.

**Fix direction / budget:** apply unconditional `courtyard_clearance` constraints; budget PM-001 on the 23 files.

### KH-774: add `net_tie_pad_groups` (list) beside the string field

**Severity:** LOW (plan, A7-F5; schema change)
**File:** `pcb/reader.py` (`net_tie_pad_groups`)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (plan "Part B — Deferred / filed"); filed by the harness

**Symptom:** only the string field is emitted (ruling 21).

**Fix direction / budget:** add the list field in the next schema-changing release.

### KH-775: EMC `enrich_power_tree_with_pcb` reads `net_name` where the producer writes `net`, so PD-003 never fires

**Severity:** LOW-MEDIUM (plan)
**Placement:** v3.0.4, wave 12g
**File:** `emc/scripts/emc_rules.py` (`enrich_power_tree_with_pcb`, PD-002 / PD-003, BE-003)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (plan "Part B — Deferred / filed"); filed by the harness

**Symptom:** PD-003 is dead. Fixing the key alone sums every segment of the rail net in series (m068 `+3V3` 368 mm) and fires at 200-800 MHz without an in-band filter. BE-003 stays on its current input until the via-density ruling (m187 PCIe/USB3 at a 5 GHz knee: λ/20 stitching unachievable). The PD-002 "within target" branch is unreachable and not emitted (ruling 64).

**Fix direction / budget:** a regulator-pad-to-IC-pad path model and a band limit before the key fix; delete the PD-002 branch or make it reachable with a ruling. Budget PD-003 appearances.

### KH-776: design-rule compliance never checks the board-setup minimum annular width

**Severity:** LOW-MEDIUM (plan)
**Placement:** v3.0.4, wave 12f
**File:** `pcb/dfm.py` (design-rule compliance)
**Discovered:** 2026-10-29, product 3.0.x Wave 4 Part B handoff (plan "Part B — Deferred / filed"); filed by the harness

**Symptom:** KiCad's DRC applies `m_ViasMinAnnularWidth` (default 0.1 mm) and reports `annular_width` violations on 24/299 sampled boards that we do not (compliance vs KiCad annular 1/0/24 YY/Yn/nY, unchanged by Part B).

**Fix direction / budget:** check the board-setup annular width; budget `design_rule_compliance` violations.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** KiCad's annular default is 0.1 mm (kicad-cli verified), not the 0.5 in `board_design_settings.cpp`, which would flag 4,563 units; it applies to PTH pads too. Up to 481 units on vias alone.

### KH-794: `inputs.source_files` records paths as given, and consumers resolve relative paths against their own cwd

**Severity:** LOW
**File:** analyzer envelopes (`inputs.source_files`); consumers EMC `_schematic_project_dir`, `schematic/audits.py:282` (`project_dir or "."`), the datasheet verifier's API fallback
**Discovered:** 2026-10-31, product 3.0.x Wave 5 handoff follow-up 4; not verified harness-side

**Symptom:** a JSON produced from one cwd and read from another resolves a relative source path against the reader's cwd, so project-relative lookups (extractions, project files) silently miss or hit another project.

**Fix direction / budget:** record absolute paths (an envelope change: every unit's `inputs.source_files` moves; corpus budget on all analyzer types), or record the project root once and resolve against it.

### KH-795: a trace crossing a split between two power planes is not reported — the return-path check never compares the reference net (GitHub #60.2 / #60.3)

**Severity:** MEDIUM (a missed reference-plane change under a high-speed trace is a false negative on a core EMC check; the fix is output-changing)
**File:** at `7131f26`: `skills/kicad/scripts/pcb/routing.py:425-429` (one `ref_idxs` set for every ground / power zone), `:441` (`SAMPLE_INTERVAL`, 2.113 mm on the reporter's board), `:497` and `pcb/geometry.py:631-651` (`has_coverage_near`, radius 0.5 mm); `cross_analysis.py:943-1000` (PS-002 sees one net's islands only)
**Discovered:** 2026-10-30, GitHub #60 items 2-3 (PGIRang, filed against v2.3.2; verified at v2.3.2 and `7131f26`, product `.superpowers/sdd/2026-10-29-v3.0.x-wave5/github/gh-60-62-findings.md`); filed from the product 3.0.x Wave 5 handoff follow-up 5

**Symptom:** a trace over a 1 mm split between `+3V3` and `+5V` planes is not a discontinuity. The 0.5 mm coverage radius finds copper at every sample across the 1 mm void (`--return-path-radius-mm 0.1` still misses), and the check asks only "is any ground/power copper present", never which net. kicad-cli DRC reports 0 violations (KiCad has no plane-split rule). Side note: a trace end over J4's own THT pad clearance on In2 — the antipad credit covers vias, not THT pads.

**Fix direction / budget:** record the reference net per sample and report per-net reference changes (GP-001 on clock / high-speed nets), or intersect the trace exactly with the fill polygons. Output-changing (full-chain `return_path_continuity` and GP-001): survey and budget first.

**Addendum 2026-11-03 (3.0.x Wave 8b, product `87bf8b1` `1d83bf7` `6f143cb` `2483758` `a9190b7` `0efc012`, unreleased):** the reference-net-change half is fixed. `--full` PCB output carries `reference_plane_changes` (`{net, layer, reference_layer, net_a, net_b, x, y, sample_points}`, `net_a`/`net_b` unordered) beside `return_path_continuity`; a plane net counts only where it holds over about 2 mm of trace across segment ends; EMC GP-001 (severity error) reports a high-speed / clock net (leaf name) whose reference plane changes between two plane nets unless a capacitor joining them sits within 5 mm of the bounding samples. Harness gate (full-chain, 260 repos): key on 1,985 pcb units / 223 repos, non-empty on 94; 23 split findings on 15 EMC units / 8 repos (handoff E ~70 boards / ~140); `return_path_continuity`, RP-002 and the existing GP-001 unchanged. New `tests/test_kh795_split_plane.py` (split + bridged fixtures). Still open: the void half (exact trace-against-fill test instead of the sample radius), post-3.0. Residues filed as KH-885..891.

### KH-799: a multi-condition SpecValue is read from its first entry

**Severity:** LOW
**Placement:** v3.0.5, with KH-1609
**File:** datasheet SpecValue readers (`skills/datasheets/datasheet_types/`; the handoff names no line)
**Discovered:** 2026-10-31, product 3.0.x Wave 5 handoff follow-up 10 (ruling W5-9, deferred); not verified harness-side

**Symptom:** when a spec lists values per condition (temperature, supply, load), consumers take the first condition's value whether or not it matches the design.

**Fix direction / budget:** choose the entry by condition, or take the worst case; waits on the W5-9 ruling. Corpus-neutral (no corpus extraction caches).

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** ecb59dbc fixes `datasheet_verify` (`datasheet_verify.py:66-100` picks the 25 °C DC entry, else the lowest: [125 °C: 4.0, 25 °C: 5.0] 4.0 -> 5.0; [pulse: 7, no condition: 6] 7 -> 6). **Still open:** the lookup detectors still read the first entry through `best()` (`lookup_detectors.py:137`, `:144`, and TJ / EX); the product's survey D says the helper covers only `datasheet_verify`.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** AM-001, OV-001, TJ-001 and EX-001 pick by condition (084b830d). Open: Vref, crystal CL, the pull-up range, LED Vf and LED If still read the first entry (seven `best()` calls counted at the tip; theta-JA and the inductor range keep it by ruling).

### KH-801: back-mounted THT parts are read as front from the Gerber X2 attributes

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_gerbers.py` (component side from `%TO.C` / `%TO.P`, `c3be297` single-sided rule)
**Discovered:** 2026-10-31, product 3.0.x Wave 5 handoff follow-up 12 (KH-785 remainder); not verified harness-side

**Symptom:** KiCad writes `%TO.C` for THT pads on both masks, so F.Mask names back-mounted THT parts and the front wins: `back_side` is low on 11 of 39 kicad-cli boards (the same at the base).

**Fix direction / budget:** side from the silkscreen / courtyard / component-layer attributes, or from copper only for SMD; budget `component_analysis.front_side` / `back_side` on gerber units.

### KH-802: GR-002 outline choice — a larger stale outline can swallow real outside copper, and board dimensions take the first Edge.Cuts file

**Severity:** LOW
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_gerbers.py` (GR-002 outline union from `0c6a506`; `compute_board_dimensions`; extents walker)
**Discovered:** 2026-10-31, product 3.0.x Wave 5 handoff follow-up 13 (KH-484 remainder); not verified harness-side

**Symptom:** all Edge.Cuts files are merged (this fixed a stale-outline false fire), but a larger stale outline can hide real copper outside the board. `compute_board_dimensions` still takes the first Edge.Cuts file; G70 legacy files without `%MO` stay in inches; the extents walker lacks `%FST` / incremental-coordinate support.

**Fix direction / budget:** prefer the job-listed Profile, then an Edge.Cuts file whose X2 `CreationDate` matches the set, then the union; read G70 as inches → mm; `%FST` and incremental modes in the walker. Budget GR-002 and `board_dimensions` on gerber units.

### KH-808: the ruling W5-3 family match accepts a digit continuation (`LM358` → `LM3580`), and strict identity drops correct base-part datasheets

**Severity:** LOW
**Placement:** v3.0.5
**File:** `skills/datasheets/distributor_core/` identity / family match (`c64acde`, `4b5f2d6`; KH-605)
**Discovered:** 2026-10-31, product 3.0.x Wave 5 handoff follow-up 19; not verified harness-side

**Symptom:** a family match for a Value-named part accepts a hit whose next character is a digit, so `LM358` can take `LM3580`'s datasheet. The W5-3 user cost: strict mode drops correct base-part datasheets when the MPN property names a base part (TPS61023 → TPS61023DRLR is now `not_found`).

**Fix direction / budget:** require a non-digit boundary after the family stem; accept an ordering-code extension of a base part named in the MPN property. Distributor-offline re-freeze if the fixture BOM carries such parts (the `sync-identity` runs).

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d` and `f254cb23`):** 166125df made `same_part('LM358','LM3580', allow_family=True)` False. The Value-name half's boundary rule also refused voltage-coded orderables the baseline accepted (TLV755 -> TLV75533PDBVR …, KH-1193), so f254cb23 reverts 166125df: `distributor_core/verify.py` is byte-identical to `6b9767e1` again and `LM358` -> `LM3580` (allow_family) is True once more. **Still open, both halves:** the strict half (`same_part('TPS61023','TPS61023DRLR')` False) and the digit-continued family case (LM358 -> LM3580 taken as a family member), which a fix must separate from TLV755 -> TLV75533PDBVR.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** both named cases fixed (88cd36cf, a1624aba). Open, reproduced: two or more digits then a letter still match as a family (LM35 → LM3524DR, MAX32 → MAX3232ECUE+, DRV88 → DRV8825PWPR, INA1 → INA180A1IDBVR, ATMEGA32 → ATMEGA32U4-AU), and package codes outside the TI list are refused (LM358 → LM358DR).

### KH-814: the Action's `has-critical` / `findings-count` count only EMC and thermal errors — schematic and PCB `error` findings never gate, and the VD-* derating rows are read from a retired key

**Severity:** MEDIUM (Action gating, like KH-507; the shipped example `action/examples/simple.yml:79-84` gates "Fail on critical" on `has-critical`)
**File:** `action/format-report.py:559-583` (reads `sch["voltage_derating"]["issues"]`), `:641-664` (EMC and thermal summary rows, the only `critical` sources), `:671-672` (counts), `:960-964` (`findings_count`, `has_critical`)
**Discovered:** 2026-11-01, product 3.0.x Wave 6 docs surveys (ruling W6-2); filed by the harness at the Wave 6 gate

**Symptom:** the counts come from the report's own rows, not from the analyzers' `findings[]`. Schematic and PCB findings are never added as rows, so a schematic with two `error` findings gives `has_critical false`, `findings_count 0` (workflows survey, measured). The derating block reads `sch.get("voltage_derating", {})`, a top-level key the schematic output no longer has: `schematic/presentation.py:231-232` puts the VD-* findings into `findings[]`, so the loop at `:562-583` never runs and derating never sets `has-critical`. Schematic rows that do count: `protocol_compliance` issues (warning) and up to 3 `connectivity_issues.single_pin_nets` (warning). The docs now state this behaviour (`install-guidance.md:633`, `action.yml:61`; product `1cae2e9`). Verified harness-side at `c0a8a62`: code read; `voltage_derating` appears in no schematic result key (only `presentation.py:77,231-232`). Line correction: the handoff's `:558` is `sig = _group_findings(sch)`; the derating read is `:559`.

**Fix direction / budget:** decide with KH-507 (SPICE gating, ruling 3, after KH-442): count schematic / PCB `error` findings (possibly behind an input; SS-001 "Sourcing blocker" is an `error` on any board under 50 % MPN coverage, so a plain count would fail many CIs), and read derating from `findings[]` (`detector == "analyze_voltage_derating"`) or drop the dead block. Budget: Action outputs and PR comment text (text oracle `action-format-report` fixtures); no corpus profile runs the Action.

**Addendum 2026-11-02 (3.0.x Wave 8a, product `edfddbd` `8199c29` `5add137`, unreleased):** the derating half is fixed. The Action reads VD-* findings from `findings[]` (`detector == "analyze_voltage_derating"`, `action/format-report.py:144`, `:1203`): `error` → critical row, `warning` → warning row, `info` → none, in both the PR comment and the step summary; the full report lists them (`5add137`). Still open: other schematic / PCB `error` findings do not gate. 65 % of corpus schematics and 64 % of PCBs carry one (product survey), so that half needs an opt-in input, post-3.0. Harness gate: see status.md (Wave 8a).

### KH-816: TW-001's trace-width table `_IPC2152_1OZ_10C` has no cited source and matches neither printed standard

**Severity:** LOW (one advisory rule; the table is wider than IPC-2221 up to ~12 A and narrower above it)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/cross_analysis.py:112-115` (`_IPC2152_1OZ_10C`), `:124ff` (`_min_trace_width_for_current`, interpolation), `:881ff` (TW-001)
**Discovered:** 2026-11-01, product 3.0.x Wave 6 docs surveys (ruling W6-5); filed by the harness at the Wave 6 gate

**Symptom:** the table (0.5 A → 0.25 mm … 5 A → 3.5 mm, 10 A → 9.0 mm) is labelled IPC-2152 1 oz / 10 °C but reproduces neither IPC-2152 nor the IPC-2221 formula, and stops at 10 A / 9.0 mm, so above about 12 A its recommended width is narrower than IPC-2221's. `references/pcb-layout-analysis.md:164` now names the mismatch (product `b977a2e`, `93f43ea`; KH-637). Verified harness-side at `c0a8a62`: table at `:112-115` (the code twin of the doc line), no source comment.

**Fix direction / budget:** cite a source and recompute the table from it (or use the IPC-2221 formula the references already state), and extend it past 10 A. Budget: TW-001 recommended widths and fire set on boards with routed power nets (`--full` / cross-analysis lanes). The harness constants registry should carry the table as unverified until then.

### KH-823: the Action's diff mode re-runs only the schematic and PCB analyzers on the base, so EMC and SPICE changes are never compared

**Severity:** LOW (feature gap; the docs stopped promising the lanes in Wave 6)
**File:** `action/entrypoint.sh:308-321` (base re-runs: `analyze_schematic.py`, `analyze_pcb.py` only), `:324` (`for dtype in schematic pcb`)
**Discovered:** 2026-11-01, product 3.0.x Wave 6 docs surveys (schema survey P4, ruling W6-20; architecture audit A5-F4, the code side of KH-642 R1-F5); filed by the harness at the Wave 6 gate

**Symptom:** no `base/emc.json` or `base/spice.json` is produced, so `diff_analysis` never sees an EMC or SPICE pair. The other R1-F5 half (only the first diff reached the report) is already fixed: the loop collects every diff into `DIFF_JSONS` (`:329-331`). Verified harness-side at `c0a8a62` by reading `:285-340`. KH-642 said the code side was "filed separately"; no open entry carried it, so it is filed here. `github-action.md:43` now says EMC and SPICE are not re-run on the base (product `d762249`).

**Fix direction / budget:** run EMC (and optionally SPICE) on the base tree and add their diff lanes. Feature work, post-3.0: Action runtime and the Action contract tests; no corpus profile. Related: KH-493 (base extraction scope), KH-507.

### KH-858: the two PCB point-to-segment distance helpers are not merged — they are not bit-identical

**Severity:** LOW (architecture, deferred by ruling)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/geometry.py:81` vs `:576` (audit ar/R2-F4)
**Discovered:** 2026-11-01, product 3.0.x Wave 7 survey (slug KH-new-pcb-point-to-segment-dedup)

**Symptom:** the merge is fixture-neutral (`check_refactor quick` OK) but not floating-point identical: 80,477 of 200,000 random inputs differ, by up to 2.95e-10 relative (product measurement). Ruled not worth a corpus round for about −10 LOC.

**Fix direction / budget:** merge in a wave that runs a corpus gate over the families the helpers feed (board-edge / BV-001 / clearance), empty budget or a float-noise class measured with a both-direction walk.

### KH-874: bus labels are never net-name candidates, so a net reached only through a bus member takes a child-sheet name

**Severity:** LOW (net naming on bus-heavy hierarchical designs; the jotego s18 regression waived in Wave 8b)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/schematic/connectivity.py:758-759` (`if idx in bus_label_idx: continue`); bus member slots `("bus", sheet, cluster, member)` at `:885-889` carry no `point_info`, so the naming loop at `:1095-1135` never ranks them
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-800 follow-ups); verified harness-side at `0efc012` (code reading; the s18 numbers 331/279 → 281 are the product's measurement, not re-run)

**Symptom:** KiCad names a bus member net after the bus label's member (on the shallower sheet first). The analyzer drops bus labels from the label pass, so a net whose shallowest driver is a bus member is named by a deeper hierarchical label instead. The skip applies to bus labels on every sheet; the handoff's "root-level" is the case where it changes the winner.

**Fix direction / budget:** give each bus member slot a candidate entry (priority of the bus label's type, the bus label's sheet) so the depth/full-name tie-break sees it. Output-changing: net renames on bus designs (standard + full-chain); measure against `regression/netlist_oracle.py`. Post-3.0.

**Addendum 2026-11-15 (product v3.0.3 triage survey at `6b9767e1`):** mostly fixed by 20fb4d5e (Wave 11b-1, credited to KH-690); hierarchical labels remain.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** Placement: v3.0.5 or 3.1 (product, 12e plan).

### KH-876: VM-001 takes one voltage per multi-unit IC from the first powered pin, so multi-bank FPGAs swing with pin order

**Severity:** LOW (VM-001 on multi-bank FPGAs/MCUs; ±44-100 findings on three boards per the product survey)
**File:** `skills/kicad/scripts/validation_detectors.py:496-500` (`_ic_rail_voltage`: first positive power-pin voltage in `ctx.ref_pins` order)
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-800 follow-ups); verified harness-side at `0efc012` (code reading; counts from survey-sch §4: EI2030 Archer −49, Caster −44, aswinvenu BeagleV −100 when the unit order changed)

**Symptom:** a bank-split IC (1.35 V DRAM bank, 1.8 V config bank, 3.3 V I/O) gets one voltage, taken from whichever unit's power pin comes first. Every signal pin is judged against it, so VM-001 flags a different set of nets when the sheet or unit order changes. Wave 8b made the order stable; the result is still wrong.

**Fix direction / budget:** per-unit (or per-bank) supply voltage for the pins of that unit. Output-changing: VM-001 on multi-unit ICs; measure before budgeting. Post-3.0.

**Addendum 2026-11-13 (Wave 11c, verified at db551674; slug KH-new-vm001-core-rail-logic-level):** the same first-positive-pin rule (`validation_detectors.py:498-506`, `_ic_rail_voltage`) takes an MCU's core rail as its I/O level when the core rail carries a name voltage and the I/O rail does not. es-ude/elastic-ai.hardware v6 `main_env`: RP2040 U7 IOVDD on `VCC_MCU`, DVDD on `MCU_1V1`. VM-001 "PIO6/I2C1_SDA: 3.3V / 1.1V domain crossing" with the PAC1934s (11c moved it from 1.8 V; v5 `elasticnode_tiny` already read 1.1 V). Fix with KH-876: choose the I/O supply pin by name (IOVDD/VDDIO/VCCIO/VDD over DVDD/VCORE/VREG_VOUT) before pin order.

**2026-11-24 addendum (Wave 12d, `e1e88436`, stays open):** stays open, retag 3.1 (single-unit FPGA pin → bank map, plan "To 3.1"). Fixed: a unit carrying its own I/O supply pins (VCCIO3, VCCO_34) gets its own level; the I/O supply pin is chosen by name before pin order: es-ude elastic-ai v5 `tiny_elasticnode_tiny` 2 → 0, v6 `board_main_env` 2 → 0 (the 2026-11-13 addendum). VM-001 on the tracker's boards, all lane V tasks together: EI2030 Archer `mainboard_pcb` 56 → 5, Caster 6 → 0. Open: a single-unit FPGA symbol accepts any of its bank voltages (lost precision); Fara / Vedro RS0101 B side and annegautham LTC2326 analog IN+ texts name the wrong side's level (rev-t8 M-1, M-2)
  Handoff note (`kh-filings-wave12d.md` C): (retag 3.1): open for the single-unit FPGA pin → bank map; the Fara / Vedro RS0101 B side (`input`-typed VCCB) and annegautham LTC2326 analog `IN+` texts name the wrong side's level, false / true before and after (rev-t8 M-1, M-2).
  Harness check (`a9d11680`): Fixed part: es-ude/elastic-ai.hardware v5_tiny_elasticnode_tiny 2 -> 0, v6_board_main_env 2 -> 0; EI2030 Archer pcb_mainboard_pcb 56 -> 5, Caster pcb_caster 6 -> 0. Open part at tip: AndreyUdeneew Fara_4_warriors 'Pistol_Camera_Driver(crushed)' and _VedroController same file: 3 records each, RS0101YH6 GPIOB (bidirectional) vs LDD-700L PWM (input); base text '12.0V / 5.0V', tip '12.0V / 3.3V'. U8/U10 VCCB is typed input on +5V, VCCA power_in on +3V3: the base text named the B side's right level (5 V), the tip names VCCA's. annegautham IEEE_TechnicalProgram_2026 KiCAD_Example_PCB_2_ADC and _Mainboard OUTA/OUTB: LT1469 OUTA/B into LTC2326 IN+/IN- ; base '15.0V / 5.0V' (VDD on +5V), tip '15.0V / 3.3V' (OVDD on +3V3). So the wrong-side text is new at the tip (since e1e88436's I/O-supply pick), not 'before and after'; what holds before and after is the record verdict (RS0101 false, LTC2326 true). The RS0101 records also need KH-1080's no-output ruling: the LDD-700L symbol types no output, so its PWM input counts as a 12 V driver. Retag 3.1 for the single-unit FPGA pin -> bank map is consistent with the plan. **Correction to the product's remainder:** Open (3.1): a single-unit FPGA symbol accepts any of its bank voltages (lost precision). Text regression since e1e88436: an I/O pin read at a supply typed power_in when its own side's supply pin is typed input: Fara / Vedro 'Pistol_Camera_Driver(crushed)' RS0101 GPIOB now reads 3.3 V (VCCA) where VCCB is +5V, and annegautham LTC2326 IN+/IN- now read 3.3 V (OVDD) where the analog side is VDD +5V; at f88a78e7 both texts named 5.0 V. The record verdicts do not change (RS0101 false: the LDD-700L PWM input counts as a driver because the symbol types no output, KH-1080's ruling; LTC2326 true).

### KH-881: inner-layer trace impedance uses the microstrip formula with bulk εr; no stripline formula

**Severity:** LOW (`impedance_ohm` on inner layers; no finding reads the field)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/routing.py:716-763` (`_microstrip_impedance`, `outer=False` keeps `e_eff = er`); callers `:859-860`, `:894-895`
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-820); verified harness-side at `0efc012` (code reading)

**Symptom:** KH-820 fixed outer layers with Hammerstad εeff. A buried trace is stripline (two reference planes), so the microstrip expression with bulk εr is only a rough estimate there.

**Fix direction / budget:** IPC-2141 / Cohn symmetric or offset stripline using the two nearest plane heights from the stackup. Output-changing: full-chain `impedance_ohm` on inner layers (982 values in the product's 163-board sample). Post-3.0.

### KH-885: the EMC high-speed/clock net classifier matches substrings (`ADDR`, `lse`/`hse`/`osc`, enable lines) and misses common names (`D+`/`D-`, `TX0P`, `SDIO_D0`)

**Severity:** LOW (GP-001 split errors on slow nets, missed on fast ones; also sets GP-001 coverage severity)
**Placement:** v3.0.4, wave 12j
**File:** `skills/emc/scripts/emc_rules.py:158-181` (`_is_clock_net`, `_is_high_speed_net`: plain `in` on the lower-cased name); used at `:482`, `:560`, `:2560` and `:4111`
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-795); verified harness-side at `0efc012` (`_is_high_speed_net`: True for `ADDR0` (ddr), `PULSE`/`FALSE_TRIG` (lse), `HSENSE` (hse), `OSC_EN`, `USB_EN`, `ETH_EN`, `USBOTG_ID`, `Net-(U1-CLK)`; False for `D+`, `D-`, `TX0P`, `TX0N`, `SDIO_D0`, `SDIO_CMD`)

**Symptom:** one of the 8 split GP-001 errors in the product sample is `USBOTG_ID`, a slow net. Address buses, pulse/false-named nets and peripheral enables also match; USB data nets named `D+`/`D-`, differential pairs `TXnP/N` and SDIO data lines do not.

**Fix direction / budget:** token-based matching (split on `_`/`-`/`/`, whole tokens or known prefixes), excluding enable/ID/detect suffixes and `Net-(` pin-derived names, adding `D+`/`D-`, `*P`/`*N` pair suffixes and `SDIO_*`. Output-changing: GP-001 severity and split errors; measure before budgeting. Post-3.0.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** 2,654 findings classify as high-speed or clock only through the sheet path. Ruled (R17): the removals land; the D+ / D− / TXnP additions only with a measured budget, else v3.0.5.

### KH-886: a reference-plane change is missed when a short segment lies entirely over the gap

**Severity:** LOW (KH-795 split detection)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/routing.py:560-626` (`_plane_net_changes`: within-segment changes need two counted samples on one segment; junction changes need counted samples on segments sharing an end)
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-795); verified harness-side at `0efc012` (direct call: GND segment → 1 mm segment with no plane hit → +3V3 segment returns `[]`; the same GND and +3V3 segments joined directly return the pair)

**Symptom:** the segment over the gap has no counted samples, so neither neighbour shares an end with a counted sample of the other net, and the crossing is not reported. Segments under 0.1 mm are also skipped at `:494`.

**Fix direction / budget:** walk the net's segment graph and compare the last counted plane net before and the first after any run of unknown samples. Output-changing: `reference_plane_changes` entries and GP-001 split errors; measure. Post-3.0.

### KH-887: reference-plane sampling ignores arcs

**Severity:** LOW (boards with curved routing)
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/routing.py:427` (`segments = tracks.get("segments", [])`; no `tracks["arcs"]` loop in `analyze_return_path_continuity`)
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-795); verified harness-side at `0efc012` (code reading; every other routing pass in the file reads `tracks["arcs"]`, `:47,124,865,1057,1131,1280`)

**Symptom:** a crossing on an arc is not seen, and an arc between two segments breaks the end-key join, so a change across it is missed. The older `return_path_continuity` coverage has the same gap.

**Fix direction / budget:** sample arcs along their chord points (as `analyze_net_lengths` does) and give them end keys. Output-changing on `--full` boards with arcs (`reference_plane_changes`, `return_path_continuity`, GP-001); measure. Post-3.0.

### KH-888: at a junction where three plane nets meet, only one pair is reported

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/routing.py:622` (`a, b = sorted(by_net)[:2]`)
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-795); verified harness-side at `0efc012` (direct call: GND, +3V3 and +5V segments meeting at one end give only (+3V3, +5V))

**Symptom:** the alphabetically first two nets are kept; the pairs involving the third net (here GND) are dropped, which can also hide the pair a bridge capacitor does not cover.

**Fix direction / budget:** emit every pair at the junction (or every pair not already bridged). Output-changing: `reference_plane_changes` entries; measure. Post-3.0.

### KH-889: the 2 mm plane-hold rule sums branch lengths at a T-junction

**Severity:** LOW
**Placement:** v3.0.4, wave 12f-2 (stretch)
**File:** `skills/kicad/scripts/pcb/routing.py:595-602` (runs touching the same segment end and net are unioned, `held` sums their lengths)
**Discovered:** 2026-11-03, product 3.0.x Wave 8b (from KH-795); verified harness-side at `0efc012` (direct call: GND trunk plus two 1 mm +5V branches at one T reports a +5V/GND change; a single 1 mm +5V branch does not)

**Symptom:** the rule is meant to require about 2 mm of continuous trace over a plane net. At a T, two short stubs each under the limit add up and pass, so a pad-sized island under a stub fork counts as a plane change.

**Fix direction / budget:** measure the longest path through the unioned runs rather than the sum. Output-changing: fewer `reference_plane_changes` / GP-001 split errors; measure. Post-3.0.

### KH-896: lifecycle `sources_available` lists only sources that returned data — a configured source that fails reads the same as an unconfigured one, with no diagnostic

**Severity:** LOW (report trust: the reviewer cannot tell "element14 not set up" from "element14 down / key rejected")
**File:** `skills/kicad/scripts/lifecycle_engine.py:1079` (`5687ee1`; `lifecycle_audit.py:929` at `07b7fb1`) — built from `f["sources"]` of the findings; `query_lifecycle_element14` (:407) returns `None` both for a missing `ELEMENT14_API_KEY` and for any `URLError` / `OSError` / JSON error; `audit_component` keeps a per-part `attempted` list but the envelope does not carry it.
**Discovered:** 2026-11-03, SacMap rev2 soak run 10 (as KH-895); element14 key exported, no element14 data, no message; verified at `07b7fb1` and `5687ee1`

**Fix direction / budget:** add `sources_attempted` (configured) and `sources_failed` (configured, every call errored) to the envelope, and a `diagnostics` record or stderr line per failing source. Additive lifecycle envelope keys only. Post-3.0.

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present: SacMap `--only lcsc` with no network gives `sources_available` []. Trust / evidence / count half: KH-1113.

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** 89e410a1 adds one stderr line per source that never answered, with the reason ("…_API_KEY not set" / "every request failed"). **Still open:** the JSON envelope: `sources_available` (`lifecycle_engine.py:1280`) is still built from matched data and stays `[]`, and there is no `sources_attempted` / `sources_failed` / `diagnostics` record, so a saved `lifecycle.json` cannot tell "not configured" from "failed". Product ruling 2026-11-16 (user): partly fixed; the `sources_attempted` / failed envelope record is 3.1 (tracked on the product roadmap and 3.1 seed).

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 9, failed sources missing from the JSON). Still present: `sources_available` comes from matched data only (`skills/kicad/scripts/lifecycle_engine.py:1280`), and a source that never answered is reported only on stderr (`:1269-1271`). The sacmap-rev2 board is not on the harness box and was not re-run; the evidence comes from code reads and corpus copies.

### KH-900: `spice.json` `simulator` is the ngspice path with no version, beside `total_elapsed_s` — a reviewer read the elapsed time as the version

**Severity:** LOW (provenance: the simulator version is not recorded)
**File:** `skills/spice/scripts/simulate_subcircuits.py:398-400` (`5687ee1`; :385-387 at `07b7fb1`) — `report["simulator"] = find_ngspice()` (path), `report["ngspice"]` alias, no version field.
**Discovered:** 2026-11-03, SacMap rev2 soak run 10 (as KH-895); reviewer-agent claim, verified by code read at `07b7fb1` and `5687ee1`

**Fix direction / budget:** add `simulator_version` (from `ngspice --version` / the batch banner, once per run). Additive SPICE envelope key; spice-offline comparator must mask or allow it. Post-3.0.

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`): NOT fixed.** e1357434 sets `simulator` to the path of the backend that actually ran and refuses LTspice / Xyce (`simulate_subcircuits.py:428-430`); the product calls that the "path half". The filed item is that no simulator VERSION is recorded, and it remains whole: no `simulator_version` field from `ngspice --version` or the batch banner.

### KH-901: one run carries two unrelated ids — analysis folder `2026-11-03_0917` (local time) and provenance `run_id` `20261103T171710Z-581a02` (UTC) — and no output links them

**Severity:** LOW (cross-referencing a report to its envelopes; the two timestamps also differ by the UTC offset)
**File:** `skills/kicad/scripts/analysis_cache.py:226` `generate_run_folder_name` (local `%Y-%m-%d_%H%M`) vs `skills/kicad/scripts/run_id.py:44` `generate_run_id` (UTC `%Y%m%dT%H%M%SZ-<hex>`) at `5687ee1` (:287 / :40 at `07b7fb1`); the manifest does not record the `run_id`. The `5687ee1` docstrings name the distinction; outputs do not.
**Discovered:** 2026-11-03, SacMap rev2 soak run 10 (as KH-895); reviewer-agent claim, verified by code read at `07b7fb1` and `5687ee1`

**Fix direction / budget:** record the provenance `run_id` per run in the manifest (and the folder name in `capability_mode.json`), or derive one from the other. Additive manifest / envelope key. Post-3.0.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 10). Still present.
- The folder id is local time, `%Y-%m-%d_%H%M` (`skills/kicad/scripts/analysis_cache.py:450-461`), and is used as the manifest key (`:677-678`, `:773-779`).
- The provenance `run_id` is UTC (`run_id.py:28-51`, `capability_mode.py:181`).
- sacmap's pair `2026-12-19_2259` / `20261220T065935Z-48e3c2` is the same moment at UTC−8.
- The manifest does not record the `run_id`.

### KH-919: topology rails: a single cap/bias `power_out` pin makes a rail; net ties ignored; motor-driver break and bridge-name rule over-reach

**Severity:** LOW (rail set: DC-DET / DO-DET / rail-dependent detectors)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/schematic/net_analysis.py:324-382` (`topology_rail_nets`): `:356-364` (any `power_out` IC pin not excluded by name counts as a supply; a part classed `motor_driver` breaks the net; the bridge-name exemption depends on `_ic_function`), `:367-368` (`power_in` by supply name, so a VBUS / VBAT pin behind an RC counts), `:375-380` (only capacitor / resistor neighbours are read; net ties are not consulted), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9B/progress.md` Task 8 minors; `task-8-report.md` :213-221, :268-273; `task-8-rereview-1.md` :42, :51)

**Symptom:**
- a sensor or DSP with one `power_out` cap/bias pin makes that net a rail: LIS2MDL `C1` (set/reset cap; gains DC-DET and DO-DET "Decoupling on C1") and FV-1 `MID`.
- a rail reached only through a net tie is missed.
- `VBUS_DET` / `VBAT_SENSE` `power_in` pins behind an RC become rails (ruling P5; none in the sample).
- the bridge-name rule depends on the IC classifier: a regulator described as sensor/display first falls under it.
- the `motor_driver` break also disqualifies a real supply output on a motor-driver part, e.g. DRV83xx VREG feeding an MCU VDD.

**Fix direction / budget:** require two or more supply-input pins (or a power_management part) before a lone `power_out` makes a rail; read net-tie conductors (`conductor_of`); break on bridge-named outputs only, not on every `power_out` of a motor driver. Output-changing; measure on the Task 8 sample before budgeting.

### KH-924: `.kicad_dru` parse errors KiCad raises are not all modelled

**Severity:** LOW (custom rules applied where KiCad would refuse the file)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/kicad_core/project.py:662-688` (`_dru_parse_error`: checks the version statement, top-level forms, rule names, severity names and unitless lengths only), at `8c42799`. The variant half is in `skills/kicad/scripts/schematic/reader.py:897-913`.
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`D/surveys/survey-pcb.md` item 3 :91; `L9B/task-12-report.md`, `task-12-review.md` :10; `L9B/progress.md` Task 2 minor)

**Symptom:** an unknown constraint type, an unrecognised layer, an unparseable condition or an unresolved text variable makes KiCad refuse the whole file, but the analyzer still applies the rules. The review also flags two stricter-than-KiCad cases that are unverified: a UTF-8 BOM before `(version 1)` is refused ("Missing '('."), and the keyword match is case-sensitive (`(Version 1)`, `(severity Error)`). The handoff puts a second item on this slug that is not a DRU item: in the schematic reader the variant `_props` override folds case (`reader.py:904-905`), but the text-variable path `var_fields.get(name, text)` (`:913`) still needs the exact case.

**Fix direction / budget:** add the remaining parse checks behind kicad-cli DRC cases (corpus census showed 0 refused files among 586 `.kicad_dru`, so expect ~0 corpus delta); settle BOM / case against kicad-cli; make the variant text-variable lookup use the same rule as `_props`. Related: KH-764, KH-773, KH-945.

**Addendum 2026-11-05 (3.0.x Wave 10a handoff, candidate `e60d03b5`):** a nested condition is one of the unparseable conditions above: probe at `e60d03b5` `(rule a (condition (x)) (constraint clearance (min 0.2mm)))` loads with `custom_rules_error` unset and `condition` = the string `"['x']"`, while kicad-cli 10.0.8 refuses the file. Wave 10a added the nested severity / constraint type / layer refusals only. The opposite divergence, a nested bound kicad-cli applies, is KH-947.

**Addendum 2026-11-06 (v3.0.2 Wave 11a, candidate `5510006a`, partly fixed):**
- **Fixed:** product v3.0.x-dev cdb1d299 fix(pcb): refuse a .kicad_dru with an unknown constraint, item or layer, a malformed condition, or a repeated constraint; 724f368d unbalanced parentheses; 88e78f24 fix(schematic): a variant overrides a symbol field only by its exact name (v3.0.2 Wave 11a Task 9/10, unreleased; local and unpushed at the handoff).
- **Verification:** harness re-read at `5510006a`: `kicad_core/project.py:851-903` `_dru_parse_error` is checked by probe. These are refused:
  - an unknown constraint type
  - an unknown layer
  - a nested condition `(condition (x))` (the 10a addendum case)
  - a repeated constraint
  - a leading BOM and `(Version 1)` (kept refused, pinned against kicad-cli in the task-9 report)
- Variant half: `schematic/reader.py:904-907` now applies a variant field to `_props` only by exact name, the same rule as `var_fields.get(name)`.
- **Left open:** the duplicate-layer refusal and the `hole`/`mechanical_*` aliases (11b, declared; probe: `(layer outer) (layer inner)` loads with no error). Also still not refused:
  - a syntactically malformed condition string, e.g. `"A.Type == "`
  - an unresolved `${FOO}` text variable in a condition
  - The issue lists both as KiCad refusals. The declared scope does not name them, and I did not check them against kicad-cli.

---
Tally: 33 checked. 29 FIXED (KH-725/728/749/817 against the narrowed scope) and 4 PARTIAL (805, 872, 914, 924, all expected). 0 NOT-FIXED, 0 UNCLEAR.

**Addendum 2026-11-06 (Wave 11a handoff candidate, verified at `5510006a` against kicad-cli 10.0.8 `pcb drc` with a sentinel rule; KiCad drops a refused file silently):** over-refusal: `solder_paste_rel_margin (opt -0.1)` (and `(opt -10)`) loads in KiCad, but the reader says "Missing units." (`kicad_core/project.py:693-694` `_DRU_UNITLESS_CONSTRAINTS` lacks it, `:801-809`). Under-refusals (KiCad refuses, the reader accepts): `min_resolved_spokes` with any `(min/opt/max …)` bound (KiCad takes only the bare `(constraint min_resolved_spokes 2)`, and the reader keeps no value for that form), `track_angle (min 45deg)`, `clearance (min 0.1MM)`, a tab inside an expression (`0.1mm<TAB>+<TAB>0.1mm`, evaluated to 0.2). Correction to the handoff: comma decimals (`0,1mm`) LOAD in kicad-cli 10.0.8, so the reader agrees there.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by d3383359):** fixed: `kicad_core/project.py:908-911` refuses a second `(layer ...)` ("'layer' keyword already present."); `:835-836`, `:996` map `hole`, `mechanical_clearance`, `mechanical_hole_clearance` to their current names; `:1004` reads a comma between digits as the decimal point. Probe confirms all three. Still open: Still not as kicad-cli 10.0.8 (probe of `load_kicad_dru_checked` at 6138b126): a malformed condition string `"A.Type == "` loads with no error, and so does an unresolved `${FOO}` in a condition (`_dru_parse_error` `:886-892` checks only nesting and arity). The 11a addendum items are unchanged: `solder_paste_rel_margin (opt -0.1)` is refused "Missing units." (not in `_DRU_UNITLESS_CONSTRAINTS`, `:701-702`); `min_resolved_spokes (min 2)`, `track_angle (min 45deg)`, `clearance (min 0.1MM)` and a tab inside an expression all load (KiCad refuses them). None of these is in the D8 scope or scheduled. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d` with kicad-cli 10.0.8):** fixed (b6d84770, 86ef95da): (a) `"A.Type == "` -> "Could not parse expression."; (b) `${FOO}` in a condition -> "Unresolved text variable." (the PCB pipeline passes the text variables); (c) `solder_paste_rel_margin (opt -0.1)` loads; (d) `min_resolved_spokes (min 2)` -> "Unrecognized item."; (f) `0.1MM` -> "Syntax error"; (g) a tab in an expression refused. (e) `track_angle (min 45deg)` is refused by kicad-cli 10.0.8 but loads on purpose (`project.py:977-979`, test `test_track_angle_with_units_loads`): product ruling 2026-11-16 (user): KiCad 11 wins (3.0.3 reads early KiCad 11 constructs, ceiling KiCad 10), closed as by design. **Still open:** the chained-`.` condition (`A.Net.Name == 'A'`, refused by kicad-cli 10.0.8, loads here) → 12f. Related new rows: KH-1179 (unknown property / function names), KH-1180 (quoted `outer` / `inner`), KH-1181 (`${` / `@{` conditions, `(min "")`), KH-1191 (nested text variables).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** the headless refusal oracle is a sentinel rule (`track_width min 10mm`: 5 violations when the file loads, 0 when KiCad refuses it). 10.0.8 refuses `A.Net.Name` and `A.Pad_Typep`, and accepts lower-case `A.type`, `A.net`, `A.Netclass`, `A.Name`. The chained-dot reach is no longer 0: 1 of 878 rule files; KiCad refuses two corpus rule files we load.

### KH-925: shared `is_ground_name` holes: `0V_10V` interface nets read as ground, `AVSS` / `DVSS` / `ground` / `VGND1` not

**Severity:** MEDIUM (shared predicate, many consumers; false GP-005 on 2 boards)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/kicad_core/netnames.py:248-285` (`is_ground_name`): `:270` (`^\+?0+V(?!\d)([A-Z_][A-Z0-9_]*)?$` accepts `0V_10V`), exact set without `AVSS`/`DVSS`/`GROUND`; consumer `skills/kicad/scripts/pcb/routing.py:972-976` (PCB ground domains: `COM` only when the rail set names it, otherwise the shared rule or the leaf substring `GND`/`VSS`/`GROUND`), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9B/task-14-report.md` :20-22; `L9B/final-fix-report.md` :11, :35-37)

**Symptom:** probe at `8c42799`:
- `is_ground_name` True for `0V_10V`, `/Board_ZorionX/0V_10V/0V_10V`, `0V_32V` (0-10 V / 0-32 V interface nets; false GP-005 on 2 boards) and for bare `COM`;
- False for `AVSS`, `DVSS`, `ground`, `VGND1`, `REFGND_0.5V`, `Virtual_Ground`, `HEATER_GND_1`, `AGND_CODEC`. `VGND` alone is True, so the handoff's "VGND not taken" holds only for the numbered forms.

The PCB ground-domain rule (`routing.py`) recovers the GND/VSS-substring names and keeps virtual grounds (`VGND1..8`, `VGND_V+`, `REFGND_0.5V`, `Virtual_Ground`) and switched returns (`HEATER_GND_1`, `CONTROL_VALVE_GND_n`) as domains, as in v3.0.0. Battery-negative domains (`BAT-`, `BATT-`; switched from GND on fuzzface/ts9/tp4056) give a MEDIUM "ground domains" finding of low value (task-14-report :21).

**Fix direction / budget:** the zero-volt pattern should not take `0V_<n>V`; add `AVSS`/`DVSS`/`GROUND` and the `VSS*`/`*GND<n>` forms to the shared rule; decide whether virtual grounds and switched returns are domains. Output-changing across every `is_ground_name` consumer; needs its own gate. Same family as KH-938 / KH-939.

**Addendum 2026-11-06 (Wave 11a handoff candidate, verified at `5510006a`):** `is_ground_name` (`kicad_core/netnames.py:248-285`) returns False for `GROUND`, `EARTH`, `CHASSIS` and `PE` even when the name is a power rail (`GND_CHASSIS` / `CHASSIS_GND` return True). Consequences: EX-001 (`lookup_detectors.py:586-601`, via `ctx.is_ground`) does not credit a capacitor returning to them, and PR-DET's ground checks (`signal_detectors.py:1985-2044`, incl. the three-terminal ADJ test) see them as non-ground on every project, not only projects with extraction caches as the handoff said.

**Addendum 2026-11-07 (Wave 11b-1 handoff candidate, verified at `f53d107e`, probe):** `Earth` and `Earth_Protective` (KiCad `power:Earth` / `power:Earth_Protective` symbols) are not ground but are power rails once a power symbol names them: `is_ground_name("Earth", {"Earth"})` False, `is_power_net_name("Earth", {"Earth"})` True (same for `Earth_Protective`, `EARTH`, `PE`). So `ctx.is_power_net` and `not ctx.is_ground` treat them as a supply (rail lists, DC-DET "decoupling on Earth", drain-to-supply tests). The handoff's flyback case (x_board, arduino++, brainmachine: a diode anode on Earth read as drain-to-supply flyback) no longer misfires at `f53d107e`: the TR-DET orientation check (`signal_detectors.py:3507-3514`) now needs the anode on the drain. The name gap remains for every other consumer.

**Addendum 2026-11-07 (Wave 11b-1 handoff candidate, verified at `f53d107e`, probe):** `is_ground_name` accepts `COM` (exact set, `kicad_core/netnames.py:275-277`) and any `GND*` / `*GND` name (`:290-291`), so `GND_LED`, `GND_BULB`, `LED_GND`, `GND_MOTOR` (designer-named switched returns) read as ground. New consumer in v3.0.2: CG-AUD now judges *pin names* on unnamed nets with it (`domain_detectors.py:5499-5510` `_ground_pin_on_wired_unnamed_net`). OLIMEX ESP32-EVB B/F/K2 and ESP32-GATEWAY D LAN1 count the Ethernet magnetics centre tap `COM` (75 Ω + cap) as a ground pin (4 units, a 5:1 advisory lost). FabianGmeiner BMW E30 J1 counts `GND_LED` / `GND_BULB` (warning → info). Wave 11c's A/B must include CG-AUD.

**Addendum 2026-11-07 (product v3.0.2 Wave 11b-1 handoff candidate, verified at `f53d107e`, code read + probe + corpus read):**
- **The hole:** `is_ground_name` (`kicad_core/netnames.py:259-295`, prefix/suffix test `:290`) accepts `GND*` / `*GND` and exact `PGND`, but not a ground prefix followed by a rail suffix.
- **Probe:** `PGND_3V3`, `AGND_5V` and `DGND_1V8` are not ground, and `parse_voltage_from_net_name` gives them 3.3 / 5.0 / 1.8 V.
- **Corpus:** on `bluerobotics/ping-dev-kit` `lumen2_3v3_buck` and `power-layouts_lumen2_3v3_buck`, the net `PGND_3V3` carries GNDREF power symbols and U5 `PGND`, yet `rail_voltages` gives it 3.3 V. C59 then gets VD-004 "over-designed across 3V3 and PGND_3V3 (25V on 2.3V)", where the rail-to-rail derating used the wrong difference.
- **Fix direction:** add `(A|D|P|S)GND_<suffix>` to the shared rule. Consider also treating a net that a ground power symbol names, or sits on, as ground. Related: KH-726 (PGND in the net_analysis ground set).

**Addendum 2026-11-13 (v3.0.2 Wave 11c handoff candidate, verified at `db551674`, partly fixed by c9fb4dbf, 49ce08f3, 2d4c5efd, 4a5f05cb, db551674):**
- **Fixed:** `is_ground_name` (`kicad_core/netnames.py:322-367`): `0V_<n>V` is no longer ground (`:353`); `COM` is ground only when a power symbol names it (`:338-339`; the context's ground rail set adds `COM` nets a `power_symbol` part sits on, `kicad_types.py:67-73`); `AVSS`, `DVSS`, `GROUND` join the exact set (`:345`); a ground token inside a longer name is ground (`_GROUND_TOKEN`, `:305`, `:367`: `AGND_CODEC`, `HEATER_GND_1`, `PGND_3V3`, `AGND_5V`, `DGND_1V8`); virtual grounds are neither ground nor power (`:341`; `VGND`, `VGND1`, `Virtual_Ground`; ruling P-G2). PCB ground domains keep the substring rule minus virtual grounds (`pcb/routing.py:970-974`, P-G4). Corpus: bluerobotics/ping-dev-kit `lumen2_3v3_buck` (both copies) `rail_voltages` `PGND_3V3` 3.3 → 0 and the C59 VD-004 "2.3V across 3V3 and PGND_3V3" is gone; OLIMEX ESP32-EVB (12 revisions) and ESP32-GATEWAY (5) LAN1 CG-AUD "5:1 signal-to-ground ratio" info is back (centre-tap pin `COM` no longer a ground pin).
- **Closed by ruling (R4):** `GND_LED`, `GND_BULB`, `LED_GND`, `GND_MOTOR` stay ground (designer-named switched returns).
- **Still open (v3.0.3, ruling P-G5):** `EARTH`, `CHASSIS`, `PE`, `Earth`, `Earth_Protective` are still not ground, and still power once a power symbol names them (probe at db551674). `230V_PE` reads 230 V in `rail_voltages` (jherkenhoff/STM `Supply-Board.sch`). Battery-negative domains (`BAT-`, `BATT-`) are still ground domains (the symptom's low-value MEDIUM finding; not addressed).

**Addendum 2026-11-13 (v3.0.2 Wave 11c, candidate db551674; slug KH-new-earth-ground-family, ruling P-G5 → v3.0.3):** still open after 11c's ground-name work: `is_ground_name` (`kicad_core/netnames.py:322-367`) is False for `Earth`, `EARTH`, `Earth_Protective`, `CHASSIS`, `PE` (also with a power symbol). `is_power_net_name` is True for them once a symbol names them. 521 schematic units / 198 repos in the candidate snaps carry one (`Earth` 430). EMC's `is_emc_ground_name` takes `earth` but not `chassis` (`emc/scripts/emc_rules.py:127-128`). Needs its own survey (protective earth vs signal ground) before it joins the shared rule.

**Addendum 2026-11-13 (Wave 11c, verified at db551674; slug KH-new-ground-token-control-suffix):** control and sense signals read as ground. New in 11c through the token rule (`kicad_core/netnames.py:367`, `_GROUND_TOKEN` `:305`): `USB_GND_EN`, `GROUND_FAULT`, `AGND_SENSE` (False at 6138b126). Pre-existing: `/GNDDetect`, `GND_EN` (`:361` prefix rule) and `VSS_SW_EN` (`:364` `VSS*` prefix). Fix direction: drop a name whose last token is a control/sense word (`RAIL_SIGNAL_SUFFIXES`, `SENSE`, `DETECT`, `FAULT`) from every ground rule, as `is_power_net_name` already does for rails. 0 corpus findings per the product; budget expected empty.

**Addendum 2026-11-13 (Wave 11c, verified at db551674; slug KH-new-0v-return-names):** the `0V_<n>V` exclusion (`kicad_core/netnames.py:351-353`) that stops `0V_10V` / `0V_32V` reading as ground also drops `0V_24V` and `0V_5V` (True at 6138b126, False now). On PLC boards these name the return of a 24 V / 5 V supply. A name rule cannot tell them from 0-10 V signals. Fix direction: read `0V_<n>V` as ground when a power symbol names it or a supply's ground pin sits on it. 0 corpus per the product.

**Addendum 2026-11-13 (Wave 11c, verified at db551674; slug KH-new-virtual-ground-token-split):** the new virtual-ground exclusion splits names on `[_.\s]` only (`kicad_core/netnames.py:311`, used at `:319` / `:341`), so `HP-VGND` and `AUDIO{slash}VGND` (one token after unescaping) still read as ground through `endswith("GND")` (`:361`), while `HP_VGND` does not. Fix: split tokens on `-` and `/` too. 0 corpus per the product.

**Addendum 2026-11-13 (v3.0.2 Wave 11c gate, std lane, harness):** KH-726 (b2307f70) gives 0 V to every name `is_ground_name` accepts, so names that already read as ground now lose their name voltage in `rail_voltages` (98 keys on 28 names, e.g. `USB_GND` 5.0 → 0, `GND_12V_3` 12.0 → 0: correct). 40 keys on 13 names read as both power and ground (`12VGND`, `V2V_GND`, `24V_GND`, `5V_tvs_gnd`: domain grounds, correct). Two are wrong or doubtful: `+12V_F19_BKGND` (Hiawathaflow/Trabbi-schematic, 2 sheets) is a 12 V feed whose `BKGND` tail ("background") reads as ground at base and candidate alike, now 12.0 → 0 V; `GND_OR_5V` (5.0 → 0) names a jumper-selected net. Fix direction: a `+<voltage>` leading token should outrank a trailing `GND` substring that is not a ground token.

**2026-11-17 addendum (Wave 12b handoff, `kh-filings-wave12b.md` section C):** (is_ground_name holes): A leading-minus return (`-BATT`, `-SOLAR`) is not read as ground. Two P-channel catch-diode flyback credits are lost: kaminaris GigaESC Q3 and sclmoss MiniSolarMesh Q2 (E 4-5). `0VCC` reads as ground by the same `0V…` rule that takes `0V_10V` (jericholab Q2).

**2026-11-17 addendum (Wave 12b filing `regulator-gnd-on-signal-net`, folded in by the harness):** Symptom: Envious-Data EnvOpenTorch has regulators whose GND pins sit on `THERMISTOR_B`. Since `d2-regcaps-unnamed`, a cap to that net counts as an output cap. Reach: census only, 1 repo. Evidence: `E/task-15-report.md` Fix round 1 residue. Wave: later 3.0.3. Harness check: EnvOpenTorch MainBoard mcu.kicad_sch: the net THERMISTOR_B holds U4/U5 GND pins, caps and the power:GND symbols #PWR032-035; there is no net named GND on that sheet (global label THERMISTOR_B names the ground net, as KiCad's driver priority allows). is_ground is name-only (kicad_types.py:171).

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, earth):):**
- base count of "missing decoupling on Earth": 492 records / 173 units (survey D);
- 12c adds 19 on OLIMEX ESP32-PoE-ISO (Earth), plus the primary-return family (filed new);
- `GND_NRST` / `GND_ENABLE_N` still read ground: the control-tail word set was left as surveyed; corpus has only `GND_DET` 12, `GND-detect` 8 and `GND_EN` 4, all handled.
- Earth / CHASSIS / PE / Earth_Protective and `230V_PE` → 12j.
  Harness check (`ea5f7fd1`): Full product corpus count of DO-DET 'missing decoupling on ... Earth' records: base ca59d562 487 / 168 units (claim 492 / 173; my regex is stricter), tip ea5f7fd1 435 / 171 (net -52 overall). OLIMEX ESP32-PoE-ISO units 0 -> 19 at tip (matches '12c adds 19'). is_ground_name at tip: GND_NRST True, GND_ENABLE_N True (still ground, as stated); GND_DET, GND-detect, GND_EN False (handled, as stated); Earth, 230V_PE not ground and power with a symbol (-> 12j). No contradiction with KH-925's text.

**2026-11-19 addendum (Wave 12c, stays open):** Retag 12j (the Earth family: Earth / CHASSIS / PE / Earth_Protective as ground, `230V_PE` reading 230 V). Fixed in Wave 12c (`c4c5fd11`, `8f3e9445`, `b0b85c70`, `e47817d2`, `55d4f55c`): `-BATT` / `-VBAT` ground; `0VCC` / `0VDD` supplies; `GND_EN`, `GNDDETECT`, `VSS_SW_EN`, `+12V_F19_BKGND` not ground; tokens split on `-`; `0V_24V` ground when a power symbol names it; THERMISTOR_B ground by its GND symbol. Closed by ruling (RULINGS-12c §D): escaped-slash `AUDIO{slash}VGND`, BAT- / BATT- PCB domains; `AGND_SENSE` (G2-5).
  Harness check (`ea5f7fd1`): Probe base->cand is_ground_name: -BATT/-VBAT F->T (kaminaris GigaESC AP64200/LT8609A Q3 flyback D2 back); 0VCC/0VDD T->F (jericholab 0VCC rail 0 V removed); GND_EN, GNDDETECT, /GNDDetect, VSS_SW_EN, USB_GND_EN, GROUND_FAULT, +12V_F19_BKGND, HP-VGND T->F; 0V_24V/0V_5V ground only with a power symbol; EnvOpenTorch mcu THERMISTOR_B RS-001 + 2 DO-DET gone, rail 0. Unchanged: Earth/EARTH/CHASSIS/PE/Earth_Protective not ground, power with a symbol; 230V_PE 230 V; GND_NRST/GND_ENABLE_N ground; AUDIO{slash}VGND ground (G2-4); AGND_SENSE ground (G2-5); GND_OR_5V ground (5.0 -> 0); -SOLAR not ground. **Correction to the product's remainder:** Remainder should read: open -> 12j: Earth / EARTH / CHASSIS / PE / Earth_Protective as ground (and power once a symbol names them; EMC is_emc_ground_name lacks chassis), 230V_PE reads 230 V. Open, unassigned: GND_NRST / GND_ENABLE_N read ground; GND_OR_5V (11c gate addendum, machinekoder/bb-parallel-port-cape bbb-parallel-cape.sch, jumper-selected net) still reads ground / 0 V, not mentioned by the product. Closed by ruling: AUDIO{slash}VGND (G2-4), AGND_SENSE (G2-5, add to the list), BAT-/BATT- PCB domains. -SOLAR: the ruling's premise 'no corpus net' is wrong: sclmoss/MiniSolarMesh and aresta/MiniSolarMesh MiniSolarMesh.kicad_sch carry -SOLAR (3 power:GND2 symbols valued -SOLAR, D2 Schottky anode, Q3 S, 5 caps); Q2 AO3401 has_flyback_diode False both sides (the 12b addendum's lost credit). Either re-rule or keep -SOLAR open (2 units).

**2026-11-19 addendum (Wave 12c filing `fhgnd-ground-name`, `kh-filings-wave12c.md` B item 35, folded in by the harness as a duplicate):** Symptom: brainmachine `FHGND` is a signal (Arduino D6 → ULN2002A I5, global label) but reads ground by the `*GND` suffix rule (since before `ca59d562`). Candidate rule: a `*GND` name whose net carries only signal pins and no ground pin. Evidence: `X/task-10-report.md` concern 1.
  Harness check (`ea5f7fd1`): is_ground_name('FHGND') True at base and tip; brainmachine FHGND = D39 K, A1 D6 bidirectional, R58, U14 I5 input, global label. KH-925 is the open is_ground_name umbrella (stays open, 12j) and already has the 11c addendum 'control and sense signals read as ground' and the R4 ruling on *GND names. Addendum to KH-925: a *GND-suffixed signal (brainmachine FHGND: Arduino D6 -> ULN2002A I5) reads ground by the suffix rule; candidate rule: a *GND name whose net carries only signal pins and no ground pin.

**2026-12-11 addendum (Wave 12d-3 filing `earth-not-ground` (v3.0.4; also takes the ledger's `rs001-earth-net`), `kh-filings-wave12d-3.md` A item 8, folded in by the harness: this KH already covers it):**
An `Earth` power symbol is not read as a ground name: (a) KH-1370's "pull-up past a pull-down to ground" skip misses a pull-down to Earth: 20 DO-DET records / 4 u at the tip (Dubzy08 techmice and 3 more; the survey said 7 u, ledger L319 / L332); (b) RS-001 fires on plasma-TV `Earth` nets (false at base and tip; now heuristic, "named like a power rail"; L130).
  Harness check (`16113275`): (a) Corpus walk, DO-DET i2c_bus with pullup_rail 'Earth': base 20 / 4 u = tip 20 / 4 u (the KH-1370 fix did not move them). All 4 units are Dubzy08/techmice sheets: 'micromouse V0' 10, 'IR sensor' 4, 'TOF Sensor' 4, 'TOF Sensor 2' 2 (e.g. SCL3 pullup_resistor R26, pullup_rail Earth; on that sheet the N-FET sources sit on Earth, so Earth is the circuit ground). 'techmice and 3 more' means 3 more sheets of one repo. (b) RS-001 'Earth has no declared source' on 22 ReverseEngineeringProjects TV_PLASMA_42PQ30R units at base and tip. At the tip 2 move to the 'named like a power rail (its only power_in pins are bootstrap pins)' wording (x_board_z_sus_up_and_z_sus_dn, y_board_y_sus_dn_and_blocking). Duplicate root: open KH-925 (shared is_ground_name umbrella) already holds 'Earth / EARTH / CHASSIS / PE / Earth_Protective are not ground, and are power once a symbol names them -> 12j', and 12j is now v3.0.4. These are two consumer symptoms of that item. The target is consistent.
  Product 2026-12-11: stays folded. v3.0.4 throughout: KH-925's Earth family was tagged 12j, and 12j moved to v3.0.4 with the 2026-12-08 scope ruling.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** a design whose only ground is `Earth` gives false records: VM-001 error x3 (tmagik/ki5), RS-001 (cgbriggs99 17, tmagik 2, kedder 1), PP-001 (cgbriggs99 5, kedder 1). No board has all three.

### KH-926: PCB decoupling: supply pins typed `input` / `output` / `bidirectional` lose their caps (DC-002 false errors)

**Severity:** MEDIUM (false HIGH DC-002 / DC-001 movement)
**Placement:** v3.0.4, wave 12g
**File:** `skills/kicad/scripts/pcb/assembly.py:16-17` (`_SUPPLY_PIN_NAME`: VCC|VDD|VIN|AVDD|DVDD|PVDD|VDDA|VDDIO|VDDQ|VBAT[_n]|V+), `:74-92` (`_ic_signal_nets`: a pad typed in `IC_SIGNAL_PIN_TYPES` on a non-rail net, with no supply pin name, is a signal and its caps do not count); the schematic has a separate list, `skills/kicad/scripts/schematic/net_analysis.py:297-298` (`_SUPPLY_PIN_FULL_NAME`), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9B/task-15-report.md` :70-101, :115-152; `L9B/final-fix-report.md` :74; `D/combined-ab/REPORT.md` :67)

**Symptom:** ruling 14a refined (9b T15) drops a cap whose only shared net the IC's own pad marks as a signal. The residue is supply pins that their library types as signal pins, on nets with no rail name:
- regulator / load-switch / boost `IN` / `OUT` / `INPUT` / `OUTPUT` pins: board 195 U7 TPS7A49 (pin 8 `IN`, C34 at 4.4 mm) and U9 L4931 get a new DC-002 error, 2 of the 29 added DC-002 on R;
- `VDEC` / `VBIAS`, LCD bias `V0-V3`, `USB1.VBUS` (TPS2051 `OUT` bidirectional), ADC inputs named `VIN`.

The task-15 fix round added the pin-name rescue, so MCP9700 / HX7027 / AV9173 / TP5410 (`VDD` / `VIn` / `VCC` typed input) now keep their caps. Those four, listed in the handoff, no longer reproduce by code read. Probe of the regex at `8c42799`: `IN`, `OUT`, `VDEC`, `VBIAS`, `AVCC`, `VCCA`, `VCCIO`, `VDD_IO`, `VDDD`, `VBUS`, `PVIN` do not match `_SUPPLY_PIN_NAME`. The schematic `_SUPPLY_PIN_FULL_NAME` matches `AVCC`, `VCCA`, `VCCIO`, `VDDD`, `VBUS` and `PVIN`, so the two lists differ.

**Fix direction / budget:** one supply-pin-name rule shared by PCB and schematic, with `AVCC`, `VCCA`, `VCCIO`, `VDD_IO`, `VDDD`; treat `IN`/`OUT` pins of a part the schematic classes as a regulator or load switch as supply pins. Output-changing: DC-001 / DC-002 / `decoupling_placement`. With KH-894 / KH-877; KH-937 is the same family.

### KH-927: touch pads are still typed `test_point`; a real TP with "touch" in its value on a non-TestPoint footprint is dropped

**Severity:** LOW (component type / TE-001 count edge case)
**File:** `skills/kicad/scripts/kicad_core/classify.py:12-20` (`is_touch_pad`: a touch marker in the value is enough unless the footprint names a test point), `:101` (`"TP": "test_point"` by reference prefix); consumers `skills/kicad/scripts/pcb/assembly.py:928-936`, `skills/kicad/scripts/schematic/system_analyses.py:1902-1907`, at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9B/task-13-report.md`; `D/surveys/survey-pcb.md` ask 6)

**Symptom:** 9b T13 keeps touch pads out of TE-001 / `test_coverage`, but a `TP`-referenced touch pad is still classified `test_point` in `components[]`. The other half is the reverse case. A real test point on a non-TestPoint footprint (e.g. a pogo pad) whose value contains "touch" / "capacitive" is classed a touch pad and dropped. None in the corpus. The FD-001 rider stays on KH-436.

**Fix direction / budget:** type a touch electrode (`is_touch_pad`) as its own component type at classification. Read the value marker only with a non-test-point footprint *and* a touch-like footprint or library. Small; measure the `components[].type` movement.

### KH-930: hot loop: a far nearest input cap gives a thin loop under 25 mm², the shoelace nets self-crossing lobes, and the buck loop is used for boost parts

**Severity:** MEDIUM (SW-003 false negatives; loop area is the graded quantity)
**Placement:** v3.0.4, wave 12f-2
**File:** `skills/kicad/scripts/kicad_core/hotloop.py:50-57` (`polygon_area`: signed shoelace, `abs` at the end), `:60` (`polygon_loop_area` and the degenerate guard); `skills/kicad/scripts/pcb/assembly.py:795-870` (`_compute_switching_loop_areas`; `:824-826` excludes only ldo/linear/unknown/ic_with_internal_regulator…, so boost and inverting parts get the buck-shaped 6-pad loop), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9B/task-19-report.md` :52, :57, :62; `task-19-review.md` :86-105, :119)

**Symptom:**
- the nearest input cap far from the regulator, with pads near one line, gives a thin polygon under 25 mm²: 20 of 456 loops with reach > 20 mm (survey); Jin-Neuron TurtlePico U2 has reach 175 mm and 40.3 mm².
- the SW → inductor → ground leg folds back, the polygon crosses itself and the shoelace nets the lobes. Of the 26 records the guard marks degenerate on the slice, 25 cross themselves and none is collinear (task-19-review :86-87; the handoff's "all 26" is 25 in the review). 5 of the 26 have reach over 10 mm, where cancellation hides a far cap. The other 21 are compact loops marked "not estimated" (26/167 on the slice).
- a boost or inverting part's hot loop is on the output side, but it is measured as a buck.

**Fix direction / budget:** unsigned loop area (non-zero winding or union of lobes) instead of the netted shoelace; a reach-aware guard; a topology-specific loop for boost / inverting parts. Method change, needs a new A/B on the S3 board set. v3.0.2 (geom P4).

#### Addendum to KH-930 (soak run 11: boost hot loop)
**Added:** 2026-11-06, SacMap rev2 soak run 11 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/11/`, v3.0.1 release `7d9d4d9f`, post-release; design files byte-identical to run 10); verified by code read at `7d9d4d9f`
SW-003 on SacMap U2 / U3 (TPS61023, boost) reports "Hot loop … not estimated": the buck pad path is used for a boost part (symptom 3 above). A hand measurement through the output caps gives about 4–6 mm².

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present: SW-003 builds a buck input loop on the TPS61023 boost. Lines moved: `pcb/assembly.py:842-845` (skip list has no boost), `:849-874`; `kicad_core/hotloop.py:50-57` unchanged.

### KH-933: ES-001 gives ESD-path wording to surge TVS parts on power inputs

**Severity:** LOW (finding text; ES-001 on surge parts)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:3234` (`diode`-typed TVS accepted, 9c T3), `:3256-3277` (ES-001 text: "8kV ESD strike", "dI/dt = 37.5 GA/s" for every part), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9C/task-3-5-report.md` :10-13; `L9C/progress.md` Task 3)

**Symptom:** 36 of the 100 added ES rows are SMAJ / SMBJ surge TVS parts on power inputs (SMAJ58CA on OpenEFI, SMBJ16CA/26CA on 12 V, SMAJ24A on +24V). They get the connector-ESD distance and overshoot wording, which is not the part's job there.

**Fix direction / budget:** recognise surge TVS on a power input (series / package family, clamp net a rail) and either skip ES-001 or word it for surge. Output-changing: ES-001 count / text and EMC score on those boards.

**2026-11-17 addendum (Wave 12b filing `es001-rail-clamp`, folded in by the harness):** Symptom: ES-001 judges a TVS on a supply rail by its distance to the nearest connector. Task 9's one TVS recogniser widens the reach: 15 of 51 ES-001 adds on 299 units sit on rail-named nets (Vdd_in_fuse ×2, +5V, −5V, BAT+ ×2, +12V, +3V3 ×6 BSD5C031V, VBAT, 12V_MR). Reach: corpus E 22-26. Evidence: `E/task-9-report.md`, `D/surveys/survey-F.md` F-P5. Wave: 12g. Harness check (`7ed10f3e`): ES-001 (emc_rules.py:3240-3295 at 7ed10f3) takes every protection type incl. 'diode' and judges distance to the nearest connector with no clamp-net / rail test, the same site and fix as KH-933 (key on the clamp net being a rail). Task 9's recogniser widens it: task-9 report :55 lists 15 rail-net adds incl. +3V3 x6 BSD5C031V (an ESD diode, not a surge part). Same defect as KH-933, wider reach: KH-933's 'surge TVS (SMAJ/SMBJ)' scope should become 'any TVS whose clamp net is a supply rail'.

### KH-934: ES-002 counts ground vias only, so a TVS whose ground pad sits on a same-side GND pour reads "no ground via"

**Severity:** MEDIUM (false HIGH ES-002)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:3283-3330` (ES-002: counts ground-net vias within 3 mm; zones are not read), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9C/task-3-5-report.md` :14)

**Symptom:** a TVS whose ground pad connects straight to a GND pour on its own layer, with no via within 3 mm, gets ES-002 "No ground via near ESD device" (HIGH).

**Fix direction / budget:** count a same-side ground zone fill under or touching the TVS ground pad as a low-inductance return (a fill / pad overlap test, as the copper analyses already do). Output-changing: ES-002 error/info and EMC score.

### KH-936: RP-001 / DP-003 stitching: any ground via counts, whatever the reference ground or via span; DP-003 on non-differential pairs

**Severity:** LOW (RP-001 / DP-003 false negatives and false positives)
**Placement:** v3.0.4, wave 12i
**File:** `skills/emc/scripts/emc_rules.py:4133-4145` (`_ground_via_positions`: every via on any ground-named net), `:4163-4167` (`_via_stitched`: distance only, no layer span), `:2464`, `:2485-2491` (DP-003 uses the same set per net), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9C/task-6-report.md` :26; `L9C/task-6-review.md` :54, :63)

**Symptom:**
- an AGND via stitches a DGND-referenced pair or signal.
- a blind or buried ground via counts even when it does not span the signal via's layers (`via_positions[].layers` is available).
- DP-003 fires on schematic pairs that are not differential (`SUB-A+`, `BUTTON_MIN-`). That is a schematic pair-detector gap.
- grading is per net, so one pair can read N info and P warning (T 025 S_{in}1).

**Fix direction / budget:** match the via's ground net to the pair's reference plane net; require the via span to cover the signal transition; tighten the diff-pair detector's name rule. Output-changing: RP-001 / DP-003 under `--full`.

### KH-937: DC-002 where the IC's supply net is not power-named: PCB decoupling pairing drops the supply cap

**Severity:** MEDIUM (false HIGH DC-002)
**Placement:** v3.0.4, wave 12g (IN / OUT half); v3.0.5 (conductor half)
**File:** `skills/kicad/scripts/pcb/assembly.py:74-92` (`_ic_signal_nets`), `:95-117` (`_nearby_decoupling_caps`: only caps sharing a non-ground net with the IC, less the signal nets); `skills/emc/scripts/emc_rules.py:759-786` (`check_missing_decoupling`), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9C/progress.md` Task 2 handoff item; slug proposed by the handoff draft, the ledger records it only as a HANDOFF ITEM)

**Symptom:** R board 195 U7 TPS7A49 `IN` with 10 µF C34 at 6.6 mm still gets DC-002. T board 70 TPS3808 `VDD` is on `/WATCHDOG/VDD` while its cap is on `3V3`. Partly reproduced by code read. The TPS7A49 case is the KH-926 cause: the `IN` pad is typed as a signal pin on a non-rail net and `IN` is not a supply pin name, so the cap is dropped (`D/combined-ab/REPORT.md` :67 says the same). The TPS3808 case has no shared net between IC and cap, so `_nearby_decoupling_caps` cannot pair them on any naming rule. The cause there is how the two nets are joined (a tie or a series part, not shown), not the name test. Not measured here.

**Fix direction / budget:** fold the TPS7A49 shape into KH-926; for the TPS3808 shape, pair through net-tie / zero-ohm conductors (`conductor_of`) before the shared-net test. Output-changing: DC-002 / DC-001.

### KH-942: SU-003 tests layer names and KiCad layer types, not the fill planes

**Severity:** LOW (SU-003 rarely fires)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:1731-1760` (`check_stackup` interplane-capacitance loop: `t1 == 'power' and is_emc_ground_name(l2['name'])`, with `l*['name']` the copper layer name), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`L9C/final-review-9c.md`)

**Symptom:** SU-003 needs one layer typed `power` and the adjacent layer *named* like ground (`GND`), so `In1.Cu` / `In2.Cu` planes never pair. 9c T7 made SU-001 / CK-001 / DP-004 judge planes by zone fill (`_reference_plane_layers`), but SU-003 was left as it was.

**Fix direction / budget:** pair adjacent plane layers from `_reference_plane_layers` with their fill nets (ground vs power). Output-changing: SU-003 additions on 4+ layer boards.

### KH-943: DC-002 matches any `U<digit>` / `IC<digit>` reference, including non-IC parts

**Severity:** LOW (false HIGH DC-002 on mis-referenced parts)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:769-780` (`check_missing_decoupling`: `re.match(r'^(U|IC)\d', ref)` with a value-word exemption list; no component-type test), at `8c42799`
**Discovered:** 2026-11-04, product 3.0.x Waves 9b + 9c handoff (`D/combined-ab/REPORT.md` :68)

**Symptom:** board 063 U1 `JumperPad` (jumper footprint, no power pin) is newly flagged on R. A signal-net cap used to suppress it, and 9b T15 dropped that cap. U2 `Core` on the same board was already flagged in base. A pre-existing class, now wider.

**Fix direction / budget:** take the schematic component type (`ic`) when the schematic is given, and otherwise require a footprint pad whose net or pin name is a supply. Output-changing: DC-002 removals.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 93a899e3):** fixed: With a schematic, DC-002 skips a U/IC reference the schematic types as something other than `ic` or `oscillator` (`emc_rules.py:772-785`). Still open: With no schematic, or a part the schematic does not list, the type is None and the part is still checked (`emc_rules.py:785`); the 'require a supply pad' half for PCB-only runs is not done -> v3.0.3 (handoff). Board 063 U1 `JumperPad` is gone only if its schematic types it non-IC; not verified harness-side. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

**2026-12-13 addendum (harness; the DC-002 half of the Wave 12h filing `decoupling-parts-without-supply-pin`, `kh-filings-wave12h.md` B item 1, which this KH already covers):** with no schematic, DC-002 judges an optocoupler or a shunt reference like an IC: alxgmpr sierra-to-usb `hardware_appliance.kicad_pcb` "No decoupling cap found near U1703" (FOD817AS) / "U1704" (TL431), false; debatable, DC-002 on ESD arrays with a VCC pin (Giris TMR2615F U1 / U9, MicroKey8 U2, sprocket rp2350 U4, Atlas2350 U8): 14 errors. Exposed when Wave 12h placed the KiCad 11 footprints (emc `--no-schematic`, outside the harness lanes).
  Harness check (`a7ede805`): ESD half: pcb/assembly.py:157-176 pairs ESD-array 'ICs' with caps through _nearby_decoupling_caps(ic, caps) with no signal-net filter (:163), so any shared non-ground net counts. emc_rules.py:720-748 check_decoupling_distance then emits DC-001 on those entries without looking at category 'esd_bypass'. Gate pcb plain tip, hookprobe hardware_hookprobe-sbc_schematic_hookprobe-sbc: decoupling_placement U24 TPD4E05U06 esd_bypass, closest 8.39 mm C534 on USBC1_TX2C_N; U26 9.45 mm C542 on USBC2_TX1C_P (base has no entry: KH-1133). The product's kept emc_nosch records (H/runs/task-1/checks/recs-emc_nosch.jsonl) show DC-001 error 'Decoupling cap too far from U24' / 'U26' added. DC-002 half: emc_rules.py:788-790 checks a U/IC part whenever the schematic type is None, i.e. with no schematic. Tip pcb sierra-to-usb hardware_appliance: U1703 FOD817AS and U1704 TL431LIAIDBZR are not in decoupling_placement, and recs-emc_nosch.jsonl has DC-002 for both. Gate emc snaps for these units were not yet written when checked.

### KH-957: PM-001 ignores the project's per-violation DRC exclusions; a pair colliding on both courtyard layers reports the first layer in file order

**Severity:** LOW (warnings the designer already waived; tie order has 0 corpus occurrences so far)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/assembly.py:347-431` (`analyze_placement` pair loop and `reported` dedupe), `skills/kicad/scripts/pcb/pipeline.py:501-503` (only `rule_severities` ignore is honoured) at `2abc8496`
**Discovered:** 2026-11-05, product 3.0.x Wave 10b handoff (pre-existing, exposed by Wave 10b)

**Symptom:** The handoff calls these grazing overlaps below a DRC tolerance. They are not. On calvin-mcd/vdf-fullsized-keybored (`fullsized keybored 3v3.kicad_pcb`), the candidate reports 18 PM-001, 17 of them between `TestPoint_THTPad_D1.5mm` J parts at 0.053-0.054 mm². The courtyards are circles of r = 1.25 mm on 2.381 mm centres, so they overlap by 0.119 mm, twelve times KiCad's 0.01 mm allowance. The project's `board.design_settings.drc_exclusions` lists exactly 10 of those pairs as `courtyards_overlap` (J31-J29, J29-J27, J23-J21, J30-J28, J28-J26, J26-J24, J24-J22, J10-J4, J11-J7, J12-J8). Those are the 10 that DRC leaves out; the other 7 J-J pairs have the same geometry and DRC reports them. The analyzer reads `rule_severities` (a whole check set to ignore) but never reads `drc_exclusions`. At `e60d03b5` the 50-pair cap hid these pairs. Second point: the pair dedupe is keyed on `(id(fp_a), id(fp_b))`, and `_courtyard_sides` keeps file order. So when a pair collides on both F.CrtYd and B.CrtYd, `layer`, `overlap_mm2` and severity come from whichever layer comes first in the file, not from the larger overlap.

**Fix direction / budget:** Drop PM-001 pairs whose `courtyards_overlap|…|uuid_a|uuid_b` entry appears in `drc_exclusions`, or keep them and tag them excluded. Either way it should work for every check type, not only PM-001. For a pair that collides on both layers, report the larger overlap. Standard lane: PM-001 removals on boards with exclusions, plus rollups. Check how many corpus `.kicad_pro` files carry `courtyards_overlap` exclusions before budgeting.

### KH-958: duplicated `fp_rect`/`fp_poly` courtyard outlines are silently de-duplicated; KiCad flags `malformed_courtyard`

**Severity:** LOW (a DRC finding is missed; the courtyard stays in PM-001, where KiCad drops it)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/pcb/reader.py:700-711` (`_distinct_polys`) and `:784` (per side), where `:664-680` raises the diagnostic only for a twice-drawn segment, at `2abc8496`
**Discovered:** 2026-11-05, product 3.0.x Wave 10b handoff (pre-existing; the merged-list dedupe was already there at `e60d03b5`)

**Symptom:** A footprint that draws the same closed outline twice on one courtyard layer (two identical `fp_rect`, or two identical `fp_poly`) is reduced to one polygon, with no `diagnostics` record. kicad-cli 10.0.8 DRC on a two-footprint synthetic board (one of each case) reports `malformed_courtyard` on both footprints. Both analyzers (`e60d03b5` and `2abc8496`) report `diagnostics: []` and a normal courtyard. KiCad also leaves a malformed courtyard out of its overlap test, so PM-001 can report pairs that DRC does not.

**Fix direction / budget:** Treat a repeated closed outline on one side like a repeated segment: record the diagnostic and drop that side. Do it together with KH-766, so only the bad side goes. Standard lane: `diagnostics` additions and PM-001 removals on the affected footprints. The corpus count is unmeasured.

### KH-959: EMC net classifiers misgrade rails on RP-001: `/VUSB` and `/brdaddr*` read as high-speed, `vN`/`V_*` rails read as signals

**Severity:** MEDIUM (false error-grade RP-001 on power rails; the shared classifiers also feed other rules)
**Placement:** v3.0.4, wave 12j
**File:** `skills/emc/scripts/emc_rules.py:74-108` (`_is_power_or_ground_prefix`, `_is_power_or_ground`), `:191-200` (`_is_high_speed_net`, substring match), `:4255` (RP-001 grades HIGH) at `2abc8496`
**Discovered:** 2026-11-05, product 3.0.x Wave 10b handoff (classifiers pre-existing and unchanged; exposed by the new `:4210` gate, under which RP-001 now runs on boards with no ground via and ≥ 2 ground-filled layers)

**Symptom:** At both `e60d03b5` and `2abc8496`, `_is_power_or_ground` returns False for `/VUSB`, `/V5`, `V_ESC` and `Fuse_V_Bat`. The prefix list has no `vusb`, and the `^[+-]?\d+\.?\d*v` pattern needs a leading digit. Because `_is_high_speed_net` matches the substrings `usb` and `ddr`, it returns True for `/VUSB` and `/brdaddr0`, which therefore get HIGH (error). Per the product's sample, about 5 of the 260 new RP-001 land on power rails. That count was not re-measured here.

**Fix direction / budget:** Add `vusb` and a `vN` / `v<digits>` rail rule to the power prefix set. Match high-speed patterns on tokens, not substrings (`usb` as a word or a `USB_D±` form, `ddr` not inside `addr`). `_is_high_speed_net` is also used at `:501` and `:2685`, so budget those rules as well. Standard and full-chain EMC: RP-001 removals and severity drops. Expect a smaller tail on the other two callers.

### KH-960: VS-001 disagrees between the via-list and count-only branches; a zero-via board fires in both

**Severity:** LOW (heuristic finding; standard and `--full` disagree on the same board)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py:1507-1527` (`check_via_stitching`: `if via_list:` ground-via branch vs `else` count branch) at `2abc8496`
**Discovered:** 2026-11-05, product 3.0.x Wave 10b handoff (new in Wave 10b: the via-list early return at `:1521-1522`)

**Symptom:** Calling `check_via_stitching` directly on a 100 × 100 mm board with one non-ground via and no ground fill returns nothing with the via list (`--full`) and VS-001 with the count only (standard). At `e60d03b5`, both returned VS-001. The handoff's "zero-via" wording is off. A board with no vias at all has an empty list, so it takes the count branch even under `--full`, and it fires VS-001 ("0 vias … no vias detected") in both modes at both SHAs. The new silence only covers boards that have vias but no ground vias.

**Fix direction / budget:** Make one early return for both branches: no ground via (or no via at all) and no ground fill means nothing to stitch. Test `'vias' in vias` rather than truthiness, so an empty list counts as a list. Standard lane: VS-001 removals on boards with no ground fill. Full-chain: removals on zero-via boards. The 23 "rule present" locks from this wave's relock will move again.

### KH-969: GP-001 skips a net once its coverage is ≥ 95 %, so only some of the nets crossing one gap are reported, and the finding gives no gap location

**Severity:** LOW (incomplete and hard-to-act-on finding)
**File:** `skills/emc/scripts/emc_rules.py:509` (`elif coverage < 95` … `else: continue`) and `:516` (finding fields: `signal_net`, `coverage_pct`, `trace_mm`, no coordinates), at `7d9d4d9f`
**Discovered:** 2026-11-06, SacMap rev2 soak run 11 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/11/`, v3.0.1 release `7d9d4d9f`, post-release; design files byte-identical to run 10); verified by code read at `7d9d4d9f`

**Symptom:** five nets cross the same unpoured patch under U1; GP-001 reports three. By code read the threshold is per net and by percentage, so a net with long routing elsewhere passes 95 % with the same crossing (the soak's "unexplained" two). The finding names no gap, so the user cannot tell that the three findings are one void.

**Fix direction / budget:** add the gap location (x, y, layer, and the uncovered length) to the finding, and group the nets that cross the same gap (or add a per-gap finding listing every crossing net). Output-changing (GP-001 fields; GP-001 count if grouping changes the threshold). v3.0.2 or later.

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present: GP-001 reports 3 of 5 nets, no gap coordinates. Lines moved: `emc/scripts/emc_rules.py:513-517` (`elif coverage < 95:` ... `else: continue`), finding at `:519-537`.

### KH-971: XV-004 skips a part whose MPN is blank on either side and never compares distributor part numbers

**Severity:** LOW (the parity check is silent on the cases most likely to be wrong at assembly)
**File:** `skills/kicad/scripts/cross_analysis.py:670` (`if not sch_mpn or not pcb_mpn: continue` in `check_mpn_parity`, :656), at `7d9d4d9f`
**Discovered:** 2026-11-06, SacMap rev2 soak run 11 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/11/`, v3.0.1 release `7d9d4d9f`, post-release; design files byte-identical to run 10); verified by code read at `7d9d4d9f`

**Symptom:** on SacMap 14 footprints have no MPN; they are skipped without a count or a finding. F1's PCB DigiKey PN `F2084CT-ND` does not resolve, and distributor PNs are not compared between schematic and PCB at all. (XV-004 itself works: it caught Q1–Q3 BSS138 vs BSS138LT1G, the KH-426 case.)

**Fix direction / budget:** report as their own sub-cases (a) MPN blank on the PCB but set on the symbol (or the reverse), (b) distributor PN differs between symbol and footprint; keep (c) the both-set mismatch as today. Resolving a PN online belongs to the BOM / lifecycle tools, not here. Output-changing (new XV-004 sub-case findings on corpus boards with blank footprint MPNs; measure first). v3.0.2 or later.

**Addendum 2026-11-08 (v3.0.2 Wave 11b-2, candidate `6138b126`, partly fixed by 1f31409f):** fixed: `cross_analysis.py:757`, `:772-773` count pairs with a blank MPN on either side; `main` prints `XV-004: N paired part(s) not compared ...` to stderr (`:1443`); SKILL.md:242 says XV-004 compares where both sides carry one. Still open: Sub-case (a) is only a stderr line; there is no JSON count or finding (the JSON field is scheduled for 3.1, ruling F1 P5). Sub-case (b), comparing distributor part numbers between symbol and footprint, is not done and is not scheduled anywhere: `check_mpn_parity` (`cross_analysis.py:740-776`) compares MPN only. The fixed half is gated in the Wave 11b-2 gate (results/v302_w11b2_gate*).

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present at v3.0.2: XV-004 skipped 35 parts on SacMap (run 11: 14), reported on stderr only; the `checks_run` entry has no `skipped` field (`cross_analysis.py:739-762`, `:1435-1450`).

### KH-972: silent capability loss is not listed in `diagnostics[]` — a distrusted extraction, an unread footprint keepout, a part skipped by a check

**Severity:** LOW (umbrella; report trust: the soak meta report's top trust item)
**Placement:** v3.0.4, wave 12f
**File:** several producers at `7d9d4d9f`: `datasheet_types/cache_reader.py` (`lookup` marks `pdf_missing` with no record), `pcb/reader.py` (KH-968), `cross_analysis.py:670` (KH-971 skips), lifecycle (KH-896 / KH-474)
**Discovered:** 2026-11-06, SacMap rev2 soak run 11 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/11/`, v3.0.1 release `7d9d4d9f`, post-release; design files byte-identical to run 10); verified by code read at `7d9d4d9f`

**Symptom:** each loss above changes what the review can claim, but nothing in the output says it happened; the reviewer reads "no finding" as "checked and fine".

**Fix direction / budget:** one diagnostic per lost capability (code, affected refs / MPNs, reason), emitted where the loss happens. Group the fixes: KH-433 + KH-905 (extraction distrust), KH-968 (footprint keepouts), KH-971 (skipped parts), KH-896 / KH-474 (lifecycle sources). Additive `diagnostics` entries; corpus effect depends on the member fixes. v3.0.2 or later.

**Addendum 2026-11-13 (v3.0.2 Wave 11c, verified at `db551674`):** KO-001 now skips a footprint with no readable courtyard on the side the area covers (ruling K-R1, as KiCad does), and leaves nothing in `diagnostics[]` for it (`pcb/assembly.py:1229-1247`). Same silent-capability class.

**2026-12-13 addendum (Wave 12h, `9aee7ab5` + `7930ff1c` + `ceaeb0a3`, stays open; target v3.0.4):** partial, stays open
  Product check: jet1971: "2 footprint(s) without a courtyard on the keepout's side" / "not tested against keepouts that disallow footprints" (probe 3); Task 2 after T2-C1: 474 u (84 new-entry), 6,326 footprints. Open: extraction distrust (KH-433 / 905), XV-004 skips (KH-971), lifecycle sources (KH-896 / 474).
  Handoff note (`kh-filings-wave12h.md` C): (partial, stays open): footprints with no courtyard on a keepout's side are now counted in `diagnostics[]` (`9aee7ab5`, `7930ff1c`, `ceaeb0a3`; 474 u (84 new-entry), 6,326 footprints: only footprints with pads, on a side the keepout covers, with no readable courtyard there; R-KO-DIAG, T2-C1). Open: extraction distrust, XV-004 skips, lifecycle sources.
  Harness check (`a7ede805`): Done half: diagnostics[] 'N footprint(s) without a courtyard on the keepout's side' / effect 'not tested against keepouts that disallow footprints' (assembly.py:1320-1322, :1375-1378). jet1971 logger_2_kicad: base none -> tip '2 footprint(s)'. Gate walk: tip 475 units / 6,384 footprints, base 0 (product: 474 u / 6,326; the one extra unit is BerkeleyLab/Marble design_Marble.kicad_pcb, 58 footprints, absent from the product's lists). Other halves untouched: git diff --stat f029b285..a7ede805 -- skills lists 23 files and none of datasheet_types/, cross_analysis.py (KH-971 skips) or the lifecycle code (KH-896 / 474); bom_manager.py changes are 67e7269a / 55bfa2e8 (rule areas, variants). **Harness correction:** Say the KO-001 diagnostic is a count only (no affected refs, which KH-972's fix direction asks for), and the integrated reach is 475 u / 6,384 footprints (+ BerkeleyLab/Marble, 58).

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 11). The sacmap-rev2 board is not on the harness box and was not re-run; the evidence comes from code reads and corpus copies.
- **Where it comes from:** the diagnostic "N footprint(s) without a courtyard on the keepout's side" carries `exception: ValueError`, although nothing raised. `analyze_keepout_violations` builds a `ValueError` only to carry the message (`skills/kicad/scripts/pcb/assembly.py:1375-1378`). `record()` stores `type(exc).__name__` (`kicad_core/diagnostics.py:34`, a field documented as "Exception class name", `:16`), and stderr then prints "Warning: …: ValueError: …".
- **Scope:** about 25 `record(..., ValueError("…"))` calls follow the same pattern (e.g. `pcb/pipeline.py:208`, `pcb/reader.py:801`, `:919`).
- **Example:** a copy of JD-Engineering-UK talky-toaster (U1 ESP32-S3-WROOM-1 footprint keepout) names J1 / J2.
- **Reach:** 475 corpus PCB outputs carry this diagnostic.
- **Fix direction:** a `kind` for designed limits in the Diagnostic shape, or no exception field for them.

**Ruling 2026-12-22 (v3.0.4):** (R14) a real exception class name in the existing key.

### KH-613: EMC PDN impedance drops phase (scalar `|Z|` summed in parallel), so no anti-resonance can exceed the best single cap; PD-003 never runs because of two consumer key mismatches; trace inductance is ×1.82; PD-004 picks the wrong worst source

**Severity:** HIGH (default EMC path; PD-001 false negatives on every multi-cap rail)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_formulas.py:578-591` (`cap_impedance_at_freq` returns scalar `sqrt(ESR²+X²)`), `:644-646` (`parallel_cap_impedance` sums `1/|Z_i|`), `:1229` / `:1245` (distributed path, same); `:1107` (`'net_name' in nl`; producer `pcb/routing.py:785` emits `net`), `:978` (`entry['rail_net']`; DC-DET producer `signal_detectors.py:1227` emits `rail`); `:461-468` (`trace_inductance_nh_per_mm`); `emc_rules.py:3473-3490` (default analytic sweep), `:3697` (PD-003 skip), `:3586` (PD-002 `elif peaks` unreachable), `:3795-3800` (PD-004 worst source)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/03-v3-skills-code/findings/VERIFICATION.md` sk/R1-F1, sk/R1-F2, sk/R1-F8; spot checks R1 #1 and register PD-002)

**Symptom:** (1) 1 µF + 10 nF, 1 nH, 10 mΩ: true complex peak 2.433 Ω @ 35.73 MHz; the code's 1–100 MHz max is 0.251 Ω and `find_anti_resonances(sweep, 0.33)` → `[]` — PD-001 false negative. (2) `enrich_power_tree_with_pcb` keys on `net_name`, the producer emits `net` → trace R=L=0 and `check_pdn_distributed` skips (`:3697`), so PD-003 can never fire (with `net_name`: R 0.082 Ω, L 33 nH); `build_power_tree` reads `rail_net`, the producer emits `rail` → no cap is ever `ic_decoupling`. (3) L = Z0/v uses Z0_air with c/√3.3 → 0.5416 nH/mm instead of 0.2981 (×1.82); dead today behind (2). (4) PD-004 compares `i_trans > total_reflected - i_trans` (running sum, not max): sources 0.3/0.4/0.5 A pick #2 and report its frequency with the total current. PD-002's `elif peaks` branch is unreachable.

**Fix direction / budget:** complex impedance in both sweeps; consumer reads `net` / `rail` (no producer key renamed); Z0_air/c; track max current in PD-004; remove or fix the dead PD-002 branch. Budget: PD-001/PD-002/PD-004 presence, peak values and risk score move; **PD-003 appears for the first time** — budget it separately and validate on a single-source rail first (size first, `--full` boards). Related: KH-478 (distributed SPICE helper with no caller) waits on ruling: keep or retire it. Harness `test_kh377_pd001.py` mocks the peak list, not the math.

**2026-11-08 (v3.0.2 Wave 11b-2, M2 / survey E9):** the key bug now has a product test pinned to the wrong key. `tools/tests/test_copper_thickness_per_layer.py:31-32` feeds `net_lengths` entries with `net_name`, which the PCB producer never writes (`pcb/routing.py:809` `analyze_net_lengths` emits `net`, `:938`). The consumer still keys on it (`emc_formulas.py:1086-1088`). The same file's `SpiceParasitics` test uses `net` (`:52`). When the consumer reads `net`, update `PowerTreeEnrichment._r`. KH-979's per-layer copper code is dead on real output until then (survey E9).

### KH-609: EMC reads `pads` from PCB footprints that the PCB analyzer always strips, so the IO-001 schematic fallback never clears, test-plan protocols are always `unknown`, and BE-003 is unfirable

**Severity:** HIGH (default EMC path, every board)
**Placement:** v3.0.4, wave 12i
**File:** `skills/emc/scripts/emc_rules.py:2592`, `:844`, `:4143` (iterate `conn.get('pads', [])`); producer `skills/kicad/scripts/pcb/presentation.py:156` (strips `pads` unconditionally, leaves `pad_nets` `{num: {net, pin}}`); BE-003 `:2592-2614`; leaked loop variable `:4160`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/03-v3-skills-code/findings/VERIFICATION.md` sk/R1-F3)

**Symptom:** the three consumers see no pads. (1) The IO-001 schematic-protection fallback (`:842-854`) can never clear, so a connector whose TVS sits >25 mm away gets a false IO-001. (2) `test_plan.interface_risks[].protocol` is always `unknown`. (3) BE-003 frequency stays 100 MHz. Independently BE-003 cannot fire: max `avg_spacing` = sqrt(π·100) = 17.72 mm (1 via) vs `2·λ/20` = 142.9 mm at 100 MHz (εr 4.4); zero vias → `continue` (`:2614`). Even after a pads fix a 1 GHz knee gives a 14.3 mm limit that fires only with exactly 1 via.

**Fix direction / budget:** read `pad_nets[*].net` in the three consumers. Budget: IO-001 count and `interface_risks` protocol/risk_score move (size first: EMC units with IO-001 and a schematic-side protection part). The BE-003 half waits on ruling: the BE-003 density model and the zero-ground-via policy (also RP-001 `:3903`, ES-002 `:3010`) — without it BE-003 stays silent.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** BE-003 can't fire at its 100 MHz default (λ/20 × 2 = 300 mm); only diff-pair protocols make it fire, through literal name matching (KH-756).

### KH-598: `finding_id` ordinals (`#N`) come from occurrence order within a derived-id group, so ids shift when an unrelated member of the group appears or disappears

**Severity:** MEDIUM (stable for identical input; breaks annotation reuse across revisions; 30 % of sampled findings carry `#N`)
**File:** `skills/kicad/scripts/finding_schema.py:81-90,128-130` (`assign_finding_ids` ordinal suffix); e.g. PP-001 emits `components: [ref]` with no `detection_id` (`signal_detectors.py:4711-4734`)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R13-F3)

**Symptom:** about 2,900 sampled harness corpus schematic outputs hold 12,933 of 43,317 findings (30 %) with a `#N` id, across 903 units (NT-001 9,374, DO-DET 888, DC-DET 799, PP-001 167, …). Adding one NT-001 earlier in the group renumbers every later one.

**Fix direction / budget:** anchor collision groups on a content key (net, pin, detection identity) before falling back to the ordinal. This is the same mechanism as REPORT-3 A3-F8. Budget: a corpus-wide `finding_id` migration class on the 903+ units (output-changing everywhere ids are compared; Deep Review / annotation consumers). Waits on ruling: the collision-group anchor scheme and the `finding_id` migration budget.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** after a connectivity change, kept NT-001 ids carry another net's text: 81 ids on 13 units in one 12e task (product filing `nt001-id-ordinal`, MEDIUM; not re-measured). Suppressions and diffs by id then follow the wrong net.

### KH-593: thermal fallback θJA table comment says "no enhanced copper pour" while the SOT-223 / TO-252 values are JEDEC high-K / ~1 in² copper figures

**Severity:** MEDIUM (non-conservative baseline for power packages; a calibration choice)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_thermal.py:63,72,75` (`_PACKAGE_THETA_JA` and comment)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R11-F5)

**Symptom:** SOT-223 = 60 °C/W and TO-252 = 40 °C/W match a 2s2p / ~1 in² copper board, not minimum-pad copper. The LM1117 copper-area table the reviewer cites gives 136 → 66 °C/W for SOT-223 and 103 → 47 for TO-252; it could not be fetched offline. QFN with and without EP are not distinguished (`QFN-32-1EP_5x5` → 25).

**Fix direction / budget:** state the baseline board condition, and either correct the comment or pick conservative values. Budget: comment-only if the values stay; thermal Tj on every power-package assessment if they change (size first). Related to KH-430 (SOT-563 missing, extraction RθJA ignored). Waits on ruling: R11-F5 baseline board condition.

### KH-592: Gerber/Excellon parser state — modal coordinates, trailing-zero formats, G-prefixed lines, full-circle G75 arcs, route-mode and G85 slots, LZ and leading-dot tools are all misread

**Severity:** MEDIUM (small corpus reach outside the arc and slot cases; KiCad writes full XY under FSLAX46Y46)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_gerbers.py:223` (anchored `re.match` skips G-prefixed lines; modal axes and FS trailing omission decoded wrongly); `:223-231` (G75 start == end is a full circle, read as zero extent); `:420` (Excellon route mode `G00/M15/G01/M16/G05` skipped; `G85` drops the end point); `:395,428-436` (LZ decoding, leading-dot `T1C.04`)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R10-F4, kc/R10-F5, kc/R10-F6, kc/R10-F10)

**Symptom:**
- **Modal and FS decoding:** a modal rectangle gives zero extents. `%FSTAX23Y23` X10Y20 gives (0.01, 0.02); it should be (10, 20). About 3,300 corpus edge lines of the form `G02X…Y…I…J…D01*` never enter the extents.
- **Full-circle arc:** G75 from (5,10) with I = 5 gives extents 5..5 / 10..10, so `board_dimensions` is `{}` when there is no gbrjob.
- **Excellon route mode and G85:** a route-mode drill file gives `hole_count 0`. `X1.0Y2.0G85X11.0Y2.0` keeps only (1,2).
- **LZ and leading-dot tools:** `T1C.04` gives tools `{}`. LZ `X1.5Y2.5` reads as (0.0015, 0.0025).

Corpus prevalence over 4,415 Edge.Cuts files and 8,636 drl files: modal-axis edges 9, TZ 0, G70-only 7, SR 1, arc-bearing edges 2,362, drl M15 1,005, G85 424, LZ 13, leading-dot tools 5.

**Fix direction / budget:** a real modal parser state (current X/Y, FS zero mode, G-code prefix, G74/G75), full-circle arcs, Excellon route mode, G85 slots, and LZ / leading-dot tool forms. Budget: corpus output on gerber units (extents, `board_dimensions`, hole counts, tool classification, the GR-003 zero-hole info). Build against a gerbv/kicad-cli oracle. Waits on ruling: whether this group goes into 3.0.x or waits for an oracle round, and slot accounting in `hole_count`. KH-565 shares the arc handling.

**Addendum 2026-10-31 (3.0.x Wave 5, candidate `698116c`):** narrowed. Fixed in 3.0.x Wave 5: Excellon route-mode slots count one hole each (`59f9184`, KH-786, which does not name KH-592); arcs and full circles count their full sweep in extents (`0c6a506`, KH-484). Still open (handoff residue): unitless-M72 inch drill files read as mm (9 newly readable `.xln` + 47 existing `.drl` / `.TXT`); modal route continuation after M15 (1 Altium file); macro-aperture Gerber drill holes; no diagnostic for an unreadable `.drl`; FIFO `*.gbr` blocks; `%FST` trailing zeros in extents. Not named by the handoff and still present at `698116c`: the leading-dot tool form (`T(\d+)C(\d+\.?\d*)` at `analyze_gerbers.py:649` misses `T1C.04`), LZ decoding, the G85 end point in extents.

**Addendum 2026-11-01 (3.0.x Wave 6, candidate `c0a8a62`):** `skills/kicad/references/gerber-parsing.md:377` now carries one sentence on the analyzer's residue (ruling W6-4): "The analyzer's drill reader misreads integer coordinates in `LZ` files (hole positions come out wrongly scaled); hand-decode those files. Hole counts and tool sizes are unaffected." (`1921308`, tagged KH-637). Remove it when this entry's LZ fix lands. Correction to the handoff: the doc sentence is about LZ decoding; no doc line mentions the unitless-M72 inch residue.

### KH-590: PCB reader gaps on KiCad 9/10 formats — numeric-only net names collide with net IDs (the track is dropped), and custom padstacks read only the top-level size

**Severity:** MEDIUM (latent: 0 of 83 corpus KiCad-10 boards have a numeric net name; 21 corpus boards use custom padstacks)
**Placement:** v3.0.4, wave 12f-2
**File:** `skills/kicad/scripts/pcb/reader.py:530` (also `:331,336` pad, `:553` arc, `:619` via, `:779` zone), backfill `pcb/pipeline.py:145-158`, `kicad_core/model.py:150` (`PcbReaderState.net_id`); `pcb/reader.py:283,312-313` (`find_first(pad, "size")`; nothing in the PCB scripts reads `padstack`)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R8-F3, kc/R8-F4)

**Symptom:** a minimal KiCad-10 board with nets "12" and "GND" gives segment `net: 12` without `_net_name`, pads `('12', 12)`, net map `{1: '12', 2: 'GND'}`, zone `(0, '')`, and graph `'12': islands 2`, so the track is lost. A `(padstack (mode custom|front_inner_back))` pad uses its front size on every layer.

**Fix direction / budget:** add a name-only lookup to `PcbReaderState` for KiCad 10 string nets (one fix across the reader, the model and the backfill). Read per-layer padstack sizes. Budget: latent in the corpus for the net-name half; the padstack half moves geometry on about 21 boards. Size first.

**2026-11-17 addendum (Wave 12b Track H, survey-H; ruled RULINGS-12b section 4):** signed-integer KiCad 10 net names (`+12`, `-12`, `+5`, `0`) are taken as net ids. Corpus: 5 boards / 2 repos, e.g. cristobalcuevas HornSystem MainBoard; the upgrade lane adds 11 horychen boards. Harness check: KH-590 open (numeric-only KiCad 10 net names). pcb/reader.py:286-289 int(val) accepts '+12'/'-12'; lstrip('-').isdigit() at :855/:878/:1084/:1202/:1413. cristobalcuevas MainBoard.kicad_pcb: 54 '+5' and 10 '+5V' segments; baseline net_name_to_id {+5: 3, +5V: 5}, connectivity '+5' 47 islands.

**2026-12-13 addendum (Wave 12h, `a8aefc21`, stays open; target v3.0.4):** partial: net half fixed, padstack half stays open → v3.0.4 (RULINGS §6 "per-layer padstack sizes" = this KH's second half, not a new KH)
  Product check: HornSystem MainBoard `+5` 47 → 8 islands (DRC 7 edges) (probe 7); fpp3 net `0` 10 → 1 island, RT-001 0 (probe 8). Task 4: 5 units moved, RT-001 −3, MainBoard `+5V` CC-DET 0.25 → 0.7. `00` / `-0` stay unread, `+0` is kept as a net name (controller note).
  Handoff note (`kh-filings-wave12h.md` C): (partial, stays open): numeric / signed net names on KiCad 10 boards read as names (`a8aefc21`, `_Quoted` token, net-token quoting in `kicad_core/sexp.py`): HornSystem MainBoard `+5` 47 → 8 islands, fpp3 net `0` 10 → 1, RT-001 −3 (DRC 0). Open: per-layer padstack sizes, 26 boards (R-PADSTACK), v3.0.4.
  Harness check (`a7ede805`): Net half fixed (my --full runs, base -> tip): cristobalcuevas Kicad@be9ed64 HornSystem MainBoard RT-001 '+5 (47 copper islands hold its 49 pads)' -> '8 copper islands'; kicad-cli 10.0.8 DRC (H/runs/task-4/drc/b3/drc.json) has 7 '+5' unconnected items = 8 islands; net_lengths base has no '+5' and '+5V' 64 segments -> tip '+5' 54 + '+5V' 10 (the file's counts). fpp3 TeoriaDeCircuitos2 ampli_instrumentacion: RT-001 'net 0 (10 copper islands hold its 10 pads)' -> none; DRC b6 0 unconnected; net '0' 42 segments only at the tip. Code: kicad_core/sexp.py:158-180 (_Quoted, _NET_CODE). Padstack half open: the range adds no per-layer pad size read (the only padstack reader is _npth_copper_props, already at base).

### KH-588: DFM `approx_min_spacing_mm` measures endpoint to endpoint over the first 2,000 segments, so crossing or parallel traces read far apart

**Severity:** MEDIUM (labelled approximate; the harm is a falsely good `dfm_tier`)
**Placement:** v3.0.5 (carried)
**File:** `skills/kicad/scripts/pcb/dfm.py:265-296` (endpoint distances, the first 2,000 segments, the next 49 neighbours in file order, negatives dropped at `:294`); tier at `:659-669`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R9-F4)

**Symptom:** an orthogonal crossing of two 0.2 mm traces gives `min_spacing 6.8711`. The violation note says "approximate (endpoint-to-endpoint…)", but `dfm_tier` takes the number as measured.

**Fix direction / budget:** use segment-to-segment distance over a spatial grid (the KH-420 `ZoneFills` grid pattern), different nets only. Budget: a corpus-wide DFM output change (`approx_min_spacing_mm`, `dfm_tier`, spacing violations). Needs its own budgeted round, and native DRC remains the authority. Mind the KH-449 performance cliff.

**RC1 check addendum (harness, 2026-12-19):** the measurement also depends on file order. quick_200 boards re-saved by the October nightly and by RC1:
- `approx_min_spacing_mm` differs on 768 of 5,267 boards;
- on 316 of them the two files hold the same items in another order (`results/v303_k11rc1/pcb_items.py`), so order alone moves the number;
- DFM-001 tier findings follow (33 October-only, 36 RC1-only).

A fix that measures segment to segment over a spatial grid also removes this.

### KH-587: `pad_to_pad_distances` joins track endpoints by (x, y) only, so two layers with coincident endpoints and no via count as connected

**Severity:** MEDIUM (opt-in `--full`, informational output, DRC-dangling layouts only)
**Placement:** v3.0.4, wave 12f-2
**File:** `skills/kicad/scripts/pcb/routing.py:141-183` (`_snap` keys ignore layer; vias only `setdefault` a node at `:183`, and the `:175` comment claims cross-layer edges)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R9-F3)

**Symptom:** F.Cu (0,0)-(5,0) plus B.Cu (5,0)-(10,0) with no via gives `routed_distance_mm 10.0`.

**Fix direction / budget:** key nodes by (layer, x, y) and add via edges across the via's layer span. Budget: `--full` `pad_to_pad_distances` values on affected boards (full-chain profile; size first).

### KH-583: `--schema` marks optional setup keys as required on PCB, and gerber `missing`/`extra` as required although the defaults branch omits them, so most real outputs fail their own schema

**Severity:** MEDIUM (schema contract; 877 of 1,168 corpus PCB outputs with `setup`, and 3,475 of 5,449 gerber outputs)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/envelopes/pcb.py:96-103` (setup requires `pad_to_mask_clearance`, `legacy_teardrops`, `allow_soldermask_bridges`); emitter `pcb/reader.py:76-106` (adds each key only when present; `:42-43` emits `setup: {}` without a `(setup)`); `skills/kicad/scripts/envelopes/gerber.py` (completeness `missing` / `extra` required) vs `analyze_gerbers.py:755-756`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R13-F7, R10 Empirical row "envelopes/gerber.py requires missing/extra")

**Symptom:** 877 of 1,168 corpus PCB outputs (75 %) lack `legacy_teardrops`, 874 lack `allow_soldermask_bridges` and 95 lack `pad_to_mask_clearance`. 3,475 gerber outputs (64 %) lack both `missing` and `extra`. Contract tests pass only because the harness fixture happens to carry all of them.

**Fix direction / budget:** make these fields optional in the envelope dataclasses. Budget: a `--schema` text change only, JSON-neutral. Declare it to the harness (schema artefacts and contract tests re-freeze). Waits on ruling: whether `diagnostics` also becomes schema-required in the same change.

**Ruling 2026-12-22 (v3.0.4):** relaxing required schema keys to optional is allowed in v3.0.4; no field is added and the JSON doesn't change.

### KH-548: lower-reach domain-detector gaps — isolator shared-ground check skipped with one ground net, BMS cell taps named `VBAT_CELLn` dropped as power nets, `VBOOT` partner looked up as `VSOOT` [group 11]

**Severity:** MEDIUM (info-level records)
**File:** `domain_detectors.py:273`, `:285` (`detect_isolation_barriers` guards; shared-ground loop :327-370); `:1608-1617`, `:1679` (`detect_bms_systems`: taps filtered by `is_power_net_name`, `cell_count = max`); `:2140-2148` (`detect_motor_drivers`: `suffix = vb_name[2:]`)
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R6-F3, kc/R6-F8, kc/R6 register VBOOT)

**Symptom:** with a single ground net the per-isolator shared-ground check never runs (`shared_ground_warnings` of an info IB-DET record; possibly intentional non-isolated use). `VBAT`, `+BATT`, `VBAT_CELL4` are power names, `VC5` / `CELL5` / `BAT+` / `PACK+` are not, so `VBAT_CELLn` taps are dropped and the cell count is low (mitigated: BQ769x0 taps usually sit on an unnamed RC node). `VBOOT` → suffix `OOT` → looks up nonexistent `VSOOT`.

**Fix direction / budget:** run the shared-ground check whenever an isolator exists (report the single shared ground as info); count BMS taps by IC pin, not net name; compute the VBOOT partner by name pattern. Budget: small info-record changes on isolator / BMS / bootstrap-gate-driver units.

**Addendum 2026-10-28 (3.0.x Wave 4 Part A):** the VBOOT half is fixed by `5c153a7` (output-neutral). The isolator shared-ground and `VBAT_CELLn` halves stay open.

**2026-11-24 addendum (Wave 12d, `d1b0ba36`, stays open):** stays open, retag 3.1 for (a) the isolator single-ground check (U-6; variant measured +59 IB-DET, ≥ 40 of ~135 flagged parts not isolators). Fixed: (b) dynamium/sbms `CellManagement` and `CellMonitoring` U17 / U20 / U21 11 → 12 cells (LTC6803-4 C0-C12); `VBAT_CELLn` itself has 0 corpus units, covered by a test. (c) VBOOT fixed earlier (`5c153a7`)
  Handoff note (`kh-filings-wave12d.md` C): (retag 3.1 for (a)): the isolator single-ground variant measured on all 949 units with an isolation part: +59 IB-DET (9 new-entry units), 0 changed; flagged parts include optocouplers used without isolation (LTV-357T 32, PC817 14, TLP 16), TMUX analog switches 37 (`tmu`), a TRACO TSR non-isolated regulator and connectors. Also: the sBMS root-sheet record reads 12 cells from one tap (`cell_count` = the highest tap number, `:1681`), declared.
  Harness check (`a9d11680`): Fixed (b): dynamium/sbms kicad_CellManagement.kicad_sch and kicad_CellMonitoring.kicad_sch BM-DET U17 / U20 / U21 (LTC6803-4) cell_count 11 -> 12 on both units. Addendum note confirmed: kicad_sBMS.kicad_sch U24 cell_count 0 -> 12 from one tap (cell_nets ['+\u0421ell12'], Cyrillic C), domain_detectors.py:1778 cell_count = max(cell_numbers). (a) open in code at tip: domain_detectors.py:297 'if len(ground_nets) >= 2' and :309 'len(ground_domains) >= 2' still gate detect_isolation_barriers, so the single-ground isolator check never runs. The +59 IB-DET variant measurement was not re-run.

### KH-507: SPICE `fail` results never set the Action's `has_critical` / status, because only EMC and thermal findings are counted

**Severity:** MEDIUM (Action gating; the outcome depends on a ruling)
**File:** `action/format-report.py:571-606` (only EMC and thermal append to `findings` before the counts), `:892,896`
**Discovered:** 2026-10-25, external audit round 1 at `07b7fb1` (`docs/audit/04-v3-security/findings/VERIFICATION.md` se/R2-F5, PARTIAL)

**Symptom:** a SPICE result with `status: fail` appears in the report body but never reaches the counts, so `has_critical` stays false and the Action does not fail. Whether that is a defect depends on intent: `entrypoint.sh:197` labels SPICE "optional, best-effort", and KH-442 still produces false SP-WARN, so counting SPICE could fail CI on false results.

**Fix direction / budget:** after the ruling, either count SPICE `fail` into the totals (behind an input, or only once KH-442 is fixed), or document in the Action README that SPICE never gates. Budget: output-changing (Action outputs and report summary); text-oracle budget for the Action report artefacts. Waits on ruling: should SPICE results gate the Action?

2026-10-25: left open by the 3.0.x Wave 1 security round (product ruling 3: revisit after KH-442).

### KH-1164: `is_real_mpn` passes generic values (`4k7`, `100nF 50V`, `SOT-23`, `MH1`, `Conn_01x02`)

**Severity:** LOW
**Placement:** v3.0.5
**File:** `skills/datasheets/distributor_core/inputs.py:17-44`
**Discovered:** 2026-10-24, v3 round-9b handoff §7 items 11/16 (review B); split from KH-495 item (is_real_mpn) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** `is_real_mpn` passes `4k7`, `2k2`, `100nF 50V`, `4.7uF 0805`, `10K 1%`, `1uF/16V`, `100nF X7R`, `SOT-23`, `MH1`, `Conn_01x02` (the regex covers only a bare value+unit). Since Wave 5 (KH-488) generic symbol names are searched by providers that lack their own part number.
**Fix direction:** tighten; a distributor-oracle re-freeze (size against `tools/tests/fixtures/distributor/` first).

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** 5ba4bceb rejects `4k7`, `2k2`, `100nF 50V`, `4.7uF 0805`, `10K 1%`, `1uF/16V`, `100nF X7R` in `inputs.is_real_mpn`. **Still open:** `SOT-23`, `MH1`, `Conn_01x02` still pass: product ruling 2026-11-16 (user): stays open as a real bug; RULINGS-v3.0.3 keep 3.0.3 to value-combination patterns with no symbol-name tightening (KH-488 conflict). The twin `lifecycle_engine._is_real_mpn` is unchanged, so all of the values above still pass in the lifecycle audit: one predicate, fixed together under this entry.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** the lifecycle audit uses the shared test, so the value forms are refused (afbc00e4). Open: `SOT-23`, `MH1`, `Conn_01x02` still pass (no symbol-name tightening in v3.0.4, ruled).

### KH-1165: `--spice-enhanced` without a simulator only warns on stderr

**Severity:** LOW (unverified rider)
**Placement:** v3.0.4, wave 12g
**File:** see the item
**Discovered:** 2026-10-24, v3 round-9b handoff §7 items 11/16 (review B); split from KH-495 item (rider 1) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** `--spice-enhanced` without a simulator only warns on stderr (maintainer's list, not checked harness-side).

### KH-1173: sub-sheet redirect provenance

**Severity:** LOW (unverified rider)
**Placement:** v3.0.4, wave 12e
**File:** see the item
**Discovered:** 2026-10-24, v3 round-9b handoff §7 items 11/16 (review B); split from KH-495 item (rider 9) on 2026-11-15 (tracker edit approved by the user 2026-11-15; product v3.0.3 survey at `6b9767e1`)
**Symptom:** provenance of a sub-sheet redirect (maintainer's list; no detail recorded).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`aa996645`, `48aa44bd`). **Open:** `--project-root` naming a single-sheet root: `inputs` lists only the asked-for file though the parts are the root's (run; `_other_sheet_files`, `analyze_schematic.py:32`).

### KH-1175: a `V<number>` rail name with a rail word glued on (`V12PWR`, `V5SYS`, `V3LDO`, `V5MAIN`, `V5BUS`, `V12CORE`) reads as a signal by name

**Severity:** LOW (generalization gap; corpus reach measured 0 for the named words)
**Placement:** v3.0.4, wave 12j
**File:** `skills/kicad/scripts/kicad_core/netnames.py:108-151` (`_V_NUMBER_RAIL_WORDS = {V, REG, SW, USB, BAT, SB, AUX}`, `_V_NUMBER_VOLTAGE_SUFFIXES`, `_is_v_number_rail`), reached from `is_power_net_name` `:221`
**Discovered:** 2026-11-16, maintainer question on the v3.0.2 release notes' `V24.RX` example; measured by the product agent at `6b9767e1` (v3.0.2 code) over the regen-2 outputs
**Symptom:** since v3.0.2, a word glued directly onto `V<number>` makes the name a rail only when the word is on a short list. `is_power_net_name` returns False for `V12PWR`, `V5SYS`, `V3LDO`, `V5MAIN`, `V5BUS`, `V12CORE`, `V33LDO`, `V12PDC`, `V5N` (single digit + `N`), while the separated forms (`V5_MAIN`, `V5_SYS`, `V12_PWR`) and `V5REG` / `V33IO` read as rails. A net a power symbol names is unaffected (the `power_rails` set wins); the miss is on rails built from plain labels, and on name-only callers. Effect: fewer rail-source, decoupling and trace-width checks on such a rail (missed checks, not false findings).
**Measured reach** (regen-2 schematic outputs, 39,146 files, mtime >= 2026-11-13; grep of the pcb and emc outputs for the words):
- 370 unique (repo, net) `V<number><letters…>` names read as signals, in 25 repos; almost all are channel or electrode names and correctly signals (`V1COL0`, `V1PAL1`, `V1FREQ1`, `V1AMP1`, `V1ANODE` / `V1GRID` / `V1CATHODE`, `V1OUT`, `V10FB`).
- Glued `PWR|POWER|SYS|MAIN|BUS|LDO|CORE|SUPPLY|RAIL|PLUS`: **0 nets** in schematic, pcb or emc outputs (`V33LDO` / `V12CORE` occur only as IC pin names in `SdtElectronics/crispy`).
- Nets with power evidence that read as signals by name: `jdbrinton/uberclock` `V5N` (7 power_in pins, 4 caps; a power symbol names it, so rail through the set), `jonathan-tooley/903` `V1H+`…`V8H-` (16 valve-heater nets named after the tube refs, 1-2 power_in pins each; arguably not rails), `Tecnologic/unimoc_jacobi` `/logic/controller/analog/V12PDC` (3 pins, 1 cap; unclear).
**Fix direction / budget:** add the common rail words (`PWR`, `POWER`, `SYS`, `MAIN`, `BUS`, `LDO`, `CORE`, `SUPPLY`, `RAIL`) to `_V_NUMBER_RAIL_WORDS`, with unit tests for each and over-reach guards for the channel names above. Measured corpus reach 0 → output-neutral (verify with the same scan at the fix commit). `V5N` / `V12PDC` / the valve-heater nets are a separate call (they would move corpus output); leave them out of the neutral fix.

### KH-494: core minors from the review-period bug hunt (review A) — NaN/non-numeric coordinates traceback, `--no-hierarchy` still merges top-level sheets, `--text` drops `--output`, no PCB duplicate-reference check, and eight unverified items

**Severity:** LOW
**Placement:** 3.1 (PCB duplicate-reference check)
**File:** `skills/kicad/scripts/schematic/connectivity.py:323` (`(at nan 100.33 0)` on a placed symbol → `ValueError: cannot convert float NaN to integer`, traceback exit 1; `(at abc …)` → `kicad_core/sexp.py:195` `could not convert string to float`; no guard around `get_at` / `get_xy` in `schematic/reader.py:471-621` or `pcb/reader.py:52-374`); `schematic/pipeline.py:1281` (`merge_top_level_sheets` runs unconditionally — `hierarchy.py:197-198` says so by design — while `analyze_schematic.py:33` `--no-hierarchy` help says "treat file as standalone root"); `analyze_schematic.py:114-117` / `analyze_pcb.py:140-143` (`--text` prints and returns before the `--output` / `--analysis-dir` branches, no warning; EMC has the opposite precedence at `analyze_emc.py:628-640`); `pcb/*.py` (no duplicate-reference audit; the schematic has one at `schematic/audits.py:29`)
**Discovered:** 2026-10-24, v3 round-9b handoff §7 item 15 (review A minors); the four named items verified at `07b7fb1` (the NaN and `abc` cases by running the analyzer on an edited fixture)

**Unverified riders (maintainer's list):** datasheet index shape crashes; silent datasheet-manifest and sym-lib-table failures; missing `lib_symbols` gives no diagnostic; `--project-root` traceback; the `--stage` wording; zip-only gerber dirs; invalid numeric args accepted; thermal/cross exit-code mismatch.

**Fix direction / budget:** coordinate guards, `--text`+`--output` precedence and the unverified riders are neutral (malformed input / CLI only). The `--no-hierarchy` item is a `--help` text change (text oracle) if the doc is fixed, or neutral for the corpus if the behaviour is (the harness never passes the flag outside the standard profile, where it is on for every unit — a behaviour change there WOULD move sub-sheet-redirect units: size before choosing). A PCB duplicate-reference check is a **new finding** = corpus-output class on every board with duplicate footprint refs (size with a corpus scan of `footprints[].reference`).

#### Addendum to KH-494 (core minors, review A)
**Added:** 2026-10-25, external audit round 1 (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` part a, Empirical: "R1: diagnostics newline")
`skills/kicad/scripts/kicad_core/diagnostics.py:31`, `:38`: the stderr `Warning:` line embeds `str(exc)[:200]` unescaped, so an exception message containing a newline breaks the one-line-per-diagnostic stderr contract. Escape or replace newlines. Neutral for the envelope, stderr only.

**Addendum 2026-11-16 (v3.0.3 Wave 12a, verified at `08879e2d`):** items 1-3 and the newline addendum are fixed (a250cbcf, f4ba9047, 3fc871da): `(at nan …)` / `(at abc …)` / `(at inf …)` (schematic) and nan / abc (PCB) go from a traceback to rc 0 with an "invalid coordinate" diagnostic; the `--no-hierarchy` help matches the behaviour (text oracle `help__analyze_schematic`, declared); `--text --output` writes both outputs on sch and pcb; `diagnostics.record` escapes `\r` / `\n`. **Still open:** the PCB duplicate-reference check and the unverified riders. The rest of item 1 (`(width nan)`, `1e400` / `1.2.3` point tokens) is KH-1183.

**2026-12-13 addendum (harness; the Wave 12h filing `rt001-duplicated-reference-unconnected` is not filed):** the board behind it has duplicated references, which is this KH's 'no PCB duplicate-reference check'. Amronos pcbbench `runs/backplane--gpt-6.1-sol/output/build/backups/pcb-invalid-ipc-placement.kicad_pcb` `--full`: the 16 RT-001 errors 'Unrouted net unconnected-(…) (2 pads)' are true (KiCad joins the two pads by net name and DRC lists all 16 as missing connections on a reduced copy; the full-board DRC list stops at 499 items).
  Harness check (`a7ede805`): Tip analyze_pcb --full on a copy of Amronos/pcbbench runs/backplane--gpt-6.1-sol/output/build/backups/pcb-invalid-ipc-placement.kicad_pcb (rc 0): 16 RT-001 errors 'Unrouted net unconnected-(...) (2 pads)' (D2, J1 x2, J8 x3, U1, U11, U4, U6, U8 x6), the product's list. Each of the 16 net names occurs exactly twice in the file (the two pads; no track, via or zone). KiCad joins pads by net name: pcb_io_kicad_sexpr_parser.cpp:336-345 (FindNet(netName), else new NETINFO_ITEM), so the two pads are one net. kicad-cli-nightly 10.99 DRC on a reduced copy that keeps only the 16 duplicated-reference footprints (tracks / zones removed; 196 unconnected items, under the 499 cap): all 16 nets are in unconnected_items, e.g. 'Missing connection between items: Pad 15 [unconnected-(U8-IO3-Pad15)] of U8 / Pad 15 [unconnected-(U8-IO3-Pad15)] of U8'. The product's 'KiCad DRC lists none of them' rests on the full-board DRC list, which KiCad cut at 499 (task-1 report :135; task-1 review :117 'I did not rerun DRC'). Base: board timed out / footprints at the origin (KH-1133), so exposed by Task 1, but the records are true.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 19, confirmed by the product). The `--text` / `--output` item is still present in `skills/kicad/scripts/fab_release_gate.py:717-721` (`if args.text: print(...)` / `elif args.output: atomic_write_text(...)`); v3.0.2 has the same at `:715-717`.
- The Wave 12a fix covered analyze_schematic / analyze_pcb only; no other product script has the pattern.
- A run on copied corpus outputs (0101shift/Thanos_Gauntlet):
  - `--text --output gate.json`: exit 1 (gate FAIL), the text is printed, and no `gate.json` is written;
  - `--output` alone: the file is written.

**Addendum 2026-12-22 (v3.0.4 Wave 13a, `d77d869d`):** the fab gate writes `--output` with `--text` (5966343b), and the named bad numbers are read as 0 with a diagnostic (f08baeb6). Open: the PCB duplicate-reference check; the eight unverified riders.

### KH-487: SPICE `--parasitics` matches net names verbatim between the schematic and PCB name spaces, so it applies only to RC-filter output nets on global or root-sheet labels

**Severity:** HIGH (feature coverage, not correctness; harness SPICE profiles never pass `--parasitics`)
**Placement:** v3.0.4, wave 12i
**File:** `skills/spice/scripts/spice_templates.py:112-115` (`parasitics_data["nets"].get(net_name)` verbatim), called only from `generate_rc_filter` (`:198`) with `det["output_net"]` — the other 17 generators accept `parasitics=` and ignore it. Schematic names (`schematic/connectivity.py:840-847`): bare `NET`, `/<sheet-file-stem>/NET` only on a cross-sheet collision, `__unnamed_N` for unlabeled. PCB names (`pcb/reader.py:160-190` → `net_lengths[].net`): KiCad's board names — `NET` for globals / root locals, `/<Sheet instance name>/NET` for sub-sheet locals, `Net-(R1-Pad1)` for unlabeled.
**Discovered:** 2026-10-24, v3 round-9b handoff §7 item 8 (review B-I2); verified at `07b7fb1`. The handoff's "never applies on real designs" is overstated: global-label / root-sheet RC filters do match.

**Fix direction:** normalise both sides (strip the sheet prefix, map `__unnamed_N` ↔ `Net-(…)` through the shared pad/pin net, or match through the cross-analysis net map) and pass `parasitics` to the other generators. Budget: corpus-output only under a SPICE profile that passes `--parasitics` (`run_spice.py --with-parasitics`); neutral for the default spice-offline profile.

#### Addendum to KH-487 (sch ↔ pcb net names compared verbatim)
**Added:** 2026-10-25, external audit round 1 (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R11-F9)
The same name-space mismatch affects cross_verify and cross_analysis, not only SPICE `--parasitics`, and is HIGH there. Sites: `cross_verify.py:232-233,356,506`; `cross_analysis.py:145,256,719,993-996`. Comparing schematic `pin_nets` with PCB `pad_nets` by (ref, pin) over 331 corpus pairs (44,179 named pins), 14,785 names differ, 8,914 of them only by a `/…/` prefix, in 170 of 331 pairs. Root-sheet local labels differ too (sch `TD+` vs PCB `/TD+`), so the bug is not limited to child sheets. Fix both consumers through one shared sch↔pcb net correspondence (pad ↔ pin join) and widen the title. Waits on ruling: the correspondence design.

**Addendum 2026-10-31 (GitHub #61.3, PGIRang):** a reporter case for the EMC side. EMC DP-001..004 look schematic pair names up in PCB-keyed maps, so a root-sheet local `USB_DM` never matches the board's `/USB_DM` and no PCB-side pair check runs: `emc_rules.py:2083`, `:2104-2105` (DP-001), `:2164` (DP-002), `:2260` (DP-003), `:2323` (DP-004), map from `_build_net_length_map` `:2032-2043` (at `7131f26`). Prefixing `/` in the schematic JSON makes DP-004 fire twice. The reporter's "match with and without the prefix" is unsafe (sub-sheet locals share leaves); the fix is the pad ↔ pin correspondence above (kc/R11-F9). An intra-pair spacing check is a feature request (HS/SS only). Source: product `.superpowers/sdd/2026-10-29-v3.0.x-wave5/github/gh-60-62-findings.md`.

**Addendum 2026-11-06 (v3.0.1 shipped):** GitHub #61 stays open after v3.0.1 (#60 and #62 closed as fixed); this entry is its harness home. The PCB pair checks still match nets by name (`USB_DM` vs `/USB_DM`); the planned fix is the pad / pin net matching above, in a later release.

**2026-12-18 addendum (GitHub #78.6, second half, `kh-filings-triage.md` C; 3.1):** nothing compares a symbol's pin numbers with pad numbers or the net on each pad. Fragment `G/runs/i78/item6/` (pins 0-3 on pads 1-4, nets shifted by one): KiCad DRC with schematic parity reports 5 `net_conflict` items; `analyze_pcb.py --full --schematic`, `cross_analysis.py` and `cross_verify.py` report none. A new capability on the pad / pin groundwork above; 3.1. v3.0.3 Wave 12k adds one docs sentence at kicad `SKILL.md:242` (pad nets and pin / pad numbering are not compared with the schematic; run KiCad DRC with schematic parity). The first half of #78.6 (a blank schematic footprint) is KH-1535 (`xv003-blank-footprint-uncounted`).

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** severity raised from LOW to HIGH: the correspondence decides which differential-pair findings exist. The design stays v3.0.3 R2(a) (ruling R8).

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** EMC and other readers match schematic nets to board nets by exact name (product filing `emc-net-exact-name`). datamaskinprosjekt: 186 schematic names have no match and 180 of them have exactly one board net with the same last part; the base has the defect too (349 / 277). `emc_rules.py:2239`, lookup about `:2391`. This entry already calls matching by the last part unsafe, so the 180 are not a fix.

### KH-486: `.kicad-happy.json` suppressions (`components` / `nets`) are applied only by the EMC and thermal analyzers

**Severity:** LOW (documented feature gap; the corpus carries no `.kicad-happy.json` with suppressions)
**File:** `skills/kicad/scripts/project_config.py:838` (`apply_suppressions`) is called only at `skills/kicad/scripts/analyze_thermal.py:1082` and `skills/emc/scripts/analyze_emc.py:498`; `analyze_schematic.py:65-66` and `analyze_pcb.py:72-73` say so in comments; no call in `cross_analysis.py` or either `pipeline.finalize_for_cli`
**Discovered:** 2026-10-24, v3 round-9b handoff §7 item 7 (review A-I14); verified at `07b7fb1`

**Fix direction:** apply the same suppression pass in the schematic, pcb and cross pipelines. Budget: **corpus-output if done EMC-style** (`suppressed` / `suppression_reason` keys on every schematic/pcb finding + the summary split → every unit's envelope changes = a schema/envelope class, not a findings class); neutral if the keys are added only when a suppression matches (0 corpus repos ship such a config: `find repos -maxdepth 6 -name .kicad-happy.json` = 0 at 2026-10-24).

**Addendum 2026-11-16 (v3.0.3 Wave 12a handoff):** product ruling: roadmap (3.1). The `suppressed` / `suppression_reason` keys are in no envelope schema; the `config-reference.md:67` sentence and two stale comments go to 12k.

### KH-485: `inputs.source_files` / `source_hashes` list only the root sheet and key the hashes by the path as given

**Severity:** LOW (provenance envelope; chained consumers verify the root hash only)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/analyze_schematic.py:92-93` (passes `[Path(args.schematic)]` only), `skills/kicad/scripts/inputs_builder.py:60-64` (keys `source_hashes` by `str(p)` as given — a basename when invoked with a bare filename, a relative path otherwise, never canonicalised); sub-sheets walked by `parse_all_sheets` are never added. Thermal (`analyze_thermal.py:1049`) and cross (`cross_analysis.py:1134-1137`) list sch + pcb; gerbers lists every file.
**Discovered:** 2026-10-24, v3 round-9b handoff §7 item 6 (review A-I13); verified at `07b7fb1`

**Fix direction:** add every parsed sub-sheet to `source_files` / `source_hashes`, key by a path relative to the root sheet's directory. Budget: an **envelope class on every multi-sheet root** (4,261 of 36,462 corpus schematic units have components on more than one sheet, `results/v3_round9b_gate_aux/sec7_sizing.json`) — `volatile-leaves-v1` masks `source_hashes` VALUES after sha256 verification, not the key set, so the strict comparator reports the added keys; the chained analyzers' `source_hashes` linkage check (RUNBOOK 26i) must still find the root's hash under its old key or the policy needs a v2.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`aa996645`): `inputs` lists and hashes every sheet file. Left is only the wish for keys relative to the root, which ruling HP-P2 turned down (`inputs_builder.py:66`).

### KH-483: unannotated duplicate references (`U?`, `R?` …) collapse in the detector context and the BOM statistics

**Severity:** LOW (unannotated designs only; sibling of KH-455's `(ref, pin)` dedup)
**File:** `skills/kicad/scripts/kicad_types.py:21` (`comp_lookup = {c["reference"]: c for c in components}` — last wins; both symbols' pins carry `"component": "U?"` via `schematic/connectivity.py:352`), `schematic/bom_stats.py:15-24` / `:59-63` (dedupe by reference, so BOM rows and `statistics` counts drop the duplicates). The `components` list itself keeps both and `schematic/audits.py:29-45` flags them (`duplicate_references` + `unannotated`).
**Discovered:** 2026-10-24, v3 round-9b handoff §7 item 4 (review A-I5); verified at `07b7fb1`. Corpus (2026-10-24 scan of the 36,462 schematic outputs, `results/v3_round9b_gate_aux/sec7_sizing.json`): 1,598 units / 466 repos carry at least one `?`-suffixed reference on more than one symbol (`U?` 13,619 symbols, `R?` 9,013, `C?` 7,157, `D?` 3,203, `J?` 1,506, `P?` 1,259, `Q?` 895, `SW?` 664); 5,825 units carry `annotation_issues`.

**Fix direction:** key the detector context by UUID (or `reference#uuid`) and let BOM statistics count unannotated symbols individually. Budget: **corpus-output** on the units above — `statistics.total_components` / `unique_parts`, `bom[]` rows and every detector that resolves a pin's component through `comp_lookup` on those designs (SEED/STRUCT count locks move) — plus KH-455's PP-001 residue class.

**Addendum (2026-10-27, product 3.0.x Wave 3b Part A):** (a) phodina/openwrt-one `bom_fp_bad` 0 → 1: a duplicated `U?` ref merges package fields across different parts once a record carries `_unit_count > 1` (Wave 3b H4). (b) Sorcerer UE9: a duplicated ref whose records are two different parts.

**Addendum (2026-10-27, product 3.0.x Wave 3b Part B):** cross_analysis never treats a blank or `?` reference as multi-unit, and DA-001 keys such parts by `instance_path`, so separate `U?` ICs count separately. Board-side duplicates remain: stanford-ssi Aerolotl U3 ×3 and PocketQube OBC U1 ×2 give one distinct XV-002/XV-003 per footprint (real differences, not duplicates).

**Addendum 2026-10-28 (3.0.x Wave 4 Part A):** ERC `pin_positions` are keyed by (ref, number), so unannotated duplicate refs collapse and hide markers.

**2026-11-17 addendum (Wave 12b handoff, `kh-filings-wave12b.md` section C):** (unannotated duplicate references): unnumbered duplicates without `?` (27 caps all `PC`, msinger wideboy) merge pins and give a false SP-001 "both pins on one net". SP-001 skips only `?`. A digit-less guard would also drop doflagie `C_E`.

**2026-11-19 addendum (Wave 12c handoff, `kh-filings-wave12c.md` section C, :):**
- dewayne57/GPSDO `Hardware_power.kicad_sch`: LM7912, LM2596T-12 and LM2596T-5, all `U?`, collapse into one PR-DET record carrying the LM2596T-5 Value and the LM2596T-12 output net. It now reads 5.0 on `Reg_Pos_12_Out` (the name has no `V`, so the name rule gives nothing). 1 record, declared.
- chatelao R301 and jonaheinke C19 RC-DET name an unfitted ref because a fitted part shares the ref.
- An unannotated `C?` shared by several caps passes the two-pin guard through the merged `ref_pins` (GMMan; true there).
  Harness check (`ea5f7fd1`): Tip dewayne57/GPSDO Hardware_power.kicad_sch: components U? LM7912, U? LM2596T-12, U? LM2596T-5; one PR-DET record U? value LM2596T-5, output_rail Reg_Pos_12_Out, estimated_vout 5.0; rail_voltages Reg_Pos_12_Out 5.0 (the root GPSDO sheet reads U203 12.0). chatelao xDuinoRail-Debug RC-DET with C301/R301 where R301 is DNP by ref (my DNP scan). jonaheinke / GMMan not checked.

**2026-11-19 addendum (Wave 12c filing `standalone-duplicate-refs`, `kh-filings-wave12c.md` B item 27, folded in by the harness as a duplicate):** Symptom: a sheet read alone pools parts that share a reference, from a repeated sheet's instances or from two symbols annotated alike: BlaatSchaapCode/party_hat_kicad `power.kicad_sch` (two U1: TPS7A05, LTC4054) gives the new PWR rail a PR-DET and a DO-DET carrying the LTC4054 Value / 4.2 V (2 records, declared); 11 sub-sheets read CC status fail on duplicate or unannotated refs: mSCKee, Brytec ×3, lil-flight, FrameworkDock ×2, Ricardo, ESP32_A7670, spork-8 ×2; duplicated R refs pool their pins in PP-001 (33 removals, outcome right); GenerateNU/Concrete FufuPot U8: two symbols annotated C17 merge 4 nodes (1 "missing decoupling" possibly lost); easy-smart `poe.kicad_sch`: duplicate C1 / C133 make the decoupling bench fail with "device already exists" (KH-1051, both sides). Related: KH-483 (unannotated `U?`), the survey-H S5 sentence (a standalone sub-sheet takes its first listed instance's reference). Evidence: `D/reviews/task-6-review.md`, `task-14-review.md`, `task-24-review.md`, `task-20-review.md`; `X/task-18-report.md` concern 3.
  Harness check (`ea5f7fd1`): party_hat_kicad power.kicad_sch: two U1 ('LDO 3V3', 'LTC4054ES5-4.2'); tip adds PR-DET U1 LTC4054ES5-4.2 output_rail +3V3 est 4.2 V plus DO-DET twins (none at base). Root cause is KH-483's: comp_lookup keyed by reference, last wins (kicad_types.py); KH-483's 12b addendum already covers unnumbered duplicates (PC caps), so annotated duplicates are the same mechanism. Fold into KH-483 as an addendum and widen its title to 'duplicate references (unannotated, unnumbered or annotated alike) collapse in the detector context'. Keep the examples (party_hat U1, 11 CC-status sub-sheets, PP-001 pooled R pins, FufuPot C17, easy-smart poe C1/C133 with the KH-1051 note).

**2026-11-24 addendum (Wave 12d filing `can-terminator-value-two-readers`, `kh-filings-wave12d.md` B item 42, folded in by the harness as a duplicate):**
 - Severity: LOW (pre-existing on those paths; no corpus hit).
 - Symptom: Task 24 made the diff-pair terminator filter read each resistor's own value (`net_analysis.py:1649`); `_detect_can_buses` (`:1273`), `can_split_termination` (`detector_helpers.py:230`) and PR-003 (`validation_detectors.py:1281`) still read `ctx.parsed_values[ref]`, and the diff-pair path still reads nets from `pin_net[(ref, pin)]`. With duplicate references (`R?`) the diff pair can read terminated while `can[].termination` and PR-003 read none (stensgrind reads R3 / R7 on both paths).
 - Fix direction: one per-part value reader for the four paths.
 - Wave: 3.1 (was 12d-3; `kh-filings-wave12d-3.md` C4).
  Harness check (`a9d11680`): The code split is real at the tip. The diff-pair CAN terminator reads each component's own value: schematic/net_analysis.py:1665 `parse_value(c.get('value'))`, with nets from `pin_net[(ref,'1'/'2')]` at :1662-1663. `_detect_can_buses` reads `parsed_values.get(ref)` at :1282 (not :1273). `can_split_termination` does the same at detector_helpers.py:230, and PR-003 at validation_detectors.py:1281. The paths disagree only when two parts share a reference (`R?`); the item says so, with no corpus hit. That is KH-483's mechanism: the detector context is keyed by reference, so parsed_values, comp_lookup and pin_net collapse duplicates. The 12c harness folded the same class (`standalone-duplicate-refs`) into KH-483, and the 12d filing note says duplicate-reference cases go to KH-483. The diff-pair path still reads nets via `pin_net[(ref, pin)]`, so it is not duplicate-safe either. Note: Fold into KH-483 as an addendum: with duplicate references (`R?`), the CAN diff-pair terminator (net_analysis.py:1665, own value) and the three `ctx.parsed_values[ref]` readers (`_detect_can_buses` :1282, `can_split_termination` detector_helpers.py:230, PR-003 validation_detectors.py:1281) can disagree on termination. No corpus hit. Placement: with KH-483 / can-transceiver-list, 12d-2.

**2026-11-24 addendum (Wave 12d, `kh-filings-wave12d.md` C item 22):** (duplicate references), cases met in 12d:
 - groupgets/kimchi-micro `LD1_~{INT}` false → true (all `R?`);
 - git4dcc `__unnamed_1` true → false (`U?` / `R?`);
 - phodina/openwrt-one `OpenWrt_ONE.kicad_sch` SY6280AAC record replaced by CH224K, `power_tree` entry lost; MaxTails `U?` PP-DET summary names CH224K on an MT2492;
 - PatinhoFeio duplicate `#FLG?` references share a position (pin_to_pin 24 of 25 pairs);
 - BeeMS `U?` ×20 pwr_flag misses (KH-1308);
 - stensgrind real 120 Ω CAN terminator on `R?` (fixed on the diff-pair path by Task 24; the other three paths: `can-terminator-value-two-readers`);
 - 1vers1on duplicated references move 15 LC-DET records (rev-t39 probe, pre-existing).
  Harness check (`a9d11680`): kimchi-micro LD1_~{INT}: confirmed: groupgets/kimchi-micro hardware_sbc_USB.kicad_sch (sub-sheet read alone): cross_domain_signals LD1_~{INT} needs_level_shifter False -> True; net pins U8 ~{INT} input, U9 (PTN5110) ~{FAULT} open_collector, R? pull-up. Root hardware_sbc_kimchi_micro.kicad_sch has the same net with R70 and stays False at base and tip. git4dcc __unnamed_1: wrong: git4dcc/RTB_C12/C12rcm.kicad_sch (U? x3 LM393, R? x8) __unnamed_1 needs_level_shifter True -> False; the annotated twin git4dcc/RTB_C12@40755e6/C12rcm.kicad_sch (U4 LM393 open_collector, R19 3.3k to 3.3V, U1 74AHC1G08 input) flips the same way True -> False with identical power_domains ['3.3V','Vrcm']. The flip is the shared open-drain rule (KH-1036/1045), and the U? copy reads the same as the annotated copy: the outcome is right (review-M1 F13 calls the sibling RCM.pol flip right), not a duplicate-reference effect. phodina/openwrt-one: confirmed: phodina/openwrt-one OpenWrt_ONE.kicad_sch (17 distinct U? parts incl. SY6280AAC, CH224K): PP-DET 'schematic:PP-DET-u' base 'Power path U? (SY6280AAC) [load_switch]' input_rail __unnamed_665 -> tip 'Power path U? (CH224K) [usb_pd_controller]'; power_sequencing_validation.power_tree 2 entries -> 1 (the U? load_switch source entry gone, remaining entry source UP? rail EN_1V8). MaxTails U? PP-DET: wrong: aethersis/MaxTails MaxTails.kicad_sch: U? = LSM6DS3TR-C, CH340T, CH224K, ESP32-PICO-V3, MT2492 (in that order). Tip adds PP-DET 'Power path U? (CH224K) [usb_pd_controller]' with cc_nets [] and vbus_net null, although nets CC1 / CC2 carry U? pins 7 / 6; the sub-sheet usbPD.kicad_sch (one U?, CH224K) gives cc_nets [CC1, CC2], vbus_net __unnamed_2. power.kicad_sch (U? MT2492 alone) has no PP-DET. The record is a real CH224K; the U? lookup resolves to the last U? (MT2492), so its pin data are lost (task-25 review: 'true but incomplete'). PatinhoFeio #FLG: confirmed: ArqueologiaDigital/PatinhoFeio_KICAD patinhofeio.kicad_sch, net VCC pin_to_pin record: 25 pairs at tip (base: no VCC flag pairs); the odd pair is ['#FLG011.1', '#FLG013.1']. Source: no '#FLG?' anywhere in the project; '#FLG011' is placed in CT3-6/CT3-6.kicad_sch and CCE-2/CCE-2.kicad_sch, each with two instance references '#FLG011' (sheets used twice), so the duplicates are annotated alike. The 24/25 match against KiCad is from D/reports/task-13-report.md (not re-run). BeeMS U? x20: confirmed: D/oracle-scripts/E1/cmp1308.json: Gregification/BeeMS (+@020894b) NSI5030 U? pins 1/2/3 in root files Cell Balancing testing and W5500 testing: ours 20 warnings, KiCad 0 on those pins (sub-sheet common designs: ours 10, KiCad 23). At the gate both files keep 21 pwr_flag_warnings on U?-pin nets, base = tip. stensgrind R? 120 ohm terminator: confirmed: Deltaphish/stensgrind stensgrind_pcb_right.kicad_sch (R? = 100k x4, 120): differential_pairs CAN+/CAN- termination base 5 R? entries all ohms 100000 (issue 'CAN termination is 100000.0 ohm') -> tip [R? value 120 ohms 120.0], observation 'CAN 120 ohm termination present'. Other path still colliding: the tip's new bus_analysis.can placeholder ('CAN', transceiver U?) has termination None, and _detect_can_buses reads parsed_values[ref] (net_analysis.py:1282). 1vers1on 15 LC-DET: wrong: D/runs/task-39/handcheck.md K1/K2: the 15 duplicated-reference LC-DET removals sit on units with L? / C?, two C2, three C34, two C30, e.g. Sierra-Lobo/mainboard-hardware revC-fm_Power.kicad_sch LC-DET 3 -> 0 and bitfieldaudio/otto-hardware KiCad_AuxBoard_MCU.sch 1 -> 0 (gate std); task-39-review.md:59 confirms them on those two units. 1vers1on/ht's own pre-existing item is different: the board ground merged into +5V (rf.kicad_sch +15 / -95 LC-DET, the 15 adds naming +5V); its only duplicate refs are ICs (U19, U26, U45). The addendum merged the ledger line 'pre-existing: 1vers1on/ht ground read as +5V ..., duplicated refs move 15 records'. **Correction:** not duplicate-reference cases: git4dcc __unnamed_1; MaxTails U? PP-DET; 1vers1on 15 LC-DET (details above).

**2026-12-08 addendum (Wave 12d-2, `kh-filings-wave12d-2.md` C17):** unannotated / duplicate references met in 12d-2: 86 IPA `decoupling_caps_by_rail` entries / 13 u still list an unfitted `C?` because a fitted part shares the reference (IUEngineering gardenLightsRGBW `LEDmodule` / `power`); chinesejacklee 3dprintPCB ESP_Speaker rev2 / rev_2 / rev_3 VD-DET R3 / R4 (fitted and unfitted R3); CalebJM04 Drone-Research-PDB `Cboot` ×3 (KH-1363); a Sierra-Lobo `~{CE}` dependency (Task 27 review: duplicate-reference artefact). (C17)
  Harness check (`02768499`): Gate tip, every unit: ic_pin_analysis decoupling_caps_by_rail entries naming a reference that has an unfitted instance = 86 / 13 u, all 86 with a fitted part of the same reference (IUEngineering gardenLightsRGBW LEDmodule 4 / power 2, chatelao xDuinoRail-Debug 28, aethersis MaxTails 14 + 2, Kalapaja Kampela 7, git4dcc RTB_C11 7 + 7, ...; base 9,582 / 543 u). chinesejacklee 3dprintPCB ESP_Speaker rev2_rev_2 / rev_2 / rev_3 `2row_esp` VD-DET R3/R4 with R3 both 10k DNP and 560 fitted. CalebJM04 PDB_PDB three `Cboot` parts (see C1). Sierra-Lobo mainboard-hardware revC-fm_Power U11 `~{CE}` controlled via R32 (U11 and R32 annotated more than once, per the task-27 review).

**2026-12-11 addendum (Wave 12d-3, `kh-filings-wave12d-3.md` C4):** (unannotated duplicate references, 3.1): (a) phodina openwrt-one `OpenWrt_ONE`: 30 ICs share `U?`; `get_unique_ics` keeps the last (Value-unfitted), so a merged DO-DET, PP-001 ×2 and PU-001 ×1 go for a duplicate-reference reason (Task 4 M2, L80); (b) jonaheinke new_dac_old_design U5 PP-001 (LDOO) leaves because a fitted PCM5102A and a DNP CS4349 share the reference (L188); (c) ziteh moco-oi401_driver: 9 `R?` parts, a fitted 330R read as a pull-up adds a +10,000 µA sleep path (known-false, L223); (d) BeeMS (Cell Balancing testing, W5500 testing, common designs; ×2 with BeeMS@020894b): 22 parts share `U?`, the merged record gives a placeholder `CAN U?` with `nets []` "No CAN termination" (+6 CAN results with `nets []`; Task 26 report); (e) Task 32: two empty-Value parts sharing a reference with different symbols both get the first one's symbol in CD-DET (re-review of Task 32, deferred); (f) records only: the Bitraxis hand-check note of Task 17 was wrong (a second part also labelled R2); (g) from KH-1446 (closes): CalebJM04 Drone-Research-PDB `PDB_PDB` U5.18 (HB) keeps its PP-001 because three parts share the reference `Cboot`, so the bootstrap capacitor is hidden; Javezki `power.kicad_sch` `/Buck/SW` loses PP-001 + RS-001 through the other sheet copy's duplicated C4 / U1 (right in substance; the `_far_nets` 2-pin guard cannot catch a duplicated 2-pin part; comment reworded in fix-wave B3, `0798a02a`). (C4) [harness note: Optional for (g): the single-sheet Javezki Buck.kicad_sch / 5VBuck.kicad_sch lose the same PP-001 + RS-001 pair with no duplicate, so only the path in power.kicad_sch goes through the duplicated C4 / U1; the removal itself is the switch-node rule.]
  Harness check (`16113275`): Target open (ISSUES.md:4784), same mechanism (reference-keyed context, last wins: detector_helpers.py:300-306 get_unique_ics). (a) phodina/openwrt-one OpenWrt_ONE.kicad_sch: 30 components with ref U?, all typed ic; the last is 'N~{C}XT25F16BDFIGT', is_fitted False at the tip (has_nofit_value reads the overbar markup as 'NC XT25F16...'); units.jsonl disappeared = DO-DET 1 + PP-001 2 (AVDD18_XTAL, VCC) + PU-001 1 (HW_RSTN). (b) jonaheinke/dac kicad_new_dac_old_design: two U5 (PCM5102A fitted, CS4349 dnp True); PP-001 U5.18 (LDOO) disappears. (c) ziteh/moco hardware_moco-oi401_driver: 9 R? parts; sleep_current_audit null at base -> tip +3.3V path R? 330R pull_up 10,000 uA. (d) Gregification/BeeMS (+@020894b) Cell Balancing testing / W5500 testing / common designs: protocol_compliance CAN result nets [] 'No CAN termination' 0 -> 1 each = +6; bus_analysis CAN entry transceiver 'U?' device value IPD70R; U? count 22 (BeeMS) / 19 (@020894b). (g) CalebJM04 PDB_PDB U5.18 (HB) PP-001 at base and tip, three parts named Cboot (100nF, 08053C104KAT2A, 470nF); Javezki 4-8-in-power power.kicad_sch: C4 and U1 each twice (two Buck sheet instances), PP-001 U1.8 (PH) + RS-001 SW disappear on /Buck/SW and /Buck#2/SW. (e), (f) records only, not checked.

**2026-12-11 addendum (harness, KH-1358 close check):** the `U?` oscillator duplicates keep an oscillator type through the merged reference: BeeEvolved bm1370 ×2, starshipraider pmod-prbs ×1, base = tip.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** two parts with one reference (`U?`) share one pin table (Filip83 BuildingBlocks: BQ25703ARSN and STUSB4500; `kicad_types.py:143`, `:226`). DC-DET, DO-DET and LA-AUD then depend on net order on 4 units (Prime Mover V1.2, V1.3, V1.4 and ERFSEDS VRB; from the product, not repeated).

### KH-474: `lifecycle_audit.py` output carries no `diagnostics` key — the seventh JSON producer is outside the round-8 envelope rule

**Severity:** LOW (consistency: every analyzer envelope and the SPICE report gained `diagnostics: []`; a reader that keys on it sees `lifecycle_audit` as pre-v3)
**File:** `skills/kicad/scripts/lifecycle_audit.py` (no `diagnostics` anywhere in the file at `a0df172`; it is not one of the six `--schema` envelopes)
**Discovered:** 2026-10-24, v3 round-8 handoff §11

**Fix direction:** add `diagnostics: []` after its `compat`-equivalent block and route its guarded sites through `kicad_core.diagnostics.record`; additive, harness `--schema`/contract tests gain one key. Closes together with KH-464 (missing-input traceback) if the file is touched once.

### KH-470: thermal findings carry both `title` and `summary` built from identical expressions — the twin that B2 removed from EMC

**Severity:** LOW (shape consistency; every other analyzer emits `summary` only after round 8)
**File:** `skills/kicad/scripts/analyze_thermal.py:534/547`, `:559/573`, `:585/…` (each TS-* finding sets `title` and `summary` from the same f-string)
**Discovered:** 2026-10-24, v3 round-8 handoff §11

**Fix direction:** drop `title` (readers already use `kicad_core.render.summary_or_title`); a budgeted class `thermal /findings/*/title removed` + the `top_issues` copies, same predicate shape as B2 (corpus: 16,083 thermal units). Harness: the `_thermal` contract tests that read `title` move to `summary`.

#### Addendum to KH-470 (thermal `title` + `summary` twin)
**Added:** 2026-10-25, external audit round 1 (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R11-F8)
`analyze_thermal.format_text_report` (`:841,862-866,894`) still indexes `finding['title']`. A summary-only finding (as `make_finding` builds TJ-001, `lookup_detectors.py:351-370`) raises `KeyError: 'title'`. Dropping `title` here before KH-570 lands would break the thermal `--text` report on every unit with a finding. Order: KH-570 first.

### KH-469: `SWITCHING_EFFICIENCY` — the `buck` / `boost` / `buck-boost` keys never match, the schematic detector carries a different efficiency table, and `ic_with_internal_regulator` parts are costed as 85 %-efficient switchers

**Severity:** LOW (thermal `switching_reg` dissipation is `pdiss_confidence: heuristic` either way; the effect is that the thermal report and the schematic report disagree on the same regulator's dissipation, and the per-topology refinement the table promises never happens)
**Placement:** v3.0.4, wave 12f
**File:** `skills/kicad/scripts/analyze_thermal.py:53` (`SWITCHING_EFFICIENCY`, read at `:281` via `SWITCHING_EFFICIENCY.get(topology, 0.85)` where `topology` is `detect_power_regulators`' `topology` field); `skills/kicad/scripts/signal_detectors.py:2223-2245` (inline `efficiency = 0.85 / 0.80 / 0.78` by `sub_topology`, unregistered literals); `:259-260` (the `("ldo", "linear", "")` skip list)
**Discovered:** 2026-10-23, Checklist 11b (constants registry CONST-393, critical-risk) at product `0490c49`

**Symptom:** `detect_power_regulators` emits `topology` only as `LDO`, `switching`,
`charge_pump`, `ic_with_internal_regulator` or `unknown` (corpus: 7,684 / 3,777 / 46 /
1,410 / 881 findings); the buck / boost / buck-boost distinction lives in
`power_dissipation.sub_topology`, which `analyze_thermal` never reads. So the thermal
table's `buck` 0.87 / `boost` 0.85 / `buck-boost` 0.83 entries are dead and every corpus
`switching_reg` dissipation uses the generic 85 % (432 occurrences, no other value).
Meanwhile the schematic detector costs the same regulator with its own inline table
(buck 0.85 / boost 0.80 / buck-boost 0.78; corpus 636 / 85 / 12 units) and a different
current estimate (output-capacitance proxy vs the thermal pass's `power_budget` rail
load): on the 45 corpus regulators that carry both numbers the thermal estimate is 0.1×
to 2.4× the schematic one. Two further riders: (a) `ic_with_internal_regulator` is not in
the thermal skip list, so 10 corpus "regulators" of that kind (MCU/SoC internal LDOs)
are given a switching-regulator dissipation at 85 %; `charge_pump` and `unknown` fall
through the same way when they have a vout and a rail load; (b) the `0.85` literal in the
`.get()` default duplicates the `switching` entry.

**Fix direction:** one shared efficiency table in `kicad_core` (shared-tables pattern,
as KH-467/468) with a cited basis per topology, read by both the schematic
`power_dissipation` block and `analyze_thermal`; thermal should consume the schematic's
`sub_topology` (or its `power_dissipation` block outright, as it already does for LDOs)
instead of recomputing; skip `charge_pump` / `ic_with_internal_regulator` / `unknown` with
a named `skipped` reason. Harness: the registry keeps the generic `switching` 85 %
verified as an engineering default (sources on CONST-393); the three dead keys stay
unverified until the tables are unified; gate budget at the fixing round = every
`switching_reg` thermal finding whose regulator has a non-buck `sub_topology` plus the 10
internal-regulator units.

**Addendum 2026-12-22 (v3.0.4 rulings handoff):** `125b0a02` costs regulators at the power-budget load; reusing the schematic `power_dissipation` block would undo it, so take only `sub_topology` / efficiency from the schematic. 603 TH-DET change efficiency, 32 move to skipped.

### KH-447: `analyze_schematic.py` exceeds the 120 s cap on two hierarchical root sheets (was three; LT3514 resolved 2026-10-24) (standard profile, `--no-hierarchy`)

**Severity:** MEDIUM (the only standard-profile timeouts in 149,629 baseline units; the sheets are small)
**Placement:** v3.0.4, wave 12e
**File:** `skills/kicad/scripts/analyze_schematic.py` (hot path not yet profiled — sheet-instance expansion / net classification are the candidates; `cristobalcuevas/Kicad` LT3514 is the smallest repro)
**Discovered:** 2026-10-15, v3 baseline at `6a91aaa` (both sides time out identically; ledgered in `reference/baseline_debts/6a91aaa.json` `timeout_units`; filed at the round-2 reply per the maintainer's ruling Q3 — gate debt is not triage)

**Symptom:** three root sheets time out at 120.1–121.6 s on both slots of the
A/A and of every gate since:

| unit | symbols | sheet instances | wires | bytes |
|---|---|---|---|---|
| `AlexColello/discrete-nes` `boards/ram/ram.kicad_sch` | 69 | 20 | 239 | 158,905 |
| `AlexColello/discrete-nes` `boards/ram/row_group.kicad_sch` | 48 | 8 | 81 | 207,655 |
| `cristobalcuevas/Kicad` `LT3514/LT3514.kicad_sch` | 0 | 5 | 7 | 17,477 |

A 17 KB root with zero symbols and five sub-sheets exceeding 120 s rules out
detector cost; the sheet-instance / sub-sheet path is the suspect. Downstream
emc/thermal/cross units are `dependency_missing` skips (9 in the baseline census).

**Fix direction:** profile LT3514 first (`--no-hierarchy` is already on in the
standard profile, so the hierarchy builder is not the whole story). A fixed unit
stops being `both_failed` and becomes a compared pair — a round delta under
ruling Q3 — so the fix belongs in an output-changing round with these three
units named in its budget.

**Addendum 2026-10-16 (round-5 full-chain gate):** the cap hides a memory
blow-up, not just a slow path. Under the full-chain profile's 600 s cap both
sides of LT3514 were SIGKILLed (exit -9) at ~403 / ~420 s with 32 workers
running — the host OOM killer, not the harness. A standalone run of the
`6a91aaa` product under a 20 GB address-space rlimit dies with `MemoryError`
at 76.6 s with 19.5 GB resident, in `parse_all_sheets` at the
`lbl["name"] = lbl["_hier_ns"] + "/" + lbl["name"]` line (hierarchical-label
namespace expansion grows without bound on this five-sub-sheet root); RSS
climbs ~150–250 MB/s from the start (2.0 GB at 20 s). So every standard-profile
gate already runs each of these three units up to ~20–30 GB before the 120 s
cap fires, and any profile with a longer cap OOMs the box at 32 jobs
(TH-071). Severity stays MEDIUM but the fix is now a correctness/safety item:
bound the namespace expansion. Evidence `results/v3_round5_gate_aux/debt_measure/`.

**Addendum 2026-10-24 (v3 round 9b, `2498831..07b7fb1`): LT3514 RESOLVED; the two
discrete-nes roots stay open.** The LT3514 root sheet lists ITSELF as a sub-sheet, so the
memory blow-up in the 2026-10-16 addendum was unbounded self-recursion in `parse_all_sheets`,
not a slow path. `c6f4807`'s recursion guard skips the recursive instance with one
`diagnostics` record (`schematic.hierarchy.parse_all_sheets`, `ValueError: sheet file
LT3514.kicad_sch includes its own ancestor LT3514.kicad_sch`, effect `recursive sheet
skipped`): direct run under `ulimit -v 8000000`, `--no-hierarchy`, `PYTHONHASHSEED=0` →
`2498831` MemoryError rc 1 at ~44 s; `07b7fb1` rc 0 in 0.09 s, 25 components, 28 findings
(`tools/tests/test_schematic_input_guards.py::test_self_referencing_sheet_terminates_with_one_diagnostic`
+ `test_mutual_recursion_terminates_with_one_diagnostic`). In the 9b standard gate the unit is
a `WARN baseline failed; not comparable` (not `both_failed`), and its three downstream
emc / thermal / cross units stay `dependency_missing` (Phase B needs both schematic sides OK)
— these four are the LT3514 half of the gate's declared movements. The ledger
`crash_units` / `timeout_units` entries for LT3514 retire at the `07b7fb1` re-baseline; the
unit becomes a compared pair from the next round on and gains corpus assertions at the next
relock. `AlexColello/discrete-nes` `ram` / `row_group` are acyclic deep fan-out
(16 × 8 × 16 sheet instances) and still exit 124 at 120 s on both sides (the maintainer's
`round9b-units/` measurement + the 9b gate) — the remaining item; severity stays as filed.

**Addendum 2026-11-07 (v3.0.2 Wave 11b-1, `727d0ab3..f53d107e`):** each sheet file is now parsed once per design (row.kicad_sch 36.8 → 6.6 s; row_group `parse_all_sheets` 295 → 30 s). Both remaining units still time out in the Wave 11b-1 gate (ram 120.1 / 120.1 s, row_group 120.1 / 122.1 s), for two other causes now filed: KH-1027 (`connected_to` output growth, row_group) and KH-1028 (quadratic instance resolution, ram). Stays PARTIAL. Harness: row_group now reaches serialization inside the cap and can pass 8 GB RSS; the standard profile has no per-unit memory ceiling.

**Addendum (2026-12-25, v3.0.4 Wave 12e, `bd61b912`):** PARTIAL (`839c408f`). **`row_group` finishes:** 85.3 s and 260 MB under gate load, where the baseline timed out at 120 s, so that half is closed. **Open:** `ram`, which still times out on both sides (v3.0.5). More quadratic paths behind it: `neighbor_components` (`ic_analysis.py:508-535`), the `get_net_neighbors` walk per pin (`:327-338`), the resistor pairs in `detect_voltage_dividers` (`signal_detectors.py:293-303`).

### KH-355: regulator FB-pin selection is first-match over dict order — arbitrary channel on multi-channel regulators

**Severity:** LOW
**File:** `skills/kicad/scripts/signal_detectors.py:1603-1610`
**Discovered:** 2026-07-16 (v2.1 gate adjudication, Siegmundshof93/kicadPCBs)

**Symptom:** `for pname ... in ic_pins.items(): if pn_parts & {"FB","VFB","ADJ","VADJ"}: if not fb_pin: fb_pin = ...`
picks the first FB/ADJ-named pin in dict insertion order. On dual-channel
regulators (e.g. U4 with ADJ1/ADJ2 on Siegmundshof93 power_management),
only one channel is analyzed and WHICH one depends on net-map enumeration
order: f50aa6e's pwr_flag point registration flipped the pick from ADJ1
(divider on __unnamed_0 → heuristic Vout=1.62V seeding rail_voltages) to
ADJ2 (+1V2, no divider → no estimate). Neither pick is wrong per se, but
the output is order-coupled and single-channel.

**Impact:** DO-DET regulator Vout estimates (and their rail_voltages
seeding) appear/disappear across otherwise-unrelated topology changes;
multi-channel regulators only ever get one channel estimated.

**Fix sketch:** iterate FB/ADJ pins deterministically (sorted) and/or
analyze each channel's divider independently.

---

**Addendum 2026-11-07 (v3.0.2 Wave 11b-1, candidate `f53d107e`, partly fixed by de3fb6e1, a6ab651a, d8c3281d):** fixed: all FB pins are collected; the one whose divider tops out on the output rail, or that ties straight to it, sets the estimate (`signal_detectors.py:1741-1761`, `:2108-2117`). Still open: the output rail itself still follows pin order (first SW pin `:1746-1748`, last VOUT `:1754-1755`), so which channel of a TPS62410-class part is estimated depends on `ic_pins` order, and only one channel is estimated. The fixed half is gated in the Wave 11b-1 gate (results/v302_w11b1_gate*).

**2026-11-17 addendum (Wave 12b handoff, `kh-filings-wave12b.md` section C):** (stays 3.1): STPMIC1 (joeperri95 ×2) now carries `sw_net` from VLX1 while `output_rail` comes from VOUT4.

### KH-430: thermal package table lacks SOT-563, and the analyzer ignores the extraction's RθJA (142.7 vs default 150 °C/W)

**Severity:** LOW (Tj estimates on SOT-563 parts fall back to a default even when the datasheet extraction carries the real θJA)
**Placement:** v3.0.4, wave 12f
**File:** `skills/thermal/scripts/analyze_thermal.py` (package table; θJA source precedence)
**Discovered:** 2026-10-05, SacMap rev2 run-8 fresh-agent soak on 9fbbb26 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/8/REVIEW-2026-10-05.md`, Appendix B); filed by the harness 2026-10-06

**Symptom:** SacMap U2 (SOT-563) is assessed with the 150 °C/W default; the cached extraction has `theta_ja = 142.7`.

**Fix direction:** add SOT-563 (and the SOT-363/SC-70 family) to the package table; when a trusted extraction provides θJA use it ahead of the table and mark `evidence_source: datasheet`.

**Gate budget (when fixed):** TH-DET/TS-00x content on SOT-563 boards and on boards with extracted θJA (corpus: ≈0 extractions).

**2026-11-08 (v3.0.2 Wave 11b-2 gate, candidate `6138b126`; product slug `KH-new-thermal-ipc-sot-names`, survey E10):** M3 fixed `SOT223` / `SOT23` without a hyphen (KH-978). The table still has no SOT-563 / SOT-583 row, and the SOT-363 / SC-70 / SOT-89 rows need the hyphen. Probe of `_classify_package` (`analyze_thermal.py:130-147`, table `:71-118`):
- `unknown` (150 °C/W default): `SOT-563`, `SOT-583`, IPC `SOT95P280X145-5N`, `SOT65P210X110-6N`, `SOT230P700X180-4N`, `SOT89`, `SOT363`, `SC70-6`, `SOT-323`, `SOT-353`, `SOT-666`, `SOT-723`, `SOT-883`, `SOT-1123`, `SOT-457`, `SOT-886`.
- Correctly classified: `SOT-89-3`, `SOT-363_SC-70-6`, `SOT-23-6`, `SOT-223-3_TabPin2`.

Fix as listed, with optional hyphens and IPC body codes. The extraction θJA half is unchanged.

**Addendum 2026-11-15 (SacMap rev2 soak runs 12 + 13, v3.0.2 `2c645996`, code read at `365aea94`):** still present. A second SacMap part: U3 TPS61023 (SOT-563) reads package unknown, 150 °C/W default, although a cached extraction exists (`analyze_thermal.py:422-436`, `:131-147`: package and RθJA come from the footprint library string only). The `**File:**` line above should read `skills/kicad/scripts/analyze_thermal.py`. Tj max half: KH-1042.

**Addendum (harness, 2026-12-20, v3.0.3 tag `84dd153f`):** from the product's v3.0.3 soak candidates (`12k/soak-14-15.md` item 6). Still present. The sacmap-rev2 board is not on the harness box and was not re-run; the evidence comes from code reads and corpus copies.
- The package table (`skills/kicad/scripts/analyze_thermal.py:74-123`) has no SOT-563 / DRL row: `_classify_package` returns ('unknown', 150.0) for `SOT-563` and `Texas_DRL0006A`.
- The cache reader (`:177-214`) reads only Tj max and the maximum operating temperature.
- The cached θJA reaches only TJ-001 (`lookup_detectors.py:311-344`).
- TI SLVSF14B p4 §6.4 gives TPS61023 RθJA 142.7 °C/W.

### KH-431: `lifecycle_audit` findings carry no `finding_id` (40/40) and the script has no `--analysis-dir`; not in the analysis manifest (LC-007 still emitted by the schematic analyzer)

**Severity:** LOW-MEDIUM (Layer 2 merge keys on `finding_id`; lifecycle is the one analyzer outside the manifest/cache contract)
**File:** `skills/kicad/scripts/lifecycle_audit.py`
**Discovered:** 2026-10-05, SacMap rev2 run-8 fresh-agent soak on 9fbbb26 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/8/REVIEW-2026-10-05.md`, Appendix B); filed by the harness 2026-10-06

**Symptom:** every lifecycle finding on the soak board lacks `finding_id`; the script cannot write into `analysis/`; `analysis_manifest` has no lifecycle entry while `analyze_schematic` still emits LC-007 itself.

**Fix direction:** route findings through `finding_schema.assign_finding_ids('lifecycle', …)`, add `--analysis-dir` + manifest registration like the other analyzers, and decide the LC-007 ownership (one emitter).

**Gate budget (when fixed):** additive `finding_id` on every lifecycle finding; LC-007 single-source.

**Rider (2026-10-22, soak run 9):** the manifest's `outputs` also never lists `drc.json`, `erc.json`, `parasitics.json` or `fab_release_gate.json` written into the run folder, and `LC-007` "Lifecycle audit not run — --lifecycle flag not passed" remains in `schematic.json` after the standalone `lifecycle_audit.py` wrote `<run>/lifecycle.json`. Same fix family: register side outputs; drop LC-007 when `lifecycle.json` exists for the current run.

### KH-434: PD-001 is silent when evaluated with no peaks — no `checks_run`-style line in `category_summary`

**Severity:** LOW (observability: a board with zero PDN peaks is indistinguishable from a board where the PDN check did not run)
**Placement:** v3.0.4, wave 12g
**File:** `skills/emc/scripts/emc_rules.py` (PD-001 / `category_summary`)
**Discovered:** 2026-10-05, SacMap rev2 run-8 fresh-agent soak on 9fbbb26 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/8/REVIEW-2026-10-05.md`, Appendix B); filed by the harness 2026-10-06

**Symptom:** SacMap's EMC output has no PDN entry at all; nothing says the check ran and found 0 peaks.

**Fix direction:** emit a `category_summary.pdn` (or `checks_run`) record with `peaks_total: 0` when the check runs and finds nothing, matching the `checks_run` convention in cross_analysis.

**Gate budget (when fixed):** additive `category_summary` entry on every EMC unit with a PDN evaluation.

### KH-438: `datasheet_verification.findings` entries with null `rule_id` / `summary`

**Severity:** LOW (schema hygiene; Layer 2 merge and the harness differ skip null-rule findings)
**File:** `skills/kicad/scripts/analyze_schematic.py` (`datasheet_verification` section builder)
**Discovered:** 2026-10-05, SacMap rev2 run-8 fresh-agent soak on 9fbbb26 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/8/REVIEW-2026-10-05.md`, Appendix B); filed by the harness 2026-10-06

**Symptom:** entries in `datasheet_verification.findings` carry `rule_id: null`, `summary: null`.

**Fix direction:** route them through `make_finding` with a DV-00x rule and a summary; or drop the section's pseudo-findings into `assessments`.

**Gate budget (when fixed):** additive rule ids on extraction-bearing projects (corpus ≈0).

### KH-439: sleep audit: U3 note "can be disabled via EN" next to `always-on`; 15 µA Iq placeholder vs 20 µA datasheet; `+BATT` assumed 3.7 V on a 2×AA board; MCU deep-sleep current absent

**Severity:** LOW (KH-374 rider — four accounting gaps in one section on the soak board)
**Placement:** v3.0.4, wave 13c
**File:** `skills/kicad/scripts/analyze_schematic.py` (`sleep_current_audit`)
**Discovered:** 2026-10-05, SacMap rev2 run-8 fresh-agent soak on 9fbbb26 (`~/Projects/sandbox/Old-Reviews/sacmap-rev2/8/REVIEW-2026-10-05.md`, Appendix B); filed by the harness 2026-10-06

**Symptom:** contradictory EN note vs always-on classification; regulator Iq from a placeholder rather than the trusted extraction; battery chemistry inferred as Li-ion for a 2×AA pack (3.0 V nominal); the MCU's deep-sleep current is not an entry at all.

**Fix direction:** (1) EN-disable note only when the rail is not always-on; (2) prefer extraction `iq` when trusted; (3) infer battery voltage from the battery symbol/value (`2xAA`, `AAA`, `18650`) with a stated assumption otherwise; (4) add MCU deep-sleep from the extraction or the MCU family table.

**Gate budget (when fixed):** `sleep_current_audit` content on battery boards (KH-374 class population).

#### Addendum to KH-439 (sleep audit realism)
**Added:** 2026-10-25, external audit round 1 (`docs/audit/02-v3-kicad-code/findings/VERIFICATION.md` kc/R4-F4)
`skills/kicad/scripts/schematic/system_analyses.py:604-607` (`analyze_sleep_current`): every `led_indicator` gets `realistic_uA = 0.0` ("LEDs are typically GPIO-controlled"), so a hardwired power LED vanishes from `realistic_total_uA` and its observation. It still counts in `always_on_uA` / `total_estimated_sleep_uA` (`:647-655`). Fix with item (1): zero only LEDs driven from a GPIO / switched net. No consumer outside the module.

**2026-11-19 addendum (Wave 12c, stays open):** Items (1), (3), (5) fixed in Wave 12c (`8d4e9ea4`, `46347a19`, `607a261c`); items (2) and (4) → 3.1 (B-7).
  Harness check (`ea5f7fd1`): (1) system_analyses.py:727-735: an always-on regulator with an EN pin now reads 'estimated Iq (always-on, EN not switched)'. (3) _battery_value_voltage :270: 2xAA 3.0 V, 3xAA 4.5, AAA 1.5, 18650 3.7, CR2032 3.0, 2S 7.4, 9V 9.0; 'BATT' gives None, so the 3.7 V default applies. (5) addendum :566 / :709-719: an LED is hardwired only if its far side is ground and neither the LED nor its resistor is DNP / off-board; only non-hardwired LEDs get realistic 0. Items (2) Iq from extraction and (4) MCU deep-sleep go to 3.1 by RULINGS-12c D (B-7 / as planned).

**2026-11-19 addendum (Wave 12c filing `sleep-audit-en-reading`, `kh-filings-wave12c.md` B item 38, folded in by the harness as a duplicate):** Symptom: the sleep audit's EN-pin list (`EN, ENABLE, ON/OFF, ON, SHDN, CE`) is narrower than sequencing's (`~{EN}`, `~{SHDN}`, `EN<n>`, `CHIP_ENABLE`): 97 `regulator_iq` entries read "can be disabled via EN" beside "always-on, no EN pin detected" (136 at base). A regulator whose EN is tied to ground keeps sleep `likely_state` "always-on" (42 notes). An EN tied straight to a non-power-named VIN stays controlled (`supply_nets` could serve it). Evidence: `X/task-27-report.md` concerns 2-3; ledger Task 27.
  Harness check (`ea5f7fd1`): Count over D/corpus-tip-ea5f7fd: 109 regulator_iq entries have has_enable_pin False, note 'estimated Iq (always-on, no EN pin detected)' and likely_state 'can be disabled via EN' with realistic_uA 0.0 (e.g. LT3467A U801, U1401). That is KH-439 item (1)'s symptom (contradictory EN note vs always-on), which fixes-wave12c row 27/28 marks fixed by 8d4e9ea4. File as a KH-439 addendum and treat KH-439 item (1) as partial: 109 regulator_iq entries (not 97) at ea5f7fd1 still pair 'always-on, no EN pin detected' with 'can be disabled via EN' because the sleep EN list (EN, ENABLE, ON/OFF, ON, SHDN, CE) is narrower than sequencing's (~{EN}, ~{SHDN}, EN<n>, CHIP_ENABLE); plus the EN-tied-to-ground (42 notes) and EN-tied-to-non-power-VIN cases.

**2026-12-08 addendum (Wave 12d-2 filing `power-seq-en-on-own-input-rail`, `kh-filings-wave12d-2.md` B item 39, folded in by the harness as a duplicate):**
 - Severity: LOW (info fields; the sleep audit understates).
 - Symptom: `analyze_power_sequencing` reads an EN tied to the regulator's own unnamed input rail as `controlled` (`schematic/system_analyses.py` ~:2003 `elif is_power_net(en_net):`; `supply_nets` is used only for a pull resistor's far end), while Task 27(b) taught PU-001 the same net is a supply. CapnKernel openkayo `power.kicad_sch` and `openkayo.kicad_sch` VR1 LMR38020 (EN on `VIN+`): `en_source: controlled`, and the sleep audit calls the +5V divider R16 / R11 "rail disabled during sleep" (40.03 → 0 µA). Reach: 337 dependencies / 270 u at the tip vs 361 at base read an EN on a regulator rail as controlled / floating (22,654-unit partial run); only the 2 openkayo records are new.
 - Fix direction: `elif is_power_net(en_net) or en_net in supply_nets:`; needs its own A/B (~300 units' power_sequencing and sleep fields).
 - Wave: v3.0.4 (was 12d-3 or 3.1).
  Harness check (`02768499`): Reproduces. Code at the tip: schematic/system_analyses.py:2003 `elif is_power_net(en_net):`; supply_nets (:1949) is read only for a pull resistor's far end (:2044). CapnKernel/openkayo power.kicad_sch and openkayo.kicad_sch: VR1 LMR38020 EN on VIN+ has no dependency at base -> en_source 'controlled' (en_driven_by C7/C27/D1/C17/C2) at the tip; power.kicad_sch sleep audit +5V R16/R11 divider realistic 40.03 -> 0.0 uA ('rail disabled during sleep'), +5V total 40.03 -> 90.03 uA with VR1 Iq 'can be disabled via EN'. Corpus walk (dependency whose en_net is a PR-DET input/output rail, en_source controlled / floating): base 689 / 501 u -> tip 665 / 499 u; new at the tip: only the 2 openkayo records (matches). The 361 / 337 figures come from a 22,654-unit partial run. Already filed: open KH-439's 2026-11-19 addendum (the folded Wave 12c `sleep-audit-en-reading`) says 'An EN tied straight to a non-power-named VIN stays controlled (`supply_nets` could serve it)' - same function, same symptom, same fix. The product's 'not KH-439' note in kh-filings refers to sleep-audit-unfitted-regulators, not this item. Note: Addendum to KH-439 (or split that clause out of KH-439, a soak-board grab bag, into its own KH and cross-reference): 'analyze_power_sequencing (schematic/system_analyses.py:2003) tests only is_power_net(en_net), not supply_nets (:1949): openkayo VR1 LMR38020 EN on VIN+ reads controlled (2 records, new at 02768499 via Task 2's retype) and the sleep audit zeroes the +5V R16 / R11 divider (40.03 -> 0 uA). Corpus 665 dependencies / 499 u at the tip (689 / 501 u at base) read an EN on a regulator rail as controlled / floating. Fix: `elif is_power_net(en_net) or en_net in supply_nets:` with its own A/B.' Wave: pick one target (12d-3 or 3.1); 'or' is not a placement.

**2026-12-11 addendum (Wave 12d-3, `kh-filings-wave12d-3.md` C17):** (sleep audit): cross-note only: a charger CE pin is not an output enable (`charger-ce-does-not-gate-output`, A1). (C17)
  Harness check (`16113275`): Target open (ISSUES.md:5043). The sleep audit counts a pin named CE as an enable that can disable the rail: schematic/system_analyses.py:651 and :697 ('EN', 'ENABLE', 'ON/OFF', 'ON', 'SHDN', 'CE'), :732 likely_state 'can be disabled via EN'. A charger's CE does not gate its output, so the cross-note to A1 fits.

**2026-12-11 addendum (harness; KH-1306 (e) moves here as KH-1306 closes):** a P-FET or diode on a switched rail is read as always conducting: IoT12 D5 on `24V_SWITCHED`, Speaker-PCB D1 on `24VSW`, base = tip; the same sleep-audit function, and this KH's fixed item (5) left out switched rails.
  Harness check (`16113275`): (a) fixed: tip probe of kicad_core/classify.py:43 is_active_low_enable: CE on BQ25628 / BQ25629 / BQ25628E and EN on XL7015 / XL1509 True; EN on TPS62130 and CE on BQ24073 False. (b) fixed: danieltyukov owltunes hardware_owl-mainboard_power U101 BQ24073 reads ~{CE} always_on (GND) at base and tip, and no corpus dependency at the tip still picks EN1 / EN2 over a CE spelling (KH-1435 walk 5 -> 0). (c) not fixed, closes by ruling D3-R10 (count corrected in the KH-1306 (c) item: 5 / 5 u at the tip). (d) fixed: system_analyses.py:2054-2059 drops a resistor to a negative supply from the pull-ups; guard test in tools/tests/test_enable_polarity_and_fitting.py. (e) still reproduces at the tip, base = tip: atoomnetmarc IoT12 'hardware_Power Supply_IoT12 Power Supply' 24V_SWITCHED D5 led_indicator 'always conducting' 1000 uA; AbdullahHendy Speaker-PCB PCB_Amplifier_Amplifier 24VSW D1 'always conducting' 4977.38 uA. (e) has nothing to do with EN / CE pin reading; it is the sleep audit's hardwired-LED rule (KH-439's fixed item (5) says 'zero only LEDs driven from a GPIO / switched net', and the switched-net half was not done).

## Test Harness Issues

### TH-128: the source scanner reads only `skills/*/scripts`, so constants in `datasheet_types/` and `distributor_core/` leave the registry

**Severity:** LOW (coverage; no wrong verdict)
**File:** `harnesslib/source_audit/sources.py:9-19` `iter_product_sources`
**Discovered:** 2026-12-22, v3.0.4 Wave 13a gate (registry re-key)

**Symptom:** `_TEMP` and `_TRANSIENT` moved from `datasheet_verify.py` to `skills/datasheets/datasheet_types/trust_gating.py`. The move could not be recorded: 17 product modules in `skills/datasheets/datasheet_types/` (10) and `skills/datasheets/distributor_core/` (7) are never scanned, so both constants left the registry (CONST-1030, CONST-1031) and nothing guards them. `_GENERIC_VALUE_RE` (CONST-709) went the same way: its twin is in `distributor_core/inputs.py`.

**Fix direction:** walk every product module under `skills/`, then register and verify the constants this adds. Do it at a re-baseline: `scan_coverage_baseline.json` changes.

### TH-125: 8 repos.md entries sit in flat-layout clones at `repos/<repo>/` and 8 were never cloned — the catalog counts 66 subfolders as repos

**Severity:** LOW (corpus hygiene; 16 of 6,130 entries)
**File:** `repos/` (clones from before the `owner/repo` layout, dated 2026-03-30); `utils.list_repos` (walks directories, so `reference/repo_catalog.json` and the unit identities follow the folders)
**Discovered:** 2026-12-19, v3.0.3 regen (KH-496 corpus number)

**Symptom:** 8 entries are cloned at `repos/<repo>/` instead of `repos/<owner>/<repo>/`: panStamp/kicad, agodinhost/KiCad, rebeccapaz/kicad-schematics, anway0404/Arduino_OpenTherm_shield, dlawle/kicad-designs, Alyasiri37/Mechanical-Keyboard, OpenHumidistat/hardware, jkiv/kicad-breakouts. Each one's subfolders read as repos (`kicad/cb-485`, `KiCad/GH60-Alps`, ...). Meshinger/Meshinger, JakeBoothy/analysis and hackrf/hackrf also have a flat clone next to the correct one. 8 entries share a flat folder's name and were never cloned: jfargentino/kicad, YoyodyneMonkeyWorks/KiCad, Octanis-SEM/kicad-schematics, michpro/Arduino_OpenTherm_shield, EDED2314/kicad-designs, pkd2210/Mechanical-Keyboard, precious-blocks/hardware, ZDBioHazard/kicad-breakouts. The catalog lists 6,180 repos: 6,114 correct entries plus 66 subfolders. 16 entries are missing from it.

**Fix direction:** re-clone the 16 entries at `owner/repo`, then delete the flat folders with their outputs and reference directories (a corpus-identity change: retire the stray units' assertions, seed the new ones). Until then, `generate_validation_md.py` takes the corpus size from repos.md (6,130 at the v3.0.3 regen).

**2026-12-21 measurement (nothing changed):** 9 flat clones are left (`Arduino_OpenTherm_shield`, `KiCad`, `Mechanical-Keyboard`, `Meshinger`, `hardware`, `kicad`, `kicad-breakouts`, `kicad-designs`, `kicad-schematics`); the flat `analysis` and `hackrf` folders are gone. The 8 that stand in for an entry all sit at that entry's pinned commit, so they can be moved to `owner/repo` instead of cloned again; `Meshinger` duplicates the correct clone. 16 entries have no clone at `owner/repo` (the 8 above and the 8 never cloned). Hanging on the flat names: 110 reference project folders with 1,629 tracked files (898 assertion files) and 1,068 output files. The fix is a small corpus batch (16 repos in, 66 stray "repos" out, unit ids change), so it needs the batch procedure: self-gate, ledger note, a line to the product.

**Decision 2026-12-21 (user left the timing to the harness):** do it at the v3.0.4 regen. The 327 moved repos are re-pinned there and every baseline is rebuilt, so the identity change costs no separate self-gate. Order at the regen: move the 8 flat clones to `owner/repo`, delete the flat `Meshinger`, clone the 8 missing entries, then discover and run; retire the 110 stray reference folders and their outputs before the snapshot.

**Ruling 2026-12-22 (product):** the identity change waits for the v3.0.4 regen, so gate baselines stay comparable.

## Priority Queue

_35 open KH-* + 16 open TH-* issues (2026-10-14: TH-052/053/058 FIXED (H0 plan 1), +TH-060/061/062 filed. Earlier: 2026-10-06: v2.3.1 shipped @ 0684046 and the corpus regen ran CLEAN. Closed this cycle, all in FIXED.md: KH-408..415, KH-418/420 (v2.3.1 batch + follow-up), KH-419/424/425 (SacMap soak fixes), TH-054 (run_emc crash masking). Open KH: 328..334 datasheets-infra backlog; 355/364/365 audit remainder; 403/404 HIGH connectivity over-unions; 416/417 v2.3.1 riders; 421 Marble hash-seed nondeterminism; 422 `--full` point-in-polygon cost; 423 legacy `.sch` empty fields; 426..440 SacMap soak long tail; 441 via_in_pad attribution; 442 behavioral opamp gain 0. Open TH: 037..042/044/047 legacy; 049 contamination tripwire; 055 timeout-class v1.3-era pcb outputs (191 boards); 056 KH-313 anchor; 057 bugfix generator merge-by-id; 059 batch SPICE hermeticity; 060 kh393 power-rails test premise stale (strict xfail); 061 test_datasheet_db_cli writes repos/.test_fallback; 062 print-and-return vacuous skips in smoke files. Earlier history: 19 open KH-* + 10 open TH-* issues (2026-10-04: +KH-414 MEDIUM `Manufacturer P/N`/`Digikey P/N` MPN-alias gap from GitHub #46, needs a budgeted gate — SS-001/DS-001/missing_mpn/PCB mpn move. Earlier: 2026-09-13 v2.3.0 correctness batch: −18 KH FIXED — 373/374/375/376/377/378/379/383/386/396/397/398/399/400/401/405/406/407 — and KH-395 REFUTED by the kicad-cli oracle, all in FIXED.md; +KH-408..413 LOW/MEDIUM follow-ups from the batch; +TH-053 LOW pytest-vs-run_tests tier disagreement. Remaining KH: 403/404 HIGH connectivity over-unions (kicad-cli-refuted, bisect set recorded), 355/364/365 audit remainder, 328..334 datasheets-infra backlog, 408..413 batch follow-ups. Earlier history: 31 open KH-* + 9 open TH-* issues (2026-09-13: +KH-407 LOW `0V<suffix>` grounds read as rails — PR #44 gate residue; +TH-052 MEDIUM 17 root tests/ files without a `__main__` runner, 190 tests silently skipped by the pre-push hook; PR #44/#43/#42 merged and gated CLEAN at 788649f, KH-405 half-closed by #42; 2026-09-12: +KH-406 LOW differential_pairs esd_protection set-order nondeterminism; 2026-09-10: +KH-403/404 HIGH connectivity over-unions, +KH-405 MEDIUM jlcsearch API drift; post v2.2.x batch, 2026-08-31 — 25 fixes moved to FIXED.md, gate CLEAN): NEW: KH-401 MEDIUM (cross_analysis VS-002 crash on bounding_box null — pre-existing, --full-only, found during gate adjudication). 2026-08-31 Task-27 filings — MEDIUM: KH-396 (rf_chains component_roles hash-order — determinism-guard blind spot, needs RF fixture), KH-398 (TH-DET assessment-level confidence "deterministic" for package_table — LIVE twin of fixed KH-387, moves every package_table board when fixed); LOW: KH-395 (bus_alias project-wide merge), KH-397 (GP-001 antipad credit lacks via-layer-span filter — KH-392 rider, stacks with all-zones clearance max), KH-399 (EMC circle-outline edges fall to wrong distance branch), KH-400 (trailing-comma regex not string-aware — KH-368 remainder). 2026-08-20 SacMap-soak remainder — HIGH: KH-373 (CP-003 bbox 0.0mm, 78% corpus FP), KH-374 (sleep audit), KH-375 (power_budget loads; feeds thermal+EMC), KH-376 (datasheet gating dead — no project_dir; also keeps KH-387's fix latent), KH-377 (PD-001 feedforward-cap manufactured errors), KH-379 (DC-001 no-shared-net + DC-002 suppression), KH-383 (pad-drill blindness), KH-386 (thermal silent exclusion); MEDIUM: KH-378 (GP-001 touch-net exemption). The 2026-07-24 audit-batch remainder: KH-364/365 MEDIUM (KH-359/360 closure CONFIRMED by main-repo 2026-08-31 — shipped in v2.2.0, moved to FIXED.md). KH-355 LOW (multi-channel FB-pin selection, needs design — explicitly NOT addressed by the en_net lexicographic pick, see FIXED KH-366/367) + datasheets-infra backlog KH-328..334 (LOW) + harness-side TH items (TH-047 KH-198 lock re-anchor). Audit reference: kicad-happy `docs/2026-07-24-kicad-parser-and-analysis-audit.md`. The v2.2.x maintenance batch KH-357/358/361-363/366-372/380-382/384/385/387-394 was fixed 2026-08-31 (25 fixes, budgeted gate CLEAN, `results/v22x_gate/adjudication_v22x.md`); the v2.1 bug batch KH-338..346 + KH-348..350 was fixed 2026-07-15; gate-adjudication finds KH-354/KH-356 were fixed 2026-07-16 — see FIXED.md._
