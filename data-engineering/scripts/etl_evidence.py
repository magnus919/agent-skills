"""Shared local input and reporting contract for bounded ETL checks."""
import argparse
import json
import os
import stat
from contextlib import contextmanager

MAX_BYTES = 4 * 1024 * 1024
MAX_ROWS = 10000


def require(ok):
    if not ok:
        raise ValueError("invalid evidence")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def integer(text):
    require(len(text.lstrip("-")) <= 38)
    return int(text)


def unsupported(text):
    raise ValueError("expected integer")


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_int=integer,
                      parse_constant=unsupported, parse_float=unsupported)


@contextmanager
def opened(path):
    before = os.stat(path)
    require(stat.S_ISREG(before.st_mode))
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    fd = os.open(path, flags)
    try:
        info = os.fstat(fd)
        require(os.path.samestat(before, info) and stat.S_ISREG(info.st_mode) and info.st_size <= MAX_BYTES)
        yield fd, info
    finally:
        os.close(fd)


def read(fd, info):
    with os.fdopen(fd, "rb", closefd=False) as stream:
        raw = stream.read(MAX_BYTES + 1)
    after = os.fstat(fd)
    require(len(raw) == info.st_size == after.st_size and info.st_mtime_ns == after.st_mtime_ns)
    return raw.decode("utf-8")


class Parser(argparse.ArgumentParser):
    def print_help(self, file=None):
        print(json.dumps({"status": "help", "usage": self.format_help()}))
        self.exit(2)

    def error(self, message):
        raise ValueError("usage")


def label(value):
    require(type(value) is str and value.isprintable() and value.strip() == value and value)


def main(description, compare):
    parser = Parser(description=description, allow_abbrev=False)
    parser.add_argument("expected")
    parser.add_argument("observed")
    try:
        args = parser.parse_args()
        with opened(args.expected) as left, opened(args.observed) as right:
            require(not os.path.samestat(left[1], right[1]))
            counts = compare(read(*left), read(*right))
            for fd, initial in (left, right):
                final = os.fstat(fd)
                require(initial.st_size == final.st_size and
                        initial.st_mtime_ns == final.st_mtime_ns and
                        initial.st_ctime_ns == final.st_ctime_ns)
        code = int(any(counts.values()))
    except (OSError, ValueError, RecursionError):
        counts = {}
        code = 2
    print(json.dumps(dict(status=("match", "discrepancy", "invalid")[code],
                          differences=counts), sort_keys=True))
    return code
