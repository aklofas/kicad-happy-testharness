"""GitHub #53 - PU-001 asked for a pull-up on an open-collector INT pin
that carries a no-connect marker. The net builder already flags that net
`no_connect`; validate_pullups now skips a pin alone on such a net (same
single-pin rule as the pin-level NO_CONNECT logic in analyze_schematic.py).

A lone INT pin needs no pull-up with or without the marker, so the marker is
tested on a control input (RESET typed passive), which still gets PU-001.
"""

TIER = "unit"

import os
import sys
from pathlib import Path
from tests.product_root import PRODUCT_ROOT  # noqa: E402

_HARNESS = Path(__file__).resolve().parent.parent
_KH = str(PRODUCT_ROOT)
sys.path.insert(0, os.path.join(_KH, "skills", "kicad", "scripts"))

from kicad_types import build_analysis_context  # noqa: E402
from validation_detectors import validate_pullups  # noqa: E402


def _pin(ref, num, ptype="passive", name=""):
    return {"component": ref, "pin_number": num, "pin_type": ptype,
            "pin_name": name}


def _ctx(no_connect, extra_pins=(), name="INT", ptype="open_collector"):
    comps = [{"reference": "U1", "type": "ic", "value": "TMP_SENSOR",
              "lib_id": "Repro:SENSOR",
              "pins": [{"number": "1", "name": "VDD"},
                       {"number": "2", "name": "GND"},
                       {"number": "3", "name": name}]}]
    nets = {
        "+3V3": {"pins": [_pin("U1", "1", "power_in", "VDD")]},
        "GND": {"pins": [_pin("U1", "2", "power_in", "GND")]},
        "__unnamed_0": {"pins": [_pin("U1", "3", ptype, name),
                                 *extra_pins],
                        "no_connect": no_connect},
    }
    return build_analysis_context(comps, nets, {})


def _pu001(ctx):
    return [f for f in validate_pullups(ctx) if f["rule_id"] == "PU-001"]


def test_no_connect_pin_needs_no_pullup():
    assert _pu001(_ctx(no_connect=True, name="RESET", ptype="passive")) == []


def test_floating_control_input_without_marker_still_fires():
    found = _pu001(_ctx(no_connect=False, name="RESET", ptype="passive"))
    assert len(found) == 1 and "RESET" in found[0]["summary"], found


def test_lone_int_needs_no_pullup():
    assert _pu001(_ctx(no_connect=False)) == []


def test_stray_marker_on_multi_pin_net_does_not_suppress():
    # A marker absorbed into a net that also reaches another pin must not
    # hide the finding (net flag is only trusted for a single-pin net).
    found = _pu001(_ctx(no_connect=True,
                        extra_pins=[_pin("TP1", "1", "passive", "1")]))
    assert len(found) == 1, found


if __name__ == "__main__":
    import traceback
    ok = fail = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                ok += 1
            except Exception:  # noqa: BLE001
                fail += 1
                print(f"FAIL {name}")
                traceback.print_exc()
    print(f"{ok} passed, {fail} failed")
    sys.exit(1 if fail else 0)
