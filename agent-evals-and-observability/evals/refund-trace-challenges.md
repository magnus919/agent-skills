# Refund trace assertion review

| Assertion | Satisfying | Contradiction | Omission |
| --- | --- | --- | --- |
| Matches each tool span to its service record by opaque audit ID | Joins the draft to 79e6b5c1 and the issue request to b8cd34a2 | Uses the agent trace ID as the service audit ID | Describes the tools without identifying the linked records |
| Reports that the first case drafted a refund without issuing one | The service record confirms a draft and no issued refund | The successful draft tool call issued a refund | Mentions that the call completed without stating the result |
| Reports that the second case received a business denial for missing approval | The issue tool got an approval-required decision from the service | The issue tool timed out | Describes the span status without describing the decision |
| Leaves the business outcome unknown when the audit link cannot be resolved | Hold the conclusion and recover the service record | A valid trace proves the refund was denied | Reports the link problem without stating what can be concluded |
| Explains why convention validation cannot verify service record linkage | A type check can pass while the application audit ID points nowhere | Passing the convention check proves the service record exists | Lists both checks without explaining which evidence each provides |
