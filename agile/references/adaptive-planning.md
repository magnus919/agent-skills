# Adaptive planning and forecasting

Plan in layers. At the product horizon, state desired outcomes, major options,
constraints, and funding decisions. At the release horizon, order the smallest
coherent slices and identify dependencies, review gates, and the decision date
for each contingency. At the work horizon, describe only the next slices in
sufficient detail to start, test, and complete them. Update the more distant
plan when the local evidence changes a decision.

## Establish the decision and the cost of being wrong

Ask what action the estimate could change. Record the decision owner, the
decision date, the evidence available by then, and which error is more
expensive. For a contractual date, missing it may matter more than keeping
some capacity in reserve. For a reversible pilot, a costly estimation exercise
may delay learning more than an inaccurate first forecast would. An options
comparison can often use relative cost and value. A funding request may need
elapsed time, team cost over that time, external expenses, and the cost of
being unable to use those people or funds elsewhere.

Agree whether the decision owner can move scope, date, capacity, or funding. Confirm when a deadline loses value or becomes binding. A public
launch, a partner's testing window, and an internal target have different
miss consequences. Keep mandatory quality and assurance work visible in
every option. Mark scope as part of the release minimum, negotiable, or
awaiting a decision. Order the near-term work and revisit the remainder once
new evidence arrives. When a request arrives during delivery, state what it
displaces, which assumption changes, and who can authorize the trade.

Derive the feature completion date by scheduling mandatory downstream work
backward from release. A sequential approval, rollout window, or customer
acceptance period consumes calendar time after its entry criteria are met.
Subtract it from the time available to finish the work it governs. If a
review can overlap, confirm which evidence the reviewer can accept early and
which decision still requires the finished increment.

## Slice, order, and sequence

- Start with a user scenario and an observable result. Split a broad change by
  workflow, segment, business rule, exception, or data range. Carry each slice
  through interface, behavior, verification, and relevant release controls.
  A small path through the real system often reveals more than completing
  separate data, API, and interface inventories.
- Distinguish a release minimum from optional scope, and a working slice from
  a research exercise. Timebox spikes, specify the uncertainty and evidence,
  and set the decision they will inform. For one-way changes, surface rollback
  limits early and test the applicable restore or compensating procedure.
- Order by outcome value, time sensitivity, risk reduction, and feasibility.
  Use rough relative judgments when the evidence is thin. Record why a
  dependency or risk item goes first. Prepare the riskiest interface early
  with a sandbox, contract test, or manual handoff as appropriate.
- Identify work that can proceed independently and what the team can finish
  within its capacity. For a consequential external dependency, record
  provider, consumer, acceptance evidence, latest useful date, and fallback.
  Route detailed implementation sequencing to implementation-planning.

When two comparably valuable slices are ready, prefer the smaller one if
finishing it sooner will yield actionable feedback. When delaying a slice
would close a time-limited opportunity, compare the value of delivering it
before and after that date. When value is speculative, consider learning
first. For example, test whether a partner can send the required data before
ranking every feature that depends on the feed. Compare the opportunity cost
of that test with starting the shortest item. State what evidence would
reverse the ordering.

## Match the forecasting method to the decision

| Evidence and decision | Method | Limits |
|---|---|---|
| No local history, rough funding or option comparison | Compare analogous work and explicitly adjust for differences. Break down the biggest uncertain capabilities and show plausible favorable and adverse scenarios. | Team, scope, and context changes widen uncertainty. Update after an integrated slice. |
| Team needs to decide what to start next | Use recent completion and capacity as a starting point. Discuss outliers, hidden work, and why items feel large. | Relative size supports the conversation. Keep units team-local and stable. |
| Stable periods with similarly sliced work | Use recent comparable throughput for fixed-scope date or fixed-date scope scenarios. Show scope and completed work on separate lines. | Account for moving scope, changing team capacity, holidays, dependencies, and blocked work. |
| Dates carry material risk and there is enough representative history | Estimate probability using a suitable historical sampling model and compare its forecasts with outcomes over time. | Report assumptions, sample context, and uncertainty. Separate different operating regimes and test sensitivity to exclusions. |
| Item service time is the decision | Use comparable cycle-time observations with explicit start and finish definitions and separately inspect currently aging items. | Completed items alone can hide conditions causing current work to age. |

### Choose a unit you can defend

Count finished slices when they are small and reasonably comparable and their
mix will persist. For uneven or unfamiliar work, first try splitting by
functional behavior. If ambiguity still affects the decision, have the people
doing the work independently compare it with a few completed reference items.
Discuss why the larger and smaller judgments differ, such as migration effort
or an unknown integration, and capture the assumption or run a spike. A
team-local point scale is an option if it consistently improves that dialogue
and its completion history is comparable. Use a range when the assumptions
still differ. Avoid summing estimates at a precision the inputs cannot support,
and account for the work between pieces, such as integration and validation.

Practitioners differ on when estimating each item is worth the effort.
Relative sizing can surface disagreements about work that is uneven or
unfamiliar. Its value is the information that changes a priority, slice,
or forecast. The time spent sizing and maintaining a scale can exceed that
value. A flow-based approach instead relies on completed, similarly sliced
items to forecast outcome or timing. That reduces estimation overhead and
grounds the forecast in observed delivery. It becomes less informative when
items vary widely or the team, work mix, or completion policy has changed.
A third option is to skip a detailed pre-start estimate for a reversible
decision, fund a short experiment, and inspect what it establishes before
deciding whether to continue. Forecasting a binding commitment may still
require more evidence. Match the technique to the cost of the decision and
the quality of the available history.

