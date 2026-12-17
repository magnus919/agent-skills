# Regulatory Analysis — GDPR, CCPA, AI Act

## General Data Protection Regulation (GDPR)

### Scope & Applicability

| Aspect | Detail |
|--------|--------|
| **Enforcement** | May 25, 2018 |
| **Territorial scope** | EU establishment; OR targeting/monitoring data subjects in the EU (Article 3) |
| **Material scope** | Wholly or partly automated processing of personal data, or manual processing of personal data in or intended for a filing system, subject to Article 2 exceptions |
| **Penalties** | Up to €20M or 4% of global annual turnover, whichever is higher |

### Key Principles (Article 5)

1. **Lawfulness, fairness, transparency** — Must have a lawful basis; be clear about how data is used
2. **Purpose limitation** — Collect for specified, explicit, legitimate purposes; don't repurpose
3. **Data minimization** — Collect only what's necessary for the stated purpose
4. **Accuracy** — Keep data accurate and up to date; rectify inaccuracies
5. **Storage limitation** — Keep only as long as necessary for the purpose
6. **Integrity and confidentiality** — Appropriate security measures
7. **Accountability** — Must be able to demonstrate compliance with all principles

### Lawful Bases for Processing (Article 6)

| Basis | Description | Best for |
|-------|-------------|----------|
| **Consent** | Freely given, specific, informed, unambiguous | Marketing, non-essential cookies |
| **Contract** | Necessary to fulfill a contract with the data subject | Order processing, account management |
| **Legal obligation** | Required by law | Tax reporting, fraud prevention |
| **Vital interests** | Necessary to protect someone's life | Emergency medical data |
| **Public interest** | Official authority or public task | Government services |
| **Legitimate interests** | Balanced against data subject's rights | Analytics, security (not public authorities) |

### Data Subject Rights

| Right | Description | Response timeline |
|-------|-------------|------------------|
| **Right to be informed** | Privacy notice at collection point | At time of collection |
| **Right of access** | Copy of personal data and processing info | 1 month, up to two additional months under Article 12(3) with timely notice |
| **Right to rectification** | Correct inaccurate data | 1 month |
| **Right to erasure** ("Right to be forgotten") | Delete personal data | 1 month (with exceptions) |
| **Right to restrict processing** | Limit how data is used | 1 month |
| **Right to data portability** | Receive data in machine-readable format | 1 month |
| **Right to object** | Object to processing (including profiling/marketing) | Without undue delay |
| **Rights related to automated decision-making** | Not be subject to solely automated decisions with legal effects | N/A |

## California Consumer Privacy Act (CCPA / CPRA)

### Scope

Check [indexed revenue thresholds](https://cppa.ca.gov/regulations/cpi_adjustment.html)
for the governing year and preceding calendar year revenue. Separately
examine buying, selling or sharing information of at least 100,000 consumers
or households annually and the 50% sale or sharing revenue test. Verify
business conditions, affiliate paths and record-specific exceptions.

### Consumer Rights

- **Right to know** — Categories and specific pieces of personal data collected, sources, purpose, third parties
- **Right to delete** — Subject to exceptions (complete transaction, security, legal compliance)
- **Right to opt out** — Of sale or sharing of personal data (includes cross-context behavioral advertising)
- **Right to correct** — Inaccurate personal data
- **Right to limit** — Use of sensitive personal data
- **Right to non-discrimination** — No retaliation for exercising rights

## EU AI Act

Check the [amended regulation](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng)
for the relevant date and operator. Screen Article 5 practices with their
conditions and exceptions. Test Article 6 product and use-case routes,
transparency and general-purpose model duties independently. Use
`compliance-eu-ai-act` for detailed preparation when available. Preserve
counsel review of exceptions, transition, enforcement and penalty exposure.

For potential high-risk systems request risk and data governance records,
technical documentation, logs, instructions, human oversight, accuracy,
robustness and cybersecurity evidence. Confirm conformity and registration
duties for the actual actor and date before advising on next steps.

## Sector-Specific Regulations

### Healthcare (US — HIPAA)

Check the relationship and information against the applicable definitions.
Separate Privacy Rule permissions from electronic Security Rule duties.
For potential breaches review [HHS guidance](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html),
discovery, exceptions, recipient-specific timing and contract deadlines promptly.
Do not treat a maximum period as permission to delay.

### Financial Services (US — SOX, GLBA)

- **SOX** — Internal controls over financial reporting, records retention (7 years), CEO/CFO certification
- **GLBA** — Financial Privacy Rule, Safeguards Rule, Pretexting Protection
- **PCI DSS** — Payment card data security (not law, but contractual requirement)

### Children's Privacy

- **COPPA (US)** — Under 13: verifiable parental consent, privacy policy, data minimization
- **GDPR Art. 8** — Under 16 (varies by member state down to 13): parental consent

## Cross-Border Data Transfers

| Mechanism | GDPR | Notes |
|-----------|------|-------|
| Adequacy decision | EU deems country's protections adequate | UK, Japan, South Korea, others |
| Standard Contractual Clauses (SCCs) | EU Commission-approved contracts | Most common mechanism |
| Binding Corporate Rules (BCRs) | Multi-national group policies | Complex to implement |
| Derogations | Specific situations (consent, contract necessity) | Limited use — not a long-term solution |

## Scope by processing activity

Separate each purpose and contractual relationship before assigning a
specialist. A US app may host clinic records, offer a separate consumer
diary and send advertising identifiers to California partners. Examine EU
establishment, offering or monitoring for each operation independently.

| Question | Installed selector | Evidence to request |
|---|---|---|
| EU purpose and role | `compliance-gdpr` | Establishment, targeting, processing instructions, secondary uses, transfers |
| California sale or sharing | `compliance-ccpa` | Threshold year, data exclusions, contracts, signals and partner conduct |
| US health information | `compliance-hipaa` | Covered transactions, delegated function, PHI form, downstream agreements |

For a Brazil-only request do not infer EU coverage or regulatory equivalence.
Ask qualified local counsel about applicable roles, purposes, retention and
rights. Preserve the data map and leave legal parameters unset until resolved.

For authorized local handoffs use version 1.0. Include case ID, origin revision,
return destination, decision owner, role, market, purpose, date, scope,
source edition and missing facts. Reserve separate requirement, finding
and action IDs per target. Share only approved evidence pointers with access
and retention limits. Verify each return against those reservations, test,
scope, period, reviewer and exceptions. Preserve contrary evidence. Request
correction for mismatches. Return once without recursive referrals.
If a target is unavailable, keep that question pending with a human owner.
Never claim delivery or approval from a prepared brief.
