# Evidence behind the agent orchestration patterns

The [talk](https://www.youtube.com/watch?v=IA6tr2Vq-3s) points to the
[speaker's Google Cloud article](https://x.com/googlecloud/status/2123428849262248255).
The article cites research for its five patterns. The talk adds advice on
passing user instructions through a coordinator and a demonstration of a
combined workflow. This reading records what the cited studies evaluate and
what transfers to [the handoff](https://github.com/magnus919/agent-skills/issues/916)
and [council](https://github.com/magnus919/agent-skills/issues/917) changes.

| Pattern | Study and experimental setting | Implication for the catalog |
|---|---|---|
| Separate builder and verifier | [Huang et al., §§2–4](https://arxiv.org/html/2310.01798v2) found that intrinsic self-correction on reasoning tasks could fail or lower performance without external feedback. [Panickssery et al., §§3–5](https://arxiv.org/html/2404.13076v1) found recognition of outputs from the evaluator's own model and a relationship with preference, using summarization/evaluation tasks and controlled fine-tuning experiments. | A fresh context reduces exposure to the builder's reasoning. The verifier still needs the original requirements and independent evidence. The studies leave the effect of a second coding agent on a particular repo task open. |
| Split work into lanes | [CooperBench, §§3–6](https://arxiv.org/html/2601.13295v2) allocates two peer agents features that can conflict at integration. Messaging reduced merge conflicts for several models without a significant gain in joint success. [Kim et al., version of record](https://www.nature.com/articles/s42256-026-01268-y) compares single-agent and four multi-agent topologies across benchmark domains. The benefit varies with task structure, baseline capability and topology. [Li et al., §§3–5](https://arxiv.org/html/2610.10263v1) switches dynamic concurrency on and off inside three coding harnesses. Bounded SWE-bench tasks showed no aggregate improvement within any harness; selected long-horizon settings benefited. | Split on independently checkable outcomes and stable interfaces. Retain a baseline and verify the integrated result. Disjoint files can still encode incompatible assumptions. Benchmark deltas are configuration-specific. |
| Best of N | [AlphaCode, §§3–4](https://arxiv.org/html/2203.07814v1) sampled candidates, filtered with example tests, and clustered outputs on generated inputs before submitting a small set to the contest judge. [Brown et al., §§2–4](https://arxiv.org/html/2407.21787v3) distinguished finding a correct candidate in the set from identifying it. Their headline SWE-bench Lite increase is coverage with automatic verification. The tested majority and reward selectors plateaued on math tasks. | Keep the selector explicit and test it on held-out cases. The chance that some candidate is correct is an upper bound on the result the workflow can return. |
| Council of models | [Wang et al., §§2, 3.3](https://arxiv.org/html/2406.04692v1) fed peer outputs into subsequent layers for synthesis and compared synthesis with a ranker. Model diversity helped in their AlpacaEval ablation. [Verga et al., §§3–5](https://arxiv.org/html/2404.18796v2) independently scored outputs with a panel of smaller judges and measured agreement against human references or rankings. Their cost comparison reflects the specific models and prices, and latency was not explicitly measured. | Proposal diversity, synthesis and evaluator diversity are separate experimental factors. Neither study isolates hidden authorship or validates a panel selecting architecture proposals. Treat rank stability as a diagnostic and check decision quality against a curator or reference separately. |
| Specialist reviewers | [Porter, Votta and Basili](https://www.cs.umd.edu/~basili/publications/technical/T92.pdf) tested systematic scenarios assigned to student teams inspecting software requirements specifications. [ChatEval, §4.1 and Table 3](https://arxiv.org/html/2308.07201v1) tested persona diversity in a debating LLM text-evaluation panel. Its same-role condition equaled single-judge accuracy in the reported FairEval ablation, while diverse roles improved it. | Give reviewers distinct evidence questions. The two studies cover requirements inspection and text evaluation respectively. They leave the effect of role specialization on code defect detection uncertain. |

## How the evidence changes the proposed work

- **Handoff fidelity.** Passing a user's exact words at 10:15 is the speaker's
  operational technique. The cited studies identify coordination failures,
  including failure to act on a clear message and failure to honor a commitment.
  The handoff should carry the controlling revision or scoped excerpt. An action
  or artifact check establishes whether the recipient used it, while the
  recipient's effective authorization still governs execution.
- **Council comparison.** Store author identity outside judge inputs and treat
  remaining style cues as possible leakage. Where useful, cross-check with a
  judge from a different family. Switch order without changing candidate text,
  rubric or model. [Zheng et al., §3](https://arxiv.org/abs/2306.05685) measured
  position and self-enhancement bias in open-ended answer judging. This
  motivates a sensitivity check. It does not turn a stable vote into external
  verification or settle whether the advice is useful.
- **Combined loop.** The talk describes the full sequence as practitioner
  experience and shows a demo. Evidence about individual mechanisms leaves the
  combined workflow's relative quality, cost and latency unresolved.
