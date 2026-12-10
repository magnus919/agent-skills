# Choose a delivery approach

Map two or three actual items from request to usable delivery. Note arrival
pattern, class of demand, waiting and rework, release rules, stakeholder access,
team stability, and where decisions are made. Choose an approach whose feedback
rhythm matches the work. Pilot on a bounded service or product area and review
the results after a few comparable cycles.

| Situation | Starting approach | What to inspect |
|---|---|---|
| Stable, cross-functional product team facing complex problems and able to pursue a shared short-term goal | Scrum | Whether a usable Increment supports a meaningful Sprint Review and the team adapts |
| Unpredictable arrivals or many independent requests that can be completed continuously | Kanban | Aging work, WIP, throughput, blocked time, and readiness to pull the next item |
| Waiting and rework accumulate across several teams or process steps | [Lean delivery](lean-delivery.md) | End-to-end time to customer benefit, recurring waits, handoffs, and rework |
| Product bets can be bounded upfront and protected for a build cycle | Shape Up via product-shaping | Whether an appetite and a shaped proposal made the scope trade-offs tractable |
| Delivery process already fits, but integration, defects, or fragile design slow feedback | Try selected [Extreme Programming practices](extreme-programming.md) | Test and integration feedback time, escaped defects, and change safety |
| Agile increments sit inside fixed procurement, validation, or launch gates | Hybrid delivery | Integrated and approved evidence by gate, unresolved dependencies, and what can be validated sooner |
| A human product team uses AI and drafting outpaces decisions, review, or integration | [AI-assisted delivery](ai-assisted-delivery.md) | Review capacity, usable outcomes, and customer feedback latency |
| Work is primarily run by AI agents and needs durable intent, review, and resumability | BMad | Observable acceptance, bounded execution, and recovery when information is lost |

## Understand what each approach changes

- **Scrum** uses a Sprint Goal and a fixed inspection rhythm for complex
  product work. Developers can integrate and release during the Sprint.
  Start with [Scrum practice](scrum.md) for the framework's accountabilities,
  events, and commitments.
- **Kanban** manages the flow of work through an explicit workflow. Define start
  and finish, control work in progress, pull when capacity is available, and
  inspect throughput, cycle time, in-progress age, and WIP. For a service desk,
  start by mapping request through resolution and inspecting which started
  requests are aging. Use [kanban-guru](../../kanban-guru/SKILL.md) for actual WIP,
  replenishment, or service expectation design. [The Kanban Guide](https://kanbanguides.org/the-kanban-guide)
- **Lean delivery** starts with what customers value and improves the system
  that produces it. Study elapsed time, waiting, rework, and handoffs across
  boundaries before optimizing a single team's output. Flow and pull can be
  part of a wider change to shorten the path to a customer outcome. See
  [Lean delivery](lean-delivery.md).
- **Shape Up** frames a product problem, sets an appetite, explores risks, and
  decides which prepared pitches deserve a protected cycle. Teams discover
  implementation details and adjust scope within the bet. This works best
  when decision-makers can protect the capacity and settle what is out of
  bounds. Use [product-shaping](../../product-shaping/SKILL.md) for the pitch and
  betting workflow. [Basecamp's Shape Up](https://basecamp.com/shapeup)
- **Extreme Programming** combines close customer involvement with engineering
  practices that make small changes safe to integrate and release. Try it
  when existing planning rituals are adequate but code or acceptance feedback
  arrives too late. See [Extreme Programming](extreme-programming.md).
- **Hybrid delivery** uses short learning loops inside real commitments such
  as a vendor date, a formal control, or a release window. Set the evidence
  and decision dates for each gate. Work in slices inside that boundary.
  Route project-wide controls to
  [technical-project-management](../../technical-project-management/SKILL.md).

These approaches operate at different levels. A team can improve software
with XP practices, plan in Sprints, and inspect flow with Kanban practices.
A team can use Lean analysis to see where its way of working needs change.
For a combination, name who orders work, what permits new work to start,
which cadence is authoritative, and what counts as progress. Test that the
practices fit together at those decision points.

If a team uses Scrum with flow practices, retain Scrum's accountabilities,
events, and commitments and use WIP and aging as additional signals. If teams
choose a different set of feedback practices, describe their actual operating
model so people know what decisions and events to expect.

For mixed product work and interruptions, collect arrival and effort evidence
before imposing a new cadence. Use an explicit urgent-work policy, capacity
reservation or rotation where justified, and a review of whether urgency
displaced the current goal. When the reservation is regularly exceeded, make
the demand trade-off visible to the decision owner.

Keep experiments small. Introduce one or two material changes at a time and
compare outcomes against a recent baseline. Check for side effects such as
work moving into an invisible queue or newly slower response to urgent requests.

## Decide which constraint to change

A team can apply useful Agile practices without changing its named method.
Start with a specific, observable constraint and find the people who can
change it.

1. **Trace the lost feedback.** For each recent example, record when the need
   became known, when a decision was made, when work began, when people could
   use or inspect it, and when the team heard back. Look for waiting, rework,
   and handoffs between those states. Compare routine work with urgent work.
2. **Separate operating constraints from local choices.** Identify gates the
   team must satisfy, agreements it can renegotiate, controls another group
   owns, and practices the team can change now. A daily meeting will do little
   if a stakeholder can only make decisions once a quarter.
3. **Choose between plausible changes.** Consider one change inside the
   existing approach and one that alters the way work enters or leaves the
   system. Write down what each would improve and what risk it introduces.
   If the work cannot be sliced, reviewed, or integrated within the proposed
   cadence, test that assumption before rolling out the cadence.
4. **Specify a comparison and decide.** Use the current process over a
   comparable period as a starting point. For example, measure how long
   verified changes wait for business feedback while watching urgent response
   times and rework. Inspect whether the practice actually ran and what else
   changed before attributing a result to it. Agree in advance what would
   justify keeping, adapting, or reversing the change.

## When the decision is about governance

Use an early review to distinguish permission to build against an assumption,
to demonstrate in a controlled environment, to release to an approved cohort,
and to deploy broadly. Assign a decision owner and required
evidence to each permission. Produce and inspect working increments under
the applicable rules. For a long approval lead time, start evidence capture
on the first applicable slice, reserve the reviewer, and test the approval
path with a harmless example. Raise unresolved policy choices through
technical-project-management.

[Delivery approach decision](../templates/delivery-approach.md)
