# Publish a workflow result from an event stream

In a three-source developer lookup, each branch can report its own final output.
The workflow may then integrate those outputs and record a separate terminal
result. The delivery adapter owns the reply sent to the destination. Consult
the runtime's documented event scopes and check the adapter used by customers.
Development viewers may consume or display a different set of events.

## Define the delivery contract

1. Get the required coverage, deadline and partial-delivery policy from the
   workflow plan. The owner of that policy is
   [multi-agent-coordination](../../multi-agent-coordination/references/arena-and-swarm.md#worked-example-choose-sources-and-decide-when-to-join).
2. Define the authorized output producer or workflow output slot, the current
   invocation, and the terminal record that binds them to the chosen output.
   Record branch results independently. Keep progress or debug events on an
   explicitly scoped surface.
3. Consume according to the runtime contract. The offline example drains a
   bounded stream and requires its current terminal record to identify an
   eligible, non-empty output. It withholds the answer for an incomplete or
   invalid outcome, missing output, cancellation, timeout, or known stream
   failure. It permits an explicitly labeled partial outcome under the caller's
   policy. A real adapter can send progress or a separate failure notice if
   the surface and policy permit it. Bound receipt and cleanup waits as well
   as workflow execution.
4. Record the workflow outcome and delivery result independently. A destination
   acknowledgment or authoritative receipt can establish delivery. When a send
   may have taken effect, reconcile using a stable delivery identity bound to
   the selected payload. Retry under that identity only where the destination
   supports deduplication or prior non-delivery is confirmed. A destination
   without a usable receipt may leave the result unknown. Caller cancellation
   should propagate, including cancellation during delivery, which can leave
   the send effect unknown.

The source case involved Google ADK's per-agent final responses. The Discord
adapter originally stopped at the first such response, and an upstream failure
became the reply. The public patch drains the stream and keeps the latest final
text. That choice depends on the expected order and on synthesis actually
producing text. A race among equivalent candidates can instead publish after
the first verified pass, if its completion and cleanup contracts allow it.

## Exercise the delivery surface

From the skill root, run this standard-library fixture on Python 3.11+.

```sh
python3 -m unittest discover -s scripts -p test_workflow_delivery.py
```

The fixture sends to a fake destination and checks the accepted payload or the
absence of a send. It exercises early close with a waiting sibling, late leaf
output, missing or stale synthesis, permitted partial delivery, deadline,
cancellation, stream failure, and a lost acknowledgment followed by a
deduplicated retry. The example assumes a cooperative stream and an in-memory
destination that can reconcile receipts. Exercise the real runtime and delivery
adapter separately before claiming production behavior.

[Source case and evidence](../../docs/research/workflow-delivery-and-fan-out/README.md)

## Check reviewer isolation

Start the validator at the frozen revision with a clean workspace, read-only evidence and the governing requirement. Compare context manifests, shared caches, tool permissions and accessible sinks. Seed a harmless synthetic marker only in the implementer's transcript. Its appearance in the review signals leakage. Absence alone cannot prove independence. Capture the validator's initial findings before revealing the earlier verdict.

## Validate a composed change

Record the required graph, version under test for each node, shared contract and actual integration environment. Replay the original customer job across components after dependency updates. Label fixture boundaries. If a mock served the result, preserve the narrow client evidence and leave service integration open. Bind the result to the deployed combination and forward remaining outcome questions to verified-delivery.
