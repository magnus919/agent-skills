# Eve workshop and production harness checks

The workshop was reviewed using auto-generated English captions. Source
inspection used Eve revision `41d3f710bd7e8e86b88a2f093984b8600baa06e8`.
The workshop illustrates the design problems. The pinned sources identify
contracts to check against the installed release.

| Workshop | Transferable check | Primary source |
| --- | --- | --- |
| [Caller permissions, 10:11](https://youtu.be/8ySD9XA19_Y?t=611) | Verify current identity, access to prior records and delivery audience. | [Eve steering policy](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/docs/concepts/security-model.md) |
| [Workflow suspension, 13:20](https://youtu.be/8ySD9XA19_Y?t=800) | Recheck grants at dispatch and reconcile repeated effects. | [Eve recovery semantics](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/docs/concepts/execution-model-and-durability.mdx) |
| [Sandbox separation, 17:12](https://youtu.be/8ySD9XA19_Y?t=1032) | Observe when a sandbox starts and the policy it retains on resume. | [Live sandbox options](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/docs/sandbox/vercel.mdx#live-sandbox-options) |
| [Tool and skill changes, 20:11](https://youtu.be/8ySD9XA19_Y?t=1211) | Compare actual selection and task outcomes as available capabilities change. | [Eve eval assertions](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/docs/evals/assertions.mdx) |
| [Channel testing, 41:24](https://youtu.be/8ySD9XA19_Y?t=2484) | Verify signed callbacks and rendered delivery independently of model behavior. | [Public Slack modal fixture](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/e2e/fixtures/agent-channels/evals/slack-modal-submit.eval.ts) |

Maintainers confirmed that Eve's Slack and Teams sessions are thread-scoped.
Optional per-speaker keying was an open proposal on December 8, 2026.
The catalog's offline example uses invented records and verifies the teaching
model. Production Slack and Teams behavior requires separate runtime evidence.
[Eve issue #7190](https://github.com/vercel/eve/issues/7190)

The [routing pilot evidence](routing-pilot.md) records the loopback model,
installed sets and per-prompt outcomes.
