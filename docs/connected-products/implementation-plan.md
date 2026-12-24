# Connected products implementation plan

Magnus authorized planning on 2026-12-24 against the [research brief](README.md) at 2b8a181d. This plan covers catalog content, offline tooling, evaluation and discovery. Implementation, publishing, supplier contact, spending and device provisioning are outside this planning turn.

## Delivery sequence and responsibility

Use two reviewable PRs. The implementing contributor owns dependencies, evidence and integration until accepted. The catalog maintainer reviews scope and merge readiness. Roles below describe work that one contributor can perform. Estimates are relative to one another, with no assumed staffing or release dates.

| Work | Owner | Input → observable completion | Depends on |
|---|---|---|---|
| A · baseline and handoff | Catalog integrator | Pin current main, inspect triggers and eval IDs, capture baseline routes, agree common example below | Research package |
| B · build decision | Hardware author | [Recorder](recorder.md) → independently usable build packet and five reviewed cases | A |
| C · order decision | Sourcing author | [Economics](economics.md) → independently usable comparison, tested calculator and five reviewed cases | A |
| D · PR 1 integration | Catalog integrator | Both owners discoverable separately and together, mixed change scenario reconciled | B and C |
| E · PR 2 reverse routes | Existing skill authors | Four scoped changes with stable-ID eval coverage and preserved adjacent routes | D merged |
| F · acceptance | Catalog reviewer | Compare against A, record capability and limitations per route, verify generated artifacts and CI on reviewed head | E |

Expected critical path A → C → D → E → F because C includes calculator implementation and contract tests. B can run alongside C and becomes critical if build evidence takes longer. Draft E probes during B/C. Serialize generated catalog edits at D and E. Recheck main and overlapping contributions before either PR. Carry the research files into PR 1 if still local.

## A. Shared example and decision contract

Use one fictitious recorder with a versioned BOM, board, shell, firmware, app and service combination. Give it an intended market, batch, evidence dates and an unresolved microphone change. Carry the same identifiers through both packets. Distinguish sourced, measured, assumed and missing inputs. Redact sensitive data. Put ownership, hold reason, next evidence, responsible reviewer and affected revision on each decision.

Hardware sends critical characteristics, approved alternatives, test limits and release status to sourcing. Sourcing returns exceptions, quote basis, supplier and lot identity, lead times and exposure. A conditional quote can precede design freeze. Neither a cheap quote nor a passing prototype authorizes shipment. If a companion skill is absent, supply the handoff fields and complete the local decision. Never depend on sibling files being installed.

Capture baseline results for the cases below including current selected owner, loaded references, omitted evidence and unsafe conclusions. Keep discovery probes separate from output manifests.

## B. Create hardware-product-development

Own the question “What can we commit to building next?” Start with the smallest experiment distinguishing a phone, adapted supplier product, custom carrier and custom design. Support entry at any build stage and an explicit stop when the product premise fails.

