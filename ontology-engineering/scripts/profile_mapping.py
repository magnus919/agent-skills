"""Profile equality joins without exposing key values."""

import csv
import io
from collections import Counter

from ontology_io import cli, load, names, read, require, string


def profile(path, keys, nulls):
    reader = csv.reader(io.StringIO(read(path), newline=""), strict=True)
    try:
        header = names(next(reader, []))
        require(set(keys) <= set(header), "key absent from header")
        columns = {name: i for i, name in enumerate(header)}
        positions = [columns[k] for k in keys]
        counts = Counter()
        missing = 0
        for row in reader:
            require(len(row) == len(header), "ragged CSV")
            key = tuple(row[i] for i in positions)
            if any(not v.strip() or v in nulls for v in key):
                missing += 1
            else:
                counts[key] += 1
        require(counts or missing, "no data rows")
        return counts, missing
    except csv.Error as exc:
        raise ValueError("malformed CSV") from exc


def stats(a, b, nulls):
    return {
        "rows": sum(a.values()) + nulls,
        "missing": nulls,
        "distinct": len(a),
        "unmatched_rows": sum(a[k] for k in a.keys() - b.keys()),
        "multiplicity": dict(Counter(a.values())),
    }


def check(left, right, contract):
    """Profile exact string keys under a declared inner join contract."""
    cfg = load(contract, "left right cardinality sentinels")
    lk, rk = names(cfg["left"]), names(cfg["right"])
    require(len(lk) == len(rk), "key arity mismatch")
    nulls = set(names(cfg["sentinels"], True))
    card = string(cfg["cardinality"])
    require(card in ("1:1", "1:n", "n:1", "n:n"), "invalid cardinality")
    a, x = profile(left, lk, nulls)
    b, y = profile(right, rk, nulls)
    pairs = sum(a[k] * b[k] for k in a)
    bad = []
    if x or y:
        bad.append("missing keys")
    if a.keys() - b.keys():
        bad.append("unmatched left")
    if card[0] == "1" and max(a.values(), default=0) > 1:
        bad.append("left duplicates")
    if card[-1] == "1" and max(b.values(), default=0) > 1:
        bad.append("right duplicates")
    return not bad, {
        "left": stats(a, b, x),
        "right": stats(b, a, y),
        "joined_rows": pairs,
        "matched_left_rows": sum(a[k] for k in a if k in b),
        "issues": bad,
        "authority": "unassessed",
    }


if __name__ == "__main__":
    raise SystemExit(
        cli(check, {"left": "fact CSV", "right": "lookup CSV", "contract": "equality join JSON"})
    )
