"""Qualify pgdiag against the disposable cluster started by its CI workflow."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep


ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    "lock_stats",
    "recovery_progress",
    "rewrite_progress",
    "autovacuum_scores",
    "subscription_errors",
)
PSQL = ["docker", "exec", os.environ["PGDIAG_POSTGRES_CONTAINER"], "psql",
        "-XAtq", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", "postgres"]


def sql(statement):
    return subprocess.check_output([*PSQL, "-c", statement], text=True, timeout=15).strip()


def await_sql(statement, expected, timeout=30):
    deadline = monotonic() + timeout
    while monotonic() < deadline:
        try:
            if sql(statement) == expected:
                return
        except subprocess.CalledProcessError:
            pass
        sleep(0.25)
    raise AssertionError(f"Did not observe {expected!r} for {statement!r}")


def pgdiag(wrapper, role, checks=(), code=0):
    command = [sys.executable, str(ROOT / "scripts" / "pgdiag"), "--psql", str(wrapper),
               "--dbname", "postgres", "--user", role, "--json"]
    for check in checks:
        command += ["--check", check]
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    payload = json.loads(result.stdout)
    assert result.returncode == code, (result.returncode, payload, result.stderr)
    return {check["name"]: check for check in payload["checks"]}


def qualify_repack(wrapper):
    sql("CREATE TABLE rewrite_fixture(id int PRIMARY KEY); INSERT INTO rewrite_fixture VALUES (1)")
    # An ACCESS SHARE lock has no assigned transaction ID and can coexist
    # with the bulk copy. It must block the final ACCESS EXCLUSIVE lock.
    reader = subprocess.Popen([*PSQL, "-c", "SET application_name = 'pgdiag_repack_reader'; "
                               "BEGIN; SELECT * FROM rewrite_fixture; SELECT pg_sleep(60); COMMIT"],
                              stdout=subprocess.DEVNULL)
    rewrite = None
    try:
        await_sql(
            "SELECT count(*) FROM pg_locks l JOIN pg_stat_activity a USING (pid) "
            "WHERE a.application_name = 'pgdiag_repack_reader' "
            "AND l.relation = 'rewrite_fixture'::regclass AND l.mode = 'AccessShareLock' AND l.granted",
            "1",
        )
        rewrite = subprocess.Popen([*PSQL, "-c", "REPACK (CONCURRENTLY) rewrite_fixture"])
        await_sql(
            "SELECT count(*) FROM pg_locks WHERE relation = 'rewrite_fixture'::regclass "
            "AND mode = 'AccessExclusiveLock' AND NOT granted",
            "1",
        )
        rows = pgdiag(wrapper, "monitor_probe", ["rewrite_progress"])["rewrite_progress"]["rows"]
        assert any(row[2:4] == ["REPACK", "catch-up"] for row in rows), rows
        print("Observed the concurrent rewrite waiting for its final exclusive lock", flush=True)
    finally:
        sql("SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
            "WHERE application_name = 'pgdiag_repack_reader'")
        reader.wait(timeout=10)
        if rewrite is not None:
            assert rewrite.wait(timeout=15) == 0
    assert sql("TABLE rewrite_fixture") == "1"


def main(major):
    # The image briefly starts a local postmaster for initialization. Wait
    # for the entrypoint to exec the final postmaster before creating data.
    subprocess.run(
        ["docker", "exec", os.environ["PGDIAG_POSTGRES_CONTAINER"], "sh", "-ec",
         'for n in $(seq 1 80); do if [ "$(cat /proc/1/comm)" = postgres ] && '
         'pg_isready -q -U postgres; then exit 0; fi; sleep 0.25; done; exit 1'],
        check=True, timeout=25,
    )
    assert int(sql("SHOW server_version_num")) // 10000 == major
    print(f"Server {sql('SHOW server_version')}", flush=True)
    subprocess.run([*PSQL[:4], "--version"], check=True, timeout=10)
    sql("CREATE ROLE restricted_probe LOGIN; CREATE ROLE monitor_probe LOGIN; "
        "GRANT pg_read_all_stats TO monitor_probe")

    with TemporaryDirectory() as temp:
        wrapper = Path(temp) / "psql"
        wrapper.write_text('#!/bin/sh\nexec docker exec "$PGDIAG_POSTGRES_CONTAINER" psql "$@"\n')
        wrapper.chmod(0o700)
        default = pgdiag(wrapper, "postgres")
        assert all(check["status"] == "ok" for check in default.values()), default
        assert "lock_stats" not in default

        expected_status = "ok" if major >= 19 else "unavailable"
        diagnostics = pgdiag(
            wrapper, "monitor_probe", CHECKS, code=0 if major >= 19 else 1,
        )
        assert len(diagnostics) == len(CHECKS), diagnostics
        assert all(check["status"] == expected_status for check in diagnostics.values()), diagnostics
        if major < 19:
            return

        assert diagnostics["lock_stats"]["rows"], diagnostics
        assert diagnostics["recovery_progress"]["rows"][0][:2] == ["f", "t"], diagnostics
        restricted = pgdiag(wrapper, "restricted_probe", ["recovery_progress"])
        assert restricted["recovery_progress"]["rows"] == [["f", "f", "", "", "", ""]], restricted
        sql("REVOKE SELECT ON pg_catalog.pg_stat_lock FROM PUBLIC")
        denied = pgdiag(wrapper, "restricted_probe", ["lock_stats"], code=1)
        assert denied["lock_stats"]["status"] == "error", denied
        assert "permission denied" in denied["lock_stats"]["error"], denied
        sql("GRANT SELECT ON pg_catalog.pg_stat_lock TO PUBLIC")

        assert sql("SHOW effective_wal_level") == "replica"
        sql("SELECT pg_create_logical_replication_slot('pgdiag_probe', 'pgoutput')")
        assert sql("SHOW effective_wal_level") == "logical"
        sql("SELECT pg_drop_replication_slot('pgdiag_probe')")
        await_sql("SHOW effective_wal_level", "replica")
        qualify_repack(wrapper)


if __name__ == "__main__":
    main(int(sys.argv[1]))
