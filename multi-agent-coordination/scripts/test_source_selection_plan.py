"""Exercise a fixed three-source plan oracle without workers or network."""

import unittest


def plan_covers_request(dispatched, required, expected_dispatch, expected_required):
    """The reference sets come from the request fixture, independently of the planner."""
    return dispatched == expected_dispatch and required == expected_required


def coverage_status(statuses, dispatched, required, allow_partial):
    searched = {source for source in dispatched if statuses.get(source) in {"found", "empty"}}
    if searched == dispatched:
        return "complete"
    useful_result = any(statuses.get(source) == "found" for source in dispatched)
    if required <= searched and allow_partial and useful_result:
        return "partial"
    return "incomplete"


class SourceSelectionPlanTests(unittest.TestCase):
    def test_named_source_excludes_unrequested_searches(self):
        required = {"github"}
        expected = {"github"}
        self.assertTrue(plan_covers_request(expected, required, expected, required))
        self.assertFalse(
            plan_covers_request({"github", "devto"}, required, expected, required)
        )

    def test_comparison_requires_both_sources(self):
        expected = {"github", "devto"}
        self.assertTrue(plan_covers_request(expected, expected, expected, expected))
        self.assertFalse(plan_covers_request(expected, {"github"}, expected, expected))
        self.assertEqual(
            coverage_status({"github": "found", "devto": "empty"}, expected, expected, False),
            "complete",
        )
        self.assertEqual(
            coverage_status({"github": "found", "devto": "denied"}, expected, expected, True),
            "incomplete",
        )

    def test_optional_timeout_allows_only_declared_partial_delivery(self):
        dispatched = {"github", "devto", "stackoverflow"}
        statuses = {"github": "found", "devto": "empty", "stackoverflow": "deadline"}
        self.assertEqual(coverage_status(statuses, dispatched, set(), True), "partial")
        self.assertEqual(coverage_status(statuses, dispatched, set(), False), "incomplete")
        del statuses["stackoverflow"]
        self.assertEqual(coverage_status(statuses, dispatched, set(), False), "incomplete")
        statuses["github"] = "failed"
        self.assertEqual(coverage_status(statuses, dispatched, set(), True), "incomplete")

    def test_race_uses_first_verified_equivalent_candidate(self):
        completion_order = [
            ("fast-invalid", False),
            ("valid", True),
            ("slow-valid", True),
        ]
        winner = next(candidate for candidate, verified in completion_order if verified)
        self.assertEqual(winner, "valid")
