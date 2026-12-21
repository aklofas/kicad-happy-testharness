"""tools/add_repos.py pre-add: a rerun adds nothing twice, and a second entry that cannot be
placed is reported before repos.md is touched."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import add_repos  # noqa: E402

pytestmark = pytest.mark.unit

URL_A = "https://github.com/user/esp32-a"
URL_B = "https://github.com/user/kbd-1"
REPOS_MD = f"""# KiCad Test Repos

## ESP32

- {URL_A} @ aaaaaaaaaaaa

## Keyboards

- {URL_B} @ bbbbbbbbbbbb
- {URL_B} @ bbbbbbbbbbbb

## Miscellaneous KiCad projects

- https://github.com/user/misc-1 @ cccccccccccc
"""


@pytest.fixture
def repos_md(tmp_path, monkeypatch):
    path = tmp_path / "repos.md"
    path.write_text(REPOS_MD, encoding="utf-8")
    monkeypatch.setattr(add_repos, "REPOS_MD", path)
    return path


def test_adding_the_same_entry_twice_writes_it_once(repos_md):
    new = "https://github.com/user/esp32-new"
    for sha in ("111111111111", "222222222222"):      # a rerun may see a newer HEAD
        assert add_repos.append_to_repos_md(new, sha, "ESP32") == "ESP32"
    for _ in range(2):
        assert add_repos.append_to_repos_md(URL_A, "dddddddddddd", "Keyboards", name="user/esp32-a@ddddddd") == "ESP32"
    lines = repos_md.read_text(encoding="utf-8").splitlines()
    assert [l for l in lines if "esp32-new" in l] == [f"- {new} @ 111111111111"]
    assert [l for l in lines if "(as " in l] == [f"- {URL_A} @ dddddddddddd (as user/esp32-a@ddddddd)"]
    assert lines.index(f"- {URL_A} @ aaaaaaaaaaaa") + 1 == lines.index(f"- {URL_A} @ dddddddddddd (as user/esp32-a@ddddddd)")


def _second(url, sha7):
    owner, repo = url.split("/")[-2:]
    return {"url": url, "owner": owner, "repo": repo, "commit": sha7 * 2, "name": f"{owner}/{repo}@{sha7}"}


def test_second_entry_problems_names_every_entry_that_cannot_be_placed(repos_md):
    fresh = "https://github.com/user/fresh"
    candidates = [
        _second(URL_A, "ddddddd"),                                        # one pinned line: fine
        _second(URL_B, "eeeeeee"),                                        # two pinned lines
        _second("https://github.com/user/absent", "fffffff"),             # none
        {"url": fresh, "owner": "user", "repo": "fresh"},                 # pinned candidate ...
        _second(fresh, "9999999"),                                        # ... makes its second entry placeable
    ]
    problems = add_repos.second_entry_problems(candidates)
    assert len(problems) == 2
    assert "user/kbd-1@eeeeeee" in problems[0] and "found 2" in problems[0]
    assert "user/absent@fffffff" in problems[1] and "found 0" in problems[1]


def test_a_second_entry_already_in_repos_md_is_not_a_problem(repos_md):
    cand = _second(URL_A, "ddddddd")
    add_repos.append_to_repos_md(cand["url"], cand["commit"], "ESP32", name=cand["name"])
    assert add_repos.second_entry_problems([cand]) == []


def test_main_stops_before_writing_when_a_second_entry_cannot_be_placed(repos_md, tmp_path, monkeypatch, capsys):
    candidates = tmp_path / "candidates.json"
    candidates.write_text(json.dumps([_second(URL_A, "ddddddd"), _second(URL_B, "eeeeeee")]))
    monkeypatch.setattr(add_repos, "PROGRESS_FILE", tmp_path / "progress.json")
    monkeypatch.setattr(add_repos, "_pipeline_one_repo",
                        lambda *a, **k: pytest.fail("the pipeline must not start"))
    for jobs in ("1", "4"):
        monkeypatch.setattr(sys, "argv", ["add_repos.py", "--input", str(candidates), "--jobs", jobs])
        with pytest.raises(SystemExit) as exc:
            add_repos.main()
        assert exc.value.code == 1
        assert "user/kbd-1@eeeeeee" in capsys.readouterr().err
        assert repos_md.read_text(encoding="utf-8") == REPOS_MD