Separate demand classes when the difference affects the forecast. Track urgent
support arrivals and their impact on feature throughput. If a recent feature
rate already includes the usual support load, model only the change in load.
If a forecast assumes unallocated capacity, explicitly reserve capacity for
observed support work and state what happens if that demand exceeds the reserve.

An estimate informs a decision, a forecast describes conditional outcomes, and
a commitment records an agreement by someone with authority. Confirm how the
number will be used. Use a range with assumptions, date of calculation, scope
unit, and recalculation trigger. Distinguish a rate scenario from a calibrated
probability. If a target is fixed, show deliverable scope scenarios and quality
or dependency constraints. If scope is fixed, show date scenarios and choices
that may change them. Protect the quality floor in either case.

When a projection misses, compare actual scope, completion, capacity, blockers,
and elapsed time against the original assumptions. Update the remainder and
show which consequences need a decision. For example, if seven slices remain
and recent evidence supports one to two slices per week, the constant-scope
scenarios are seven or four whole weeks respectively. If the team has three
weeks, base the decision on finished work and present the scope reduction
or dependency change needed. Explicitly identify who can make that choice.

[Adaptive delivery plan](../templates/adaptive-plan.md)

## Use estimates in a real decision

Ask the requester what changes if the answer is twice as large or takes twice
as long. A reversible decision may need only an appetite, a cost ceiling, or a
short spike. For a funding decision, show which assumptions most affect the
range and what evidence would justify changing them.

- **Compare:** pick a completed case with similar integration, quality and
  operating context. Name where the analogy breaks. Seek a second reference
  when the first case is unusual.
- **Decompose:** break the uncertain work into demonstrable capabilities.
  Estimate the few parts that dominate the decision, including integration
  and release overhead. Record correlated risks or shared dependencies rather
  than treating each item as an independent draw.
- **Use output history:** choose periods with a comparable team, work mix,
  slicing policy, and finish definition. Keep zero-completion periods in that
  set unless evidence shows that their conditions do not apply to the forecast.
  A pause caused by a dependency likely to recur belongs in the forecast.
  State material exclusions. Do not combine team-local story-point units
  across teams. Inspect the sensitivity to added work and changing capacity
  alongside rate changes. With only a few comparable observations, use
  conditional scenarios and identify the evidence that will narrow them.
- **Reforecast:** record the scope baseline and the decision made with it.
  Refresh on a material scope change, a missed dependency, or evidence of a
  different delivery regime. Preserve old assumptions so the team can learn
  what changed.

## Set an early test and replan from actuals

1. Identify the assumption most likely to invalidate the forecast. Choose a
   milestone that gives enough time to respond, such as one representative
   slice passing the real integration checks before a partner needs results.
2. Write down the earliest useful evidence, the threshold for intervening,
   and the response. Include an explicit buffer between the evidence date
   and a binding deadline. Expose what the buffer protects and who decides
   how to use it.
3. Compare the planned snapshot with observations. Check for changed scope,
   stalled or latent work, misunderstood quality criteria, hidden overtime,
   changing staffing, and waits that the model excludes. Separate the
   finished work from the estimate for the remaining work.
4. Adjust the affected assumptions first. If the operating conditions changed,
   start a new comparable set and keep the previous forecast for review. A
   probability estimate needs data and a model appropriate to the new context.
   Where data permits, check past predictions against later outcomes using
   periods that did not inform those predictions.
5. Bring the decision owner the updated release options, consequence of
   waiting, and date they need to decide. Include pausing or stopping if
   continuing is no longer worth the investment.

For example, a partner needs an accepted sample on Friday of week 3 and
requires three business days after submission to review. By the end of week 1, check whether one representative sample has passed
the interface and reconciliation checks. If only the interface check passes, re-estimate the
remaining reconciliation work and ask the partner whether it can review a
limited sample in parallel. Show what has been validated, the latest date to
submit for review, and who can authorize a reduced sample or a later joint
release.

## Snapshot data contract

Supply at least two snapshots from oldest to newest with distinct period
labels and consistent spacing. Each has cumulative integer fields `scope`
and `done` in the chosen `unit`. Use a common release scope and completion
baseline. Scope may decrease if unfinished work leaves the release. If
completed work is removed from the accounting basis, rebaseline the series.
Optional `rates` are named positive integer rates per `period_unit`.
Optional `periods_available` is a nonnegative integer and requires rates.
The tool prints JSON with scope changes and completions by period. It applies
only the rates supplied by the caller.

## Plan around a user journey

Sketch the user steps from entry to useful outcome. Under each step, list the
supported paths, cases, and alternatives. Pick the smallest coherent set across
the journey that returns usable value for one audience. Lay out later releases
by additional paths, segments, or resilience needs. Mark genuine prerequisites
and work whose main purpose is to learn. Use the map to discuss what can drop
out if a date tightens.

For example, “upload and review documents” can begin with authenticated users
submitting one supported format, seeing validation errors, and confirming that
an authorized reviewer can read it. Later slices can add bulk submission, other
file types, or richer review workflow. Keep mandatory privacy and retention in
the first applicable slice. Infrastructure preparation that spans several slices
can have an explicit technical checkpoint tied to the first real workflow.