- Route from SKILL.md to focused references for architecture and budgets, mechanical and electrical integration, design for manufacture and test, engineering/design/production validation, market evidence intake and field support. Keep named platform commands with esp32-development.
- Provide fillable templates for the revision record, requirement-to-test matrix, build review, station challenge and field containment. Include a worked example with failed evidence. Require stage-specific objectives, test configuration, threshold basis, disposition and revalidation triggers. Avoid universal quantities or certification promises.
- Exercise the five [brief cases](README.md#how-to-test-the-proposal). Require a stop criterion for phone substitution, host review for a changed enclosure, 90% first-pass versus 98% final yield, affected serial bounds for a microphone swap, and rollback recovery of recordings. Challenge with successful boot and unreadable old files.
- Exit when a reader can distinguish permission to prototype, tool, pilot or ramp and can identify what blocks the next commitment. Test a non-ESP product to detect platform lock-in.

## C. Create manufacturing-sourcing

Own “Which offer, if any, should we accept and on what conditions?” Accept a supplied product definition without requiring design work. Support non-electronic orders.

- Add references for design and licensing rights, supplier identity, factory capability, comparable quotations, negotiation, payment timing, inspection and remedies, shipping lanes and import evidence. Provide RFQ, supplier comparison, inspection agreement and deviation templates. Record named delivery point, currency, date and excluded charges. Keep rates and legal determinations external and dated.
- Ship a standard-library Python calculator under scripts/ with documented JSON input and output, fixture files and scripts/test_*.py. Use decimal money, explicit rounding, one currency per comparison, accepted versus started units, setup recurrence, service horizon and dated cash events. Show net contribution, saleable cost, obsolete downside and peak funding. Reject impossible yields, zero denominators, mismatched currency, duplicate charge IDs and missing required amounts. Represent uncertain rates as explicit scenarios.
- Reproduce $12,600 versus $33,000 through arrival, $50.40 versus $132 at 250 sales, −$6.21 contribution and $9,540 versus $12,600 pre-receipt funding. Test delayed settlement, repeat setup, seller-borne scrap and overlapping deposits. Never infer a tariff or insured credit line.
- Use the five sourcing cases in the brief. Test unavailable SDK rights, incompatible delivery points, excess inventory, deferred payment and a safety failure despite a passed sample. Exit with a conditional recommendation, explicit unresolved inputs and next negotiation or hold action. No automatic outreach or order placement.

## D. Integrate both owners in PR 1

Include SKILL.md, one-page README, relative references, templates and schema-v1 evals for each. Add catalog and trigger discovery entries using existing conventions. Link the two by actual skill name. Route software rollout to release-engineering and regression strategy to qa-methodology. Their existing outputs suffice for this slice.

Run each skill in isolation and both together. In the mixed example, require sourcing to surface the proposed substitution and hardware to reopen acoustic, driver, test and applicability evidence. Reject silent revision replacement. Compare with a single combined instruction set on identical prompts and record context loaded, missing handoffs and output usability. Resolve overlap before widening discovery.

## E. Enrich existing owners in PR 2

| Existing skill | Change and observable new case | Preserve |
|---|---|---|
| esp32-development | Add outbound routing and a production handoff example. A request for 500 units returns board and framework identity, measurement gaps, station interface, recovery constraints and linked build and quote decisions. Accept incoming budgets and return evidence. | Bare boot loop, I2S debugging and firmware recovery stay local |
| electronics | Add an assembled-device verification handoff. A changed microphone returns component limits, measurement conditions and affected assembly tests to hardware. | Standalone bias and power calculations stay local |
| product-lifecycle | Add a physical delivery branch at commitment and lifecycle review. A paid launch with no pilot evidence exposes separate demand, build and order decisions. | Software-only adoption reviews keep existing path |
| ai-operating-economics | Add a service-lifetime worked case and handoff. Compare active months, heavy usage and quality against available service budget. Send resulting scenarios to sourcing. | Pure freight or BOM arithmetic stays outside this skill |

Inspect each current manifest before adding cases. Preserve existing IDs and attribution. Keep detailed methodology in its owner. Change descriptions only where baseline discovery misses the intended request. Route customer interviews and demand tests to existing product-discovery and product-experimentation without broadening either.

## F. Verification and recovery

For each PR record base SHA, candidate SHA, changed skills and selected case IDs. Keep PR 1 at two eligible skills and PR 2 at four. Split additional work before exceeding five. Use the repository development environment and current workflow arguments.

1. Check YAML, imperative triggers and exclusions, README sections, reference paths, body and reference budgets. Run the repository skill, quality and reference validators. Check test discovery with python3 scripts/check-skill-tests.py --check and run calculator tests directly.
2. Run python3 scripts/test-eval-validation.py, python3 scripts/validate-evals.py and python3 scripts/eval-coverage.py --modified-from BASE_SHA with the recorded base. Test each revised assertion against satisfying, contradictory and omitted evidence. Store challenge notes beside evals.
3. Regenerate gen-claude-marketplace.rb, gen-codex-plugin.rb and gen-llms-txt.rb under scripts/ with Ruby and --write, then run without it. Inspect discovery in generated outputs and actual isolated installs. Verify reverse links resolve after merge.
4. Compare baseline and candidate positive, ambiguous and negative probes. Review actual outputs against the worked cases. Keep schema validity, CI execution, advisory model judgments and human review separate. Record missing runs as unassessed. Hold affected routing on lost specialist discovery, unsupported shipment advice, broken examples or incorrect arithmetic.

If PR 1 fails, correct or withdraw the affected slice and remove unresolved references before retrying. If PR 2 regresses local work, revert its affected routing and associated eval edits together, preserving PR 1. For full rollback undo reverse routes first, then remove new owners and regenerate indexes. Preserve research, historical evidence and prior IDs. Recheck baseline probes after recovery.

## Future investigations

These are independent enhancement questions. Keep initial coverage in the owners above until evidence supports a split.

- [Industrial design #1149](https://github.com/magnus919/agent-skills/issues/1149)
- [Mechanical engineering #1150](https://github.com/magnus919/agent-skills/issues/1150)
- [Manufacturing quality engineering #1151](https://github.com/magnus919/agent-skills/issues/1151)
- [Product compliance #1152](https://github.com/magnus919/agent-skills/issues/1152)
- [Supply chain management #1153](https://github.com/magnus919/agent-skills/issues/1153)

Open evidence risks include real factory representativeness, jurisdiction changes and absence of measured recorder performance. Use explicitly synthetic fixtures, refresh authoritative sources at implementation and keep real-world qualification outside catalog test claims.
