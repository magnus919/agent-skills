"""Offline distribution contract for the standalone CLI."""

import shutil
import subprocess
import sys
from pathlib import Path

ENTRY = Path(__file__).with_name("flaresolverr-cli")
CANONICAL = ENTRY.with_name("flaresolverr")


def test_standalone_entry_matches_the_canonical_source(tmp_path):
    assert not ENTRY.is_symlink()
    assert ENTRY.read_bytes() == CANONICAL.read_bytes()
    isolated_entry = tmp_path / ENTRY.name
    shutil.copy2(ENTRY, isolated_entry)
    result = subprocess.run(
        [sys.executable, str(isolated_entry), "--help"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "usage:" in result.stdout
    assert "health" in result.stdout


def test_readiness_is_read_only(monkeypatch, capsys):
    import json
    import runpy
    import urllib.request

    def check(request, timeout):
        assert request.full_url == "http://localhost:8191/v1"
        assert json.loads(request.data) == {"cmd": "sessions.list"}
        assert timeout == 60
        from io import BytesIO

        return BytesIO(b'{"status":"ok","sessions":[]}')

    monkeypatch.setattr(urllib.request, "urlopen", check)
    for entry in (CANONICAL, ENTRY):
        monkeypatch.setattr(sys, "argv", [str(entry), "--server", "http://localhost:8191", "health"])
        assert runpy.run_path(str(entry))["main"]() == 0
        assert json.loads(capsys.readouterr().out) == {"status": "ok", "sessions": []}
