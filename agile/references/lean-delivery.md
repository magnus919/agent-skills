# Lean software delivery

Use Lean when a customer outcome is delayed or unreliable and the cause spans
the way work is requested, built, verified, released, or used. Define value
with the people who need the outcome. Follow the work across team boundaries.
Ask the people doing it to test ways to improve the whole system. Lean can
inform Scrum, Kanban, or a hybrid delivery model.
[Lean Enterprise Institute, What is Lean?](https://www.lean.org/explore-lean/what-is-lean/)

## See the real path to value

1. **Name the outcome and the boundary.** Pick a customer group and one family
   of comparable work. Agree on a measure of value or risk, such as time until
   field staff can use amended instructions, and a guardrail such as failed
   updates. Decide whether the map ends when work becomes usable, reaches
   customers, or changes an outcome. Record each relevant milestone separately.
2. **Follow real items.** Walk several recent examples with the people who
   handled them. Record when items arrived and were started, how long they
   spent in active work and in queues, which decisions or dependencies they
   waited for, how often they went backward, and when customers could benefit.
   Mark estimates and gaps. Keep stalled items visible alongside completed ones.
3. **Find the constraint with evidence.** Look for queues that grow or stay
   old, repeating rework, handoffs with unclear ownership, large batches,
   or a wait for feedback that could invalidate the current direction. Ask
   each group what would make it easier to accept work from the previous
   stage. Separate controls that protect an outcome from delays in applying
   them. A long queue can have more than one cause.
4. **Change the smallest part that could improve the outcome.** Let work enter
   when there is capacity to move it through, reduce batch size where the
   economics permit, and make criteria and emerging problems visible. When
   a downstream stage is saturated, help it finish or reduce its recurring
   load before starting more items that need the same step. Keep authorized
   urgent work visible and record the work it displaces.
5. **Confirm what happened.** Write down which behavior will change, who
   can change it, and what observation would support or weaken the theory.
   Compare the pilot with comparable work. Check end-to-end lead time and
   a quality or service guardrail. Track whether the change happened at all.
   Examine whether the queue moved elsewhere before adopting it more widely.

Use a [coaching experiment](../templates/coaching-experiment.md) for a bounded
test. If the change depends on another team, use a
[dependency agreement](../templates/dependency-agreement.md) to name the
owner, latest useful decision, evidence, and fallback.

## Choose the response to the observed problem

| Choice | Why it can help | What to watch |
|---|---|---|
| Small batches or a deliberate batch at a costly gate | Smaller batches provide earlier feedback and fewer changes to diagnose together. Deliberate batching can be reasonable where every run requires rare equipment, formal approval, or substantial setup. | Keep the intentional gate visible. Compare the cost of running it again with waiting and rework costs. Rehearse or collect evidence early while keeping required independent checks. |
| Cross-train inside the product team or retain a shared specialist | Embedded capability reduces routine handoffs. A shared specialist can preserve independent judgment or scarce expertise. | Agree what work people can learn to do safely, who owns exceptional cases, and what the specialist actually needs before accepting an item. Track total elapsed time and defects. |
| Limit routine starts or make an explicit exception for urgent and enabling work | A pull policy keeps routine items from accumulating. True emergencies need an immediate path, and an enabling task can remove the constraint. | Give exceptions a visible capacity rule or explicit substitution and a review date. Otherwise interruption and infrastructure work can consume capacity without showing up in decisions. |
| Decide now or preserve options | Early decisions are valuable when a long dependency lead time or a high cost of delay demands them. A reversible trial can defer a costly commitment until there is better evidence. | Set a deadline for the decision that leaves time for the consequence of either choice. Name the evidence you expect to gain by waiting. |

Kanban can make the chosen part of the value stream operable through explicit
workflow policies, work-in-progress control, and flow measures. Use
[kanban-guru](../../kanban-guru/SKILL.md) for detailed board design, classes
of service, and service level expectations. A board can reveal a queue. The
Lean decision still asks whether changing that queue improves the customer's
whole experience. [The Kanban Guide](https://kanbanguides.org/the-kanban-guide)

## Investigate a recurring problem

For a cross-team or persistent issue, use A3 thinking to coach through the
problem. Keep a short living record of the observed gap, evidence and competing
causes, target condition, possible countermeasures, person accountable for the
trial, and how and when to check the results. Ask people nearest the work to
validate the proposed causes. Look for a signal that would disconfirm the
chosen explanation. One useful prompt is to ask where a countermeasure might
shift the burden. Schedule follow-up before implementing it. Involve the people
whose work changes and bring any authority gap to the decision owner.
[Lean Enterprise Institute, A3 Report](https://www.lean.org/lexicon-terms/a3-report/)

## Example: dispatch instructions arrive late

A maintenance service wants crews to see amended site instructions before
starting an assigned visit. For six routine changes, the team records when
dispatch submitted them, verification started, devices synced, and crews
confirmed the update. Most active checks took hours, yet updates often waited
days for a shared device lab. Two lab runs repeated after fixture drift. The
sample suggests two causes to test: slow access and unreliable fixtures.
Neither explanation follows from the wait time alone.

For the next four eligible changes, the delivery and device-lab owners verify
the fixture version before requesting a run. They keep the normal lab booking,
verification, and release policy. Trace repeat runs, lab wait, and time to
crew acknowledgment. If repeats fall and first-run waits persist, try a
reserved test window as a second experiment. Watch for other teams waiting
longer because of the reservation. If total wait moves elsewhere, discuss
capacity and booking across both teams before extending the trial.
If release timing stays fixed, report the verification wait separately from
when crews actually receive the update.
