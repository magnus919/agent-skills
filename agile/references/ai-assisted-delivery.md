# Agile delivery with AI-assisted teams

Use this guide when people still own product direction, the codebase, and
production outcomes, while AI helps with discovery, prototypes, implementation,
verification, or coordination. A product manager and two individual
contributors (ICs) is one operating model to try. Treat team size, meeting
cadence, and delegation as choices to test in context. See [field evidence and
limits](ai-delivery-evidence.md) before making staffing or adoption claims.

## Choose the team around the work

| Situation | Plausible design | Test before committing |
|---|---|---|
| A bounded outcome, direct user access, a safely deployable product area, and two people who can cover technical decisions and operations | Trial a product manager with two ICs. Assign a lead for each increment and reserve actual review and operational capacity. | Walk one slice through user feedback, independent review, deployment, and recovery. Repeat with one IC unavailable. |
| One missing capability recurs, such as security assessment, accessibility, product design, data stewardship, or on-call response | Add a named partner with reserved capacity or make the capability part of the team. Narrow the mandate if coverage is unavailable. | Check whether the partner can answer and review inside the feedback window. Record the source of backup coverage. |
| The product has coupled releases, a heavy support load, sparse specialist review, or required independent approvals | Keep a larger stable group or use a shared reviewer and release agreement with explicit capacity. | Identify which queues constrain delivery and which decisions require separation of duties. |
| The existing Sprint rhythm still resolves competing priorities and brings stakeholders to decisions | Retain Scrum and shorten the workflow inside the Sprint. Change cadence only when there is a specific delay or cost to test. | Inspect time from verified change to feedback and how often the goal changes before the Sprint ends. |

Keep product and acceptance accountability with a person. One useful split is
a product manager responsible for customer contact, ordering, and success
criteria, an IC responsible for the technical approach and integration of a
slice, and an IC covering review or release. Rotate responsibilities where
skills and independent review permit it. The author, whether a product manager
or engineer, needs another qualified person for technical approval when the
policy requires it. Invite a cross-pod reviewer if the two ICs co-authored or
paired on a change that requires independent review. Pairing and AI review can
help catch defects. Use the applicable independence rules for final approval.

A product manager can use an isolated prototype to test a question, or
contribute production changes inside normal permissions, ownership, review,
verification, and support arrangements. Distinguish a prototype or a pull
request from a verified change customers can use. Keep product discovery time
visible. If writing code repeatedly displaces customer contact or adds demand
to an already full engineering review queue, narrow contributions or return
capacity to product work. Give each production change a maintainer and a
person responsible for its result in use.

## Replace meeting overhead by preserving the decision

| Decision or feedback function | Lightweight option | When to keep or restore a meeting |
|---|---|---|
| Decide why and what to do next | Maintain one outcome, a few ordered slices, and a decision owner. Replenish when there is verified capacity. | Stakeholders disagree on priorities or need a common planning window. |
| Coordinate and clear obstacles | Ask for a specific decision when a blocked item, aging review, changed assumption, or uncertainty needs one. Agree on a response time and who convenes a short huddle when it expires. | Work regularly conflicts across people or time zones, or asynchronous messages fail to reach the decision-maker. |
| Inspect the result and adapt | Review verified slices with customers as they become useful. Use separate prototype feedback for open questions and keep a scheduled stakeholder opportunity where needed. | Access to users is scarce, evidence must be interpreted together, or dependencies require a shared demo. |
| Improve how the team works | Keep a short recurring learning check plus an event-triggered review after a failed change, repeated delay, or stale experiment. | Problems recur without ownership, follow-through, or agreement on causes. |
| Keep direction coherent | Record the current outcome and which work has priority. When priorities shift, explicitly pause or displace work and tell affected people. | Fixed obligations or several competing outcomes need a decision sponsor. |

If using formal Scrum, keep its accountabilities, events, and commitments.
Use agents to prepare evidence, smaller batches to integrate sooner, and
customer conversations between events. If changing the events, describe the
actual operating model so people know where decisions happen and how often to
expect them. Measure decision and feedback latency before removing a cadence.

## Run one reviewable slice

1. **Frame.** A human names the outcome, acceptance examples, intended
   audience, risk, data permitted in tools, and what the agent may change.
   Mark decisions the agent should bring back. Give it only the context and
   access it needs.
