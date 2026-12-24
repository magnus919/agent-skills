#!/usr/bin/env python3
"""Check producer inventory against independently observed metadata."""
import re

from etl_evidence import MAX_ROWS, label, main, parse, require


def inventory(raw, expected):
    obj = parse(raw)
    require(isinstance(obj, dict) and obj.keys() == {
        "schema", "batch", "transform", "continuation_ref", "objects"})
    require(obj["schema"] == "inventory-v1")
    for key in ("batch", "transform", "continuation_ref"):
        label(obj[key])
    rows = obj.pop("objects")
    require(isinstance(rows, list) and int(expected) <= len(rows) <= MAX_ROWS)
    files = {}
    for row in rows:
        require(isinstance(row, dict) and row.keys() == {
            "name", "version", "bytes", "sha256", "records", "unit"})
        for key in ("name", "version", "unit", "sha256"):
            label(row[key])
        require(re.fullmatch("[a-f0-9]{64}", row["sha256"]))
        for key in ("bytes", "records"):
            require(type(row[key]) is int and row[key] >= 0)
        name = row["name"]
        require(name not in files)
        files[name] = row
    return obj, files


def compare(expected, observed):
    context, left = inventory(expected, True)
    other, right = inventory(observed, False)
    require(context == other)
    return dict(missing=len(left.keys() - right.keys()),
                extra=len(right.keys() - left.keys()),
                changed=sum(left[k] != right[k] for k in left.keys() & right.keys()))


if __name__ == "__main__":
    raise SystemExit(main(__doc__, compare))
