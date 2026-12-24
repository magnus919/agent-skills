"""Offline counterexamples for the catalog's SQL patterns. No persistent data."""
import platform
import sqlite3

def trial():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE src(id INTEGER PRIMARY KEY, updated_at INTEGER, amount INTEGER);
    CREATE TABLE dst(id INTEGER PRIMARY KEY, updated_at INTEGER, amount INTEGER);
    INSERT INTO src VALUES (2,10,20);
    """)
    def ids(predicate):
        return [r[0] for r in db.execute(
            "SELECT id FROM src WHERE " + predicate + " ORDER BY id")]
    def check(label, actual, expected):
        if actual != expected:
            raise AssertionError((label, actual, expected))
        print(label, actual)
    strict = "updated_at > (SELECT MAX(updated_at) FROM dst)"
    check("empty target misses id 2", ids(strict), [])
    db.execute("INSERT INTO dst SELECT * FROM src")
    db.execute("INSERT INTO src VALUES (1,10,10),(3,9,30),(4,5,40),(5,11,50)")
    check("strict selects only", ids(strict), [5])
    check("tuple still misses later-visible lower key", ids("(updated_at,id) > (10,2)"), [5])
    check("two-unit overlap still misses id 4", ids("updated_at >= 8"), [1,2,3,5])
    db.execute("DELETE FROM src WHERE id=2")
    apply = """INSERT INTO dst VALUES (?,?,?) ON CONFLICT(id)
               DO UPDATE SET amount=excluded.amount, updated_at=excluded.updated_at"""
    db.executemany(apply, db.execute("SELECT * FROM src"))
    check("upsert leaves deleted keys", db.execute(
        "SELECT id FROM dst EXCEPT SELECT id FROM src").fetchall(), [(2,)])
    db.execute(apply,(5,8,80))
    check("older replay overwrites newer", db.execute(
        "SELECT amount FROM dst WHERE id=5").fetchone(), (80,))
    db.execute("DELETE FROM dst")
    guarded = apply + " WHERE excluded.updated_at > dst.updated_at"
    # Control only. Assume unique monotone versions per key and complete snapshot.
    for _ in range(2):
        db.executemany(guarded, db.execute("SELECT * FROM src"))
        db.execute(guarded,(5,8,80))
    rows = lambda table: db.execute("SELECT * FROM "+table+" ORDER BY id").fetchall()
    check("replayed complete rebuild agrees", rows("dst")==rows("src"), True)
    db.execute("UPDATE dst SET amount=40-amount WHERE id IN (1,3)")
    total = lambda table: db.execute("SELECT COUNT(*),SUM(amount) FROM "+table).fetchone()
    check("equal count and sum", total("dst"), total("src"))
    check("same keys but differing rows", rows("dst")!=rows("src"), True)
    db.close()

if __name__ == "__main__":
    print(platform.system(),platform.machine(),platform.python_version(),sqlite3.sqlite_version)
    for n in range(3):
        print("Trial",n+1)
        trial()
