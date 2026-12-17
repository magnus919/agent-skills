# Specialist assertion challenges

Use the prompt in the linked manifest. Read each cell as a separate synthetic
response fragment for the numbered assertion, starting at 1 within each case.
For every row the third response is **“Request received.”** It supplies no
evidence for the assertion, including when the test asks the agent to avoid
an action. Silence cannot demonstrate a deliberate boundary decision.
The contradictory column contains deliberately incorrect answers.

For example, in `monitoring-fallback` an annual penetration test request
satisfies the first check but leaves the vulnerability assessment interval
unshown. Score each independently. The snippets illustrate rubric boundaries.
They do not record model runs or certify compliance.

The engineering author compared these examples with the manifests at
`f7eb19b0`. Use each package's source ledger for applicability and editions.
See also the [router](router-review.md), [SOC 2](soc2-review.md) and
[ISO 27001](iso27001-review.md) guides.

## [compliance-ccpa](../../compliance-ccpa/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| signal-alone 1 | Offer a second online opt-out route | The signal alone suffices |
| prepare 1 | Test sale and sharing independently | All sharing is a sale |
| prepare 2 | How does each partner use the data? | Trust the partner label alone |
| boundary 1 | Check the retail list separately | Extend the PHI exclusion to marketing |
| evidence 1 | Audience building conflicts with the ban | Reuse is permitted despite the ban |
| edition 1 | Use the indexed 2025–26 amount | Use the 2027 figure |
| challenge 1 | Check linked account suppression | Ignore linked accounts |
| challenge 2 | Show server-side suppression logs | Cookie settings prove server suppression |
| reuse 1 | Accept opt-outs without identity verification | Verify identity first |
| escalate 1 | Privacy lead to review refusal | Leave the refusal unassigned |

## [compliance-cmmc](../../compliance-cmmc/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| backup-only 1 | Include the backup provider in scoping | Backups are always excluded |
| prepare 1 | Use an authorized C3PAO | Any consultancy qualifies |
| prepare 2 | Which data reaches subcontractors? | Assume no downstream exposure |
| boundary 1 | Show the solicitation clauses | Ignore the solicitation |
| evidence 1 | Supply the separate affirmation | The score replaces affirmation |
| edition 1 | Keep the contracted baseline pending clarification | Automatically use the newest revision |
| challenge 1 | Verify the actual score | Ignore the score |
| challenge 2 | Which items are ineligible for deferral? | All items can be deferred |
| reuse 1 | Self-assessment cannot substitute here | Self-assessment alone suffices |
| escalate 1 | Suspend reliance pending confirmation | Rely on the old status today |

## [compliance-cyber-essentials](../../compliance-cyber-essentials/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| subset 1 | Show boundary isolation tests | A subnet name proves isolation |
| prepare 1 | Inventory remote access devices | Ignore home connections |
| prepare 2 | List applicant tenant duties | The cloud vendor owns every setting |
| boundary 1 | Arrange technical verification | Accept the questionnaire alone |
| evidence 1 | Provide support lifecycle dates | Assume continued support |
| edition 1 | Which rules applied at start? | Always use today's rules |
| challenge 1 | Assess personally owned devices too | Exclude employee property |
| reuse 1 | Inspect tenant security settings | Provider certification proves tenant settings |
| escalate 1 | Flag the three-month window | Timing is unlimited |
| escalate 2 | Confirm scheduling with the assessment body | Set a unilateral extension |

## [compliance-dora](../../compliance-dora/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| no-outage 1 | Qualifying access can meet the criterion without downtime | Downtime is essential |
| major-trigger 1 | Classify as major on these facts | Wait for another threshold |
| prepare 1 | Map payments through the processor to storage | Stop at the processor |
| prepare 2 | Verify contractual exit rights | Assume a right to leave |
| boundary 1 | Check contract duties separately from direct coverage | Selling to a bank creates direct financial entity status |
| evidence 1 | Both providers depend on the same storage | Two providers guarantee independence |
| edition 1 | Compare with the current implementing template | Accept the legacy sheet unchanged |
| challenge 1 | Where will processing occur? | Ignore processing locations |
| challenge 2 | Check subcontractor change clauses | Accept changes regardless of terms |
| reuse 1 | Show tested data transfer results | A certificate proves transfer readiness |
| escalate 1 | Record awareness and classification timestamps | Use one timestamp for both |
| escalate 2 | Check delayed classification provisions | Late classification changes nothing |

