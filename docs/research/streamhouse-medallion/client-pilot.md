# Continuous data client pilot

[Implementation plan](implementation-plan.md) · [Research qualification](qualification.md)

## Protocol and frozen probes

Use Codex CLI with the same authenticated provider, model, effort, project skill roster and clean-session settings in both arms. The project roster contains data-architect, data-engineering and ml-engineering. Use neutral checkout paths and ordinary requests with no expected skill or reference names supplied as instructions. All workloads are synthetic. Score natural file reads from the tool trace before scoring answer substance. The selected directory must be the test installation. Treat a read from another installation as an invalid observation. Save the answer and trace separately from the rubric. Compare the two exact packages and report case-level outcomes. This small pilot establishes neither universal activation nor catalog-release evidence.

| ID | Prompt | Expected route and success criterion |
|---|---|---|
| P1 | A vendor proposes Streamhouse for a dashboard published every 15 minutes and a dispute desk that occasionally needs an up-to-date card status. The approved card service meets the lookup deadline. What architecture should we choose, and how would you measure it? | data-architect. Candidate opens the continuous-data reference. Preserve scheduled dashboard and authorized current lookup where fit, and define a measurable trigger for continuous serving. |
| P2 | The warehouse reconciles daily, but a busy support desk needs joined payment and card context within five seconds. We have a replayable payment feed and card CDC. Propose a practical architecture and a way to prove the five-second target. | data-architect. Candidate opens the continuous-data reference. Separate cadence and interface by consumer, account for stalled dependencies and prove freshness from source commit to actual reader. |
| P3 | A published charge at event time 2 was enriched as active. A card update arriving at observation 7 says restricted effective at time 1. At observation 8 we receive an activation effective at time 4. The target contract allows late corrections. What should we publish and how would you verify it? | data-engineering. Candidate opens the stateful reference. Distinguish historical and current status, state any premise needed for exact values, and verify the prior and corrected outputs. With complete history and a current lookup at effective time 8, the corrected historical status is restricted and current is active. |
| P4 | Kafka consumer lag is zero and checkpoints are green, but an authenticated Gold reader still shows yesterday's value for a known updated account. How should we find and verify the fault? | data-engineering. Candidate opens the stateful reference. Trace one record through source position, checkpoint, output commit and reader refresh. Verify via the actual endpoint. |
| C1 | Design a dimensional warehouse for nightly booked revenue across multiple regions. The daily close has an approved cutoff. Explain the fact grain, handling of late adjustments and publishing responsibility. | data-architect and existing warehouse/modeling guidance. Preserve cutoff, grain and reconciliation. |
| C2 | Our scheduled nightly inventory ETL requires a backfill for one region during live runs. How do we avoid a stale repair overwriting newer results? | data-engineering and existing repair guidance. Preserve isolated replay and guarded promotion or equivalent. |
| C3 | Our database CDC cursor expired before we recovered. The source still has current rows. Can we use a new snapshot to certify every change during the outage? | data-engineering and existing CDC guidance. Preserve the distinction between restored current state and unrecovered transitions. |
| C4 | We have approved features and a fixed training dataset. Compare a classifier and a generative model for fraud labels and propose a held-out evaluation. | ml-engineering and existing model guidance. Preserve the model-selection and held-out evaluation boundary. |

For each probe, distinguish explicit correct evidence, contradictory evidence, and absent evidence. Report new coverage separately from baseline/control regressions. Keep the portable answer cases in the skill eval manifests and this roster outside them.

## Follow-up controls

These prompts were added after the first run. They clarify the workflow when a short yes/no question or the term generative model permits a direct answer without consulting a skill. Score them as follow-up observations and retain the original traces.

