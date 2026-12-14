#!/usr/bin/env python3
"""Emit synthetic transactions and independent expected violations as JSON."""

import json


def suite():
    rows = [
        dict(id="A", category="in-kind", date="2026-12-14", cents=100),
        dict(id="B", category="cash", date="2026-12-15", cents=-40),
        dict(id="C", category="cash", date="2026-12-16", cents=40),
    ]
    yield dict(case="clean", rows=rows, violations=[])
    for name, field, replacements in [
        ("category-loss", "category", {"A": "cash"}),
        ("date-loss", "date", {"A": None, "B": None, "C": None}),
        ("absolute-value", "cents", {"B": 40}),
        ("sign-swap", "cents", {"B": 40, "C": -40}),
    ]:
        changed = [
            {**row, field: replacements.get(row["id"], row[field])}
            for row in rows
        ]
        yield dict(case=name, rows=changed,
                   violations=[[key, field] for key in replacements])


if __name__ == "__main__":
    print(json.dumps(list(suite()), indent=2))
