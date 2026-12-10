# Scrum practice

Use the Scrum Guide to resolve questions about what the framework requires.
Treat facilitation patterns, planning techniques, and estimation methods as
optional tactics. [2020 Scrum Guide](https://scrumguides.org/scrum-guide.html)

## Accountabilities and commitments

The Product Owner is accountable for product value and Product Backlog
management. Stakeholders, analysts, and other specialists can help with backlog
work. Keep accountability with one person. Developers select and plan the
Sprint work in discussion with the Product Owner, adapt the plan daily, and
meet the Definition of Done. The Scrum Master is accountable for establishing
Scrum and improving team effectiveness, which includes helping others remove
impediments. The Scrum Team collectively owns creating valuable, usable
Increments.

The Product Backlog has a Product Goal. The Sprint Backlog has a Sprint Goal
and includes the selected backlog items and Developers' delivery plan. The
Increment has a Definition of Done that makes its quality state transparent.
Where multiple Scrum Teams work on one product, align on one Product Goal,
Product Backlog, Product Owner, and Definition of Done.

## Use each event to make its decision

| Event | What to inspect | What to adapt |
|---|---|---|
| Sprint | Progress toward a valuable goal and whether the plan still makes sense | Scope and how the team works within the goal and quality standard |
| Sprint Planning | Product Goal, ordered work, capacity, and past completion evidence | Why the Sprint matters, what can be done, and how Developers plan to do it |
| Daily Scrum | Progress toward the Sprint Goal, recent changes, and impediments | Developers' plan for the next day |
| Sprint Review | Usable results, feedback, changes in the environment, progress toward Product Goal | Options and Product Backlog with stakeholders |
| Sprint Retrospective | How people, interactions, tools, processes, and quality practices worked | A concrete improvement and how to see whether it helps |

A Sprint is fixed in length and lasts a month or less. The Daily Scrum is a
15-minute event for Developers each workday. For a one-month Sprint, Planning,
Review, and Retrospective have limits of eight, four, and three hours
respectively. These events are usually shorter for shorter Sprints. Refinement
is ongoing work and can happen whenever the team needs more clarity.

Review usable results with stakeholders and release them earlier when useful
and permitted. Keep release approvals and Sprint Review separate. Work that
falls short of the Definition of Done returns to the Product Backlog for
future consideration. Keep unfinished backlog items out of both releases and
Sprint Review presentations. At the Review, explain the missed goal or remaining
uncertainty and discuss what to do. Hold a separate feedback session if it
would help to test a prototype or unfinished backlog item.

## Should a demo include unfinished work?

Teams use “sprint demo” for different events, and practitioners disagree about
what belongs in a stakeholder session. Establish whether the team means the
formal Scrum Sprint Review, an informal demo during a sprint, or a local
combined meeting. The 2020 Scrum Guide gives a clear rule for the formal
event. [Scrum Guide, Definition of Done](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done)

| Approach | Why practitioners choose it | Trade-off and safeguards |
|---|---|---|
| Present only work that meets the Definition of Done at the Sprint Review | Stakeholders can inspect a usable Increment and make decisions on evidence they can trust. An honest account of what remains helps the team see where delivery is getting stuck. | People may wait too long for input if the Review is their only chance to ask for it. Discuss shortfalls and their impact in the Review. Seek early design feedback through another channel. |
| Show work in progress as an occasional item in a shared stakeholder meeting | The people needed for a decision may already be together. Showing a concrete draft while it is easy to change can avoid wasted implementation and expose consequential misunderstandings. | People may interpret an attractive demo as available software or infer that the rest is easy. Some practitioners accept this trade-off even during their Sprint Review. They treat it as a departure from the Guide. Use a clearly announced agenda boundary, label the artifact and gaps, and ask a specific question. Keep it out of Increment, completion, and release reporting. |
| Inspect Done work in the formal Review and hold a separate prototype or design feedback session | This preserves the Review's evidence standard and allows learning as soon as a draft can answer the question. It can be a short conversation, an asynchronous review, or a separately identified session with the same audience. | Access to decision-makers can be difficult. Identify the people needed and the decision deadline. Schedule the shortest workable feedback step while changes are still inexpensive. |

The case for using an existing meeting is strongest when the question matters,
the right stakeholders are hard to reach elsewhere, and they understand the
limits of the draft. Routine demos of partial work carry a greater risk of
overstating progress. Treat the argument for an occasional exception as a
practitioner's position. [Practitioner argument for an occasional exception](https://www.mountaingoatsoftware.com/agile/only-show-finished-work-during-a-sprint-review-maybe)

For example, if an unfinished eligibility screen needs a policy decision,
tell stakeholders at the Sprint Review that eligibility is incomplete and
identify the decision that would unblock it. Hold a separate feedback segment
or session to ask a policy owner which of two prompts they want users to see.
Label the screen as a prototype and identify the behavior the team still
needs to implement and verify. If a team chooses to put that item inside the
formal Review itself, name the departure explicitly and apply the same
evidence safeguards.

## Plan and adapt around the goal

1. State the change the Sprint should accomplish, how it advances the Product
   Goal, and what the team can inspect. For example, “Let pilot customers
   recover access without calling support” can guide choices among several
   account recovery improvements.
2. Select slices that jointly make the goal possible. Check foreseeable
   availability, external lead time, past completion under similar conditions,
   and the work needed to meet the Definition of Done. Record a fallback for
   a dependency that could invalidate the plan. The selected work is a
   forecast. Developers commit to the Sprint Goal.
3. At the Daily Scrum, start with the goal and the work closest to Done.
   Agree who should collaborate and what can wait. When a different scope
   would still achieve the goal, Developers and the Product Owner renegotiate
   the plan without lowering quality. Bring material changes to the Product
   Owner as soon as they become apparent.
4. If circumstances make the goal obsolete, only the Product Owner can cancel
   the Sprint. If work takes longer than expected and the goal still matters,
   adapt the plan and surface the risk. Inspect the outcome even if the goal
   is missed.

For example, an email vendor's test credentials may arrive too late to support
an account recovery goal. The Developers and Product Owner can agree to
focus on recovery via an existing verified phone channel if that still helps
the pilot users. Record the scope decision and what evidence will show the
path works. If the entire pilot has been withdrawn and the Sprint Goal no
longer applies, the Product Owner can cancel the Sprint.

## Choose optional practices for the observed problem

| Symptom | Try | Inspect in the next Sprint or two |
|---|---|---|
| Competing priorities arrive directly from stakeholders | Have the Product Owner convene the stakeholders to resolve a specific ordering decision. Give the decision and rationale back to Developers. | Conflicting requests and clarity of the next goal |
| Lots of work starts and little meets Done | Pair across specialties to finish a goal-critical slice before opening another one. Check for excessive item size or specialist queues. | Finished slices, work age, and blocked time |
| Refinement keeps exposing the same dependency late | Add a prompt to identify the decision owner, latest useful date, and fallback for externally blocked work. Refine the next few likely choices first. | Whether the team finds the dependency while it still has options |
| Emergency work routinely displaces the plan | Agree how to identify, triage, and record genuinely urgent work. Make its impact on the goal visible. | Sources of interrupts, expected versus surprise demand, and loss of planned capacity |
| The same organizational obstacle returns | Keep a short list of active obstacles with effects, next decisions, and owners with authority. Include a reply date for escalations. | Time blocked and whether the other party addressed the constraint |
| Retrospectives generate commitments with no evidence | Choose one small trial and record both whether it was performed and what changed. | Evidence of adoption and of impact |

Use refinement prompts as decision aids. A mandatory readiness checklist,
story points, burndown charts, and a task board are optional. Avoid converting
points into a performance target or specifying the same capacity for unlike
teams. Write quality checks as verifiable results. For example, verify that
an independent restore exercise retrieved a readable backup within the
agreed window if recovery is part of the product standard.

## Practice problems

- **Status to a manager at the Daily Scrum.** Have Developers start with the
  goal and what is closest to Done. Move management reporting and extended
  troubleshooting to their own channels.
- **Carryover every Sprint.** Compare started versus finished work, item size,
  integration queues, and interruptions. Change selection or slice size with
  the team before changing estimation units.
- **A scripted demo with no decision.** Invite people who can supply evidence
  or make a trade-off. Give them realistic scenarios and ask what to change
  or learn next.
- **No usable Increment.** Locate which dependency, quality problem, or
  handoff repeatedly prevents Done. Arrange the smallest end-to-end slice
  that can pass the real checks. Record the obstacle with a named decision
  owner if the team cannot remove it.
