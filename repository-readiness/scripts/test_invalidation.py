from test_readiness import rr


def test_stale(record):
    record["observations"][0]["result"] = "verified"
    assert rr.summary(record, rr.CONFIG)["verdict"] == "demonstrated"
    for args in [{"changed": ["service"]}, {"now": "2099-01-01T00:00:00Z"}]:
        s = rr.summary(record, rr.CONFIG, **args)
        assert s["results"]["pair"] == "stale" and s["verdict"] == "undemonstrated"
    assert rr.summary(record, rr.CONFIG | {"required": ["01"]})["verdict"] == "undemonstrated"
    assert rr.summary(record, rr.CONFIG | {"policy": "new"})["verdict"] == "undemonstrated"
