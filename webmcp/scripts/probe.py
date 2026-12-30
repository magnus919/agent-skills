#!/usr/bin/env python3
"""Exercise only the bundled local document in a fresh Chromium profile."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import argparse
from queue import Queue, Empty
import json
import secrets
import os
import signal
from pathlib import Path
import subprocess
import tempfile
import time


def validate_report(data):
    if not isinstance(data, dict):
        raise ValueError("expected a report object")
    for key in ("secure", "chrome", "draft", "registered", "removed"):
        if key in data and type(data[key]) is not bool:
            raise ValueError(f"expected boolean {key}")
    tools = data.get("tools", [])
    if not isinstance(tools, list) or not all(isinstance(name, str) for name in tools):
        raise ValueError("expected a list of tool names")


def verdict(data):
    try:
        validate_report(data)
    except ValueError:
        return False
    result = data.get("result")
    if isinstance(result, str):
        if len(result) > 256:
            return False
        try:
            result = json.loads(result)
        except RecursionError as exc:
            raise ValueError("result exceeds nesting limit") from exc
        except ValueError:
            return False
    return bool(data.get("secure") and data.get("registered")
                and "find_shelf" in data.get("tools", [])
                and "lookup_shelf" in data["tools"] and result == {"shelf": 9}
                and data.get("removed") and "error" not in data)


def wait_report(child, reports):
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        try:
            return reports.get(timeout=0.1)
        except Empty:
            code = child.poll()
            if code is not None:
                raise ValueError(f"browser exited before reporting (status {code})")
    raise ValueError("no lab report within 15 seconds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", required=True, type=Path)
    parser.add_argument("--experimental", action="store_true")
    args = parser.parse_args()
    reports = Queue()
    route = "/" + secrets.token_urlsafe(32) + "/"

    class Lab(BaseHTTPRequestHandler):
        timeout = 3

        def do_POST(self):
            if self.path != route + "report" or self.headers.get("Origin") != url.rstrip("/"):
                return self.send_error(403)
            length = self.headers.get("Content-Length", "")
            if not length.isascii() or not length.isdigit() or len(length) > 4 or int(length) > 8192:
                return self.send_error(400)
            body = self.rfile.read(int(length))
            if len(body) != int(length):
                return self.send_error(400)
            reports.put(body)
            self.send_response(204)
            self.end_headers()

        def do_GET(self):
            if self.path != route:
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(fixture)

        def log_message(self, *args):
            pass

    try:
        fixture = (Path(__file__).resolve().parents[1] / "templates/lab.html").read_bytes()
        fixture = fixture.replace(b"</script>", b"""await fetch('report',{method:'POST',
            credentials:'omit',redirect:'error',body:JSON.stringify(status)});</script>""")
        with ThreadingHTTPServer(("127.0.0.1", 0), Lab) as server, tempfile.TemporaryDirectory(dir=".") as profile:
            url = f"http://127.0.0.1:{server.server_port}/"
            Thread(target=server.serve_forever, daemon=True).start()
            cmd = [str(args.chrome.resolve()), "--headless", "--no-first-run",
                   "--disable-background-networking", "--disable-extensions",
                   "--user-data-dir=" + str(Path(profile).resolve())]
            if args.experimental:
                cmd.append("--enable-features=WebMCPTesting,WebMCP,WebMCPDeclarative")
            try:
                with subprocess.Popen(cmd + [url.rstrip("/") + route + "#test"], start_new_session=True, stdout=subprocess.DEVNULL) as child:
                    try:
                        data = json.loads(wait_report(child, reports))
                        validate_report(data)
                        passed = verdict(data)
                    finally:
                        child.terminate()
                        try:
                            child.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            if os.name == "posix":
                                os.killpg(child.pid, signal.SIGKILL)
                            else:
                                child.kill()
            finally:
                server.shutdown()
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
    print(json.dumps(data))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
