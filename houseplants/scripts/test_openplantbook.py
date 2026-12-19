"""Isolated loopback model of Open Plantbook 202610. No real accounts or samples."""

import contextlib
import io
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import opb_client as api
import openplantbook as cli

UID = "421c8a5c-f619-4da6-ba57-ca361a47cfb0"
PAIR = {"client_id": "fixture-id", "client_secret": "fixture-secret"}


class Service(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, obj=None):
        self.send_response(status)
        self.end_headers()
        if obj is not None:
            self.wfile.write(json.dumps(obj).encode())

    def do_GET(self):
        s = self.server
        u = urlsplit(self.path)
        q = parse_qs(u.query)
        path = unquote(u.path)
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        s.calls.append((self.command, path))
        if not self.headers.get("User-Agent", "").startswith("Houseplants-OpenPlantbook/"):
            return self.reply(403)
        if path == "/token/" and self.command == "POST":
            if parse_qs(raw.decode()) != {
                k: [v] for k, v in dict(PAIR, grant_type="client_credentials").items()
            }:
                return self.reply(401)
            return self.reply(200, {"access_token": "fixture-bearer", "expires_in": 3600})
        auth = self.headers.get("Authorization")
        if auth != "Bearer fixture-bearer" and not (
            auth == "Token fixture-token" and self.command == "GET"
        ):
            return self.reply(
                401, {"errors": [{"detail": "fixture-secret", "code": "unauthorized"}]}
            )
        if s.throttle == path:
            self.send_response(429)
            self.send_header("Retry-After", "1")
            self.end_headers()
            return
        if s.fail == path:
            return self.reply(503, {"errors": [{"detail": "fixture-secret", "code": "failed"}]})
        plants = {**s.public, **s.mine}
        if self.command == "GET":
            if path == "/plant/search":
                scope = q.get("userplant", [""])[0]
                data = {"true": s.mine, "false": s.public, "": plants}[scope]
                results = [v for k, v in data.items() if q.get("alias", [""])[0] in k]
                start = int(q.get("offset", [0])[0])
                return self.reply(
                    200,
                    {"count": len(results), "results": results[start : start + int(q["limit"][0])]},
                )
            if path.startswith("/plant/detail/") and path.endswith("/"):
                pid = path[14:-1]
                if pid in plants:
                    p = plants[pid].copy()
                    if "lang" in q:
                        p["alias"] = q["lang"][0]
                    if "include" in q:
                        p["care"] = {"watering": p.pop("watering", "sample")}
                    return self.reply(200, p)
            return self.reply(404)
        p = json.loads(raw)
        pid = p.get("pid")
        if path == "/plant/create" and self.command == "POST":
            pid = p["display_pid"].lower()
            if pid in plants:
                return self.reply(409)
            s.mine[pid] = dict(p, pid=pid, user_plant=True)
            return self.reply(201, s.mine[pid])
        if path == "/plant/update" and self.command == "PATCH" and pid in plants:
            s.mine[pid] = {**plants[pid], **p, "user_plant": True}
            return self.reply(200, s.mine[pid])
        if path == "/plant/delete" and self.command == "DELETE" and pid in s.mine:
            del s.mine[pid]
            return self.reply(204)
        if path == "/sensor-data/instance" and self.command == "POST":
            key = (pid, p["custom_id"])
            status = 200 if key in s.instances else 201
            s.instances.setdefault(key, p)
            return self.reply(status, {"id": UID})
        if path == "/sensor-data/upload" and self.command == "POST":
            if p["header"]["columns"]["0"]["id"] != UID:
                return self.reply(400)
            if not q:
                s.uploads.append(p)
            elif q != {"dry_run": ["true"]}:
                return self.reply(400)
            return self.reply(200)
        return self.reply(405)

    do_POST = do_PATCH = do_DELETE = do_GET  # noqa: N815


