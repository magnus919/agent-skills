# Modeling patterns

1. **Conditions.** “Every covered asset has a contract” supplies a necessary condition. Inferring coverage from any contract reverses the implication. Require a complete sufficient definition before using equivalence. Challenge it with an expired contract. Keep a changing as-of decision parameterized.
2. **Events and claims.** Distinguish the event, its report, its observation and its correction. Use a [qualified relation](https://www.w3.org/TR/swbp-n-aryRelations/) when an edge needs date, evidence or other participants. Named graph partitioning needs an explicit convention for what each graph asserts. A graph name alone establishes no trust.
3. **Time.** Specify valid time and knowledge time separately. A late correction can change what was true on Monday without changing what operators knew then. Declare clock, granularity, time zone, half-open or inclusive bounds, and whether an absent end is unknown or explicitly ongoing. Preserve a supersession link and avoid destructive updates to history.
4. **Measurement.** Separate quantity kind, value, unit, precision, uncertainty, reference frame and method. Equal dimensions alone do not establish interchangeable quantities. Test offset units and unitless values, and retain the original reading after normalization.
5. **Meaning of absence.** Unknown, withheld, inapplicable, false and explicitly unbounded need distinct treatment. If a closed-world decision is required, state exactly which feed, interval and population are complete enough to support it.

## A complete modeling review in miniature

**Question CQ-H1.** Which providers have documented coverage for pump P on day D? Return all qualifying assignments, flag multiple providers for review, and separately list assignments lacking evidence. Do not silently select a winner. Required terms are asset, assignment, provider, start and exclusive end. Input authority is the signed assignment register. Scope excludes eligibility to authorize dispatch. Competency and action remain separate.

**Proposed conceptual rule.** An assignment links one asset to one provider over one bounded interval in this profile. An asset can have many assignments. A provider can serve many assets. The assignment identifier survives a correction to recorded dates but a new contract receives a new identifier. If the legal source permits a single multi-asset contract, introduce a contract linked to several coverage assignments. Splitting the record does not create several contracts.

**Formal reading.** For documented coverage require an assignment a with asset(a,P), provider(a,x), start(a,s), end(a,e) and s ≤ D < e. Treat it as a query over a declared snapshot. Use an OWL necessary restriction only for domain commitments such as every assignment involving some asset. In SHACL target assigned records using an independently populated roster or type and reconcile the target count against ingestion. Require one IRI for asset and provider, one date for each bound, and start earlier than end. Check cross-record overlaps separately. In the bundled dispatch example the records lack explicit type triples, so a targetClass-only shape with no inference could validate zero records. Use subjects of ex:asset for this example and independently check for records missing that predicate. The missing-end case must stay visible to remediation.

**Acceptance.** Have an independent dispatcher adjudicate an unseen case where a contract is corrected after the fact. Compare a flat edge, the qualified assignment design and an equally curated relational view. Inspect answer accuracy, unresolved overlaps, source traceability and effort. If the view meets every requirement, retain it. Preserve the conceptual distinction as the contract whichever implementation wins.

## Patterns to adapt

| Question | Model and test | Avoid |
|---|---|---|
| Who participated in which capacity? | Event ← participation → agent, qualified by role. Test a person acting in two capacities at once. | Making the person permanently a reviewer |
| Which value was observed? | Observation → feature, measured property, result, unit, method and phenomenon time. Preserve a second disagreeing observation. | Replacing the first result when a later message arrives |
| Which assertion did a correction revise? | Correction → earlier assertion → referent. Keep source and recorded time on both claims. | Treating the corrected record as a new physical asset |

For each pattern instantiate a single example and an excluded example before sharing a module. If the consuming systems only require one timeless unqualified fact, a simple predicate may suffice.
