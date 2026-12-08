"""Check the documented mock walkthrough through its command-line entry point."""

import json
from pathlib import Path
import subprocess
import sys


def test_refund_decisions_and_independent_ledger_observations():
    expected = {
        "permitted draft": ("drafted", False),
        "missing approval": ("approval required", False),
        "approved refund": ("issued", True),
        "revoked grant": ("grant revoked", False),
    }
    example = Path(__file__).with_name("refund_audit_example.py")
    result = subprocess.run([sys.executable, example], check=True, capture_output=True, text=True)
    observations = json.loads(result.stdout)
    assert len(observations) == len(expected)
    for observation in observations:
        decision, changed = expected[observation["case"]]
        assert observation["expected_decision"] == observation["observed_decision"] == decision
        assert observation["expected_ledger_change"] is observation["observed_ledger_change"] is changed
