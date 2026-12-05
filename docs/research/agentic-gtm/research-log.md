# Agent-assisted GTM research log

2026-12-02 · [Research brief](research-brief.md) · [Source records and claim ledger](evidence.md)

## Scope and repository baseline

The decision is which vendor-neutral methods merit inclusion in the agent-assisted acquisition material. The scope is sales and acquisition decisions, the reasons behind the architecture and operating model, relevant comparative and adverse evidence, and a feasible test in an existing workflow. Compared the proposal against upstream `main` at `88e8841c278b24a3070773c76ea4d591b5e034ed`. Research files use the repository's existing `docs/research/` convention.

## Search and retrieval history

| Pass | Query or retrieval target | Result and disposition |
| --- | --- | --- |
| Orientation | Supplied video ID and organizer's event schedule | Web browsing initially could not open the short link. Groktocrawl through the configured execution path retrieved the canonical YouTube page and transcript. The public event schedule was confirmed in the web browser service after Groktocrawl reported a block page on that URL. The schedule adds session identity and context. [E1](evidence.md#e1) |
| First-party follow-up | Searches for the speaker, memory and evals, plus engineering writeups about the revenue architecture | Groktocrawl scraped three engineering articles. Their detailed claims are retained under E2–E4. Three first-party writeups and a talk are one company's account. [E2](evidence.md#e2) [E3](evidence.md#e3) [E4](evidence.md#e4) |
| Comparative studies | Searches for randomized or controlled AI-assisted sales, sequential funnels, and work-design effects | Groktocrawl retrieved the SME lending abstract and the pharmaceutical field paper. The credit-card paper's publisher route was inaccessible to the web tool, so the author manuscript supplied the study design and results. [E5](evidence.md#e5) [E6](evidence.md#e6) [E7](evidence.md#e7) |
| Focused Groktocrawl search | Randomized AI-assisted outbound and B2B qualification. Read the first eight results and the next eight from the returned continuation. | Most hits were vendor content or duplicates. The independent B2B scoring paper and its primary full text informed the simpler baseline and temporal validation criteria. [E8](evidence.md#e8) |
| Deep Research | Groktocrawl multi-query, multi-pass investigation seeded with the video and three engineering articles | Completed. Two passes planned 11 queries and attempted 117 URLs, with 89 sources retrieved and 28 failures. A gap check still flagged six uncovered queries, including independent within-channel pipeline comparisons. The case report and synthetic benchmark were checked against their retained source text. [E9](evidence.md#e9) [E10](evidence.md#e10) |
| Follow-up from Deep Research | Trace dormant-lead deployment from an aggregator to company reports | Groktocrawl located and retrieved Salesforce's first-year report. The separate October usage report was blocked on retrieval, so its lead and meeting counts were excluded. The secondary aggregator was used as a lead only. [E11](evidence.md#e11) |

## Capture and media coverage

The English Groktocrawl YouTube extract covered introduction through the end of the audience Q&A. Anchors in E1 come from the publisher's description. The adapter returned continuous text without per-utterance timestamps or a confidence measure. Read the sections relevant to the research question, including the question about wider marketing and the lower-response report. No interpretation depends on slide content, delivery, or exact wording. The source records paraphrase the transcript and public pages, with direct pointers for recovery.

| Groktocrawl capture | SHA-256 of retrieved response or identified source text |
| --- | --- |
| E1 recording metadata and transcript | `ac4867df90cdbbd7dfe8ad0e9668601943cfe77de96eb7ced38c875a683d7e5d` |
| E2 memory writeup | `5ba7dee2bab2864693d916e6f94b72ce1f05a0e589a6947321d278c4d51e2a65` |
| E3 vertical AI writeup | `434a076eec86a40a4d1c0eded8500563ef648a89a958790930a7188b6daceedd` |
| E4 revenue architecture writeup | `fbd269e1534a6a79bc4bfecb235c54789b4548d58a05a23998f96de5f82a06c2` |
| E6 lending conference abstract | `d935f7c79c22a3305b0916c341b349df84d480abcd998d5e4ebb437bf1833998` |
| E7 pharmaceutical sales study | `0bd45945f15c6f98a802102f334708fcab0d7eeb019d58769d7f09ef2a5e5670` |
| E8 retrospective B2B scoring study | `641f08e1bb9394f8448e342b85427f2be2024c1918b068e7a1f8e513719be486` |
| Deep Research terminal response | `2383e44096e77090ef8969051eb3c191b149feb5cc016a327ff148c8093540d0` |
| E9 agency case, source text in Deep Research | `eb5e5b227d2cca1b3ad0fda6b4dc0b8cbae2bcd2ead602baf79ca45e5a0bcc16` |
| E10 synthetic benchmark, source text in Deep Research | `550e540b572c5a174ae22e311ab50258e6fd6579a5f8bf193e73513898b85d3d` |
| E11 first-year deployment report | `0b2f91693dc1748e1c80faa07f5f56fd8642f952b01d99c60e7faba86b870ba0` |

## Exclusions and gaps

- Deep Research's source-text coverage applies to the 89 retrievals it retained. Candidate failures and uncovered queries limit search completeness. The generated synthesis served as a discovery aid. Retained conclusions were checked against the cited original material.
- Deep Research surfaced vendor surveys, practitioner identity and memory guidance, and sales simulations. Excluded the surveys from the outcome evidence because they mainly self-report adoption and perceived returns. The architecture guides duplicate design guidance or lack efficacy evidence. The additional simulation offers simulated results rather than a further live comparison. The retained synthetic benchmark illustrates task-level evaluation only. [E10](evidence.md#e10)

- Third-party video summaries and social mirrors were omitted once the primary transcript was available. They repeat the original claims and add no independent outcome evidence.
- The [AI Dev event description](https://ai-dev.deeplearning.ai/agenda/building-world-class-gtm-into-an-agent-learnings-from-monaco-for-monaco) describes a related session by the same speaker. The reviewed evidence already captures the architecture points from that description, which adds no comparative outcome.
- Customer-support productivity research and online storefront agents were screened for relevance. They concern different handoffs and outcomes from B2B sales acquisition. General AI adoption surveys and product pages were excluded for the same reason or because they lacked a useful comparison.
- Monaco's commercial benchmarks, platform-specific tooling, and market positioning are retained only where needed to assess the architecture, the reported results, and their limits. A within-channel estimate of qualified B2B opportunity lift due to the reported memory, re-engagement, or lookalike workflow remains open.

## Durable artifact inventory

| Artifact | Coverage |
| --- | --- |
| [Source records and claim ledger](evidence.md) | Source-level extracts, comparisons, access date, limits, and transcript chapter locators for E1–E11 |
| [Research brief](research-brief.md) | Cross-source conclusions, catalog gap, proposed pilot and eval cases, and open questions |
| [Transfer map](transfer-map.md) | Fifteen evidence-linked practices, existing catalog owners, proposed workflow examples, and eval coverage |
| This log | Search history, evidence disposition, capture identifiers, and exclusions |

All eleven retained evidence records are linked from the brief or retrieval log, and the independent and first-party results retain their own source and limits. Raw captures were working copies. Source pages and chapter links provide the durable source locations.
