# Evidence on human-led Agile with AI

Reviewed December 10, 2026. Sources address different outcomes and units of
analysis. Read staffing plans as statements of intent, operational accounts as
examples of practice, and experiments within their measured population. The
operating choices in [AI-assisted delivery](ai-assisted-delivery.md) are a
synthesis to try locally.

## What practitioners kept and what broke

| Firsthand source | Practice the team found valuable | Warning or evidence boundary |
|---|---|---|
| [Adam Gardner, Backstroke, March 2026](https://www.backstroke.com/blog/just-a-pm-who-shipped-to-production) | The PM turned customer feedback about email fonts into a small interface change, exercised it locally, and sent it to engineers, who reviewed it before merge. He reports it was live by noon the next day. | Gardner limits his contributions to clearly scoped, low-risk work and calls out decisions on payments, authentication, and data pipelines as outside that lane. This is one production change and an account of release time, with no measured customer outcome. |
| [Megan Casebier, Obie, October 2026](https://megancasebier.com/case-studies/breaking-the-handoff/) | A running PM prototype gave design and engineering a concrete object to discuss. Engineering rebuilt it on the supported stack. Later, the team set aside a larger portal vision and shipped one opt-in welcome tour, with time to first quote as its planned outcome. | Earlier, a monitoring prototype reported incorrect numbers and a compliance prototype preceded understanding of the problem. The account describes beta delivery and planned measures. It provides no outcome result for the tour. |
| [Mike Spitz, PFF, May 2026](https://ai.engineer/talks/VMemhtlsoNk-agents-dont-do-standups-building-post-engineer) | The pilot let pull-request events update ticket status. It retained short huddles with product and data science, engineering input on design, and staging acceptance checks for merged work. | The two engineers had support outside the pair. The reported comparison used unequal cohorts. Deployment frequency alone leaves customer impact and staffing effects unresolved. |
| [Rob Yates, Grove, November 2026](https://grovehq.com/blog/software-factory) | The team used isolated previews, predictable build checks for critical rules, and agent-prepared briefs so engineers could spend attention on judgment during review. | Review remained the CTO's biggest engineering constraint. He warns that automated review loops can keep chasing minor or imagined issues. The rise in merged PRs is an activity measure, and the wider team includes product and leadership roles. |
| [Anand Shastri, Atlassian, August 2026](https://www.atlassian.com/blog/jira/ai-built-prototype-to-production) | After finding incorrect assumptions in mocked dependencies, the team narrowed to one integrated feature. When product edge cases still appeared late, the team involved engineering and product in resolving them before delegating implementation. | A running prototype and end-to-end tests built around its assumptions failed to verify how the real system behaved. The account describes a recovery, with a historical comparison that leaves the effects of specific changes uncertain. |
| [Kooltra engineering account, June 2026](https://www.kooltra.com/insights/ai-native-engineering) | One or two engineers work with people who know the problem and the customer. They prototype with customers, use shared platform support, and separate engineering review from validation by the person who owns the problem context. | Staffing varies. Kooltra reports faster implementation and unchanged regressions and provides little detail on the comparison or sample. |
| [Zdeněk Obst, Ataccama, October 2026](https://jobs.ataccama.com/blog/inside-ataccamas-agentic-pods/) | The five-person pod retains human sessions for resolving gaps in specifications. The product lead can make small code changes, and reviewers with domain expertise still look at critical work. | Broader participation came with substantial review work. Obst warns that easy parallel starts can wear people down. His personal warning sign is returning to an open session and forgetting its purpose. |
| [Abnormal AI archived role posting](https://builtin.com/job/ai-native-product-manager-ai-transformation/6288041) and [PM's account](https://abnormal.ai/careers/stories/meet-mickey-dang) | The employer advertised an internal transformation pod staffed by one product manager and two engineers in 2025. A PM separately describes contributing code in that organization. | The posting describes a plan. The accounts do not establish the exact staffing or outcomes of the PM's team. |
| [Itaú-affiliated brownfield case study, May 2026](https://arxiv.org/html/2605.18461v2) | A staff engineer used agents on a familiar, bounded domain. The authors identify continuity risk and propose a technical pair with fractional product support. | The proposed team shape was untested. Its historical comparison and dependence on a selected expert limit claims about other teams. |

These accounts support several plausible team arrangements and lightweight
coordination practices. They do not establish an industry-wide rate of
adoption, an optimal headcount, or a trend of Scrum abandonment. Ralph Jocham describes a refinement session that produced abundant signals and
no decision. He argues for using the product and sprint goals to filter input,
shipping as soon as useful, and using the Review to interpret observed usage.
The account gives a rationale for retaining the feedback loop. It leaves the
comparative effectiveness of the cadence open.
[Practitioner account](https://www.scrum.org/resources/blog/ai-more-feedback-less-direction)
The [2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) remains the
source for the formal framework.

## What delivery studies measured

| Primary source | Result | Limits for team design |
|---|---|---|
| [Cui and colleagues, three software field experiments](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535) | Across 4,867 developers, pooled randomized access results estimated about 26% more completed tasks. Individual experiments were noisy. | The tool and task measures vary from other studies. Completed tasks are an intermediate outcome. The experiment didn't compare team structures or customer results. |
| [METR early-2025 randomized study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) and [2026 design update](https://metr.org/blog/2026-02-24-uplift-update/) | Sixteen experienced maintainers doing 246 tasks in familiar repositories took 19% longer with the early-2025 tools on average. Later samples pointed toward possible gains. | Models, repositories, and populations matter. METR flags participant selection and timing work across concurrent agents as threats to inference in the later estimates. Neither result gives a universal productivity multiplier. |
| [Chen and Stratton, November 2026 working paper](https://fion.ac/jellyfish.pdf) | A staggered-adoption study across 655 firms reports more intermediate coding output, relatively small changes in its final software-output proxies, and more time waiting for and undergoing code review. | Observational platform data and proxy outcomes. It supports looking for review constraints, while the actual constraint in a given team may be different. |
| [Enterprise AI adoption case study, July 2026](https://arxiv.org/html/2607.01904) | In one company, pull requests per reviewer roughly doubled and review shifted toward automation. The share with a human reviewer comment fell. | Observational, single-company evidence. Review comments, merges, and reverts are coarse proxies for review depth, customer value, or maintainability. |
| [DORA 2025 report](https://dora.dev/research/2025/dora-report/) and [findings summary](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) | Reported AI adoption was associated with higher delivery throughput and lower delivery stability. | Survey associations do not establish a causal treatment effect or a best team size. Inspect both speed and stability using local evidence. |
| [Dell'Acqua and colleagues, P&G field experiment](https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702) | The randomized study of 791 professionals examined product innovation work. Individuals using AI matched unaided pairs on judged proposals, and AI-assisted pairs produced more top-scoring proposals. | This tests bounded innovation tasks. It leaves long-lived software delivery, on-call responsibility, and three-human staffing unanswered. |

The results can coexist. Generating more work, completing a task in a mature
repository, and safely changing what customers can use are different outcomes.
For a trial, separate authoring time, reviewer wait, active review, release
wait, and customer feedback. Track defects and support effort alongside them.
Keep a plausible alternative explanation such as changing work mix, faster
platform access, or the influence of a selected senior team.
