#!/usr/bin/env python3
"""Compare independently derived posting and exception multisets."""
import re
from collections import Counter

from etl_evidence import MAX_ROWS, label, main, parse, require


def roster(raw, expected):
    lines = raw.split("\n")
    if lines[-1] == "":
        lines.pop()
    require(int(expected) <= len(lines) <= MAX_ROWS)
    counts = Counter()
    dispositions = {}
    for line in lines:
        row = parse(line)
        require(isinstance(row, dict) and row.keys() == {
            "scope", "record", "line", "disposition", "currency", "minor"})
        for key in ("scope", "record", "line", "disposition", "currency"):
            label(row[key])
        require(row["disposition"] in {"accepted", "excluded", "pending", "quarantined"})
        require(re.fullmatch("[A-Z]{3}", row["currency"]))
        require(type(row["minor"]) is int)
        identity = tuple(row[k] for k in ("scope", "record", "line"))
        require(dispositions.setdefault(identity[:2], row["disposition"]) == row["disposition"])
        counts[identity, row["disposition"], row["currency"], str(row["minor"])] += 1
    if expected:
        require(len({key[0] for key in counts}) == len(lines))
    return counts


def compare(expected, observed):
    left, right = roster(expected, True), roster(observed, False)
    return dict(missing=sum((left-right).values()), extra=sum((right-left).values()))


if __name__ == "__main__":
    raise SystemExit(main(__doc__, compare))
