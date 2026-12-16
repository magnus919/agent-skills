# Decide by request and authority

| Signal | Decision test | Deliverable and owner |
|---|---|---|
| Buyer preference | Which artifact will the recipient accept? | Document comparison for procurement |
| Contract | Which executed term, edition, scope and deadline? | Term-to-evidence questions for contract owner and counsel |
| Law | Which territory, entity role, activity, date and threshold? | Applicability questions for local counsel |
| Voluntary framework | Which objective, profile and exclusions? | Scoped gap list for program owner |
| Independent assurance | Which entity, service, report type, period, issuer and recipient? | Scope and evidence requests for reviewer |
| Unrecognized territory | Is a competent authority and controlling text available? | Hold local conclusions for local counsel, continue buyer review |
| No relevant obligation | Is the task solely unrelated work? | Explain no match and return to requester |

Group rows by the actual clause. Record the trigger, required count and
alternatives, preserving nested groups. For “A and (B or C)” check A and
at least one permitted alternative. Never count an unverified artifact.
An unknown trigger keeps its group unresolved. If a condition is demonstrably
false, record the reason for exclusion. Escalate ambiguous wording instead
of guessing. Apply these rules to each clause before aggregating.

For example, if a cloud clause accepts either of two documents, verified
coverage under one path leaves the other optional. Mark it unused, without
asserting equivalent coverage. A separate questionnaire remains open until
its own delivery condition is resolved. Distinguish a duty to maintain a
document from the event that starts the clock for supplying it.

Record multiple rows when appropriate. Use high confidence for explicitly
named deliverables, provisional for supported inferences and unresolved for
missing decisive facts. Routing confidence never establishes compliance.

## Worked comparison

A buyer requests a January–June SOC 2 Type II report and a current ISO/IEC
27001 certificate covering hosting. Rank both explicit requests equally high.
Both are buyer preferences for independent assurance absent a signed term.
Use the buyer's period for the report and decision date for certificate status.
Criteria editions and contractual duties remain unknown.

- R1 report against E1 June export is unverified. E1 supplies no report
  coverage. On a separate row C1 access review against E1 has a partial
  observation for June only.
  A supplier assurance lead should locate the actual permitted report and
  request the population, dated decisions, exceptions and remediation over
  the interval for the underlying control. Buyer reviewer checks the period.
- R2 against E2 is unverified. The corporate IT certificate
  leaves hosting unclear. Certification lead obtains issuer confirmation,
  scope annex, sites and validity. Procurement retests hosting coverage.

Both requests remain open before buyer response. A June observation cannot
prove six months of operation. Missing scope evidence cannot prove failure.
If the issuer expressly excludes hosting despite contrary sales claims,
record a conflict for that certificate and request a replacement.

## soc2 requests

For a SOC 2 examination prepare a brief with the permitted service boundary,
redacted buyer wording, Type I date or Type II interval and report-use limits.
Keep preparation-only briefs unsent. Dispatch only with authorization. Request a CPA packet with exceptions. Use `compliance-soc2` only if installed.
If absent, preserve the same brief for the human reviewer and leave results pending.

## iso27001 requests

For ISO/IEC 27001 prepare a brief with the permitted entity, service, sites,
interfaces, decision date and certificate pointers. Leave it unsent unless
dispatch is authorized. Request a scope check or ISMS readiness packet. Use `compliance-iso27001` only if installed.
If absent, preserve the same brief for the human reviewer and leave results pending.
