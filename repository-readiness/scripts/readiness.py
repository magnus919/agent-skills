#!/usr/bin/env python3
"""Local, append-only assessment snapshots with disposable projections."""

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CHECKS = {row["id"]: row for row in json.loads((ASSETS / "checks-v1.json").read_text(encoding="utf8"))}
SCHEMA = Draft202012Validator(json.loads((ASSETS / "assessment-v1.schema.json").read_text(encoding="utf8")))
CONFIG = {"schema_version": 1, "policy": "local-v1", "required": []}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def encode(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def stamp(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ" if "." in value else "%Y-%m-%dT%H:%M:%SZ")


def unique(rows):
    result = {r["id"]: r for r in rows}
    require(len(rows) == len(result), "duplicate id")
    return result


def validate(record, previous, loading=False):
    error = next(SCHEMA.iter_errors(record), None)
    if error:
        raise ValueError(f"schema violation at {error.json_path} ({error.validator})")
    require(all(not key.startswith(("-", ".")) for key in record["inputs"]), "invalid input name")
    require(
        record["parent"] == (digest(previous[-1]) if previous else "root"),
        "history fork or stale parent",
    )

    stamp(record["observed"])
    require(
        stamp(record["observed"])
        <= stamp(record["ingested"])
        <= datetime.now(timezone.utc).replace(tzinfo=None),
        "invalid chronology",
    )
    requirements = unique(record["requirements"])
    for req in requirements.values():
        require(req["check"] in CHECKS or req["check"].startswith("local-"), "unknown check")
        require(set(req["inputs"]) <= record["inputs"].keys(), "unknown input")
    observations = unique(record["observations"])
    require(
        len({o["requirement"] for o in observations.values()}) == len(observations),
        "duplicate result for one instance",
    )
    for o in observations.values():
        require(o["requirement"] in requirements, "unknown requirement")
        require(
            requirements[o["requirement"]]["class"] != "inapplicable",
            "excluded requirement has result",
        )
        require(stamp(o["expiry"]) > stamp(record["observed"]), "invalid expiry")
    if previous:
        require(stamp(record["ingested"]) >= stamp(previous[-1]["ingested"]), "ingestion order")
    if not loading:
        chronology([*previous, record])
    for d in unique(record["decisions"]).values():
        require(set(d["evidence"]) <= observations.keys(), "unknown decision evidence")
        require(
            stamp(record["observed"]) <= stamp(d["time"]) <= stamp(record["ingested"]),
            "decision outside evidence window",
        )
        if d["action"] in ("grant", "exception"):
            require(
                all(stamp(observations[i]["expiry"]) > stamp(d["time"]) for i in d["evidence"]),
                "expired decision evidence",
            )
        require(stamp(d["expiry"]) > stamp(d["time"]), "invalid decision window")


def chronology(rows):
    unique(rows)
    ingestion_rank = {row["id"]: i for i, row in enumerate(rows)}
    histories = {}
    scopes = {}
    for r in sorted(rows, key=lambda x: stamp(x["observed"])):
        prior = histories.setdefault(r["claim"], [])
        if prior:
            require(prior[-1]["operation"] == r["operation"], "claim operation changed")
            require(stamp(prior[-1]["observed"]) != stamp(r["observed"]), "ambiguous observation time")
        for req in r["requirements"]:
            key = r["claim"], req["id"]
            shape = req["check"], set(req["inputs"])
            require(scopes.setdefault(key, shape) == shape, "use fresh requirement ID for different scope")
        if r["findings"]:
            validate_findings(r, prior, ingestion_rank)
        prior.append(r)


def validate_findings(record, prior, ingestion_rank):
    requirements = unique(record["requirements"])
    observations = unique(record["observations"])
    findings = {f["id"]: f for r in prior for f in r["findings"]}
    for fid, f in unique(record["findings"]).items():
        require(f["observation"] in observations, "missing finding evidence")
        if f["status"] == "open":
            require(
                observations[f["observation"]]["result"] != "verified",
                "verified result cannot open a finding",
            )
        if f["status"] == "pending":
            require(
                fid in findings and findings[fid]["status"] != "resolved",
                "pending without open finding",
            )
        if fid in findings:
            prior_row = next(r for r in reversed(prior) if fid in unique(r["findings"]))
            old = unique(prior_row["observations"])[findings[fid]["observation"]]["requirement"]
            req = unique(prior_row["requirements"])[old]
            current = requirements[observations[f["observation"]]["requirement"]]
            require(
                old == current["id"]
                and req["check"] == current["check"]
                and set(req["inputs"]) <= set(current["inputs"]),
                "finding scope changed",
            )
            require(
                current["class"] == "mandatory"
                or not any(unique(r["requirements"]).get(old, {}).get("class") == "mandatory" for r in prior),
                "mandatory finding downgraded",
            )
            require(findings[fid]["cause"] == f["cause"], "finding identity changed")
        if f["status"] == "resolved":
            require(
                f["verification"]["replay"] == observations[f["observation"]]["reference"]
                if "verification" in f
                else False,
                "missing replay reference",
            )
            require(
                "mitigation" in f and f["mitigation"]["revision"] in record["inputs"].values(),
                "unbound mitigation",
            )
            origin = next((r for r in reversed(prior) if fid in unique(r["findings"])), None)
            require(origin is not None, "missing original finding")
            old_obs = unique(origin["observations"])[findings[fid]["observation"]]
            require(
                old_obs["requirement"] == observations[f["observation"]]["requirement"],
                "different verification scope",
            )
            require(fid in findings and findings[fid]["status"] != "resolved", "no open predecessor")
            require("mitigation" in f and "verification" in f, "missing repair or replay")
            v = f["verification"]
            require(
                v["verifier"] == observations[f["observation"]]["collector"],
                "replay identity mismatch",
            )
            key = old_obs["requirement"]
            require(
                unique(origin["requirements"])[key]["check"] == requirements[key]["check"],
                "different check",
            )
            require(
                f["mitigation"]["revision"] in {record["inputs"][k] for k in requirements[key]["inputs"]},
                "repair outside scope",
            )
            require(v["counterexample"] != v["replay"], "distinct replay required")
            references = []
            fallback = None
            for earlier in reversed(prior):
                if ingestion_rank[earlier["id"]] > ingestion_rank[record["id"]]:
                    continue
                event = unique(earlier["findings"]).get(fid)
                if event:
                    if event["status"] == "resolved":
                        break
                    evidence = unique(earlier["observations"])[event["observation"]]
                    if event["status"] == "open" and fallback is None:
                        fallback = evidence["reference"]
                    if evidence["result"] == "failed":
                        references.append(evidence["reference"])
            require(
                v["counterexample"] in (references or [fallback]),
                "wrong prior evidence",
            )
            require(
                stamp(observations[f["observation"]]["expiry"]) > stamp(record["ingested"]),
                "expired replay",
            )
            require(v["verifier"] != f["mitigation"]["author"], "self verification")
            require(observations[f["observation"]]["result"] == "verified", "replay has not passed")


def decode(text):
    def strict(pairs):
        require(len(dict(pairs)) == len(pairs), "duplicate JSON key")
        return dict(pairs)

    return json.loads(text, object_pairs_hook=strict)


def store_root():
    cwd = Path.cwd()
    for root in (cwd, *cwd.parents):
        if (root / ".git").exists():
            return root / ".repository-readiness"
    return next(
        (r / ".repository-readiness" for r in (cwd, *cwd.parents) if (r / ".repository-readiness").exists()),
        cwd / ".repository-readiness",
    )


def regular(file):
    require(file.is_file() and not file.is_symlink(), "expected regular file")
    return file.read_text(encoding="utf8")


def path(root, name):
    dest = root / name
    require(
        not root.is_symlink() and not dest.parent.is_symlink() and not dest.is_symlink(),
        "symlink in store",
    )
    if dest.exists() and name not in ("assessments", "findings", "decisions"):
        require(dest.is_file(), "nonregular destination")
    return dest


def load(root):
    config = decode(regular(path(root, "config.yaml")))
    require(isinstance(config, dict), "invalid configuration")
    require(
        set(config) == set(CONFIG)
        and config["schema_version"] == 1
        and isinstance(config["policy"], str)
        and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", config["policy"])
        and isinstance(config["required"], list)
        and all(
            isinstance(c, str) and (c in CHECKS or re.fullmatch(r"local-[A-Za-z0-9_.-]{1,74}", c))
            for c in config["required"]
        ),
        "invalid configuration",
    )
    folder = path(root, "assessments")
    require(folder.is_dir(), "missing assessments directory")
    records = []
    for file in sorted(f for f in folder.iterdir() if f.suffix == ".json"):
        require(
            not file.is_symlink() and re.fullmatch(r"[0-9]{8}-[a-f0-9]{64}\.json", file.name),
            "invalid snapshot path",
        )
        row = decode(regular(file))
        validate(row, records, loading=True)
        require(file.name == filename(records, row), "snapshot digest or sequence mismatch")
        records.append(row)
    chronology(records)
    expected = views(config, records)
    for folder in ("findings", "decisions"):
        directory = path(root, folder)
        require(not directory.exists() or directory.is_dir(), "invalid projection directory")
        for item in directory.iterdir() if directory.exists() else []:
            if item.suffix != ".md":
                continue
            require(item.relative_to(root).as_posix() in expected, "obsolete projection, reconcile manually")
    return config, records


def filename(records, row):
    return f"{len(records)+1:08d}-{digest(row)}.json"


def latest(records):
    current = {}
    for row in records:
        if row["claim"] not in current or stamp(row["observed"]) > stamp(current[row["claim"]]["observed"]):
            current[row["claim"]] = row
        elif stamp(row["observed"]) == stamp(current[row["claim"]]["observed"]):
            raise ValueError("ambiguous observation time for claim")
    return current


def summary(row, config, changed=(), now=None):
    now = now or utc()
    obs = {o["requirement"]: o for o in row["observations"]}
    mandatory = set()
    failures = []
    gaps = []
    results = {}
    affected = set(changed)
    if config["policy"] != row["policy"]:
        affected.update(row["inputs"])
        gaps.append("policy changed")
    for req in row["requirements"]:
        key = req["id"]
        if req["class"] == "inapplicable":
            results[key] = "inapplicable"
            continue
        o = obs.get(key)
        result = o["result"] if o else "unknown"
        if o and (stamp(o["expiry"]) <= stamp(now) or affected.intersection(req["inputs"])):
            result = "stale"
        results[key] = result
        if req["class"] == "mandatory":
            mandatory.add(req["check"])
            if result == "failed":
                failures.append(key)
            elif result != "verified":
                gaps.append(key)
    gaps.extend("required " + c for c in sorted(set(config["required"]) - mandatory))
    if not mandatory:
        gaps.append("no mandatory evidence")
    verdict = "failed" if failures else "undemonstrated" if gaps else "demonstrated"
    return {
        "assessment": row["id"],
        "verdict": verdict,
        "failures": failures,
        "gaps": gaps,
        "results": results,
    }


def status(config, records, changed=(), now=None):
    current_rows = latest(records)
    claims = {claim: summary(r, config, changed, now) for claim, r in current_rows.items()}
    events = {}
    for row in sorted(records, key=lambda r: stamp(r["observed"])):
        required = {r["id"] for r in row["requirements"] if r["class"] == "mandatory"}
        for (claim, fid), (stage, _kind, key) in list(events.items()):
            if claim == row["claim"] and stage != "resolved" and key in required:
                events[claim, fid] = (stage, "mandatory", key)
        for f in row["findings"]:
            req = unique(row["observations"])[f["observation"]]["requirement"]
            kind = unique(row["requirements"])[req]["class"]
            old = events.get((row["claim"], f["id"]))
            if old and old[0] != "resolved" and old[1] == "mandatory":
                kind = "mandatory"
            events[row["claim"], f["id"]] = (
                f["status"],
                kind,
                req,
            )
    for (claim, fid), (stage, kind, key) in events.items():
        result = claims[claim]
        current = unique(current_rows[claim]["requirements"]).get(key, {})
        if (
            stage != "resolved"
            and "mandatory" in (kind, current.get("class"))
            and key not in result["failures"]
        ):
            result["gaps"].append("open finding " + fid)
            if result["verdict"] == "demonstrated":
                result["verdict"] = "undemonstrated"
    return {
        "head": digest(records[-1]) if records else "root",
        "claims": claims,
    }


def compare(a, b):
    require(a["claim"] == b["claim"], "different claims")

    def changes(key):
        return sorted(k for k in a[key].keys() | b[key].keys() if a[key].get(k) != b[key].get(k))

    def outcomes(row):
        return {o["requirement"]: o["result"] for o in row["observations"]}

    def scope(r):
        return {x["id"]: (x["check"], x["class"], sorted(x["inputs"])) for x in r["requirements"]}

    left, right = outcomes(a), outcomes(b)
    old, new = unique(a["requirements"]), unique(b["requirements"])
    first, second = unique(a["observations"]), unique(b["observations"])
    return {
        "rule_changed": a["rule"] != b["rule"] or a["policy"] != b["policy"],
        "scope_changed": scope(a) != scope(b),
        "rationale_changes": {
            i: [old[i]["rationale"], new[i]["rationale"]]
            for i in sorted(old.keys() & new.keys())
            if old[i]["rationale"] != new[i]["rationale"]
        },
        "rationale_changed": any(old[i]["rationale"] != new[i]["rationale"] for i in old.keys() & new.keys()),
        "inputs_changed": changes("inputs"),
        "evidence_changed": sorted(k for k in first.keys() | second.keys() if first.get(k) != second.get(k)),
        "observations": {
            k: [left.get(k), right.get(k)]
            for k in sorted(left.keys() | right.keys())
            if left.get(k) != right.get(k)
        },
    }


def views(config, records):
    # Use recorded ingestion time for reproducible reports. Live status uses UTC now.
    now = records[-1]["ingested"] if records else None
    state = status(config, records, now=now)
    report = [
        "# Repository readiness",
        "",
        f"Evidence as of {now or 'initialization'}. Run status for live expiry. No authority granted.",
        "",
    ]
    history = []
    evidence = {}
    logs = {}
    for claim, s in state["claims"].items():
        report.extend(
            [
                f"## {claim} — {s['verdict']} ({s['assessment']})",
                "",
                f"Failures: {', '.join(s['failures']) or 'none'}",
                f"Gaps: {', '.join(s['gaps']) or 'none'}",
                "",
            ]
        )
    for r in records:
        history.append(
            json.dumps(
                {k: r[k] for k in ("id", "claim", "observed", "ingested", "parent")} | {"digest": digest(r)},
                sort_keys=True,
            )
        )
        evidence[r["id"]] = {o["id"]: o["reference"] for o in r["observations"]}
    for r in sorted(records, key=lambda x: stamp(x["observed"])):
        for category in ("findings", "decisions"):
            for item in r[category]:
                name = f"{category}/{len(r['claim'])}-{r['claim']}--{item['id']}.md"
                logs.setdefault(name, []).append(
                    f"## {r['observed']} · {r['id']}\n\n```json\n{encode(item)}```\n"
                )
    require(len({k.casefold() for k in logs}) == len(logs), "case collision in projections")
    for name in logs:
        report.append(f"- [{name}]({name})")
    return {
        "current.md": "\n".join(report) + "\n",
        "history.jsonl": "\n".join(history) + ("\n" if history else ""),
        "evidence/index.json": encode(evidence),
    } | {k: "\n".join(v) for k, v in logs.items()}


def write(dest, content, create=False, replay_deadlines=()):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False, mode="w", encoding="utf8") as f:
        temp = Path(f.name)
        try:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
            f.close()
            if create:
                require(
                    all(t > datetime.now(timezone.utc).replace(tzinfo=None) for t in replay_deadlines),
                    "replay expired before commit",
                )
                os.link(temp, dest)
            else:
                os.replace(temp, dest)
        finally:
            temp.unlink(missing_ok=True)
    if os.name == "posix":
        fd = os.open(dest.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def export(records):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["assessment", "claim", "instance", "check", "class", "result", "reference"])
    for row in records:
        obs = {o["requirement"]: o for o in row["observations"]}
        for req in row["requirements"]:
            o = obs.get(req["id"], {})
            w.writerow(
                [
                    row["id"],
                    row["claim"],
                    req["id"],
                    req["check"],
                    req["class"],
                    o.get("result", "inapplicable" if req["class"] == "inapplicable" else "unknown"),
                    o.get("reference", ""),
                ]
            )
    return out.getvalue()


def run(args):
    root = args.store.absolute()
    cmd = args.command
    if cmd == "profile":
        groups = {"local-patch": [(1, 24), (55, 60), (64, 69)], "maintain": [(49, 54), (67, 69)]}
        groups["publish"] = groups["local-patch"] + [(34, 39), (49, 51)]
        groups["rollout"] = groups["publish"] + [(40, 48), (70, 75)]
        return [c for k, c in CHECKS.items() if any(a <= int(k) <= b for a, b in groups[args.profile])]
    if cmd == "init":
        require(not root.exists() and not root.is_symlink(), "store exists")
        if args.apply:
            root.mkdir(parents=True)
            for folder in ("assessments", "findings", "decisions", "evidence"):
                (root / folder).mkdir()
            write(root / "assessments" / ".gitkeep", "", True)
            write(root / "config.yaml", encode(CONFIG), True)
            write(
                root / "README.md",
                "# Repository readiness\n\nTrack config and ordered assessment snapshots in Git. All other reports are generated. Run validate and status before relying on evidence. Use record to append corrections. Keep sensitive artifacts elsewhere.\n",
                True,
            )
            for name, content in views(CONFIG, []).items():
                write(root / name, content, True)
        return {"store": str(root), "applied": args.apply}
    config, rows = load(root)
    if cmd == "invalidated":
        require(args.changed, "provide --changed input name")
    if args.changed:
        require(
            set(args.changed) <= set().union(*(r["inputs"].keys() for r in rows)),
            "unknown changed input",
        )
    if not args.apply and cmd in ("status", "invalidated", "compare", "export"):
        for name, content in views(config, rows).items():
            item = path(root, name)
            require(
                item.exists() and item.read_text(encoding="utf8") == content,
                "verify store and regenerate projections",
            )
    state = status(config, rows, args.changed)
    if cmd == "compare":
        by_id = unique(rows)
        return compare(by_id[args.before], by_id[args.after])
    if cmd == "export":
        return export(rows)
    if cmd in ("status", "invalidated"):
        return state
    if cmd == "record":
        expected = views(config, rows)
        for name, content in expected.items():
            dest = path(root, name)
            require(
                dest.exists() and dest.read_text(encoding="utf8") == content,
                "views changed, verify store before regenerating",
            )
        require(args.file, "record requires --file")
        data = decode(regular(args.file))
        validate(data, rows)
        current = latest(rows).get(data["claim"])
        historical = current is not None and stamp(data["observed"]) < stamp(current["observed"])
        neutral_history = (
            historical and status(config, rows)["claims"] == status(config, [*rows, data])["claims"]
        )
        deadlines = []
        for f in data["findings"]:
            if f["status"] == "resolved":
                obs = unique(data["observations"])[f["observation"]]
                if not neutral_history:
                    deadlines.append(stamp(obs["expiry"]))
                require(
                    neutral_history or stamp(obs["expiry"]) > datetime.now(timezone.utc).replace(tzinfo=None),
                    "replay expired before append",
                )
        dest = path(root, "assessments/" + filename(rows, data))
        rows.append(data)
        state = status(config, rows)
        if args.apply:
            for name in views(config, rows):
                target = path(root, name)
                require(name in expected or not target.exists(), "unexpected file at projection path")
            write(dest, encode(data), True, deadlines)
    outputs = views(config, rows)
    drift = []
    for name, content in outputs.items():
        dest = path(root, name)
        if not dest.exists() or dest.read_text(encoding="utf8") != content:
            drift.append(name)
            if args.apply:
                write(dest, content)
    if cmd == "validate":
        require(not drift, "outdated projections, regenerate with report")
    return state | {"changed_views": drift, "applied": args.apply}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        choices=[
            "profile",
            "init",
            "validate",
            "status",
            "record",
            "compare",
            "invalidated",
            "report",
            "export",
        ],
    )
    parser.add_argument(
        "--profile",
        choices=["local-patch", "publish", "rollout", "maintain"],
        default="local-patch",
    )
    parser.add_argument("--store", type=Path, default=store_root())
    parser.add_argument("--file", type=Path)
    parser.add_argument("--before")
    parser.add_argument("--after")
    parser.add_argument("--changed", action="append", default=[])
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--json", action="store_true", help="JSON is default except CSV export")
    args = parser.parse_args()
    try:
        require(
            ".." not in args.store.parts
            and not any(p.is_symlink() for p in (args.store.absolute(), *args.store.absolute().parents)),
            "unsafe store ancestor",
        )
        require(not args.apply or args.command in ("record", "init", "report"), "read-only command")
        if args.apply and args.command != "init":
            lock = path(args.store.absolute(), ".writer")
            with lock.open("x"):
                try:
                    result = run(args)
                finally:
                    lock.unlink()
        else:
            result = run(args)
        print(result if isinstance(result, str) and not args.json else encode(result), end="")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"readiness: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
