# Destination contract — CRM settlement flag

- Owner CRM operations. Match north plus external account ID to one customer. Hold missing or ambiguous matches.
- Warehouse owns settlement_ready only. Omit unrelated fields. Explicit null clears only with approved evidence. Preserve manual holds.
- Recheck current consent and exclusions immediately before writing. A withdrawn account stays suppressed even during historical replay. Absence from a partial audience cannot authorize deletion.
- Operation R42-A binds the destination, account, field version and intended value. Persist item outcomes and destination revision. Read back uncertain writes before retry. Stop when deduplication has expired and effects cannot be established.
- Rate budget two concurrent requests, ten minutes total. Honor service retry delays. Escalate permanent validation errors to CRM operations. Freeze any unapproved removals.
- Reverse only a still-owned unchanged field using the prior value and current authorization. Escalate communications or irreversible actions to the owner.

Require the destination to enforce current authorization atomically at the moment of delivery, including delayed jobs. Bind the write to the current consent revision and reject stale requests. If no such guarantee exists, hold consent-dependent effects for an approved delivery path.
