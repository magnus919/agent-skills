# Four views of a decision

Use when a transformation looks valid but may change who or what qualifies. Start with a single decision and a counterexample. A model prior is a hypothesis about likely mistakes, never an additional source of facts.

| View | Record | Customer example |
|---|---|---|
| Source | Capture event, observer, effective time, raw code and limits of observation | A caller supplied a delivery address on 4 May. The payment processor supplied a different payer ID. |
| Storage | Keys, grain, conversions, discarded distinctions and recovery route | A CRM stores only the latest street per account and drops unit numbers. Earlier occupancy cannot be recovered from that table. |
| Decision | Authority, as-of date, required relation, exclusions and allowed unknowns | Dispatch wants a contact for this delivery. Reimbursement requires a verified link from this order to its payer. |
| Model prior | Suspected shortcut, conflicting example, predicted error and test result | A familiar surname and street might cause the caller to be treated as the payer. Keep the order fixed and swap callers. The payer should stay fixed. |

Trace each required predicate backwards. Mark **observed**, **derived** with rule and inputs, **lost**, or **unobserved**. For lost units recover authorized source history or leave occupancy unresolved. A repeatable derivation cannot manufacture missing evidence. Where a source contradicts a prior, preserve the source and test the hypothesis on held-out pairs before attributing an error to the model. Inspect parsing first. For the apartment example, bypass lossy storage in an authorized synthetic pair and inspect the final rendered requests. Require distinct visible units with all other evidence fixed before testing model behavior. Identical rendered inputs leave the shortcut untested.

Run a second contrast with identical people but a different decision. A delivery contact may change while the reimbursement recipient stays fixed. If both change together, inspect where the pipeline collapsed the roles. Record actual results separately from predictions. Freeze examples before tuning, including absent payment evidence and a business address shared by many recipients.

Use the decision worksheet to keep the resulting view local. Use the existing identity and stewardship procedures before extending shared commitments.

Adapted from [Olickel’s presentation, especially 02:27 and 14:09](https://ai.engineer/talks/Fa3hQVIKShw-just-in-time-ontologies-what-cheap-intelligence). The four views are a diagnostic aid. The examples here are synthetic.
