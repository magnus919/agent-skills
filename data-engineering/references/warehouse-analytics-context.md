# Warehouse context for analytics agents

Treat an analytics agent as another consumer of the data products used by people. Start with the decision it must support and the caller's current access. Supply a small, searchable map of the approved sources and execution paths.

## Choose the least flexible interface that answers the question

| Question | Execution path | What to verify |
| --- | --- | --- |
| What was approved enterprise conversion last quarter by region? | Use the governed metric interface if it supports that metric, dimension, window, and identity. | Resolve the metric version and confirm the requested breakdown is supported. |
| Run a recurring eligibility or reconciliation analysis whose shape the metric interface cannot express. | Use an independently reviewed parameterized query or curated view. | Verify the selected template, typed arguments, supported scope, and expected result. Route out-of-scope cases explicitly. |
| Which shift in the mix of mature opportunities might account for the observed decline? | Use bounded, read-only SQL over curated models. | Check current schema, data grain, join cardinality, time semantics, access, and query budget before executing. Preserve executed SQL and result provenance. |
| What is the current status of the opportunity that changed five minutes ago? | Use a targeted live source lookup when the warehouse watermark cannot meet the requirement. | Verify source identity and observed timestamp. Present the record lookup at its own freshness and scope. |
| Update the opportunity. | Use the source system's authorized action interface. | Apply tool-level authorization and verify the effect separately from the analysis. |

These interfaces can coexist. A tool protocol can expose any of them. A warehouse description can guide generated SQL, while a metric interface or reviewed query can constrain how it actually executes. Verify which path was used. See [harness tool discovery](../../harness-engineering/references/tool-discovery-and-bulk-results.md) and the [data product contract](../../data-architect/references/data-mesh-readiness-and-operating-model.md).

## Publish enough to discover and validate the route

1. Start with a small directory exposing owners, domains, and links to the relevant definitions and curated relations. `AGENTS.ROOT` is one implementation. The published specification keys free-form entries by provider and key. Keep the root small and load details on demand.
2. Publish business definitions from the reviewed source of record. Include metric ID and version, grain, keys, authorized dimensions, known synonyms, time basis, calendar, numerator, denominator, exclusions, supported joins, and deprecation pointers. A transformation dependency is lineage. It does not establish an analytically valid join or its cardinality.
3. Bind publication to the deployed model release. Test that references resolve, declared join cardinalities hold on challenge data, governed answers agree with an independent calculation, and withdrawn entries stop appearing. Record the definition revision and separate model, data, and index freshness. Restore the last consistent release or mark an affected route unavailable if publication is partial. Surface conflicting authoritative definitions for the owner to reconcile.
4. Enforce caller access, query limits, and write authority at execution. Apply policy to discoverable metadata and cached material too. Consider a published recipe or instruction guidance from its named publisher. It cannot expand access or bypass policy.

## Worked example and fixture

The [synthetic SQLite fixture](../fixtures/warehouse-analytics.sql) uses one row per opportunity, keyed by `id`. Measure `enterprise-conversion-30d` v1 as the fraction of enterprise opportunities opened in each UTC calendar quarter that won within 30 calendar days of opening. Include only opportunities whose 30-day window has matured by the 2026-10-15 observation cutoff. The two half-open cohort intervals begin on 2026-04-01 and 2026-07-01 and end on 2026-07-01 and 2026-10-01, respectively. Late wins and the immature September 30 opportunity exercise the time boundary. Commercial records exercise the segment boundary. Expected counts are 12/40 and 8/40.

The fixture approximates the provider directory with `context_root`. Its sales entry points to `context_model`. A cached query names `opportunity_legacy` at r1. Validate that name against the live catalog, then follow the declared replacement to `opportunity` at r2 and validate it against the deployed release before running. If the replacement is also missing or its release disagrees, hold the warehouse query and report the context publication issue. A targeted current-record lookup can still be available independently.

The fixture illustrates the same definition behind all appropriate execution paths. An actual governed interface, query service, or warehouse deployment must enforce caller access and publish its own execution evidence. See [measurement and report guidance](../../product-analytics-and-measurement/references/generated-analyses.md).

