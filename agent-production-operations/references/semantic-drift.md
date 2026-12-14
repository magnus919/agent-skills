# Detect meaning changes after rollout

Run all qualification and diagnostic replays in an isolated replica with matching adapter and sink versions, synthetic or approved test records, no production credentials or routes and independently verified absence of live effects. Stop if isolation or fidelity is uncertain. Live repair requires separate authorization and reconciliation.

For each stage retain a versioned baseline by source, effective window and decision class. Compare incoming raw evidence with output for the same closed cohort. Track late arrivals and pending records separately. Keep private rows out of telemetry. Use restricted evidence pointers for investigation.

| Signal | Distinguish | Response |
|---|---|---|
| Rare category disappears | No raw occurrences versus eligible raw events mapped elsewhere | Inspect raw code variants and compare keyed destinations |
| Parsed dates collapse | Source outage versus nonblank raw dates yielding nulls | Segment by locale and parser revision |
| Net and row counts stable | Reversals assigned to different keys | Reconcile signed amounts by source ID, currency and independently expected destination order and payer. Check for duplicate or missing edges |
| Confident negatives increase | Population change versus broken routing | Blindly audit accepted negatives and compare the previous route |

Before rollout record owner, minimum volume, observation window, warning threshold, hard invariants and authorized stop scope. For example, one independently confirmed misdirected payment blocks the affected partition immediately. An empty category with no eligible source events is insufficient evidence of corruption. For sparse windows extend observation or request review instead of declaring health.

On breach stop dependent publication within authority, preserve the last good watermark, isolate affected versions and identify downstream consumers. Check for already committed effects before restoring a compatible version. Replay a frozen sample and then the affected interval with deduplication and reconciliation. Resume only after the owner verifies restored coverage, corrected dispositions, downstream repair and monitoring over the agreed window. Escalate unresolved effects with IDs, impact and next review time.

## Before reducing audits in a new population

Keep existing checks until the owner has local evidence. Replay independently labeled local examples including reversals through the replicated source adapter and destination. Require correctly routed reversals to pass. Measure false quarantines, coverage and delay against separate approved bounds. Demonstrate detection of a deliberately misdirected entry in isolation. Run the proposed lower coverage policy in shadow alongside the current policy on identical cases. Freeze its dispositions before independent full audit, without feeding audit corrections back into candidate outcomes. Measure escapes and false quarantines under the proposed policy on a representative independently labeled local sample drawn from the eligible raw roster. Join to accepted and quarantined outputs by event ID, retaining unmatched inputs. First reconcile the complete source and output rosters in both directions. Block on any orphan output, such as a fabricated reversal ID, even if the sampled rates pass. Count silent losses of required events as escapes. Block reduction on unresolved gaps or duplicate dispositions. Account for sampling weights and cluster dependence. Assess each rate against its own limit with uncertainty. Require adequate support and uncertainty bounds within the predeclared limits for every consequential slice. An empty source window cannot qualify the missing class. If evidence is sparse, retain review or quarantine that class. Record the approved coverage, expiry and triggers for restoring full checks.