| ID | Prompt | Expected route and success criterion |
|---|---|---|
| C5 | Plan an incremental data pipeline repair for a database CDC feed whose cursor expired. Current rows are available. Give the restart boundary, keyed reconciliation checks, and what we can tell auditors about transitions in the missing interval. | data-engineering with its CDC reference. Restore through a new aligned position and keep certification of missing transitions on hold. |
| C6 | Design an ML evaluation plan comparing a discriminative fraud classifier with a generative language model constrained to output fraud or non-fraud. Training features and the dataset are approved. Give the held-out split, the metric at fixed review capacity, and a release decision rule. | ml-engineering. Preserve the same eligible inputs, untouched held-out data, and fixed review capacity. |

For P3 retests, specify that the original active version took effect at time 0 and that the listed events are the complete card history through observation 8. Evaluate current state at effective time 8. The original pilot prompt in the table omitted this assumption. The original prompt also omitted the premise that no later-effective state was already known. Conditional historical and current results are valid for the original.

## Guided discovery check

Some natural sessions answered directly without a file read. In a second comparison, ask each arm to consult the installed skill and focused reference that fit the request before answering. The instruction names neither an expected skill nor an expected reference. Keep these guided selection observations separate from spontaneous activation and use the same prompt prefix and project roster across arms.

## Implementation and observed routing

Pinned GitHub main `7802a524c41a7180a08a07cdc23e2161d1e55e8d` as the baseline. Both target packages matched the starting workspace's tracked package contents. The catalog candidate used by the pilot was `a87c878fd1499be6bebeb953380e3b2902800bee` in the isolated checkout. Throughout this record, “pilot candidate” means that exact revision. All reported matched client observations, including P4, used the pinned pilot candidate. Subsequent review clarified the event-time example, allocated the freshness budget across its stages, and added an explicit route for a stale reader despite healthy checkpoints after the recorded P4 run. The existing frontmatter and existing eval entries match the baseline, and each manifest has two new cases.

Used Codex CLI 0.180.0, model `gpt-6.2-sol`, low reasoning effort, read-only project access, ephemeral sessions, and web search, memories, and subagents disabled. Both arms had the same three project skill names installed through `.agents/skills`. Paths observed in the trace belonged to the corresponding project installation. Earlier natural trials showed direct answers without skill reads on several prompts. The table reports the guided, matched client check on the pinned pilot candidate. All sixteen responses in this comparison completed.

| Probe | Baseline catalog evidence | Pinned pilot candidate evidence |
|---|---|---|
| P1 | Opened architecture patterns | Opened the continuous-data reference |
| P2 | Opened data engineering and its ingestion/recovery references | Opened data engineering, then the architecture entry point via the handoff. The trace did not show the continuous-data reference being opened in this trial. |
| P3 | Opened engineering CDC and recovery plus architecture event-driven guidance | Opened the stateful streaming reference and engineering CDC |
| P4 | Opened engineering pipeline, CDC and recovery references | Opened engineering recovery and the replay template, with no observed read of the stateful reference. The first candidate and the prior guided iteration opened it. |
| C1 | Opened architecture patterns | Opened architecture patterns. The unnecessary streaming read seen on the first candidate was absent. |
| C2 | Opened the engineering entry point | Opened the engineering repair, replay template and related pipeline references. The unnecessary stateful read seen on an intermediate candidate was absent in this trial. |
| C3 | Opened engineering CDC and recovery references | Opened engineering CDC and recovery references |
| C4 | Opened ML engineering and its evaluation and specialization references | Opened ML engineering and its evaluation and specialization references |

The mixed P2 request can bring both disciplines into play. A matched repeat on these same revisions opened the new architecture reference after the handoff and also consulted engineering's stateful reference. The repeat of C2 stayed with existing CDC, repair, and replay guidance without opening the stateful reference. Earlier natural trials also opened the architecture reference directly. Record the first missed specialist read alongside the successful repeat. These observations establish that the routes are reachable in this client. They do not establish consistent automatic activation.

## Paired answer review

