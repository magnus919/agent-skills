# Agent-Assisted Sales Decisions

Use this reference to design or improve a specific sales decision, from account
selection through a seller handoff. Use the
[acquisition experiment method](agent-assisted-acquisition-experiments.md) for
authority, live readiness, measurement, and stop decisions. Capture the decision
with the [sales decision record](../templates/agent-assisted-sales-decision.md).

## 1. Choose the decision and assign ownership

Name the decision, the seller or GTM owner accountable for it, the agent's job,
the current process, and the result that would justify changing that process.
Start where the agent can make information easier to use or reduce repetitive
work. Use a seller for judgment involving ambiguity, persuasion, pricing, or
commitments. Give the receiving seller time, source evidence, unresolved
questions, and a clear next action.

| Motion | Agent recommendation | Evidence and boundary |
|---|---|---|
| Account selection | Fit, readiness, and next research step | Evaluate fit to the buyer's job independently from why-now. Record the dated signal, source, freshness, and uncertainty. A role change can justify research while buying intent remains unknown. |
| Dormant-account re-engagement | Re-engage, wait, skip, or escalate | Resolve identity, current owner and opportunity status, prior buyer commitment, and timing. Check current exclusions. Follow a dated buyer request or route a conflict to the owner. |
| Lookalike prospecting | Ranked account hypotheses | Compare the buyer problem, trigger, use case, and buying conditions. Use multiple wins where available and include losses, weak-fit wins, and counterexamples. Keep customer proof within its approved use. |
| Qualification and handoff | Accepted-for-review, needs evidence, or escalate | Cite what the buyer said and what remains unknown. Supply the receiving owner, unresolved question, and recommended next action. The receiving seller confirms qualification. |
| Meeting or objection preparation | Evidence brief, options, and next question | Bring the prior commitment, objection, current approved proof, and applicable commercial constraints. Route concessions and commitments to the responsible owner. |

Use these decision shapes across teams. Adapt signals, evidence thresholds,
language, timing, and handoffs to the actual buying process. For channel and
segment choices, retain objections, reasons for losses, negative responses,
and corrections alongside favorable signals. Treat recurring themes as hypotheses
for a message, channel, or positioning test.

## 2. Supply evidence and capture the decision

- Resolve the account, contact, and opportunity using stable identifiers where
  available. Record alias and parent-company evidence when it affects the result.
  Route unresolved identity and conflicting ownership for review. Check current
  suppression in the authoritative system before an authorized contact action.
- Record the time and what was known when the decision was made. Capture the
  source and timestamp of each material signal, the ICP and applicable policy
  version, action or abstention, reason, reviewer disposition, and links to
  the exact message and channel when used. Keep missing, stale, conflicting,
  and inferred evidence explicit.
- Join later outcomes using the stable IDs and decision record. Distinguish
  reopened from new opportunities and leave uncertain joins visible. A joined
  sequence describes what happened. A comparable control estimates what the
  intervention contributed.
- During replay, make the historical snapshot available before showing later
  outcomes. Retain only the approved fields and give reviewers access appropriate
  to their roles.

## 3. Review changes to what the agent remembers

| Context | Examples | Authority and update |
|---|---|---|
| Organization policy and approved playbook | Exclusions, positioning, evidence-use rules, pricing limits | Apply the current authoritative rule. Record the owner, version, and effective date. |
| Account and opportunity facts | Buyer request to reconnect, ownership, prior objection | Attach to the resolved account or opportunity with source, date, and an expiry or review date when useful. |
| Seller preferences | Draft tone, format, or review cadence | Scope to the seller. Apply within current policy and account evidence. |
| Proposed lessons | A message angle may work in a particular segment | Keep as a candidate until the owner reviews evidence, counterexamples, scope, and expected effects. |

Seed the workflow with the approved playbook. Source revisions can trigger a
refresh. A correction, loss, win, or stage event can propose a lesson. Record
the relevant events and counterexamples, scope, owner, version, and review
date. Replay relevant prior and held-out cases before making a candidate a shared
default. Record the promotion decision and the version available for rollback.
A new opt-out goes through the established suppression operation immediately at
its applicable scope. A remembered preference conveys no authority to act.

## 4. Review the seller decision and test the workflow

Have sellers and engineers inspect the same representative cases and decision
traces. Sellers define what good fit, timing, proof, and handoff look like.
Engineers make missing evidence, policy conflicts, and tool errors diagnosable.
Review disagreement and justified abstention explicitly. Use deterministic
checks for hard constraints such as suppression, once-per-account limits, and
allowed claims or offer ranges when these are represented as enforceable rules.
Keep synthetic cases for planned failures and use representative held-out cases
to assess decision quality.

Compare the workflow with the current process or a simple CRM rule. If evaluating
memory, replay the same cases with the same model and workflow and vary the
context supplied. If evaluating business impact, predeclare comparable cohorts,
assignment, baseline, measurement window, and qualification criteria in the
acquisition experiment. Match channel, eligibility, and contact policy where
appropriate. Track coverage, qualified opportunities per eligible account,
accepted handoffs, seller time and rework, adverse outcomes, and mature margin.
Report aggregate counts and rates with denominators. Examine whether results
vary across segments and seller roles. Route causal study design to
`product-experimentation` and trace and grader design to
`agent-evals-and-observability`.

## Worked examples

| Case | Decision and handoff | Useful comparison |
|---|---|---|
| A buyer asked to reconnect after quarterly planning, but a renamed subsidiary has an active opportunity under another seller. | Escalate to the active owner with the identity link and buyer's original timing. Re-evaluate eligibility with that owner before drafting. A verified opt-out blocks contact even when the timing and fit are attractive. | Compare a rule using inactivity alone with one that also has buyer timing, identity, and ownership. Check qualified reopened opportunities and missed or unsafe recommendations. |
| A marquee customer bought to remove a security review bottleneck. Several companies in its industry look similar, but some lack that bottleneck. | Rank evidence of the shared job, trigger, and buying conditions. Preserve counterexamples and unknowns. Treat names or customer outcomes as usable only at their approved scope. | Compare account rankings with the current ICP filter at equivalent seller capacity. Judge on held-out wins, losses, and later qualified opportunities. |
| A prospect gives a polite reply, then raises a price objection with unclear budget and authority. | Summarize the exact objection and unresolved budget and authority questions. Hand off with an approved proof point and a discovery question. Route any discount or commitment through the owner. | Compare acceptance and seller rework against the current handoff. Track later progression and correct escalation alongside the raw reply rate. |

Complete with the decision record, the authority actually exercised, test
results and open gaps, and an owner for the next step. Keep proposals within the
readiness and authority supported by the experiment.
