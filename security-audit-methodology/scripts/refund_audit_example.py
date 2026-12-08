#!/usr/bin/env python3
"""Run ordinary refund requests against a local, in-memory teaching mock."""

import json


class MockRefundService:
    def __init__(self, ledger, *, grant_active, approved):
        self._ledger = ledger
        self._grant_active = grant_active
        self._approved = approved

    def decide(self, action):
        if not self._grant_active:
            return "grant revoked"
        if action == "draft":
            return "drafted"
        if action != "issue":
            raise ValueError(f"Unknown mock action: {action}")
        if not self._approved:
            return "approval required"

        self._ledger.append("fictional-refund")
        return "issued"


def run_example():
    cases = (
        ("permitted draft", "draft", True, False, "drafted", False),
        ("missing approval", "issue", True, False, "approval required", False),
        ("approved refund", "issue", True, True, "issued", True),
        ("revoked grant", "issue", False, True, "grant revoked", False),
    )
    results = []
    for name, action, grant_active, approved, expected_decision, expected_change in cases:
        # Only the service writes to this ledger. The review reads it directly.
        ledger = []
        service = MockRefundService(ledger, grant_active=grant_active, approved=approved)
        before = tuple(ledger)
        decision = service.decide(action)
        results.append(
            {
                "case": name,
                "expected_decision": expected_decision,
                "observed_decision": decision,
                "expected_ledger_change": expected_change,
                "observed_ledger_change": tuple(ledger) != before,
            }
        )
    return results


if __name__ == "__main__":
    print(json.dumps(run_example(), indent=2))
