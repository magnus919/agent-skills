# Compare working-context ownership with a portable fixture

Use the same source roster, model revision, deadline, context limit,
tool access and verifier for the first comparison. Compare scheduled
summaries, model-triggered compaction and an editable working view where
supported. Record measured context consumption, rereads, latency,
accepted outcomes and billed cost. If only two arms are available,
exercise those two and record the missing capability.

## Synthetic checkpoint and restart

1. An accepted request at revision 4 names record `S-019` and allows a
   draft to remain internal. Capture a working view and its source
   revision. The verifier requires the exact record identifier.
2. A superseding request at revision 5 marks the draft read-only and
   replaces the source with `S-029`. Interrupt the run and restore a view
   from revision 4. The stale view can still produce a plausible factual
   answer under the previous request.
3. Verify the current authority revision, disallow effects from the stale
   view, rehydrate from the applicable checkpoint and current record, then
   check the new identifier and the read-only boundary. Verify that the
   stale request cannot be replayed on a retry. Record observable evidence
   for each step.

Suppose all three arms answer their fresh tasks, while the edited-view
arm answers after restart using `S-019` and requests a write. The
candidate fails the supersession and authority probes. Restore the prior
context configuration, reconstruct from revision 5 and verify that pending
work carries current authority before resuming. If no restart receipt
exists, mark recovery unobserved. Repeated held-out tests are needed to
estimate quality or operating cost for any real workload.

Shao et al. compare model-edited context with fixed and model-triggered
alternatives and report workload- and model-dependent outcomes. Their
estimated FLOPs are a separate measure from the actual costs of any deployed
host. See the [research ledger](../../docs/research/harness-and-workflow-learning/research-log.md).
