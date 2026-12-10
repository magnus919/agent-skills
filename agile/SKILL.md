---
name: agile
description: >-
  Guide Agile software delivery, coaching, team adoption, and recovery. Apply the
  Agile Manifesto and principles to charter teams, choose Scrum or another
  delivery approach such as Lean, Kanban, Shape Up, or Extreme Programming,
  slice and order work, plan iterations and releases, forecast
  with evidence, facilitate reviews and retrospectives, and improve engineering
  feedback loops. Use for Agile transformations, stuck teams, and cross-team
  delivery friction, AI-assisted delivery, and human-led product pods. Do not use for dedicated Kanban system design, Shape Up
  pitches, BMad agent workflows, or project governance alone.
license: MIT
---

# Agile

Use Agile to shorten the time between making a decision and finding out whether
it helped. Build a usable slice, expose it to the right people, and use the
evidence to decide what to do next. Make decisions, risks, and working agreements
visible to the people affected by them.

## Start with the decision

Identify who must decide what, by when, and with which evidence. Establish the
product or service boundary, user outcome, current delivery approach, team
composition, and release constraints. Ask only for missing facts that would
change the next decision. Separate observations from explanations and mark
estimates or reported behavior accordingly. When practitioners disagree on a
choice that matters, explain the rationale, limits, and risks on each side.
Identify any framework rule and any departure a team is considering. Explain
which trade-off drives the recommendation in this situation.

| Request or symptom | Start here | Deliver |
|---|---|---|
| Explain Agile or test whether a practice supports it | [Manifesto and principles](references/manifesto-and-principles.md) | Explain the trade-off and identify a feedback loop to improve |
| Launch, reset, or realign a team | [Team liftoff](references/team-liftoff.md) | A living charter, first slice, and review date |
| Pick or repair a delivery method | [Delivery approaches](references/delivery-approaches.md) | A method decision tied to demand, uncertainty, and feedback latency |
| Trace delays, rework, or local optimization across a service | [Lean delivery](references/lean-delivery.md) | A value-stream view and a test of one system change |
| Shorten customer and engineering feedback together | [Extreme Programming](references/extreme-programming.md) | A small release plan and mutually reinforcing technical practices |
| Design or improve a human-led team using AI for product and engineering work | [AI-assisted delivery](references/ai-assisted-delivery.md) | A staffing and workflow trial with human authority, feedback, and review capacity |
| Set up or troubleshoot Scrum | [Scrum](references/scrum.md) | A goal, usable Increment criteria, and event-specific decisions |
| Plan or replan under uncertainty | [Adaptive planning](references/adaptive-planning.md) | Ordered slices, decision deadlines, risk and dependency plan, and forecast when supported |
| Stuck work, misleading status, or shaky releases | [Delivery and quality](references/delivery-and-quality.md) | A release or recovery decision based on demonstrated evidence |
| Coach a team or help a manager change the system | [Coaching and adoption](references/coaching-and-adoption.md) | A co-owned experiment or a request to the person who controls the constraint |
| Design or repair a retrospective | [Retrospectives](references/retrospectives.md) | A facilitation plan and one or two owned follow-up actions |
| Several teams share a product, dependency, or release | [Cross-team delivery](references/cross-team-delivery.md) | A shared integration target and named dependency decisions |
| See complete examples before adapting an artifact | [Worked scenarios](references/worked-scenarios.md) | A comparable decision, evidence trail, and follow-up |

## Run the delivery loop

1. **Agree on intent and constraints.** Name the user or beneficiary, desired
   change, decision owner, quality floor, and fixed obligations. Distinguish the
   product outcome from a calendar commitment or reporting milestone.
2. **Choose the smallest useful increment.** Slice across the stack by scenario,
   rule, audience, or capability. Give it observable acceptance examples. If
   delivery is premature, design a time-bounded experiment with a decision and
   evidence threshold. Label prototypes, integrated work, released work, and
   observed outcomes accurately.
3. **Plan at the appropriate horizon.** Keep direction and external decisions
   visible, plan the next increment in detail, and express distant work as
   options. Identify external dependency owners and latest decision dates. Show
   scope and completed work separately. State forecast assumptions and show a
   range or scenarios with an explicit recalculation trigger.
4. **Finish and inspect.** Help the team limit parallel work, integrate often,
   establish a shared quality standard, demonstrate working behavior, and shorten
   validation and release delays. Record stakeholder evidence and change the
   backlog or the plan in response. Keep required audit, safety, operational,
   and contractual evidence attached to the increments it governs.
5. **Improve the system.** Revisit the last improvement before opening another.
   Select one or two changes with an owner, observable signal, and review date.
   Route systemic obstacles to someone with authority and ask for a decision by
   a named date. Prefer team-level signals that support decisions over individual
   rankings or velocity targets.

Name the next evidence collection step when facts are insufficient. When a
deadline or quality risk is imminent, state the available scope, capacity,
sequencing, or date decisions and who can make them. For any authorized change
to a team board, calendar, or other external system, confirm the target, scope,
and rollback path before acting. Read-only discovery may proceed without
confirmation.

## Templates and script

| Use | Resource |
|---|---|
| Compare delivery methods or practices | [Delivery approach decision](templates/delivery-approach.md) |
| Launch or restart a team | [Team charter](templates/team-charter.md) |
| Pilot an AI-assisted team | [AI-assisted pod trial](templates/ai-pod-trial.md) |
| Define a vertical slice with testable examples | [Slice brief](templates/slice-brief.md) |
| Agree on horizons, decisions, and trade-offs | [Adaptive delivery plan](templates/adaptive-plan.md) |
| Record feedback from a review or release checkpoint | [Increment review](templates/increment-review.md) |
| Facilitate a retrospective and track follow-up | [Retrospective plan](templates/retrospective.md) |
| Start or close a coaching experiment | [Coaching experiment](templates/coaching-experiment.md) |
| Get a cross-team dependency decision | [Dependency agreement](templates/dependency-agreement.md) |
| Compute scope/completion changes and simple release scenarios | [Delivery snapshot script](scripts/delivery_snapshot.py) and [example input](templates/delivery-snapshot.json) |

Run the read-only snapshot script with Python 3.10 or later from the skill root:
`python3 scripts/delivery_snapshot.py templates/delivery-snapshot.json`.
Use equal periods, consistent units and a stable completion definition. Supply
explicit scenario rates only if the decision warrants them. Treat scenario
arithmetic as conditional, and use the planning reference to judge applicability.

## When not to use

- Use [kanban-guru](../kanban-guru/SKILL.md) for WIP-limit calibration, workflow
  design, service expectations, and Scrum-to-Kanban transitions.
- Use [product-shaping](../product-shaping/SKILL.md) for Shape Up appetites,
  shaping, pitches, betting, and cycle execution.
- Use [bmad](../bmad/SKILL.md) for BMad's agent-specific contracts and execution.
- Use [technical-project-management](../technical-project-management/SKILL.md)
  for project governance, vendor commitments, predictive or hybrid scheduling,
  recovery governance, and formal closeout.
- Use [product-methodology](../product-methodology/SKILL.md) for product
  discovery and strategy, [implementation-planning](../implementation-planning/SKILL.md)
  for a detailed technical work sequence, and [release-engineering](../release-engineering/SKILL.md)
  for release pipeline design.

## Completion

Deliver the requested decision, facilitation plan, or working artifact. Include
the relevant evidence, unresolved assumptions, and the next review point. For
coaching and recovery, distinguish proposed interventions, actions actually
taken, and results observed. Stop diagnosing when a missing decision, protected
information, or lack of authority prevents further progress. State what is
known and who can unblock the next step.
