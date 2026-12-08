"""Check the refund example's local validation commands."""

import json
from pathlib import Path
import subprocess
import sys

import pytest


SCRIPT = Path(__file__).with_name("check_refund_traces.py")
ASSETS = SCRIPT.parents[1] / "assets"
AUDIT_ID = "example.refund.audit_id"


def run_check(*options):
    return subprocess.run([sys.executable, SCRIPT, *options], capture_output=True, text=True)


def test_resolves_both_service_audit_records():
    result = run_check()
    assert result.returncode == 0
    assert result.stdout.splitlines() == [
        "draft_refund: drafted (record 79e6b5c1), no refund issued",
        "issue_refund: approval_required (record b8cd34a2), no refund issued",
    ]


@pytest.mark.parametrize("broken_id", [None, "00000000"])
def test_broken_audit_link_keeps_standard_samples_valid(tmp_path, broken_id):
    samples = json.loads((ASSETS / "refund-traces.json").read_text())
    attributes = samples[-1]["span"]["attributes"]
    audit_link = next(item for item in attributes if item["name"] == AUDIT_ID)
    if broken_id is None:
        attributes.remove(audit_link)
    else:
        audit_link["value"] = broken_id
    broken_trace = tmp_path / "traces.json"
    broken_trace.write_text(json.dumps(samples))

    good_projection = run_check("--standard-samples")
    broken_projection = run_check("--standard-samples", "--traces", broken_trace)
    assert good_projection.returncode == broken_projection.returncode == 0
    assert json.loads(good_projection.stdout) == json.loads(broken_projection.stdout)

    result = run_check("--traces", broken_trace)
    assert result.returncode == 1
    assert "Missing service audit record" in result.stderr


def test_rejects_wrong_business_outcome_with_an_intact_link(tmp_path):
    records = json.loads((ASSETS / "refund-service-audit.json").read_text())
    records[-1]["refund_issued"] = True
    broken_records = tmp_path / "records.json"
    broken_records.write_text(json.dumps(records))

    result = run_check("--records", broken_records)
    assert result.returncode == 1
    assert "Unexpected service outcome" in result.stderr
