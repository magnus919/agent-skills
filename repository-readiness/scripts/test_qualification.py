"""Exercise portable local qualification across fresh workers and changing inputs."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("readiness.py")


def test_fresh_worker_and_rolling_pair(tmp_path):
    source = tmp_path / "first"
    target = tmp_path / "second"

    def execute(store, *args, expected=0):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--store", str(store), *args], capture_output=True, text=True
        )
        assert proc.returncode == expected, proc.stderr
        return json.loads(proc.stdout) if not expected else proc.stderr

    def append(store, row):
        candidate = tmp_path / "assessment.json"
        candidate.write_text(json.dumps(row))
        return execute(store, "record", "--file", str(candidate), "--apply")

    execute(source, "init", "--apply")
    row = json.loads((SCRIPT.parents[1] / "templates/assessment.json").read_text())
    client = tmp_path / "client"
    service = tmp_path / "service"
    client.mkdir()
    service.mkdir()
    (client / "render.py").write_text("import json,sys\nprint(json.load(sys.stdin).get('total','missing'))\n")

    def trial(payload):
        (service / "response.json").write_text(json.dumps(payload))
        return subprocess.check_output(
            [sys.executable, str(client / "render.py")],
            input=(service / "response.json").read_text(),
            text=True,
        ).strip()

    assert trial({"total": 4}) == "4"
    assert trial({"amount": 4}) == "missing"
    first = append(source, row)
    assert first["claims"]["cart"]["verdict"] == "failed"
    shutil.copytree(source, target)
    assert execute(target, "validate")["head"] == first["head"]
    assert (
        execute(target, "invalidated", "--changed", "service")["claims"]["cart"]["results"]["pair"] == "stale"
    )
    assert trial({"total": 4, "amount": 4}) == "4"
    row.update(
        id="A2", parent=first["head"], observed="2025-01-03T00:00:00Z", ingested="2025-01-03T01:00:00Z"
    )
    row["inputs"]["service"] = "s2"
    row["observations"][0].update(result="verified", reference="corrected")
    row["findings"][0].update(
        status="resolved",
        mitigation={"id": "M1", "revision": "s2", "author": "author"},
        verification={"id": "V1", "counterexample": "receipt1", "replay": "corrected", "verifier": "sam"},
    )
    second = append(target, row)
    assert second["claims"]["cart"]["verdict"] == "demonstrated"
    row.update(
        id="A3",
        parent=second["head"],
        rule="r2",
        observed="2025-01-04T00:00:00Z",
        ingested="2025-01-04T01:00:00Z",
        findings=[],
    )
    row["requirements"].append(
        {
            "id": "reversal",
            "check": "45",
            "inputs": ["service"],
            "rationale": "reversal",
            "class": "mandatory",
        }
    )
    third = append(target, row)
    assert third["claims"]["cart"]["gaps"] == ["reversal"]
    delta = execute(target, "compare", "--before", "A2", "--after", "A3")
    assert delta["rule_changed"] and delta["scope_changed"] and not delta["inputs_changed"]
    assert len((target / "history.jsonl").read_text().splitlines()) == 3
    assert execute(source, "status")["head"] == first["head"]


def test_standalone_and_interruption(tmp_path):
    store = tmp_path / "project"
    store.mkdir()
    check = store / "check.py"
    check.write_text("import sys\nsys.exit(0)\n")
    assert subprocess.run([sys.executable, str(check)]).returncode == 0
    assert not (store / "result.json").exists()
    check.write_text(
        "import json,pathlib\npathlib.Path('result.json').write_text(json.dumps({'completed':['smoke']}))\n"
    )
    subprocess.run([sys.executable, str(check)], cwd=store, check=True)
    assert json.loads((store / "result.json").read_text())["completed"] == ["smoke"]


def test_stale_at_commit(rr, tmp_path):
    import pytest

    with pytest.raises(ValueError, match="expired"):
        rr.write(tmp_path / "new.json", "{}", True, [rr.stamp("2001-01-01T00:00:00Z")])
    assert not (tmp_path / "new.json").exists()


def test_profiles_and_independent_install(tmp_path):
    root = SCRIPT.parents[1]
    copy = tmp_path / root.name
    shutil.copytree(root, copy)
    for profile, count in [("local-patch", 36), ("publish", 45), ("rollout", 60), ("maintain", 9)]:
        result = subprocess.check_output(
            [sys.executable, str(copy / "scripts" / SCRIPT.name), "profile", "--profile", profile],
            cwd=tmp_path,
        )
        assert len({item["id"] for item in json.loads(result)}) == count