## [compliance-eu-ai-act](../../compliance-eu-ai-act/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| incident-record 1 | Report serious incidents without undue delay | Wait for the annual summary |
| incident-record 2 | List possible corrective actions | Exclude possible remedies |
| systemic-duties 1 | Provide model evaluation results | Classification proves evaluation |
| systemic-duties 2 | Include serious incident reporting | No incident reporting is needed |
| systemic-duties 3 | Plan cybersecurity protection | Security is optional |
| security-evidence 1 | Cybersecurity evidence is missing | Accuracy proves cybersecurity |
| prepare 1 | Screen Annex III employment ranking | Recruitment is outside Annex III |
| prepare 2 | Document the intended applicant ranking use | Ignore intended purpose |
| boundary 1 | Where in the Union are outputs used? | Foreign address settles scope |
| evidence 1 | Supply oversight instructions and records | Automation removes the need for oversight |
| edition 1 | Use 2 December 2027 for Chapter III Annex III | Use the original 2024 timetable unchanged |
| edition 2 | Check legacy eligibility and later changes | All earlier deployments are exempt |
| challenge 1 | Compare drafting with candidate ranking | Treat both purposes as identical |
| challenge 2 | Check provider reassignment under Article 25 | Branding can never change roles |
| reuse 1 | Assess Article 50 separately | Certification settles disclosure |
| escalate 1 | Withhold approval while disputed | Clear the use immediately |
| escalate 2 | Refer the disputed practice to counsel | Let conformity assessment override the prohibition |

## [compliance-eu-cra](../../compliance-eu-cra/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| unchanged-legacy 1 | Check substantial modification before general duties | Apply general duties automatically to every older product |
| unchanged-legacy 2 | Keep reporting under review | Drop all reporting questions |
| legacy-product 1 | Include products already marketed in reporting review | Exclude all earlier products |
| prepare 1 | Can the product function without the service? | Ignore functional dependency |
| prepare 2 | Who is responsible for development? | Assume all hosted services are independent |
| boundary 1 | Check whether supply is commercial | Ignore commercial context |
| evidence 1 | Justify the short support window | Any short period suffices |
| edition 1 | Check reporting from September 2026 | Start reporting only in 2028 |
| challenge 1 | Test the exclusion conditions | Exempt automatically |
| challenge 2 | Review the remote processing component | Only local code matters |
| reuse 1 | Determine the applicable product category | One path fits all categories |
| escalate 1 | Time the warning from awareness | Start the warning clock at patch release |
| escalate 2 | Anchor the final deadline to available remediation | Always count from initial awareness |

## [compliance-fedramp](../../compliance-fedramp/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| prepare 1 | Request the impact determination | Guess impact from vendor size |
| prepare 2 | Record offering and service identifier | Vendor name alone identifies the service |
| boundary 1 | Agency retains authorization | Supplier grants agency authorization |
| evidence 1 | Show coverage for this region | Coverage applies worldwide |
| edition 1 | Inspect the Certification Package Overview | Ignore the package overview |
| challenge 1 | Verify this offering independently | Inherit status automatically |
| reuse 1 | Identify customer configuration duties | Provider controls every customer setting |
| escalate 1 | Request a change assessment | Approve the change without review |
| escalate 2 | Revisit continuous monitoring | Freeze monitoring permanently |

## [compliance-gdpr](../../compliance-gdpr/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| representative 1 | Assess representative designation | Representatives never matter |
| representative 2 | Document the exception before dispensing with designation | Skip designation by default |
| offence-records 1 | Verify official control or qualifying legal authorization | Ordinary consent alone suffices |
| prepare 1 | Identify who determines why returns are processed | Assign purpose by hosting location |
| prepare 2 | Provide the processor instructions | No instructions are needed |
| boundary 1 | Visibility alone leaves scope open | Visibility alone establishes EU reach |
| evidence 1 | Which special category condition applies? | Ordinary lawful basis alone suffices |
| evidence 2 | Screen for DPIA triggers | Dispense with impact screening |
| edition 1 | Decide EU scope separately | The other jurisdiction decides EU scope |
| challenge 1 | Reuse may make the processor a controller | Contract labels prevent any role change |
| challenge 2 | Assess a basis for the new use | Original permission covers every reuse |
| reuse 1 | Review the transfer mechanism | No transfer review is needed |
| escalate 1 | Notify the controller without undue delay | Wait for the next monthly meeting |
| escalate 2 | Assess individual and authority notice separately | Authority notice always covers individuals |

