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
        self.event = Path(temp.name) / "event.json"
        self.payload = {
            "inputs": {
                "reviewed_sha": "a" * 40,
                "approved_digest": pilot.APPROVED,
                "approve_public_pilot": "true",
            },
            "repository": {"private": False, "full_name": "magnus919/agent-skills"},
        }
        self.event.write_text(json.dumps(self.payload))
        env = patch.dict(
            os.environ,
            {
                "GITHUB_SHA": "a" * 40,
                "GITHUB_ACTIONS": "true",
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_ACTOR": "magnus919",
                "GITHUB_REF": "refs/heads/main",
                "GITHUB_RUN_ATTEMPT": "1",
                "GITHUB_WORKFLOW_REF": "magnus919/agent-skills/.github/workflows/compliance-pilot.yml@refs/heads/main",
                "GITHUB_EVENT_PATH": str(self.event),
                "NOUS_API_KEY": "test-credential",
                "EVAL_BASE_URL": "https://" + pilot.HOST,
                "EVAL_MODEL": pilot.MODEL,
            },
            clear=True,
        )
        env.start()
        self.addCleanup(env.stop)

    def test_approval_mismatch_blocks_before_catalog(self) -> None:
        for field, value in [
            ("reviewed_sha", "b" * 40),
            ("approved_digest", "0" * 64),
            ("approve_public_pilot", "false"),
        ]:
            event = json.loads(json.dumps(self.payload))
            event["inputs"][field] = value
            self.event.write_text(json.dumps(event))
            with patch.object(pilot, "request") as send, self.assertRaises(ValueError):
                pilot.collect(pilot.plan(), self.root)
            send.assert_not_called()
        self.event.write_text(json.dumps(self.payload))
        for field in (
            "GITHUB_ACTOR",
            "GITHUB_WORKFLOW_REF",
            "GITHUB_RUN_ATTEMPT",
            "GITHUB_EVENT_NAME",
            "GITHUB_REF",
        ):
            with (
                patch.dict(os.environ, {field: "other"}),
                patch.object(pilot, "request") as send,
                self.assertRaises(ValueError),
            ):
                pilot.collect(pilot.plan(), self.root)
            send.assert_not_called()

    def test_short_body_rejected_even_if_valid_json(self) -> None:
        with patch("http.client.HTTPSConnection") as create:
            response = create.return_value.getresponse.return_value
            response.status = 200
            response.getheader.return_value = "9"
            response.read.return_value = b"{}"
            with self.assertRaises(ValueError):
                pilot.request("dummy", "prompt")

    def test_public_roster(self) -> None:
        jobs = pilot.plan()
        self.assertEqual(len(jobs), 24)
        self.assertEqual(pilot.fingerprint(jobs), pilot.APPROVED)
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

    def test_error_body_never_echoed(self) -> None:
        with patch("http.client.HTTPSConnection") as create:
            conn = create.return_value
            response = conn.getresponse.return_value
            response.status = 400
            response.read.return_value = b"Unsupported parameter: temperature, dummy, prompt"
            with self.assertRaises(RuntimeError) as caught:
                pilot.request("dummy", "prompt")
            self.assertEqual(
                str(caught.exception), "Nous generation HTTP 400 (parameter). No retries."
            )
            response.read.assert_called_once_with(8192)
            conn.request.assert_called_once()
            conn.close.assert_called_once()
        self.assertEqual(pilot.rejection_hint(b"unexpected private text"), "unclassified")

    def test_catalog_client_identity(self) -> None:
        with patch("http.client.HTTPSConnection") as create:
            conn = create.return_value
            conn.getresponse.return_value.read.return_value = b""
            conn.getresponse.return_value.status = 403
            with self.assertRaisesRegex(RuntimeError, "403"):
                pilot.request("dummy")
            conn.request.assert_called_once()
            args, kwargs = conn.request.call_args
            self.assertEqual(args, ("GET", "/v1/models"))
            self.assertEqual(kwargs["headers"]["User-Agent"], "agent-skills-compliance-pilot/1.0")

    def test_no_redirect_or_retry(self) -> None:
        with patch("http.client.HTTPSConnection") as create:
            conn = create.return_value
            conn.getresponse.return_value.read.return_value = b""
            conn.getresponse.return_value.status = 302
            with self.assertRaises(RuntimeError):
                pilot.request("dummy", "prompt")
            create.assert_called_once_with(pilot.HOST, timeout=90)
            conn.request.assert_called_once()
            conn.close.assert_called_once()
