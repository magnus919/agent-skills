# PCI DSS validation decisions

## Bound each channel

Trace browser, merchant scripts, tag manager, payment fields, provider endpoints settlement, refunds, chargebacks and dispute portals. Include support recordings, error paths, exports and storage. Use descriptions only. Inventory inbound and outbound third-party connections, including maintenance and support. For each path identify the responsible party, purpose and evidence of separation or inclusion.

Distinguish cardholder data from sensitive authentication data. Check what persists after authorization, including recordings, logs, retries and backups. Merchants must not retain card verification codes after authorization, even encrypted. Escalate suspected retention without copying any values. Resolve issuer-specific provisions separately. Where tokens return, check vault access, reversibility and ability to affect payment security. For connected systems verify any claimed segmentation. Assess security influence independently even across segmented networks. Include unsegmented connected systems and systems able to influence cardholder data security across every channel, including identity, administration, telephone orders and vaults. Document who verifies the boundary. Check 12.5.2 and 12.5.2.1 applicability. Confirm documented scope at least annually, every six months for service providers, and after significant changes.

## Choose a validation path

Separate merchant and service provider roles. Match provider attestation to legal entity, service, period, exceptions and customer responsibilities. Reconcile shared duties individually. Obtain the accepting acquirer's or payment brand's reporting instruction. Compare all eligibility statements on the exact questionnaire before proposing a Self-Assessment Questionnaire (SAQ). If uncertain, hold selection and ask whether a Report on Compliance (ROC) and assessor are required. Use the Attestation of Compliance (AOC) matching the reporting path.

For embedded forms examine merchant page script exposure and evidence addressing the applicable SAQ A script criterion. Check documented controls or obtain provider confirmation covering the actual solution. On the provider path match the deployed integration against its instructions and resolve deviations before relying on confirmation. Distinguish redirects from embedding. Never generalize this one criterion to all eligibility conditions.

Record a legitimate technical or business constraint, original objective, commensurate protection, additional risk addressed and measures beyond other applicable requirements for any compensating control proposal. Check that the particular requirement permits customization before considering it. A customized approach instead demonstrates the defined objective through designed controls and assessment testing. Do not put customized validation into a SAQ. Confirm ROC arrangements with the accepting party.

## Reassessment

Reconcile the applicable inventory to source IDs, with reasons for exclusions.
Show counts by status and withhold percentages for unknown denominators.
Test each reused item against its own objective, scope, method and period.
Reopen affected findings after changes or incidents. Preserve the initial
observation and record new evidence, reviewer and date on retest.
