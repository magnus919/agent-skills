"""Exercise the shipped commands with supported and invalid inputs."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPTS = Path(__file__).resolve().parent


class HouseplantsCLI(unittest.TestCase):
    def cli(self, script, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / script), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_light_combines_non_overlapping_periods(self):
        result = self.cli(
            "grow_calculator.py", "light", "--period", "100", "9",
            "--period", "150", "3",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(output["duration_hours"], 12)
        self.assertAlmostEqual(output["dli_mol_m2_day"], 4.86)

    def test_light_rejects_invalid_and_overlapping_periods(self):
        for periods in [
            ("--period", "100", "24", "--period", "10", "1"),
            ("--period", "nan", "8"),
            ("--period", "100", "-1"),
        ]:
            with self.subTest(periods=periods):
                result = self.cli("grow_calculator.py", "light", *periods)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")

    def test_mix_preserves_unit_and_relative_amounts(self):
        result = self.cli(
            "grow_calculator.py", "mix", "--total", "4.5",
            "--part", "pine bark", "2", "--part", "pumice", "1",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            json.loads(result.stdout),
            {"total_volume": 4.5, "ingredients": {"pine bark": 3, "pumice": 1.5}},
        )

    def test_mix_rejects_duplicate_ingredients(self):
        result = self.cli(
            "grow_calculator.py", "mix", "--total", "1",
            "--part", "Bark", "2", "--part", " bark ", "1",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("unique", result.stderr)

    def test_drydown_distinguishes_interrupted_open_and_observed_cycles(self):
        logfile = (
            "date,root_zone,watered\n"
            "2026-06-01,unknown,yes\n"
            "2026-06-03,moist,yes\n"
            "2026-06-08,ready,no\n"
            "2026-06-09,ready,yes\n"
            "2026-06-12,unknown,no\n"
        )
        with TemporaryDirectory() as directory:
            path = Path(directory) / "drydown.csv"
            path.write_text(logfile, encoding="utf-8")
            result = self.cli("drydown.py", str(path))
            self.assertEqual(path.read_text(encoding="utf-8"), logfile)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(output["observed_cycles"], [
            {"watered_on": "2026-06-03", "first_observed_ready_on": "2026-06-08", "days": 5},
        ])
        self.assertEqual(output["median_days_to_first_ready_observation"], 5)
        self.assertEqual(output["cycles_rewatered_before_ready_was_observed"], 1)
        self.assertTrue(output["awaiting_next_ready_observation"])

    def test_drydown_empty_and_bad_dates(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "drydown.csv"
            path.write_text("date,root_zone,watered\n", encoding="utf-8")
            result = self.cli("drydown.py", str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIsNone(json.loads(result.stdout)["median_days_to_first_ready_observation"])
            path.write_text(
                "date,root_zone,watered\n2026-06-05,wet,yes\n2026-06-05,ready,no\n",
                encoding="utf-8",
            )
            result = self.cli("drydown.py", str(path))
            self.assertEqual(result.returncode, 2)
            self.assertIn("strictly increasing", result.stderr)


if __name__ == "__main__":
    unittest.main()
