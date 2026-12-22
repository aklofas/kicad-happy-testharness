"""The netlist oracle's children run through the harness resolver and build_env, with a
timeout (arch V8, security end-register)."""
import json
import sys
from pathlib import Path

import pytest

HARNESS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS))
from regression import run_netlist_oracle as o  # noqa: E402

pytestmark = pytest.mark.unit

RECORDER = """import json, os, sys
out = sys.argv[sys.argv.index('--output') + 1]
json.dump({"seed": os.environ.get("PYTHONHASHSEED"), "creds": "DIGIKEY_CLIENT_ID" in os.environ,
           "cwd": os.getcwd()}, open(out, "w"))
"""


def _setup(tmp_path, monkeypatch, analyzer_src):
    kh = tmp_path / "kh"
    (kh / "skills" / "kicad" / "scripts").mkdir(parents=True)
    (kh / "skills" / "kicad" / "scripts" / "analyze_schematic.py").write_text(analyzer_src)
    (tmp_path / "board.kicad_sch").write_text("(kicad_sch)")
    monkeypatch.setattr(o, "HARNESS_DIR", tmp_path)
    monkeypatch.setattr(o, "GOLDEN", {"b": "board.kicad_sch"})
    seen = {}

    def fake_export(sch, out, kicad_cli="kicad-cli", timeout=None):
        seen["export_cli"], seen["export_sch"] = kicad_cli, Path(sch)
        assert Path(sch).read_text() == "(kicad_sch)"
        Path(out).write_text("")

    monkeypatch.setattr(o, "export_netlist", fake_export)
    monkeypatch.setattr(o, "kicad_cli_version", lambda cli: f"version-of-{cli}")
    monkeypatch.setattr(o, "analyzer_nets", lambda p: seen.update(json.loads(Path(p).read_text())) or {})
    monkeypatch.setattr(o, "parse_netlist", lambda p: {})
    monkeypatch.setattr(o, "compare", lambda a, b: {"pass": True, "split": [], "merged": []})
    monkeypatch.setattr(o, "_apply_nc_divergence", lambda r: None)
    return kh, seen


def test_analyzer_child_gets_the_harness_env_and_a_private_cwd(tmp_path, monkeypatch):
    monkeypatch.setenv("DIGIKEY_CLIENT_ID", "secret")
    monkeypatch.delenv("PYTHONHASHSEED", raising=False)
    kh, seen = _setup(tmp_path, monkeypatch, RECORDER)
    res = o.run_board("b", kh)
    assert "error" not in res, res
    assert seen["seed"] == "0" and seen["creds"] is False
    assert Path(seen["cwd"]).name.startswith("netlist-oracle-b-")


def test_kicad_cli_runs_on_a_copy_of_the_board(tmp_path, monkeypatch):
    """kicad-cli writes beside its input; the corpus clone stays untouched."""
    kh, seen = _setup(tmp_path, monkeypatch, RECORDER)
    assert "error" not in o.run_board("b", kh)
    assert seen["export_sch"].name == "board.kicad_sch"
    assert tmp_path not in seen["export_sch"].parents


def test_analyzer_child_times_out(tmp_path, monkeypatch):
    kh, _ = _setup(tmp_path, monkeypatch, "import time; time.sleep(30)\n")
    monkeypatch.setattr(o, "ANALYZER_TIMEOUT_S", 1)
    assert "timed out" in o.run_board("b", kh)["error"]


def test_no_home_directory_fallback():
    assert not hasattr(o, "_default_kicad_happy_dir")
    assert "~/Projects" not in (HARNESS / "regression" / "run_netlist_oracle.py").read_text()


def test_dropped_real_pin_on_a_multi_pin_net_fails_the_oracle():
    """code A7-F1: a real pin missing from the analyzer fell outside the shared universe and
    was invisible to split/merged — a genuine false GO on a 3+-pin net."""
    from regression.netlist_oracle import compare
    oracle = {"/SDA": {("U1", "5"), ("U2", "3"), ("R1", "1")}, "/SCL": {("U1", "6"), ("U2", "4")}}
    analyzer = {"/SDA": {("U1", "5"), ("U2", "3")}, "/SCL": {("U1", "6"), ("U2", "4")},
                "+3V3": {("#PWR01", "1")}}
    r = compare(analyzer, oracle)
    assert not r["split"] and not r["merged"]
    assert r["missing_pins"] == ["R1.1"] and r["pass"] is False
    assert compare(oracle, oracle)["pass"] is True


