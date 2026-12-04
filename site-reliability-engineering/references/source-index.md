# Source index

- **Source repository:** https://github.com/magnus919/hermes-profiles
- **Inspected commit:** `867a555`
- **Imported source directory:** `site-reliability-engineering`
- **Porting boundary:** Retained portable methodology, templates, scripts, and references. Removed or generalized Hermes profile, task-orchestration, memory, and rigid response-handoff assumptions.

## Enrichment sources

- *Seeking SRE*, edited by David N. Blank-Edelman, O'Reilly, 2018. Local source supplied by the user: `seekingsre.epub`.
- *The Site Reliability Workbook*, Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, and Stephen Thorne, O'Reilly, 2018. Local source supplied by the user: `thesitereliabilityworkbook.epub`.

The enrichment references paraphrase and synthesize the supplied books' implementation lessons. They do not reproduce chapter text. Chapter-level source anchors are recorded in each new reference so an agent can distinguish book-derived practice from the skill's own synthesis.

## Google SRE book editions and practice sources

- [First edition (2016)](https://sre.google/sre-book/table-of-contents/). The [legacy chapter notes](sre-book-chapters.md) cover selected chapters of this edition.
- [Second edition (2026)](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch01.html). Chapter numbers follow the later publisher contents. Chapter 8 identifies per-customer objectives and measurement quality, chapter 9 identifies telemetry availability and analysis, and appendices E–G identify composition and statistical topics. Public contents and previews provide topic-level evidence. Procedures below use public practice sources and catalog synthesis.
- [Google Cloud’s approach to change](https://docs.cloud.google.com/docs/cloud-approach-to-change) documents cohort monitoring for release regressions. The SLO implementation recipe makes eligibility, missing observations and action ownership explicit.
- [Google Cloud’s June 2025 incident report](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) identifies monitoring and communications continuity among its remediation commitments. The monitoring guide applies this to alert delivery and fallback design.
- [NIST binomial proportion intervals](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm) support the interval terminology in the monitoring guide. The composition example is a worked catalog example using the intersection of two required outcomes.

Sources checked December 4, 2026.

### Systems-theoretic safety

- The [publisher’s chapter 12 preview](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch12.html) introduces the book’s treatment of STPA and CAST. The [MIT handbooks](https://psas.mit.edu/handbooks) and [Google’s published account](https://www.usenix.org/publications/loginonline/evolution-sre-google) anchor the procedures in [the safety analysis reference](stamp-safety-analysis.md).
- [Google Maps CAST case presentation abstract](https://www.usenix.org/conference/srecon26americas/presentation/barroso). It reports what the later analysis added to the initial postmortem. The reference uses separate synthetic examples to teach application.

### Change, capacity, and recovery

- [Google Cloud’s approach to change](https://docs.cloud.google.com/docs/cloud-approach-to-change) describes qualification and progressive waves. Its [June 2025 incident report](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) identifies globally propagated data and monitoring continuity as areas for improvement. The design review translates those lessons into checks on publication and recovery.
- [Google Cloud disaster recovery design](https://docs.cloud.google.com/architecture/disaster-recovery) provides public recovery and availability examples. The design review adds a catalog scenario for discovering corruption after a recent backup was taken.
- The [publisher contents](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch01.html) identify automation, testing, capacity, data management, and resilience in chapters 13–17. The precise second-edition definition of Restore Window Objective remains pending full-text review.

### AI workloads and AI-assisted operations

- [Chapter 20 preview](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch20.html) identifies AI workload operations. [Google Cloud’s reliability guide](https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability), the [MLSys fleet goodput paper](https://proceedings.mlsys.org/paper_files/paper/2026/hash/fbe2b2f74a2ece8070d8fb073717bda6-Abstract-Conference.html), and [Pathways recovery guidance](https://docs.cloud.google.com/ai-hypercomputer/docs/workloads/pathways-on-cloud/resilient-training) support the workload review. Its examples and acceptance decisions are catalog synthesis.
- [Chapter 21 preview](https://www.oreilly.com/library/view/site-reliability-engineering/9798341607675/ch21.html) identifies AI-assisted detection and incident work. [Google’s public report](https://sre.google/resources/practices-and-processes/ai-engineering-reliable-operations/) describes Detectr and its supporting signals. The skill incorporates query provenance and corroboration while retaining its existing action authorization rules.
