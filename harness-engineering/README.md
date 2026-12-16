# Harness Engineering

Make agents easier to start, constrain, verify, recover, and improve.

## Why Install This Skill

An agent can write plausible code and still forget progress, use the wrong tools,
or call unfinished work complete. This skill helps find where execution breaks
and change the environment around the model with evidence.

It covers new harnesses and existing ones: small repository setups, custom
runtimes, session continuity, verification, and bounded autonomous loops. For
software factories, it connects recurring requests to specialist production,
integrated acceptance, delivery and controlled improvement. It
builds on WalkingLabs' Harness Creator and course, with clearer evidence limits
and safe local tooling. Structural audits help discovery; real task comparisons
are still needed to establish improvement.

Turn sanitized observations into a small reviewed patch with an explicit release
decision and recurrence check; personal context stays out of shared procedures.

For agents with consequential tools, it also addresses protected supervision: who
can change controls, how to verify they are active, and when work must stop.

Design agents that can release runtime resources during long waits and resume
from durable events. The Infinity case study explains the architecture, recovery
gaps, and limits of high-concurrency claims, with a decision record for your own
runtime. A worked coding task follows configuration reconstruction, a long CI
wait, restart, client reconnection and reviewed integration. Tool-service contracts
also distinguish host file handlers from command sandboxes, authenticate local
callers and check trust before activating project-defined processes.

The [DeerFlow case study](references/deerflow-case-study.md) shows when to give
research its own execution loop rather than another prompt for a general agent.

## What You Get

Business-policy placement guidance that separates explanations, eligibility, and command authority.

| Contents | Provides |
|---|---|
| `SKILL.md` | Design, diagnosis, implementation, and improvement workflow |
| `references/` | Design procedures, worked use cases, catalog handoffs, source coverage, and conditional System One integration evidence |
| `templates/` | Project instructions, state, handoff, decision placement, tool, bulk-result, experiment contracts and factory reconciliation records |
| `scripts/harness.py` | Audit with optional HTML, preview-first scaffold, explicit check runner |
| `scripts/factory.py` | Read-only screening for changed requirements, transitive impact, missing acknowledgement, stale artifacts and declared budgets |
| `scripts/contracts.py` | State/graph/run declaration checks and compatible-run comparison |
| `scripts/decision_examples.py` | Offline synthetic typed-decision examples for selection, action, and review boundaries |
| `scripts/test_*.py` | Safety, near-miss, and evidence-boundary regression tests |
| [Workflow delivery example](references/workflow-delivery.md) | Inspect how a streaming workflow selects the reply and verifies delivery |
| `evals/` | Representative output-quality cases and rubric challenge examples |

Run records keep an aggregate human-intervention count by default. When an
evaluation question needs more detail, the guidance defines an optional typed,
privacy-bounded event record; it does not capture message text or infer success
from a lower count.

## Quick Start

From the installed skill directory, audit a project:

```sh
python3 scripts/harness.py audit --target /path/to/project
python3 scripts/harness.py scaffold --target /path/to/project
```

The first command prints JSON findings with behavior marked `not_assessed`.
The second previews files to create or skip. Add `--apply` to create missing files;
existing files are preserved. No API key is required.

To inspect a worked factory snapshot without starting workers:

```sh
python3 scripts/factory.py --snapshot templates/factory-snapshot.json
```

It flags `contract`, `export` and `verify` for disposition; `docs` remains a
candidate for review. Acceptance and real runtime behavior are not assessed.

To view offline synthetic typed-decision examples:

```sh
python3 scripts/decision_examples.py selection --json
```

Ask your agent: "Diagnose why this agent declares completion too soon," "Design
a durable runtime around these tools," or "Compare this harness change on the
same tasks." For a large integration catalog, ask it to expose tool prerequisites
and dependency order; for oversized outputs, ask for an authorized artifact handle
with provenance, completeness and recovery terms. It selects the relevant
procedure and supporting templates. Small stable catalogs may use a static index.

## Triggers

- Check a multi-change feature against its actual combined deployment.
- Test whether a validator can discover omissions without inheriting the implementation transcript.
- Verify state recovery after a crash between publication and acknowledgment.
- Decide when a cheap change check can safely skip an investigation and how to recover lost history.
- An agent loses state, drifts in scope, or claims completion too soon.
- You want to build, audit, simplify, or improve a harness.
- You need tools, context, checkpoints, verification, or recovery around a model.
- You want a bounded autonomous loop or coordinated agent workflow.
- You are building a software factory with a director, specialist roles, recurring intake, or changes to running work.
- Parallel workers drift from shared contracts, or need enforceable protection for governing rules.

## Requirements

Python 3.10+ for bundled scripts. Project-specific tools are required only for
checks you explicitly choose to execute. No provider dependency is bundled.
