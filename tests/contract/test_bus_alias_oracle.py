"""Bus net joins vs kicad-cli 10.0.8: project bus aliases (KiCad 10 ``.kicad_pro``
``schematic.bus_aliases``), a root-sheet hierarchical bus label, and group-vs-vector pairing.

Each case folder under ``tests/fixtures/sch-bus-aliases/`` holds one design and its kicad-cli
netlist; the test compares the whole net partition on (reference, pin). Two families cover open
bugs and are xfail(strict) against KiCad's reading, so a fix shows up as XPASS:
KH-1512 (``root-hier-label-bus-member-join``) and KH-689 (group-vector pairing).

See ``tests/fixtures/sch-bus-aliases/README.md``.
"""
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest

from tests.contract._paths import HARNESS_ROOT, MAIN_REPO_ROOT

ANALYZER = MAIN_REPO_ROOT / "skills" / "kicad" / "scripts" / "analyze_schematic.py"
FIXTURE_DIR = HARNESS_ROOT / "tests" / "fixtures" / "sch-bus-aliases"

# case folder: (root sheet, kicad-cli netlist)
AGREES = {
    "proj": ("t.kicad_sch", "proj.xml"),
    "ws": ("t.kicad_sch", "ws.xml"),
    "conflict": ("t.kicad_sch", "conflict.xml"),
    "nokey": ("t.kicad_sch", "nokey.xml"),
    "multi": ("t.kicad_sch", "multi.xml"),
    "multi1": ("t.kicad_sch", "multi1.xml"),
    "multi2": ("t.kicad_sch", "multi2.xml"),
    "sheet-pin-no-root-hier-label": ("t.kicad_sch", "k5-no-root-hier-label.xml"),
}
ROOT_HIER_LABEL = ("sheet-pin-root-hier-label", "t.kicad_sch", "k4-root-hier-label.xml")
GROUP_VECTOR = ("h10_undef_group_vs_vector", "grp3_vs_vec2_nonames")


def _kicad_partition(netlist):
    nets = []
    for net in ET.parse(netlist).getroot().iter("net"):
        nodes = sorted(f"{n.get('ref')}.{n.get('pin')}" for n in net.iter("node")
                       if not n.get("ref").startswith("#"))
        if nodes:
            nets.append(nodes)
    return sorted(nets)


def _our_partition(case, sch, tmp_path):
    out = tmp_path / "schematic.json"
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run([sys.executable, str(ANALYZER), str(FIXTURE_DIR / case / sch),
                    "--output", str(out)], check=True, capture_output=True, env=env)
    nets = []
    for net in json.loads(out.read_text())["nets"].values():
        nodes = sorted(f"{p['component']}.{p['pin_number']}" for p in net.get("pins", [])
                       if not p["component"].startswith("#"))
        if nodes:
            nets.append(nodes)
    return sorted(nets)


@pytest.mark.parametrize("case", list(AGREES))
def test_net_partition_matches_kicad(case, tmp_path):
    sch, netlist = AGREES[case]
    assert _our_partition(case, sch, tmp_path) == _kicad_partition(FIXTURE_DIR / case / netlist)


@pytest.mark.xfail(strict=True, reason="KH-1512: a root-sheet "
                                       "hierarchical label P{DATA} makes KiCad keep the root "
                                       "labels P.D0 / P.D1 off the sheet-pin bus; we join them")
def test_root_hier_label_keeps_root_labels_off_the_sheet_bus(tmp_path):
    case, sch, netlist = ROOT_HIER_LABEL
    assert _our_partition(case, sch, tmp_path) == _kicad_partition(FIXTURE_DIR / case / netlist)


@pytest.mark.parametrize("case", GROUP_VECTOR)
def test_group_vector_kicad10_and_nightly_agree(case):
    assert _kicad_partition(FIXTURE_DIR / case / f"{case}.k10.xml") \
        == _kicad_partition(FIXTURE_DIR / case / f"{case}.k11.xml")


@pytest.mark.xfail(strict=True, reason="KH-689: a group bus member whose name "
                                       "the vector side lacks is not paired by index, as KiCad's "
                                       "matchBusMember pairs it")
@pytest.mark.parametrize("case", GROUP_VECTOR)
def test_group_member_pairs_with_vector_by_index(case, tmp_path):
    assert _our_partition(case, f"{case}.kicad_sch", tmp_path) \
        == _kicad_partition(FIXTURE_DIR / case / f"{case}.k10.xml")
