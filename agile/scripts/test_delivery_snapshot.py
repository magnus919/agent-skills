import importlib.util
import json
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("delivery_snapshot.py")
ROOT = SCRIPT.resolve().parents[1]
spec = importlib.util.spec_from_file_location("agile_delivery_snapshot", SCRIPT)
assert spec is not None and spec.loader is not None
delivery_snapshot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(delivery_snapshot)
summarize = delivery_snapshot.summarize


class DeliverySnapshotTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "templates" / "delivery-snapshot.json").read_text())

    def test_cli_keeps_added_scope_separate_from_completion(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT),
             str(ROOT / "templates" / "delivery-snapshot.json")],
            check=True, capture_output=True, text=True,
        )
        payload = json.loads(result.stdout)
        self.assertEqual((payload["net_scope_change"], payload["net_completed"]), (3, 3))
        self.assertEqual(payload["remaining"], 7)
        self.assertEqual(payload["scenarios"]["faster"], {
            "rate_per_period": 2, "whole_periods_to_finish": 4,
            "additional_done_by_horizon": 6, "remaining_at_horizon": 1,
        })

    def test_forecast_is_optional(self):
        del self.data["rates"]
        del self.data["periods_available"]
        self.assertNotIn("scenarios", summarize(self.data))

    def test_complete_scope_needs_no_more_periods(self):
        self.data["snapshots"][-1] = {"period": "W2", "scope": 9, "done": 9}
        result = summarize(self.data)
        self.assertEqual(result["net_scope_change"], -3)
        self.assertEqual(result["scenarios"]["slower"]["whole_periods_to_finish"], 0)
        self.assertEqual(result["scenarios"]["slower"]["additional_done_by_horizon"], 0)

    def test_invalid_data_is_rejected(self):
        invalid = [
            ({"rates": {"zero": 0}}, "integer"),
            ({"rates": {"boolean": True}}, "integer"),
            ({"rates": None}, "nonempty"),
            ({"periods_available": None}, "integer"),
            ({"snapshots": self.data["snapshots"][:1]}, "baseline"),
            ({"snapshots": [{"period": "a", "scope": 2, "done": 1}] * 2}, "duplicate period"),
            ({"snapshots": [{"period": "a", "scope": 2, "done": 1},
                            {"period": "b", "scope": 1, "done": 2}]}, "cannot exceed"),
            ({"snapshots": [{"period": "a", "scope": 2, "done": 1},
                            {"period": "b", "scope": 1, "done": 0}]}, "rebaseline"),
        ]
        for patch, message in invalid:
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, message):
                summarize(self.data | patch)

    def test_cli_rejects_duplicate_keys_without_emitting_json(self):
        with TemporaryDirectory() as directory:
            bad_input = Path(directory) / "duplicate-key.json"
            bad_input.write_text('{"unit": "items", "unit": "hours"}', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(bad_input)],
                capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("duplicate JSON key: unit", result.stderr)


if __name__ == "__main__":
    unittest.main()
