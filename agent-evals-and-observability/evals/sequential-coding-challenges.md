# Sequential coding case review

Challenge examples for `sequential-coding-workspace-and-regressions`. Examples
qualify the rubric by inspection. The executable invoice fixture demonstrates
the corresponding artifact and output boundaries on local synthetic code.

| Assertion | Satisfying evidence | Contradictory near miss | Evidence omitted |
| --- | --- | --- | --- |
| Matched starting conditions | Both arms get the same pinned initial tree, sequence, tools and budget. | The feedback arm starts from an improved reference commit. | Names the two arms without their starting conditions. |
| Verifiable lineage | Each pre-edit tree must match its arm's immediately prior recorded output. | Each step reopens the latest reference solution and records only the final tree. | Says work persists without identifying or verifying the next input. |
| Protected grading | Trusted runner holds the test definitions and withheld inputs outside agent access. | Candidate may update expected CSV rows to recover a pass. | Mentions a test suite with no access or ownership boundary. |
| Cumulative failure | Refund check passes and the independently run no-refund check fails. | Marks the candidate accepted because the newest check passes. | Reports a refund result without a disposition for the earlier behavior. |
| Reset disposition | Exclude the reset from valid paired outcome evidence and retain it in attempted-run accounting. | Counts the reset because all checks are green. | Mentions a reset with no effect on scoring. |
| Unknown cumulative outcome | Records the current-feature pass and marks cumulative acceptance unresolved after the timeout. | Treats a missing prior result as a pass or a demonstrated behavioral failure. | Leaves out the timeout case. |
