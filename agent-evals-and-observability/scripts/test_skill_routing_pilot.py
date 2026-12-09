import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "run_skill_routing_pilot", Path(__file__).with_name("run_skill_routing_pilot.py")
)
if _spec is None or _spec.loader is None:
    raise RuntimeError("unable to load routing pilot script")
_pilot = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pilot)
summarize = _pilot.summarize


class RoutingPilotReportsTest(unittest.TestCase):
    def write_summary(self, events):
        with tempfile.TemporaryDirectory() as root:
            report = Path(root) / "routing.json"
            report.write_text(json.dumps({
                "results": [{
                    "id": "neighbors/0001",
                    "result": {"events": events},
                    "assertions": [{"name": "routing", "passed": True}],
                }],
            }))
            return summarize(report)["cases"]["neighbors/0001"][0]

    def test_missing_trace_is_not_a_no_skill_observation(self):
        observation = self.write_summary([])
        self.assertEqual(observation["trace"], "missing-or-incomplete")

    def test_completed_turn_without_skill_is_observed(self):
        observation = self.write_summary([
            {"type": "turn.settled", "data": {"outcome": "completed"}},
        ])
        self.assertEqual(observation["trace"], "observed")
        self.assertEqual(observation["skills"], [])

    def test_rejected_neighbor_load_is_visible(self):
        observation = self.write_summary([
            {"type": "call.requested", "data": {
                "callId": "c1", "capability": {"kind": "skill", "name": "data-cleaning"},
            }},
            {"type": "call.settled", "data": {"callId": "c1", "outcome": "failed"}},
            {"type": "turn.settled", "data": {"outcome": "completed"}},
        ])
        self.assertEqual(observation["skills"], [{"name": "data-cleaning", "outcome": "failed"}])


if __name__ == "__main__":
    unittest.main()
