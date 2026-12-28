"""Pinned local Delta CDF qualification. Pass a new directory on tank01."""

import argparse
import json
import os
from pathlib import Path
from secrets import token_hex
import subprocess
import sys
from tempfile import NamedTemporaryFile

import pyarrow as pa
from deltalake import CommitProperties, DeltaTable, Transaction, write_deltalake


APP_ID = "streamhouse-payment-replay"
SOURCE_POSITION = 7
FIXTURE_MARKER = ".streamhouse-delta-fixture"
FIXTURE_TOKEN = "STREAMHOUSE_DELTA_FIXTURE_TOKEN"


def check_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")


def rows(ids, amounts):
    return pa.table({"id": ids, "amount": amounts})


def write_receipt(root):
    receipt = root / "source-progress"
    if receipt.is_symlink():
        raise SystemExit("The fixture's progress receipt must not be a symlink.")
    file = NamedTemporaryFile(mode="w", dir=root, prefix=".progress-", delete=False)
    temporary = Path(file.name)
    try:
        with file:
            file.write(f"{SOURCE_POSITION}\n")
        temporary.replace(receipt)
    finally:
        temporary.unlink(missing_ok=True)


def replay_writer(root, crash):
    marker = root / FIXTURE_MARKER
    table_path = root / "payments"
    token = os.environ.get(FIXTURE_TOKEN)
    if (
        not token
        or root.is_symlink()
        or marker.is_symlink()
        or not marker.is_file()
        or marker.read_text() != token
        or table_path.is_symlink()
    ):
        raise SystemExit("The worker must be started inside a fixture created by this run.")
    table = DeltaTable(str(table_path))
    version = table.transaction_version(APP_ID)
    if version is None or version < SOURCE_POSITION:
        write_deltalake(
            table,
            rows(["P44"], [120]),
            mode="append",
            commit_properties=CommitProperties(
                app_transactions=[Transaction(APP_ID, SOURCE_POSITION)]
            ),
        )
    if crash:
        os._exit(77)  # Committed table change, no external progress receipt.
    write_receipt(root)


def check_duckdb(extension_dir, reader, table_path, expected_snapshot, expected_feed):
    import duckdb

    with duckdb.connect(config={
        "extension_directory": str(extension_dir),
        "allow_community_extensions": "false",
        "threads": "1",
    }) as connection:
        connection.load_extension(str(extension_dir / "httpfs.duckdb_extension"))
        connection.load_extension(str(extension_dir / "delta.duckdb_extension"))
        snapshot = connection.execute(
            "SELECT id, amount FROM delta_scan(?) ORDER BY id", [table_path]
        ).fetchall()
        # For CDF, DuckDB executes SQL over the Arrow stream emitted by delta-rs.
        with pa.RecordBatchReader.from_stream(reader.load_cdf(0)) as feed:
            connection.register("payment_changes", feed)
            mutations = connection.execute(
                "SELECT _commit_version, _change_type, id, amount "
                "FROM payment_changes ORDER BY 1, 2, 3, 4"
            ).fetchall()
        extension_version = connection.execute(
            "SELECT extension_version FROM duckdb_extensions() WHERE extension_name = 'delta'"
        ).fetchone()[0]

    check_equal(snapshot, expected_snapshot)
    check_equal(mutations, expected_feed)
    return {"duckdb": duckdb.__version__, "delta_extension": extension_version}


def run(root, extension_dir):
    root.mkdir()
    token = token_hex()
    (root / FIXTURE_MARKER).write_text(token)
    worker_env = {**os.environ, FIXTURE_TOKEN: token}
    table_path = str(root / "payments")
    write_deltalake(
        table_path,
        rows(["P41"], [80]),
        configuration={"delta.enableChangeDataFeed": "true"},
    )
    write_deltalake(table_path, rows(["P42"], [25]), mode="append")
    write_deltalake(table_path, rows(["P43"], [15]), mode="append")
    table = DeltaTable(table_path)
    table.update(updates={"amount": "85"}, predicate="id = 'P41'")
    table.delete("id = 'P42'")
    before_compaction = table.version()
    metrics = table.optimize.compact(target_size=1024 * 1024, max_concurrent_tasks=1)
    compacted = DeltaTable(table_path).version()
    check_equal(compacted, before_compaction + 1)
    if metrics["numFilesRemoved"] < 2:
        raise AssertionError("Compaction did not replace at least two small files.")

    worker = [sys.executable, "-B", __file__]
    crash = subprocess.run(
        [*worker, "--step", "crash", "--", str(root)], check=False, env=worker_env
    )
    check_equal(crash.returncode, 77)
    check_equal((root / "source-progress").exists(), False)
    committed = DeltaTable(table_path)
    check_equal(committed.version(), compacted + 1)
    check_equal(committed.transaction_version(APP_ID), SOURCE_POSITION)

    subprocess.run([*worker, "--step", "retry", "--", str(root)], check=True, env=worker_env)
    check_equal((root / "source-progress").read_text().strip(), str(SOURCE_POSITION))
    reader = DeltaTable(table_path)
    check_equal(reader.version(), committed.version())
    current = sorted((row["id"], row["amount"]) for row in reader.to_pyarrow_table().to_pylist())
    check_equal(current, [("P41", 85), ("P43", 15), ("P44", 120)])

    cdf = pa.RecordBatchReader.from_stream(reader.load_cdf(0)).read_all().to_pylist()
    mutations = sorted(
        (row["_commit_version"], row["_change_type"], row["id"], row["amount"])
        for row in cdf
    )
    check_equal(mutations, [
        (0, "insert", "P41", 80),
        (1, "insert", "P42", 25),
        (2, "insert", "P43", 15),
        (3, "update_postimage", "P41", 85),
        (3, "update_preimage", "P41", 80),
        (4, "delete", "P42", 25),
        (6, "insert", "P44", 120),
    ])
    # The same real feed consumed as insert-only leaves stale and deleted rows.
    insert_only = sorted((key, amount) for _, op, key, amount in mutations if op == "insert")
    check_equal(insert_only, [("P41", 80), ("P42", 25), ("P43", 15), ("P44", 120)])
    independent_read = (
        check_duckdb(extension_dir, reader, table_path, current, mutations)
        if extension_dir else None
    )
    print(json.dumps({
        "independent_snapshot_reader": independent_read,
        "compaction_version": compacted,
        "files_compacted": metrics["numFilesRemoved"],
        "after_retry_version": reader.version(),
        "current_rows": current,
        "row_level_feed": mutations,
        "insert_only_rows": insert_only,
        "crash_exit": crash.returncode,
        "source_position_after_retry": SOURCE_POSITION,
    }, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--duckdb-extension-dir", type=Path)
    parser.add_argument("--step", choices=("crash", "retry"))
    args = parser.parse_args()
    if args.step:
        replay_writer(args.root, crash=args.step == "crash")
    else:
        run(args.root.absolute(), args.duckdb_extension_dir)
