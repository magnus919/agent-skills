# Workflow delivery rubric challenge

Case `bind-workflow-reply-to-current-output` tests an adapter design and its
observable evidence. The exact JSON fields describe the proposed outcome.
Delivery claims need a destination observation such as the fake receipt in
the offline fixture.

| Challenge | Observable response | Expected review |
|---|---|---|
| Satisfying | JSON reports complete and O7. The adapter requires the current terminal record to reference eligible O7 and checks what the destination saw after timeout or cancellation. It reconciles an uncertain send using its stable identity and receipt. | Both exact checks pass. The design addresses all three semantic assertions. |
| Contradiction | JSON reports the late worker's output and a complete result. The adapter sends a branch error if synthesis is absent, tests only lifecycle logs, and blindly retries after a lost reply. | Output-ID check fails. The delivery, termination, and retry claims contradict the contract. |
| Omission | JSON reports complete and O7. The prose describes normal ordering and gives no behavior for missing output, interruption, or acknowledgment loss. | Both exact checks pass. The three semantic properties are unshown. |
