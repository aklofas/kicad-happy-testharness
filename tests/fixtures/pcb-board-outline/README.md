# Board outline fixtures: KiCad 11 ellipses, Edge.Cuts chaining epsilon

Regression fixtures for the PCB reader's board outline. Consumed by
`tests/contract/test_board_outline_oracle.py`.

## Ellipses (KiCad 11, format 20261025)

- `ell_full.kicad_pcb`: Edge.Cuts is one `gr_ellipse` (center 50,40, radii 20 / 10, rotated
  30 deg).
- `ell_arc.kicad_pcb`: Edge.Cuts is a `gr_ellipse_arc` (same ellipse, 0..180 deg) plus the
  `gr_line` chord that closes it.
- `ell_full.stats.json`, `ell_arc.stats.json`: ground truth, kicad-cli nightly
  (10.99.0-unknown-4fe1ca2060) `pcb export stats --format json`. Board width x height:
  36.0533 x 26.4508 mm and 35.3472 x 23.2254 mm.

Expected result (`analyze_pcb.py`): `board_outline` width / height within 0.01 mm of KiCad.
`a7ede805` reads 36.052 x 26.451 and 35.348 x 23.228. `16113275` reads no outline on `ell_full`
and only the chord on `ell_arc` (34.641 x 20.0).

## Chaining epsilon (format 20241229)

Nine 10 x 10 mm squares of four Edge.Cuts lines, with end gaps at or near KiCad's 0.01 mm
(10,000 nm) chaining epsilon:

| board | gap(s) | kicad-cli |
|---|---|---|
| `g9999`, `g10000`, `g10001` | one gap of 9,999 / 10,000 / 10,001 nm at the first shape | closed, closed, open |
| `mid10000`, `mid10001` | one gap of 10,000 / 10,001 nm elsewhere in the loop | closed, open |
| `two9999`, `two10000` | two gaps of 9,999 / 10,000 nm | closed, open |
| `d6x8`, `d6x8p` | one diagonal gap of 6,000 x 8,000 nm (10,000 nm) / one nm more | closed, open |

- `<board>.drc.json`: ground truth, kicad-cli 10.0.9 `pcb drc --format json --severity-all`; an
  `invalid_outline` violation means KiCad could not close the outline.

Expected result (`analyze_pcb.py`): the outline closes exactly where KiCad's does; an outline that
does not close shows as the reader's "board outline (Edge.Cuts) does not close" diagnostic.
`a7ede805` matches all nine. `16113275` leaves `g10000` and `mid10000` open (a gap of exactly the
epsilon reads just over it in floating point).

Source: the ellipse boards come from the product's fixture generator `mkfixtures.py` and their
kicad-cli board statistics; the squares and their DRC reports from the product's outline-chaining
checks (`<board>-drc.json` renamed `<board>.drc.json`). Both were untracked product scratch; the
files here are the record.

Stored files were written by kicad-cli 10.0.8; 10.0.9, the reference now, gives the same content.