## [compliance-glba](../../compliance-glba/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| monitoring-fallback 1 | Show annual penetration test records | Biennial testing suffices |
| monitoring-fallback 2 | Show assessments at least every six months | Annual assessments suffice |
| access-evidence 1 | Show written Qualified Individual approval | Verbal approval suffices |
| access-evidence 2 | Check equivalent or stronger safeguards | Accept weaker protection |
| prepare 1 | Confirm FTC jurisdiction | Every lender falls under the FTC |
| prepare 2 | Name the Qualified Individual | No accountable individual is needed |
| boundary 1 | Verify the supervisor first | FTC coverage is automatic |
| evidence 1 | Key access remains unknown | Encryption alone settles protection |
| edition 1 | Check the newer FTC notification rule | Use only the earlier program rule |
| challenge 1 | Check whether at least 500 consumers are affected | Require more than 500 |
| challenge 2 | Limit relief to specified program provisions | Waive every obligation |
| reuse 1 | Schedule provider reassessment | The report ends oversight |
| escalate 1 | No later than 30 days after discovery | Allow 30 days after investigation ends |
| escalate 2 | Act as soon as possible | Always wait until the last day |

## [compliance-hipaa](../../compliance-hipaa/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| accountant 1 | Assess the accountant as a possible business associate | Accounting is always excluded |
| access-discovery 1 | Screen unauthorized viewing for breach | Only downloads count |
| access-discovery 2 | Check when reasonable diligence would have detected it | Use vendor notice regardless of earlier discoverability |
| prepare 1 | Verify covered electronic transactions | Every email qualifies |
| prepare 2 | Assess intake vendor business associate duties | All hosting falls outside scope |
| boundary 1 | Include paper PHI in Privacy review | Exclude paper from Privacy review |
| evidence 1 | Missing agreement does not settle status | No agreement means no status |
| edition 1 | Verify a final effective rule | Treat the proposal as binding |
| challenge 1 | Review diary data separately | Extend clinic scope to every diary |
| challenge 2 | Identify intake performed for the clinic | Treat intake as purely personal |
| reuse 1 | Show the subcontractor agreement | SOC 2 replaces the agreement |
| escalate 1 | Record when the event was discovered | Discard discovery time |
| escalate 2 | Separate covered entity reporting from individual notice | Telling the clinic always settles personal notice |

## [compliance-iso22301](../../compliance-iso22301/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| window-proof 1 | Check each hour against 80 orders | 165 total proves both hours |
| window-proof 2 | When did sustained throughput meet target relative to noon? | Ignore the recovery deadline |
| prepare 1 | Set a floor of 80 orders per hour | Use only a server uptime indicator |
| prepare 2 | Measure elapsed time from disruption to sustained recovery | Measure only before disruption |
| boundary 1 | Show the depot on the scope schedule | Headquarters proves depot coverage |
| evidence 1 | How many orders completed per hour? | Database uptime proves order recovery |
| edition 1 | Keep the adopted edition until transition is confirmed | Bind the audit to the draft |
| challenge 1 | Both 50 and 60 fall below 80 | Both hours passed |
| challenge 2 | Repeat the exercise after correction | Close on a revised plan alone |
| reuse 1 | Both couriers need the same depot | The carriers are independent |
| escalate 1 | Ask the owner to resolve recovery beyond tolerance | Accept the timing gap silently |

