import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("readiness.py")
sys.path.insert(0, str(SCRIPT.parent))
import readiness as rr  # noqa: E402


def cli(root, *args, ok=True):
    p = subprocess.run(
        [sys.executable, str(SCRIPT), "--store", str(root), *args], capture_output=True, text=True
    )
    assert (p.returncode == 0) == ok, p.stderr or p.stdout
    return p.stdout if ok else p.stderr


def test_cli(tmp_path, record):
    root = tmp_path / "store"
    cli(root, "init")
    assert not root.exists()
    cli(root, "init", "--apply")
    f = tmp_path / "input.json"
    f.write_text(rr.encode(record))
    cli(root, "record", "--file", str(f))
    assert not list((root / "assessments").glob("*.json"))
    cli(root, "record", "--file", str(f), "--apply")
    cli(root, "validate")
    assert "failed" in cli(root, "export")
    assert "stale" in cli(root, "invalidated", "--changed", "service")
    cli(root, "record", "--file", str(f), "--apply", ok=False)
    (root / ".writer").touch()
    cli(root, "report", "--apply", ok=False)
    (root / ".writer").unlink()
    (root / "current.md").write_text("partial")
    cli(root, "validate", ok=False)
    cli(root, "report", "--apply")
    assert "failed" in (root / "current.md").read_text()
    snap = next((root / "assessments").glob("*.json"))
    snap.write_text(snap.read_text().replace("failed", "verified"))
    assert "digest" in cli(root, "status", ok=False)


@pytest.mark.parametrize(
    "key,value",
    [
        ("schema_version", 2),
        ("id", "../oops"),
        ("raw_log", "sensitive"),
        ("observed", "2025-02-31T00:00:00Z"),
    ],
)
def test_invalid(record, key, value):
    with pytest.raises(ValueError):
        rr.validate(record | {key: value}, [])


def test_bank():
    assert list(rr.CHECKS) == [f"{i:02}" for i in range(1, 76)]
    assert len({r["topic"] for r in rr.CHECKS.values()}) == 25
    rr.Draft202012Validator.check_schema(rr.SCHEMA.schema)


def test_untrusted_store(tmp_path):
    import os

    store = tmp_path / "store"
    cli(store, "init", "--apply")
    link = tmp_path / "alias"
    link.symlink_to(tmp_path)
    cli(link / "store", "status", ok=False)
    extra = store / "findings/obsolete.md"
    extra.touch()
    assert "obsolete" in cli(store, "validate", ok=False)
    extra.unlink()
    if hasattr(os, "mkfifo"):
        (store / "current.md").unlink()
        os.mkfifo(store / "current.md")
        assert "nonregular" in cli(store, "report", ok=False)
