# Schematic rule-area flag fixtures

Regression fixtures for KiCad 10 schematic rule areas whose `dnp` / `in_bom` / `on_board` /
`exclude_from_sim` flags apply to the symbols they touch (KiCad's symbol body + pin box, pen
width / 2, the 0.381 mm pin-end circle, touching counts). Consumed by
`tests/contract/test_rule_area_flags_oracle.py`. Each design sits in its own folder.

## `flags/`

- `ra_flags.kicad_sch` (+ its sheet `child.kicad_sch`): 19 references in or around areas A-M:
  each flag, overlapping areas, a triangle, a tiny area inside a body, an area around a sheet
  symbol, three multi-unit cases. `EXPECT.txt` says what each reference models and KiCad's
  reading.
- `net10.xml`, `net11.xml`: ground truth, kicad-cli 10.0.9 and nightly (10.99.0-unknown-4fe1ca2060)
  `sch export netlist --format kicadxml`. A reference's flags are its `dnp` / `exclude_from_bom` /
  `exclude_from_board` properties (the netlist takes a reference's first unit in file order); its
  `description` shows the resolved text variables (`fit=${DNP}`, `sim=${EXCLUDE_FROM_SIM}`, ...).
- `bom10.csv`, `bom11.csv`: kicad-cli 10.0.9 and nightly `sch export bom --fields
  'Reference,Value,Description,DNP,EXCLUDE_FROM_BOM,EXCLUDE_FROM_BOARD,EXCLUDE_FROM_SIM' --labels
  'Ref,Value,Desc,DNP,ExBOM,ExBoard,ExSim' --group-by ''`.
  The nightly leaves the flag columns blank, so only its reference list is used.

Expected result: `analyze_schematic.py` flags match both netlists, and every
description matches; `bom_manager.py analyze --recursive --json` lists the BOM's references
(R11 and R41 leave it) and its DNP column. At `16113275` 12 of 19 references
differ, the four flag text variables resolve blank, and the BOM keeps R11 / R41. `d77d869d`
differs on R3 only; `bd61b912` matches:

- R3 (body 4.86 mm outside area A, Reference text crossing it): KiCad marks it DNP, because a
  field's visible text crossing an area counts.

U2 has unit 2 inside a dnp area and unit 1 outside, first in the file: the netlist reads it fitted
and KiCad's BOM marks it DNP because one unit is, as `bom_manager.py` does. The analyzer's own
`bom[]` still splits it by unit (KH-1503 `multi-unit-dnp-split`, open).

## `sweep/`

- `ra_sweep.kicad_sch`: where an area edge stops counting. Rows P (pin tip), B (stroke-inflated
  body edge), F (left-justified Value text start), W (right-justified text end), each at gaps
  -0.05 .. 0.5 mm (`SWEEP.tsv`).
- `sweep10.xml`: ground truth, kicad-cli 10.0.9 netlist.

Expected result: `analyze_schematic.py` matches every row, F0 and F1 (text-only overlap) included.
At `16113275` 15 rows differ (all of P0-P10, B0, B1, F0, F1).

Source: the fixtures come from the product's generators `mkfix_rulearea.py` / `mkfix_sweep.py` and
the kicad-cli outputs from runs on them (untracked product scratch, compared with its `racmp.py`);
the files here are the record.

Stored files were written by kicad-cli 10.0.8; 10.0.9, the reference now, gives the same content.
