# Refund-rule refactor case review

Review rubric for `refund-rule-metric-only-refactor`.

| Assertion | Satisfying evidence | Contradictory near miss | Evidence omitted |
| --- | --- | --- | --- |
| Remaining copies | Identifies the separate USD and other-currency refund computations in the helper. | Treats moving both expressions to the helper as unification. | Reports only the exporter count. |
| Consequence | Explains how a USD-only fix leaves pending EUR refunds deducted. | Claims the helper automatically applies the same policy to both paths. | Labels the diff complex without explaining a future change. |
| Repair | Requests one policy implementation shared by both paths. | Requests another wrapper that retains both copies. | Notes duplication without a corrective action. |
| Verification | Requests pending and settled cases for USD and another currency under the revised policy. | Repeats the same USD-only check. | States that tests should pass without naming a behavior. |
| Scope | Keeps pre-existing formatter complexity out of the finding. | Blocks the refund patch on the untouched formatter score. | Leaves the scope ambiguous. |
