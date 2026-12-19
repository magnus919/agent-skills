"""Open Plantbook credential handling and fixed-origin transport."""

import getpass
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import warnings
import webbrowser
from pathlib import Path

CALL_LIMIT = 20
CALL_SPACING = 2.0
BASE = "https://open.plantbook.io/api/v1/"
KEYS = "https://open.plantbook.io/apikey/"
REF = "references/open-plantbook-auth.md"
ENV = {
    "OPB_CLIENT_ID": "client_id",
    "OPB_CLIENT_SECRET": "client_secret",
    "OPB_API_TOKEN": "api_token",
}


class Error(Exception):
    def __init__(self, status, code, **details):
        self.status = status
        self.info = dict(code=code, **details)
        if status == 3:
            self.info["reference"] = REF
        super().__init__(code)


def require(ok, code="invalid_input"):
    if not ok:
        raise Error(2, code)


def unique(items):
    result = dict(items)
    require(len(result) == len(items), "duplicate_key")
    return result


def directory():
    root = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    require(root.is_absolute(), "invalid_config_root")
    return root / "openplantbook"


def private_dir(create=False):
    path = directory()
    if create:
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != "posix" or not hasattr(os, "O_NOFOLLOW"):
        raise Error(3, "private_storage_unavailable")
    try:
        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except FileNotFoundError:
        raise
    except OSError:
        raise Error(3, "credentials_insecure") from None
    s = os.fstat(fd)
    if s.st_uid != os.geteuid() or s.st_mode & 0o077:
        os.close(fd)
        raise Error(3, "credentials_insecure")
    return fd


def checked(values):
    if (
        not isinstance(values, dict)
        or set(values) not in ({"api_token"}, {"client_id", "client_secret"})
        or not all(
            isinstance(v, str) and v.isascii() and v.isprintable() and v.strip() == v and v
            for v in values.values()
        )
    ):
        raise Error(3, "credentials_invalid")
    return values


def credentials():
    env = {v: os.environ[k] for k, v in ENV.items() if k in os.environ}
    if env:
        return "environment", checked(env)
    try:
        fd = private_dir()
        try:
            f = os.open("credentials.json", os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
            with os.fdopen(f, "rb") as stream:
                s = os.fstat(f)
                if (
                    not stat.S_ISREG(s.st_mode)
                    or s.st_uid != os.geteuid()
                    or s.st_mode & 0o077
                    or s.st_size > 16384
                    or s.st_nlink != 1
                ):
                    raise Error(3, "credentials_insecure")
                try:
                    return "file", checked(json.loads(stream.read(16385), object_pairs_hook=unique))
                except (ValueError, Error):
                    raise Error(3, "credentials_invalid") from None
        finally:
            os.close(fd)
    except FileNotFoundError:
        raise Error(
            3,
            "credentials_missing",
            detail="Offer private browser setup. Never request secrets in chat.",
            next_command=[
                "python3",
                "scripts/openplantbook.py",
                "auth",
                "setup",
                "--open-browser",
                "--json",
            ],
            setup_url=KEYS,
        ) from None
    except OSError:
        raise Error(3, "credentials_insecure") from None


def available():
    try:
        credentials()
    except Error as e:
        if e.info["code"] == "credentials_missing":
            return
        raise
    raise Error(3, "already_configured")


def save(values):
    available()
    checked(values)
    client = Client(("file", values))
    client.check()
    fd = private_dir(True)
    name = ".setup-" + os.urandom(12).hex()
    try:
        with os.fdopen(
            os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=fd), "w"
        ) as out:
            json.dump(values, out)
            out.flush()
            os.fsync(out.fileno())
        os.link(name, "credentials.json", src_dir_fd=fd, dst_dir_fd=fd)
    finally:
        try:
            os.unlink(name, dir_fd=fd)
        finally:
            os.close(fd)


def setup(terminal):
    available()
    if terminal:
        require(sys.stdin.isatty() and sys.stderr.isatty(), "private_terminal_required")
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            save(
                {
                    "client_id": getpass.getpass("Client ID: "),
                    "client_secret": getpass.getpass("Client secret: "),
                }
            )
        return {"state": "configured"}
    with tempfile.TemporaryDirectory() as tmp:
        ready = Path(tmp) / "ready"
        proc = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), str(ready)],
            start_new_session=True,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        for _ in range(150):
            if ready.exists():
                break
            if proc.poll() is not None:
                raise Error(3, "terminal_required", setup_url=KEYS)
            time.sleep(0.05)
        else:
            proc.terminate()
            raise Error(3, "terminal_required", setup_url=KEYS)
        return {
            "state": "setup_started",
            "setup_url": KEYS,
            "browser_opened": ready.read_text() == "yes",
        }


