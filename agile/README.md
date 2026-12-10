# Agile

Plan, coach, and deliver software in small increments that give teams and customers enough evidence to decide what to do next.

## Why Install This Skill

When everything is called Agile, it can be hard to tell whether a change in process will help. This skill helps you choose practices for the work you have, launch or reset a team, and turn slow delivery or weak feedback into a problem the team can investigate.

Use it to turn a fixed date and changing scope into concrete release options, build a retrospective that leads to an owned experiment, or get a decision about a dependency that keeps several teams waiting.

## What You Get

| Resource | What it provides |
|---|---|
| `references/` | The four values and twelve principles, method selection, Scrum, Lean delivery, Extreme Programming, AI-assisted pods, planning, engineering practices, coaching, retrospectives, cross-team delivery, and worked scenarios |
| `templates/` | Delivery approach decision, AI-assisted pod trial, team charter, slice brief, adaptive plan, review, retrospective, coaching experiment, dependency agreement, and a sample snapshot |
| `scripts/` | A read-only delivery snapshot calculator and its tests |
| `evals/` | Output-quality scenarios and review examples |

## Quick Start

Ask your agent to “Use agile to help us replan a fixed-date release after scope grew and two items were blocked.”

From the skill directory, try the calculator:

```sh
python3 scripts/delivery_snapshot.py templates/delivery-snapshot.json
```

The example reports three slices added, three completed, and seven remaining. At two slices per week, the example needs four whole weeks to finish.

## Triggers

- Choose among Scrum, Kanban, Lean delivery, Shape Up, Extreme Programming, and hybrid approaches.
- Design a human-led team using AI and decide how to coordinate, review, and learn.
- Start or reset a team, make progress visible, or decide what a release can include.
- Coach a team, facilitate a retrospective, or coordinate cross-team delivery.

## Requirements

The guides and templates require no tools or credentials. The optional calculator requires Python 3.10 or later.
