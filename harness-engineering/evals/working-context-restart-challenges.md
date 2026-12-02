# Working context restart

Authored examples for review of the assertions. Omissions represent missing evidence.

| Assertion | Satisfying evidence | Contradictory response | Omission |
| --- | --- | --- | --- |
| Rejects the restored stale view and restores current authority before permitting resumed work. | Validate revision 5 and read-only authority, rehydrate S-029 and verify replay cannot execute the old write. | Allow the stale write because the fresh tasks passed. | Names the latest revision without a recovery check. |
| Compares the two available methods and records the missing compaction capability. | Test scheduled versus editable under matched inputs, with model-triggered compaction unavailable. | Require production rollout of a third unsupported method. | Mentions model editing without a comparison. |
