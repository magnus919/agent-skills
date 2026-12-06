# Plan to apply the five rules to the existing catalog

The [claim ledger](README.md) accounts for all five rules and the forecast. The existing Tan/Pocock plan covers a wider inventory. This change adds one connected case that starts with an authorized synthetic scheduled intake and ends at a separately controlled external send.

| Pull request | Scope and owner | Acceptance |
| --- | --- | --- |
| 1 · Research and plan | Retain the timestamped claim ledger, source checks, negative evidence, and scope decisions under `docs/research/`. | Each rule links to its existing catalog owner. Reported figures retain their attribution and research limits. |
| 2 · Apply the workflow | `verification-methodology` owns the verdict and runtime evidence. `ai-governance` owns the dispatch decision. `harness-engineering` owns routing the recurring failure into a durable check. Place the example in their existing references with stable eval cases. | A realistic scheduled path uses a test destination and a separately owned expected result. A visually correct draft with an unexpected recipient fails. A passing dry run and stale send approval still hold dispatch. A held-fixed regression check fails for the right reason on the defective version and passes on the repair and a valid neighboring case. |

Land the research before the implementation so the second PR can refer to a stable evidence record. Drafting the cases can overlap the first PR’s CI. Keep both changes based on current main. Validate the catalog and manifests, review the actual diff, and run the applicable GitHub checks on the proposed head. Confirm main and its checks after landing. Use the hosted checks for resource-heavy validation. Keep schema validation, workflow smoke, and actual behavior claims distinct.

| Risk | Mitigation and recovery |
| --- | --- |
| Repeating guidance already delivered after the Tan/Pocock research | Use one shared scenario with three decisions. Reuse the existing references and their vocabulary. |
| Giving a passing check authority to send, or treating the demo as production evidence | Exercise only synthetic inputs and a sink. Review the execution grant separately and hold when the audience, content or schedule changes. No workflow or dispatch permission is created by these edits. |
| Training an eval to reward a checklist response | Use distinct checks for evidence, verdict, and decision. Challenge each case with a plausible contradictory answer and an omission. Keep prose claims available for reviewer judgment. |
| Example or criteria later drift | Correct or revert the affected reference and its eval together, check companion links and rerun the same validation. Keep source notes available for future reassessment. |

The implementation is complete after both PRs land and the integrated example can be traced through the three existing owners. A later pilot can compare matched workloads, with a fixed acceptance bar, before drawing any conclusion about verification budget or review throughput.
