# Blind comparison of independent proposals

Use this optional procedure when a decision owner has concrete alternatives and
several criteria still require judgment. Use the normal council to explore an
open decision and discover relevant criteria. If executable acceptance checks
settle the decision, use those checks. This procedure can run in the host
harness alongside the existing council CLI.

1. Freeze a brief with the decision, hard requirements, comparison criteria,
   available evidence and abstention rule. Allocate separate request, token and
   time budgets to proposal generation and judging. Keep any reference decisions
   or curator notes outside both arms until assessment.
2. Generate independent proposals from the same brief. Give each proposer a
   fresh context without peer drafts. Use distinct model families if available
   and record the versions served. Report same-family or uncertain version
   coverage when that is all the harness provides.
3. Assign neutral IDs and retain the author mapping outside the judge inputs.
   Remove incidental bylines and metadata while preserving decision evidence.
   Give a fresh judge the brief, criteria and proposals. Request a preference
   or abstention, criterion-level evidence and unresolved tradeoffs. Report
   possible authorship cues that remain in the artifacts. If the stakes
   justify it, add a judge from a different model family or independent
   domain review. Keep the results separate so disagreement stays visible.
4. For a close decision, reverse the proposal order in a fresh call with all
   other decision inputs fixed. Compare by stable ID. A reversal that flips
   the preference makes the ranking unstable. Record both results, abstentions
   and missing judgments. Leave the choice with the decision owner for further
   evidence or an explicit judgment. Preserve disagreements between judges.
5. For a trial, run the existing council and this procedure on the same briefs.
   Use a common reference or curator rubric where available. Report coverage,
   quality, unresolved decisions, elapsed time, requests, tokens and billed
   cost where measured. Include setup or retries that affected those totals.
   If the arms use different budgets or model mixes, report that difference.
   A favorable comparison of two configurations leaves the effect of any
   individual design choice unresolved.

For an example with measured results, see the [two-brief comparison](blind-proposal-trial.md).

## Decide how much deliberation the decision needs

Compare a strong single proposal, independent proposals with a blind selector,
and the existing council deliberation on the same briefs when choosing a
default. Start with the important unresolved criterion and a useful deadline.
Pin allowable evidence, models or model mix, acceptance checks and total
budget. Charge generation, judging, reversal and synthesis to each arm.
Declare any difference in allowable resources. Keep unresolved judgments,
missing responses and abstentions in the comparison.

For example, one platform proposal may already satisfy the tested restoration
target. An independent proposal can expose an uncovered dependency. Full
deliberation is justified if the open decision depends on how alternate recovery
paths trade off under that dependency and the council can resolve it within
the decision budget. Record which disagreement changed the result or remained
open. If reversing proposal order flips the preference, preserve the unstable
verdict and return it to the decision owner.

## Worked reversal

Two designs for offline registration both preserve locally durable actions.
Proposal P1 prefers a simple per-device log. Proposal P2 adds a local relay for
faster coordination when reachable. The unchanged rubric weighs outage
tolerance, reconciliation and operational effort. In a synthetic check of the
decision rule, a judge chooses P1 in order P1/P2 and P2 in order P2/P1. The
comparison reports an unstable ranking and no winner. The owner can ask for
evidence on support burden or make an explicit tradeoff. A two-run majority
rule cannot resolve this case.

[YK Sugi's talk](https://www.youtube.com/watch?v=IA6tr2Vq-3s&t=306s) motivates
cross-model comparison with authorship hidden. The
[MT-Bench and Chatbot Arena study](https://arxiv.org/abs/2306.05685) documents
position and self-preference biases. Reversal exposes order sensitivity for a
given pair. Consistent answers alone provide limited evidence about bias or
decision quality.

[Mixture-of-Agents](https://arxiv.org/html/2406.04692v1) examines layered
synthesis, while [PoLL](https://arxiv.org/html/2404.18796v2) examines independent
evaluators and agreement with reference judgments. Those studies motivate
testing proposer and judge diversity independently. They do not validate this
specific procedure for architecture decisions. The
[catalog citation review](https://github.com/magnus919/agent-skills/tree/main/docs/research/agent-orchestration-patterns)
records the study settings and transfer limits.
