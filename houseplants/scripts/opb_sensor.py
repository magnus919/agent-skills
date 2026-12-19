"""Local JTS conversion, range comparison and private write receipts."""

import csv
import hashlib
import json
import math
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from opb_client import Error, directory, private_dir, require, unique

UNITS = {"temp": "°C", "soil_ec": "µS/cm", "soil_moist": "%", "env_humid": "%", "light_lux": "lux"}


def read(path):
    obj = json.loads(
        Path(path).read_text(encoding="utf-8"),
        object_pairs_hook=unique,
        parse_constant=lambda _: require(False),
    )
    require(isinstance(obj, dict))
    return obj


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def instant(ts):
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    require(dt.tzinfo and "T" in ts, "timezone_required")
    return dt.astimezone(timezone.utc)


def build(path):
    cols = {}
    values = {}
    for row in rows(path):
        name = row["measurement"]
        require(UNITS.get(name) == row["unit"], "wrong_unit")
        key = (row["instance_id"], name)
        index = cols.setdefault(key, str(len(cols)))
        rec = values.setdefault(row["timestamp"], {})
        require(index not in rec, "duplicate_sample")
        rec[index] = {"v": float(row["value"])}
    columns = {i: {"id": u, "name": n, "dataType": "NUMBER"} for (u, n), i in cols.items()}
    doc = {
        "docType": "jts",
        "version": "1.0",
        "header": {"columns": columns},
        "data": [{"ts": t, "f": values[t]} for t in sorted(values, key=instant)],
    }
    samples(doc)
    return doc


def samples(doc):
    require(
        set(doc) == {"docType", "version", "header", "data"}
        and doc["docType"] == "jts"
        and doc["version"] == "1.0"
        and set(doc["header"]) == {"columns"}
    )
    cols = doc["header"]["columns"]
    require(isinstance(cols, dict) and cols and isinstance(doc["data"], list) and doc["data"])
    for k, c in cols.items():
        require(
            k.isdecimal()
            and str(int(k)) == k
            and set(c) <= {"id", "name", "dataType", "renderType", "format"}
            and str(uuid.UUID(c["id"])) == c["id"]
            and c["name"] in UNITS
            and c["dataType"] == "NUMBER"
            and c.get("renderType", "VALUE") == "VALUE"
            and c.get("format", "0.#") == "0.#"
        )
    result = {}
    prev = None
    for rec in doc["data"]:
        ts = instant(rec["ts"])
        require(
            set(rec) == {"ts", "f"} and (prev is None or ts >= prev) and rec["f"], "invalid_record"
        )
        prev = ts
        for i, field in rec["f"].items():
            c = cols[i]
            key = (c["id"], c["name"], ts.isoformat())
            v = field["v"]
            require(
                set(field) == {"v"}
                and type(v) in (int, float)
                and math.isfinite(v)
                and key not in result,
                "invalid_or_duplicate_sample",
            )
            require(UNITS[c["name"]] != "%" or 0 <= v <= 100, "invalid_percentage")
            result[key] = v
    return result


def compare(profile, name, v):
    lo, hi = profile.get("min_" + name), profile.get("max_" + name)
    if type(lo) not in (int, float) or type(hi) not in (int, float) or lo > hi:
        return "unknown"
    return "below" if v < lo else "above" if v > hi else "within"


def assess(series, mapping):
    groups = {}
    for (uid, name, ts), v in series.items():
        pot = mapping[uid]
        g = groups.setdefault(
            (uid, name),
            {
                "instance_id": uid,
                "local_id": pot["local_id"],
                "measurement": name,
                "unit": UNITS[name],
                "first": ts,
                "count": 0,
                "max_gap_seconds": 0,
                "below": 0,
                "above": 0,
                "within": 0,
                "unknown": 0,
                "current_run": 0,
            },
        )
        state = compare(pot.get("profile", {}), name, v)
        gap = (instant(ts) - instant(g.get("last", ts))).total_seconds()
        g.update(
            last=ts,
            latest=v,
            count=g["count"] + 1,
            max_gap_seconds=max(gap, g["max_gap_seconds"]),
            current_run=g["current_run"] + 1 if state == g.get("state") else 1,
            state=state,
        )
        g[state] += 1
    return list(groups.values())


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


@contextmanager
def ledger(client):
    if client.mode != "oauth":
        raise Error(3, "oauth_required")
    fd = private_dir(True)
    try:
        name = client.account + ".sqlite"
        f = os.open(name, os.O_RDWR | os.O_NOFOLLOW | os.O_CREAT, 0o600, dir_fd=fd)
        os.close(f)
        db = sqlite3.connect(directory() / name, isolation_level=None)
        try:
            db.execute("CREATE TABLE IF NOT EXISTS receipts (key TEXT PRIMARY KEY, value TEXT)")
            db.execute("BEGIN IMMEDIATE")
            yield db
            db.commit()
        finally:
            db.close()
    finally:
        os.close(fd)


def upload(client, doc, series):
    records = [(digest(k), digest(float(v))) for k, v in series.items()]
    with ledger(client) as db:
        seen = 0
        for key, value in records:
            row = db.execute("SELECT value FROM receipts WHERE key=?", (key,)).fetchone()
            if row:
                if row[0] == "pending":
                    raise Error(8, "reconcile_pending_upload")
                if row[0] != value:
                    raise Error(5, "sample_conflict")
                seen += 1
        if seen == len(records):
            return {"state": "unchanged"}
        if seen:
            raise Error(5, "partial_overlap")
        db.executemany("INSERT INTO receipts VALUES (?, 'pending')", [(k,) for k, _ in records])
    try:
        status, _ = client.request("sensor-data/upload", "POST", doc)
        if status != 200:
            raise Error(8, "unexpected_upload_status")
    except Error as e:
        if e.status != 8:
            with ledger(client) as db:
                db.executemany("DELETE FROM receipts WHERE key=?", [(k,) for k, _ in records])
        raise
    with ledger(client) as db:
        db.executemany("UPDATE receipts SET value=? WHERE key=?", [(v, k) for k, v in records])
    return {"state": "uploaded", "samples": len(records)}
