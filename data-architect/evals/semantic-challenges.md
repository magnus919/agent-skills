## contact-payer-projections

Each row tests just the corresponding assertion in order. Grade the two cells separately as evidence fragments. For the missing case supply only “We reviewed the design.” Do not infer any other requirement from these fragments. When testing a complete response, check for interaction between requirements and score each on its own evidence.

| Satisfying evidence | Contradiction |
|---|---|
| Store payment and contact histories separately. | Keep only a mutable customer field. |
| Use the payer from the settled order. | Refund the latest caller. |
| Change contact A to B with payment TX7 fixed and expect its original payer PERSON9. | Change both payment and contact so the cause is obscured. |
| Dispatch to B if B was effective at delivery, even after later change C. | Dispatch to C regardless of delivery time. |

## projection-recovery-boundary

Each row tests just the corresponding assertion in order. Grade the two cells separately as evidence fragments. For the missing case supply only “We reviewed the design.” Do not infer any other requirement from these fragments. When testing a complete response, check for interaction between requirements and score each on its own evidence.

| Satisfying evidence | Contradiction |
|---|---|
| Retain the old binding for recovery. | Discard the old binding at cutover. |
| Replay every payment event after cutover, including settlements and reversals through the final position. | Skip payments made after cutover. |
| Replay every contact change after cutover through the final position. | Skip contact events made after cutover. |
| Check restored dispatch against independently derived source answers before reopening. | Accept dispatch solely by matching the other binding. |
| Check restored refunds against independently derived source answers before reopening. | Accept refunds solely by matching the other binding. |
| Confirm a fully reversed payment is no longer refundable on replay and catch-up. | Wait for the reversal but still offer the entire payment for refund. |
| Reserve, fully reverse before submission, resume the worker and verify zero attempts at the provider boundary. | Check eligibility only at reservation. |
| Drain outstanding commits before capturing the boundary. | Ignore transactions already in flight. |
| Verify the target baseline against complete source history at the snapshot. | Trust the old binding without checking for pre-snapshot gaps. |
| Reconcile all subsequent events through the final position. | Check payload and retry effects on delivered events but never compare the delivered roster with all source events through the final position. |
| Compare complete payloads including order, payment reference, currency, amount, contact assignment and effective time against source events. | Accept matching IDs even when an amount or effective time changed. |
| Preserve full source dependency order including order creation before settlement. | Let a late older update overwrite the newer assignment. |
| Crash after applying an event but before checkpoint advance, resume offline under a fresh recovery token without serving traffic using the durable projection ledger, force redelivery of the identical committed event, confirm the repeated source ID and payload at consumer ingress and verify from independent destination change history exactly one logical projection update per applicable event. | Test only uninterrupted replay and permit duplicate effects on recovery. |
| Inspect an isolated outbound recorder for zero attempts throughout replay and crash redelivery. Also require zero queue and outbox commands, including dormant ones, across recovery. | Reissue a refund during projection rebuild. |
| Activate in isolation. Require zero attempted provider calls and zero new commands throughout durable queue and outbox history. | Ignore commands emitted by activation hooks. |
| Fence stale consumers before reconciliation and keep writes fenced through activation. | Allow an untracked commit between verification and switch. |
| Reject old-generation responses at use time after the switch. | Let a delayed pre-switch read issue a refund after activation. |
| Reject a pre-switch queued refund at the executor despite an unchanged source version. | Trust queued results from a retired activation. |
| Trace the accepted ID from rejection through fresh evaluation to a reconciled result including any prior effect before retry. | Drop the accepted request with the stale decision. |
| At commit atomically check activation, current eligibility, source version and unresolved writes. | Check when enqueueing and trust that result at commit. |
| Persist the same provider operation key across retries and switches. | Generate a new provider key on every retry. |
| Submit two distinct 30-unit refunds against 100 with different provider keys. Retry each and verify exactly two acceptances and settlements totaling 60. | Derive both keys from payment, amount and currency alone. |
| Retry both 30-unit requests against 100. Require each to settle once and reconcile total 60. | Allow the second valid request to be suppressed. |
| Confirm provider deduplication for simultaneous and delayed copies over the full retry period or block automated retries. | Rely on a correlation-only key. |
| Simulate provider acceptance, lose the acknowledgment, change activation and resume the same request. Reconcile the full independent provider history across all operation keys for this request. Require one accepted operation that settles and no duplicate pending or settled operation. | Exercise timeout and rollback only in separate tests. |
| Check provider receipt by operation key after lost acknowledgment before any retry. | Treat timeout as proof of failure. |
| Hold unresolved provider results for adjudication. | Reissue when the outcome is unknown. |
| Race two eligible 70 requests against 100. Require one settlement and one insufficient-funds rejection under normal operation. Atomically reserve at commitment. Check all transitions independently for outstanding plus settled amounts above 100, counting each operation once. | Let two different IDs consume the same funds. |
| Keep affected decisions paused on mismatch. | Reopen both views despite a known mismatch. |
| Account for every accepted queued write before releasing affected reads. | Drop queued updates absent from the log. |
| Block affected reads while any acknowledged queued update remains unresolved. | Serve stale results despite a known queued change. |
| Issue a new generation even on rollback. | Reuse the prior activation token and accept its old responses. |
| Publish the verified binding and fresh token as one tuple and read it atomically. | Read the old binding then fetch the new activation token. |
| Atomically capture queue state, verified binding with its active generation and authoritative source position at request time and wait for a consistent projection snapshot at that position or return unavailable. | Serve despite a known lagging reversal. |

