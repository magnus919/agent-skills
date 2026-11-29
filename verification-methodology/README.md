# Verification Methodology

Replace completion claims with a disciplined evidence trail that shows what was checked, what passed, and what remains uncertain.

## Why Install This Skill

Replace completion claims with a disciplined evidence trail that shows what was checked, what passed, and what remains uncertain. It preserves a practical method, local reference material, and reusable templates so an agent can do more than produce a generic answer.

Use it when the work needs a repeatable process and an inspectable result. For a migration or rewrite, it helps you decide what a comparison with the incumbent proves, even when production behavior changes or a shared dependency returns variable results. It is portable across Agent Skills-compatible clients and does not require a profile system or a particular task orchestrator.

## What You Get

| Path | What it provides |
|---|---|
| `SKILL.md` | Trigger conditions, workflow, and guidance for loading deeper resources. |
| `references/` | Evidence standards, criteria assessment, a worked live-reference comparison, and a verdict template. |
| `evals/evals.json` | Cases for source selection, evidence tied to the candidate, and decisions based on replay or shadow comparisons. |

## Quick Start

Define the criteria, collect evidence from the requested source before any substitute, and produce a verdict using `references/verdict-template.md`.

Install or expose this directory using your agent's standard Agent Skills loading mechanism, then ask for work that matches the triggers below.

## Triggers

- Verify work against explicit criteria using direct, source-faithful evidence, reproducible checks, and clear verdicts. Use before declaring an artifact, implementation, or claim complete.
- Requests involving the method, deliverables, or review process described in `SKILL.md`.
- Work where a reusable template or reference from this skill would reduce avoidable mistakes.

## Requirements

No runtime dependency.

## Source and maintenance

This skill was extracted from [`magnus919/hermes-profiles`](https://github.com/magnus919/hermes-profiles) at commit [`867a555`](https://github.com/magnus919/hermes-profiles/commit/867a555). The portable methodology was retained; Hermes-specific profile, orchestration, and memory assumptions were removed.

The verdict template records candidate/content and acceptance-contract identity,
executed checks, environments, results, and evidence. Relevant changes supersede
old approval so yesterday's PASS cannot authorize a different delivery candidate.
