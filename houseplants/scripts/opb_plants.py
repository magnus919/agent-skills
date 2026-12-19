"""Plant profiles and keeper workflows."""

import json
import re
import uuid
from urllib.parse import quote

from opb_client import Client, Error, require
from opb_sensor import UNITS, assess, build, compare, digest, ledger, read, rows, samples, upload


def search(c, alias, scope="both", limit=20, offset=0, pages=1):
    require(
        (scope == "mine" and alias is None) or (alias and len(alias.strip()) >= 3),
        "alias_too_short",
    )
    require(1 <= limit <= 200 and offset >= 0 and 1 <= pages <= 100)
    q = {"limit": limit}
    if alias:
        q["alias"] = alias
    if scope != "both":
        q["userplant"] = str(scope == "mine").lower()
    found = {}
    for _ in range(pages):
        try:
            _, p = c.request("plant/search", query=dict(q, offset=offset))
        except Error as exc:
            if not found:
                raise
            return {
                "results": list(found.values()),
                "count": p["count"],
                "scope": scope,
                "truncated": True,
                "next_offset": offset,
                "partial": True,
                "stopped": exc.info,
            }
        batch = p["results"]
        if not isinstance(batch, list) or type(p["count"]) is not int:
            raise Error(7, "invalid_page")
        n = len(found)
        for item in batch:
            found[item["pid"]] = {
                k: item.get(k) for k in ("pid", "display_pid", "alias", "category")
            }
        offset += len(batch)
        if offset >= p["count"]:
            break
        if len(found) == n:
            raise Error(7, "pagination_stalled")
    return {
        "results": list(found.values()),
        "count": p["count"],
        "next_offset": offset if offset < p["count"] else None,
        "truncated": offset < p["count"],
        "scope": scope,
    }


def detail(c, pid, lang=None, include=None):
    require(pid.strip() and pid not in (".", "..") and "/" not in pid)
    if lang:
        require(re.fullmatch("[a-zA-Z]{2}([-_][a-zA-Z]{2})?", lang), "invalid_language")
    _, p = c.request(
        "plant/detail/" + quote(pid, safe="") + "/",
        query={k: v for k, v in {"lang": lang, "include": include}.items() if v},
    )
    if not isinstance(p, dict) or p.get("pid") != pid:
        raise Error(7, "profile_mismatch")
    p.pop("user", None)
    # Optional care can arrive grouped or as individual editable fields.
    care_keys = ("watering", "soil", "pruning", "fertilization", "sunlight")
    if isinstance(p.get("care"), dict):
        for key in care_keys:
            if key in p["care"]:
                p.setdefault(key, p["care"][key])
    elif "care" not in p and any(p.get(key) is not None for key in care_keys):
        p["care"] = {key: p[key] for key in care_keys if key in p}
    p["provenance"] = (
        "private"
        if p.get("user_plant") is True
        else "public"
        if p.get("user_plant") is False or "scientific_synonyms" in p
        else "unknown"
    )
    p["snapshot"] = digest(p)
    return p


def fields(p):
    require(p, "empty_profile")
    for k, v in p.items():
        if k in (
            "display_pid",
            "alias",
            "category",
            "sunlight",
            "watering",
            "fertilization",
            "pruning",
            "soil",
            "origin",
        ):
            limit = (
                100 if k in ("display_pid", "alias", "category") else 255 if k == "origin" else 1000
            )
            require(
                (v is None and k != "display_pid")
                or (isinstance(v, str) and v.strip() and len(v) <= limit)
            )
        else:
            require(
                k.startswith(("min_", "max_"))
                and k[4:] in (*UNITS, "light_mmol")
                and (v is None or (type(v) is int and abs(v) <= 99999999999)),
                "invalid_profile_field",
            )
    ranges(p)


def ranges(p):
    for key in (*UNITS, "light_mmol"):
        lo, hi = p.get("min_" + key), p.get("max_" + key)
        require(lo is None or hi is None or lo <= hi, "inverted_range")