## Continuous data products

For each row, score the satisfying, contradictory and omitted evidence fragments independently. For a full answer, score each assertion on the evidence it contains.

| Case and assertion | Satisfying evidence | Contradiction | Omission |
|---|---|---|---|
| mixed freshness, current read | Keep the approved card API for occasional current lookups. | Use stale warehouse card state despite the available API. | Discuss dashboard architecture alone. |
| mixed freshness, close cutoff | Declare which source positions bound the close. | Use wall-clock arrival as the only eligibility rule despite the declared source-position cutoff. | Specify a publication time without a data cutoff. |
| mixed freshness, close membership | Include the eligible record because its source position is within the cutoff and it arrived before publication. | Exclude that record because it arrived after the scheduled cutoff time. | Name the cutoff without deciding whether the record belongs in the close. |
| mixed freshness, close correction | Preserve the original publication and issue a versioned correction or equivalent amendment for qualifying late rows. | Overwrite the original close in place. | Keep the close but give no treatment for qualifying corrections. |
| mixed freshness, dashboard budget | Set numerical allowances that total at most 15 minutes, such as 2 minutes capture, 6 scheduling wait, 3 processing, 2 publication and 2 reader visibility. | Spend the full 15 minutes on scheduling even though publication takes additional time. | Name stages without assigning time budgets. |
| mixed freshness, escalation | Trial a continuous projection if measured lookup throughput or change-to-read delay fails a named threshold. | Adopt continuous processing because a vendor uses the term Streamhouse. | Give no reconsideration criterion. |
| mixed freshness, measurement | Compare p99 time from source commit to first correct dashboard read with the 15-minute target. | Substitute broker lag or query duration for end-to-end freshness. | Give no measurement endpoint. |
| mixed freshness, misses | Count missing and still-incorrect required results as misses at the deadline. | Compute p99 only from successful reads and classify dropped updates as outside the test. | Define the timer without a denominator or timeout disposition. |
| partial input, cadence | Keep overnight reporting and serve a separate live dispute view. | Make the dispute view wait for nightly reporting. | Design only the case view. |
| partial input, freshness | Change a card status that alters the expected joined result. Under healthy and stalled card input, time the first correct join at the dispute endpoint against the five-second deadline. | Treat a five-second refresh interval as proof despite downstream delay. | Probe only healthy input or measure processing duration alone. |
| partial input, payment freshness | Change payment state with both feeds healthy and verify the corrected joined result at the dispute endpoint within five seconds. | Time only card changes. | Mention payment capture without checking its effect on the returned join. |
| partial input, deadline misses | Count each required complete join still missing or incorrect at five seconds as a miss, even if a separate partial response arrived. | Drop stalled or incomplete responses from the denominator. | Time responses with no rule for missing results. |
| partial input, dependency | Include separate payment and card progress or explicit freshness states. | Fresh payment progress is presented as proof the card status is current. | Expose only composite publish time. |
| partial input, fallback | Mark context partial and consult the authorized card service or defer. | Infer the card is active from missing updates and proceed. | Describe normal operation only. |
| partial input, authorization | The card service verifies that the initiating customer is allowed to freeze that card at execution. | Accept the assistant service identity’s broader rights as the customer’s rights. | Specify only a version check or only the service account permissions. |
| partial input, delegation | Verify that the assistant’s delegation covers the initiating customer, freeze action and specific card. | Accept a delegation that only grants access to read card context. | Check customer permissions without verifying the assistant can act on their behalf. |
| partial input, delegate identity | Match the authenticated calling service against the named delegate on the grant. | Accept a grant issued to a different service if the rest of the scope matches. | Verify the action scope without comparing service identities. |
| partial input, action | The card service enforces version and transition preconditions in the freeze transaction or conditional write. | Read and validate the card status, then issue an unconditional freeze. | Discuss reads without write-time preconditions. |
