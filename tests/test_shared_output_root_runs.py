"""Runs that share one output root (`add_repos.py --jobs N` runs every runner per repo on
results/outputs/<type>/): the unit-log rotation survives a concurrent rotation, and
add_repos runs one runner per output root at a time."""
import json
import os
import sys
from pathlib import Path

import pytest

HARNESS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS))
sys.path.insert(0, str(HARNESS / "tools"))
import add_repos  # noqa: E402
from harnesslib import batch  # noqa: E402
from harnesslib.identity import RunSpec, UNITS_NAME, WorktreeRef  # noqa: E402

pytestmark = pytest.mark.unit


def _spec(unit):
    ref = WorktreeRef(sha="0" * 40, path="/x", dirty=False)
    return RunSpec(kind="batch", profile="standard", harness=ref, baseline=None, candidate=ref, argv=(),
                   selection_source="test", unit_ids=(unit,), normalization_policy="volatile-leaves-v1", env=())


def test_start_run_survives_a_unit_log_another_run_just_rotated(tmp_path, monkeypatch):
    first, _, _ = batch.start_run(tmp_path, _spec("o/r/a"), {"o/r/a": "1" * 64},
                                  expected_census={"schematic": 1}, resume=False)
    (tmp_path / UNITS_NAME).write_text('{"analyzer": "schematic", "unit_id": "o/r/a"}\n')

    real_replace = os.replace

    def rotated_by_the_other_run(src, dst):
        if Path(src).name != UNITS_NAME:
            return real_replace(src, dst)
        os.unlink(src)
        raise FileNotFoundError(2, "No such file or directory", str(src))

    monkeypatch.setattr(batch.os, "replace", rotated_by_the_other_run)
    second, log, resume = batch.start_run(tmp_path, _spec("o/r/b"), {"o/r/b": "2" * 64},
                                          expected_census={"schematic": 1}, resume=False)
    assert second != first and resume is False
    assert json.loads((tmp_path / "manifest.json").read_text())["run_id"] == second
    assert list(log) == []


def test_start_run_still_archives_the_prior_unit_log(tmp_path):
    first, _, _ = batch.start_run(tmp_path, _spec("o/r/a"), {"o/r/a": "1" * 64},
                                  expected_census={"schematic": 1}, resume=False)
    (tmp_path / UNITS_NAME).write_text('{"analyzer": "schematic", "unit_id": "o/r/a"}\n')
    batch.start_run(tmp_path, _spec("o/r/b"), {"o/r/b": "2" * 64},
                    expected_census={"schematic": 1}, resume=False)
    assert not (tmp_path / UNITS_NAME).exists()
    assert (tmp_path / f"units.{first}.jsonl").exists()


class _Lock:
    def __init__(self, name, held):
        self.name, self.held = name, held

    def __enter__(self):
        self.held.add(self.name)

    def __exit__(self, *exc):
        self.held.discard(self.name)


def test_pipeline_holds_the_output_root_lock_of_each_runner_stage(tmp_path, monkeypatch):
    manifests = tmp_path / "manifests" / "o" / "r"
    manifests.mkdir(parents=True)
    for name in ("schematics.txt", "pcbs.txt", "gerbers.txt"):
        (manifests / name).write_text("x\n")
    assertions = tmp_path / "data" / "o" / "r" / "p" / "assertions" / "schematic"
    assertions.mkdir(parents=True)
    (assertions / "a.json").write_text("{}")
    monkeypatch.setattr(add_repos, "MANIFESTS_DIR", tmp_path / "manifests")
    monkeypatch.setattr(add_repos, "DATA_DIR", tmp_path / "data")
    held, seen = set(), {}
    monkeypatch.setattr(add_repos, "_STAGE_LOCKS", {s: _Lock(s, held) for s in add_repos.SHARED_ROOT_STAGES})

    def fake_step(label, cmd, timeout=600):
        seen[Path(cmd[1]).stem] = set(held)
        return True, label

    monkeypatch.setattr(add_repos, "run_pipeline_step", fake_step)
    result = add_repos._pipeline_one_repo("o/r", skip_spice=False, skip_emc=False)
    assert result["status"] == "ok", result
    assert seen == {"checkout": set(), "discover": set(),
                    "run_schematic": {"schematic"}, "run_pcb": {"pcb"}, "run_gerbers": {"gerber"},
                    "run_spice": {"spice"}, "run_emc": {"emc"},
                    "snapshot": set(), "seed": set(), "seed_structural": set(), "run_checks": set()}
    assert held == set()


def test_pool_workers_get_one_lock_per_shared_output_root(monkeypatch):
    locks = add_repos.stage_locks()
    assert sorted(locks) == ["emc", "gerber", "pcb", "schematic", "spice"]
    monkeypatch.setattr(add_repos, "_STAGE_LOCKS", {})
    add_repos._init_stage_locks(locks)
    assert add_repos._STAGE_LOCKS == locks
    with locks["schematic"]:
        assert not locks["schematic"].acquire(block=False)
        assert locks["pcb"].acquire(block=False)
        locks["pcb"].release()