def test_relative_kicad_happy_dir_is_resolved_before_the_private_cwd(tmp_path, monkeypatch):
    """A relative --kicad-happy was joined under the child's temporary cwd, so every board
    reported ERROR "can't open file" while the run still exited 0."""
    kh, seen = _setup(tmp_path, monkeypatch, RECORDER)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(o, "_verify_golden_paths", lambda: None)
    monkeypatch.setattr(sys, "argv", ["run_netlist_oracle.py", "--board", "b", "--kicad-happy", "kh", "--strict", "--json"])
    assert o.main() == 0
    assert seen["seed"] == "0"


def _main(monkeypatch, capsys, *argv):
    monkeypatch.setattr(o, "_verify_golden_paths", lambda: None)
    monkeypatch.setattr(sys, "argv", ["run_netlist_oracle.py", "--board", "b", *argv])
    rc = o.main()
    return rc, capsys.readouterr()


def test_kicad_cli_option_reaches_the_export_and_both_reports(tmp_path, monkeypatch, capsys):
    """The runner used whatever `kicad-cli` came first on PATH, and its reports did not say
    which build wrote the oracle netlist."""
    from regression.netlist_oracle import compare
    kh, seen = _setup(tmp_path, monkeypatch, RECORDER)
    monkeypatch.setattr(o, "compare", compare)  # the text report prints every compare() key
    rc, cap = _main(monkeypatch, capsys, "--kicad-happy", str(kh), "--kicad-cli", "kicad-cli-10.0.8", "--json")
    assert rc == 0 and seen["export_cli"] == "kicad-cli-10.0.8"
    (res,) = json.loads(cap.out)
    assert res["kicad_cli"] == "kicad-cli-10.0.8"
    assert res["kicad_cli_version"] == "version-of-kicad-cli-10.0.8"

    rc, cap = _main(monkeypatch, capsys, "--kicad-happy", str(kh), "--kicad-cli", "kicad-cli-10.0.8")
    assert rc == 0 and "kicad-cli: kicad-cli-10.0.8 (version-of-kicad-cli-10.0.8)" in cap.out

    rc, cap = _main(monkeypatch, capsys, "--kicad-happy", str(kh))
    assert rc == 0 and seen["export_cli"] == "kicad-cli"
    assert "kicad-cli: kicad-cli (version-of-kicad-cli)" in cap.out


def test_an_error_result_still_names_the_kicad_cli(tmp_path, monkeypatch, capsys):
    kh, _ = _setup(tmp_path, monkeypatch, "import sys; sys.exit(3)\n")
    rc, cap = _main(monkeypatch, capsys, "--kicad-happy", str(kh), "--json")
    (res,) = json.loads(cap.out)
    assert "error" in res and res["kicad_cli_version"] == "version-of-kicad-cli"


def test_kicad_cli_version_runs_the_named_binary(monkeypatch):
    calls = []

    def fake_run(cmd, **kw):
        calls.append(cmd)
        return o.subprocess.CompletedProcess(cmd, 0, stdout="10.0.8\n", stderr="")

    monkeypatch.setattr(o.subprocess, "run", fake_run)
    assert o.kicad_cli_version("kicad-cli-10.0.8") == "10.0.8"
    assert calls == [["kicad-cli-10.0.8", "version"]]


def test_a_kicad_cli_that_cannot_report_its_version_stops_the_run(tmp_path, monkeypatch, capsys):
    real = o.kicad_cli_version
    kh, seen = _setup(tmp_path, monkeypatch, RECORDER)
    monkeypatch.setattr(o, "kicad_cli_version", real)
    rc, cap = _main(monkeypatch, capsys, "--kicad-happy", str(kh), "--kicad-cli", "no-such-kicad-cli")
    assert rc == 1 and "no-such-kicad-cli" in cap.err
    assert "seed" not in seen  # no board ran