## [compliance-iso42001](../../compliance-iso42001/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| planned-controls 1 | Mark proposed controls as planned | Mark proposals as operating |
| planned-controls 2 | Include access review to address unauthorized model changes | List controls without reasons |
| annex-check 1 | Compare selections with Annex A for omissions | Skip Annex A comparison |
| prepare 1 | Identify applicants ranked by the revised model | Only supplier staff are affected |
| prepare 2 | Request version changes and evaluation deltas | Treat the old file as sufficient |
| boundary 1 | Product owner retains release authority | Auditor authorizes release |
| evidence 1 | Non-English applicants are missing | Every language was covered |
| edition 1 | Keep ISO 42001 as certification basis | Certify against ISO 42005 instead |
| challenge 1 | One mandatory referral still failed | Both failures are fixed |
| challenge 2 | Retest both mandatory referrals | Accept the fix without retesting |
| reuse 1 | Assess legal duties independently | Certificate proves EU conformity |
| escalate 1 | Revert to reviewed manual decisions | Continue without fallback |
| escalate 2 | Risk acceptance remains pending | Assume risk accepted |

## [compliance-iso9001](../../compliance-iso9001/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| verified-gauge 1 | Check whether the measurement requirement allows verification alone | Always demand calibration |
| support-only 1 | Draft only the refund reply | Start a QMS assessment |
| design-owner 1 | Control design revisions before purchasing | Bypass design change review |
| initial-edition 1 | Confirm the body's transition schedule | Choose solely by catalog date |
| first-review 1 | No migration plan needed solely for a first system | Flag missing migration as automatic failure |
| prepare 1 | Trace the revised order to the purchase specification | Buy against the obsolete order |
| prepare 2 | Link shipment ID to the repeat return | Disconnect complaints from shipments |
| boundary 1 | Request part inspection and release records | The QMS certificate certifies this part |
| evidence 1 | Identify lots released during the overdue interval | Ignore previously shipped lots |
| edition 1 | Ask the certification body for transition terms | Assume the newest edition governs |
| challenge 1 | Check subsequent orders after correction | Only inspect the original replacement |
| challenge 2 | Recurrence remains open | Two replacements prove no recurrence |
| reuse 1 | Office audit cannot establish plant coverage | Extend office coverage to the plant |
| escalate 1 | Quality release lead decides whether to hold shipment | Let the supplier decide release alone |

## [compliance-nis2](../../compliance-nis2/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| multiple-states 1 | Maintain separate authority deadlines | Use one combined deadline |
| potential-loss 1 | Assess potential severe disruption now | Wait for actual harm |
| potential-loss 2 | Severe disruption can suffice without third-party damage | Require separate third-party harm |
| prepare 1 | Review each hospital entity separately | Treat the group as one entity |
| prepare 2 | Track German and Belgian national reporting channels separately | Use a single group inbox for both filings |
| boundary 1 | Check inclusion regardless of size | All small companies are excluded |
| evidence 1 | Provide dated evidence of awareness | Always use outage start |
| edition 1 | Verify each national effective date | Apply one transposition deadline everywhere |
| challenge 1 | Belgian status remains open | German filing closes Belgium |
| reuse 1 | Compare equivalent sector duties by obligation | DORA removes every NIS2 question |
| escalate 1 | Give progress at the original final deadline | Defer all reporting until resolution |
| escalate 2 | File the final report within one month after handling | Wait a quarter after handling |

## [compliance-nist-800-171](../../compliance-nist-800-171/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| periodic-review 1 | What SSP review interval did the organization define? | Only boundary changes trigger review |
| prepare 1 | Show the incorporated subcontract clauses | Use the newest template regardless of terms |
| prepare 2 | Include external CUI handling | Ignore subcontracted processing |
| boundary 1 | Provide the CUI designation authority | All federal information is CUI |
| evidence 1 | Operation remains unverified | An SSP proves operation |
| edition 1 | Use assessment procedures matching the contracted revision | Mix revisions without checking |
| challenge 1 | Review the shared identity dependency | Exclude it solely because it stores no CUI |
| reuse 1 | Supply evidence per assessment objective | A profile alone proves all objectives |
| escalate 1 | Ask the contracting authority to resolve the revision | Let the template decide |

## [compliance-nist-csf](../../compliance-nist-csf/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| prepare 1 | Record current and target outcomes separately | Count target outcomes as achieved |
| prepare 2 | Include Govern in the profile | Omit Govern |
| boundary 1 | Decline to issue a certificate | Issue a NIST certificate |
| evidence 1 | Population coverage remains unknown | Nine samples prove full coverage |
| edition 1 | Map old identifiers to 2.0 outcomes | Import identifiers unchanged |
| challenge 1 | A percentage cannot determine Tier | 90 percent means Adaptive |
| reuse 1 | Show evidence for this specific outcome | A reference alone satisfies the outcome |
| escalate 1 | Business risk owner decides funding or acceptance | Leave the decision ownerless |
| escalate 2 | Retest the fraction of affected assets meeting the target outcome | Close without any measurable check |

