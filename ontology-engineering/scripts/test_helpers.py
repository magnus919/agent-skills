"""Exercise the installed CLI boundary without network or optional dependencies."""

import json
import subprocess
import sys
import tempfile
import unittest
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sample(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class Helpers(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def invoke(self, name, code=0, **args):
        cmd = [sys.executable, "-B", str(ROOT / "scripts" / (name + ".py"))]
        for k, v in args.items():
            if isinstance(v, dict | bytes):
                f = self.folder / k
                f.write_bytes(v if isinstance(v, bytes) else json.dumps(v).encode())
                v = f
            cmd.extend(["--" + k, str(v)])
        p = subprocess.run(cmd, cwd=self.folder, text=True, capture_output=True, timeout=20)
        self.assertEqual(p.returncode, code, p.stderr + p.stdout)
        if code == 2:
            self.assertTrue(p.stderr)
            self.assertNotIn("Traceback", p.stderr)
            return
        data = json.loads(p.stdout)
        self.assertEqual(data["ok"], code == 0)
        return data

    def test_trace(self):
        suite = sample("templates/question-suite.json")
        self.assertEqual(self.invoke("check_trace", suite=suite)["questions"], 3)
        for change, code in [
            ({"owner": " "}, 2),
            ({"id": "CQ-S1"}, 2),
            ({"mapping": "missing"}, 1),
            ({"supersedes": "CQ-H1"}, 1),
            ({"parent": "missing"}, 1),
            ({"terms": ["bogus"]}, 1),
            ({"split": "held-out"}, 2),
            ({"expectation": ""}, 2),
            ({"test": "lost"}, 1),
        ]:
            s = sample("templates/question-suite.json")
            s["questions"][-1].update(change)
            self.invoke("check_trace", code, suite=s)
        suite["questions"][1].pop("witness")
        self.invoke("check_trace", 2, suite=suite)

    def test_io(self):
        for x in [
            b'{"version":1,"version":1}',
            b"[]",
            b"\xff",
            b" " * 2000001,
            self.folder,
            self.folder / "absent",
        ]:
            self.invoke("check_trace", 2, suite=x)

    def test_profile(self):
        left = ROOT / "fixtures/assignments.csv"
        contract = sample("templates/mapping.json")

        def run(right, code):
            return self.invoke("profile_mapping", code, left=left, right=right, contract=contract)

        self.assertEqual(run(ROOT / "fixtures/providers.csv", 0)["joined_rows"], 4)
        self.assertEqual(run(ROOT / "fixtures/duplicate.csv", 1)["joined_rows"], 5)
        self.assertEqual(run(b"id\n1\nUNKNOWN\n", 1)["left"]["unmatched_rows"], 4)
        for x in [b"id,id\n1,1", b"id\na,b", b"id", b"code\n01", b'id\n"open']:
            run(x, 2)
        contract["temporal"] = True
        run(ROOT / "fixtures/providers.csv", 2)

    def test_composite(self):
        d = b"a,b\n1,2\n1,2\n1,3\n,2"
        result = self.invoke(
            "profile_mapping",
            1,
            left=d,
            right=d,
            contract={
                "version": 1,
                "left": ["a", "b"],
                "right": ["a", "b"],
                "sentinels": [],
                "cardinality": "n:n",
            },
        )
        self.assertEqual(result["joined_rows"], 5)
        self.assertEqual(result["left"]["missing"], 1)

    def test_impact(self):
        links = {
            "version": 1,
            "requires": {"a": ["d"], "b": ["a"], "c": ["a"], "d": ["b", "c", "e"], "e": []},
        }
        report = self.invoke("impact", dependencies=links, changed="a")
        self.assertEqual(report["paths"]["d"], ["a", "b", "d"])
        self.assertEqual(report["other_inputs_to_review"]["d"], ["e"])
        self.invoke("impact", 2, dependencies=links, changed="unknown")
        del links["requires"]["e"]
        self.invoke("impact", 2, dependencies=links, changed="a")

    def test_compare(self):
        old = sample("fixtures/baseline.json")
        new = sample("fixtures/candidate.json")
        oracle = sample("templates/evidence.json")

        def run(code=0):
            if code == 2:
                return self.invoke(
                    "compare_answers", code, baseline=old, candidate=new, oracle=oracle
                )
            return self.invoke("compare_answers", code, baseline=old, candidate=new, oracle=oracle)[
                "cases"
            ]["CQ-H1"]

        self.assertTrue(run()["newly_correct"])
        a, b = old["cases"][0], new["cases"][0]
        a["result"], b["result"] = b["result"], a["result"]
        self.assertTrue(run(1)["regression"])
        a["result"] = list(b["result"])
        self.assertFalse(run(1)["changed"])
        b["result"] *= 2
        self.assertTrue(run(1)["changed"])
        oracle["cases"][0]["expected"] = a["result"]
        oracle["cases"][0]["mode"] = "set"
        self.assertFalse(run()["changed"])
        oracle["cases"][0]["mode"] = "ordered"
        b["result"] = list(reversed(a["result"][:2]))
        oracle["cases"][0]["expected"] = a["result"][:2]
        self.assertTrue(run(1)["regression"])
        b["result"] = [{"v": {"type": "bnode", "value": "_:b"}}]
        run(2)
        b.update(status="abstained", result=None)
        self.assertEqual(run(1)["candidate"], "abstained")
        b.update(status="unavailable")
        self.assertIsNone(run(1)["changed"])
        b["id"] = "other"
        self.assertEqual(run(1)["candidate"], "omitted")
        new["cases"].append(b)
        run(2)
        new["cases"] = [b]
        new["context"]["graph"] = "stale"
        run(2)
        oracle["candidate"] = new["context"]
        new["context"]["data"] = "different"
        run(2)

    def test_scalar_types(self):
        old = sample("fixtures/baseline.json")
        new = sample("fixtures/candidate.json")
        oracle = sample("templates/evidence.json")
        oracle["cases"][0].update(mode="scalar", expected=1)
        old["cases"][0]["result"] = 1
        new["cases"][0]["result"] = True
        self.invoke("compare_answers", 1, baseline=old, candidate=new, oracle=oracle)

    def test_scalar_precision(self):
        def envelope(path, token):
            data = sample(path)
            if "expected" in data["cases"][0]:
                data["cases"][0].update(mode="scalar", expected="TOKEN")
            else:
                data["cases"][0]["result"] = "TOKEN"
            return json.dumps(data).replace('"TOKEN"', token).encode()

        for token, code in [
            ("9007199254740992.00", 0),
            ("9007199254740993.0", 1),
            ("9007199254740992", 1),
            ("NaN", 2),
            ("Infinity", 2),
        ]:
            result = self.invoke(
                "compare_answers",
                code,
                baseline=envelope("fixtures/baseline.json", "9007199254740992.0"),
                candidate=envelope("fixtures/candidate.json", token),
                oracle=envelope("templates/evidence.json", "9007199254740992.0"),
            )
            if code == 1:
                self.assertTrue(result["cases"]["CQ-H1"]["regression"])

    def test_literal_identity(self):
        old = sample("fixtures/baseline.json")
        new = sample("fixtures/candidate.json")
        oracle = sample("templates/evidence.json")
        old["cases"][0]["result"] = oracle["cases"][0]["expected"] = [
            {"name": {"type": "literal", "value": "bank", "lang": "en"}}
        ]
        for qualifier, code in [
            ({"lang": "EN"}, 0),
            ({"lang": "fr"}, 1),
            ({"datatype": "http://www.w3.org/2001/XMLSchema#string"}, 1),
        ]:
            new["cases"][0]["result"] = [
                {"name": {"type": "literal", "value": "bank", **qualifier}}
            ]
            self.invoke("compare_answers", code, baseline=old, candidate=new, oracle=oracle)

    def test_assignment_projection(self):
        # A consistent row count cannot catch a swapped provider code.
        import csv

        with (ROOT / "fixtures/assignments.csv").open(encoding="utf-8") as stream:
            assignments = list(csv.DictReader(stream))
        with (ROOT / "fixtures/providers.csv").open(encoding="utf-8") as stream:
            providers = {row["id"]: row["label"] for row in csv.DictReader(stream)}
        projected = [(row["assignment"], providers[row["provider"]]) for row in assignments]
        self.assertEqual(
            projected, [("a", "North"), ("b", "South"), ("c", "UnknownEnd"), ("d", "Other")]
        )

    def test_fixed_example(self):
        self.invoke("run_example", 2, case="https://example.org/")
        try:
            available = version("rdflib") == "7.6.0"
        except PackageNotFoundError:
            available = False
        result = self.invoke("run_example", 0 if available else 2, case="handover")
        if available:
            self.assertEqual(len(result["cases"]), 6)


if __name__ == "__main__":
    unittest.main()
