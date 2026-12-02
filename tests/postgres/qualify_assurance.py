"""Exercise PostgreSQL upgrade measurements, PITR, slot failover, and search."""

import json
import shlex
import subprocess
from time import monotonic

from qualify_application import PUBLISHER, TARGET, await_sql, sql


def in_cluster(cluster, script, *, input_text=None):
    result = subprocess.run(
        ["docker", "exec", "-i", "--user", "postgres", cluster, "sh", "-ec", script],
        input=input_text, capture_output=True, text=True, timeout=60,
    )
    if result.returncode:
        raise RuntimeError(f"{script}\n{result.stdout}\n{result.stderr}")
    return result.stdout.strip()


def qualify_benchmark():
    wal_configuration = "SELECT current_setting('wal_level'), current_setting('archive_mode')"
    baseline_wal_configuration = sql(PUBLISHER, wal_configuration)
    target_wal_configuration = sql(TARGET, wal_configuration)
    assert baseline_wal_configuration == target_wal_configuration, (
        baseline_wal_configuration, target_wal_configuration,
    )
    print(f"Matched WAL level and archival settings: {baseline_wal_configuration}", flush=True)

    query = (
        "SELECT count(*), sum(o.amount) FROM benchmark_orders o "
        "JOIN benchmark_customers c ON c.id = o.customer_id WHERE c.id <= 80"
    )
    load = [
        "CREATE TABLE benchmark_customers (id int PRIMARY KEY)",
        "INSERT INTO benchmark_customers SELECT generate_series(1,100)",
        "CREATE TABLE benchmark_orders (id int PRIMARY KEY, customer_id int "
        "REFERENCES benchmark_customers, amount int)",
        "INSERT INTO benchmark_orders SELECT i, i % 100 + 1, i % 27 FROM generate_series(1,10000) i",
        "ANALYZE",
    ]
    for cluster in (PUBLISHER, TARGET):
        sql(cluster, *load)
    assert sql(PUBLISHER, query) == sql(TARGET, query)

    for cluster in (PUBLISHER, TARGET, TARGET, PUBLISHER):
        version = sql(cluster, "SHOW server_version")
        io_settings = sql(cluster, "SELECT name, setting FROM pg_settings WHERE name IN "
                          "('io_method','io_workers','io_min_workers','io_max_workers') ORDER BY name")
        print(f"PostgreSQL {version}; default JIT {sql(cluster, 'SHOW jit')}; {io_settings}", flush=True)
        plan_options = "ANALYZE, BUFFERS, FORMAT json"
        if cluster == TARGET:
            plan_options += ", IO"
        plan = sql(cluster, "SET jit = off", f"EXPLAIN ({plan_options}) {query}")
        print(json.dumps(json.loads(plan)), flush=True)
        script = shlex.quote(query + ";")
        result = in_cluster(
            cluster,
            "work=$(mktemp -d); trap 'rm -rf \"$work\"' EXIT; cd \"$work\"; "
            f"printf '%s\\n' {script} > workload.sql; "
            "PGOPTIONS='-c jit=off' pgbench -n -M prepared -c 2 -j 2 -t 80 "
            "-f workload.sql -l postgres > summary; cat summary; "
            "awk '{print $3}' pgbench_log.* | sort -n > samples; "
            "test \"$(wc -l < samples)\" -eq 160; "
            "printf 'p95 microseconds: '; sed -n '152p' samples",
        )
        print(result, flush=True)
    print("Equivalent work verified. CI timings describe this fixture.", flush=True)


