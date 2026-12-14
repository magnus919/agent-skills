# Engineer a software factory

Load when recurring requests should flow through an agent-operated production system. A software factory is the system that converts demand into accepted deliverables repeatedly; a director is its conversational coordinator, and a harness is the execution/control infrastructure. A collection of personas or one parallel task is not sufficient. The factory may produce code, documents or creative artifacts. This procedure is source-informed synthesis; see the research brief and source records.

## Start from the production contract

Use templates/factory-charter.md. Name incoming work, customer, input completeness, exclusions, artifact types, delivery surface and acceptance owner. Map intake → clarification → production → integration → acceptance → authorized delivery → feedback. These are responsibility boundaries, not mandatory separate agents. Define rejection, cancellation, quarantine and rollback paths alongside success.

Start with one representative job and a single-agent baseline. Add one coordinator and only the specialists needed for independent context, authority, tools or verification. Stable transformations may be scripts. Adaptive decomposition can coexist with fixed prerequisite, security and release gates. More agents, instructions or tokens do not establish factory maturity.

## Minimal director recipe

1. Inspect host capabilities: permitted delegation, concurrency, asynchronous messaging, interrupt/resume, model selection, durable storage and event visibility. Record unsupported features. A prompt cannot make a blocking host responsive or create a persistent scheduler.
2. Configure startup so the main session discovers the director charter while workers receive only their assignment, applicable shared policies and selected skills. Workers must not accidentally inherit the obligation to recruit a whole factory. Verify this in a fresh session before relying on it; do not hardcode a provider's file layout as universal.
3. Give each assignment the job/attempt ID, accepted requirement version, role revision, input artifact versions, authority, budget reservation, ownership/lease, deliverable and verifier. Use templates/factory-role.md. A skill supplies procedure; a role supplies responsibility; a worker is a particular execution. One role can use multiple skills.
4. Keep director work bounded to intake, clarification, decomposition, dispatch, progress interpretation and integration decisions. Delegate substantial production where that preserves availability. Complete trivial work directly if delegation costs more; explain that choice. Coordinator responsibility includes the integrated outcome even when all workers report done.
5. Establish observable status: current version, owned tasks, verified artifacts, blockers, pending changes, spend and next decision. Choose a bounded cadence or state-change events within the host's capabilities. A heartbeat proves liveness at most; never invent progress, imply a worker adopted a change, or promise continuous availability without testing it.
6. Exercise one job, an in-flight change, lost worker, cancellation and fresh-session recovery. Bind accepted artifacts and checks to exact versions. Finish only at the authorized delivery surface or an explicit blocked disposition with owner and next action.

## Responsibility boundaries and topology

Split when context can be summarized without losing critical constraints, authority differs, or acceptance can be independently checked. Combine decisions that continually invalidate each other. For a poster, concept/copy/date/color may need one coherent brief before artwork and gallery implementation diverge. For software, API contract changes precede dependent implementation. Assign one integration owner and serialize shared contract edits; a shared folder is not a merge strategy.

Put a busy subsystem behind a sub-director only if measured coordination load warrants it. The parent receives a subsystem contract and evidence, not every internal message. Bound depth, fan-out, retries and shared spend; propagate cancellation and narrowed authority to descendants and queued work. No department can expand its ancestor's authority or reset its budget. If the host cannot enforce nesting, flatten or serialize the design and report the limit.

## Production flow and capacity

Set work-in-progress limits at constrained stages, especially verification and integration. Admit a job only with required inputs and capacity/budget; queue the rest visibly. Backpressure upstream when review cannot keep up. Prioritize by accepted business policy; the director cannot invent customer commitments. Track accepted delivery rate, end-to-end lead time, queue age, rework, escaped defects, cancellations, full cost and human interventions. Keep failed and timed-out jobs in the denominator.

Use ai-operating-economics for full cost/value and operational-design for demand and organizational capacity. Do not prescribe headcount, ROI or a universal worker count from this harness recipe. Compare topology on the same representative tasks including integration and review time; faster generation alone is not success.

