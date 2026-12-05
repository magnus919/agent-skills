# Conformance exercise for an editable artifact

Compare the same task, governing request revision, entitled editor and
read-only viewer across the supported surfaces. Freeze the artifact
acceptance rule and the observation window. This synthetic workflow creates
an editable support draft in a shared store. Qualifying generation yields
one artifact with the supported delivery facts, stable identity and version.

| Boundary | GUI receipt | API receipt | MCP receipt |
| --- | --- | --- | --- |
| Editor submits entitled job | Form validates the required request ID and starts job J. | Structured request validates the same request ID and starts job J. | Tool validates its referenced request and starts job J. |
| Async status and success | UI progress reaches complete, opening draft D at r1. | Job status reports complete and returns D at r1. | Job status reports complete and returns a reference to D at r1. |
| Async failure | UI shows the failed state and a supported retry. | Job status yields a typed transient failure and a retry reference. | Tool provides a failure state. Re-query provides the terminal job ID before any retry. |
| Retry | Reopen the existing job after a network interruption. | Replay the same logical request key. The receipt still identifies J. | Repeat the same attempt with a stable operation ID. Lookup resolves J with no second draft. |
| Unentitled viewer | Submit action is unavailable. | Service rejects submission and records no creation. | Tool is discoverable, but invocation is denied and creates no job. |
| Cancel pending job | Can cancel before generation starts. | Can cancel before generation starts and poll the terminal state. | Cancellation is absent in this example. The job remains observable. |
| Follow-through | User edits D to r2 and acceptance is observed. | Revision and acceptance observations are available to an authorized caller. | The artifact link opens elsewhere and that final edit is outside the observed scope. |

For an actual comparison use one immutable request per trial and distinct jobs
for failure, denied action, and cancellation. The common IDs in the table
represent independently compared logical identities. Verify effect state and
duplicate prevention using the store or an authorized read-back. A timeout
or empty response leaves creation state unknown until reconciled. A
cancellation request needs evidence of its terminal outcome.

The receipts support equivalent draft-generation outcomes for the entitled
editor on this task. Cancellation capability differs. The viewer denial is
separately observed on each surface. Track one known exposure and unknown
follow-through for the tool path under the
[normalized event contract](../../product-analytics-and-measurement/references/editable-output-events.md).
Avoid labeling the edit as absent or the task as abandoned. Preserve the
surface-specific capability and evidence in the review record.

Canva's documented REST and MCP image generation offer a published example of
overlapping operations with different contracts. See the
[research ledger](../../docs/research/harness-and-workflow-learning/research-log.md).
The receipts above are illustrative.
