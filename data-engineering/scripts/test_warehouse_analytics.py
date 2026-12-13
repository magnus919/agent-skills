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

    def test_directory_exposes_a_verified_replacement_for_stale_relation(self):
        self.assertEqual(
            self.db.execute(
                "SELECT content FROM context_root WHERE provider = 'sales' AND key = 'models'"
            ).fetchone(),
            ("Read context_model for curated opportunities",),
        )
        find_relation = (
            "SELECT name FROM sqlite_schema WHERE type IN ('table', 'view') AND name = ?"
        )
        self.assertIsNone(self.db.execute(find_relation, ("opportunity_legacy",)).fetchone())
        replacement = self.db.execute(
            """SELECT current.relation_name, current.release
            FROM context_model AS stale
            JOIN context_model AS current ON current.relation_name = stale.replacement
            WHERE stale.relation_name = ? AND current.release = ?""",
            ("opportunity_legacy", "r2"),
        ).fetchone()
        self.assertEqual(replacement, ("opportunity", "r2"))
        self.assertEqual(
            self.db.execute(find_relation, (replacement[0],)).fetchone(), ("opportunity",)
        )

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

    def resolve(self, bindings, release, instant):
        active = [name for start, end, name in bindings if start <= instant < end]
        if len(active) != 1:
            return None
        name = active[0]
        seen = set()
        while name not in seen:
            seen.add(name)
            row = self.db.execute(
                "SELECT release, replacement FROM context_model WHERE relation_name = ?", (name,)
            ).fetchone()
            if row is None:
                return None
            if row[1] is None:
                deployed = self.db.execute(
                    "SELECT 1 FROM sqlite_schema WHERE type IN ('table','view') AND name = ?",
                    (name,),
                ).fetchone()
                return name if deployed and row[0] == release else None
            name = row[1]
        return None

    def test_binding_window_and_invalid_successors(self):
        bindings = [(0, 5, "opportunity_legacy"), (5, 10, "opportunity")]
        for instant in (4, 5):
            self.assertEqual(self.resolve(bindings, "r2", instant), "opportunity")
        self.assertIsNone(self.resolve(bindings, "r2", 10))
        self.assertIsNone(self.resolve(bindings + [(4, 6, "other")], "r2", 5))
        for target in ("missing", "opportunity_legacy"):
            self.db.execute("UPDATE context_model SET replacement=? WHERE release='r2'", (target,))
            self.assertIsNone(self.resolve(bindings, "r2", 4))

    def test_migration_rehearsal(self):
        bindings = [(0, 10, "opportunity_legacy")]
        expected = [(12, 40), (8, 40)]
        self.db.execute(
            "UPDATE opportunity SET opened_at='2026-05-03' WHERE id=20"
        )
        self.db.execute("SAVEPOINT approved")
        self.db.execute("ALTER TABLE opportunity RENAME TO sales")
        self.db.execute("CREATE VIEW opportunity AS SELECT * FROM sales WHERE id<>1")
        self.assertEqual(self.counts(), [(11, 39), (8, 40)])
        self.assertIsNone(self.resolve(bindings, "r3", 5))
        self.db.execute("INSERT INTO context_model VALUES ('sales', 'r3', NULL)")
        self.db.execute("UPDATE context_model SET replacement='sales' WHERE release='r2'")
        name = self.resolve(bindings, "r3", 5)
        self.assertEqual(name, "sales")
        query = METRIC_QUERY.replace("FROM opportunity", "FROM sales")
        self.assertEqual(self.counts(query), expected)
        self.db.execute("UPDATE sales SET won_at=NULL WHERE id=41")
        self.assertEqual(self.resolve(bindings, "r3", 5), name)
        self.assertEqual(self.counts(query), [(12, 40), (7, 40)])
        self.db.execute("ROLLBACK TO approved")
        self.assertEqual(self.resolve(bindings, "r2", 5), "opportunity")
        self.assertEqual(self.counts(), expected)