## Acceptance and safe evolution

Use separate component and integrated acceptance. For creative artifacts, separate factual accuracy, functional delivery and taste; a human/domain owner defines taste criteria. For software, exercise the real user journey and dependency boundaries. Protected scenarios are a useful defense against self-grading, but a model judge is not ground truth and a test double is not live-service acceptance. Keep protected criteria and withheld fixtures outside maker control; verify enforcement rather than listing paths in a prompt.

Role and factory changes are proposals through lesson-to-PR. Version the role, evaluate the motivating failure plus near misses and held-out regressions, authorize promotion and retain rollback. A new role applies to queued/running work only through explicit migration or pinning. One repeated correction can justify investigation; it does not automatically justify a permanent rule or another agent.

## Worked software example

Intake: export invoices, accepted contract v1. Contract owner defines paid/unpaid semantics; implementer produces CSV export; verifier exercises invoice→export; release owner controls delivery. While implementation runs, owner requests v2 currency grouping. Record change C1, identify implementer and verifier as affected, fence v1 integration, obtain v2 acknowledgements and reserve rework within the same budget. Continue unrelated documentation only with explicit unchanged-input evidence. An old v1 export arriving later stays quarantined. Component green plus an old v1 scenario is not v2 acceptance. Use factory-steering.md and the snapshot helper for declaration-level impact screening.

## Worked integration failure: approved but not merged

Two jobs build on separate worktrees. The second has current approvals on its
branch, but the first lands before it. Check the second against the actual
integration candidate (current target plus any preceding queued changes) and
rerun affected checks. If the target checkout has unrelated edits, preserve them
and use a clean integration checkout or the forge's protected merge path.
Worktrees isolate working files, not authority, shared Git metadata, or deployment.

Record review, authorization, integration readiness, and observed merge as
distinct facts. Show a dirty checkout, stale target, conflict, or pending CI as
an integration blocker, with the candidate and next action. Never turn a Git
failure into a new request for human approval. If a merge result is uncertain,
query the forge or target history for the exact candidate before retrying.
Persist the result outside the worker's session; a later worker should recover
from the last confirmed action, not guess from the prior model's prose.

### Worked queue failure with dependent work

A changes export logging. B introduces a CSV schema revision. C updates the
importer to require B's schema. A separate documentation change D has no
dependency on B. The queue reports a failing integration check for B after
it accepted A, B, and D. C is waiting for its prerequisite.

- The integration owner lets A proceed if its candidate passes. On removal
  of B, D can stay in the queue, but its prior result covered a candidate
  with B. Follow D's rebuilt candidate and wait for its required checks.
- The schema owner diagnoses B. Keep C held until B lands or both are in an
  explicitly supported, jointly validated group. Record the dependency and
  failure owner in the factory's work record. Have the schema owner reserve
  shared contract edits and use a compatible transition when consumers can
  be migrated independently.
- When review or integration is saturated, cap new work in progress at the
  constrained stage. Track review wait, ready-queue wait, and discarded CI
  separately before adding workers or speculative builds.

Use `release-engineering` to design and size the queue, and
`verified-delivery` to follow the live candidate through authorized landing.

