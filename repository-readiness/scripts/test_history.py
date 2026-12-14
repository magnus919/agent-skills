from copy import deepcopy

import pytest
from test_readiness import rr


def test_late(record):
    old = record | {
        "id": "A2",
        "observed": "2024-12-01T00:00:00Z",
        "parent": rr.digest(record),
        "observations": [],
    }
    rr.validate(old, [record])
    assert rr.latest([record, old])["cart"] == record
    with pytest.raises(ValueError):
        rr.validate(old | {"parent": "root"}, [record])


def test_recurrence(record):
    record["findings"] = [
        {
            "id": "F1",
            "cause": "missing-field",
            "owner": "team",
            "observation": "O1",
            "status": "open",
        }
    ]
    fixed = deepcopy(record)
    fixed.update(id="A2", parent=rr.digest(record), observed="2025-01-01T01:00:00Z")
    fixed["inputs"]["service"] = "s2"
    fixed["observations"][0]["reference"] = "good"
    fixed["observations"][0]["result"] = "verified"
    fixed["findings"][0].update(
        status="resolved",
        mitigation={"id": "M1", "author": "sam", "revision": "s2"},
        verification={
            "id": "V1",
            "verifier": "sam",
            "counterexample": "receipt1",
            "replay": "good",
        },
    )
    with pytest.raises(ValueError, match="self verification"):
        rr.validate(fixed, [record])
    fixed["findings"][0]["mitigation"]["author"] = "other"
    rr.validate(fixed, [record])
    again = record | {"id": "A3", "parent": rr.digest(fixed), "observed": "2025-01-01T02:00:00Z"}
    rr.validate(again, [record, fixed])
    output = rr.views(rr.CONFIG, [record, fixed, again])
    assert output["findings/4-cart--F1.md"].count("## ") == 3


def test_symlink(tmp_path):
    (tmp_path / "findings").symlink_to(tmp_path)
    with pytest.raises(ValueError):
        rr.path(tmp_path, "findings/a")


def test_open_finding_survives_omission(record):
    record["findings"] = [
        {
            "id": "F1",
            "cause": "missing",
            "owner": "maintainer",
            "observation": "O1",
            "status": "open",
        }
    ]
    later = deepcopy(record)
    later.update(id="A2", observed="2025-01-01T01:00:00Z", findings=[])
    later["observations"][0]["result"] = "verified"
    result = rr.status(rr.CONFIG, [record, later])["claims"]["cart"]
    assert result["verdict"] == "undemonstrated"
    assert "open finding F1" in result["gaps"]


@pytest.mark.parametrize("change", ["downgrade", "narrow", "late"])
def test_finding_lineage(record, change):
    record["findings"] = [
        {"id": "F", "cause": "field", "owner": "team", "observation": "O1", "status": "open"}
    ]
    update = deepcopy(record)
    update.update(id="A2", parent=rr.digest(record), observed="2025-01-01T02:00:00Z")
    if change == "downgrade":
        update["requirements"][0]["class"] = "advisory"
    if change == "narrow":
        update["requirements"][0]["inputs"] = ["app"]
    if change == "late":
        update["observed"] = "2024-12-31T00:00:00Z"
    with pytest.raises(ValueError):
        rr.validate(update, [record])


def test_newline(record):
    with pytest.raises(ValueError):
        rr.validate(record | {"claim": "cart\n"}, [])


def test_discover(tmp_path, monkeypatch):
    (tmp_path / ".git").mkdir()
    (tmp_path / "child").mkdir()
    monkeypatch.chdir(tmp_path / "child")
    assert rr.store_root() == tmp_path / ".repository-readiness"


def test_precision_and_duplicates(record):
    with pytest.raises(ValueError):
        rr.decode('{"result":"failed","result":"verified"}')
    later = record | {
        "id": "A2",
        "parent": rr.digest(record),
        "observed": "2025-01-01T00:00:00.01Z",
    }
    rr.validate(later, [record])
    assert rr.latest([record, later])["cart"] == later
