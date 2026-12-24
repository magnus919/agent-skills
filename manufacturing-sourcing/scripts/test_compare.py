import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
compare = runpy.run_path(str(HERE / "compare.py"))["compare"]


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((HERE.parent / "assets/offers.json").read_text())
        self.a, self.b, self.c = self.data["offers"]

    def test_cli_contract(self):
        command = [sys.executable, str(HERE / "compare.py")]
        output = subprocess.check_output(command + [str(HERE.parent / "assets/offers.json")])
        self.assertEqual(json.loads(output), compare(self.data))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "invalid.json")
            path.write_text('{"offers": []}', encoding="utf-8")
            result = subprocess.run(command + [str(path)], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertIn(b"Invalid comparison", result.stderr)

    def test_research(self):
        a, b, c = compare(self.data)
        self.assertEqual((a["total"], b["total"]), ("12600.00", "33000.00"))
        self.assertEqual((a["obsolete_per_sale"], b["obsolete_per_sale"]),
                         ("50.40", "132.00"))
        self.assertEqual(a["contribution"], "-6.21")
        self.assertEqual((a["pre_receipt"], c["pre_receipt"]), ("12600.00", "9540.00"))
        self.assertEqual(c["peak_date"], "2027-03-02")

    def test_delayed_and_overlapping(self):
        self.c["events"][4]["date"] = "2027-04-07"
        self.assertEqual(compare(self.data)[2]["pre_receipt"], "12600.00")
        self.c["events"].append(dict(id="next", kind="other", date="2027-04-07", amount=3960))
        self.assertEqual(compare(self.data)[2]["peak"], "16560.00")

    def test_repeat_and_scrap(self):
        self.a["runs"] = 2
        for event in self.a["events"]:
            event["amount"] *= 2
        self.assertEqual(compare(self.data)[0]["total"], "25200.00")
        self.a["charges"][1]["basis"] = "accepted"
        self.a["events"][2]["amount"] -= 1020
        self.assertEqual(compare(self.data)[0]["total"], "24180.00")

    def test_invalid(self):
        for key, val in [("yield", 0), ("yield", "1.01"), ("yield", "0.0001"),
                         ("sold", 0), ("currency", "EUR"), ("price", "NaN")]:
            with self.subTest(key=key, val=val), self.assertRaises(ValueError):
                compare(dict(currency="USD", offers=[{**self.a, key: val}]))

    def test_missing_duplicate_and_mismatch(self):
        self.a["charges"].append(self.a["charges"][0])
        with self.assertRaises(ValueError):
            compare(self.data)
        self.a["charges"].pop()
        self.a["events"][0]["amount"] = 1
        with self.assertRaises(ValueError):
            compare(self.data)
        del self.a["charges"][0]["amount"]
        with self.assertRaises(KeyError):
            compare(self.data)


if __name__ == "__main__":
    unittest.main()
