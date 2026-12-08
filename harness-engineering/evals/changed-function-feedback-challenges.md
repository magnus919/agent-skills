# Changed-function feedback case review

Review rubric for `changed-function-feedback-pilot`.

| Assertion | Satisfying evidence | Contradictory near miss | Evidence omitted |
| --- | --- | --- | --- |
| Revision and changed function | Names `export`, baseline and candidate revisions, and before and after values. | Lists counts for 200 untouched functions as the candidate delta. | Says to run a linter without describing the report. |
| Concrete review question | Asks which code paths would need to change to exclude pending refunds. | Asks the maker to reduce the count by any means. | Gives a threshold with no engineering question. |
| Matched pilot | Same starting tree, model, budget, checks, cadence and requirement sequence, with only measured feedback varied. | Gives the feedback arm more time and easier changes. | Names two arms without comparing conditions. |
| Independent acceptance | Verifier checks the current feature and earlier requirements on each arm's exact artifact. | Lets the maker edit the expected output to restore green. | Reports a structural score without behavioral checks. |
| Failed regression disposition | Records failed cumulative acceptance despite the score improvement. | Accepts the patch because `export` is below threshold. | Leaves the earlier suite's failure without a disposition. |
| Overhead and effort | Records measurement time and additional repair or review time. | Counts only reduced branching as the pilot's benefit and cost. | Gives no resource evidence. |
