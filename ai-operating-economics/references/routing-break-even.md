# Find the cheap-path break-even point

To isolate routing, compare it with an already acceptable fixed-model path,
not only the prior manual workflow. For the same eligible task mix, let `B`
be fixed-path cost per attempted task, `R` shared router overhead on each
attempt, `C` all-in cost conditional on finishing on the cheap path, and `F`
all-in cost conditional on leaving it. Include spent cheap inference, the
second attempt, cold-cache reprocessing, tool duplication and reviewer time
in the relevant conditional path, not in both it and `R`. Let `p` be the
fraction of eligible attempts that finish on the cheap path. In this simple
two-path model, routed cost is `R + p*C + (1-p)*F`. If `F > C`, it beats
the fixed cost when `p > (R + F - B)/(F - C)`. A threshold at or above 100%
means no strict savings in this scenario; if path costs don't follow this
ordering, compare the actual totals instead.

Synthetic example: `B = $1.00`, `R = $0.05`, `C = $0.30`, `F = $1.25`.
Break-even is about 31.6%; at 25% cheap-path completion it costs about $1.06
per attempt; at 60%, $0.73. This cost screen assumes equal acceptance and
hard-control behavior. If acceptance differs, compare cohort totals divided
by actually accepted outcomes, keep the quality floor binding, and include
unresolved work in attempted costs. Use more paths if direct premium routing
and a premium retry have different costs. Test low-volume, cold-cache and
elevated-fallback scenarios before inferring budget savings.

See [LangChain's Open SWE example](https://www.langchain.com/blog/how-to-build-a-model-router-in-the-harness)
for why losing a prompt cache can change the economics of a mid-thread switch.

## A shared source directory versus the view already in use

Illustrative one-year comparison in dollars. Both designs must first satisfy the same freshness, access, accuracy and recovery bounds. Hold volume at 12,000 independently accepted decisions. Charge the full cost of failed attempts in the numerator. Exclude only costs identical in both paths from the incremental comparison.

| Annual cost component | Existing shared view | New resolver |
|---|---:|---:|
| Common delivery cost | 12,000 | 12,000 |
| Setup charged this year | 0 | 3,000 |
| Operations and stewardship, including review and refresh | 1,200 | 3,600 |
| Expected incident loss, including shared outage exposure | 600 | 1,200 |
| Central work per change | 100 | 200 |
| Additional work per affected team per change | 150 | 25 |

Let C be annual changes and T the mean number of teams actually affected per change. Count shared changes once. Count local work only when teams repeat it. Exclude incident recovery already charged under expected loss. The view costs 13,800 + C × (100 + 150T). The resolver costs 19,800 + C × (200 + 25T). Savings require C × (125T − 100) > 6,000.

- Two teams and four changes give 15,400 versus 20,800, about 1.28 versus 1.73 per accepted decision. Keep the view.
- Eight teams and twelve changes give 29,400 versus 24,600, or 2.45 versus 2.05 each. A resolver merits a trial. With eight teams, seven changes are the first whole number yielding savings.
- An additional 4,800 of correlated incident loss eliminates the second example's advantage. If a shared outage violates the recovery bound, cost parity is irrelevant.

Replace estimates with change logs, engineering time at loaded rates, refresh bills, incident frequency times loss, and accepted outcomes by task class. Recalculate later years without repeating initial setup. If throughput or acceptance differs, include backlog and residual demand and recompute each denominator. Do not extrapolate from registered consumer count.
