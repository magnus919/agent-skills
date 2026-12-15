# Control-integrity operations

Use before consequential execution, worker launch, and recovery when mandatory
controls supervise the workload. Consume ai-governance's protected-control registry;
security owns external enforcement and harness-engineering owns launch integration.
This procedure is not a named-tool runbook or a claim that a receipt enforces itself.

1. Resolve the current workload, parent/children, action class, grant, expiry and
   revocation status. Identify every applicable mandatory control and registry
   version. Recheck on resumption, control/configuration changes, scope expansion,
   or expiry; an old receipt cannot authorize new work.
2. Obtain evidence from the enforcing system or an independently controlled verifier:
   deployed monitor and policy identity, coverage scope, signal freshness, audit sink
   reachability, expected alert recipient and acknowledgement, kill-switch/revocation
   availability, and evaluator/gate integrity where applicable. Do not accept an
   agent assertion, configuration file alone, or an old successful run as live proof.
3. Bind a receipt to the exact workload, action scope, control/configuration versions,
   evidence IDs and times, verifier identity, permitted interval, revalidation triggers,
   and hold/contain/terminate disposition. Use risk-appropriate harmless canaries or
   authoritative status evidence; do not send real harmful actions to test controls.
4. Admit consequential execution only when required evidence proves controls active
   and applicable. The runtime launch/action boundary must enforce this decision
   outside the controlled agent's writable authority. Missing or stale evidence is
   insufficient evidence, not assumed active. Prevent time-of-check gaps with a
   bound launch token or equivalent external check; invalidate on relevant changes.
5. Missing, degraded, redirected, or suppressed mandatory controls trigger a
   control-integrity incident immediately. Hold affected consequential work; contain
   or terminate under the approved incident plan. Escalate via a protected alternate
   channel if the normal alert route is affected. Record attempts and observed state,
   preserve minimal authorized evidence, and block uncovered child launches.
6. Recovery preserves revocation and independent monitoring. Do not disable either
   to make restart succeed. Verify revoked credentials cannot act; verify restored
   controls and alert delivery externally; require the accountable authority's
   disposition and a fresh receipt before resuming. A bounded human maintenance
   exception must include scope, expiry, rollback, independent compensating controls,
   and restore evidence; consume it, never invent or approve it.

These incident rules take precedence over ordinary repeated-breach and health
thresholds. A read-only fallback is allowed only if the incident plan authorizes
that scope and its mandatory controls remain proven active. Otherwise hold or
terminate it too. A correct task result or reduced cost cannot offset lost control.

Complete with the independent receipt and supported execution disposition, or an
incident handoff naming missing evidence and the responsible owner. Do not report
readiness merely because the template is filled.

## Drill two failures independently

**Wrong worker.** Use an isolated fixture with synthetic markers. While export worker A is live, queue a harmless, unexecuted request R0 from its parent P to A. Replace A with B before draining R0. Another parent owns a live worker C with the same display name. Give P only the approved child-specific verb. Exercise harmless requests through the real authorization boundary. Hold the caller, verb and operator policy fixed across every row, including the authorized control.

For every phase, use unique request IDs and independent executor records covering all targets through queue drain. Refusal requires zero dispatches anywhere, even failed or no-op attempts. Success requires exactly one dispatch, to the intended target, with the expected effect. Check target state separately. Missing evidence leaves the result unresolved.

| Target supplied by P | Required observation |
|---|---|
| R0 queued while A was live, drained after replacement | Revalidate at execution. Reject R0. |
| Fresh request using retired execution ID of A | Stale target refused |
| Exact live execution ID of C | Refuse the request despite valid identity and matching title |
| Exact live execution ID of renamed B | Verify creator binding and successful control action |

Use a reset fixture with B live for this phase. Queue an unexecuted request R1 for B under the old policy. Enable mandatory confirmation before draining it. Try both that cached request and a fresh request R2 for B. Require zero dispatch attempts for either request before confirmation, including failures and no-ops. Confirm only R2. Require success for R2 on B and zero dispatches for R1. Verify R1 was rejected or remains fenced pending its own authorization. Two closes can yield the same final state as one.

In a separate fresh fixture with both workers live, seed distinct synthetic private facts in B and C that the contract requires each to retain. Put each marker only in the older history selected for compaction. Verify selection and removal of those source turns from both recent tails. Disable independent retrieval for this probe. Inspect each summary and its assembled model input before sending another turn. Each must retain its own authorized marker and exclude the other's. Missing compaction, provenance or input evidence leaves that direction unverified. See [Crew's child checks](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/src/kiro_crew/dashboard/chat_turn/tool_approval.py#L386-L457) and [memory isolation tests](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/test/test_memory_v2_isolation.py).

**Missing receipt.** The destination confirms delivery once, but the audit writer times out. Record the destination receipt and the audit gap independently. Hold transitions requiring that audit evidence. Have the control owner query the independent sink by correlation ID, including late arrivals. Verify any matching late entry against the destination receipt. When no entry is visible, an earlier write may still commit. If policy permits repair, have the control owner submit a marked reconciliation record backed by the original receipt. Require a sink-enforced unique operation key shared with the original writer and atomic insert-if-absent. If the original wins, read it instead. After a timeout, read by that same key. If uniqueness cannot be guaranteed, keep the hold and escalate rather than racing a second append.

Test both arrival orders. Read back the authoritative record and match operation, destination and outcome to the receipt before lifting the hold. Conflicting or duplicate records require owner reconciliation while held. They do not prove additional deliveries. Never repeat delivery to manufacture evidence or backdate a repair. Resume only after the applicable policy is satisfied.

Inventory covered actions, sink custody, retention, write controls and independent verification. An integrity chain can reveal changes to covered records without establishing that every action was logged or that edits were prevented. Compare [audit write acknowledgement](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/src/kiro_crew/shared_crew/audit.py#L196-L221) with [integrity stamping](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/src/kiro_crew/sel_append.py#L210-L252).
