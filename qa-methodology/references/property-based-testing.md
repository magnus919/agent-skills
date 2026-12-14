# Can a generated history break this promise?

Use when examples miss combinations of values, actions or schedules. Start with one consequence a user would notice. Write the [property catalog](../templates/property-catalog.md) before choosing a generator.

## Define the claim

1. Cite the contract, owner or accepted example. Label inferences as candidates. Resolve conflicts before treating a failure as a defect. “Refund only once” might incorrectly prohibit valid partial refunds.
2. Name the domain, identity, time window and exclusions. Give a valid history and a forbidden one. Distinguish safety (a forbidden effect), reachability (the situation occurred) and progress (an outcome eventually occurs under stated conditions). A finite timeout needs a justified deadline and recovery assumptions.
3. Choose an observation independent of the mechanism under test. Check it accepts a known good history and rejects a deliberately bad one for the right reason. A crash in the checker proves neither. Record sensitivity separately from product results.

## Generate the hard case

For a merchant that allows one settled debit per operation within a key lifetime, submit a funded operation, commit, lose the reply, restart, retry the same key and payload, then reconcile. Vary the delay within the window, interleavings and restart point. Keep a second valid operation with a different key to expose blanket rejection. Require the funded control to settle exactly once at the agreed observation point. Report zero or multiple control settlements separately and withhold overall acceptance. For a target promised exactly one settlement, zero after the contractual deadline also fails progress. Before that deadline or without a justified bound, keep progress open. The at-most-one safety check alone allows zero. Partition expired keys and changed payloads under their own rules.

Require a durable commit whose reply was lost, then a restart, same-operation retry and completed handling decision. Confirmed cancellation before handling leaves that path unexercised. Unknown completion leaves eligibility unresolved. Count distinct settled debit IDs per operation in an independent ledger. Two commits in diagnostic logs warrant investigation. Only the agreed observer can establish settlement. Identical receipts can mask two debits. Exercise a duplicate fixture with matching receipts. For a similar effect before acknowledgement see [stream recovery](in-memory-store-failure-tests.md).

Prefer generators that construct eligible states over filtering most samples away. Record generated, discarded and eligible counts, then vary scheduling separately from values. Freeze revision, fixture, limits and observation interval. Use isolated, authorized fixtures. Stop at the time, cost or case cap or immediately on loss of isolation. An investigation grants no permission to fix, install tools, perturb shared systems or start paid runs.

## Prepare evidence before interpretation

Check trace integrity first. If completeness is unknown or events are missing, stop with eligibility unresolved. For a complete trace, use a deterministic check to compute eligibility. Keep the full source accessible. Supply only the trigger evidence for an ineligible history when reviewing retry safety. A measured trigger is evidence, never a feature switch. If absent, generate the missing sequence in a fixture. File clean first-attempt observations separately. For eligible histories supply the independent observations grouped by operation and preserve explicit observer failures. Check that grouping retains every relevant effect. See the [worked decision rule](ai-code-quality-gates.md) and [reproducible pilot](../evals/property-pilot.md).

## Interpret each history

Process one run at a time. First copy its run ID, actual retry evidence and ledger rows (or offline status) into one row. Never borrow a debit ID, event or verdict from another run. If trace integrity is uncertain, leave eligibility unresolved and stop. Only with a complete trace, if the required sequence is absent, write “unexercised” first, even if the ledger is offline. For an eligible retry with an offline ledger, write “unobservable” and stop settlement analysis for that row. Only then compare eligible observations against the rule. Check the final report against each source row.

- **Unexercised** when a complete trace establishes that the trigger did not occur. Preserve any simpler result separately. Target the missing transition next.
- **Unobservable** when the relevant effect cannot be measured. Recover the independent evidence before drawing a conclusion.
- **Counterexample** when an eligible history violates the rule. Preserve it even if replay is intermittent.
- **No violation observed** for eligible observed histories that satisfy the rule. State the search bounds. Keep missing observations visible alongside successful cases.

Reduce a failure by removing one action or simplifying one value at a time. Retain the same preconditions and violation after each reduction. A seed alone cannot restore a schedule or external state. Preserve original and reduced evidence in the [report](../templates/counterexample-report.md). For UI failures pair the [UI run record](../templates/agent-ui-run-record.md) with independent effect evidence. Investigate fixture, observation and contract errors before assigning product blame. After authorized repair, replay the witness and rerun broader exploration.

## Sources and limits

[Huntley's workflow](https://ghuntley.com/agony/) motivates separating discovery from repair. [Overalls](https://github.com/ghuntley/overalls/blob/befdab063bd56f2fcb5a937321d490ff376d8a9d/antithesis/scratchbook/property-catalog.md) illustrates per-property evidence. Catalog entries and assertion sites do not establish execution coverage. [Hegel review](https://github.com/hegeldev/hegel-skill/tree/88dc42e0751539d8c68208a8210f70f34f3e275d/skills) informs oracle checks. [Bombadil](https://github.com/antithesishq/bombadil/tree/79258b750bd826287411b158261ecaea2f01ae1a/.agents/skills) illustrates web and terminal trace investigation. [Wayne](https://antithesis.com/blog/2026/hillel-joins-antithesis/) discusses tradeoffs with formal methods. These examples do not establish comparative tool performance or replay guarantees.

## Batch report

For similar traces, isolate each history in a separate input before combining results. Keep the policy fixed. Bind commit and reply loss to the same attempt, then verify restart and completed retry handling. A different attempt losing a cached reply does not qualify. A restart alone is not a retry. Filter the independent ledger by operation before counting distinct debit IDs. A different operation is a control. It never increases the target count. Check the combined report against each source. Withhold any verdict that conflicts with its evidence.
