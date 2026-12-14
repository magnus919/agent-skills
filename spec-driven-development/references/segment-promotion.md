# Accepting a reusable factory step

Add a trace row to the existing plan for each promoted step. Include requirement ID, decision owner, eligible roster, candidate digest, dependencies, local checks, integrated test, unresolved states and rollback evidence. Keep existing factory gates.

At Gate 3, verify the step against its specification. For a payment extractor require a signed amount, currency, order ID, effective date and source locator for each accepted event. Require explicit quarantine for missing evidence. Challenge the checker with a sign reversal. Keep engineering review of maintainability and retry safety separate.

At Gate 4, replay a representative slice through the actual consuming stage. Two valid steps can disagree about cents versus dollars. A source amount of 125 cents must arrive as 1.25 dollars in a dollar-denominated view, exactly once after a retry. Observe the first durable commit, drop its acknowledgement, then confirm redelivery of that same event at the consumer. Require independent sink history showing exactly one effect across both attempts. Check downstream attribution and coverage as well as totals. Rehearse reverting the mapping while preserving new events. Hold promotion on a missing consumer result even when local tests pass.

Record the exact accepted combination and supported populations. If the consuming unit, source definition or validator changes, reopen affected evidence and exercise the composition again. Route runtime isolation and checkpoint design to harness-engineering.
