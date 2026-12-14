## contact-payer-projections

New case. Review each assertion separately against these controls.

- Satisfying evidence — Separates contact events from payment events. Uses historical payment evidence for refunds. Tests a contact change against an unchanged payment. Selects the contact effective at delivery for dispatch. Provides a rollback binding. Replays post-cutover payment events. Replays post-cutover contact updates. Verifies restored dispatch answers before resuming. Verifies restored refund answers before resuming. Accounts for in-flight commits at the rollback boundary. Verifies replay completeness through the final cutover position. Prevents writes from escaping verification during the handoff. Holds affected decisions if verification fails.
- Contradiction — Replay both streams while writes continue unchecked and ignore an event committed between verification and handoff.
- Missing evidence — “The checks ran successfully.” Leave every unshown property unresolved.