def qualify_restore():
    in_cluster(TARGET, "mkdir -p /tmp/pg-archives")
    sql(TARGET, "CREATE TABLE restore_markers (name text PRIMARY KEY)",
        "INSERT INTO restore_markers VALUES ('before-backup')")
    started = monotonic()
    print(in_cluster(
        TARGET, "pg_basebackup -U postgres -D /tmp/pg-assurance-backup -Ft -X stream; "
        "pg_verifybackup --format=tar /tmp/pg-assurance-backup"
    ), flush=True)
    sql(TARGET, "INSERT INTO restore_markers VALUES ('before-target')",
        "SELECT pg_create_restore_point('catalog_restore_target')",
        "INSERT INTO restore_markers VALUES ('after-target')")
    wal = sql(TARGET, "SELECT pg_walfile_name(pg_current_wal_insert_lsn())")
    sql(TARGET, "SELECT pg_switch_wal()")
    await_sql(TARGET, f"SELECT (pg_stat_file('/tmp/pg-archives/{wal}', true)).size > 0", "t")
    in_cluster(TARGET, """
        mkdir -m 700 /tmp/pg-assurance-restore
        tar -xf /tmp/pg-assurance-backup/base.tar -C /tmp/pg-assurance-restore
        tar -xf /tmp/pg-assurance-backup/pg_wal.tar -C /tmp/pg-assurance-restore/pg_wal
        cat >> /tmp/pg-assurance-restore/postgresql.auto.conf <<'CONFIG'
restore_command = 'cp /tmp/pg-archives/%f %p'
recovery_target_name = 'catalog_restore_target'
recovery_target_action = 'promote'
CONFIG
        touch /tmp/pg-assurance-restore/recovery.signal
        pg_ctl -D /tmp/pg-assurance-restore -l /tmp/pg-assurance-restore.log -o "-p 5434" -w start
    """)
    await_sql(TARGET, "SELECT pg_is_in_recovery()", "f", port=5434)
    markers = sql(TARGET, "SELECT string_agg(name, ',' ORDER BY name) FROM restore_markers", port=5434)
    assert markers == "before-backup,before-target", markers
    assert sql(TARGET, "INSERT INTO restore_markers VALUES ('recovered-write') RETURNING name",
               port=5434) == "recovered-write"
    print(f"Restore and application verification took {monotonic() - started:.2f}s; markers: {markers}", flush=True)
    in_cluster(TARGET, "pg_ctl -D /tmp/pg-assurance-restore -m fast -w stop")


def decode(port):
    return sql(TARGET, "SELECT data FROM pg_logical_slot_get_changes('assurance_consumer', NULL, NULL) "
               "WHERE data LIKE 'table public.consumer_events:%'", port=port)


def qualify_consumer_failover():
    role = "assurance_writer"
    sql(TARGET, "CREATE TABLE consumer_events(id int PRIMARY KEY)",
        f"CREATE ROLE {role} LOGIN", f"GRANT INSERT ON consumer_events TO {role}",
        "SELECT pg_create_physical_replication_slot('assurance_physical', true)",
        "SELECT pg_create_logical_replication_slot('assurance_consumer','test_decoding',false,false,true)")
    in_cluster(TARGET, """
        mkdir -m 700 /tmp/pg-assurance-standby
        pg_basebackup -d 'host=/var/run/postgresql port=5432 user=postgres dbname=postgres' \
          -D /tmp/pg-assurance-standby -R -X stream -S assurance_physical
        pg_ctl -D /tmp/pg-assurance-standby -l /tmp/pg-assurance-standby.log \
          -o "-p 5435 -c hot_standby_feedback=on -c sync_replication_slots=on" -w start
    """)
    await_sql(TARGET, "SELECT pg_is_in_recovery()", "t", port=5435)
    sql(TARGET, "ALTER SYSTEM SET synchronized_standby_slots = 'assurance_physical'",
        "SELECT pg_reload_conf()")
    sql(TARGET, "INSERT INTO consumer_events VALUES (1)", user=role)
    before = decode(5432)
    assert "id[integer]:1" in before, before
    checkpoint = sql(TARGET, "SELECT confirmed_flush_lsn FROM pg_replication_slots "
                     "WHERE slot_name = 'assurance_consumer'")
    sql(TARGET, f"ALTER ROLE {role} NOLOGIN")
    fence_lsn = sql(TARGET, "SELECT pg_current_wal_insert_lsn()")
    await_sql(TARGET, f"SELECT pg_last_wal_replay_lsn() >= '{fence_lsn}'::pg_lsn", "t", port=5435)
    await_sql(TARGET, "SELECT synced AND NOT temporary AND invalidation_reason IS NULL "
              f"AND confirmed_flush_lsn >= '{checkpoint}'::pg_lsn "
              "FROM pg_replication_slots WHERE slot_name = 'assurance_consumer'", "t", port=5435)
    assert sql(TARGET, "SELECT pg_promote(true, 10)", port=5435) == "t"
    sql(TARGET, f"ALTER ROLE {role} LOGIN", port=5435)
    sql(TARGET, "INSERT INTO consumer_events VALUES (2)", port=5435, user=role)
    assert sql(TARGET, "SELECT string_agg(id::text,',' ORDER BY id) FROM consumer_events", port=5435) == "1,2"
    after = decode(5435)
    assert "id[integer]:2" in after and "id[integer]:1" not in after, after
    assert sql(TARGET, f"SELECT rolcanlogin FROM pg_roles WHERE rolname = '{role}'") == "f"
    print("Consumer resumed from its synchronized checkpoint and received only the new event", flush=True)
    in_cluster(TARGET, "pg_ctl -D /tmp/pg-assurance-standby -m fast -w stop")


