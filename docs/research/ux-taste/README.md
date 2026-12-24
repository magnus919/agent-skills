# Can agents learn good taste in UX?

Research brief and search log · 2026-12-24 · Targeted evidence review

**Recommendation** — Pilot an extension to [product-design-and-ux](../../../product-design-and-ux/SKILL.md) with comparative critique. Test whether an agent can predict how a specific audience will read and experience a choice, show the alternative it rejected, and identify what would reverse its recommendation. Preserve human authorship of the intended feeling.

## Follow-up finding

[The follow-up review](follow-up.md) found direct evidence that selected examples and visual prompts can improve model critique while present. It also found a limit to teaching by comparison. Novices detected more issues in isolated edits, but a follow-up comparison did not establish better assessment gains. Use a three-condition pilot to separate the effect of instructions from the added value of examples. Universal preference prediction and lasting transfer remain unproven.

## Original GroktoCrawl review

The [original deep run](search-log.md) finished on December 24 at 05:43 UTC. Its synthesis found insufficient evidence that instruction produces lasting aesthetic judgment that transfers to unfamiliar interfaces and improves user performance. The run focused on human learning. For this catalog, the separate question is whether a written skill changes agent behavior on unseen tasks. The training papers below leave that question open.

The earlier assessment overstated what a better-rated critique establishes. Score preference, perceived usability, actual task performance and transfer of judgment separately. For the agent pilot, repeat the comparison in fresh sessions on unseen product categories. Report any improvement that depends on keeping the skill loaded as assisted performance.

## Where the evidence reaches

