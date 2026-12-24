import sqlite3
import unittest
from pathlib import Path


class Incremental(unittest.TestCase):
    def test_documented_apply(self):
        guide = Path(__file__).resolve().parents[1] / "references/incremental-and-cdc.md"
        sql = guide.read_text().split("```sql")[1].split("```")[0]
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE current_rows(tenant,id,version,amount,deleted, PRIMARY KEY(tenant,id))")
            db.execute("CREATE TABLE src(id,ts)")
            db.execute("INSERT INTO src VALUES(1,10),(2,9),(3,5),(4,11)")
            strict = "SELECT id FROM src WHERE ts > (SELECT MAX(version) FROM current_rows)"
            self.assertEqual(db.execute(strict).fetchall(), [])
            db.execute(sql, ("a", 2, 10, 5, 0))
            self.assertEqual(db.execute(strict).fetchall(), [(4,)])
            self.assertEqual(db.execute("SELECT id FROM src WHERE (ts,id)>(10,2)").fetchall(), [(4,)])
            self.assertEqual(db.execute("SELECT id FROM src WHERE ts>=8 ORDER BY id").fetchall(),
                             [(1,), (2,), (4,)])
            for _ in range(2):
                db.executemany(sql, [("a", 2, 12, None, 1), ("a", 2, 11, 50, 0),
                                     ("b", 2, 11, 9, 0), ("b", 2, 8, 1, 0)])
                self.assertEqual(db.execute("SELECT * FROM current_rows ORDER BY tenant").fetchall(),
                                 [("a", 2, 12, None, 1), ("b", 2, 11, 9, 0)])
