# Capability, Value-Stream, and Portfolio Mapping

Use this reference when an enterprise question concerns what the organization does,
how value moves, or which applications and information support it.

## Map in layers

1. Name the outcome or stakeholder need. A capability is an enduring ability, not a
   project, team, system, or slogan.
2. Describe the value stream as a sequence of stakeholder-visible stages that turns
   a need into an outcome. Keep it outcome-oriented; do not confuse it with an
   internal process map.
3. Decompose capabilities only until owners can assess health and investment. Stop
   before the map becomes an implementation work breakdown.
4. Link each capability to applications, information assets, technology dependencies,
   owners, consumers, lifecycle status, cost evidence, and known risks.
5. Record confidence and provenance for every relationship. A plausible relationship
   is not observed evidence.

## Portfolio questions

For each capability, ask: How important is it to the stated outcome? How differentiated
or commodity is it? What is its health and change pressure? Which applications support
it, and are they authoritative, duplicative, overlapping, or merely adjacent?

Treat duplication as a hypothesis requiring comparison of scope, users, data
authority, lifecycle, integration cost, and contractual constraints. Do not recommend
consolidation merely because two systems have similar names. A shared capability may
legitimately have multiple implementations when jurisdictions, risk, latency, or
customer commitments differ.

## Minimum portfolio fields

| Field | Question |
|---|---|
| Capability | What enduring ability is being assessed? |
| Value-stream stage | Which stakeholder-visible outcome stage needs it? |
| Application | Which product or system supports it? |
| Authority | Which system or role owns the authoritative decision/data? |
| Relationship | Supports, consumes, duplicates, constrains, or depends on |
| Health | Evidence of fitness, risk, cost, or change pressure |
| Owner | Accountable business and technology roles |
| Decision | Invest, contain, converge, replace, retain, or investigate |
| Confidence | High, medium, or low with a reason |

Keep application architecture and API contract detail with their specialist owners.
This view is for enterprise alignment and investment conversation, not low-level
solution design.

## A shared term with two accountable decisions

In a customer onboarding review, start from the checkpoint where an operator needs evidence. Trace a successful case and a disputed one through people, systems and manual exceptions. Use approved examples or sanitized records. Ask who could change the decision, the definition and the physical interface independently.

| Capability and outcome | Required evidence | Accountable decision and exception |
|---|---|---|
| Support locates an active customer to resume onboarding | Current account state for the permitted record, including suspension since the last close | Support operations owns resumption. Refer a conflicting state to the account steward before proceeding |
| Finance reconciles active customers at close | Dated ledger population with qualifying activity under the approved period definition | Controller owns the signed count. Route late corrections through the restatement process |

An account suspended today can belong in last month's count. Preserve both definitions with domain, time basis, source owner and permitted purpose. A request for “active customers” without the decision context needs clarification. Use the [source decision record](../../data-architect/templates/source-choice.md) for the selected interpretation.

Rehearse an account endpoint rename. Inventory direct callers and copies of the old binding. Update the binding, then have support verify the same permitted cases. Confirm the signed ledger still reconciles. Neither owner should need to redefine activity. A changed interpretation or missing historical cutoff reopens the business decision. Compare affected teams and recurring effort before consolidating the services.
