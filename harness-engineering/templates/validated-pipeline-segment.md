# Reusable transformation record

Use this fixture for stateless offline transformations with verified per-case reset in deployment and local dependencies and locally hosted model weights only. A persistent runtime requires separate state-preserving sequence replay. A remote API, mutable hosted model or network dependency requires separate provider qualification and cannot be promoted from this record. Recorded responses support interface tests only. Fill once per candidate. A passing segment establishes only its own contract. Qualify the composed path separately.

| Field | Evidence to bind |
|---|---|
| Decision | Consumer, question, excluded uses, accountable owner and cost of a wrong result |
| Input | Snapshot hash, eligible ID roster and grain, source permissions, effective time and unresolved states |
| Execution | Runtime adapter and model revisions, prompt, tools, code, mapping and dependency digests |
| Output | Typed records, evidence pointers, unique disposition for every input, parent keys for fan-out |
| Failure definition | Independent oracle, signed or otherwise protected checker revision, required slices, hard limits, clean and planted controls |
| Experiment | Baseline, allowed knobs, trial limit, total money and time caps, permissions, stop owner |
| Recovery | Checkpoint, idempotency key, sink receipt, reconciliation query and prior accepted revision |
| Reuse | Qualified domains, expiry, change triggers, reviewer, decision and evidence location |

## Run a bounded search

Before any trial, including the incumbent, exploration and held-out replay, enforce isolation and hard CPU, memory, disk, process and output limits across the entire process tree. Enforce external wall-clock deadlines per trial and for the entire search, including retries, with a watchdog independent of candidate progress. Enforce an aggregate search quota for all resources across workers with atomic admission reservations and protected host and verification capacity. Serialize trials if safe concurrency cannot be established. Test exhaustion safely before use. Terminate and clean up the isolated trial on breach, retain failure evidence and reject the run.

Run candidate code as untrusted in a disposable sandbox with no verifier credentials, network access, hidden labels or write path to evidence, evaluator or deployment. Start each case from a clean image with an empty inherited environment, no inherited handles, host sockets, devices, secrets or shared caches. Allow only verified read-only runtime and current input mounts plus private disposable scratch. Treat outputs as hostile data, validate bounded schemas without execution and restrict and redact retained traces. Expose only the current test features using fresh opaque handles with no split indicators. Keep the handle-to-ID mapping verifier-only. Use identical interfaces across splits and check for membership leakage. The separate verifier records outputs externally and checks them against protected expectations.

Before scoring or comparison the verifier must reconcile each run against its frozen input roster. Reject missing, duplicate or unexpected IDs and invalid dispositions, retaining all discrepancies.

1. Replay the incumbent in an isolated adapter with stable input, output, checkpoint and cancellation semantics. Require a clean pass and a known defect rejected for the expected reason. If the detector cannot distinguish them, stop search.
2. Give the optimizer redacted failure traces and past trial notes. Keep the eligibility list, evaluator, acceptance thresholds, hidden labels and promotion credentials outside its write boundary. Deny the optimizer read access to held-out membership, IDs, inputs, labels and per-case feedback, including logs, tools and shared caches. Deny optimizer access to promotion credentials, including reads, delegation and indirect publishing through tools or helpers. Verify that attempted promotion is refused. Use separate isolated verification and publishing accounts. If any leak or tuning on acceptance outcomes occurs, retire that set and obtain fresh independent cases. Ring-fence verification funds outside trial access. Before admission atomically reserve an enforceable worst-case spend cap for the trial and its retries from remaining search funds. Enforce it externally before each billable action across concurrent workers, accounting for outstanding charges. Release unused reservations only after settlement. Reject unbounded costs or unavailable enforcement. Stop on a hard failure, exhausted limit or no remaining affordable trial.
3. Append every attempt, including errors, retries and excluded candidates. Compare feasible runs on cost, quality and elapsed time with repeats. Remove dominated candidates only within comparable workloads. Let the owner choose trade-offs under predeclared constraints.
4. Have an independent verifier replay the frozen winner on untouched cases and check downstream joins. Block acceptance and reuse unless the independent replay covers the full untouched roster, meets every predeclared quality and slice threshold and passes all hard checks including downstream joins for the exact frozen combination. Full coverage permits errors within approved tolerances. Missing or inconclusive evidence holds the decision. A new domain, changed parser or altered question invalidates the corresponding evidence. Requalify affected dependents before reuse. Roll back by restoring compatible bindings and reconciling committed effects before replay.

Example — a classifier returns 98 correct answers from 98 distinct eligible cases attempted after dropping two hard inputs. A baseline returned 99 correct from 100. With complete coverage required, reject the candidate before comparing prices. Log two omissions with unknown identities until the verifier compares authenticated attempted IDs against the required roster. Record only verified missing IDs in restricted evidence.

Adapted from [bounded pilots in Olickel’s talk](https://ai.engineer/talks/Fa3hQVIKShw-just-in-time-ontologies-what-cheap-intelligence). These controls apply across runtimes.
