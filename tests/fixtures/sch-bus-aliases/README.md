# Schematic bus fixtures: project bus aliases, root hierarchical bus label, group-vector pairing

Regression fixtures for bus net joins. Consumed by `tests/contract/test_bus_alias_oracle.py`,
which compares the whole net partition on (reference, pin) with the kicad-cli netlist. Each
folder holds one design (root sheet, sub-sheets, `.kicad_pro`) and its netlist.

## Project bus aliases (KiCad 10 `.kicad_pro` `schematic.bus_aliases`)

Two-sheet designs (format 20260306): the root's one bus joins sheet A's and sheet B's `{DATA}`
pins; each sub-sheet taps D0, D1, E0, E1 off its `{DATA}` bus (R1-R4 on A, R11-R14 on B).
Truth: `<case>.xml`, kicad-cli 10.0.9 `sch export netlist --format kicadxml` of `t.kicad_sch`.

| case | aliases | KiCad joins |
|---|---|---|
| `proj` | project `DATA = D0 D1` | D0, D1 (R1-R11, R2-R12) |
| `ws` | project `" DATA " = " D0 " D1 ""`, a blank name, a non-list entry | D0, D1 |
| `conflict` | project `DATA = D0 D1`, sheet A `DATA = E0 E1` | E0, E1 (the sheet's wins) |
| `nokey` | none (no `bus_aliases` key) | nothing |
| `multi` | two top-level sheets (`t`, `second`), project `DATA = D0 D1` (+ P, Q) | D0, D1 |
| `multi1` | as `multi`, plus `DATA = E0 E1` on `t` | E0, E1 |
| `multi2` | as `multi`, plus `DATA = E0 E1` on `second` | E0, E1 |

Expected result: every case matches. `16113275` reads no project table, so `proj`, `ws` and
`multi` join nothing; `a7ede805` matches all seven.

## Root-sheet hierarchical bus label

Root sheet: a bus from sheet A's `P{DATA}` pin, tapped by root labels `P.D0` (R21) and `P.D1`
(R22); sheet A carries `DATA = D0 D1` and taps `P.D0` (R1), `P.D1` (R2). A second root bus with a
`P.D0` tap feeds R23.

- `sheet-pin-root-hier-label/`: that second bus also carries a root-sheet hierarchical label
  `P{DATA}` with no parent. Truth `k4-root-hier-label.xml` (kicad-cli 10.0.9): KiCad keeps the
  root labels off the sheet bus (`/P.D0` = R21, R23; `/A/P.D0` = R1; ERC `net_not_bus_member`).
  `d77d869d` joins them; `bd61b912` matches.
- `sheet-pin-no-root-hier-label/`: the same design without that label. Truth
  `k5-no-root-hier-label.xml`: KiCad joins (`/A/P.D0` = R1, R21, R23; `/A/P.D1` = R2, R22). We
  match on both products.

## Group-vector bus pairing

Root bus joins sheet A's pin and sheet B's pin; each sub-sheet taps its bus with labelled wires
ending on one-pin terminals (TPA<n> on A, TPB<n> on B). Truth: `<case>.k10.xml` (kicad-cli
10.0.9) and `<case>.k11.xml` (nightly 10.99.0-unknown-4fe1ca2060), which agree.

- `h10_undef_group_vs_vector/`: A's bus `{X}` (an undefined alias, a group) with member `X`, B's
  bus `X[0..1]`. KiCad pairs by index: TPA1 joins TPB1.
- `grp3_vs_vec2_nonames/`: project alias `X = P Q R` on A's `{X}`, B's bus `X[0..1]`. KiCad pairs
  by index: TPA1-TPB1, TPA2-TPB2, TPA3 alone.

`d77d869d` joins nothing; `bd61b912` matches both.

## Source

All from untracked product scratch; the files here are the record:

- project-alias netlists: kicad-cli output; the sources are regenerated with the product's `mk.py`
  (helpers from the product's `tools/tests/test_project_bus_aliases.py` at `a7ede805`),
  byte-identical to the files kicad-cli read.
- sheet-pin pair: `sheet-pin-root-hier-label` from `mk4.py` (byte-identical to the kicad-cli
  input); `sheet-pin-no-root-hier-label` is the kicad-cli input itself (the same files with the
  root `hierarchical_label "P{DATA}"` removed).
- group-vector pair: generator `mkbus.py`.

kicad-cli's side files (`.kicad_prl`) are left out.

Stored files were written by kicad-cli 10.0.8; 10.0.9, the reference now, gives the same content.
