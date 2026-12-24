# Reverse ETL delivery

Start with the destination contract. Freeze the source audience and compare membership to the last successful version by tenant and external identity. Confirm upstream completeness before interpreting a drop. Distinguish leaving a segment, clearing an attribute, revoking consent and deleting an account. Explicitly authorize destructive actions. Current suppression overrides historical eligibility. Revalidate permissions and field ownership on every retry.

Validate uniqueness on both sides. Separate insert, update and no-op. Apply conditional writes using destination revisions to avoid overwriting manual edits. Use stable operation keys for identical effects only. Track outcome per item even when a batch returns success. Respect provider retry delays and keep failed payloads out of logs. For ambiguous outcomes query operation history or compare destination state and side effects before retry. Hold if evidence is unavailable.

[Hightouch AlloyDB](https://docs.hightouch.com/destinations/alloydb) illustrates optional removal behavior. [Stripe API v1](https://docs.stripe.com/api/idempotent_requests) illustrates finite key retention. Verify actual CRM behavior independently. Reviewed 2026-12-24. Close with reconciled receipts for delivered, suppressed, rejected and unknown items. Report incomplete delivery separately from warehouse success.
