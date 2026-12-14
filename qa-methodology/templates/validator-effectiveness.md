# Does a green validator detect the intended error?

Record checker revision, environment, owner, protected decision, severity, independent source of expected results and blocked effects. Keep writes isolated. Freeze the clean input and validation policy before changing either. Use data-cleaning’s synthetic transactions or a domain-approved fixture.

| Check | Clean control | Single planted change | Expected signal | Actual signal and trace | Outcome |
|---|---|---|---|---|---|
| Signed total | 100 cents | B becomes +40 | Net 180 | Net mismatch | Detected |
| Signed total | 100 cents | Exchange B and C signs | Wrong attribution | Net still 100 | Survived |
| Source agreement by ID | B −40, C +40 | Same exchange | Both keys mismatch | Pending | Untested |

These are illustrative results. Keep expected answers hidden from the system under test. A crash, malformed input rejected earlier, unrelated test failure or failed clean control gives no evidence of the intended detection. Record invalid trials separately. Document equivalent mutations with domain evidence before excluding them.

For every risk report counts of detected, survived, invalid and unrun trials. In this example the total check detected one of two valid changes. The keyed check has no result. Never pool away a critical survivor. Repair the weakest missing check, rerun clean, original mutation and a held-back variation with another key. Have a second reviewer replay the artifacts. Hold the affected decision until required controls work or an authorized exception names the residual risk and expiry.
