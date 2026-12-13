"""Schematic rule-area flags vs kicad-cli (KiCad 10 ``rule_area`` with ``dnp`` / ``in_bom`` /
``on_board`` / ``exclude_from_sim``).

``flags/ra_flags.kicad_sch`` (+ ``child.kicad_sch``): 19 references in or around flagged areas
(``EXPECT.txt`` says what each one models). Truth: the kicad-cli 10.0.8 and nightly netlists
(per-reference dnp / exclude_from_bom / exclude_from_board, and the descriptions, whose text
variables ``${DNP}`` / ``${EXCLUDE_FROM_SIM}`` / ... resolve from the flags) and the BOMs.
``sweep/ra_sweep.kicad_sch``: which edge gaps still count (``SWEEP.tsv``), truth ``sweep10.xml``.

Declared gaps, xfail(strict) so a fix shows up as XPASS:
- KH-1131: a field's text crossing an area is not tested (R3; sweep rows F0, F1).
- KH-1503: KiCad's BOM marks a reference DNP when any unit is (U2).

See ``tests/fixtures/sch-rule-areas/README.md``.
"""
import csv
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest

from tests.contract._paths import HARNESS_ROOT, MAIN_REPO_ROOT

ANALYZER = MAIN_REPO_ROOT / "skills" / "kicad" / "scripts" / "analyze_schematic.py"
BOM_MANAGER = MAIN_REPO_ROOT / "skills" / "bom" / "scripts" / "bom_manager.py"
FIXTURE_DIR = HARNESS_ROOT / "tests" / "fixtures" / "sch-rule-areas"
FLAGS_DIR = FIXTURE_DIR / "flags"
SWEEP_DIR = FIXTURE_DIR / "sweep"
FLAGS = ("dnp", "exclude_from_bom", "exclude_from_board")
FIELD_TEXT_GAP = {"R3"}
SWEEP_FIELD_TEXT_GAP = {"F0", "F1"}
MULTI_UNIT_DNP = {"U2"}
ENV = {**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}


def _analyze(sch, out):
    subprocess.run([sys.executable, str(ANALYZER), str(sch), "--output", str(out)],
                   check=True, capture_output=True, env=ENV)
    return json.loads(out.read_text())


@pytest.fixture(scope="module")
def flags_out(tmp_path_factory):
    return _analyze(FLAGS_DIR / "ra_flags.kicad_sch",
                    tmp_path_factory.mktemp("rule-area-flags") / "schematic.json")


@pytest.fixture(scope="module")
def sweep_out(tmp_path_factory):
    return _analyze(SWEEP_DIR / "ra_sweep.kicad_sch",
                    tmp_path_factory.mktemp("rule-area-sweep") / "schematic.json")


@pytest.fixture(scope="module")
def bom_out():
    proc = subprocess.run([sys.executable, str(BOM_MANAGER), "analyze",
                           str(FLAGS_DIR / "ra_flags.kicad_sch"), "--recursive", "--json"],
                          check=True, capture_output=True, text=True, env=ENV)
    return json.loads(proc.stdout)


def _kicad_components(netlist):
    return ET.parse(netlist).getroot().find("components")


def _kicad_flags(netlist):
    return {c.get("ref"): {p.get("name") for p in c.findall("property")} & set(FLAGS)
            for c in _kicad_components(netlist)}


def _first_units(data):
    """The first placed unit per reference: kicad-cli's netlist takes the first in file order."""
    out = {}
    for c in data["components"]:
        if not c["reference"].startswith("#"):
            out.setdefault(c["reference"], c)
    return out


def _our_flags(data):
    return {ref: {k for k, on in (("dnp", bool(c.get("dnp"))),
                                  ("exclude_from_bom", c.get("in_bom") is False),
                                  ("exclude_from_board", c.get("on_board") is False)) if on}
            for ref, c in _first_units(data).items()}


def _flag_mismatches(netlist, data):
    kicad, ours = _kicad_flags(netlist), _our_flags(data)
    return {ref for ref in kicad if kicad[ref] != ours.get(ref)}


def _kicad_bom(name):
    with open(FLAGS_DIR / name, newline="", encoding="utf-8") as f:
        return {row["Ref"]: row["DNP"] == "DNP" for row in csv.DictReader(f)}


def _our_bom(data):
    return {ref: line["dnp"] for line in data["bom"] for ref in line["references"]}


@pytest.mark.parametrize("netlist", ["net10.xml", "net11.xml"])
def test_flags_match_kicad_netlist(flags_out, netlist):
    assert _flag_mismatches(FLAGS_DIR / netlist, flags_out) - FIELD_TEXT_GAP == set()


@pytest.mark.xfail(strict=True, reason="KH-1131: a field's text crossing a rule area does not "
                                       "count (R3: Reference text crosses area A, body outside)")
def test_field_text_crossing_an_area_counts(flags_out):
    for netlist in ("net10.xml", "net11.xml"):
        assert not _flag_mismatches(FLAGS_DIR / netlist, flags_out) & FIELD_TEXT_GAP


def test_flag_text_variables_resolve_as_kicad(flags_out):
    kicad = {c.get("ref"): c.findtext("description") or ""
             for c in _kicad_components(FLAGS_DIR / "net10.xml")}
    ours = {ref: c.get("description") or "" for ref, c in _first_units(flags_out).items()}
    assert {ref: ours.get(ref) for ref in kicad if ours.get(ref) != kicad[ref]} == {}


@pytest.mark.parametrize("bom", ["bom10.csv", "bom11.csv"])
def test_bom_lists_the_references_kicad_lists(bom_out, bom):
    assert sorted(_our_bom(bom_out)) == sorted(_kicad_bom(bom))


def test_bom_dnp_matches_kicad(bom_out):
    kicad, ours = _kicad_bom("bom10.csv"), _our_bom(bom_out)
    assert {ref for ref in kicad if kicad[ref] != ours.get(ref)} \
        - FIELD_TEXT_GAP - MULTI_UNIT_DNP == set()


@pytest.mark.xfail(strict=True, reason="KH-1503: KiCad's BOM marks U2 DNP (unit 2 "
                                       "in a dnp area); bom_manager keeps unit 1's flag")
def test_bom_marks_a_reference_dnp_when_any_unit_is(bom_out):
    kicad, ours = _kicad_bom("bom10.csv"), _our_bom(bom_out)
    assert {r: ours.get(r) for r in MULTI_UNIT_DNP} == {r: kicad[r] for r in MULTI_UNIT_DNP}


def test_sweep_flags_match_kicad_netlist(sweep_out):
    assert _flag_mismatches(SWEEP_DIR / "sweep10.xml", sweep_out) - SWEEP_FIELD_TEXT_GAP == set()


@pytest.mark.xfail(strict=True, reason="KH-1131: a field's text crossing a rule area does not "
                                       "count (sweep rows F0, F1: Value text only)")
def test_sweep_field_text_rows_count(sweep_out):
    assert not _flag_mismatches(SWEEP_DIR / "sweep10.xml", sweep_out) & SWEEP_FIELD_TEXT_GAP