class Contract(unittest.TestCase):
    def setUp(self):
        spacing = patch.object(api, "CALL_SPACING", 0)
        spacing.start()
        self.addCleanup(spacing.stop)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        env = patch.dict(
            os.environ,
            {
                "XDG_CONFIG_HOME": temp.name,
                "OPB_CLIENT_ID": PAIR["client_id"],
                "OPB_CLIENT_SECRET": PAIR["client_secret"],
            },
            clear=True,
        )
        env.start()
        self.addCleanup(env.stop)
        s = self.service = HTTPServer(("127.0.0.1", 0), Service)
        s.calls = []
        s.mine = {}
        s.instances = {}
        s.uploads = []
        s.throttle = None
        s.fail = None
        s.public = {
            k: {
                "pid": k,
                "display_pid": k,
                "scientific_synonyms": "",
                "min_temp": 18,
                "max_temp": 25,
            }
            for k in ("monstera a", "monstera b")
        }
        thread = threading.Thread(target=s.serve_forever, args=(0.01,), daemon=True)
        thread.start()
        self.addCleanup(s.server_close)
        self.addCleanup(thread.join)
        self.addCleanup(s.shutdown)
        base = patch.object(api, "BASE", f"http://127.0.0.1:{s.server_port}/")
        base.start()
        self.addCleanup(base.stop)

    def call(self, *args, status=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(["--json", *args])
        for value in (*PAIR.values(), "fixture-bearer", "fixture-token"):
            self.assertNotIn(value, out.getvalue() + err.getvalue())
        self.assertEqual(code, status, (args, err.getvalue()))
        self.assertEqual(bool(err.getvalue()), bool(code))
        result = json.loads(out.getvalue())
        return result["errors"][0] if result["errors"] else result["data"]

    def file(self, name, data):
        path = self.root / name
        path.write_text(data if isinstance(data, str) else json.dumps(data))
        return str(path)

    def clear(self):
        for k in api.ENV:
            os.environ.pop(k, None)

    def test_setup(self):
        self.clear()
        self.assertEqual(self.call("auth", "status", status=3)["reference"], api.REF)
        self.call("auth", "setup", "--open-browser", "--dry-run")
        self.assertFalse(self.service.calls)
        api.save(PAIR)
        self.assertEqual(self.call("auth", "status")["source"], "file")
        path = api.directory() / "credentials.json"
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        with self.assertRaises(api.Error):
            api.save(PAIR)
        path.chmod(0o644)
        self.call("auth", "check", status=3)
        os.environ["OPB_API_TOKEN"] = "fixture-token"
        self.assertEqual(self.call("auth", "check")["mode"], "token")
        os.environ["OPB_CLIENT_ID"] = "incomplete"
        self.call("auth", "check", status=3)
        self.clear()
        path.unlink()
        path.symlink_to(self.file("unsafe", PAIR))
        self.call("auth", "status", status=3)

    def test_call_budget(self):
        with patch.object(api, "CALL_LIMIT", 2):
            result = self.call(
                "plant",
                "search",
                "--alias",
                "monstera",
                "--all",
                "--pages",
                "2",
                "--limit",
                "1",
                status=8,
            )
        self.assertEqual(result["next_offset"], 1)
        self.assertEqual(result["stopped"]["code"], "call_budget_exhausted")
        self.assertEqual(len(self.service.calls), 2)

    def test_throttled_collection(self):
        self.service.throttle = "/plant/detail/monstera b/"
        path = self.file("pots", "local_id,pid\na,monstera a\nb,monstera b\nc,unknown\n")
        result = self.call("collection", "review", "--file", path, status=8)
        self.assertEqual(result["skipped"], ["c"])
        self.assertEqual(result["stopped"]["retry_after"], 1)
        self.assertEqual(result["pots"][0]["proposed_profile"]["pid"], "monstera a")
        self.assertEqual(len(self.service.calls), 3)

    def test_reads(self):
        result = self.call(
            "plant", "search", "--alias", "monstera", "--all", "--pages", "2", "--limit", "1"
        )
        self.assertEqual(len(result["results"]), 2)
        self.assertEqual(self.service.calls.count(("POST", "/token/")), 1)
        self.assertEqual(self.call("resolve", "--name", "monstera")["identity"], "unconfirmed")
        self.assertEqual(
            self.call("brief", "--pid", "monstera a", "--lang", "pt_BR")["profile"]["alias"],
            "pt_BR",
        )
        room = self.file("room", {"temp": 15})
        self.assertEqual(
            self.call("compare", "--room", room, "--pid", "monstera a", "--pid", "monstera b")[
                "temp"
            ]["overlap"],
            [18, 25],
        )
        pots = self.file("pots", "local_id,pid\na,monstera a\nb,monstera a\nc,unknown\n")
        self.service.calls.clear()
        self.assertTrue(self.call("collection", "review", "--file", pots, status=8)["partial"])
        self.assertEqual(self.service.calls.count(("GET", "/plant/detail/monstera a/")), 1)

    def test_profiles(self):
        f = self.file("new", {"display_pid": "Mint"})
        self.call("plant", "create", "--file", f, "--yes")
        self.assertEqual(self.call("plant", "create", "--file", f, "--yes")["state"], "unchanged")
        pid = "monstera a"
        update = (
            "plant",
            "update",
            "--pid",
            pid,
            "--file",
            self.file("edit", {"min_temp": 20, "watering": "water after inspection"}),
            "--yes",
        )
        self.call(*update, status=5)
        snap = self.call("plant", "detail", "--pid", pid)["snapshot"]
        changed = self.call(*update, "--allow-clone", "--expect", snap)["profile"]
        self.assertEqual(changed["provenance"], "private")
        delete = ("plant", "delete", "--pid", pid, "--yes", "--expect")
        self.call(*delete, snap, status=5)
        self.call(*delete, changed["snapshot"])
        self.assertEqual(self.call("plant", "detail", "--pid", pid)["min_temp"], 18)

    def test_sensors(self):
        cmd = ("instance", "register", "--pid", "monstera a", "--custom-id", "pot", "--yes")
        self.call(*cmd)
        self.assertEqual(self.call(*cmd)["state"], "existing")
        self.assertFalse(next(iter(self.service.instances.values()))["location_by_IP"])
        csv = self.file(
            "csv",
            f"timestamp,instance_id,measurement,value,unit\n2026-01-01T01:00:00+01:00,{UID},temp,23,°C\n2026-01-01T01:00:00+01:00,{UID},soil_moist,22,%\n",
        )
        doc = self.call("sensor", "build", "--file", csv)
        path = self.file("jts", doc)
        mapping = self.file(
            "map", {UID: {"local_id": "pot", "profile": {"min_temp": 18, "max_temp": 21}}}
        )
        self.assertEqual(
            self.call("sensor", "assess", "--file", path, "--map", mapping)[0]["above"], 1
        )
        self.call("sensor", "validate", "--file", path, "--remote", "--yes")
        self.assertFalse(self.service.uploads)
        cmd = ("sensor", "upload", "--file", path, "--yes")
        self.call(*cmd)
        self.call(*cmd)
        self.assertEqual(len(self.service.uploads), 1)
        doc["data"][0]["ts"] = "2026-02-01T00:00:00Z"
        self.file("jts", doc)
        self.service.fail = "/sensor-data/upload"
        self.call(*cmd, status=8)
        self.service.fail = None
        self.assertEqual(self.call(*cmd, status=8)["code"], "reconcile_pending_upload")
        self.assertEqual(len(self.service.uploads), 1)

    def test_help(self):
        import argparse

        def walk(parser, path):
            with (
                contextlib.redirect_stdout(io.StringIO()) as out,
                self.assertRaises(SystemExit) as ctx,
            ):
                cli.main([*path, "--help"])
            self.assertEqual(ctx.exception.code, 0)
            self.assertIn("Example:", out.getvalue())
            for action in parser._actions:
                if isinstance(action, argparse._SubParsersAction):
                    for name, child in action.choices.items():
                        walk(child, [*path, name])

        walk(cli.parser(), [])
        self.assertFalse(self.service.calls)

    def test_bad_token_does_not_fall_back(self):
        self.clear()
        api.save(PAIR)
        os.environ["OPB_API_TOKEN"] = "wrong"
        self.service.calls.clear()
        self.call("auth", "check", status=3)
        self.assertEqual(self.service.calls, [("GET", "/plant/search")])

    def test_browser_handoff(self):
        self.clear()

        def launch(args, **kwargs):
            self.assertEqual(kwargs["stdout"], api.subprocess.DEVNULL)
            Path(args[-1]).write_text("no")

        with patch.object(api.subprocess, "Popen", side_effect=launch):
            result = self.call("auth", "setup", "--open-browser")
        self.assertFalse(result["browser_opened"])
        self.assertEqual(result["setup_url"], api.KEYS)
        self.assertFalse(api.directory().exists())

    def test_conflicting_samples(self):
        source = (
            f"timestamp,instance_id,measurement,value,unit\n2026-01-01T00:00:00Z,{UID},temp,22,°C\n"
        )
        for extra in (
            f"2026-01-01T01:00:00+01:00,{UID},temp,21,°C",
            f"2026-01-01T01:00:00,{UID},temp,21,°C",
            f"2026-01-01T02:00:00Z,{UID},temp,72,°F",
        ):
            self.call("sensor", "build", "--file", self.file("csv", source + extra), status=2)
        self.assertFalse(self.service.calls)

    def test_invalid_setup(self):
        self.clear()
        with self.assertRaises(api.Error):
            api.save(dict(PAIR, client_secret="wrong"))
        self.assertFalse(api.directory().exists())

    def test_offline(self):
        self.clear()
        self.call("plant", "delete", "--pid", "mint", "--dry-run")
        self.call("instance", "register", "--pid", "mint", "--custom-id", "pot", "--dry-run")
        self.call("auth", "status", "--unknown", status=2)
        self.call(
            "plant", "create", "--file", self.file("bad", {"pid": "x"}), "--dry-run", status=2
        )
        self.assertFalse(self.service.calls)


if __name__ == "__main__":
    unittest.main()
