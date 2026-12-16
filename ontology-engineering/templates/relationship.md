# Relationship evidence

Copy the middle column into the proposal log for each alternative. The example is synthetic.

| Field | Record | Example P1 |
|---|---|---|
| Question | Consumer, decision, basis and period | Finance Q1 invoiced sales by payer region |
| Claim | Read both directions and specify exceptions | Each sale has zero or one payer. One customer may pay many sales. |
| Binding | Source revision, grain, scoped keys and null rule | sales.sql baseline, sale to customer on tenant and payer=id, unresolved if missing |
| Evidence | Origin, method, denominator, counterexample | Both baseline sales match uniquely. Buyer also matches 2/2 but reverses the allocation. |
| Alternative | Who decides and what separates them | Finance specifies billed party for invoice reporting. Fulfillment may need buyer instead. |
| Decision | Reviewer, state, scope, date, expiry | Synthetic finance lead approved P1 for Q1 at quarter start through quarter end only |
| Invalidation | Dependency, consumer, action and recovery test | payer_v2 changes party. Suspend P1, purge invoice cache, require East 4000 and West 10000 cents before renewed review. |
