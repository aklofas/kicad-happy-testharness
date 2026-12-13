"""Board outline vs kicad-cli: KiCad 11 ellipses and KiCad's Edge.Cuts chaining epsilon.

``ell_full`` / ``ell_arc``: KiCad 11 (20261025) Edge.Cuts drawn as one ``gr_ellipse`` rotated
30 deg, and as a ``gr_ellipse_arc`` (0..180 deg) plus its closing chord. Truth is the width and
height of kicad-cli nightly ``pcb export stats``.

The nine squares: four Edge.Cuts lines whose ends leave one or two gaps at or near KiCad's
0.01 mm chaining epsilon. Truth is kicad-cli 10.0.8 ``pcb drc``: an ``invalid_outline``
violation means the outline does not close.

See ``tests/fixtures/pcb-board-outline/README.md``.
"""
import json
import os
import subprocess
import sys

import pytest

from tests.contract._paths import HARNESS_ROOT, MAIN_REPO_ROOT

ANALYZER = MAIN_REPO_ROOT / "skills" / "kicad" / "scripts" / "analyze_pcb.py"
FIXTURE_DIR = HARNESS_ROOT / "tests" / "fixtures" / "pcb-board-outline"
ELLIPSES = ("ell_full", "ell_arc")
SQUARES = ("d6x8", "d6x8p", "g9999", "g10000", "g10001", "mid10000", "mid10001",
           "two9999", "two10000")
# Ours is rounded to 1 um, KiCad's stats to 0.1 um; both sample the curve differently.
TOLERANCE_MM = 0.01


@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    out_dir = tmp_path_factory.mktemp("pcb-board-outline")
    env = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}
    result = {}
    for board in ELLIPSES + SQUARES:
        out = out_dir / f"{board}.json"
        subprocess.run([sys.executable, str(ANALYZER), str(FIXTURE_DIR / f"{board}.kicad_pcb"),
                        "--output", str(out)],
                       check=True, capture_output=True, env=env)
        result[board] = json.loads(out.read_text())
    return result


def _kicad_size(board):
    stats = json.loads((FIXTURE_DIR / f"{board}.stats.json").read_text())["board"]
    return float(stats["width"].split()[0]), float(stats["height"].split()[0])


def _kicad_closed(board):
    drc = json.loads((FIXTURE_DIR / f"{board}.drc.json").read_text())
    return not any(v["type"] == "invalid_outline" for v in drc["violations"])


def _our_closed(data):
    # The PCB reader reports an outline that does not close as a diagnostic.
    return not any("does not close" in (d.get("message") or "")
                   for d in data.get("diagnostics", []))


@pytest.mark.parametrize("board", ELLIPSES)
def test_ellipse_outline_size_matches_kicad(outputs, board):
    outline = outputs[board]["board_outline"]
    width, height = _kicad_size(board)
    assert outline["width_mm"] == pytest.approx(width, abs=TOLERANCE_MM)
    assert outline["height_mm"] == pytest.approx(height, abs=TOLERANCE_MM)


def test_squares_cover_both_kicad_outcomes():
    assert {b for b in SQUARES if not _kicad_closed(b)} == {
        "d6x8p", "g10001", "mid10001", "two10000"}


@pytest.mark.parametrize("board", SQUARES)
def test_outline_closes_where_kicad_chains_it(outputs, board):
    assert _our_closed(outputs[board]) == _kicad_closed(board)
