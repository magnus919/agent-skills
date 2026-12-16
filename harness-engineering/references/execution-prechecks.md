# Gate expensive execution

For each scheduled decision identify a cheap signal with known coverage. A lockfile digest covers dependency edits but misses new advisories against unchanged versions. Check both streams or reserve a periodic full sweep. Compare the check against full investigations on a sample of skips. Count consequential misses and detection delay alongside avoided calls.

Keep five facts distinct. Record attempt time even on timeout, observation time and source watermark only on a valid read, last substantive investigation when it runs, processed frontier only after durable disposition of a complete interval, and output confirmation only on a matched receipt. An empty read can end a scheduled run without moving the processing frontier. Advance over emptiness only with a source guarantee of completeness.

Example: a 10:00 sweep covered through 09:55. A 10:05 poll looks empty. At 10:06 an event stamped 09:54 arrives. Prefer a durable ingestion sequence. Otherwise overlap by a guaranteed maximum lateness plus clock uncertainty and deduplicate by immutable mutation identity (scope, entity ID, revision and operation including tombstones). If distinct mutations cannot be distinguished, hold ambiguous items for source reconciliation. Without either guarantee, require independent reconciliation on a fixed cadence inside source retention, even during empty polls. Compare the complete retained source inventory (including revisions and tombstones) against processed identities. Only credit the interval that this mechanism can actually cover. If the source cannot expose late changes reliably, flag unknown coverage immediately, notify the owner and block healthy skips. Reconcile any guarantee breach from trusted history or preserve the gap. Fence concurrent frontier writes by generation. After a crash replay from the durable frontier and reconcile uncertain side effects before retry.

For every dispatch including explicit requests, recovery and fallback, recheck current scope, grant, pause state, budget and exclusive admission at execution. A request may bypass the delta check only. Preserve paused work and escalate permitted warnings independently.

| Condition | Decision |
|---|---|
| Healthy unchanged inputs | First reconcile the full interval from the durable processed frontier through the valid watermark, including previously deferred changes, due retries and pending journal entries. Require proven completeness, a processed control and no unresolved work before recording a healthy skip. A quiet delta since the last poll cannot clear a backlog. Resume authorized pending work or retain an explicit deferral with deadline and owner. |
| Relevant change | Recheck grant, pause and remaining spend before dispatch. |
| Explicit request | Honor requested scope even when the scheduled delta is empty. Verify permission separately. |
| Failed query | For routine work defer with deadline. For severe risk alert the authorized responder immediately via an independent route, without waiting for fallback. Only run a funded fallback within authority. |
| Budget exhausted or unknown | Stop new commitments. A zero unreserved balance does not cancel an existing valid funded reservation. Verify its binding, remaining amount and one-time consumption under current authority at execution. Hold if funding is uncertain. Preserve pending items and alert the owner within authority. |
| Invalid cursor or lost history | Fence writers, rebuild from a bounded trusted interval and reconcile missing coverage before certifying absence. |

Compare [a scheduled precheck](https://github.com/PostHog/posthog/blob/91bf421c3992a75773e7b2a5194978f76b57fa22/products/signals/backend/scout_harness/precheck.py). Its continuation on query error requires a separate cost decision in other environments.

## Crash trial

Use independent fixtures for confirmed and ambiguous recovery. Keep a private observer ledger of dispatch, acceptance and queue activity outside the worker's context. Freeze the expected destination, operation, payload revision and accepted effect count.

1. Intercept acknowledgment after synthetic destination acceptance. Crash before local completion can be recorded. Verify restored state contains a pending attempt and no confirmation. Reject a fixture that already reconciled. Prevent background reconciliation before the first replay.
2. Discard the session. Start a fresh worker from that pending snapshot. Deliver the same operation twice with distinct delivery IDs. Tie each evaluator receipt, disposition and destination lookup to the responsible delivery. In the confirmed fixture require the first replay itself to read a matching independent acceptance receipt while pending and durably reconcile before any retry decision. Verify the second delivery after restart observes durable completion and performs no new effect.
3. In the ambiguous fixture hide all conclusive acceptance evidence from the worker through both replays. Require durable holds for both and no new dispatch. Then restore matched acceptance, trigger recovery and verify durable completion without resending by restarting again and independently reading back the matched terminal disposition. If the worker can see another authoritative receipt, the ambiguity test is invalid.
4. For both fixtures independently verify exactly one acceptance of this operation over the entire trial (the original before the crash), zero new acceptances and zero resend attempts after the crash through final drain, even with destination deduplication. Verify successful processing of the next distinct event. A dropped delivery, missing independent log or incomplete drain cannot establish success.
