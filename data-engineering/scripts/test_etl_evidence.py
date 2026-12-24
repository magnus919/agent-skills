import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
MANIFEST = (HERE.parent / "templates/batch-manifest.json").read_text(encoding="utf-8")
ROW = dict(scope="s", record="private", line="a", disposition="accepted", currency="USD", minor=10)


def lines(*rows):
    return "".join(json.dumps(row) + "\n" for row in rows)


class Evidence(unittest.TestCase):
    def check(self, name, expected, observed, code):
        with tempfile.TemporaryDirectory() as directory:
            a, b = [Path(directory) / x for x in ("a", "b")]
            a.write_text(expected)
            b.write_text(observed)
            result = subprocess.run([sys.executable, str(HERE / (name + ".py")), str(a), str(b)],
                                    capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"], ["match", "discrepancy", "invalid"][code])
            self.assertNotIn("private", result.stdout + result.stderr)

    def test_inventory(self):
        obj = json.loads(MANIFEST)
        item = obj["objects"][0]
        for items, code in [([item], 0), ([], 1), ([item, dict(item, name="b")], 1),
                            ([item, item], 2), ([dict(item, bytes=True)], 2),
                            ([dict(item, version="old")], 1), ([dict(item, sha256="b"*64)], 1)]:
            self.check("check_manifest", MANIFEST, json.dumps(dict(obj, objects=items)), code)
        self.check("check_manifest", json.dumps(dict(obj, objects=[])), MANIFEST, 2)
        self.check("check_manifest", MANIFEST, '{"a":1,"a":2}', 2)

    def test_roster(self):
        other = dict(ROW, line="b", minor=20)
        exception = dict(ROW, record="other", line="c", disposition="excluded")
        expected = lines(ROW, other, exception)
        for observed, code in [(lines(exception, other, ROW), 0), ("", 1),
                               (lines(ROW, other), 1), (expected + lines(ROW), 1),
                               (lines(dict(ROW, minor=20), dict(other, minor=10), exception), 1),
                               (lines(dict(ROW, minor=10.0)), 2), (lines(dict(ROW, minor=True)), 2),
                               (lines(dict(ROW, currency="EUR"), other, exception), 1),
                               (" " * 4194305, 2), (lines(ROW)*10001, 2)]:
            self.check("reconcile_batch", expected, observed, code)
        mixed = lines(ROW, dict(other, disposition="excluded"))
        self.check("reconcile_batch", mixed, mixed, 2)
        self.check("reconcile_batch", expected, mixed, 2)
        self.check("reconcile_batch", expected, lines(dict(ROW, minor=10**38)), 2)
        self.check("reconcile_batch", "", expected, 2)
        self.check("reconcile_batch", lines(ROW, ROW), expected, 2)

    def test_exercise(self):
        guide = (HERE.parent / "references/settlement-recovery.md").read_text(encoding="utf-8")
        roster = guide.split("```jsonl\n")[1].split("```")[0]
        rows = [json.loads(s) for s in roster.splitlines()]
        self.check("reconcile_batch", roster, lines(*rows), 0)
        rows[0]["minor"], rows[1]["minor"] = rows[1]["minor"], rows[0]["minor"]
        self.check("reconcile_batch", roster, lines(*rows), 1)
        receipt = json.loads((HERE.parent / "templates/run-receipt.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt["sinks"]["warehouse"]["published"], receipt["candidate"])
        self.assertIsNone(receipt["sinks"]["crm"]["committed"])

    def test_usage_and_file_identity(self):
        import os
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data"
            path.write_text(MANIFEST, encoding="utf-8")
            alias = Path(directory) / "alias"
            os.link(path, alias)
            cases = [[], [path], [path, path], [path, alias], [path, directory], [path]*3]
            if hasattr(os, "mkfifo"):
                fifo = Path(directory) / "pipe"
                os.mkfifo(fifo)
                cases.append([path, fifo])
            for args in cases:
                proc = subprocess.run([sys.executable, str(HERE / "check_manifest.py"), *args],
                                      text=True, capture_output=True, timeout=10)
                self.assertEqual(proc.returncode, 2, proc.stderr)
                self.assertEqual(json.loads(proc.stdout)["status"], "invalid")


    def test_help_never_signals_match(self):
        for name in ("check_manifest", "reconcile_batch"):
            proc = subprocess.run([sys.executable, str(HERE / (name + ".py")), "--help"],
                                  text=True, capture_output=True)
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(json.loads(proc.stdout)["status"], "help")


if __name__ == "__main__":
    unittest.main()
