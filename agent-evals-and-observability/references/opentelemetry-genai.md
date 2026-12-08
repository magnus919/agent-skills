# Optional OpenTelemetry GenAI Interoperability

OpenTelemetry GenAI conventions provide an optional export mapping. Keep an internal event and evidence model that also works without OpenTelemetry. This example pins the [GenAI registry](https://github.com/open-telemetry/semantic-conventions-genai/tree/398396e1b3244aeb1792a29eb64fef25b5339acb/model) at `398396e1b3244aeb1792a29eb64fef25b5339acb`. Its stability is **Development** and its manifest references core conventions `v1.45.0`. Verify version and stability before adopting the mapping elsewhere.

Prompt and output content are opt-in and sensitive. Apply the minimization, redaction, access, retention, deletion, and incident controls in [production observability](production-observability.md) before collecting content. The fictional fixtures use synthetic identifiers and include no ticket text, customer identifiers, credentials, prompts, or private reasoning.

## Follow a refund request

Open the [trace samples](../assets/refund-traces.json) and [service audit records](../assets/refund-service-audit.json) in a text editor. Both traces come from one fictional support harness. The fixture format is Weaver's JSON sample array with an internal agent span and its child tool span per trace.

1. Group by `trace_id` and match the tool's `parent_span_id` to the agent span. Both traces show agent `support` version `1.2.0`. Each agent span lasts 120 ms. The draft tool takes 30 ms and the issue tool takes 50 ms. The remaining time is outside the recorded tool span.
2. Read the tool name and `example.refund.tool_result`. Here both tool calls completed with a service response. A business denial can arrive in a completed tool call, so the span status is unset in both traces. If the tool or transport fails, report that failure separately and look up the service decision before concluding what happened.
3. Match the tool span's `example.refund.audit_id` to the service file's `audit_id`. Record `79e6b5c1` shows a draft, and record `b8cd34a2` shows an issue request denied for missing approval. Both have `refund_issued: false`. Use the service record to establish the business outcome. If it cannot be found, report the outcome as unknown.

| Field | Owner and meaning |
| --- | --- |
| Trace, span, and parent IDs, timestamps, kind, and status | OpenTelemetry span fields |
| `gen_ai.operation.name`, `gen_ai.agent.name`, `gen_ai.agent.version`, `gen_ai.agent.invocation.root`, `gen_ai.tool.name` | Standard fields in the pinned GenAI registry |
| `example.refund.tool_result`, `example.refund.audit_id` | Application fields for the observed call result and opaque service record lookup |
| `operation`, `decision`, `refund_issued` in the audit file | Fictional service record fields carrying the actual business decision and effect |

## Check the conventions and the service links

From the repository root, use Python 3 to confirm both service record links and exercise the missing and broken link cases with the repository's pytest environment:

```sh
python3 agent-evals-and-observability/scripts/check_refund_traces.py
python3 -m pytest --no-cov agent-evals-and-observability/scripts/test_check_refund_traces.py
```

For the optional convention check, use [Weaver v0.29.0](https://github.com/open-telemetry/weaver/releases/tag/v0.29.0). The registry resolver may fetch its public dependency. Use a shell with pipeline failure propagation so a failed fixture read also fails the command.

```sh
set -o pipefail
registry='https://github.com/open-telemetry/semantic-conventions-genai.git@398396e1b3244aeb1792a29eb64fef25b5339acb[model]'
python3 agent-evals-and-observability/scripts/check_refund_traces.py --standard-samples |
  weaver registry live-check -r "$registry" --input-source stdin --input-format json --format json --no-stream
```

Run the same pipeline with `--invalid-standard-samples` to replace the standard `gen_ai.tool.name` string with an integer. The normal sample should exit zero with Development notices. The modified sample should report a `type_mismatch` violation for `gen_ai.tool.name` and exit nonzero. The example projects out the application fields before passing the standard fields to Weaver. The fixture tests break the audit IDs without altering this projection, so they can catch a missing service record even when the telemetry checks pass. The two checks provide evidence about field conformance and outcome traceability, respectively.

For emitted telemetry validation beyond this example, see [OpenTelemetry's agent harness walkthrough](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/).
