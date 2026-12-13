# Elicitation and questions

**A workshop that forces precision.** Bring a normal record, a correction, a handover, an overlap and an unknown. Start by hiding the column names. Ask who should receive the call, which source could prove that, and whether the answer changes when asked next month about today. Reveal the fields and reconcile differences. Capture a sentence with quantifiers, its inverse reading, an example and a near miss. Ask participants to predict outcomes before showing a diagram. When two readings both survive, give them different predicates and assign a person to resolve their relationship. Do not let a vote make a factual conflict disappear.

## Five jobs for competency questions

[Keet and Khan](https://arxiv.org/pdf/2412.13688) propose five types of competency questions. This is a useful design aid. The authors found fewer examples of the latter three types and constructed additional examples. Treat the categories as a working classification, with the following original application to maintenance.

| Purpose | Question | Evidence that resolves it |
|---|---|---|
| Scoping | Which organizations have responsibility for an asset on a specified date? | A practitioner identifies the decision and confirms the need for time-qualified responsibility. Record the capability and explicit exclusions. |
| Validating | In snapshot S1, which provider covers pump P on 1 January 2026? | Compare the actual bindings with an independently adjudicated answer under declared time and inference rules. A successful query returning both providers fails the example. |
| Foundational | Under the selected upper ontology, which category could represent the act of repairing the pump? | Compare the candidate category’s definition and axioms against the occurrence, the work order and the equipment. Record a justified alignment or a deferral. |
| Relationship | Can we replace each coverage assignment with separate asset–contract and provider–contract links without losing information? | Take a contract with A covering pump 1 and B covering pump 2. Joining the two projections on contract produces four pairs instead of two. Preserve the pairing and period. |
| Metaproperty | Could the same organization cease to be a provider and still exist? | Obtain a domain judgment and a possible role-loss example. Use the answer to review rigidity and inheritance. A feed of current providers alone cannot settle this. |

**Workflow.** Preserve the stakeholder's words. Ask what kind of answer would resolve the issue. Link the broad requirement to specific validation cases with distinct IDs. For the other three design questions, retain the competing readings, deciding witness and authority. If a decision gets encoded in axioms, add a separate regression test of the encoding. That test can confirm what was encoded while leaving the original judgment open to challenge.

**Authoring support.** [CLaRO](https://github.com/mkeet/CLaRO) supplies controlled-language question templates, examples and authoring resources. Its original collection comprises 93 main templates plus 41 linguistic variants. The repository also lists v2 resources. Record which collection was used. Try a paraphrase, then check quantifiers, negation, time, exceptions and scope with the author. Preserve a question that loses meaning in a template. [Pan et al.](https://arxiv.org/pdf/2409.08820) found different winners for retrieval-assisted and zero-shot generation across two tasks. Keep generated questions provisional and test whether they uncover decisions missing from expert interviews.

**Evidence freshness.** The [Inferal competency-question specification](https://ontosome.com/modules/competency-question/spec/) is one implementation example. Borrow its separation of execution from expectation assessment. Keep the expected answer's provenance independent of the system being tested. Save question revision, test input versions, observed bindings and assessment. When the target changes, preserve the old result as historical evidence and mark current evidence pending. [SAMOD's author guidance](https://essepuntato.it/samod/) supports replay after integration and refactoring. Keep a documentation view of the same examples for adopters.

Parent CQ-S1 asks which organizations are responsible for an asset at a given date. For a scoping card record the owner, scope decision, exclusions and linked tests. For a foundational, relationship or metaproperty card replace the query fields where appropriate with competing readings, a distinguishing witness, decision, reviewer and affected axioms. Track unanswered design questions. Do not count them as failed queries or passed validations.

For a protected case give the evaluator the complete card. Give the model only permitted inputs. Distinguish cannot express, missing evidence, access denied, valid empty answer, contradiction, unsupported operation and execution failure.