Sources: [Fraser's warehouse map example](https://youtu.be/sMkeP2FQWbc?t=638), [Agents Schema](https://github.com/dbt-labs/agents_schema/blob/main/SPEC.md), [dbt join logic](https://docs.getdbt.com/docs/build/join-logic), and [BigQuery verified queries](https://docs.cloud.google.com/bigquery/docs/create-data-agents). These describe distinct designs and supported mechanisms. They provide no cross-platform performance ranking.

## Changing sources when the old query still works

Start with [a decision per consumer](../../data-architect/templates/source-choice.md). For a frozen report retain both its business cutoff and the publication revision used at execution. For a live lookup check the current record service separately.

1. Resolve the approved revision for the purpose and effective instant. Require one active binding under half-open intervals. Follow only reviewed replacements. Track visited IDs and stop on a cycle, missing edge target, multiple candidates or a terminal asset absent from the deployed release. Check metadata visibility before discovery and authorization again at use.
2. Stage schema, directory and model together. Compare keys, date zones, units, null handling and join multiplicity against independently reviewed examples. A renamed amount in cents may still parse as dollars. Challenge a value of 125 cents with an expected result of 1.25 dollars and check for a second conversion. Compare distinct opportunity IDs before and after joins.
3. Compare both windows against a frozen source extract. In the fixture, a compatibility view omitting ID 1 still executes but yields 11/39. A missing win on ID 41 yields 7/40 even at the correct revision. Quarantine a discrepancy for reconciliation. In live data a legitimate correction may require a new baseline.
4. Expose a single release pointer only after checks. Invalidate cached bindings, read back from each consumer and record the actual revision. For a partial rollout pause the affected path, restore the previous coherent publication if still permitted and verify original counts. Never roll back permissions with data. Flag downstream reports produced during exposure.

Run `python3 -B -m unittest discover -s data-engineering/scripts -p 'test_warehouse_analytics.py'` from the catalog root. These in-memory SQLite challenges model the publication decision. They do not exercise deployment or access controls. The [R2RML mapping specification](https://www.w3.org/TR/r2rml/) describes how to express relational bindings. Correct business meaning requires independent evidence.

## Profile a proposed role before publishing it

With the catalog's [sales exercise](../../ontology-engineering/fixtures/sales.sql), run this profile before and after removing the tenant predicate. Keep restrictions on both inputs in real systems.

```sql
WITH matches AS (
  SELECT s.tenant, s.id, s.payer, COUNT(c.id) AS n
  FROM sale s LEFT JOIN customer c
    ON s.tenant = c.tenant AND s.payer = c.id
  GROUP BY s.tenant, s.id, s.payer
)
SELECT COUNT(*) AS eligible,
       COUNT(CASE WHEN payer IS NULL THEN 1 END) AS missing,
       COUNT(CASE WHEN payer IS NOT NULL AND n=0 THEN 1 END) AS orphan,
       COUNT(CASE WHEN n=1 THEN 1 END) AS unique_match,
       COUNT(CASE WHEN n>1 THEN 1 END) AS ambiguous
FROM matches;
```

At sale grain the baseline is (2,0,0,2,0). Removing tenant gives (2,0,0,1,1). An empty scope gives five zeros and provides no evidence of fit. Require non-null tenant and sale ID, unique together, before profiling. Stop on violations. Normalize documented sentinels separately from genuine zeros and preserve raw category counts. Check temporal validity for versioned customers. Compare distinct overlap against an unrelated key with similar density. Buyer fits equally well here. A sample cannot certify population coverage.

In this fixture each sale represents one invoice. For a general invoice total, start from one row per scoped invoice key and use EXISTS through sales to eligible lines, or reduce eligible sales to unique scoped invoice keys before joining invoice amounts. Several sales can share one invoice. Compare contributing IDs and invoice cents to an independent control. Never deduplicate by invoice amount. Extract query patterns inside the approved boundary, redact literals and comments, suppress sensitive small groups and collapse copied queries by lineage. Document missing consumers and sampling dates.

Send the source revision, predicate, grain, denominators, exceptions, alternative role and sanitized evidence origin to ontology-engineering for the relationship record. Track source column → claim revision → metric → report and cache. On a view change diff expressions even if types are stable. payer_v2 reverses East and West while preserving 14000 cents. Quarantine dependent releases, invalidate affected results and replay regional controls before owner recertification. Restore a still-approved view only after verifying its bindings.