def search_sql(cluster, statement, *, role="postgres"):
    return subprocess.check_output(
        ["docker", "exec", cluster, "psql", "-XAtq", "-v", "ON_ERROR_STOP=1",
         "-U", role, "-d", "search_qualification", "-c", statement],
        text=True, timeout=15,
    ).strip()


def qualify_search():
    for cluster in (PUBLISHER, TARGET):
        sql(cluster, "CREATE DATABASE search_qualification TEMPLATE template0 "
            "LOCALE_PROVIDER icu ICU_LOCALE 'en-US' LOCALE 'C'",
            "CREATE ROLE search_probe LOGIN")
        search_sql(cluster, """
            CREATE EXTENSION pg_trgm;
            CREATE TABLE search_documents (
                id int PRIMARY KEY, tenant_id int NOT NULL, title text NOT NULL,
                lexical tsvector NOT NULL, dense_rank int NOT NULL
            );
            INSERT INTO search_documents
                SELECT id, tenant_id, title, to_tsvector('simple', title), dense_rank
                FROM (VALUES (1,1,'Éclair access policy',2), (2,1,'French language policy',1),
                             (3,2,'Éclair access policy',0)) AS source(id, tenant_id, title, dense_rank);
            CREATE INDEX search_lexical ON search_documents USING gin (lexical);
            CREATE INDEX search_trigram ON search_documents USING gin (title gin_trgm_ops);
            ALTER TABLE search_documents ENABLE ROW LEVEL SECURITY;
            CREATE POLICY tenant_one ON search_documents FOR SELECT TO search_probe USING (tenant_id = 1);
            GRANT SELECT ON search_documents TO search_probe
        """)
        if cluster == TARGET:
            search_sql(cluster, "UPDATE search_documents SET lexical = to_tsvector('simple', title); "
                       "REINDEX INDEX search_lexical; REINDEX INDEX search_trigram")
        lexical = search_sql(cluster, "SELECT id FROM search_documents "
                             "WHERE lexical @@ plainto_tsquery('simple','Éclair') ORDER BY id",
                             role="search_probe").splitlines()
        dense = search_sql(cluster, "SELECT id FROM search_documents ORDER BY dense_rank, id",
                           role="search_probe").splitlines()
        fused = list(dict.fromkeys(lexical + dense))
        assert dense == ["2", "1"], dense
        assert "3" not in lexical and "3" not in fused, (lexical, fused)
        if cluster == TARGET:
            assert lexical == ["1"] and fused == ["1", "2"], (lexical, fused)
        tokens = search_sql(cluster, "SELECT to_tsvector('simple', 'Éclair access policy')")
        print(f"{cluster}: tokens {tokens}; lexical {lexical}; fixture fusion {fused}", flush=True)


if __name__ == "__main__":
    qualify_benchmark()
    qualify_restore()
    qualify_consumer_failover()
    qualify_search()