def intent(a, payload):
    if a.dry_run:
        return {
            "state": "preview",
            "operation": a.command,
            "payload": payload,
            "preconditions": "unverified",
        }
    require(a.yes, "confirmation_required")


def mutate(a):
    p = {} if a.command == "plant delete" else read(a.file)
    if a.command != "plant delete":
        fields(p)
    creating = a.command == "plant create"
    deleting = a.command == "plant delete"
    if creating:
        require("display_pid" in p)
    pid = p["display_pid"].lower() if creating else a.pid
    require(pid.strip() and "/" not in pid and pid not in (".", ".."))
    body = p if creating else dict(p, pid=pid)
    preview = intent(a, body)
    if preview:
        return preview
    c = Client()
    if c.mode != "oauth":
        raise Error(3, "oauth_required")
    try:
        old = detail(c, pid, include="care")
    except Error as e:
        if e.status != 4:
            raise
        old = None
    if creating and old:
        if old["provenance"] == "private" and all(k in old and old[k] == v for k, v in p.items()):
            return {"state": "unchanged"}
        raise Error(5, "already_exists")
    if not creating:
        if deleting and (not old or old["provenance"] == "public"):
            return {"state": "absent"}
        if not old:
            raise Error(4, "missing")
        if old["provenance"] == "unknown":
            raise Error(5, "unknown_ownership")
        if not deleting:
            ranges(dict(old, **p))
            if all(k in old and old[k] == v for k, v in p.items()):
                return {"state": "unchanged"}
            if old["provenance"] == "public" and not a.allow_clone:
                raise Error(5, "clone_requires_permission")
        if old["snapshot"] != a.expect:
            raise Error(5, "snapshot_required_or_changed")
        with ledger(c) as db:
            db.execute(
                "INSERT OR IGNORE INTO receipts VALUES (?,?)",
                ("before:" + a.expect, json.dumps(old)),
            )
    method, route, expected = (
        ("POST", "create", 201)
        if creating
        else ("DELETE", "delete", 204)
        if deleting
        else ("PATCH", "update", 200)
    )
    status, _ = c.request("plant/" + route, method, body)
    if status != expected:
        raise Error(8, "unexpected_write_status")
    try:
        if deleting:
            mine = search(c, None, "mine", 200, 0, 100)
            if mine["truncated"] or any(x["pid"] == pid for x in mine["results"]):
                raise Error(8, "delete_unverified")
            return {"state": "deleted", "pid": pid}
        new = detail(c, pid, include="care")
        if new["provenance"] != "private" or any(k not in new or new[k] != v for k, v in p.items()):
            raise Error(8, "unverified")
        return {"state": "created" if creating else "updated", "profile": new}
    except Error:
        raise Error(8, "write_unverified") from None


def register(a):
    body = {"pid": a.pid, "custom_id": a.custom_id, "location_by_IP": a.by_ip}
    require(a.pid.strip() and a.custom_id.strip())
    if a.coords:
        lon, lat = a.coords
        require(-180 <= lon <= 180 and -90 <= lat <= 90)
        body.update(location_lon=lon, location_lat=lat)
    if a.place:
        country, name = a.place
        require(re.fullmatch("[A-Z]{2}", country))
        body.update(location_country=country, location_name=name)
    if a.region:
        require(a.place)
        body["location_region"] = a.region
    preview = intent(a, body)
    if preview:
        return preview
    c = Client()
    with ledger(c) as db:
        key = "instance:" + digest((a.pid, a.custom_id))
        status, r = c.request("sensor-data/instance", "POST", body)
        if status not in (200, 201) or not isinstance(r, dict) or not r.get("id"):
            raise Error(8, "registration_unverified")
        uid = str(uuid.UUID(r["id"]))
        db.execute("INSERT OR REPLACE INTO receipts VALUES (?,?)", (key, uid))
    return {
        "state": "registered" if status == 201 else "existing",
        "id": uid,
        "location_applied": status == 201,
    }


