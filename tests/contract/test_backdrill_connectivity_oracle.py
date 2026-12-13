"""Back-drilled via connectivity vs kicad-cli DRC (KiCad 10 ``(backdrill ...)`` on a via).

``backdrill.kicad_pcb``: pads R1:1 and R1:2 on GND are joined only through via V1 (F.Cu zone A
to In1.Cu zone C) and via V2 (zone C to F.Cu zone B). V1 is back-drilled In1.Cu..B.Cu, so KiCad
joins no zone to it on In1.Cu and its DRC reports zones A and B unconnected: GND is 2 islands.
``control.kicad_pcb`` is the same board without the back-drill: 1 island. Truth is kicad-cli
10.0.8 ``pcb drc`` on each board. See ``tests/fixtures/pcb-backdrill/README.md``.
"""
import json
import os
import subprocess
import sys

import pytest

from tests.contract._paths import HARNESS_ROOT, MAIN_REPO_ROOT

ANALYZER = MAIN_REPO_ROOT / "skills" / "kicad" / "scripts" / "analyze_pcb.py"
FIXTURE_DIR = HARNESS_ROOT / "tests" / "fixtures" / "pcb-backdrill"
BOARDS = ("backdrill", "control")


def _kicad_gnd_islands(board):
    """GND copper islands per KiCad's DRC: one more than its unconnected GND item pairs."""
    drc = json.loads((FIXTURE_DIR / f"{board}.drc.json").read_text())
    pairs = [u for u in drc["unconnected_items"]
             if all("[GND]" in item["description"] for item in u["items"])]
    return 1 + len(pairs)


@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    out_dir = tmp_path_factory.mktemp("pcb-backdrill")
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    result = {}
    for board in BOARDS:
        out = out_dir / f"{board}.json"
        subprocess.run([sys.executable, str(ANALYZER), str(FIXTURE_DIR / f"{board}.kicad_pcb"),
                        "--full", "--output", str(out)],
                       check=True, capture_output=True, env=env)
        result[board] = json.loads(out.read_text())
    return result


def test_kicad_drc_splits_gnd_only_on_the_backdrilled_board():
    assert {b: _kicad_gnd_islands(b) for b in BOARDS} == {"backdrill": 2, "control": 1}


@pytest.mark.parametrize("board", BOARDS)
def test_gnd_islands_match_kicad_drc(outputs, board):
    assert outputs[board]["connectivity_graph"]["GND"]["islands"] == _kicad_gnd_islands(board)


@pytest.mark.parametrize("board, nets", [("backdrill", ["GND"]), ("control", [])])
def test_rt001_reports_only_the_split_net(outputs, board, nets):
    rt001 = [f["net_name"] for f in outputs[board]["findings"] if f.get("rule_id") == "RT-001"]
    assert rt001 == nets
