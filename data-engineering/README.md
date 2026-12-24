# Data Engineering

Data engineering methodology — database operations (vector, relational, graph, time-series), ETL/ELT pipeline design (dbt patterns, incremental loading), SQL analytical patterns, data quality monitoring, schema migration, and storage infrastructure management. Grounded in operational patterns for production data systems.

## Why Install This Skill

Your agent gets operational patterns for production data systems — real SQL, dbt models, backup commands, and migration strategies instead of textbook theory.

Choose between snapshot replacement, incremental loading and change data capture. Check what happens when updates arrive late, deletes disappear from a feed or a retry overlaps live writes.

Plan Valkey/Redis pipelines and vector indexes with version-aware compatibility, retention and source-to-sink reconciliation.

## What You Get

| Directory | Purpose |
|-----------|---------|
| `references/in-memory-pipelines-and-indexes.md` | Plan Valkey/Redis pipelines and vector indexes with version-aware compatibility, retention and source-to-sink reconciliation. |
| `scripts/` | Offline batch inventory and line-by-line reconciliation checks |
| `templates/` | Source and destination contracts, batch manifest, replay plan and run receipt |
| `SKILL.md` | Core methodology, trigger conditions, reference index |
| `references/` | Database operations, analytical SQL, pipelines, quality, migrations, recovery, and AI transformation boundaries |
| `templates/ai-stage-contract.md` | Pilot, version, retry, budget and publication evidence for an AI stage |

For AI-assisted data work, the [boundary workflow](references/ai-transformation-boundaries.md) helps keep uncertain
proposals out of trusted datasets. Use the [companion record](templates/ai-stage-contract.md) to retain
validation and review evidence.

## Triggers

Designing ETL/ELT pipelines, writing analytical SQL, operating vector/graph/time-series databases, planning migrations, setting up data quality monitoring, or defining validated model-assisted transformation boundaries.

## Requirements

Optional checks use Python 3.10+ with the standard library. References cover PostgreSQL, DuckDB, ClickHouse, BigQuery, Snowflake, Neo4j, InfluxDB, TimescaleDB, and dbt.

## Quick Start

Try the [settlement recovery exercise](references/settlement-recovery.md). With independent expected and observed files, run these commands from the skill directory.

```sh
python3 scripts/check_manifest.py expected.json observed.json
python3 scripts/reconcile_batch.py expected.jsonl observed.jsonl
```

Both print JSON with a match, discrepancy or invalid status. For an AI-assisted transformation, fill in `templates/ai-stage-contract.md` with its input keys, validation rules, retry policy and publication conditions before running a pilot.