def sensors(a):
    if a.command == "sensor build":
        return build(a.file)
    doc = read(a.file)
    if doc.get("command") == "sensor build":
        doc = doc["data"]
    series = samples(doc)
    if a.command == "sensor assess":
        return assess(series, read(a.map))
    if a.command == "sensor validate" and not a.remote:
        return {"state": "valid", "samples": len(series)}
    preview = intent(
        a,
        {
            "samples": len(series),
            "instances": sorted({i for i, _, _ in series}),
            "payload_sha256": digest(doc),
            "validate_only": a.command == "sensor validate",
        },
    )
    if preview:
        return preview
    c = Client()
    if a.command == "sensor upload":
        return upload(c, doc, series)
    c.request("sensor-data/upload", "POST", doc, {"dry_run": "true"})
    return {"state": "validated", "samples": len(series)}


def lookup(a):
    c = Client()
    if a.command == "plant search":
        require(not a.all or a.pages, "page_budget_required")
        return search(c, a.alias, a.scope, a.limit, a.offset, a.pages if a.all else 1)
    if a.command == "resolve":
        result = search(c, a.name)
        for item in result["results"]:
            item["exact_fields"] = [
                k
                for k in ("pid", "display_pid", "alias")
                if str(item[k]).casefold() == a.name.casefold()
            ]
        result["results"].sort(key=lambda x: not x["exact_fields"])
        result["identity"] = "unconfirmed"
        return result
    if a.command in ("plant detail", "brief"):
        p = detail(c, a.pid, a.lang, a.include or "care")
        if a.command == "plant detail":
            return p
        return {
            "profile": p,
            "requested": a.include,
            "missing": [
                k
                for k in (
                    "care",
                    "poison",
                    "image_license",
                    *["min_" + n for n in UNITS],
                    *["max_" + n for n in UNITS],
                )
                if p.get(k) is None
            ],
            "caution": "Verify identification and safety independently.",
        }
    if a.command == "compare":
        room = read(a.room)
        require(len(set(a.pid)) >= 2 and room and set(room) <= set(UNITS))
        profiles = []
        for pid in dict.fromkeys(a.pid):
            try:
                profiles.append(detail(c, pid))
            except Error as exc:
                if not profiles:
                    raise
                return {
                    "partial": True,
                    "profiles": profiles,
                    "stopped": exc.info,
                    "skipped": list(dict.fromkeys(a.pid))[len(profiles) :],
                }
        result = {}
        for name, v in room.items():
            require(type(v) in (float, int))
            bounds = [(p.get("min_" + name), p.get("max_" + name)) for p in profiles]
            overlap = None
            if all(lo is not None and hi is not None and hi >= lo for lo, hi in bounds):
                low = max(lo for lo, _ in bounds)
                high = min(hi for _, hi in bounds)
                overlap = [low, high] if low <= high else []
            result[name] = {
                "unit": UNITS[name],
                "value": v,
                "overlap": overlap,
                "plants": [
                    {
                        "pid": p["pid"],
                        "provenance": p["provenance"],
                        "bounds": b,
                        "state": compare(p, name, v),
                    }
                    for p, b in zip(profiles, bounds)  # noqa: B905
                ],
            }
        return result
    pots = rows(a.file)
    require(
        pots
        and len({p["local_id"] for p in pots}) == len(pots)
        and all(p["local_id"].strip() for p in pots)
    )
    cache = {}
    output = []
    candidates = {}
    for row in pots:
        item = {"pot": row}
        output.append(item)
        try:
            if not row.get("pid"):
                name = row["name"]
                if name not in candidates:
                    candidates[name] = search(c, name)
                item["candidates"] = candidates[name]
                continue
            pid = row["pid"]
            if pid not in cache:
                cache[pid] = detail(c, pid, a.lang, "*")
            item["proposed_profile"] = cache[pid]
        except Error as e:
            item["error"] = e.info
            if e.status in (3, 6, 7):
                if len(output) == 1:
                    raise
                return {
                    "partial": True,
                    "pots": output,
                    "stopped": e.info,
                    "skipped": [p["local_id"] for p in pots[len(output) :]],
                }
    return {"pots": output, "partial": any("error" in item for item in output)}
