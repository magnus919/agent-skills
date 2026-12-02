"""Check the independent counts for the synthetic warehouse example."""

import sqlite3
import unittest
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "warehouse-analytics.sql"
CUTOFF = "2026-10-15"
QUARTERS = (("2026-04-01", "2026-07-01"), ("2026-07-01", "2026-10-01"))
METRIC_QUERY = """
SELECT COUNT(CASE WHEN won_at BETWEEN opened_at AND date(opened_at, '+30 days')
                  THEN 1 END), COUNT(*)
FROM opportunity
WHERE segment = 'enterprise' AND opened_at >= ? AND opened_at < ?
  AND date(opened_at, '+30 days') <= ?
"""


class WarehouseAnalyticsTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(FIXTURE.read_text(encoding="utf-8"))

    def counts(self, query=METRIC_QUERY):
        return [self.db.execute(query, (*quarter, CUTOFF)).fetchone() for quarter in QUARTERS]

    def test_mature_conversion_for_each_quarter(self):
        self.assertEqual(self.counts(), [(12, 40), (8, 40)])

    def test_fixture_distinguishes_late_wins_and_immature_opportunities(self):
        self.assertEqual(
            self.counts(
                METRIC_QUERY.replace(
                    "won_at BETWEEN opened_at AND date(opened_at, '+30 days')", "won_at IS NOT NULL"
                )
            ),
            [(13, 40), (9, 40)],
        )
        self.assertEqual(
            self.counts(
                METRIC_QUERY.replace(
                    "  AND date(opened_at, '+30 days') <= ?", "  AND ? IS NOT NULL"
                )
            ),
            [(12, 40), (8, 41)],
        )
