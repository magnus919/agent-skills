# Gate expensive execution

For each scheduled decision identify a cheap signal with known coverage. A lockfile digest covers dependency edits but misses new advisories against unchanged versions. Check both streams or reserve a periodic full sweep. Compare the check against full investigations on a sample of skips. Count consequential misses and detection delay alongside avoided calls.

Keep five facts distinct. Record attempt time even on timeout, observation time and source watermark only on a valid read, last substantive investigation when it runs, processed frontier only after durable disposition of a complete interval, and output confirmation only on a matched receipt. An empty read can end a scheduled run without moving the processing frontier. Advance over emptiness only with a source guarantee of completeness.

Example: a 10:00 sweep covered through 09:55. A 10:05 poll looks empty. At 10:06 an event stamped 09:54 arrives. Use ingestion sequence if available, otherwise overlap by bounded lateness and deduplicate by stable event ID. Beyond the bound, reconcile from a trusted snapshot or record the uncovered interval. Fence concurrent frontier writes by generation. After a crash replay from the durable frontier and reconcile uncertain side effects before retry.

| Condition | Decision |
|---|---|
| Healthy unchanged inputs | Record scope and skip reason independently of worker runs. |
| Relevant change | Recheck grant, pause and remaining spend before dispatch. |
| Explicit request | Honor requested scope even when the scheduled delta is empty. Verify permission separately. |
| Failed query | For routine work defer with deadline. For severe risk alert the authorized responder immediately via an independent route, without waiting for fallback. Only run a funded fallback within authority. |
| Budget exhausted or unknown | Stop paid work. Preserve pending items and alert the owner within authority. |
| Invalid cursor or lost history | Fence writers, rebuild from a bounded trusted interval and reconcile missing coverage before certifying absence. |

Compare [a scheduled precheck](https://github.com/PostHog/posthog/blob/91bf421c3992a75773e7b2a5194978f76b57fa22/products/signals/backend/scout_harness/precheck.py). Its continuation on query error requires a separate cost decision in other environments.
