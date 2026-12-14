from test_readiness import rr


def test_rules(record):
    result = rr.compare(record, record | {"rule": "r2", "observations": []})
    assert result["rule_changed"] and not result["scope_changed"]
    assert result["observations"] == {"pair": ["failed", None]}


def test_missing_and_failed(record):
    record["requirements"].append(record["requirements"][0] | {"id": "peer"})
    s = rr.summary(record, rr.CONFIG)
    assert s["failures"] == ["pair"] and s["gaps"] == ["peer"]


def test_new_receipt(record):
    revised = record | {"observations": [record["observations"][0] | {"reference": "new"}]}
    assert rr.compare(record, revised)["evidence_changed"] == ["O1"]
