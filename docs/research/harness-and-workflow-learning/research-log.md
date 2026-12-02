# Source and evidence ledger

Sources accessed December 2, 2026. The investigation read both seed articles,
followed Cornell slides to the original system card, inspected relevant studies
and checked current documentation. [Synthesis](research-brief.md)

| Source | Material evidence | Limit |
| --- | --- | --- |
| [Lambert, Interconnects](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post) · [Cornell slides](https://natolambert.com/slides/2026/cornell-post-training/talk) | Frames model-managed context and multi-agent scaling as research questions. Separates speed and attainable quality. | Hypotheses and cited examples. |
| [Anthropic system card §8.12.3](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=193) | 1, 10, 30 and 100 agents, with three 24-hour runs per setting. The Lean result is the weighted share of 49 statements the kernel verified. Earlier time points separate larger teams more than the 24-hour point. | Fixed time, separate concurrency levels, vendor evaluation. The score is partial formalization and the experiment does not isolate economics or messaging. |
| [Kim et al.](https://arxiv.org/abs/2512.08296) · [s³](https://arxiv.org/html/2611.08615v1) · [Scaling Discovery](https://arxiv.org/html/2609.21032v1) | Controlled benchmark comparisons motivate attention to task shape and resource budgets. Independent attempts and communication controls help attribute gains. | Different tasks, protocols and training interventions limit transfer. |
| [Shao et al.](https://arxiv.org/abs/2609.37725) | Report gains from model-edited context in some benchmarks. In the small-model experiment before training, the edited-context arm scored 28.8% versus 34.7% for summaries, with lower estimated compute. | Modeled FLOPs and benchmark scores do not demonstrate billed savings or recovery integrity. |
| [MacManus interview with Corazza](https://latent.space/p/canva/) | Canva describes editable artifacts, a nine-dimension rubric used in model development, and overlapping functionality across surfaces. | No controlled estimate of the effect of corrections. |
| [Yuan et al.](https://aclanthology.org/2024.eacl-long.169/) · [Coactive learning](https://proceedings.mlr.press/v235/tucker24a.html) · [Misra et al.](https://arxiv.org/abs/2601.19055) | Human-in-the-loop analysis of elicited feedback informed metrics and prompt refinements. Edit-learning studies motivate controlled tests of weak signals. | Rubric dimensions moved differently. The cited edit-learning experiments simulate feedback. |
| [Copilot telemetry](https://arxiv.org/abs/2205.06537) · [METR redesign](https://metr.org/blog/2026-02-24-uplift-update/) | Acceptance rate predicted perceived productivity better than edit persistence. Productivity research reports selection and time-attribution problems under concurrent agent use. | Observational associations and study-specific outcomes. |
| [Canva REST generations](https://www.canva.dev/docs/apps/rest-apis/reference/generations/) · [MCP image generation](https://www.canva.dev/docs/apps/mcp/tools/generate-image/) | Both document asynchronous image generation and editing with different inputs and operation details. | Documentation establishes overlap. Live conformance and edit observability are unmeasured here. |

Article aggregators, unsupported architecture rankings and untested claims of
competitive advantage were excluded. The quoted studies provide provenance for
the methods and the illustrative examples use synthetic data.
