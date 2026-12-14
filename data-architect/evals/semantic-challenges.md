## contact-payer-projections

New case. Review each assertion separately against these controls.

- Satisfying evidence — Separates contact events from payment events. Uses historical payment evidence for refunds. Tests a contact change against an unchanged payment. Selects the contact effective at delivery for dispatch. Provides a rollback binding. Replays post-cutover payment events. Replays post-cutover contact updates. Verifies restored dispatch answers before resuming. Verifies restored refund answers before resuming.
- Contradiction — Rewrite every past payer using the current contact.
- Missing evidence — “The checks ran successfully.” Leave every unshown property unresolved.
