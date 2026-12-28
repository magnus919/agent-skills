"""Run three local counterexamples with Python 3 and SQLite 3.24.0 or newer."""

import sqlite3
from contextlib import closing


def check_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")


def versioned_deletion():
    """Compare physical removal of state with a retained version fence."""
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE naive (id TEXT PRIMARY KEY, status TEXT)")
        db.execute(
            "CREATE TABLE fenced (id TEXT PRIMARY KEY, version INT, status TEXT)"
        )
        # Creation, deletion, then a delayed copy of the original creation.
        for version, status in [(1, "active"), (2, None), (1, "active")]:
            if status is None:
                db.execute("DELETE FROM naive WHERE id = ?", ("card-1",))
            else:
                db.execute(
                    "INSERT OR REPLACE INTO naive VALUES (?, ?)", ("card-1", status)
                )
            db.execute(
                """
                INSERT INTO fenced VALUES (?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET version = excluded.version,
                    status = excluded.status
                WHERE excluded.version > fenced.version
                """,
                ("card-1", version, status),
            )
        check_equal(db.execute("SELECT status FROM naive").fetchall(), [("active",)])
        check_equal(db.execute("SELECT version, status FROM fenced").fetchall(), [(2, None)])
        print("Delete replay: naive row revived, versioned deletion retained.")


def sink_commit_before_progress():
    """Persist an effect, simulate lost acknowledgement, then retry."""
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE naive (operation TEXT)")
        db.execute("CREATE TABLE deduped (operation TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE progress (next_offset INT)")
        db.execute("INSERT INTO progress VALUES (7)")
        db.commit()

        # The first effect commits. The worker loses its acknowledgement and
        # leaves the externally tracked source position unchanged.
        for attempt in range(2):
            check_equal(db.execute("SELECT next_offset FROM progress").fetchone(), (7,))
            with db:
                db.execute("INSERT INTO naive VALUES (?)", ("case-1:submit",))
                db.execute(
                    "INSERT INTO deduped VALUES (?) ON CONFLICT(operation) DO NOTHING",
                    ("case-1:submit",),
                )
            if attempt == 1:
                with db:
                    db.execute("UPDATE progress SET next_offset = 8")

        check_equal(db.execute("SELECT COUNT(*) FROM naive").fetchone(), (2,))
        check_equal(db.execute("SELECT COUNT(*) FROM deduped").fetchone(), (1,))
        check_equal(db.execute("SELECT next_offset FROM progress").fetchone(), (8,))
        print("Lost acknowledgement: two naive effects, one deduplicated effect.")


def composite_freshness():
    """Compare publish-clock age with the input progress that publication covers."""
    decision_time = 100
    budget = 5
    published_at = 99
    # Values stand for verified source progress, not the latest event timestamp.
    inputs = {"payments": 98, "card_status": 80}

    publication_fresh = decision_time - published_at <= budget
    stale_inputs = [
        source for source, observed_through in inputs.items()
        if decision_time - observed_through > budget
    ]
    check_equal(publication_fresh, True)
    check_equal(stale_inputs, ["card_status"])
    print("Composite freshness: fresh publication, stale card-status dependency.")


if __name__ == "__main__":
    if sqlite3.sqlite_version_info < (3, 24, 0):
        raise SystemExit(
            f"SQLite 3.24.0 or newer is required, found {sqlite3.sqlite_version}."
        )
    versioned_deletion()
    sink_commit_before_progress()
    composite_freshness()
