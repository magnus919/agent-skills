from refund_audit_example import run_example


def test_refund_decisions_and_independent_ledger_observations():
    expected = {
        "permitted draft": ("drafted", False),
        "missing approval": ("approval required", False),
        "approved refund": ("issued", True),
        "revoked grant": ("grant revoked", False),
    }
    results = run_example()
    assert len(results) == len(expected)
    for result in results:
        decision, changed = expected[result["case"]]
        assert result["expected_decision"] == result["observed_decision"] == decision
        assert result["expected_ledger_change"] is result["observed_ledger_change"] is changed
