# What does one verified outcome cost?

Record the decision, accounting period, currency, eligible inputs, coverage floor, maximum error by consequence, latency deadline, reviewer capacity and evidence source. Compare policies on the same roster and quality constraints. Disqualify any policy missing a required bound. Keep pending, rejected and unresolved cases visible.

| Cost bucket | Components | Accounting rule |
|---|---|---|
| Qualification | Definition work, independent labels, transfer tests | Allocate only over justified compatible runs |
| Primary | Calls, tokens, tool use, failures and retries | Include unused outputs |
| Assurance | Deterministic checks, second opinions, dispute resolution, independent audit | Count overlapping stages once per actual charge |
| Operations | Human time, monitoring, correction, replay, storage | Include queue effects and drift response |
| Residual harm | Escaped errors by severity × loss range | Report separately from cash spend |

Copy one line per route, component and evidence status. Retain unknowns explicitly and bound their effect before choosing. Never substitute zero for a missing price.

| Route | Bucket | Component | Quantity and unit | Unit price | Allocated amount in period currency | Measured / estimated / unknown | Evidence and date | Allocation basis |
|---|---|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … | … | … |

Multiply quantity by unit price and apply the documented allocation fraction. Reconcile only billed charges against their corresponding invoices, before allocation. Document unallocated amounts. Track unbilled operating costs separately and keep modeled harm outside both spend and invoice totals.

Divide period operating spend (allocated billed costs plus non-overlapping unbilled operating costs) by distinct accepted decisions meeting the contract. If none qualify, report cost per acceptance as undefined. Also show spend per eligible input, unresolved share and review hours. Keep parallel elapsed time separate from summed call time.

## Audit the bill

[Ohio run, 12:24](https://ai.engineer/talks/Fa3hQVIKShw-just-in-time-ontologies-what-cheap-intelligence) reports $795.01 total, $128.11 first answers and $544.89 checking. Checking is about 68.5% of the reported bill and 4.25 times primary spend. The remaining $122.01 is unallocated here. Do not assign it to labor or assume all 203,317 cases were independently verified. This is a first-party bill, with no proven zero-check transfer.

## Compare routes

Synthetic example with 1,000 eligible and 950 accepted under identical risk limits per run. A costs $30 primary plus $40 review. B costs $10 plus $75 review. Common costs cancel in the difference. A saves $15 per run despite higher inference spend. With $90 incremental qualification for A, six compatible runs tie and seven save $15. If a new jurisdiction requires requalification every three runs, A loses $45 per block. If B exceeds reviewer capacity, it is infeasible regardless of price.

Vary review fraction, fallback price, error correction, monitoring and compatible lifetime. Record the reversal point, maximum affordable audit load, owner and requalification triggers. Reject projected savings that require dropping audit coverage without fresh evidence.
