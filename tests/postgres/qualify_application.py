"""Check application and cutover examples against isolated 18 and 19 clusters."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
import subprocess
from time import monotonic, sleep


PUBLISHER = os.environ["POSTGRES_18_CONTAINER"]
TARGET = os.environ["POSTGRES_19_CONTAINER"]


def psql(container, *statements, port=5432, user="postgres", stdin=False):
    command = ["docker", "exec"]
    if stdin:
        command.append("-i")
    command += [container, "psql", "-XAtq", "-v", "ON_ERROR_STOP=1",
                "-p", str(port), "-U", user, "-d", "postgres"]
    for statement in statements:
        command += ["-c", statement]
    return command


def run_sql(container, *statements, port=5432, user="postgres", input_text=None, check=True):
    return subprocess.run(
        psql(container, *statements, port=port, user=user, stdin=input_text is not None),
        input=input_text, capture_output=True, text=True, check=check, timeout=20,
    )


def sql(container, *statements, **options):
    return run_sql(container, *statements, **options).stdout.strip()


def await_sql(container, statement, expected, port=5432):
    deadline = monotonic() + 40
    last = ""
    while monotonic() < deadline:
        result = run_sql(container, statement, port=port, check=False)
        last = result.stdout.strip() if result.returncode == 0 else result.stderr
        if last == expected:
            return
        sleep(0.25)
    raise AssertionError(f"Expected {expected!r}, last {last!r}: {statement}")


def await_postmaster(container, major):
    # The image starts a temporary postmaster before replacing PID 1 with
    # the persistent server. Do not create fixtures against the temporary one.
    subprocess.run(
        ["docker", "exec", container, "sh", "-ec",
         'for n in $(seq 1 120); do if [ "$(cat /proc/1/comm)" = postgres ] && '
         'pg_isready -q -U postgres; then exit 0; fi; sleep 0.25; done; exit 1'],
        check=True, timeout=35,
    )
    await_sql(container, "SELECT current_setting('server_version_num')::int / 10000", str(major))
    print(f"{container}: PostgreSQL {sql(container, 'SHOW server_version')}", flush=True)


def qualify_get_or_create():
    sql(TARGET, """
        CREATE TABLE request_keys (
            id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            tenant_id int NOT NULL,
            request_key text NOT NULL,
            request_hash text NOT NULL,
            UNIQUE (tenant_id, request_key)
        )
    """)
    statement = """
        INSERT INTO request_keys (tenant_id, request_key, request_hash)
        VALUES (10, 'fixture', 'original')
        ON CONFLICT (tenant_id, request_key) DO SELECT
        RETURNING id, request_hash
    """
    with ThreadPoolExecutor(max_workers=8) as workers:
        outcomes = list(workers.map(lambda _: sql(TARGET, statement), range(8)))
    assert len(set(outcomes)) == 1, outcomes
    assert outcomes[0].endswith("|original"), outcomes
    conflict = sql(TARGET, statement.replace("'original'", "'different'"))
    assert conflict == outcomes[0], conflict
    assert sql(TARGET, "SELECT count(*) FROM request_keys") == "1"
    print("Concurrent duplicates returned the same original row", flush=True)


def qualify_standby_reads():
    sql(TARGET, "CREATE TABLE replicated_reads (id int PRIMARY KEY)")
    subprocess.run(
        ["docker", "exec", "--user", "postgres", TARGET, "sh", "-ec",
         'mkdir -m 700 /tmp/pg-standby; '
         'pg_basebackup -h /var/run/postgresql -U postgres -D /tmp/pg-standby -R -X stream; '
         'pg_ctl -D /tmp/pg-standby -l /tmp/pg-standby.log -o "-p 5433" -w start'],
        check=True, timeout=55,
    )
    await_sql(TARGET, "SELECT pg_is_in_recovery()", "t", port=5433)
    sql(TARGET, "SELECT pg_wal_replay_pause()", port=5433)
    await_sql(TARGET, "SELECT pg_get_wal_replay_pause_state()", "paused", port=5433)
    lsn = sql(TARGET, "INSERT INTO replicated_reads VALUES (1)", "SELECT pg_current_wal_insert_lsn()")
    short_wait = f"WAIT FOR LSN '{lsn}' WITH (MODE 'standby_replay', TIMEOUT '100ms', NO_THROW)"
    assert sql(TARGET, short_wait, port=5433) == "timeout"
    sql(TARGET, "SELECT pg_wal_replay_resume()", port=5433)
    catchup = f"WAIT FOR LSN '{lsn}' WITH (MODE 'standby_replay', TIMEOUT '10s', NO_THROW)"
    visible = sql(TARGET, catchup, "TABLE replicated_reads", port=5433)
    assert visible.splitlines() == ["success", "1"], visible

    impossible = "WAIT FOR LSN 'FFFFFFFF/FFFFFFFF' WITH (TIMEOUT '20s', NO_THROW)"
    with subprocess.Popen(psql(TARGET, impossible, port=5433),
                          stdout=subprocess.PIPE, text=True) as waiting:
        await_sql(TARGET, "SELECT count(*) FROM pg_stat_activity "
                  "WHERE query LIKE 'WAIT FOR LSN%' AND state = 'active'", "1", port=5433)
        assert sql(TARGET, "SELECT pg_promote(true, 10)", port=5433) == "t"
        status, _ = waiting.communicate(timeout=10)
        assert waiting.returncode == 0 and status.strip() == "not in recovery", status
    subprocess.run(
        ["docker", "exec", "--user", "postgres", TARGET,
         "pg_ctl", "-D", "/tmp/pg-standby", "-m", "fast", "-w", "stop"],
        check=True, timeout=20,
    )
    print("Verified standby replay timeout, fresh visibility, and promotion during the wait", flush=True)


def qualify_mixed_major_cutover():
    schema = "CREATE TABLE order_cutover (id int GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY, item text)"
    sql(PUBLISHER, schema, "CREATE ROLE fixture_writer LOGIN",
        "GRANT INSERT ON order_cutover TO fixture_writer",
        "INSERT INTO order_cutover (item) VALUES ('first'), ('second'), ('third')",
        "CREATE PUBLICATION cutover_fixture FOR TABLE order_cutover")
    sql(TARGET, schema)
    sql(TARGET, "CREATE SUBSCRIPTION cutover_fixture "
        f"CONNECTION 'host={PUBLISHER} dbname=postgres user=postgres' PUBLICATION cutover_fixture")
    await_sql(TARGET, "SELECT srsubstate FROM pg_subscription_rel", "r")
    assert sql(TARGET, "SELECT string_agg(item, ',' ORDER BY id) FROM order_cutover") == "first,second,third"
    stale = run_sql(TARGET, "INSERT INTO order_cutover (item) VALUES ('stale')", check=False)
    assert stale.returncode != 0 and "duplicate key" in stale.stderr, stale.stderr

    sql(PUBLISHER, "REVOKE INSERT ON order_cutover FROM fixture_writer")
    fenced = run_sql(PUBLISHER, "INSERT INTO order_cutover (item) VALUES ('late')",
                     user="fixture_writer", check=False)
    assert fenced.returncode != 0 and "permission denied" in fenced.stderr, fenced.stderr
    # The fixture administrator emits a final replicated marker after fencing
    # the application writer. Verify applied row visibility on the subscriber.
    sql(PUBLISHER, "UPDATE order_cutover SET item = 'final source marker' WHERE id = 3")
    await_sql(TARGET, "SELECT item FROM order_cutover WHERE id = 3", "final source marker")
    last, called = sql(PUBLISHER, "SELECT last_value, is_called FROM order_cutover_id_seq").split("|")
    assert (last, called) == ("3", "t"), (last, called)
    sql(TARGET, f"SELECT setval('order_cutover_id_seq', {int(last)}, true)")
    sql(TARGET, "ALTER SUBSCRIPTION cutover_fixture DISABLE")
    assert sql(TARGET, "INSERT INTO order_cutover (item) VALUES ('target write') RETURNING id") == "4"
    print("Verified row parity, rejected stale allocation, fenced the source, and verified the first target allocation",
          flush=True)


def qualify_data_shapes():
    readings = sql(TARGET, """
        WITH events(id, event_at, reading) AS (
            VALUES (1, 1, NULL::int), (2, 1, 20), (3, 2, NULL::int), (4, 3, 40)
        )
        SELECT id, last_value(reading) IGNORE NULLS OVER (
            ORDER BY event_at, id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) FROM events ORDER BY id
    """)
    assert readings.splitlines() == ["1|", "2|20", "3|20", "4|40"], readings
    assert sql(TARGET, "SELECT JSON_ARRAY(SELECT x FROM (VALUES (1)) AS f(x) WHERE false)") == "[]"

    sql(TARGET, "CREATE TABLE copy_input (id int, amount int)",
        "CREATE TABLE copy_export (id int, amount int) PARTITION BY RANGE (id)",
        "CREATE TABLE copy_export_first PARTITION OF copy_export FOR VALUES FROM (0) TO (2)",
        "CREATE TABLE copy_export_second PARTITION OF copy_export FOR VALUES FROM (2) TO (4)")
    loaded = run_sql(TARGET, "COPY copy_input FROM STDIN "
                     "WITH (FORMAT csv, ON_ERROR set_null, LOG_VERBOSITY verbose)",
                     input_text="1,42\n2,\n3,bad\n")
    notices = [line for line in loaded.stderr.splitlines() if "line " in line and "amount" in line]
    assert len(notices) == 1 and "line 3" in notices[0], loaded.stderr
    sql(TARGET, "INSERT INTO copy_export SELECT * FROM copy_input")
    output = sql(TARGET, "COPY copy_export TO STDOUT WITH (FORMAT json, FORCE_ARRAY true)")
    assert sorted(json.loads(output), key=lambda item: item["id"]) == [
        {"id": 1, "amount": 42}, {"id": 2, "amount": None}, {"id": 3, "amount": None},
    ], output
    print("Verified sparse frames, empty JSON, partition export, and COPY conversion evidence", flush=True)


if __name__ == "__main__":
    await_postmaster(PUBLISHER, 18)
    await_postmaster(TARGET, 19)
    qualify_get_or_create()
    qualify_standby_reads()
    qualify_mixed_major_cutover()
    qualify_data_shapes()
