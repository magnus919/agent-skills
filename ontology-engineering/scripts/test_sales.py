"""Synthetic contrasts only. No agent, vendor runtime or access controls."""
import sqlite3
import unittest
from pathlib import Path


class Sales(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript((Path(__file__).parents[1] / "fixtures/sales.sql").read_text())

    def test_roles_and_migration(self):
        query = """SELECT region,sum(gross_cents) FROM sale s
                   JOIN {} p ON s.id=p.id
                   JOIN customer c ON c.id=p.party AND c.tenant=p.tenant GROUP BY region"""
        self.assertEqual(dict(self.db.execute(query.format("payer_v1"))), {"East": 4000, "West": 10000})
        self.assertEqual(dict(self.db.execute(query.format("payer_v2"))), {"East": 10000, "West": 4000})

    def test_grain_and_identity(self):
        for source, total in [
            ("sale", 14000),
            ("sale JOIN line ON sale.id=line.sale_id", 24000),
            ("sale JOIN customer ON payer=customer.id", 18000),
        ]:
            self.assertEqual(self.db.execute("SELECT sum(gross_cents) FROM " + source).fetchone()[0], total)
        self.assertEqual(self.db.execute("SELECT sum(recognized_cents) FROM sale").fetchone()[0], 10000)

    def test_new_channel(self):
        self.db.execute("INSERT INTO sale VALUES (3,'A',1,NULL,700,0)")
        query = """SELECT coalesce(c.region, 'unresolved'), sum(s.gross_cents)
                   FROM sale s LEFT JOIN customer c
                     ON s.tenant=c.tenant AND s.payer=c.id
                   GROUP BY c.region"""
        self.assertEqual(
            dict(self.db.execute(query)),
            {"East": 4000, "West": 10000, "unresolved": 700},
        )
