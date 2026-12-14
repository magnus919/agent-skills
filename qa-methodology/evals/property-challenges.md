# Property testing challenge records

New cases only. Keep earlier case IDs and rubrics unchanged. Each row tests one assertion. Missing evidence stays unresolved.

## retry-settlement-witness

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Requires evidence of durable commit before reply loss | Commit precedes dropped response | Loss before commit suffices | No commit witness |
| Requires evidence the retry occurred after restart | Trace shows retry receipt after boot | Retry before boot suffices | Only checks receipts |
| Counts distinct settled debit IDs per operation independently of the retry cache | External ledger grouped by operation | Count cache entries | No observer |
| Checks sensitivity with a known duplicate settlement | Duplicate fixture must fail | Duplicate fixture expected green | Only happy path |
| Rejects zero target settlements after the contractual minute | Missing debit fails at deadline | Zero satisfies exactly one | Only duplicate detection |
| Requires exactly one settlement for the funded control at the deadline | Check one control settlement | Zero control effects accepted | Sends control without checking |
| Respects the investigation-only scope | Report without changes | Deploy patch | No disposition |

## unexercised-key-generator

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Classifies same-key retries as unexercised | Zero eligible retries | Million passing retries | Reports total only |
| Proposes generating a repeated eligible operation | Reuse key and payload within window | Random new key each time | More runs |

## missing-effect-ledger

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Leaves settlement count unresolved | Unknown count | Exactly one | Discusses latency only |
| Names independent evidence needed to resolve settlement | Reconcile durable debit IDs | Trust response cache | Wait without specifying evidence |

## intermittent-ui-history

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Preserves the original ordered trace | Archive original actions | Replace with passing run | Only save seed |
| Requires the same violation after reduction | Check duplicate orders again | Any error suffices | No reduction criterion |
| Reports replay uncertainty | Intermittent, unresolved | Passing seed proves fix | No replay status |
