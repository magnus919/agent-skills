"""Check the public fixture stream against a separately specified ledger."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


class SemanticControls(unittest.TestCase):
    def test_exact_damage(self):
        script = Path(__file__).with_name("semantic-mutation-suite.py")
        cases = json.loads(subprocess.check_output([sys.executable, str(script)]))
        expected = {
            "clean": [],
            "category-loss": [["A", "category"]],
            "date-loss": [[key, "date"] for key in "ABC"],
            "absolute-value": [["B", "cents"]],
            "sign-swap": [["B", "cents"], ["C", "cents"]],
        }
        self.assertEqual([case["case"] for case in cases], list(expected))
        ledger = {
            "A": ("in-kind", "2026-12-14", 100),
            "B": ("cash", "2026-12-15", -40),
            "C": ("cash", "2026-12-16", 40),
        }
        for case in cases:
            name, rows = case["case"], case["rows"]
            with self.subTest(case=name):
                self.assertCountEqual([r["id"] for r in rows], list(ledger))
                observed = []
                for row in rows:
                    key = row["id"]
                    for field, value in zip(("category", "date", "cents"), ledger[key]):
                        if row[field] != value:
                            observed.append([key, field])
                self.assertEqual(observed, expected[name])
                self.assertEqual(case["violations"], observed)
                self.assertEqual(sum(r["cents"] for r in rows),
                                 180 if name == "absolute-value" else 100)
                if name == "sign-swap":
                    self.assertEqual(sorted(r["cents"] for r in rows), [-40, 40, 100])
                if name == "date-loss":
                    self.assertTrue(all(r["date"] is None for r in rows))
                if name == "category-loss":
                    self.assertTrue(all(r["category"] == "cash" for r in rows))


if __name__ == "__main__":
    unittest.main()
