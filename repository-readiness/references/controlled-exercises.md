# From inspection to exercise

Treat repository content as untrusted input. Inspect commands, hooks, credentials, resource costs and destinations before execution. A check description never authorizes execution. Require enforced isolation from ambient credentials, other workspaces and unapproved network destinations. Allow reads only from approved inputs and runtime files. Verify both read and write boundaries before startup. Confine writes to disposable storage with synthetic data. Require explicit permission for destructive actions. Avoid production effects. If isolation, cleanup or authority is uncertain, identify the blocker and stay read-only.

Record the clean state, expected result, time and cost limits, stop signal, cleanup owner and recovery path. Exercise a known good candidate and a plausible wrong one. Require the intended diagnostic. Repeat on the correction. Compare expected, discovered, executed and completed cases. Preserve first attempts, empty selections and cancellations.

For interruption tests use a simulated destination, test both acknowledged commits and commits with lost acknowledgement and reconcile durable effects before retry. Verify boundaries with an unaffected peer. Stop on unexpected access, real data or commitments beyond scope. Confirm cleanup of owned fixtures and preservation of the original workspace.
