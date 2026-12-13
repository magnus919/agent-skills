# Identity and taxonomy

## Commitments before syntax

1. **Identity.** Put two records on the table. Could they describe the same asset? Could the same serial number be reissued? Identify authority, scope, validity and collision policy. A replacement pump in the same slot has a different history. Give the slot, unit and record distinct IDs. Track merges and splits as reversible evidence-bearing decisions.
2. **Rigidity and dependence.** A service provider may stop providing service and remain the same organization. Under that interpretation, Organization as a subclass of ServiceProvider incorrectly forces all organizations into the role. Use an assignment carrying participants, effective interval, source and contract. Avoid assuming every provider is an organization unless people are excluded.
3. **Unity and parthood.** Ask what binds components into one unit and what repairs preserve identity. A motor can be part of a pump without being a pump. Direct component, transitive structural part, collection member and spatial containment need separate tests. Composing relations observed on different dates can fabricate a whole that never existed.

**Taxonomy review source.** [Guarino and Welty's original OntoClean article](https://cacm.acm.org/research/evaluating-ontological-decisions-with-ontoclean/) gives the basis for the role-loss test. Anti-rigidity requires that every instance could lose the property while continuing to exist. A single possible loss disproves rigidity but cannot establish anti-rigidity for the entire class.

**Try this vocabulary case.** A local food scheme covers only whole apples today. The [SSSOM tutorial](https://mapping-commons.github.io/sssom/dev/tutorial/) makes granularity visible through food examples. Introduce sliced fruit tomorrow. An unchanged label or source code may now hide a scope change. Recheck every exact mapping chain. Separate a decision to withhold a match from a missing row, and keep justification, mapping method and review status distinct. Use the [SSSOM paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9216545/) for the exchange model and record the actual implementation version.

**Definition review exercise.** For each draft definition have one practitioner classify examples using only the text and a second inspect the classification implied by the formal model. Compare outcomes on a new locale, changing role, disputed identity and insufficient evidence. A disagreement may require a clearer definition, a different axiom, a new concept or a narrower promise. Preserve the counterexample that prompted the choice.
