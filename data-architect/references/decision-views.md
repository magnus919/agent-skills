# Decide what belongs in the shared model

Draw the stable facts once. Give each consuming decision a versioned projection with its own grain, owner, time basis and disclosure rules. Route disputed predicates to ontology-engineering and physical replay to data-engineering.

For example, store order IDs, contact events and payment events separately. Dispatch can select the contact effective at delivery. A refund projection follows the settled transaction to the payer. A single mutable customer ID would make a later contact edit redirect a historical refund.

1. Write the two queries in business terms. Identify facts they share and constraints that must hold for every consumer.
2. Compare a scoped view with a canonical change. Record consumer count, refresh cost, policy divergence, lineage, historical replay needs and cost of a wrong join. Keep local policy out of global identity constraints.
3. Test a changed contact, two payers, missing settlement and a deleted source. Require an explicit ambiguous or unavailable result when evidence cannot select one payer. Verify access independently for each view.
4. Promote only stable shared facts with a steward and compatible backfill. Dual-read both versions on a frozen snapshot. Diff keys and relationships per consumer, investigate unexpected changes and retain a switch back to the previous binding. Before cutover rehearse rollback with a payment recorded after the switch. Fence writes, drain in-flight commits and capture the final watermark. Keep the fence until both write and read routes point to the verified binding and stale writers cannot commit. Replay through the final watermark into the old binding and verify complete, exactly-once payment edges before resuming reads. Block rollback and hold refunds if the old binding cannot represent new events. Withdraw expired projections after checking dependents.

Deliver a decision record listing the chosen boundary, rejected alternative, replay results and owner. Hold migration if lost history prevents reconstruction.
