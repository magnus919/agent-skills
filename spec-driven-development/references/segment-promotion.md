# Accepting a reusable factory step

Add a trace row to the existing plan for each promoted step. Include requirement ID, decision owner, eligible roster, candidate digest, dependencies, local checks, integrated test, unresolved states and rollback evidence. Keep existing factory gates.

At Gate 3, verify the step against its specification. For a payment extractor require a signed amount, currency, order ID, effective date and source locator for each accepted event. Require explicit quarantine for missing evidence. Challenge the checker with a sign reversal. Keep engineering review of maintainability and retry safety separate.

Use an isolated production-equivalent test path throughout, with synthetic events, no live credentials or external delivery and independent sink observations.

At Gate 4, deliver and redeliver a quarantined event with missing evidence and one with a complete but disputed payload. Include a missing or unknown disposition. Require fail-closed routing, a durable review record per event and independent history showing no ledger or downstream business effects across retries and restart. Permit posting only for explicitly authorized accepted events.

Then replay a representative slice through the actual consuming stage. Two valid steps can disagree about cents versus dollars. A source amount of 125 cents must arrive as 1.25 dollars in a dollar-denominated view, exactly once after a retry. Repeat the complete integrated exercise with a distinct reversal of -125 cents and verify exactly -1.25 dollars against the correct account and original event.

Require the sink to atomically enforce uniqueness of the stable source event identity with the ledger effect. Reject conflicting payloads for the same identity. Race concurrent deliveries and inject crashes immediately before and after the commit boundary, including any claimed gap between recording identity and effect. Require neither or both to persist and exactly one correct posting after recovery.

Observe the first durable commit, drop its acknowledgement, terminate the consumer and discard volatile state, then confirm redelivery after cold restart of that same event at the consumer. Require independent sink history showing exactly one effect across both attempts.

For this fixture the source acknowledges by atomically persisting its checkpoint. Verify this contract across restart, including a lost acknowledgement response after checkpoint commit with no redelivery. If the two operations are separate, inject crashes between them in both reachable orders and require recovery without assuming redelivery of acknowledged events. Observe successful retry acknowledgement and durable checkpoint advancement without skipping pending events. Restart from that checkpoint and verify progress to the next event without duplicating the first effect.

Hold an earlier event pending while attempting a later commit in the same partition. Require serialized business commits. Later results must stay uncommitted until the gap closes. Restart at the gap and verify both effects exactly once in the required business order and checkpoint convergence. Check downstream attribution and coverage as well as totals.

In isolation, seed a wrong committed amount and a separate correct amount posted to the wrong account. Verify the exercise restores both affected accounts including removal or compensation of the misdirected entry.

Buffer incoming events durably. Fence old source sessions and reject delayed acknowledgements and checkpoint writes. Test both rejections. Independently capture the full pending roster and payloads durably before source progress can advance. Fence stale writers at each sink, including delayed retries, and test rejection of a stale commit. In isolated rehearsal force a faulty in-flight write to commit immediately before fencing. Require independent evidence that this boundary commit is included in reconciliation and repaired. Resolve in-flight writes before fixing a reconciliation watermark.

Trace committed effects and dependent decisions through that boundary. Under separate repair authority, correct or compensate them and rebuild compatible state from verified evidence.

Bind each repair to a stable, sink-enforced unique identity for the original effect and authorized correction. Atomically compare and advance the current repair version of the original effect together with identity and adjustment. Race distinct authorized corrections against the same prior state and require exactly one commit. Reject stale corrections and require fresh authorization against reconciled state for any further change. In isolation inject crashes before commit and between any separate persistence steps in either order. Require all or nothing after restart and exactly one correct effect after retry. Also crash after compensation commits but before recording completion. Cold restart and retry, requiring independent history of exactly one intended adjustment per repair and no repeated dependent effects. Resolve ambiguous results by receipt before proceeding.

Before processing buffered events, independently reconcile sink history and restored state against the source roster for coverage, amount, currency, attribution and multiplicity. Require independent confirmation at every affected downstream consumer that repaired amounts, attribution and dependent decisions match source evidence. Require owner acceptance of repairs. Match pending events to durable original and repair receipts by source identity and verified original content. Advance contiguous progress for confirmed correct or repaired events without reposting, including lost acknowledgements. Hold conflicts and unknown outcomes and block every later business commit in the same ordering domain until the gap is resolved, including during replay. Only then replay proven uncommitted events in order under a fresh epoch with compatible bindings and deduplication. Repeat reconciliation including new arrivals before resuming publication.

Keep unresolved effects fenced and escalate. Block promotion on any unresolved effect. Hold promotion on a missing consumer result even when local tests pass.

Record the exact accepted combination and supported populations. If the consuming unit, source definition or validator changes, reopen affected evidence and exercise the composition again. Route runtime isolation and checkpoint design to harness-engineering.
