"""Shared local input and result conventions."""

import argparse
import json
import stat
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "fixtures"
LIMIT = 2_000_000


def require(condition, message="invalid structure"):
    if not condition:
        raise ValueError(message)


def read(path):
    path = Path(path)
    require(stat.S_ISREG(path.stat().st_mode), "regular file required")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    require(len(data) <= LIMIT, "file over 2 MB")
    return data.decode("utf-8")


def unique(pairs):
    d = dict(pairs)
    require(len(d) == len(pairs), "duplicate JSON key")
    return d


def finite(token):
    try:
        n = Decimal(token)
    except InvalidOperation as exc:
        raise ValueError("unsupported decimal") from exc
    require(n.is_finite(), "nonfinite number")
    return n


def load(path, keys):
    data = json.loads(
        read(path), object_pairs_hook=unique, parse_float=finite, parse_constant=finite
    )
    fields(data, "version " + keys)
    require(type(data["version"]) is int and data["version"] == 1, "expected version 1")
    return data


def fields(item, keys):
    require(isinstance(item, dict) and set(item) == set(keys.split()), "expected fields: " + keys)


def string(value):
    require(
        isinstance(value, str) and value.strip() and value.strip() == value,
        "nonblank trimmed text required",
    )
    return value


def items(values, allow_empty=False):
    require(
        isinstance(values, list) and (allow_empty or values),
        "expected a list with required entries",
    )
    return values


def names(values, allow_empty=False):
    values = [string(v) for v in items(values, allow_empty)]
    require(len(set(values)) == len(values), "duplicate identifier")
    return values


def index(rows):
    result = {}
    for row in items(rows):
        require(isinstance(row, dict) and "id" in row, "missing id")
        key = string(row["id"])
        require(key not in result, "duplicate id")
        result[key] = row
    return result


def cli(action, options):
    parser = argparse.ArgumentParser(description=action.__doc__)
    for option, help_text in options.items():
        parser.add_argument("--" + option, required=True, help=help_text)
    try:
        ok, report = action(**vars(parser.parse_args()))
        print(json.dumps({"ok": bool(ok), **report}, sort_keys=True, allow_nan=False))
        return 0 if ok else 1
    except (ValueError, OSError, ImportError, RecursionError, OverflowError) as exc:
        print("Input or dependency error:", exc, file=sys.stderr)
        return 2
