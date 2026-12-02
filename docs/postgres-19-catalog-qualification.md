# PostgreSQL 19 catalog qualification

The PostgreSQL 19 enrichment adds operational and application guidance to
existing catalog skills. The pinned upstream reference is the [PostgreSQL 19
release note](https://www.postgresql.org/docs/19/release-19.html). The
[PostgreSQL source index](../postgres/references/00-source-index.md) records
command and catalog provenance.

| Catalog owner | Guidance | Runtime evidence |
|---|---|---|
| `postgres` | [Operational references](../postgres/SKILL.md#reference-routing) | [Diagnostics and operations fixture](../postgres/tests/qualify_pgdiag.py) runs default and opt-in checks against PostgreSQL 18 and 19, and checks effective WAL transitions and concurrent REPACK lock behavior on 19. |
| `backend-engineering` | [Replica reads and get-or-create](../backend-engineering/references/database-testing.md#wait-for-a-committed-write-on-postgresql) | [Application fixture](../tests/postgres/qualify_application.py) checks concurrent duplicate requests, replay timeout, committed visibility, and promotion during a standby wait. Pool replacement and external side effects are application-level tests described in the reference. |
| `migration-engineering` | [Allocator cutover](../migration-engineering/references/compatibility-patterns.md#postgresql-1819-logical-cutover-rehearsal) | The mixed-major application fixture exercises row parity, a stale target allocator, the source write fence, and the first target allocation. Production reconciliation and recovery are defined per application. |
| `data-engineering` | [Sparse events](../data-engineering/references/sql-analytical-patterns.md#postgresql-19-onward-fill-over-sparse-events), [COPY validation](../data-engineering/references/etl-pipeline-design.md#postgresql-19-copy-and-conversion-evidence) | The data-shape fixture checks sparse window frames, empty JSON, conversion notices, and partitioned JSON export. |
| `performance-optimization` | [Controlled upgrade comparison](../performance-optimization/references/measurement-and-benchmarks.md#worked-comparison-for-a-postgresql-1819-upgrade) | The [assurance fixture](../tests/postgres/qualify_assurance.py) compares application result digests and records plan, I/O, throughput, and latency samples. Its measured values apply to the CI fixture. |
| `site-reliability-engineering` | [Rewrite and freshness incident](../site-reliability-engineering/references/monitoring-alerting.md#postgresql-19-maintenance-and-replica-freshness-incident) | The live diagnostics fixture observes a blocked final swap. Application SLO decisions use the worked scenario and deployment telemetry. |
| `resilience-and-recovery` | [Recovery and consumer exercise](../resilience-and-recovery/references/data-integrity-verification.md#postgresql-recovery-and-consumer-exercise) | The assurance fixture verifies tar backup and point-in-time recovery, a post-restore write, and synchronization and continuation of a logical consumer across failover. |
| `rag-design` | [Locale and authorization regression](../rag-design/references/retrieval-architectures.md#postgresql-19-locale-regression-for-lexical-and-hybrid-retrieval) | The assurance fixture records lexical results with ICU and checks tenant filtering in the lexical and simulated dense branches. Actual embeddings and ranking quality remain deployment tests. |
| `platform-engineering` | [Deployment qualification](../platform-engineering/references/release-engineering.md#postgresql-major-version-deployment-qualification) | The [deployment fixture](../tests/postgres/qualify_deployment.sh) covers direct libpq and the self-hosted engine. Any specific proxy, client, platform image or extension set needs its own matrix evidence. |
| `secure-software-engineering` | [Authentication and backup evidence](../secure-software-engineering/references/authentication-authorization.md#postgresql-19-authentication-and-backup-evidence) | The deployment fixture checks RADIUS parsing, MD5-to-SCRAM transition, SNI identity checks, and backup/restore coverage for RLS and large objects. |
| `supabase` | [Deployment-specific capability checks](../supabase/references/administration-and-recovery.md#qualify-postgresql-19-capabilities-per-deployment) | Uses official platform and self-hosted guidance. PostgreSQL 19 capabilities and service integration remain unverified on any specific Supabase project. |

## Evaluation cases

Use the IDs below to trace the added agent behavior cases to the corresponding
skill. The paired-eval smoke checks case dispatch and evidence reporting.
Model behavior requires a separate model-backed evaluation.

| Eval manifest | Added case IDs |
|---|---|
| [`postgres`](../postgres/evals/evals.json) | `postgres-19-concurrent-repack-lock-budget`, `postgres-19-physical-replay-timeline-switch`, `postgres-19-logical-sequence-mixed-major`, `postgres-19-upgrade-compatibility-preflight` |
| [`backend-engineering`](../backend-engineering/evals/evals.json) | `postgres-19-read-after-write-failover`, `postgres-19-concurrent-idempotency-key` |
| [`migration-engineering`](../migration-engineering/evals/evals.json) | `postgres-18-to-19-allocator-cutover` |
| [`data-engineering`](../data-engineering/evals/evals.json) | `postgres-19-sparse-event-frame`, `postgres-19-copy-conversion-audit` |
| [`performance-optimization`](../performance-optimization/evals/evals.json) | `postgres-18-to-19-comparable-benchmark` |
| [`site-reliability-engineering`](../site-reliability-engineering/evals/evals.json) | `postgres-19-rewrite-lock-and-freshness-incident` |
| [`resilience-and-recovery`](../resilience-and-recovery/evals/evals.json) | `postgres-19-restore-and-consumer-evidence` |
| [`rag-design`](../rag-design/evals/evals.json) | `postgres-19-authorization-aware-locale-regression` |
| [`platform-engineering`](../platform-engineering/evals/evals.json) | `postgres-19-deployment-capability-matrix` |
| [`secure-software-engineering`](../secure-software-engineering/evals/evals.json) | `postgres-19-auth-sni-and-backup-identity` |
| [`supabase`](../supabase/evals/evals.json) | `postgres-19-supabase-provider-capabilities` |

## CI evidence

Use the [qualification workflow](../.github/workflows/postgres-qualification.yml)
run for the revision under review. Its PostgreSQL 18 and 19 diagnostics jobs
cover the live operational probes. The application, cutover, and recovery job
records the cross-version application and assurance results. The deployment
job records authentication, SNI, and restricted backup and restore results.

The fixture startup logs record server versions. Compare the observed
results and the run revision before carrying evidence forward. Production
workload, recovery objectives, and managed-service capabilities require
evidence from their respective deployments.
