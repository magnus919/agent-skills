"""Verify raw evidence and create a treatment-blind review queue on stdout."""

import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows():
    records = []
    for wave, cases in [("first", range(4)), ("confirm", range(4, 6))]:
        batch = [json.loads(line) for line in (HERE / f"{wave}.jsonl").read_text().splitlines()]
        keys = Counter((d["case"], d["order"], d["arm"]) for d in batch)
        expected = Counter((i, r, a) for i in cases for r in range(2) for a in "ABC")
        if keys != expected:
            raise ValueError(f"Unexpected roster in {wave}")
        records.extend(batch)
    for i in range(6):
        for r in range(2):
            group = [x for x in records if (x["case"], x["order"]) == (i, r)]
            if len({x["image"] for x in group}) != 1:
                raise ValueError("Different inputs")
            if any(not x["answer"] or x["finish"] not in ("stop", "length") for x in group):
                raise ValueError("Missing answer")
    random.Random(4141).shuffle(records)
    return records


if __name__ == "__main__":
    for j, row in enumerate(rows()):
        if len(sys.argv) > 1:
            pic = Path(sys.argv[1]) / f"{row['case']}-{row['order']}.png"
            if hashlib.sha256(pic.read_bytes()).hexdigest() != row["image"]:
                raise ValueError("Input hash mismatch")
        print(
            json.dumps(
                {"id": j, "case": row["case"], "order": row["order"], "answer": row["answer"]}
            )
        )