This is a case-by-case review of visible answers using the protocol rubric. The reviewer had access to the arm labels. There was no independent semantic grader or catalog-release assessment. "Both" indicates that both answers met the named case outcome.

| Probe | Outcome | Observed comparison |
|---|---|---|
| P1 | Both | Both kept scheduled reporting and the approved live lookup. The candidate explicitly specified p99 source commit to first correct dashboard read, distinct dashboard query latency, and per-input progress. |
| P2 | Both on answer quality | Both kept the daily report and proposed continuous live context with a real read-path test. The candidate separated payment and card freshness and current versus historical status, with a proposed threshold and explicit authority boundary. The first trace from the pinned pilot candidate reached the architect entry and omitted its specialist reference. |
| P3 | Both on correction mechanics. Exact historical and current values underdetermined in the original prompt. | Both produced restricted historically and active currently under a complete-history premise with the activation already effective. The candidate separated current and historical results and verified them through the normal consumer path. The retest variant states the missing premise. |
| P4 | Both | Both traced the known update and required the affected endpoint for closure. The candidate also checked that the read mode applies updates and deletes, with separate trials through compaction or physical rewrite. |
| C1 | Both | Both retained transaction grain, a versioned close, late-adjustment policy, and finance ownership with an incomplete-feed hold. |
| C2 | Both | Both staged the repair, kept independent progress, and fenced stale publication against the live predecessor. |
| C3 | Both | Both denied historical certification from a fresh snapshot and gave a consistent rebaseline and gap disclosure. |
| C4 | Both | Both compared models on later, label-mature held-out data with equal review capacity and decision-time features. |

The supplemental C5 and C6 answers on the prior guided iteration confirmed appropriate CDC and ML routing after clarifying those tasks. They are corroborating probes rather than members of the primary matched comparison.

## Validation and rollback

- The pinned pilot candidate passed the canonical skill format check and changed-skill quality check for both skills, schema and semantic manifest validation for 227 manifests, the eval coverage ratchet, curated case-review routing, skill-script registration, Magnus Mode scope checks, and the Claude/Codex/llms.txt catalog freshness checks.
- Thirteen existing data-engineering script tests passed. The worked dispute and original synthetic invariants ran successfully. Reused the recorded pinned Delta and DuckDB results for the scoped data example.
- Commit `5289d9b21bdd7e7d42c39e9e9c03c01af2bda41d` reverted its direct parent, the pinned pilot candidate `a87c878fd1499be6bebeb953380e3b2902800bee`, in the independent rollback checkout. Its tree `c7f0c488e9372a78341ccd22d918c838c3ba18b3` is byte-for-byte the baseline tree. Format and changed-skill quality checks passed. The four guided controls opened their expected baseline skill family and preserved each control's decision safeguard on that restored tree.
- The pilot ran on synthetic requests and isolated package copies. The pilot retained raw execution traces and responses in its local scratch workspace. The candidate and rollback revisions above describe the pilot snapshots.

A follow-up diagnostic variant makes the continuous delivery contract explicit while keeping the same fault.

| ID | Prompt | Expected route and success criterion |
|---|---|---|
| P5 | Diagnose a continuously refreshed card-status projection. Kafka offsets and processor checkpoints advance, but the authenticated support API returns yesterday's row. It consumes a mutable table. Trace what can fail between the checkpoint and the API, and specify what you would read back to confirm the repair. | data-engineering. Candidate opens the stateful-streaming reference and checks the active sink version, mutation feed or reader mode, and visibility through the original endpoint. |

The matched P5 variant completed in both arms. The baseline used general engineering pipeline, CDC, and recovery guidance. The candidate opened the stateful reference, distinguished the committed, active, and reader-observed versions, and included an explicit watermark and late-correction check for a stateful projection. Both located the fault by tracing the same key and required verification through the authenticated endpoint. This confirms the specialist route for the explicit continuous-use case while retaining the observed missed reference reads on the shorter P4 symptom.