- **Neural responses are measurable.** A [texture judgment experiment](https://doi.org/10.1371/journal.pone.0031248) varied the judgment people made about the same kind of stimulus. Its initial whole-brain analysis did not isolate the predicted task-by-beauty interaction. A [meta-analysis of faces and art](https://pubmed.ncbi.nlm.nih.gov/33089442/) found no common region in its conjunction analysis. Neither result rules out shared processes. Neither supplies a ranking function for interfaces.
- **First impressions have structure.** [Tuch et al.](https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/) found that simpler, more category-typical sites generally rated well at brief exposures. [Reinecke and Gajos](https://www.eecs.harvard.edu/~kgajos/papers/2014/reinecke14visual.pdf) found substantial variation in preferred complexity and colorfulness across about 2.4 million ratings. Use audience examples to set expectations. Avoid demographic prescriptions and extrapolation from screenshots to practiced work.
- **Appearance can matter during use.** A [31-study synthesis](https://doi.org/10.1080/10447318.2026.2664081) reports an average performance benefit (Hedges’ g = 0.29) with substantial unexplained variation. This standardized effect is neither a percentage nor a forecast for a particular redesign.
- **Critique can be scaffolded.** [Almost an Expert](https://www.mooqita.com/publications/almostanexpert.pdf) found an expert rubric helped novices provide feedback rated close to expert feedback. The endpoint was perceived feedback value. Durable learning, better shipped designs and transfer to agents remain open.

### What GroktoCrawl found about teaching judgment

[UIClip](https://arxiv.org/html/2404.12500v1) learned from screenshots, descriptions, synthetic changes and human judgments. It ranked designs more consistently with 12 designers than the tested baselines. A [computer-use agent preprint](https://arxiv.org/html/2604.26020v2) reports improved relative usability assessments after fine-tuning three models on interactive comparisons. These are two different targets. Test both a static pair and the flow in use. Both studies changed model training. The follow-up examines prompting without weight changes.

A [randomized smartphone web app experiment](https://doi.org/10.3389/fpsyg.2023.1113842) with 281 participants illustrates a third target. The more attractive version scored higher on perceived usability. Differences in task time (2.52 vs. 2.65 minutes) and correct answers (5.26 vs. 4.95 out of six) did not reach statistical significance. Equivalence was also unresolved. A similar check for the transfer example below is whether the person can accurately describe the transaction state.

Confidence is high in the distinction between measured responses and normative judgments, moderate in applying first-impression results to similar web contexts, and low in any claim of agent improvement before testing.

## Video claim ledger

[Orientation video](https://youtu.be/3FVsOGv_HfA) · English automatic captions across the full timeline, grouped by topic. Approximate starts. No visual or audio inspection. Examples and promotional material carry no independent evidentiary weight. The title's multiplier lacks a defined outcome or baseline.

| Start | Claim and independent check | Decision the agent can make |
|---|---|---|
| 0:47 | [Sound affected perceived chip freshness and crispness](https://doi.org/10.1111/j.1745-459x.2004.080403.x). Transfer to premium app feel is speculative. | Tie optional sensory feedback to a real event. Verify the same state is understandable with sound and vibration off. |
| 1:52 | [Repeated warnings lost attention](https://aisel.aisnet.org/misq/vol42/iss2/3/). That result cannot predict retention from frequent redesign. | Separate fresh content from stable controls. Test whether returning users notice a changed consequence. |
| 3:04 | Familiar patterns may help anticipation. The website experiments above measure appeal, leaving the predictive-processing explanation and gesture claims open. | Before activation, ask what will happen and what can be undone. Compare answers with actual consequences. |
| 4:17 | [Progress presentation changes perceived duration](https://www.chrisharrison.net/index.php/Research/ProgressBars). The airport anecdote and transfer to long agent jobs remain unverified. | Compare truthful stages with a neutral waiting indicator at equal latency. Measure time estimates, abandonment and actual duration separately. Never invent progress. |
| 5:29 | [Hick’s law](https://web.ics.purdue.edu/~dws/pubs/ProctorSchneider_2018_QJEP.pdf) concerns choice reaction time. [Choice overload studies](https://academic.oup.com/jcr/article-abstract/37/3/409/1827647) found a near-zero average with variation. | Compare grouped visible choices with disclosure. Include experts and rare consequential actions. Reject arbitrary menu limits. |

## Proposed lesson and evaluation

[Collaborative design decisions](../../../product-design-and-ux/references/collaborative-design-decisions.md) already covers references, alternatives and scoped approval. The gap is learning to discriminate between plausible treatments. Route a worked reference from that document. Keep identity with brand-designer and rendering with frontend-engineering.

1. Start with an approved example and a near miss. Name the intended feeling, task, audience and invariant constraints. Identify the smallest visible or temporal difference that might explain the preference.
2. Show matched variants with identical data and state. Predict the first thing noticed, expected next action and likely failure for each. Distinguish visible observations, interpretations and preferences.
3. Choose one. State what it sacrifices and a context where the other wins. Test first impression separately from task success, recovery and repeated use. Preserve explicit human preferences within their approved scope.

**Worked example — calm during a transfer.** Both variants show the same amount, recipient, pending label and receipt link. A gives the amount the strongest emphasis. B gives that emphasis to the pending label. Choose B after submission when the costly misunderstanding is believing money has arrived. Choose A during amount review when the likely error is an extra zero. Keep the status legible in both. A checkmark or celebratory vibration before settlement would contradict the state. Ask what has happened and whether they would send again. If B obscures recipient errors, revisit hierarchy. These are predictions.

**Pilot before adoption.** Compare current and enriched instructions using the same model, fixtures and budget. Randomize presentation order and conceal the condition from reviewers. Hold out a dense expert queue, a first-use invitation and a stalled export. Include a pair where the human prefers the visually busier option. Have designers judge specificity and usefulness, and target users separately rate intended feeling and perform tasks in authorized prototypes. Record disagreements, errors and omissions by scenario. Reject false success cues or lost recovery paths regardless of preference. If only prose ratings improve, claim only better critique. The original research phase preceded the pilot documented below.

## Search and preservation

Question — Which claims predict experience, which predict performance, and which justify teaching an agent? GroktoCrawl deep search covered neuroaesthetics, individual variation, website complexity, training transfer and contrary evidence. Follow-up web searches paired each caption topic with experiments or reviews, then sought cross-cultural website ratings, objective performance meta-analysis and novice critique rubrics. Prefer direct human experiments and syntheses with identifiable outcomes. Exclude generic design lists, anecdotes and duplicate summaries. Related studies addressing different endpoints are complementary evidence, never replications.

The links and extracted findings above form the retained evidence register. No copyrighted media or full texts are bundled. This targeted review cannot establish exhaustive coverage.

[Implementation plan and pilot design](implementation-plan.md)

## Implementation follow-through

[Local pilot results](pilot/findings.md) supersede the proposed pilot status above. The model confused teaching examples with target screens. The skill now separates study from live critique. The comparison did not demonstrate improved performance.
