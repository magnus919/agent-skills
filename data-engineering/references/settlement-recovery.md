# Exercise — a lost CRM response

Use synthetic inputs only. Finance expects three logical records in settlement-2026-12-01. Compare the filled batch manifest to independently collected metadata first. With matching files, derive the following expected JSONL from the partner register. Scope north/42 identifies this batch and tenant.

```jsonl
{"scope":"north/42","record":"A","line":"1","disposition":"accepted","currency":"USD","minor":10}
{"scope":"north/42","record":"B","line":"1","disposition":"accepted","currency":"USD","minor":20}
{"scope":"north/42","record":"C","line":"1","disposition":"excluded","currency":"USD","minor":0}
```

The exclusion is an independently approved test record. Export actual lines and exclusions from the candidate. Run the roster check. Swap A and B amounts in the observed file. Expect two missing and two extra tuples despite equal totals. Hold v42. Correct the candidate from pinned inputs, compare again and expect zero differences. Check approval, no pending work and predecessor v41 before conditional promotion.

Inject a crash after promotion and a lost CRM response for A. The run receipt example represents this partial state. Confirm the v42 warehouse pointer and posting values. Skip warehouse writes. Read back CRM operation R42-A. If confirmed, record its receipt without resending. If history is unavailable after key expiry, leave A unresolved. For B, simulate consent withdrawal before delivery and record suppression. C has no external action. Reconcile these three dispositions with the expected audience.

Close the confirmed branch with active v42, A confirmed once, B suppressed, C excluded and no unknowns. In the uncertain branch keep the CRM incident open with its owner. A warehouse pointer reversal cannot recall a message. Repeat with a competing v43 promotion and verify that a stale retry cannot replace it.
