#!/usr/bin/env python3
"""Read synthetic refund traces and match tool spans to service audit records."""

import argparse
import json
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets"
AUDIT_ID = "example.refund.audit_id"
EXPECTED_DECISIONS = {"draft_refund": "drafted", "issue_refund": "approval_required"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_outcomes(samples, records):
    audit_by_id = {record["audit_id"]: record for record in records}
    if len(audit_by_id) != len(records):
        raise ValueError("Duplicate service audit ID")

    roots = {
        sample["span"]["trace_id"]: sample["span"]["span_id"]
        for sample in samples
        if "parent_span_id" not in sample["span"]
    }
    outcomes = {}
    observed_traces = set()
    observed_audit_ids = set()
    for sample in samples:
        span = sample["span"]
        attributes = {item["name"]: item["value"] for item in span["attributes"]}
        if attributes["gen_ai.operation.name"] != "execute_tool":
            continue
        trace_id = span["trace_id"]
        if trace_id in observed_traces or roots.get(trace_id) != span["parent_span_id"]:
            raise ValueError(f"Expected one tool span linked to its agent root in {trace_id}")
        observed_traces.add(trace_id)

        audit_id = attributes.get(AUDIT_ID)
        if not audit_id or audit_id not in audit_by_id:
            raise ValueError(f"Missing service audit record for {span['name']} (link: {audit_id})")
        if audit_id in observed_audit_ids:
            raise ValueError(f"Reused service audit ID {audit_id}")
        observed_audit_ids.add(audit_id)

        operation = attributes["gen_ai.tool.name"]
        record = audit_by_id[audit_id]
        if operation in outcomes or record["operation"] != operation:
            raise ValueError(f"Service audit record {audit_id} does not uniquely match {operation}")
        expected = EXPECTED_DECISIONS.get(operation)
        if expected is None or record["decision"] != expected or record["refund_issued"] is not False:
            raise ValueError(f"Unexpected service outcome in record {audit_id}")
        outcomes[operation] = audit_id

    if outcomes.keys() != EXPECTED_DECISIONS.keys() or observed_audit_ids != audit_by_id.keys():
        raise ValueError("Expected two traces, each with its own service record")
    return outcomes


def standard_samples(samples, *, wrong_tool_type):
    for sample in samples:
        span = sample["span"]
        attributes = [item for item in span["attributes"] if not item["name"].startswith("example.refund.")]
        yield {"span": {**span, "attributes": [
            {**item, "value": 42} if wrong_tool_type and item["name"] == "gen_ai.tool.name" else item
            for item in attributes
        ]}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--traces", type=Path, default=ASSETS / "refund-traces.json")
    parser.add_argument("--records", type=Path, default=ASSETS / "refund-service-audit.json")
    projection = parser.add_mutually_exclusive_group()
    projection.add_argument("--standard-samples", action="store_true")
    projection.add_argument("--invalid-standard-samples", action="store_true")
    args = parser.parse_args()
    try:
        samples = read_json(args.traces)
        if args.standard_samples or args.invalid_standard_samples:
            print(json.dumps(list(standard_samples(samples, wrong_tool_type=args.invalid_standard_samples))))
        else:
            outcomes = check_outcomes(samples, read_json(args.records))
            for operation, audit_id in outcomes.items():
                print(f"{operation}: {EXPECTED_DECISIONS[operation]} (record {audit_id}), no refund issued")
    except (KeyError, TypeError, ValueError, OSError) as error:
        parser.exit(1, f"Refund trace fixture check failed: {error}\n")


if __name__ == "__main__":
    main()
