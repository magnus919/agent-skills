# Execute, demonstrate, and release

Use a shared board or log that reflects actual work states, including blocked
and integrated-but-unreleased items. Walk from closest to delivery back
toward new work. Ask what would allow the team to finish, whether anyone
should pair or swarm, which dependency needs attention, and what can wait.
Make aging visible without inferring an individual's performance from it.

## Turn a backlog item into integrated behavior

1. Refine the work closest to starting. Bring someone who understands the
   user's intent, someone who can explain the implementation constraints,
   and someone who will challenge the examples. One person can bring more
   than one perspective. Agree what a successful case, a mistake, and a
   relevant boundary would look like. Record unfamiliar domain terms in
   language users and implementers can both validate.
2. Start with the narrowest usable path. If creating a new system, budget
   only the setup the first path needs, such as initial access and a place to
   build and verify it. Agree when the team will demonstrate that path and
   label any stub or simulated component. If a prerequisite prevents an
   integrated result, give it an observable check and an owner, and name
   the first result it enables.
3. Build and test a small portion together. Invite the reviewer or tester
   into the work while the team can still change it cheaply. When analysis,
   coding, and verification happen in separate windows, inspect how long
   items wait. Try bringing those perspectives together for one item and
   compare elapsed time and rework with similar work.
4. In daily coordination, agree on the next move that gets an item closer
   to delivery. Leave detailed problem solving to the people who can decide
   it. Capture any escalation, owner, and deadline. Expose unexpected work
   and ask the product decision owner to choose what planned work moves.

For example, a team improving a library pickup service starts with one branch
and one account type. A patron with an eligible hold picks an available slot
and receives a confirmation. If another patron takes the last slot first, the
screen shows the updated choices and only one reservation is stored. The team
verifies this against the actual reservation rule and documents which branches
and account types are deferred. Watching one patron complete the flow tests
the usability assumption. A reproducible concurrency check covers a different
risk.

## Define usable and finished

Use acceptance examples to describe a specific slice's behavior. Keep a
separate shared quality standard for all applicable work, including
integration, independent verification where needed, security/accessibility
requirements, and relevant operational and documentation evidence. If a
control occurs after integration, record its state and owner. Report what can
be demonstrated, what is safe to release, what has reached users, and what
outcome has been observed.

Keep feedback cheap with frequent integration, a reliable automated build,
tests that fail when behavior breaks, deliberate refactoring, and small
reversible releases. XP practices such as test-first development, pairing,
shared code ownership, simple design, and continuous integration reinforce one
another. Start with the engineering bottleneck the team can observe. For a
legacy system, protect a small change with a characterization or contract test
and integrate it through the real path. Measure time to verified behavior and
rework as well as mere activity. Route release mechanics to release-engineering.

Count an item toward completed output only when the relevant evidence meets
the agreed finish policy. Make unfinished work visible as aging or blocked.
If a smaller, independently usable part meets its own acceptance examples and
the shared finish policy, split and record it explicitly. Keep the remaining
work and the scope change visible.

## Shorten the engineering feedback loop

| Symptom | First intervention | Inspect |
|---|---|---|
| Behavior is specified late and repeatedly disputed | Write concrete acceptance examples with product, delivery, and test perspectives before starting. Add reproducible checks at the appropriate level. | Whether the same disagreements repeat during review |
| Small changes repeatedly cause regressions in one area | Start with protection for existing behavior, then make small design improvements while that protection is in place. Pair with someone familiar with the area. | Time to change safely and whether the same failures return |
| Changes wait days to integrate | Reduce batch size, agree where shared integration happens, and maintain fast automated feedback on the combined behavior. Establish who responds to a failed shared build. | Time from implementation to integrated verification, and how long a broken build persists |
| Regression checks delay every release | Keep fast checks on frequent changes, automate recurring high-value verification, and schedule heavier obligations at the appropriate gate. Preserve checks needed for deployment confidence. | Why checks take time, which failures they catch, and whether defects move downstream |
| Customers can adopt only on a fixed cadence | Practice the real release path in a representative environment, invite an authorized preview audience when possible, and keep the external adoption date visible. | Gap from verified to available to adopted, reason for waiting, and whose decision can shorten it |

For a code change with a clear regression risk, demonstrate the failure with
a focused check, implement the smallest behavior change, and improve the
design with the checks in place. Use a reliable integration check when the
failure involves real interfaces. Keep required independent checks and
exploratory testing for risks that automated examples do not cover. If release
approval is separate from deployment, identify both the evidence and the
approval owner before scheduling the rollout.

## Inspect and adapt

Use the following steps for general feedback on an increment or a planned
release. For a Scrum Sprint Review, use the [Scrum event guidance](scrum.md)
to inspect Done work, progress toward the Product Goal, and what changed
for stakeholders. If the team calls its meeting a demo or needs early
feedback on unfinished work, use the [options and trade-offs](scrum.md#should-a-demo-include-unfinished-work)
to choose a format based on the decision, the audience, and the status of
the artifact.

1. Bring the person who can respond to the evidence, including affected users
   where feasible. Agree which decisions the review should inform.
2. Use a realistic scenario with working behavior and clearly label simulated
   dependencies or unshipped paths. Ask participants to use or inspect the
   increment. Separate behavior observed from desired changes and opinions.
3. Record the backlog or release decision, its owner, and any remaining
   check. If customer evidence contradicts the hypothesis, pause expansion
   and choose a cheaper way to resolve the uncertainty.
4. Monitor outcome and harm signals after release. Know who can pause rollout,
   roll back, or compensate. Review the result against the original hypothesis.

For stakeholder reporting, show the last working behavior, the next expected
decision, and what changed in scope, capacity, or dependency timing. Track the
number and age of eligible items waiting for external release, where they wait,
and why. If a capability is deployed behind a flag, record which users can
actually use it and what decision will expand access or remove the flag.
When work cannot be demonstrated, state what evidence is available and identify
what must happen before the next review can inspect working behavior.

## Read signals together

| Signal | Pair it with | Example decision |
|---|---|---|
| Completed work and scope over time | Scope changes and release state | Refresh expectations when reported progress rose but scope rose faster |
| Lead or cycle time | Start/finish definitions, age, incoming load, and blocked items | Change a queue policy if comparable work consistently waits there |
| Defects and reliability | Exposure, severity, and detection time | Invest in earlier checks where defects regularly escape |
| User outcome | Segment, baseline, and independent usage or feedback evidence | Increase rollout, revise, or stop |
| Team sustainability | Interruptions, recovery time, and team feedback | Change demand, availability assumptions, or support |

Use signals to ask questions about the system. Comparisons require comparable
units and populations. Individual activity and normalized point totals do not
establish customer value or team effectiveness.

[Increment review](../templates/increment-review.md)
