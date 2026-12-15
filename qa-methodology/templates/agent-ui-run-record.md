# Agent UI run record

- Contract revision / expected required case IDs / oracle hash:
- App commit/build / environment / fixture and seed / reset evidence:
- Account and target identity / operation ID / before-state reference:
- Navigator/tool revision / mode (fixed, live, replay, handoff, simulation):
- Replay key/hash / verified recording source / invalidation reason:
- Model and question revision / modality / fallback / unavailable access:
- Budgets (actions, repair attempts, wall time) / consumed:

| Case / attempt | Required? | Path | Exact oracle IDs | Outcome | Evidence hash/reference |
|---|---|---|---|---|---|
| | | | | passed/failed/blocked/skipped/missing | |

- Persistence read-back boundary / account isolation / exact effect count:
- Uncertain commit reconciliation / retry decision:
- Original failure / repair proposal diff / reviewer / independent rerun:
- Expected vs observed IDs / required skipped and missing IDs / scoped waiver:
- Artifact timestamps / raw exit status / verifier / redactions:
- Functional detections / safe blocks / false greens (faulty-trial denominator):
- Clean false blocks / first-attempt disagreement / repair burden:
- Wall-time distribution / model calls/tokens / billed cost or unknown:
- Cache recording and handoff costs / simulation limits:
- Criterion verdict owner: verification-methodology; outstanding blockers:

## Optional generated exploration

Record one row per decision, including blocked actions. Count distinct
operations separately from attempts. Join selections to dispatches by attempt ID,
then dispatches to transitions by dispatch ID. Count unmatched IDs at each
stage. One dispatch may cause several transitions. Report blocked selections
separately from missing dispatch evidence. Check observation completeness
and response deadlines before attributing an outcome.

For example, 10 selection IDs, 8 with a dispatch each, and 5 of those
dispatch IDs with at least one observed transition leave 2 selections
without confirmed dispatch and 3 dispatches without a confirmed transition.
A missing transition alone cannot establish a failed request.

| Run / state / operation / attempt / dispatch ID | Offered set and weights | Selected | Dispatched or blocked with reason | Transition and time | Observer and gaps |
|---|---|---|---|---|---|

Compare required paths, eligible histories by direction, confirmed faults,
false alarms, seeds and actual costs under matched limits. Next missing step:
