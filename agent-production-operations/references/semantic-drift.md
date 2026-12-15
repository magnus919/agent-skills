# Detect meaning changes after rollout

Run all qualification and diagnostic replays in an isolated replica with matching adapter and sink versions, synthetic or approved test records, no production credentials or routes and independently verified absence of live effects. Stop if isolation or fidelity is uncertain. Live repair requires separate authorization and reconciliation.

Use a unique immutable event key including source namespace, tenant and event ID everywhere below. Fail closed on collisions or ambiguous keys. For each stage retain a versioned baseline by source, effective window and decision class. Compare incoming raw evidence with output for the same closed cohort. Track late arrivals and pending records separately. Keep private rows out of telemetry. Use restricted evidence pointers for investigation.

| Signal | Distinguish | Response |
|---|---|---|
| Rare category disappears | No raw occurrences versus eligible raw events mapped elsewhere | Inspect raw code variants and compare keyed destinations |
| Parsed dates collapse | Source outage versus nonblank raw dates yielding nulls | Segment by locale and parser revision |
| Net and row counts stable | Reversals assigned to different keys | Reconcile signed amounts by source ID, currency and independently expected destination order and payer. Check for duplicate or missing edges |
| Confident negatives increase | Population change versus broken routing | Blindly audit accepted negatives and compare the previous route |

Before rollout record owner, minimum volume, observation window, warning threshold, hard invariants and authorized stop scope. For example, one independently confirmed misdirected payment blocks the affected partition immediately. An empty category with no eligible source events is insufficient evidence of corruption. For sparse windows extend observation or request review instead of declaring health.

On breach stop dependent publication within authority, preserve the last good watermark, isolate affected versions and identify downstream consumers.

Buffer incoming events durably. Fence old source sessions and reject delayed acknowledgements and checkpoint writes. Test both rejections. Independently capture the full pending roster and payloads durably before source progress can advance. Fence stale writers at each sink, including delayed retries, and test rejection of a stale commit. In isolated rehearsal force a faulty in-flight write to commit immediately before fencing. Require independent evidence that this boundary commit is included in reconciliation and repaired. Resolve in-flight writes before fixing a reconciliation watermark.

Trace committed effects and dependent decisions through that boundary. Under separate repair authority, correct or compensate them and rebuild compatible state from verified evidence.

Bind each repair to a stable, sink-enforced unique identity for the original effect and authorized correction. Commit identity and adjustment atomically. In isolation inject crashes before commit and between any separate persistence steps in either order. Require all or nothing after restart and exactly one correct effect after retry. Also crash after compensation commits but before recording completion. Cold restart and retry, requiring independent history of exactly one intended adjustment per repair and no repeated dependent effects. Resolve ambiguous results by receipt before proceeding.

Before processing buffered events, independently reconcile sink history and restored state against the source roster for coverage, amount, currency, attribution and multiplicity. Require owner acceptance of repairs. Match pending events to durable original and repair receipts by source identity and verified original content. Advance contiguous progress for confirmed correct or repaired events without reposting, including lost acknowledgements. Hold conflicts and unknown outcomes and block every later business commit in the same ordering domain until the gap is resolved, including during replay. Only then replay proven uncommitted events in order under a fresh epoch with compatible bindings and deduplication. Repeat reconciliation including new arrivals before resuming publication.

Keep unresolved effects fenced and escalate. Resume only after the owner verifies restored coverage, corrected dispositions, downstream repair and monitoring over the agreed window. Escalate unresolved effects with IDs, impact and next review time.

## Before reducing audits in a new population

Keep existing checks until the owner has local evidence. Freeze and hash the proposed policy, runtime, sampling plan, slices, thresholds and decision rule before exposing fresh qualification cases or labels. Keep development and qualification populations disjoint by entity and time, screen for duplicates, restrict held-out evidence to independent reviewers and require a new untouched sample after tuning, leakage or policy change. Replay independently labeled local examples including reversals through the replicated source adapter and destination. Require correctly routed reversals to pass. Measure false quarantines, coverage and delay against separate approved bounds. Demonstrate detection of a deliberately misdirected entry in isolation.

Run the proposed lower coverage policy in shadow alongside the current policy on independent copies of identical pre-intervention inputs and state. Prevent cross-policy feedback through corrections, caches, labels, queues and operator decisions. Invalidate contaminated runs. Freeze its dispositions before independent full audit, without feeding audit corrections back into candidate outcomes.

Measure escapes and false quarantines under the proposed policy on a representative independently labeled local sample drawn from the eligible raw roster. Join to accepted and quarantined outputs by the complete event key, retaining unmatched inputs. First reconcile the complete source and output rosters in both directions. Block on any orphan output, such as a fabricated reversal ID, even if the sampled rates pass. Report silent loss separately as missing required dispositions divided by all eligible events requiring a disposition. Any loss blocks reduction regardless of the other rates. Block reduction on unresolved gaps or duplicate dispositions.

For every sampled event compare all decision-relevant fields including actual shadow disposition, signed amount, currency, effective date, time zone, accounting period, destination account, order and payer with independently adjudicated expectations from source evidence. A wrong posting requires intervention even under a valid event key. Count any such unblocked error as an escape and block reduction on any hard invariant violation or unresolved label.

Within each slice divide missed required interventions by all independently confirmed required interventions. Divide wrongful quarantines by all cases independently judged safe to pass. A zero denominator is unassessed. Account for sampling weights and cluster dependence.

Measure proposed coverage and end-to-end delay including unresolved cases against their own approved limits on the same shadow cohort. Treat unfinished durations as lower bounds. Count overdue cases as breaches and hold reduction while any duration remains unresolved. Assess each rate against its own limit with uncertainty.

Require adequate support and uncertainty bounds within the predeclared limits for every consequential slice. An empty source window cannot qualify the missing class. If evidence is sparse retain full review for the entire population. Identify affected classes independently from raw sources before transformation, including dropped or relabeled events. Automatically restore full review at expiry, on any restoration trigger or if monitoring becomes unavailable. On monitoring loss hold dependent publication and invoke the breach procedure from the last verified monitoring watermark through verified restoration, including late arrivals and downstream effects. If the boundary is unknown reconcile the entire potentially affected interval. Test these transitions and require fresh qualification before reducing again. Record the approved coverage, expiry and triggers for restoring full checks.