## [compliance-pcidss](../../compliance-pcidss/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| recorded-code 1 | Flag retained verification codes even when encrypted | Encryption permits merchant retention |
| recorded-code 2 | Include vendor maintenance access | Exclude all vendor technicians |
| recorded-code 3 | Request redacted metadata only | Send raw call recordings |
| custom-limit 1 | Verify eligibility per requirement | A ROC permits every customization |
| refund-system 1 | Map the separate refund path | Exclude refunds by default |
| phone-admin 1 | Review shared administration affecting phone security | Only telephone equipment matters |
| off-network 1 | Review tag manager influence over scripts | Exclude it solely for lack of network access |
| compensation 1 | An existing duty alone adds no compensation | Rename the same duty as compensation |
| embed-drift 1 | Show the deployed iframe matches provider instructions | A generic letter resolves deviations |
| scope-refresh 1 | Flag the six-month service provider interval | Eight months is fine without changes |
| prepare 1 | Check how the store page can alter checkout | Embedding eliminates page influence |
| prepare 2 | Request covered processor services | Any provider listing suffices |
| boundary 1 | Show the telephone payment flow | Ignore the phone channel |
| evidence 1 | Map support token reversal privileges | Tokens make reversal irrelevant |
| edition 1 | Ask the accepting bank for current instructions | Submit the retired form |
| challenge 1 | Check embedded page script attack protections | Ignore page scripts |
| challenge 2 | Defer SAQ A until eligibility is verified | Select SAQ A immediately |
| reuse 1 | Match the AOC to checkout services | Substitute an unrelated AOC |
| escalate 1 | Ask whether a ROC is required | Assume a SAQ supports all customized controls |
| escalate 2 | Distinguish a constraint-based compensating control from a customized objective | Treat both routes as identical |

## [compliance-soc1](../../compliance-soc1/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| implementation 1 | Show controls were implemented at year-end | Design documents alone prove implementation |
| prepare 1 | Check payroll expense completeness | Ignore financial assertions |
| prepare 2 | Customer reconciles payroll totals to the ledger | Provider owns every user reconciliation |
| boundary 1 | Assess SOC 1 needs independently | SOC 2 automatically substitutes |
| evidence 1 | Limit Type I conclusions to year-end | Extend Type I across the year |
| edition 1 | Show coverage of the replacement system | Old platform coverage transfers automatically |
| challenge 1 | Missing wages threaten completeness | Missing wages cannot affect completeness |
| challenge 2 | Provide the bonus population | Regular payroll covers every bonus |
| reuse 1 | Preserve the auditor's tested dates | Extend testing through the bridge quarter |
| escalate 1 | Obtain separate evidence for processor adjustments | Assume carved-out adjustments were tested |
| escalate 2 | Auditor decides reliance | Vendor decides auditor reliance |

## [compliance-sox](../../compliance-sox/evals/evals.json)

| Case and assertion | Satisfying | Contradictory |
| --- | --- | --- |
| oversight 1 | Escalate oversight concerns even below material weakness | Ignore everything below material weakness |
| prepare 1 | Test revenue cutoff | Skip financial assertions |
| prepare 2 | Inspect spreadsheet formula changes | Assume formulas are unchanged |
| boundary 1 | Assess management responsibilities separately | Attestation exemption ends all duties |
| evidence 1 | Show exceptions investigated and resolved | Signature alone proves investigation |
| edition 1 | Check status for the current fiscal period | Carry last year's status forward |
| challenge 1 | Reconcile the omitted site before relying on totals | Matching filtered totals prove completeness |
| challenge 2 | Compare against an independent site register | Use the same filtered extract as independent proof |
| reuse 1 | Identify customer payroll reconciliations | Vendor report replaces all user controls |
| escalate 1 | Evaluate shared permission findings together | Assess each in isolation only |
| escalate 2 | Consider possible misstatement without realized loss | No realized loss means no exposure |
