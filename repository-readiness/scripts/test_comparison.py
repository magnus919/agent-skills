def test_rules(rr, record):
    result = rr.compare(record, record | {"rule": "r2", "observations": []})
    assert not result["rationale_changed"]
    assert result["rule_changed"] and not result["scope_changed"]
    assert result["observations"] == {"pair": ["failed", None]}


def test_missing_and_failed(rr, record):
    record["requirements"].append(record["requirements"][0] | {"id": "peer"})
    s = rr.summary(record, rr.CONFIG)
    assert s["failures"] == ["pair"] and s["gaps"] == ["peer"]


def test_new_receipt(rr, record):
    revised = record | {"observations": [record["observations"][0] | {"reference": "new"}]}
    assert rr.compare(record, revised)["evidence_changed"] == ["O1"]


def test_citation_only(rr, record):
    revised = record | {"requirements": [record["requirements"][0] | {"rationale": "second"}]}
    comparison = rr.compare(record, revised)
    assert comparison["rationale_changed"] and not comparison["scope_changed"]
