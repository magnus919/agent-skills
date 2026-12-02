# PostgreSQL 19 catalog qualification

The PostgreSQL 19 enrichment adds operational and application guidance to
existing catalog skills. The pinned upstream reference is the [PostgreSQL 19
release note](https://www.postgresql.org/docs/19/release-19.html). The
[PostgreSQL source index](../postgres/references/00-source-index.md) records
command and catalog provenance.

| Catalog owner | Guidance and evaluation | Runtime evidence |
|---|---|---|
| `postgres` | [Operational references](../postgres/SKILL.md#reference-routing), [agent cases](../postgres/evals/evals.json) | [Diagnostics and operations fixture](../postgres/tests/qualify_pgdiag.py) runs default and opt-in checks against PostgreSQL 18 and 19, and checks effective WAL transitions and concurrent REPACK lock behavior on 19. |
| `backend-engineering` | [Replica reads and get-or-create](../backend-engineering/references/database-testing.md#wait-for-a-committed-write-on-postgresql), [agent cases](../backend-engineering/evals/evals.json) | [Application fixture](../tests/postgres/qualify_application.py) checks concurrent duplicate requests, replay timeout, committed visibility, and promotion during a standby wait. Pool replacement and external side effects are application-level tests described in the reference. |
| `migration-engineering` | [Allocator cutover](../migration-engineering/references/compatibility-patterns.md#postgresql-1819-logical-cutover-rehearsal), [agent cases](../migration-engineering/evals/evals.json) | The mixed-major application fixture exercises row parity, a stale target allocator, the source write fence, and the first target allocation. Production reconciliation and recovery are defined per application. |
| `data-engineering` | [Sparse events](../data-engineering/references/sql-analytical-patterns.md#postgresql-19-onward-fill-over-sparse-events), [COPY validation](../data-engineering/references/etl-pipeline-design.md#postgresql-19-copy-and-conversion-evidence), [agent cases](../data-engineering/evals/evals.json) | The data-shape fixture checks sparse window frames, empty JSON, conversion notices, and partitioned JSON export. |

The [qualification workflow](../.github/workflows/postgres-qualification.yml)
records live results against the checked-out revision. Eval manifests record
intended agent behavior. Production workloads, recovery objectives, and
managed-service capabilities require evidence from their respective deployments.
