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
operations separately from attempts. Selections minus dispatches need a
block or dispatch reason. Dispatches minus observed transitions remain
unexplained until observation completeness and response deadlines are known.
A missing transition alone cannot establish a failed request.
Report two separate counts. For example, 10 selections, 8 dispatches
and 5 observed transitions leave 2 without dispatch and 3 dispatched
without a confirmed transition. Do not combine the gaps. Attribute each
to a particular attempt before drawing conclusions about its outcome.

| Run / state / operation | Offered set and weights | Selected | Dispatched or blocked with reason | Transition and time | Observer and gaps |
|---|---|---|---|---|---|

Compare required paths, eligible histories by direction, confirmed faults,
false alarms, seeds and actual costs under matched limits. Next missing step:
