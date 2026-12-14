# Detect meaning changes after rollout

For each stage retain a versioned baseline by source, effective window and decision class. Compare incoming raw evidence with output for the same closed cohort. Track late arrivals and pending records separately. Keep private rows out of telemetry. Use restricted evidence pointers for investigation.

| Signal | Distinguish | Response |
|---|---|---|
| Rare category disappears | No raw occurrences versus eligible raw events mapped elsewhere | Inspect raw code variants and compare keyed destinations |
| Parsed dates collapse | Source outage versus nonblank raw dates yielding nulls | Segment by locale and parser revision |
| Net and row counts stable | Reversals assigned to different keys | Reconcile signed amounts by source ID, currency and independently expected destination order and payer. Check for duplicate or missing edges |
| Confident negatives increase | Population change versus broken routing | Blindly audit accepted negatives and compare the previous route |

Before rollout record owner, minimum volume, observation window, warning threshold, hard invariants and authorized stop scope. For example, one independently confirmed misdirected payment blocks the affected partition immediately. An empty category with no eligible source events is insufficient evidence of corruption. For sparse windows extend observation or request review instead of declaring health.

On breach stop dependent publication within authority, preserve the last good watermark, isolate affected versions and identify downstream consumers. Check for already committed effects before restoring a compatible version. Replay a frozen sample and then the affected interval with deduplication and reconciliation. Resume only after the owner verifies restored coverage, corrected dispositions, downstream repair and monitoring over the agreed window. Escalate unresolved effects with IDs, impact and next review time.
