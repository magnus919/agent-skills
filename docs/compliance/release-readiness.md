# Compliance release readiness · handoff 1.0

## Release notes

Use `compliance` to separate overlapping requests, reuse an evidence reference
and track what remains unanswered for each instrument. Install any named
specialist directly for a single assessment. Existing audit, governance,
privacy, legal and accessibility skills remain usable on their own.

**Ready for source use. Publication pending.** Candidate
[`7d16b0e235eb1df3c2365938f5dd1002027308a0`](https://github.com/magnus919/agent-skills/tree/7d16b0e235eb1df3c2365938f5dd1002027308a0).
The release owner must approve publication, record the tag and artifact
digests, and repeat clean installation from that release in
[#1080](https://github.com/magnus919/agent-skills/issues/1080).
The tests below used a checkout. No published build was tested.

## Compatibility matrix 1.0

| Input or installation | Expected and observed in review | Recovery owner |
| --- | --- | --- |
| Named specialist alone | Direct workflow available without the router | Specialist maintainer |
| Router alone or partial installation | Identify missing specialist and return questions without a finding for that route | Intake owner |
| Matching 1.0 records | Keep separate requirements and reservations even when evidence is shared | Originator |
| Compatible minor with optional fields | Preserve permitted additions on return | Originator |
| Missing version, changed major or conflicting IDs | Hold affected transfer and request correction | Originator |
| Ambiguous label or unsupported jurisdiction | Ask for the instrument and territory, leave unresolved scope open | Intake owner and local counsel |

The [family scenarios](family-integration.md) cover #1048 through #1052.
See the [pilot replay](pilot-integration.md), [owner regressions](ownership-review.md),
[baseline](baseline.md), [preflight](pilot-preflight.md) and
[version rules](compatibility.md). The implementation author walked through
synthetic inputs with the expected answers visible. No independent domain
reviewer was assigned. Real buyers are unnecessary for these checks. No
demand, professional approval or comparative model performance is claimed.

Two limits from the #1111 advisory review matter when interpreting results.
Treat changes to control evidence inside an unchanged certificate boundary
as a reason to request an AI management system impact review. The California
signal case checks for an additional method only. It cannot establish that
the proposed channel meets current rules for online collection.

## Maintenance and scope

The catalog maintainer owns routing, packaging and regression checks. The
following roles identify who should review substantive changes. They imply
no staffing commitments. Check each linked ledger monthly starting by
2027-01-16 or earlier if specified, before consequential use and whenever
an issuer changes editions, dates, forms, licensing or local implementation.
Record the new basis and rerun affected examples. Hold affected conclusions
until the source, territorial scope and usage rights are resolved.

| Selector and source ledger | Domain review role |
| --- | --- |
| [`compliance`](../../compliance/references/sources.md) | Intake lead |
| [`compliance-soc1`](../../compliance-soc1/references/sources.md) | Assurance lead |
| [`compliance-soc2`](../../compliance-soc2/references/sources.md) | Assurance lead |
| [`compliance-iso27001`](../../compliance-iso27001/references/sources.md) | Management systems lead |
| [`compliance-iso9001`](../../compliance-iso9001/references/sources.md) | Management systems lead |
| [`compliance-iso22301`](../../compliance-iso22301/references/sources.md) | Management systems lead |
| [`compliance-iso42001`](../../compliance-iso42001/references/sources.md) | Management systems lead |
| [`compliance-pcidss`](../../compliance-pcidss/references/sources.md) | Payments security lead |
| [`compliance-gdpr`](../../compliance-gdpr/references/sources.md) | Privacy counsel |
| [`compliance-ccpa`](../../compliance-ccpa/references/sources.md) | Privacy counsel |
| [`compliance-hipaa`](../../compliance-hipaa/references/sources.md) | Healthcare privacy officer |
| [`compliance-eu-ai-act`](../../compliance-eu-ai-act/references/sources.md) | AI regulatory counsel |
| [`compliance-nist-csf`](../../compliance-nist-csf/references/sources.md) | Cybersecurity lead |
| [`compliance-cyber-essentials`](../../compliance-cyber-essentials/references/sources.md) | Cybersecurity lead |
| [`compliance-sox`](../../compliance-sox/references/sources.md) | Financial controls lead |
| [`compliance-glba`](../../compliance-glba/references/sources.md) | Financial controls lead |
| [`compliance-nist-800-171`](../../compliance-nist-800-171/references/sources.md) | Government contracting lead |
| [`compliance-cmmc`](../../compliance-cmmc/references/sources.md) | Government contracting lead |
| [`compliance-fedramp`](../../compliance-fedramp/references/sources.md) | Government contracting lead |
| [`compliance-nis2`](../../compliance-nis2/references/sources.md) | EU cybersecurity counsel |
| [`compliance-eu-cra`](../../compliance-eu-cra/references/sources.md) | EU cybersecurity counsel |
| [`compliance-dora`](../../compliance-dora/references/sources.md) | Financial resilience lead |

All 22 selectors are present. MIT covers the original guidance. Referenced
standards retain their own terms. No licensed text is bundled. Each profile
supports public orientation and evidence planning. Without a scoped,
authorized inventory, the verified requirement count and total are unknown
for every profile. Withhold percentages, full conformity claims, certificates,
audit opinions and legal determinations.

The automated check of 81 ledger URLs returned 60 HTTP 200s and 20 HTTP
403s (ISO 12, HHS 4, PCAOB 2, SEC 1, Belgian CCB 1). The
[FTC guidance](https://www.ftc.gov/business-guidance/resources/ftc-safeguards-rule-what-your-business-needs-know)
returned 404 to the script but was accessible through web search.
Check restricted pages directly before relying on them.

## Installation and recovery

The candidate contains 216 cases and 354 assertions across 22 manifests.
These counts describe test definitions. See the [assertion challenges](specialist-review.md) for scoring examples. Local Markdown links resolved.
Claude lists individual plugins, Codex lists skill paths and the Agents
marketplace points to the repository plugin. SHA-256 of the checkout files follows.

```text
89245f29877378527e46eb9434212e19c56cdad9aa465b8e9d8716c4b4f54d02  .claude-plugin/marketplace.json
6f4663c9a8a3d7aef09680564b24991514608cf430736059e4a43b835ef048be  .codex-plugin/plugin.json
c77f765d9710924333d9576a99c9baed985cd6a56ce836ebca2b69ea5594b499  .agents/plugins/marketplace.json
311f6c486d01f74ef7fe80a77dd3ec3c181f4d345837506b3088df626b24184b  llms.txt
```

1. In a temporary Codex 0.177.4 home, copy each selector to
   `.codex/skills` alone and then all together. Force reload with
   `skills/list`. Each expected selector appeared without loading errors.
2. In a fresh Claude Code 2.1.128 configuration add the local marketplace,
   install all 22 plugins, compare installed files against source and
   uninstall in reverse order. All files matched and the enabled list
   returned to empty.
3. If a standalone load fails, routing drops restrictions or rights become
   uncertain, stop rollout. The release operator should save the current
   installation, stage the prior approved version in a clean directory and
   swap the managed skill directory as a unit. Preserve unrelated user skills.
   Avoid overlay copies that leave candidate-only directories discoverable.
   Restore the corresponding catalogs and routes, reload clients and compare
   inventory and files before resuming.
4. The local rehearsal used `851a3051` as the pre-change baseline. Swap
   staged catalog files, lifecycle, trigger index, README and Magnus Mode
   scope together from baseline to candidate and back. All eight files
   matched Git after each swap. Codex discovered five existing owners,
   then 27 skills, then nine with only the router, ISO 42001, HIPAA and
   SOC 2 added, then the original five. Restored owner files matched byte
   for byte. Existing owner cases were preserved. No live installation changed.

## Merged review and validation evidence

Follow each PR for review history and each head for its validation job.
Advisory checks do not grant release approval.

| PR | Validated head | Merge |
| --- | --- | --- |
| [#1081](https://github.com/magnus919/agent-skills/pull/1081) | [`2b2fad9e`](https://github.com/magnus919/agent-skills/actions/runs/49842270507/job/153578818797) | `1360326b` |
| [#1082](https://github.com/magnus919/agent-skills/pull/1082) | [`d2ab6694`](https://github.com/magnus919/agent-skills/actions/runs/49846547905/job/153594021308) | `b8a798c7` |
| [#1083](https://github.com/magnus919/agent-skills/pull/1083) | [`f8ba483d`](https://github.com/magnus919/agent-skills/actions/runs/49855862002/job/153627262482) | `a28cf8c3` |
| [#1084](https://github.com/magnus919/agent-skills/pull/1084) | [`519e5827`](https://github.com/magnus919/agent-skills/actions/runs/49862081937/job/153649316333) | `bcc120e4` |
| [#1086](https://github.com/magnus919/agent-skills/pull/1086) | [`6b45fc85`](https://github.com/magnus919/agent-skills/actions/runs/49873501672/job/153689733015) | `ef507ad1` |
| [#1087](https://github.com/magnus919/agent-skills/pull/1087) | [`913c7474`](https://github.com/magnus919/agent-skills/actions/runs/49878792439/job/153708488371) | `4cf51594` |
| [#1088](https://github.com/magnus919/agent-skills/pull/1088) | [`0aae472f`](https://github.com/magnus919/agent-skills/actions/runs/49888749821/job/153743686885) | `b9305e98` |
| [#1094](https://github.com/magnus919/agent-skills/pull/1094) | [`e016a87c`](https://github.com/magnus919/agent-skills/actions/runs/49909867607/job/153819820465) | `545e221e` |
| [#1095](https://github.com/magnus919/agent-skills/pull/1095) | [`c0a948d5`](https://github.com/magnus919/agent-skills/actions/runs/49917295394/job/153846315005) | `c34a85b6` |
| [#1096](https://github.com/magnus919/agent-skills/pull/1096) | [`3aa2958d`](https://github.com/magnus919/agent-skills/actions/runs/49922385055/job/153864148367) | `f3ff3ea0` |
| [#1097](https://github.com/magnus919/agent-skills/pull/1097) | [`804ce031`](https://github.com/magnus919/agent-skills/actions/runs/49924481514/job/153871531310) | `c31faadf` |
| [#1098](https://github.com/magnus919/agent-skills/pull/1098) | [`4c8adf87`](https://github.com/magnus919/agent-skills/actions/runs/49928536846/job/153885636086) | `21abc2f3` |
| [#1099](https://github.com/magnus919/agent-skills/pull/1099) | [`a4321b1f`](https://github.com/magnus919/agent-skills/actions/runs/49932015356/job/153897805822) | `633db975` |
| [#1100](https://github.com/magnus919/agent-skills/pull/1100) | [`f8d75755`](https://github.com/magnus919/agent-skills/actions/runs/49936800277/job/153914284662) | `a251aeba` |
| [#1101](https://github.com/magnus919/agent-skills/pull/1101) | [`ca9656a3`](https://github.com/magnus919/agent-skills/actions/runs/49940117974/job/153925667662) | `961c2fd5` |
| [#1102](https://github.com/magnus919/agent-skills/pull/1102) | [`0cdfed02`](https://github.com/magnus919/agent-skills/actions/runs/49943612605/job/153937643049) | `0f5bebd4` |
| [#1103](https://github.com/magnus919/agent-skills/pull/1103) | [`0b8d4089`](https://github.com/magnus919/agent-skills/actions/runs/49951032257/job/153962733766) | `c6c690cf` |
| [#1104](https://github.com/magnus919/agent-skills/pull/1104) | [`698aad4e`](https://github.com/magnus919/agent-skills/actions/runs/49956162892/job/153979750353) | `d6b17dbd` |
| [#1105](https://github.com/magnus919/agent-skills/pull/1105) | [`82b0f7d4`](https://github.com/magnus919/agent-skills/actions/runs/49957565256/job/153984480180) | `20b86189` |
| [#1106](https://github.com/magnus919/agent-skills/pull/1106) | [`d0cbbd67`](https://github.com/magnus919/agent-skills/actions/runs/49961122651/job/153996376090) | `01f05cd9` |
| [#1107](https://github.com/magnus919/agent-skills/pull/1107) | [`3df418f6`](https://github.com/magnus919/agent-skills/actions/runs/49962503464/job/154000942266) | `aa9ff8fa` |
| [#1108](https://github.com/magnus919/agent-skills/pull/1108) | [`8a36e7e9`](https://github.com/magnus919/agent-skills/actions/runs/49964901801/job/154008805694) | `ad4030bc` |
| [#1109](https://github.com/magnus919/agent-skills/pull/1109) | [`e5060270`](https://github.com/magnus919/agent-skills/actions/runs/49970637610/job/154027759598) | `64bb9088` |
| [#1110](https://github.com/magnus919/agent-skills/pull/1110) | [`a5cded25`](https://github.com/magnus919/agent-skills/actions/runs/49973393915/job/154036865758) | `75057b65` |
| [#1111](https://github.com/magnus919/agent-skills/pull/1111) | [`c78158d2`](https://github.com/magnus919/agent-skills/actions/runs/49975922317/job/154045221755) | `7d16b0e2` |
