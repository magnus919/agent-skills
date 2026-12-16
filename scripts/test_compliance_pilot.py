"""Exercise the pilot offline. Never use the network or a real credential."""

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import compliance_pilot as pilot


class CompliancePilotTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "out"
        env = patch.dict(
            os.environ,
            {
                "GITHUB_SHA": "fixture",
                "NOUS_API_KEY": "test-credential",
                "EVAL_BASE_URL": "https://" + pilot.HOST,
                "EVAL_MODEL": pilot.MODEL,
            },
            clear=True,
        )
        env.start()
        self.addCleanup(env.stop)
        # Mocked requests exercise the current plan without granting it live approval.
        approved = patch.object(pilot, "APPROVED", pilot.fingerprint(pilot.plan()))
        approved.start()
        self.addCleanup(approved.stop)

    def test_public_roster(self) -> None:
        jobs = pilot.plan()
        self.assertEqual(len(jobs), 24)
        for case in ["B1", "P01", "P02", "P03"]:
            selected = [(arm, prompt) for current, arm, prompt in jobs if current == case]
            self.assertEqual(
                {arm for arm, _ in selected},
                {"baseline", "reference", "router-0", "router-1", "router-2", "router-3"},
            )
            self.assertEqual(len({prompt.rsplit("Request:\n", 1)[1] for _, prompt in selected}), 1)
            for _, prompt in selected:
                self.assertNotIn("## Worked comparison", prompt)
                self.assertNotIn("Reviewer key", prompt)

    def test_changed_inputs_or_endpoint_send_nothing(self) -> None:
        jobs = pilot.plan()
        with patch.object(pilot, "request") as send:
            with self.assertRaises(ValueError):
                pilot.collect([("B1", "baseline", "new input"), *jobs[1:]], self.root)
            os.environ["EVAL_BASE_URL"] = "https://example.invalid"
            with self.assertRaises(ValueError):
                pilot.collect(jobs, self.root)
            send.assert_not_called()

    def test_blinded_outputs(self) -> None:
        answer = {
            "model": pilot.MODEL,
            "choices": [{"message": {"content": "sample answer"}, "finish_reason": "stop"}],
        }
        with patch.object(
            pilot, "request", side_effect=[{"data": [{"id": pilot.MODEL}]}, *([answer] * 24)]
        ) as send:
            pilot.collect(pilot.plan(), self.root)
            self.assertEqual(send.call_count, 25)
        mapping = json.loads((self.root / "mapping.json").read_text())
        self.assertEqual(len(mapping["samples"]), 24)
        for row in mapping["samples"]:
            raw = (self.root / row["file"]).read_bytes()
            self.assertEqual(pilot.digest(raw), row["sha256"])
            self.assertEqual(set(json.loads(raw)), {"case", "response"})

    def test_truncation_holds(self) -> None:
        with (
            patch.object(
                pilot,
                "request",
                side_effect=[
                    {"data": [{"id": pilot.MODEL}]},
                    {"choices": [{"message": {"content": "partial"}, "finish_reason": "length"}]},
                ],
            ),
            self.assertRaises(ValueError),
        ):
            pilot.collect(pilot.plan(), self.root)
        self.assertFalse((self.root / "mapping.json").exists())

    def test_no_redirect_or_retry(self) -> None:
        with patch("http.client.HTTPSConnection") as create:
            conn = create.return_value
            conn.getresponse.return_value.status = 302
            with self.assertRaises(RuntimeError):
                pilot.request("dummy", "prompt")
            create.assert_called_once_with(pilot.HOST, timeout=90)
            conn.request.assert_called_once()
            conn.close.assert_called_once()
