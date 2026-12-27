# Back-drilled via connectivity fixture

Regression fixture for KiCad 10 via back-drilling (`(backdrill (size ..) (layers "In1.Cu" "B.Cu"))`
on a via): a back-drilled span carries no copper, so zones on those layers do not join the via.
Consumed by `tests/contract/test_backdrill_connectivity_oracle.py`.

- `backdrill.kicad_pcb`: KiCad 10 (20260206), 4 copper layers. Pads R1:1 and R1:2 on GND are
  joined only through via V1 (F.Cu zone A to In1.Cu zone C) and via V2 (zone C to F.Cu zone B).
  V1 is back-drilled In1.Cu..B.Cu, so KiCad joins no zone to it on In1.Cu and the pads are
  unconnected.
- `control.kicad_pcb`: the same board without the back-drill (pads connected).
- `backdrill.drc.json`, `control.drc.json`: ground truth, kicad-cli 10.0.9
  `pcb drc --format json --severity-all` of each board. `backdrill` lists one unconnected pair
  (GND zone A and zone B on F.Cu, so GND is 2 islands); `control` lists none.

Source: the boards come from the product's fixture generator `mkfixtures.py` and the DRC reports
from kicad-cli runs on them (untracked product scratch; the files here are the record).

Expected result (`analyze_pcb.py --full`): `connectivity_graph.GND.islands` is 2 on `backdrill`
and 1 on `control`, and RT-001 "Incompletely routed net GND (2 copper islands hold its 2 pads)"
fires on `backdrill` only. Product `16113275` reads `backdrill` as 1 island with no RT-001 (the
back-drill is ignored); `a7ede805` matches KiCad.

Stored files were written by kicad-cli 10.0.8; 10.0.9, the reference now, gives the same content.
