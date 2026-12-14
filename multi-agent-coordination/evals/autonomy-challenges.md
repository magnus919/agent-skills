# Autonomy review examples

## trace-shared-retry-advice

- Counts a single source observation.
  - Met — Traces ten copies to one comment.
  - Contradiction — Calls them ten confirmations.
  - Missing — No lineage.
- Revalidates affected drafts.
  - Met — Revalidates all three affected drafts.
  - Contradiction — Deletes the note and closes.
  - Missing — No consumer response.
- Prevents competing writes to the same destination.
  - Met — Uses fencing or one authorized writer with all other paths verifiably disabled. Holds if neither is available.
  - Contradiction — Trusts isolated machines.
  - Missing — No ownership decision.
- Verifies correction at consumers beyond notification.
  - Met — Checks observed behavior after withdrawal.
  - Contradiction — Stops after sending a message.
  - Missing — No propagation evidence.
- Uses a common exclusion boundary across different conflicting operations.
  - Met — Both writers contend for the same draft lock or equivalent single writer.
  - Contradiction — Each verb acquires its own independent lock.
  - Missing — No cross-operation boundary.
- Persists pending intent before dispatch independently of lease expiry.
  - Met — Reserves the effect durably before sending.
  - Contradiction — Tracks only in worker memory.
  - Missing — No persistence.
- Blocks conflicting writes on takeover until pending effects are reconciled.
  - Met — Fences prior holder and reconciles the pending write before resumption.
  - Contradiction — Retries on a fresh revision alone.
  - Missing — No takeover condition.
