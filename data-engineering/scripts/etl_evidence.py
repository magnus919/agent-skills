"""Shared local input and reporting contract for bounded ETL checks."""
import argparse
import json
from pathlib import Path

MAX_BYTES = 4 * 1024 * 1024
MAX_ROWS = 10000


def require(ok):
    if not ok:
        raise ValueError("invalid evidence")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique)


def read(path):
    require(path.is_file())
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    require(len(raw) <= MAX_BYTES)
    return raw.decode("utf-8")


def label(value):
    require(type(value) is str and value.isprintable() and value.strip() == value and value)


def main(description, compare):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("expected", type=Path)
    parser.add_argument("observed", type=Path)
    args = parser.parse_args()
    try:
        require(not args.expected.samefile(args.observed))
        counts = compare(read(args.expected), read(args.observed))
        code = int(any(counts.values()))
    except (OSError, ValueError, RecursionError):
        counts = {}
        code = 2
    print(json.dumps(dict(status=("match", "discrepancy", "invalid")[code],
                          differences=counts), sort_keys=True))
    return code
