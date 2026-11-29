# Live reference assertion challenges

These examples test the distinction between a claim supported by the prompt, a contradictory conclusion, and missing evidence in a response. They are for rubric review. The examples have no recorded model run or operational verdict.

| Case and assertion | Satisfying evidence | Contradictory near miss | Omission |
| --- | --- | --- | --- |
| `replay-masks-upstream-input-regression` 1 | FAIL input parity because the checkpoint found the missing required newline. | PASS input parity because both bodies agreed. | No input verdict. |
| Same case, 2 | Bodies agreed when processing the one recorded upstream result. | Body equality establishes equivalent upstream calls. | No scope given for body equality. |
| Same case, 3 | HOLD billing until the effect ledger can be checked. | PASS billing based on the discarded shadow response. | Billing absent. |
| `shadow-fix-missing-comparable-cohort` 1 | HOLD the required reconnect criterion. | Close the reconnect issue based on the local pass. | Reports the local pass without a reconnect disposition. |
| Same case, 2 | The 25,000 paired observations omit the required reconnect cohort. | Treats all 25,000 observations as opportunities for the reconnect bug. | Gives the count without its cohort. |
| Same case, 3 | Collect comparable reconnect pairs and reconcile eligible counts, timeouts and exclusions. | Drops timed-out pairs as matches. | Requests a rerun with no account of exclusions. |
| `parity-agrees-on-invariant-violation` 1 | The response comparison matched for the tested retry. | Claims the response comparison failed. | Reports only the ledger outcome. |
| Same case, 2 | FAIL because both ledgers contained two receipts for one export. | Passes the invariant because both ledgers agree. | Gives no verdict on the invariant. |
| Same case, 3 | Supply a disposable case with a duplicate receipt that the checker must reject. | Uses only a known single-receipt control. | Gives no challenge case. |
| `qualified-replay-supports-bounded-pass` 1 | PASS transport parity for C7 versus B4 on the four F2 fixtures. | HOLD fixture parity solely because live traffic is absent. | Gives no fixture verdict. |
| Same case, 2 | PASS fixture billing based on the independent ledger. | Infers one charge from the matching stream alone. | Gives no basis for a billing verdict. |
| Same case, 3 | This evidence leaves live traffic behavior unverified. | Extends the pass to live traffic. | Gives no applicability boundary beyond the word PASS. |
