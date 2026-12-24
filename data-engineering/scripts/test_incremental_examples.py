import sqlite3
import unittest
from pathlib import Path


class Incremental(unittest.TestCase):
    def test_documented_apply(self):
        guide = Path(__file__).resolve().parents[1] / "references/incremental-and-cdc.md"
        sql = guide.read_text(encoding="utf-8").split("```sql")[1].split("```")[0]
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

    def test_visibility_after_completed_cut(self):
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE src(id PRIMARY KEY, ts)")
            db.execute("CREATE TABLE dst(id PRIMARY KEY, ts)")
            db.execute("INSERT INTO src VALUES(2,10)")
            db.execute("INSERT INTO dst SELECT * FROM src")
            cut = db.execute("SELECT MAX(ts) FROM src").fetchone()[0]
            db.commit()
            db.execute("INSERT INTO src VALUES(1,10),(3,9),(4,11)")
            db.commit()
            self.assertEqual(db.execute("SELECT id FROM src WHERE ts>?", (cut,)).fetchall(), [(4,)])
            for _ in range(2):
                db.execute("INSERT OR IGNORE INTO dst SELECT * FROM src WHERE ts>=?", (cut - 1,))
                self.assertEqual(db.execute("SELECT * FROM dst ORDER BY id").fetchall(),
                                 [(1, 10), (2, 10), (3, 9), (4, 11)])

    def test_dbt_selection_sql_only(self):
        guide = Path(__file__).resolve().parents[1] / "references/dbt-patterns.md"
        section = guide.read_text(encoding="utf-8").split("### Incremental\n")[1]
        query = section.split(") }}\n", 1)[1].split("{% endif %}")[0]
        query = query.replace("{{ ref('orders_at_cut') }}", "src").replace("{{ this }}", "dst")
        query = query.replace("{% if is_incremental() %}", "").replace("{{ var('replay_start_seq', 0) }}", "9")
        active = section.split("```sql")[2].split("```")[0].replace("{{ ref('orders_state') }}", "dst")
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE src(order_id,amount,commit_seq,is_deleted)")
            db.execute("INSERT INTO src VALUES(1,10,3,0),(2,NULL,10,1),(3,NULL,4,0),(4,50,5,1)")
            db.execute("CREATE TABLE dst AS SELECT * FROM src WHERE 0")
            db.execute("INSERT INTO dst " + query)
            self.assertEqual(db.execute(active + " ORDER BY order_id").fetchall(), [(1, 10, 3), (3, None, 4)])
            self.assertEqual(db.execute(query).fetchall(), [(2, None, 10, 1)])
            # Exercise the documented state apply with the selected tombstone.
            # The dbt adapter's generated MERGE requires separate integration tests.
            apply = (guide.parent / "incremental-and-cdc.md").read_text(encoding="utf-8")
            apply = apply.split("```sql")[1].split("```")[0]
            db.execute("CREATE TABLE current_rows(tenant,id,version,amount,deleted, PRIMARY KEY(tenant,id))")
            db.execute(apply, ("north", 2, 7, 20, 0))
            order, amount, version, deleted = db.execute(query).fetchone()
            db.execute(apply, ("north", order, version, amount, deleted))
            self.assertEqual(db.execute("SELECT * FROM current_rows WHERE deleted=0").fetchall(), [])
            db.execute(apply, ("north", 2, 11, 30, 0))
            db.execute(apply, ("north", order, version, amount, deleted))
            self.assertEqual(db.execute("SELECT amount FROM current_rows WHERE deleted=0").fetchall(), [(30,)])


if __name__ == "__main__":
    unittest.main()
