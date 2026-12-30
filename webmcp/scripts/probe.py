#!/usr/bin/env python3
"""Exercise only the bundled local document in a fresh Chromium profile."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
import argparse
from queue import Queue, Empty
import json
from pathlib import Path
import subprocess
import tempfile


def verdict(data):
    result = data.get("result")
    if isinstance(result, str):
        try:
            result = json.loads(result)
        except ValueError:
            return False
    return bool(data.get("secure") and data.get("registered")
                and "find_shelf" in data.get("tools", [])
                and "lookup_shelf" in data["tools"] and result == {"shelf": 9}
                and data.get("removed") and "error" not in data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", required=True, type=Path)
    parser.add_argument("--experimental", action="store_true")
    args = parser.parse_args()
    reports = Queue()

    class Lab(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/report" or self.headers.get("Origin") != url.rstrip("/"):
                return self.send_error(403)
            reports.put(self.rfile.read(min(8192, int(self.headers["Content-Length"]))))
            self.send_response(204)
            self.end_headers()

        def do_GET(self):
            if self.path != "/":
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write((Path(__file__).resolve().parents[1] / "templates/lab.html").read_bytes())

        def log_message(self, *args):
            pass

    try:
        with HTTPServer(("127.0.0.1", 0), Lab) as server, tempfile.TemporaryDirectory(dir=".") as profile:
            url = f"http://127.0.0.1:{server.server_port}/"
            Thread(target=server.serve_forever, daemon=True).start()
            cmd = [str(args.chrome.resolve()), "--headless", "--no-first-run",
                   "--disable-background-networking", "--disable-extensions",
                   "--user-data-dir=" + str(Path(profile).resolve())]
            if args.experimental:
                cmd.append("--enable-features=WebMCPTesting,WebMCP,WebMCPDeclarative")
            try:
                with subprocess.Popen(cmd + [url + "#test"], stderr=subprocess.DEVNULL) as child:
                    try:
                        data = json.loads(reports.get(timeout=15))
                    except Empty:
                        raise ValueError("no lab report within 15 seconds")
                    finally:
                        child.terminate()
                        try:
                            child.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            child.kill()
            finally:
                server.shutdown()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
    print(json.dumps(data))
    return 0 if verdict(data) else 1


if __name__ == "__main__":
    raise SystemExit(main())
