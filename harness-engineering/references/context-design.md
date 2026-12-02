# Design context as a measured information path

## Diagnose the context problem

Separate missing information, irrelevant information, stale information, poor
retrieval affordances, and coherence loss. More tokens fix only some of these.
Inspect what the agent actually loaded and used, not just what files exist.

Measure per phase: input/output tokens (from provider usage when available),
retrieval/tool bytes, repeated reads, startup latency, correction attempts,
compactions/resets, and accepted task outcomes. Character counts are size proxies,
not tokenizer measurements. Record unavailable usage rather than inventing it.

## Choose the operation

| Operation | Use when | Failure to challenge |
|---|---|---|
| Select/JIT retrieve | Large information space, sparse task relevance | Critical source never discovered |
| Write durable notes | Decisions/work must outlive a context | Stale summary mistaken for current fact |
| Compress/compact | Coherent session but growing repeated history | Acceptance/authority lost in summary |
| Reset with structured handoff | Measured loss of coherence persists after compaction | Missing state or expensive rediscovery |
| Isolate work contexts | Independent exploration pollutes parent context | Worker misses required constraints |
| Cache/memoize | Stable context construction repeats | Revision changes without invalidation |

Start with a hybrid: small authoritative map plus on-demand sources. Do not
force resets on a newer model because they helped a previous one. Run long-task
and interruption cases on the actual model/runtime before adopting that cost.

### Compare who controls the working context

Choose among the capabilities the host exposes. A scheduled summary changes
context on a host threshold. Model-triggered compaction lets the model
choose when a supported operation runs. An editable working view also lets
the model choose what to retain, rewrite, offload or restore. Record the
available operation and permissions for each arm. When a capability is
absent, compare the supported alternatives and scope the result.

Keep user-approved intent, permission policy, effect receipts and
checkpoint provenance in the authoritative record. Render the editable
working view from versioned inputs and retain a recovery path to the last
accepted checkpoint. On restart, validate surviving constraints and exact
references against current authority. Reject a stale view or recover it from
the authoritative record before resuming effects. A correct final answer
alone leaves restart and recovery unverified.

The [context ownership exercise](context-ownership-comparison.md) provides a
portable fixture. Route model or serving differences to
[ML engineering](../../ml-engineering/references/specialization-decisions.md).

## Budget design

Set reserves for tool results, acceptance verification, final reporting, and
recovery. Prefer compaction before the reserve is exhausted. Thresholds come from
observed task demands and host behavior; percentages such as 80% are candidate
settings, not standards.

Each bounded block needs: source ID/version, purpose, size, inclusion condition,
priority, truncation flag, and recovery pointer. Never silently truncate authority,
acceptance, or unresolved side effects. Emit an explicit insufficient-context
status when a decisive source cannot fit or cannot be retrieved.

Compress low-value repetition before lossy summarization. Keep decisions,
rejected alternatives that constrain the next step, blockers, source pointers,
candidate revision, and check evidence. Exclude secrets and avoid retaining full
intermediate reasoning by default. Test compaction with questions whose answers
must survive; a fluent summary is not a fidelity check.

## Retrieval and memory

Let metadata narrow the search, then retrieve relevant excerpts with source
pointers. Distinguish no match, access denied, stale index, and conflicting facts.
Use stable identities and versioned memory; derived facts can often be reread from
source. Long-term user preferences need scope and an explicit override path.

Invalidate cached assembled context when policy, files, tools, model settings,
authority, task selection, or relevant state changes. Include these dependencies
in the cache key where possible; a global manual invalidation convention is easy
to forget. Background extraction must not race with current writes; define lease,
version check, and conflict handling rather than assuming extraction always wins.

## Worker handoff

Send goal, accepted contract, necessary sources, authority, ownership, budget,
expected artifact, and escalation conditions. Return conclusions and evidence
references instead of a whole exploration transcript. Isolation has a cost:
missing assumptions and integration work; measure both.

Use [templates/context-budget.md](../templates/context-budget.md). Primary source:
[Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
for JIT retrieval and long-horizon techniques; its examples motivate design choices,
not a universal threshold or a guarantee for this skill.

## Recover intent without broadening scope

After compaction, handover or observed scope drift, follow current authoritative
references from the assigned task through its parent outcome to the project
purpose. Retain the exact accepted version and exclusions at every level. State
how the next action serves the task; treat newly helpful dependencies as scope
proposals. A broad purpose cannot override narrower authority or acceptance.

Use a bounded packet with relevant facts and source pointers rather than reloading
every project file. Challenge the worker's next decision or artifact against the
recovered constraint. Sent, received, adopted and verified remain distinct.
For paths spanning several agents, use multi-agent-coordination's communication
and context procedure; this reference owns the single-agent loading mechanism.

Motivation: [OpenRig video, 18:29–19:43](https://www.youtube.com/watch?v=AL-PQuB2wy0&t=1109s).
This is a proposed mechanism and test obligation, not a reproduced prevention rate.

## Orientation precedes targeted search

If the agent does not recognize a project's existing capability, better keyword
search may not solve the problem. Give startup a broad, shallow map of important
capabilities, owning interfaces, unfinished work and conditional routes to detail.
Keep the map small enough to leave execution/verification reserves. Its boundary
needs an explicit fallback into neighboring maps, current code or an authorized
expert. A search with no match is not proof the capability does not exist.

Before building a new subsystem, inspect the existing architecture/capability
routes and decide whether reuse, completion, extension or replacement fits.
Existing work may be unsuitable; do not turn the check into a blanket reuse rule.
Use stable section locators where the host resolver supports them, retaining
source revision and cache invalidation. Verify renamed/duplicate headings and
missing/denied sources rather than assuming a Markdown anchor is portable.

Exercise the route from actual fresh-session startup, then after compaction.
Distinguish missing knowledge, missing route, failed retrieval and incorrect
application. File existence or a successful link check does not prove discovery.
Multi-agent-coordination owns the shared knowledge/expert directory and team
onboarding contract; this skill owns the loading and resolver implementation.

Motivation: [second OpenRig video, 10:35–15:09](https://www.youtube.com/watch?v=CYRJDTcTKhQ&t=635s)
and [Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
These motivate a candidate design; effectiveness remains a local test question.
