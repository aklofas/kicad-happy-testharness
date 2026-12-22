"""KH-313: `check_inductor_leakage` crashed on an RF chain whose `components[]` holds bare
refdes strings, which is the shape `detect_rf_chains` emits. No corpus lock reaches that
path (the locked boards have no RF chain next to a PCB-paired switching inductor), so it
is pinned here."""

from tests.contract._paths import MAIN_REPO_ROOT

import sys

import pytest

sys.path.insert(0, str(MAIN_REPO_ROOT / "skills" / "kicad" / "scripts"))
sys.path.insert(0, str(MAIN_REPO_ROOT / "skills" / "emc" / "scripts"))

PCB = {"footprints": [
    {"reference": "L2", "value": "4.7uH", "library": "Inductor_SMD:L_0805_2012Metric", "x": 10.0, "y": 10.0},
    {"reference": "U7", "value": "SX1262", "x": 15.0, "y": 10.0},        # 5 mm from L2
    {"reference": "FL1", "value": "SAW", "x": 100.0, "y": 100.0},        # far away
]}


def _schematic(rf_components):
    return {"components": [], "findings": [
        {"detector": "detect_power_regulators", "ref": "U3", "topology": "switching", "inductor": "L2",
         "switching_frequency_hz": 500000.0},
        {"detector": "detect_rf_chains", "components": rf_components},
    ]}


@pytest.mark.parametrize("rf_components", [
    ["U7", "FL1"],                                   # bare refdes strings: the KH-313 shape
    [{"ref": "U7"}, {"reference": "FL1"}],
], ids=["strings", "dicts"])
def test_rf_chain_components_are_sensitive_in_either_shape(rf_components):
    from emc_rules import check_inductor_leakage

    findings = check_inductor_leakage(PCB, _schematic(rf_components))
    assert [(f["rule_id"], f["components"]) for f in findings] == [("ML-001", ["L2", "U7"])]
    assert "5.0mm" in findings[0]["summary"]


def test_without_the_rf_chain_nothing_is_sensitive():
    from emc_rules import check_inductor_leakage

    assert check_inductor_leakage(PCB, _schematic([])) == []
