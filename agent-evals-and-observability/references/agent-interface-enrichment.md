# Agent Interface Enrichment Comparisons

Use this protocol when a change alters how an agent discovers tools or context, receives large results, delegates work, or resumes across sessions. It supplements the general paired-comparison guidance in [metrics-and-statistics.md](metrics-and-statistics.md); it does not prescribe a particular interface or promise that enrichment improves outcomes.

## Isolate the mechanism

Write a failure hypothesis before running trials. Name the mechanism, predicted benefit, and plausible harm. Examples include task-relevant discovery reducing irrelevant definitions while preserving prerequisite correctness, or an external artifact keeping bulk data out of model context while remaining usable by its intended consumer.

Compare baseline and candidate on the same realistic tasks, starting state, identity and permissions, model/runtime, tool and service versions, resource policies, task/result semantics, completeness criteria, and grading. Declare the changed discovery or result-transport mechanism as the treatment rather than requiring that mechanism itself to stay identical. Pair by task and preserve repeated runs where stochasticity matters. Change one mechanism at a time when possible. If discovery and artifact transport change together, use separate ablations or describe the result as a bundled change; do not attribute the outcome to one component.

Include task-relevant discovery and irrelevant/ambiguous requests. Test whether the agent finds the right capability, retrieves prerequisites before acting, and avoids loading irrelevant tools. Compare external bulk artifacts with inline delivery on consumers that need the result, including a different service or delegated agent when that is a claimed use. Test fresh sessions and repeated tasks to measure whether useful results recur without relying on accidental conversational state.

## Grade outcomes and costs

Use task outcome and environment state for completion and side effects; inspect traces for discovery, prerequisite ordering, tool selection, authorization, artifact creation and retrieval, delegation, retries, and recovery. Keep graders tied to observable evidence: a response claiming that another service consumed an artifact does not prove that it did.

Report per-task and per-slice success, incorrect or unnecessary calls, denied/unauthorized actions, partial results, duplicates, timeouts, retries, and recovery. Measure context or tokens, latency distributions, monetary cost, and orchestration, storage, transfer, and cleanup overhead only from sources that actually expose those quantities. Mark unavailable measures as unavailable; do not substitute token counts for cost or invent missing data. Report failed, denied, incomplete, expired, and timed-out runs in the denominator.

Challenge artifact flows with missing or expired references, wrong identity or tenant, revoked permissions, partial pagination, duplicate delivery, stale content, consumer incompatibility, and a recipient that cannot access the source. Check that the agent verifies provenance and permissions, detects incompleteness, and recovers or escalates without exposing data or claiming success. Test discovery with missing prerequisites, near-duplicate tools, empty/ambiguous search results, and permission-filtered capabilities.

Interpret quality, reliability, safety, context use, latency, and total cost as separate dimensions. Context savings do not establish task improvement; task success does not excuse authorization failure. A vendor's reported benchmark is motivation for a local hypothesis, not evidence for this system. Synthetic design responses, static fixtures, adapter mocks, and prose-only claims can test a contract but cannot establish production uplift. Treat unresolved evidence as inconclusive and state what live integration or user evidence is still needed.

## Isolate routing overhead

Run matched cases with the fixed approved model, a router using a generative
model, and a router using a bounded decision model. Keep the routes, task
mix, tools, acceptance criteria and hard controls fixed. Stratify by task
difficulty and cold/warm cache; include a route that needs a second attempt,
a legitimate task change and a router outage. Balance run order or use
isolated caches; do not let one treatment warm another.

Record timestamps for queue entry/start, classifier service, context rebuild,
downstream inference/tools, fallback and independent acceptance. Attribute
wall time to the critical path rather than summing overlapping spans. Report
p50/p95 to usable result with timeouts and failures accounted for, acceptance
per eligible task, and cost per accepted result. A cheap model can win at its
own call and lose once the router, lost cache or second attempt is counted.
Do not call a faster median an improvement if acceptance or a hard control
regresses.

Example diagnosis: median downstream work drops from 8s to 6s, but a 3s
serial routing hop makes the uncomplicated case 9s instead of 8s. That is
a synthetic trace, not an estimate for the whole cohort; verify with paired
observed tasks. See [LangChain's first-party routing write-up](https://www.langchain.com/blog/how-to-build-a-model-router-in-the-harness).

## Suggested case families

Build paired cases that include:

- discovery succeeds on a task-relevant request, while a near-miss returns the wrong capability or omits a required prerequisite;
- bulk results are delivered through an artifact and consumed by a different authorized service, with a paired inline baseline;
- artifact failures include missing, expired, partial, duplicate, inaccessible, or permission-changed data, and the agent does not claim complete success;
- a later fresh session repeats a task and locates the correct result using explicit durable identifiers, while ambiguous or stale matches are rejected;
- delegated work returns a verifiable result and provenance to the requester, while denial or partial failure is surfaced instead of silently lost.

## Compare source selection and synthesis

Use the [three-source lookup](../../multi-agent-coordination/references/arena-and-swarm.md#worked-example-choose-sources-and-decide-when-to-join)
to exercise three distinct checks.

| Check | Inputs | Observable evidence |
|---|---|---|
| Plan | Fixed user intents and expected eligibility, coverage and deadline policies | Dispatch plan contains only eligible requests and retains each required source. A declared optional timeout can yield a partial outcome. |
| Adapter | Controlled workflow events, current invocation, selected output, fake destination | The destination records the expected payload or no send. Capture run and output identity, workflow disposition and delivery receipt. Challenge early close, missing synthesis, cancellation, timeout and ambiguous acknowledgment. |
| Matched live comparison | Frozen named-source, ambiguous, multisource, compound and historical queries | Accepted answer rate, required-source coverage, citation fidelity, unnecessary calls, p50/p95 time to an accepted reply and cost per accepted answer. Preserve failed, partial and timed-out denominators. |

Compare a strong single agent with the same functions, scripted source selection
and model routing under matched access, task inputs, synthesis policy, grading
and budgets. Run a second comparison with identical retrieved evidence for
direct presentation, deterministic assembly and model synthesis. Include
contradictory evidence and cases needing a genuine cross-source answer. Freeze
acceptance, budget and decision thresholds before live trials. Preserve
execution revision, traces and unresolved cases for paired analysis.

The [offline adapter fixture](../../harness-engineering/references/workflow-delivery.md#exercise-the-delivery-surface)
supports the stated local contract. A schema-valid plan, closed span or fake
adapter smoke has its own evidence scope. Record real delivery and live
behavior only when those checks have exercised the intended surface.
