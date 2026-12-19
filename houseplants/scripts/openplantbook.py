#!/usr/bin/env python3
"""Open Plantbook for the houseplants skill."""

import argparse
import json
import sys
from datetime import datetime, timezone

from opb_client import Client, Error, setup
from opb_plants import lookup, mutate, register, sensors


class Parser(argparse.ArgumentParser):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, allow_abbrev=False, **kwargs)

    def error(self, message):
        raise Error(2, "usage", help=self.prog + " --help")


def parser():
    root = Parser(
        prog="openplantbook",
        description="Open Plantbook • add --json anywhere. Example: openplantbook auth status",
    )
    root.add_argument("--json", action="store_true", help="Emit one versioned JSON result")
    top = root.add_subparsers(required=True)
    groups = {}

    def cmd(name, description, example="", write=False):
        parent = top
        if " " in name:
            group, leaf = name.split()
            if group not in groups:
                groups[group] = top.add_parser(
                    group, description="Example: openplantbook " + name + " " + example
                ).add_subparsers(required=True)
            parent = groups[group]
        else:
            leaf = name
        p = parent.add_parser(
            leaf,
            help=description,
            description=description,
            epilog="Example: openplantbook " + name + " " + example + " --json",
        )
        p.set_defaults(command=name)
        if write:
            g = p.add_mutually_exclusive_group(required=True)
            g.add_argument("--dry-run", action="store_true", help="Offline preview")
            g.add_argument("--yes", action="store_true", help="Authorize this request")
        return p.add_argument

    cmd("auth status", "Check local configuration only")
    cmd("auth check", "Verify credentials with a plant search")
    p = cmd("auth setup", "Private one-time OAuth setup", "--open-browser")
    p("--dry-run", action="store_true")
    group = p.__self__.add_mutually_exclusive_group(required=True)
    group.add_argument("--open-browser", action="store_true")
    group.add_argument("--terminal", action="store_true", help="Keeper only, private terminal")
    p = cmd("plant search", "Find public or private plants", "--alias monstera")
    p("--alias")
    p("--scope", choices=["both", "public", "mine"], default="both")
    p("--limit", type=int, default=20)
    p("--offset", type=int, default=0)
    p("--all", action="store_true")
    p("--pages", type=int, help="Required budget with --all")
    cmd("resolve", "Rank provisional candidates", "--name pothos")("--name", required=True)
    for name in ("plant detail", "brief"):
        p = cmd(name, "Fetch a profile by exact PID", "--pid 'monstera deliciosa'")
        p("--pid", required=True)
        p("--lang")
        p("--include", default="*" if name == "brief" else None)
    p = cmd("compare", "Check measured room conditions", "--pid rose --pid basil --room room.json")
    p("--pid", action="append", required=True)
    p("--room", required=True)
    p = cmd("collection review", "Propose profiles for individual pots", "--file pots.csv")
    p("--file", required=True)
    p("--lang")
    for verb in ("create", "update", "delete"):
        file = "--file profile.json " if verb != "delete" else ""
        pid = "--pid basil " if verb != "create" else ""
        p = cmd("plant " + verb, "Change a private profile", pid + file + "--dry-run", True)
        if file:
            p("--file", required=True)
        if pid:
            p("--pid", required=True)
            p("--expect", help="Current detail snapshot required for changes")
        if verb == "update":
            p("--allow-clone", action="store_true")
    p = cmd(
        "instance register",
        "Register a pot for sharing",
        "--pid basil --custom-id pot1 --dry-run",
        True,
    )
    p("--pid", required=True)
    p("--custom-id", required=True)
    p("--region")
    g = p.__self__.add_mutually_exclusive_group()
    g.add_argument("--by-ip", action="store_true")
    g.add_argument("--coords", type=float, nargs=2, metavar=("LON", "LAT"))
    g.add_argument("--place", nargs=2, metavar=("COUNTRY", "NAME"))
    for name, example in (
        ("build", "samples.csv"),
        ("validate", "log.json"),
        ("upload", "log.json --dry-run"),
        ("assess", "log.json --map pots.json"),
    ):
        p = cmd(
            "sensor " + name,
            name.capitalize() + " JTS readings",
            "--file " + example,
            name == "upload",
        )
        p("--file", required=True)
        if name == "assess":
            p("--map", required=True)
        if name == "validate":
            p("--remote", action="store_true", help="Transmit data for provider validation")
            g = p.__self__.add_mutually_exclusive_group()
            g.add_argument("--dry-run", action="store_true")
            g.add_argument("--yes", action="store_true")
    return root


def run(a):
    if a.command == "auth setup":
        return {"state": "preview", "terminal": a.terminal} if a.dry_run else setup(a.terminal)
    if a.command == "auth status":
        c = Client()
        return {"mode": c.mode, "source": c.source, "read_verified": False}
    if a.command == "auth check":
        return Client().check()
    if a.command == "instance register":
        return register(a)
    if a.command.startswith("sensor "):
        return sensors(a)
    if a.command in ("plant create", "plant delete", "plant update"):
        return mutate(a)
    return lookup(a)


def main(argv):
    machine = "--json" in argv
    result = {
        "version": 1,
        "command": None,
        "status": "ok",
        "data": None,
        "source": "local",
        "fetched_at": None,
        "warnings": [],
        "errors": [],
    }
    code = 0
    try:
        a = parser().parse_args([x for x in argv if x != "--json"])
        result["command"] = a.command
        data = run(a)
        json.dumps(data, allow_nan=False)
        result["data"] = data
        if (
            not getattr(a, "dry_run", False)
            and a.command not in ("auth setup", "auth status", "sensor build", "sensor assess")
            and not (a.command == "sensor upload" and data.get("state") == "unchanged")
            and not (a.command == "sensor validate" and not a.remote)
        ):
            result.update(source="openplantbook", fetched_at=datetime.now(timezone.utc).isoformat())
        if isinstance(data, dict) and data.get("partial"):
            code = 8
            result["status"] = "partial"
    except Error as e:
        code = e.status
        result["errors"] = [e.info]
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError, IndexError):
        code = 2
        result["errors"] = [{"code": "invalid_input_or_schema"}]
    except Exception:
        code = 7
        result["errors"] = [{"code": "runtime_failure"}]
    if code:
        if result["errors"]:
            result["status"] = "error"
        print(
            json.dumps(result["errors"]) if result["errors"] else "Partial collection",
            file=sys.stderr,
        )
    if machine:
        print(json.dumps(result, sort_keys=True, allow_nan=False))
    elif (
        result["command"] == "auth setup"
        and result["data"]
        and result["data"].get("state") == "setup_started"
    ):
        print("Open", data["setup_url"], "and generate a client ID and secret.")
        print("Enter both in the local setup window and choose Save. Keep them out of chat.")
    elif result["data"] is not None:
        print(json.dumps(result["data"], indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