2. **Draft.** Ask AI for bounded work such as synthesizing authorized feedback,
   comparing design options, scaffolding a prototype, implementing a small
   change, or proposing tests. Use approved data and distinguish source evidence
   from model summaries. Keep durable decisions with the work.
3. **Verify.** A person inspects the actual change and exercises the relevant
   behavior. Derive at least one consequential acceptance check from a
   trusted rule, customer case, or independent fixture. An AI-authored change
   and tests built from the same mistaken premise can both pass. Use the
   applicable review, permissions, safety, and release checks.
4. **Release and learn.** Put a verified slice in front of the smallest useful
   audience under existing release controls. Record who can pause or reverse
   rollout and which outcome and guardrail to inspect. Have people interpret
   user feedback or telemetry and decide what to do next.

Limit starts by the ability to review, integrate, and operate. Count agent
branches that consume review capacity as work in progress even if nobody is
currently editing them. Once the ready-for-review cap is hit or review ages
past the agreed trigger, stop starting additional slices. Help finish, narrow,
or discard queued drafts. Keep required independence, review evidence, and
user verification intact. Route detailed agent execution controls to
[bmad](../../bmad/SKILL.md) or
[agent-production-operations](../../agent-production-operations/SKILL.md).

## Make the values visible

| Manifesto principle in practice | What to observe |
|---|---|
| Deliver valuable software early and often (1, 3) and inspect functioning behavior (7). | A usable change and evidence from an actual customer scenario. A fast prototype answers a narrower learning question. |
| Adapt to change (2), involve business people daily (4), and talk directly when ambiguity is high (6). | The product decision owner and builders resolve an actual ambiguity together. AI summaries help people find evidence, and direct contact resolves important uncertainty. |
| Support motivated people (5), sustain the pace (8), and give teams room to organize (11). | The team can suspend low-value work, take time off, manage support, and change its process within agreed decision rights. |
| Improve design and quality (9), keep work simple (10), and reflect and adjust (12). | The team verifies small changes, discards unneeded drafts, and reviews whether a process change was adopted and improved the outcome. |

## Pilot, compare, and decide

Establish a baseline from comparable scopes, risk classes, teams, and release
conditions. Run a bounded trial with explicit review and support capacity.
Record model or workflow changes and changes in work mix. Compare elapsed time
from decision or request to verified user use, review queue age, human
review/rework/operations time, escaped defects or reliability, and customer
outcome. Track model and platform costs where the design decision depends on
them. Use PR count or generated volume only to diagnose the flow. Avoid
combining unrelated work or treating before-and-after differences as causal
when staffing, task difficulty, or tooling also changed.

Decide in advance what would support keeping, adapting, or stopping the trial.
For instance, when drafting gets faster and review repeatedly misses its target or defects
rise, pause new agent work in the affected path. Inspect which wait or
verification step changed and adjust one constraint. Pause the risky release
path promptly where controls fail. If the pod cannot safely cover leave,
review independence, or on-call, narrow its ownership or change staffing.
Repeat the trial on a different work slice before broad rollout.

[AI-assisted pod trial](../templates/ai-pod-trial.md)

## Apply the practitioner findings

Use the [practitioner field reports](ai-delivery-evidence.md#what-practitioners-kept-and-what-broke)
to choose which constraint to work on. These are applications of the reports
to local work.

- **Keep the PM's production contribution narrow.** Backstroke's PM took a
  specific customer problem through a locally tested change and engineering
  review. At Obie, a runnable prototype helped people discuss behavior and
  engineers rebuilt it on the production stack. Keep both paths available.
  Protect customer contact, and keep engineering review where the author
  cannot assess impact or maintain the production path.
- **Spend automation on preparing evidence for a decision.** PFF moved PR
  status into the tracker but kept people in short huddles. Grove prepared
  review briefs and build checks, and its CTO still reported review as the
  main engineering constraint. Use a digest to carry facts, a person to make
  the decision, and a verified delivery state to report progress.
- **Bring real domain rules into the first slice.** Atlassian found that tests
  built on its prototype reinforced assumptions about real dependencies.
  Obie found that a prototype could work while the team had yet to understand
  the underlying problem. If a demo leaves the risky decision open, get the
  relevant domain people together and test a small real path against the rule
  or constraint they confirm before expanding implementation.
- **Count review and platform support when assessing a pod.** Kooltra's
  small teams draw on shared platform engineering. Ataccama's authors cite
  continued reliance on specialists for critical review. Include those
  people's time and authority in any comparison of team capacity. A reported
  team size tells you little about the support available to it.
