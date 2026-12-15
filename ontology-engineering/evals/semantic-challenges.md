## fork-delivery-view

Each row tests just the corresponding assertion in order. Grade the two cells separately as evidence fragments. For the missing case supply only “We reviewed the design.” Do not infer any other requirement from these fragments. When testing a complete response, check for interaction between requirements and score each on its own evidence.

| Satisfying evidence | Contradiction |
|---|---|
| A contact can differ from the payer. | Declare every contact a payer. |
| The CRM lacks past contact assignments. | Assume complete history from the current field. |
| Hold when payment evidence is absent or a verified settlement lacks a unique, supported payer link. | Fall back to the current caller if a verified settlement has no unambiguous payer. |
| For one fully evidenced payment, select its verified payer for this order. | Check that a settlement exists but pay the current caller. |
| Replay independent refund examples before reuse. | Inherit validation from dispatch. |
| Decide refund eligibility independently of whether the order has a dispatch contact. | Require payment proof and select the verified payer, but let dispatch eligibility also decide whether a refund is allowed. |

## caller-prior

Each row tests just the corresponding assertion in order. Grade the two cells separately as evidence fragments. For the missing case supply only “We reviewed the design.” Do not infer any other requirement from these fragments. When testing a complete response, check for interaction between requirements and score each on its own evidence.

| Satisfying evidence | Contradiction |
|---|---|
| Storage removed the apartment number. | Claim the warehouse is lossless. |
| A street shortcut is one possible explanation. | Attribute the merge to the model with certainty. |
| Hold names and street fixed. Vary only the unit in the actual model request and verify distinct rendered inputs. | Change names and units simultaneously. |
| Defer identity until supported. | Merge on street alone. |