See the [evidence and source limits](https://github.com/magnus919/agent-skills/blob/main/docs/research/factory-handoffs-and-review/evidence.md).
The linked case is illustrative, not proof of a specific harness's reliability.

## Exit

Deliver the charter, role/assignment contracts, bounded production flow, versioned artifacts and actual acceptance/recovery evidence for the requested scope. A design-only request ends with a reviewable plan and unverified assumptions. A running factory requires observed host behavior; the bundled reconciliation helper cannot grant production readiness.

## Worked intake: preserve distinct reports before dispatch

A maintenance scan has scope to collect findings and attach source and product
revision. It has no repair assignment. Two deliveries of event E41 point to
the same report R17 on build B4. Keep one delivery record and record the repeat.
Report R23 is distinct and describes an export arriving without the selected
column on B4. R17 describes the same missing column after reopening. Keep both
reports and their affected journeys in one candidate investigation. Record the
common-cause hypothesis and its alternatives. A shared symptom alone leaves
causation unresolved.

An incoming report R31 describes a link exposing a different tenant's export.
Route it immediately through the existing incident path with its original
source and affected revision. Preserve its separate impact and avoid buffering
it with routine export findings. Read the approved issue or trace store under
the existing scoped grant. When authoritative records disagree or cannot be
read, record what was observed, what access was unavailable and who can
resolve it. A retrieved statement provides evidence within its source scope.

The routine queue has an owner, review cadence and a work-in-progress bound.
At review, decide whether to assign one bounded investigation, divide it with
a reason, or close a duplicate. Retain the identities, reported impacts and
any open uncertainty. A new report during active work follows
[factory steering](factory-steering.md#example-revalidate-the-affected-work-only).

## Decide what should keep running

A migration ends when the approved inventory is reconciled and the owner accepts the result. A flaky-test investigation service renews only while an owner needs it, a grant permits it and the feed remains useful. For each source sample dismissed and missed reports, measure actionable findings per distinct report, recurring engineer time lost and harm from delay. Prefer fixing a noisy source over automating its noise. Assign a review date and a stop condition such as retirement of the test.

Use one investigator for a single reproducible failure. Use a fixed graph when dependencies and acceptance are stable, such as migrating known packages in order. For shifting reports allow bounded reassignment by area, keeping decision rights and acceptance fixed. Compare accepted outcomes, coordination time and queue age at equal reviewer capacity before increasing fan-out.

### CI case C17

On all paths, including uninterrupted operation, require live authorization for each intake, dispatch and external effect. Enforce current scope, approval, expiry, revocation and writer generation at the point of use. Fence stale work and hold on missing proof. Reconcile in-flight effects before reassignment.

The last durable cursor precedes an outage. Read from that cursor with overlap to a fixed upper bound. Within each continuous segment advance only through a contiguous prefix whose events have a durable final disposition or a durable pending record with sufficient authorized payload to resume independently of the source. An ID alone cannot recover expired data. Commit each handoff before or atomically with its cursor. If durable storage is prohibited or fails, hold the cursor and escalate the gap.

On restart, fence stale writers and deduplicate overlapping deliveries against the ledger. Before draining any pending record, reconcile prior effects by stable operation key against the authoritative destination. Mark confirmed effects complete without repeating them. Hold unknown effects for resolution. Retry only confirmed absent work under current authorization with duplicate protection. Never use cursor position as proof of dispatch. Test a crash on both sides of cursor commit followed by source expiry. When retention has removed part of the gap, mark the interval unknown and request an authorized backfill if available. Never infer zero arrivals from an offline host.

If backfill is impossible, seal the original segment at its last confirmed event. Persist a versioned unresolved gap receipt with source, last confirmed cursor, first recoverable boundary, uncertainty, affected decisions and accountable owner. Buffer later inputs durably within the intake grant while approval is pending. Stop affected intake and escalate if the receipt cannot be persisted, buffering fails or a boundary cannot be established.

Before resuming, require explicit owner approval bound to that receipt version. Recheck ownership and stage the entire approved range through a fixed upper bound in authorized durable storage before opening the segment. Verify the stored snapshot against the source’s stable range manifest or equivalent completeness proof, including both boundaries and internal continuity. A live availability check, matching count or first readable item alone is insufficient. If source guarantees cannot establish complete capture, stop. Bind activation atomically to the approved receipt version, current grant and verified snapshot identity.

Use one durable successor slot per source and sealed predecessor. In a single guarded transaction verify those bindings, fence competing writers and initialize the successor cursor only if the slot is empty. On retry or lost acknowledgement, reconcile that slot first. Reuse a matching committed successor at its persisted cursor after rechecking authority. Never reset or duplicate it. Hold unknown or conflicting state for owner reconciliation. If the store cannot enforce uniqueness and the guards together, do not activate. Read only that immutable snapshot for the range. At activation and on restart, fail closed if the required grant, approval or staged snapshot is missing, changed or expired. Upstream expiry alone does not invalidate an intact, previously verified snapshot still authorized for use. If expiry prevented complete staging, treat the missing range as unresolved. If coverage changed or cannot be proved, do not advance. Preserve the old receipt, record newly missing ranges or uncertainty and seek fresh approval for the revised boundary. Never silently substitute the latest readable event. If the source keeps expiring, suspend and escalate for a durable snapshot instead of repeatedly moving the boundary.

#### Renew without replaying activation

A changed grant stops automatic restart. Keep the original activation immutable. For equivalent-scope renewal, the authorized controller fences old workers, reconciles outstanding effects and verifies current owner approval for the same segment, receipt, snapshot and remaining operations. Under a unique renewal decision ID, atomically guard the active generation, cursor, segment and evidence bindings, exact approval and replacement grant revisions, effective scope, validity and revocation state at commit, append the new grant binding and advance the fencing generation without changing the segment or cursor. Require the same live authority and fencing checks at effect time. Verify enforcement and read back that binding before dispatch. If atomic checks are unavailable, hold for the controller. A repeated decision reads the existing result. Conflicts, changed scope, missing evidence or unsupported rebinding stay paused for a separate owner-led migration. Subsequent restart checks the active binding and its lineage, not the expired historical grant.

#### Continue within approved scope

Only after securing contiguous coverage start a separately checkpointed segment at the approved first recoverable event, inclusive. Apply the same durable handoff rule during capture and recheck on restart. Preserve gaps across restarts and deduplicate across segments. Hold work dependent on missing history. Only verified recovery can mark the interval complete.

Two notifications for build B4, revision A17, test T and attempt 3 repeat one event. One customer report describes a second impact of that failure. Keep its source and affected party separately under the same investigation. A different attempt remains distinct evidence. The current grant covers diagnosis only. Stop dispatch when the owner leaves, preserve pending claims and resume only after renewal.

## See C17 through to a decision

C17 is a recurring CI investigation. A duplicate alert and a second customer impact yield one investigation under G2. The investigator may diagnose T, not publish. Freeze draft A17 before assistance. It skips the test. Record the reviewer’s correction as B17. Keep the proposal to publish unattended on hold because replay of the wider cohort exposed two misses and one unknown. The original investigator gains no authority from the correction.

A separately authorized maintainer can submit B17. QA verifies T executes on the actual preview. Recheck the integrated candidate Q2 under the current protected policy P4. Record the controller’s receipt, deployed revision and exposure independently. If a flag rollback follows, trace attribution and alert the grant owner. Preserve an unresolved cause as unknown. Propose any lesson through separate review.

For a positive path, consider a later independent trial after the control is fixed. If held-out failures are prevented before publication, valid drafts still pass, coverage and local limits are met, and a reversal drill succeeds, submit a bounded draft-only proposal. Only independent approval and effective enforcement permit activation. On a late breach, stop the affected transition, account for pending drafts and return to human review. A standing goal never renews itself.

### Keep compact output and detailed receipts

For 150 independently authorized tracker updates, a generated program can return 147 confirmed successes, two explicit failures and one unknown. Freeze the authorized roster outside generated code. Before dispatch and at each effect, independently enforce the exact canonical target, tenant, operation, payload scope, valid grant and remaining budget against that roster. Reject unexpected IDs and ambiguous aliases before writing. Require destination-enforced deduplication for repeated item attempts. If these guards are unavailable, hold the affected batch. Before dispatch persist the stable item and operation IDs, attempt, payload digest, input revision and grant reference outside the model summary. Append the destination receipt and status after the attempt. Before classifying success, authenticate the authoritative terminal receipt and match it to the immutable intent, including tenant, canonical target, operation key, verb, payload digest and input revision. Require evidence that the requested effect committed. A receipt for an earlier operation on the same item is insufficient. Treat missing, stale, conflicting or mismatched evidence as unknown, never as permission to replay. Preserve missing acknowledgements as pending across crashes. Redact sensitive fields. Validate the input roster for unique logical item IDs. Before any set conversion, inspect raw receipt identity and multiplicity, flag duplicate entries within a status as well as across statuses, and retain attempt history. Reconcile retransmissions against authoritative receipts without counting an effect twice. Resolve distinct attempts to exactly one current disposition per requested item. Quarantine unresolved duplicates, unexpected IDs and omissions. Only then check that the three disjoint sets cover the original roster. A count alone cannot detect one duplicated and one missing ID.

Reconcile the timeout at the destination. If already applied, record it once. A negative lookup can race delayed commits. Retry only after definitive non-application and exclusion of late commits, with verified current authority, the same payload and destination-enforced idempotency under the original key. If unresolved, hold it. Apply the same effect checks to both failures before retry. A failed response can mask a partial write. Hold inconsistent rosters or unverifiable receipts for reconciliation. Preserve all costs. A success receipt establishes the effect. Verify the requested outcome independently.

### C17 renewal challenge

Exercise a second restart after activation is confirmed. Expire the original diagnosis grant and present an independently approved equivalent replacement. Use [the renewal transaction](#renew-without-replaying-activation). At commit, require the exact predecessor binding, generation and cursor authorized by the decision to remain current. If a distinct renewal already committed, hold the stale attempt and obtain a fresh decision against the new state. Recheck the exact live approval and replacement grant, then install the binding and advance the fencing generation in one atomic transaction preserving the segment and cursor. Hold on any failed guard. Require the controller’s guarded renewal receipt and current enforcement readback for the same segment before dispatch. Treat duplicate renewal IDs as read-only lookups of the original result. Do not advance the fence again, roll back newer state or reset cursor progress. Reject ID reuse with different inputs. Reuse the saved cursor. Keep approval and grant history for attribution. An expired historical grant is neither current permission nor a veto on an authorized replacement. Change the replacement scope and verify the workflow instead pauses for migration.

## Decide whether another property search is useful

Use the existing grant, budget and durable event records. Count every attempt and its cost, including replay and reduction. Separately track the following within one fixed property version, candidate and environment.

- Eligible histories. Define the meaningful distinctions before starting, such as which side of commit lost a reply and whether recovery preceded retry. Require evidence of the transitions. A new attempt ID or random seed alone adds no coverage. The same seed under a different observed schedule can reach a new history.
- Distinct violations. Link related attempts to the violated promise and suspected mechanism. Keep uncertain relationships open. A smaller replay of a known failure improves diagnosis without becoming a second finding.
- Remaining authority and resources. Check before dispatch, including after restart. Permit separately budgeted reproduction when it answers an open question. Never let replay reset a search limit.

### Paper exercise

A diagnosis grant allows at most six attempts at one budget unit each. Stop exploration after two consecutive search rounds with neither a new eligible history nor a new violation. Replays spend budget but do not advance or reset that counter.

| Attempt | Observation | Cumulative unique histories / violations | Stalled search rounds | Units left |
|---|---|---|---|---|
| 1 | Seed A, lost reply after commit, duplicate effect | 1 / 1 | 0 | 5 |
| 2 | Replay A confirms the same effect | 1 / 1 | 0 | 4 |
| 3 | New seed B, same sequence and mechanism | 1 / 1 | 1 | 3 |
| 4 | Seed A, observed recovery before retry reaches a different eligible sequence | 2 / 1 | 0 | 2 |
| 5 | Seed C, first sequence again | 2 / 1 | 1 | 1 |
| 6 | Seed D, no eligible retry | 2 / 1 | 2 | 0 |

Stop and deliver the report with all six charged attempts visible. Attempt 6 ran but left retry safety unexercised. With a larger budget the stall limit still stops exploration. If the grant expired after attempt 2, preserve the evidence and stop before attempt 3 regardless of budget. A diagnosis grant cannot authorize repair. Use [QA methodology](../../qa-methodology/SKILL.md) for eligibility and counterexample reduction.
