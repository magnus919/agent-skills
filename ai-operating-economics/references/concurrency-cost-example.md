# Price the next increment of concurrency

Use the [coordination receipts](../../multi-agent-coordination/references/evaluation.md#worked-comparison-draft-speed-and-accepted-delivery)
for a synthetic example. Two attempts buy four additional accepted outcomes by
minute 30 for $6 more billed spend and five more reviewer minutes. Marginal
billed cost is $1.50 per additional timely outcome. The next increment costs
$12 more, calls for 25 more reviewer minutes and loses one timely outcome.
Report the loss and the added cost directly. At minute 60 those arms tie on
acceptance. Record queue and integration time before assuming draft speed
removes a delivery bottleneck.

Keep paid failures and tools in the cost totals. For example, an experimental
arm that spends $5 and accepts zero jobs has a $5 cost and an undefined cost per
accepted job. If its tool invoice is missing, $5 is the observed lower bound on
spend. Mark comparisons that require total cost as inconclusive until the
missing component is bounded or recovered. Report labor in time units unless
the decision record includes a supported conversion rate.

## Compare direct calls with a generated batch

Use the same 150 eligible items, tool and model versions, authorization, time limit, review capacity and acceptance tests. Run each arm in an isolated destination cloned from the same verified starting snapshot, with independent queues, caches, quotas, operation keys and billing ledgers. Check equivalent preconditions before each repeat. If a prior arm can affect another through writes or delayed effects, discard that comparison, retain its spend and rebuild isolated fixtures. In one arm the model requests each operation. In the other it generates a bounded program that calls tools and returns a compact summary. Keep per-item evidence outside model context. Change scheduling independently to avoid attributing a worker-count effect to batching.

Illustrative ledger at cutoff, assuming each confirmed success also passed independent acceptance and one reviewer minute costs $1. Costs include failed attempts.

| Arm | Model and tools | Compute | Review minutes | Recovery and repairs | Accepted | Total per accepted |
|---|---:|---:|---:|---:|---:|---:|
| Direct | $30 | $5 | 10 | $0 | 150 | $45 / 150 = $0.30 |
| Batch | $12 | $7 | 14 | $16 | 147 | $49 / 147 ≈ $0.33 |

The batch has two failed items and one timeout. Reconcile every uncertain effect, including partial failures, at the destination using the original operation key. A negative lookup alone cannot rule out late commits. Hold while uncertain. Retry only after proving non-application and excluding late effects, under current authority and verified duplicate protection. Preserve confirmed effects. If another accepted result appears later, update both cost and denominator for the next horizon. Report common-success costs on paired items separately when item-level allocation exists. These totals cannot supply that comparison. If nothing is accepted, report spend and zero outcomes with unit cost undefined.

Compare serial, fixed-stage and adaptive assignment at the same reviewer capacity. Record queue age, duplicates and delayed fixes. For example, 160 completed attempts with 140 accepted by the deadline lose to 150 attempts with 147 accepted at equal spend. Charge displaced work separately only when it represents additional opportunity cost beyond booked labor.

## Decide whether a replacement worker can spend

Keep one item ID across replacements. Reconcile distinct usage records for the original worker, retries, review and supervision over the same horizon. Allocate shared costs once. Check that each meter covers the entire attempt interval. One usage row does not establish completeness. Track abandoned work in the portfolio even if it produces no accepted item. Record reservations separately so concurrent work cannot consume the same headroom.

An export repair has three measured worker credits, one review credit and one supervisor credit. Assume nonnegative spend and no outstanding reservations.

| Records | Authorized credits | Conclusion |
|---|---:|---|
| Complete for all attempts | 10 | Five remain under this cap, subject to current authority |
| Earlier worker has no meter | 10 | Unmetered. Recover the missing observation before relying on headroom |
| Older history omitted or damaged | 10 | Incomplete. Restore or rescan the full interval |
| Either gap, with five already measured | 5 | Exhausted. Stop further spending |
| Reconciled total confirmed at five | 5 | Still exhausted. Reconciliation does not renew the allowance |

Additional usage can only increase this lower bound. A positive arithmetic difference on incomplete inputs cannot authorize a retry. If progress warrants more funding, ask the budget owner with the attempt history and next decision. Repeated failures without progress call for diagnosis. Park external waits when safe. A recorded request does not raise the cap.

Crew's [usage rollup](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/src/kiro_crew/builtin_skills/pipeline-conductor/scripts/credit_spend.py#L145-L175) distinguishes these outcomes. Its [pipeline instructions](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/src/kiro_crew/builtin_skills/pipeline-conductor/SKILL.md#L372-L393) describe possible responses. Enforce actual spend limits at the resource boundary.

## Reviewer capacity

Allocate scarce review time across findings and price the consequences of missed work. See [human attention budgets](human-attention-budgets.md), [investigation economics](investigation-economics.md), [investigation cost model](../templates/investigation-cost-model.md), [attention allocation plan](../templates/attention-allocation-plan.md).
