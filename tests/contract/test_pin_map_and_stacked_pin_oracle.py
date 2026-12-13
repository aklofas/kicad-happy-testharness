"""Schematic pin numbers vs kicad-cli: KiCad 11 library pin maps and variant symbol overrides,
and KiCad 11 escaped stacked pin numbers.

``pin-maps/pm.kicad_sch`` (+ ``pm.kicad_pro`` with variant ALT): Q1-Q12 placed with library pin
maps, per-instance ``pin_map_override`` and a variant ``symbol_override``. Truth is the kicad-cli
nightly netlist (``pm11.xml``; ``pm11ALT.xml`` with ``--variant ALT``): per reference its
(pad, net) pairs, Value and Footprint.

``stacked-k11/stk11.kicad_sch`` (format 20261025): U1 with escaped stacked pin numbers; truth is
the nightly netlist ``stk11_n.xml``. ``stacked-k10/stk.kicad_sch`` holds the same symbol in a
KiCad 10 file (20260306), where the escapes do not apply: our reading follows kicad-cli 10.0.8
(``stk_10.xml``), not the nightly (``stk_n.xml``).

See ``tests/fixtures/sch-pin-numbers/README.md``.
"""
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest

from tests.contract._paths import HARNESS_ROOT, MAIN_REPO_ROOT

ANALYZER = MAIN_REPO_ROOT / "skills" / "kicad" / "scripts" / "analyze_schematic.py"
FIXTURE_DIR = HARNESS_ROOT / "tests" / "fixtures" / "sch-pin-numbers"
PIN_MAPS = FIXTURE_DIR / "pin-maps"
STACKED_K10 = FIXTURE_DIR / "stacked-k10"
STACKED_K11 = FIXTURE_DIR / "stacked-k11"
PM_NETLIST = {None: "pm11.xml", "ALT": "pm11ALT.xml"}


def _analyze(sch, out, *args):
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run([sys.executable, str(ANALYZER), str(sch), *args, "--output", str(out)],
                   check=True, capture_output=True, env=env)
    return json.loads(out.read_text())


def _kicad_pins(netlist):
    """{ref: {(pad, net)}}, net names without KiCad's leading '/' on root-sheet nets."""
    out = {}
    for net in ET.parse(netlist).getroot().find("nets"):
        name = net.get("name").lstrip("/")
        for node in net.findall("node"):
            out.setdefault(node.get("ref"), set()).add((node.get("pin"), name))
    return out


def _our_pins(data):
    out = {}
    for name, net in data["nets"].items():
        for pin in net.get("pins", []):
            if not pin["component"].startswith("#"):
                out.setdefault(pin["component"], set()).add((pin["pin_number"], name.lstrip("/")))
    return out


def _pin_diffs(netlist, data):
    kicad, ours = _kicad_pins(netlist), _our_pins(data)
    return {ref: {"kicad": sorted(kicad.get(ref, ())), "ours": sorted(ours.get(ref, ()))}
            for ref in set(kicad) | set(ours) if kicad.get(ref) != ours.get(ref)}


@pytest.fixture(scope="module")
def pm_out(tmp_path_factory):
    out_dir = tmp_path_factory.mktemp("pin-maps")
    return {variant: _analyze(PIN_MAPS / "pm.kicad_sch", out_dir / f"pm_{variant}.json",
                              *(("--variant", variant) if variant else ()))
            for variant in PM_NETLIST}


@pytest.mark.parametrize("variant", list(PM_NETLIST))
def test_pin_map_pads_match_kicad(pm_out, variant):
    assert _pin_diffs(PIN_MAPS / PM_NETLIST[variant], pm_out[variant]) == {}


@pytest.mark.parametrize("variant", list(PM_NETLIST))
def test_variant_value_and_footprint_match_kicad(pm_out, variant):
    kicad = {c.get("ref"): (c.findtext("value"), c.findtext("footprint") or "")
             for c in ET.parse(PIN_MAPS / PM_NETLIST[variant]).getroot().find("components")}
    ours = {}
    for c in pm_out[variant]["components"]:
        ours.setdefault(c["reference"], (c.get("value"), c.get("footprint") or ""))
    assert {ref: ours.get(ref) for ref in kicad if ours.get(ref) != kicad[ref]} == {}


def test_kicad11_stacked_pins_split_as_kicad(tmp_path):
    data = _analyze(STACKED_K11 / "stk11.kicad_sch", tmp_path / "stk11.json")
    assert _pin_diffs(STACKED_K11 / "stk11_n.xml", data) == {}


def test_kicad10_file_keeps_the_kicad10_stacked_reading(tmp_path):
    data = _analyze(STACKED_K10 / "stk.kicad_sch", tmp_path / "stk.json")
    assert _pin_diffs(STACKED_K10 / "stk_10.xml", data) == {}
    assert _pin_diffs(STACKED_K10 / "stk_n.xml", data) != {}
