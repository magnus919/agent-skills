"""Separate query execution, expectation checks and changes."""

import json
from decimal import Decimal

from ontology_io import cli, fields, index, items, load, require, string


def normalize(value, mode):
    if mode == "scalar":
        require(type(value) in (int, bool, Decimal, str), "expected a scalar")
        return type(value), value
    require(mode in ("set", "bag", "ordered"), "unsupported comparison mode")
    rows = []
    for row in items(value, True):
        require(isinstance(row, dict) and row, "expected nonempty bindings")
        for name, term in row.items():
            string(name)
            require(isinstance(term, dict) and "value" in term, "expected RDF term")
            require(isinstance(term["value"], str), "term must have lexical string")
            if term.get("type") == "iri":
                fields(term, "type value")
                require(not string(term["value"]).startswith("_:"), "blank nodes unsupported")
            else:
                require(term.get("type") == "literal", "expected iri or literal")
                tag = "lang" if "lang" in term else "datatype"
                fields(term, "type value " + tag)
                string(term[tag])
                if tag == "lang":
                    term[tag] = term[tag].lower()
        rows.append(json.dumps(row, sort_keys=True))
    if mode == "set":
        return sorted(set(rows))
    return sorted(rows) if mode == "bag" else rows


def envelope(path):
    data = load(path, "context cases")
    fields(data["context"], "graph data inference query")
    for v in data["context"].values():
        string(v)
    return data["context"], index(data["cases"])


def assess(row, mode, expected):
    if row is None:
        return "omitted", None
    fields(row, "id status result")
    status = string(row["status"])
    if status == "executed":
        actual = normalize(row["result"], mode)
        return ("correct" if expected == actual else "wrong"), actual
    require(
        status in ("abstained", "unavailable") and row["result"] is None, "invalid execution record"
    )
    return status, None


def compare(baseline, candidate, oracle):
    """Compare two run envelopes to pinned evaluation inputs and an independent expectation roster."""
    old, b = envelope(baseline)
    new, c = envelope(candidate)
    spec = load(oracle, "baseline candidate cases")
    require(
        old == spec["baseline"] and new == spec["candidate"], "unapproved context or stale evidence"
    )
    require(old["data"] == new["data"], "mixed input snapshots")
    tests = index(spec["cases"])
    extra = sorted((set(b) | set(c)) - set(tests))
    reports = {}
    ok = not extra
    for key, t in tests.items():
        fields(t, "id mode expected")
        mode = string(t["mode"])
        answer = normalize(t["expected"], mode)
        bs, bv = assess(b.get(key), mode, answer)
        cs, cv = assess(c.get(key), mode, answer)
        comparable = bs in ("correct", "wrong") and cs in ("correct", "wrong")
        reports[key] = {
            "baseline": bs,
            "candidate": cs,
            "changed": (bv != cv if comparable else None),
            "regression": bs == "correct" and cs == "wrong",
            "newly_correct": bs == "wrong" and cs == "correct",
        }
        ok = ok and comparable and cs == "correct"
    return ok, {"cases": reports, "extra": extra, "domain_review": "unassessed"}


if __name__ == "__main__":
    raise SystemExit(
        cli(
            compare,
            {
                "baseline": "previous run JSON",
                "candidate": "proposed run JSON",
                "oracle": "independent expected answers JSON",
            },
        )
    )
