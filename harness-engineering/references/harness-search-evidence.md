# Evidence for fixed-model harness search

The research here informs [the candidate comparison procedure](harness-search.md).
The results below are author-reported. The review traced the video transcript to
the linked primary sources and inspected the scoring-fix record. It did not
reproduce the model rollouts or benchmark grades.

## Video and description coverage

| Source | What it supports | Boundary |
|---|---|---|
| [Hugging Face video and transcript](https://www.youtube.com/watch?v=yZS9o1nhwBw) | 0:00–2:58 frames frozen-model search and the legal benchmark. 2:59–5:21 introduces decomposition. 5:22–7:53 covers trace-informed proposal and evaluation. 7:54–11:57 covers deliverables, repeats, and selection. 11:58–15:15 covers metrics and intervention families. The closing section previews follow-up. | The spoken recap pairs 4.2% all-pass with 43% pooled. The primary report gives 83.3% pooled for that development result and different held-out figures. The video calls promotion statistically significant. The report describes a practical noise margin. |
| [Niklaus report and interactive figures](https://huggingface.co/spaces/joelniklaus/harness-optimization) | Public LAB tasks, fixed DeepSeek-V4-Pro, separate Sonnet judge, candidate lineage, held-out results, limited model transfer, and measurement failures. | The 24-task search set covers limited failure modes. The 100-task test is held out from the search and drawn from public LAB tasks. It establishes no result for the private LAB-AA cohort or for production legal work. |
| [Mismanaged Geniuses Hypothesis](https://alexzhang13.github.io/blog/2026/mgh/) | Motivates testing whether task decomposition and composition explain a system bottleneck. The authors give an example of decomposition learned with RL on a simpler task. | The RL example changes the model. Use the hypothesis to motivate a comparison against a fixed-model single-agent baseline with matched budgets. Measure integration and failure propagation when testing delegation. |
| [Lee et al., Meta-Harness, §§3–5 and Appendix A](https://arxiv.org/html/2603.28052v1) and [project walkthrough](https://yoonholee.com/meta-harness/) | Prior candidate code, scores and trajectories are selectively accessible via files. The proposer inspected rejected variants and tested whether a shared prompt edit confounded two structural changes. | The project page describes the common loop. The paper supplies each experiment's actual split and comparison. Trace access improves diagnosis in the studied search setup. It gives no license to expose unrestricted production traces. |
| [Harvey's original LAB design](https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark) | Realistic inputs, multi-artifact deliverables, and criterion-by-criterion grading with whole-task credit conditional on every criterion passing. | Inspect benchmark version, split, grader, evaluation harness, and acceptance definition before comparing numbers. |
| [Artificial Analysis LAB-AA v1.1](https://artificialanalysis.ai/evaluations/harvey-lab-aa) | A separate implementation using Stirrup, 120 private tasks, three rubric judges, and a material-hallucination gate on its headline all-pass score. | Its raw pooled rate is measured before that gate. Treat historical ranks mentioned in the video as snapshots rather than parity evidence across implementations. |

## What changes the engineering decision

**Diagnose delivery before buying capability.** Niklaus reports 63.1% → 83.3%
pooled and 0% → 4.2% all-pass on development, and 63.4% → 80.1% pooled and
0% → 5.0% all-pass on the held-out set. The largest development step moved
72.8% → 79.2% pooled after rescuing correctly scoped deliverables that the
consumer could not discover. Matter checks, transport repairs, and early prompt
playbooks addressed different failure modes. A held-out all-pass of 5.0%
still means most jobs failed whole-task acceptance. [Results and candidate landscape](https://joelniklaus-harness-optimization.hf.space/#results)

**Freeze the measurement machinery as carefully as the executor.** The report
describes 24 development tasks with three trials each. Its final search blend
combines pooled rate, all-pass, and a token penalty with a one-point margin.
That margin is experiment-specific. A manual penalty change allowed a dominated
challenger to beat a stale incumbent score. The correction recomputes both
under the current policy. First-turn provider failures also distorted the
Nemotron comparison until the adapter retried the transient failure. Report
provider reliability and timeout policy alongside quality. [Promotion rule and appendix](https://joelniklaus-harness-optimization.hf.space/#appendix),
[scoring correction](https://github.com/JoelNiklaus/harness-optimization/commit/bd46bac264017263a555542ca5c93dead1f2a614)

**Preserve a strong domain baseline and verify transfer by component.** In this
experiment the stock LAB harness outperformed all three general harnesses
evaluated on the same model and tasks. The cross-model test used a mid-lineage
candidate. Its pooled gain was +14.4 points for DeepSeek V4 Flash and +0.4
for Nemotron-3 Ultra. The report attributes the near-flat result to offsetting
transport and prompt effects. Validate that explanation with component
comparisons before shipping a shared layer. The search tried more code-only
variants than prompt-only variants, so the candidate rankings give weak
evidence about their relative value under equal search budgets. [Cross-model transfer and limitations](https://joelniklaus-harness-optimization.hf.space/#results)

**Label the kind of generalization each experiment measured.** Meta-Harness
reports a classification improvement over ACE with lower context use
(7.7 points and roughly one-quarter of the context tokens), and a retrieval
gain over no retrieval of 4.7 points averaged over five held-out models on
200 math tasks. The gain over BM25 averaged 1.3 points. TerminalBench-2
used the same 89 tasks for search and final evaluation. Manual and string
audits examined benchmark-specific leakage. Qualification for unseen coding
work needs separate tasks. [Meta-Harness paper, §4](https://arxiv.org/html/2603.28052v1#S4)

**Follow-up linked in the channel's pinned comment.** Grubel evaluated seven
LAB due-diligence tasks with six agent models and one fixed deliverable writer.
Its design screens the data room, then accumulates source-linked workpapers
and consolidates them into a dossier. The reported 75–80% criterion range
includes a fine-tuned screener and uses a different judge. Use the comparison
to motivate a staged experiment that holds the writer fixed, varies retrieval
and working memory separately where possible, and measures stage latency and
lost decision-critical evidence. Attribute any additional gain from training
the screener to a separate model intervention. [Grubel study and Table 1](https://grubel.ai/notes/co-specialization-of-model-and-harness.html)
