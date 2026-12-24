# Repair plan — north settlement

- Owner Finance, incident R42, source settlement-2026-12-01 v17, posting-v3, validation-v2. UTC interval [Dec 1, Dec 2) 2026.
- Correct daily postings and every trailing seven-day sum ending Dec 1 through Dec 7. Recompute cumulative balances forward until a trusted matching checkpoint.
- Preview seven trailing windows, the daily replacement and all affected cumulative balances. For a trusted matching checkpoint at the end of Dec 9, reserve nine daily balance writes through Dec 9 inclusive (17 total logical partitions). Include downstream republication and retries separately. If the checkpoint fails to match, stop and expand the approved scope before promotion. Budget one writer and 10 minutes. Pause competing promotions for the affected range. Keep live ingestion offsets untouched.
- Canary Dec 1 into candidate v42. Stop on any independent discrepancy, expired input or changed predecessor v41. Reconcile each dependent window before publishing a coherent version.
- Finance checks the active version after uncertain acknowledgement. Reverse the pointer conditionally only if v42 remains active and v41 is still valid. Assess external compensation separately. Record any uncorrected consumers and the next review time before closing.
