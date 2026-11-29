# Anthropic verification research log

Search and review conducted 2026-11-29 UTC. Deliverables are the [assessment](brief.md) and [source records](sources.md). The baseline was the clean checkout at `6411ad44188ae78a7f46f978bb6e00b03d3bf2e9`. The GitHub compare connector reported it identical to upstream `main`.

## Scope and inclusion

The question is how Anthropic checks the behavior of agent-assisted software against a meaningful standard and which lessons fill gaps in Verification Methodology. I included first-party production accounts, documented product behavior, original research on pertinent failure modes, and established industry examples of the same measurement technique. I used no publication cutoff for technical precedent. I treated reports by the same team about the same system as related evidence. I excluded model leaderboard ranking, generic productivity figures, and speculative headcount and deployment claims from the assessment.

## Search history

Search result totals were unavailable. Queries below capture the discovery paths and targeted follow-ups.

| Search path | Query and follow-up | Disposition |
| --- | --- | --- |
| Supplied article | Opened the article and searched its summary for verification, PR classification, on-call and the code-review estimate. Followed its direct link to the migration write-up. | Retained [S1](sources.md#s1--pragmatic-engineer-interview) and [S2](sources.md#s2--messages-api-migration). |
| First-party migration | Searched for Anthropic, Katelyn Lesse, Rust, shadowing and verifier. Read the numbered sections and figure captions, checking the test audit, sampling, checkpoints, local feedback, outer-loop comparison, and drift. | Main case study, [S2](sources.md#s2--messages-api-migration). |
| Additional practitioner reporting | Searched for Lesse, Jiang, Latent Space, Rust, and shadowing. Located the original publisher page and selected the transcript segment on the port and performance. Also checked Lesse’s personal engineering essay. | Retained [S3](sources.md#s3--latent-space-interview). The personal essay offers broader framing and adds no concrete evidence for the comparison design. |
| Review, policy and adverse outcomes | Searched Anthropic and Claude sources for the internal review classifier, observe mode, CI risk tiers, code review metrics, incident retrospectives and Claude Code quality. Followed the Claude Ship launch article to its docs and the governance article to the retrospective report. | Retained [S4](sources.md#s4--claude-code-postmortem), [S5](sources.md#s5--secure-development-lifecycle), [S6](sources.md#s6--claude-ship) and [S12](sources.md#s12--retrospective-review-analysis). The separate 2025 model-quality postmortem is consistent about cohort blind spots. S4 is a closer match to the requested software verification workflow. |
| Research publications | Searched the web and literature index for Anthropic/Theorem formal verification, Rocq, RISC-V, agentic property-based testing, and SWE-bench test overfitting. Opened the original paper versions and checked methods, conditional denominators, and scope. | Retained [S7](sources.md#s7--formal-verification), [S8](sources.md#s8--property-based-testing) and [S9](sources.md#s9--test-overfitting-study). |
| Evaluator design | Searched Anthropic for distinct evaluators, long-running coding harnesses, held-out tests, compiler oracles and coding benchmark infrastructure. | Retained the direct-observation and environment studies [S10](sources.md#s10--evaluator-and-infrastructure-experiments). The C compiler demonstration and alignment research show related oracle and holdout patterns in separate tasks. The live service case and independent test-overfitting study are closer evidence for the proposed skill change. |
| Prior industry practice | Followed the migration article’s GitHub engineering citation and searched for Scientist, Stripe online migrations and differential-testing literature. | Retained the implementation and operational accounts [S11](sources.md#s11--github-scientist). Literature-index summaries of classical differential testing served as leads. The first-party case accounts were sufficient for the bounded precedent claim. |
| Current catalog | Read the verifier entry point, criteria, evidence standards, model correspondence, verdict template and eval IDs. Searched the relevant QA, harness, migration, release and delivery owners for overlap. | Preserved a source-linked gap and ownership map in the [brief](brief.md#where-the-guidance-belongs). |

## Source decisions and unresolved evidence

- Syndicated podcast descriptions, third-party transcripts, commercial summaries, scraped social posts and launch coverage served as discovery leads. The original article, publisher transcript, company publications and original papers were used for claims.
- The public product documentation describes Claude Ship controls. The internal lifecycle account supplies the attributed evidence of internal review practice. Both are first-party, and neither validates the accuracy of a gate for this catalog.
- Public production claims were checked against the published methods and scope. The incumbent and candidate were proprietary, and paired traffic, exact configurations and private readouts were unavailable. The production results were not reproduced.
- The Latent Space transcript and the migration write-up report different CPU figures with differently specified measurement scope. Both accounts remain in the source records. The assessment relies on the checking method.
- No separate published peer-reviewed replication of the production API migration was found. The papers are evidence about related verification methods and failure modes.
- The final migration thresholds, false-approval rate by tier, and effectiveness of the proposed skill additions remain open. The brief’s example and eval prompts are illustrative.

## Preservation check

- [x] Each source used for a conclusion has provenance, an access date, extracted claims and limitations in the [source records](sources.md).
- [x] Contradictory evidence, duplicate claims, exclusions and inaccessible internal evidence are documented.
- [x] The [brief](brief.md) links to the evidence and the current catalog owners, with recommendations bounded by the available sources.
