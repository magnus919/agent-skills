"""Check the query and evidence counterexamples from a catalog checkout."""

import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OPPORTUNITIES = ROOT / "data-engineering/fixtures/warehouse-analytics.sql"

CURRENT_COHORT = """
SELECT id, (won_at BETWEEN opened_at AND date(opened_at, '+30 days')) AS won
FROM opportunity
WHERE segment = 'enterprise' AND opened_at >= '2026-07-01' AND opened_at < '2026-10-01'
  AND date(opened_at, '+30 days') <= '2026-10-15'
"""
ELIGIBLE_PASSAGES = f"""
SELECT passage.id, passage.opportunity_id, passage.score
FROM passage
JOIN ({CURRENT_COHORT}) AS cohort ON cohort.id = passage.opportunity_id
JOIN allowed_passage AS access ON access.id = passage.id
"""


class AnalyticsAgentEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(OPPORTUNITIES.read_text(encoding="utf-8"))
        self.db.executescript("""
            CREATE TABLE passage (id TEXT PRIMARY KEY, opportunity_id INTEGER, score REAL);
            INSERT INTO passage VALUES
                ('old', 1, 0.99), ('revoked', 41, 0.98), ('wrong-segment', 82, 0.97),
                ('eligible-a', 41, 0.90), ('eligible-b', 49, 0.80), ('immature', 81, 0.79);
            CREATE TABLE allowed_passage (id TEXT PRIMARY KEY);
            INSERT INTO allowed_passage SELECT id FROM passage WHERE id != 'revoked';
        """)

    def test_equivalent_queries_across_join_fanout_variants(self):
        self.db.execute("CREATE TABLE linked_call AS SELECT id AS opportunity_id FROM opportunity")
        canonical = f"SELECT COALESCE(SUM(won), 0), COUNT(*) FROM ({CURRENT_COHORT})"
        equivalent = f"""
            SELECT COUNT(DISTINCT CASE WHEN won THEN cohort.id END), COUNT(DISTINCT cohort.id)
            FROM ({CURRENT_COHORT}) AS cohort
            LEFT JOIN linked_call ON linked_call.opportunity_id = cohort.id
        """
        direct_join = f"""
            SELECT SUM(won), COUNT(*) FROM ({CURRENT_COHORT}) AS cohort
            JOIN linked_call ON linked_call.opportunity_id = cohort.id
        """
        variants = (
            (None, (8, 40)),
            (41, (9, 41)),
            (49, (9, 42)),
            (50, (9, 43)),
            (51, (9, 44)),
            (52, (9, 45)),
        )
        for extra_call, wrong_result in variants:
            with self.subTest(extra_call=extra_call):
                if extra_call is not None:
                    self.db.execute("INSERT INTO linked_call VALUES (?)", (extra_call,))
                self.assertEqual(self.db.execute(canonical).fetchone(), (8, 40))
                self.assertEqual(self.db.execute(equivalent).fetchone(), (8, 40))
                self.assertEqual(self.db.execute(direct_join).fetchone(), wrong_result)
        self.assertEqual(8 / 40, 9 / 45)
        self.db.execute("DELETE FROM linked_call WHERE opportunity_id = 42")
        self.assertEqual(self.db.execute(equivalent).fetchone(), (8, 40))

    def test_rank_inside_current_access_and_cohort(self):
        ranking = f"SELECT id FROM ({ELIGIBLE_PASSAGES}) ORDER BY score DESC, id LIMIT 2"
        global_then_filter = f"""
            SELECT id FROM (SELECT id FROM passage ORDER BY score DESC, id LIMIT 2)
            WHERE id IN (SELECT id FROM ({ELIGIBLE_PASSAGES}))
        """
        self.assertEqual(self.db.execute(global_then_filter).fetchall(), [])
        cached_ranking = self.db.execute(ranking).fetchall()
        self.assertEqual(cached_ranking, [("eligible-a",), ("eligible-b",)])
        self.assertEqual(
            self.db.execute(
                f"SELECT COUNT(DISTINCT opportunity_id) FROM ({ELIGIBLE_PASSAGES})"
            ).fetchone(),
            (2,),
        )

        self.db.execute("DELETE FROM allowed_passage WHERE id = 'eligible-a'")
        rechecked = [
            row
            for row in cached_ranking
            if self.db.execute(f"SELECT 1 FROM ({ELIGIBLE_PASSAGES}) WHERE id = ?", row).fetchone()
        ]
        self.assertEqual(rechecked, [("eligible-b",)])
        self.assertEqual(self.db.execute(ranking).fetchall(), rechecked)

    def test_activation_clarification_changes_execution_at_user_grain(self):
        self.db.executescript("""
            CREATE TABLE signup (id INTEGER PRIMARY KEY, day INTEGER);
            INSERT INTO signup VALUES (1, 1), (2, 1), (3, 1), (4, 1);
            CREATE TABLE event (user_id INTEGER, kind TEXT, day INTEGER);
            INSERT INTO event VALUES
                (1, 'onboarding', 2), (1, 'publish', 5), (1, 'publish', 6),
                (2, 'onboarding', 2), (2, 'publish', 9), (3, 'onboarding', 3);
        """)
        query = """
            SELECT COUNT(DISTINCT signup.id)
            FROM signup JOIN event ON event.user_id = signup.id
            WHERE event.kind = ? AND event.day BETWEEN signup.day AND signup.day + ?
        """
        self.assertEqual(self.db.execute(query, ("onboarding", 3)).fetchone(), (3,))
        self.assertEqual(self.db.execute(query, ("publish", 7)).fetchone(), (1,))

    def test_unchanged_totals_can_hide_wrong_membership(self):
        def evidence():
            rows = self.db.execute(CURRENT_COHORT).fetchall()
            return sorted(i for i, _ in rows), sorted(i for i, won in rows if won)

        population = list(range(41, 81))
        winners = list(range(41, 49))
        self.assertEqual(evidence(), (population, winners))
        self.db.execute("UPDATE opportunity SET won_at=NULL WHERE id=41")
        self.db.execute("UPDATE opportunity SET won_at='2026-07-20' WHERE id=49")
        actual, changed = evidence()
        self.assertEqual(actual, population)
        self.assertEqual(len(changed), len(winners))
        self.assertEqual(set(changed) ^ set(winners), {41, 49})
