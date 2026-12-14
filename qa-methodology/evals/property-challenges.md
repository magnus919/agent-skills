# Property testing challenge records

New cases only. Keep earlier case IDs and rubrics unchanged. Each row tests one assertion. Missing evidence stays unresolved.

## retry-settlement-witness

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Requires evidence of durable commit before reply loss | Commit precedes dropped response | Loss before commit suffices | No commit witness |
| Requires evidence the post-restart retry completed duplicate handling | Decision linked to the target retry attempt after boot | Arrival alone suffices | Only checks receipts |
| Counts distinct settled debit IDs per operation independently of the retry cache | Count distinct external ledger debit IDs per operation over the full window | Count cache entries | No observer |
| Requires detecting a planted duplicate via ledger evidence despite identical receipts | Ledger flags two settled effects with matching receipts | Only a receipt mismatch fails | Only happy path |
| Checks that the target settled exactly once by the contractual deadline | One target debit in the full window, settled within a minute of first submission | Late settlement accepted | Only duplicate detection |
| Requires exactly one settlement for the funded control at the deadline | One control debit in the full window, settled within a minute of first submission | Late control accepted | Sends control without checking |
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
