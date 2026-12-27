# Schematic pin-number fixtures: KiCad 11 pin maps and stacked pins

Regression fixtures for how a placed symbol's pins get their pad numbers. Consumed by
`tests/contract/test_pin_map_and_stacked_pin_oracle.py`. Each design sits in its own folder: a
`.kicad_sch` beside another design's `.kicad_pro` is read through that project's root.

## `pin-maps/` (KiCad 11, format 20261025)

- `pm.kicad_sch` + `pm.kicad_pro` (variant `ALT`): Q1-Q12 placed from KiCad's `Device:Q_NPN`
  (library pin maps per associated footprint, plus a map with a stacked pad on SOT-89-3): maps
  chosen by footprint, footprints with no map or no footprint, per-instance `pin_map_override`
  (identity, a named map, a library default with one pin edited, a delegate), a variant
  `pin_map_override` (Q8) and variant `symbol_override`s (Q10 takes `Test:Q_NPN_ALT` with its
  own Value / Footprint SOT-323; Q11 names `Test:Q_NPN_BAD`, whose pin types KiCad rejects, and
  keeps the base symbol).
- `pm11.xml`, `pm11ALT.xml`: ground truth, kicad-cli nightly (10.99.0-unknown-4fe1ca2060)
  `sch export netlist --format kicadxml` without and with `--variant ALT`.

Expected result (`analyze_schematic.py`, and with `--variant ALT`): every reference's
(pad, net) pairs, Value and Footprint match the netlist. At `16113275` 7 of 12 references keep
the library pin numbers and Q10 keeps its base Value / Footprint under ALT; `a7ede805` matches.

## `stacked-k11/` and `stacked-k10/`

- `stacked-k11/stk11.kicad_sch` (format 20261025): U1 with stacked pin numbers using KiCad 11
  escapes (read as `[1\,2,3]`, `[A\-1,B]`, `[7-9]`, `[X\\,Y]`). Truth: `stk11_n.xml`, kicad-cli
  nightly netlist.
- `stacked-k10/stk.kicad_sch`: the same file at format 20260306 (KiCad 10), where the escapes do
  not apply. Truth: `stk_10.xml`, kicad-cli 10.0.9 netlist. `stk_n.xml` is the nightly's reading
  of the same KiCad 10 file, which we do not follow (the escapes start at format 20260622).

Expected result: `stk11` matches `stk11_n.xml` (`16113275` keeps the KiCad 10 reading there);
`stk` matches `stk_10.xml` and differs from `stk_n.xml` on both products.

Source: `pm.*` and `stk.kicad_sch` come from the product's generator `mkfix_k11.py`; `stk11.kicad_sch`
is `stk.kicad_sch` with `(version 20261025)` and `(generator_version "10.99")`. The netlists are
kicad-cli output (untracked product scratch, compared with its `pincmp.py`); the files here are the
record.

Stored files were written by kicad-cli 10.0.8; 10.0.9, the reference now, gives the same content.
