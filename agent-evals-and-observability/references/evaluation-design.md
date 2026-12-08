# Evaluation Design

Write a task contract: inputs and context, permitted tools and permissions, expected outcome, prohibited outcomes, environment assumptions, and observable completion evidence. Add a trajectory contract when the path matters: eligible tool selection and arguments, authorization checks, state transitions, grounding sources, recovery behavior, stopping/escalation, and permitted side effects.

Select evidence rather than requiring every evaluation type:

| Evidence | Useful when | Boundary |
|---|---|---|
| Unit | A prompt formatter, tool adapter, parser, or guard can be isolated | Does not establish integration behavior |
| Component | Router, retriever, policy layer, or tool boundary interacts internally | May hide production environment behavior |
| Scenario | A complete task must run under controlled conditions | Results depend on fixture fidelity |
| Regression | A known behavior or escaped failure must remain protected | Cannot cover unknown failures |
| Adversarial | Misuse, injection, unsafe actions, or leakage are plausible | Challenge coverage is never exhaustive |
| Online | Distribution shift, service variability, or user outcomes matter | Confounding and consent constrain interpretation |
| Human review | Domain or subjective criteria cannot be directly automated | Review remains rubric- and context-sensitive |

Use synthetic, curated, replayed-production, adversarial, and regression cases as distinct declared sources. Choose a mix based on task harm, reversibility, novelty, external side effects, and availability of valid evidence.


For recurring workflow corrections, use
[corrections to evaluation cases](corrections-to-evals.md) to build an
authorized, independently labeled roster and qualify its rubric.

## Compare successive changes to a codebase

Use a sequence of dependent requirements when a workflow's first implementation
can make its next change easier or harder. Freeze the starting revision,
checkpoint order, protected acceptance checks, tools, environment, and budget
before comparing workflows. Reveal requirements one at a time. Declare whether
conversation or other memory persists, and apply the same policy to both arms.

Give each arm an isolated workspace. Capture its output revision or content
receipt after each step and verify the next pre-edit snapshot against that receipt.
Keep the arm's own changes even when an earlier checkpoint fails. A fresh
session may reopen that workspace. Giving each step a reference implementation
instead measures independent tasks. Retain the expected checkpoint roster when
a run is interrupted and report any unobserved checks explicitly.

Use separate records for current-feature tests, preserved-contract regressions,
rework, elapsed time, and structural diagnostics. Record the reason when a new
requirement supersedes an older one. Bind grader results to the exact artifact
exercised. If only the latest checks ran, cumulative acceptance is unresolved.
Restrict grader definitions and withheld test material to the verification side.
In a comparative trial, pair identical chains and use chains as the units of
analysis. Checkpoints within a chain share their history.

See the [worked invoice-export evaluation](sequential-coding-example.md) for a
passing chain, a current-feature pass with a prior regression, and a reset.

## Compare software review configurations

For a model or reviewer-topology comparison, reuse the same pinned candidate
diffs, target revision, issue/spec, accessible context and budget envelope.
Use independently adjudicated defects, known-good cases, and executable
verification where feasible. A withheld defect roster is an oracle, not review
context. Keep existing required lanes and permissions unchanged.

Report unique confirmed findings and known consequential misses by class;
separate invalid, duplicate and out-of-scope findings. Then verify whether the
repaired candidate fixes the issue without regressions. Track reviewer and repair
cost, human triage, latency and unresolved runs; keep failed attempts in the
denominator for cost per accepted change. Comment count and agreement are not
defect recall. A cheaper pass is not a gain if it transfers work to human triage.

See the [factory handoffs evidence ledger](https://github.com/magnus919/agent-skills/blob/main/docs/research/factory-handoffs-and-review/evidence.md)
for field and benchmark results and their limits; it does not justify a universal
reviewer count or replace existing release gates.