def dialog(ready):
    import tkinter as tk

    root = tk.Tk()
    root.title("Open Plantbook setup")
    tk.Label(
        root,
        text="Keep the API keys page open. The secret is shown only once.\nSave verifies access and stores a private local file.",
    ).pack()
    fields = {}
    for key in ("client_id", "client_secret"):
        tk.Label(root, text=key).pack()
        fields[key] = tk.Entry(root, width=42, show="*", exportselection=False)
        fields[key].pack()
    msg = tk.Label(root, text="")
    msg.pack()

    def submit():
        try:
            save({k: v.get() for k, v in fields.items()})
        except (Error, OSError) as e:
            msg.config(text=e.info["code"] if isinstance(e, Error) else "Cannot save locally")
            return
        root.destroy()

    tk.Button(root, text="Save", command=submit).pack()
    tk.Button(root, text="Cancel", command=root.destroy).pack()
    root.after(600000, root.destroy)
    root.update()
    try:
        opened = webbrowser.open(KEYS)
    except Exception:
        opened = False
    signal = ready.with_suffix(".tmp")
    signal.write_text("yes" if opened else "no")
    signal.replace(ready)
    root.mainloop()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class Client:
    def __init__(self, pair=None):
        self.source, self.values = pair or credentials()
        self.mode = "token" if "api_token" in self.values else "oauth"
        self.account = hashlib.sha256(self.values.get("client_id", "").encode()).hexdigest()
        self.until = 0
        self.calls = 0
        self.next_call = 0.0
        self.opener = urllib.request.build_opener(NoRedirect())
        self.opener.addheaders = [
            (
                "User-Agent",
                "Houseplants-OpenPlantbook/1.0 (+https://github.com/magnus919/agent-skills)",
            )
        ]

    def send(self, path, method, body, headers, write=False):
        req = urllib.request.Request(BASE + path, body, headers, method=method)
        for attempt in range(3):
            if self.calls >= CALL_LIMIT:
                raise Error(6, "call_budget_exhausted", limit=CALL_LIMIT)
            wait = self.next_call - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self.calls += 1
            self.next_call = time.monotonic() + CALL_SPACING
            try:
                with self.opener.open(req, timeout=12) as response:
                    raw = response.read(8000001)
                    if path.split("?")[0] == "sensor-data/upload" and response.status == 200:
                        return 200, {}
                    if response.status == 204:
                        return 204, {}
                    if len(raw) > 8000000:
                        raise ValueError()
                    parsed = json.loads(raw)
                    if not isinstance(parsed, dict):
                        raise ValueError()
                    return response.status, parsed
            except urllib.error.HTTPError as e:
                with e:
                    status = e.code
                    delay = e.headers.get("Retry-After", "")
                    if (
                        method == "GET"
                        and attempt < 2
                        and status in (502, 503, 504)
                        and delay.isdigit()
                        and int(delay) <= 3
                    ):
                        time.sleep(int(delay))
                        continue
                    details = {"http_status": status}
                    if status == 429:
                        details["retry_after"] = int(delay) if delay.isdigit() else None
                    try:
                        err = json.loads(e.read(8192))["errors"][0]
                        for key in ("code", "attr"):
                            value = err.get(key)
                            if (
                                isinstance(value, str)
                                and re.fullmatch("[a-z_]{1,50}", value)
                                and value not in self.values.values()
                                and value != getattr(self, "token", None)
                            ):
                                details["provider_" + key] = value
                    except (ValueError, KeyError, TypeError, IndexError, AttributeError):
                        pass
                    code = {
                        401: (3, "unauthorized"),
                        403: (3, "forbidden"),
                        404: (4, "missing"),
                        409: (5, "conflict"),
                        429: (6, "throttled"),
                    }.get(
                        status,
                        (8, "uncertain_write")
                        if write and status >= 500
                        else (7, "provider_error"),
                    )
                    raise Error(*code, **details) from None
            except (OSError, ValueError, urllib.error.URLError):
                raise (
                    Error(8, "uncertain_write") if write else Error(7, "transport_or_response")
                ) from None

    def request(self, path, method="GET", data=None, query=None):
        if query:
            path += "?" + urllib.parse.urlencode(query)
        for attempt in range(2):
            if self.mode == "token":
                if method != "GET":
                    raise Error(3, "oauth_required")
                auth = "Token " + self.values["api_token"]
            else:
                if time.monotonic() >= self.until:
                    form = urllib.parse.urlencode(
                        dict(self.values, grant_type="client_credentials")
                    ).encode()
                    _, token = self.send(
                        "token/",
                        "POST",
                        form,
                        {"Content-Type": "application/x-www-form-urlencoded"},
                    )
                    if (
                        not isinstance(token, dict)
                        or type(token.get("expires_in")) is not int
                        or not isinstance(token.get("access_token"), str)
                        or not re.fullmatch(r"[!-~]+", token["access_token"])
                    ):
                        raise Error(7, "invalid_token_response")
                    self.token = token["access_token"]
                    self.until = time.monotonic() + max(0, int(token["expires_in"]) - 30)
                auth = "Bearer " + self.token
            try:
                return self.send(
                    path,
                    method,
                    None if data is None else json.dumps(data, allow_nan=False).encode(),
                    {"Authorization": auth, "Content-Type": "application/json"},
                    method != "GET" and not query,
                )
            except Error as e:
                if (
                    attempt
                    or method != "GET"
                    or self.mode != "oauth"
                    or e.info["code"] != "unauthorized"
                ):
                    raise
                self.until = 0

    def check(self):
        _, result = self.request("plant/search", query={"alias": "monstera", "limit": 1})
        if not isinstance(result, dict) or not isinstance(result.get("results"), list):
            raise Error(7, "invalid_search_response")
        return {"mode": self.mode, "source": self.source, "read_verified": True}


if __name__ == "__main__":
    dialog(Path(sys.argv[1]))
