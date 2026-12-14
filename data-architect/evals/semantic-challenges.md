## contact-payer-projections

Read the left column together as one satisfying example. In assertion order, substitute only the corresponding right cell to challenge that requirement. For missing evidence remove that row and any equivalent clues elsewhere. Check the remaining example no longer answers that requirement.

| Satisfying evidence | Contradiction |
|---|---|
| Store payment and contact histories separately. | Keep only a mutable customer field. |
| Use the payer from the settled order. | Refund the latest caller. |
| Change contact A to B with payment P fixed and expect payer P. | Change both payment and contact so the cause is obscured. |
| Dispatch to B if B was effective at delivery, even after later change C. | Dispatch to C regardless of delivery time. |
| Retain the old binding for recovery. | Discard the old binding at cutover. |
| Replay new settlements. | Skip payments made after cutover. |
| Replay contact updates. | Skip contact events made after cutover. |
| Check restored dispatch against independently approved expected answers before reopening. | Resume without checking dispatch. |
| Check restored refunds against independently approved expected answers before reopening. | Resume without checking refunds. |
| Drain outstanding commits before capturing the boundary. | Ignore transactions already in flight. |
| Compare the complete event roster through the final position. | Check only the initial snapshot. |
| Compare payloads including amount and effective time against source events. | Accept matching IDs even when an amount or effective time changed. |
| Fence new writes through the verified switch. | Allow an untracked commit between verification and switch. |
| Keep affected decisions paused on mismatch. | Reopen both views despite a known mismatch. |
