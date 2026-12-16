# Pilot preflight · 2026-12-16

**Hold expansion.** This is a local integration rehearsal for #1057. Repeat
against the merged artifacts. No customer acceptance or behavioral pass.

Candidate `dacb10cb8249aa366a3a7f3ebc721dfb1de21311` integrates #1081
at `4a765f3e`, #1082 at `33589845`, #1083 at `000367d5` and #1084 at
`69f77926` with cross-skill corrections. The candidate clarifies required
handoff fields, separates control evidence from report coverage and tightens
the audit examples. Baseline `851a3051f230078d37b8e4f7a105bb7a7a89f364`.

## Discovery observed

For each row use an empty temporary home and a separate CODEX_HOME inside
it. Copy the named skill directories alone into CODEX_HOME/skills. Resolve
each relative Markdown link inside its package. Start Codex CLI 0.177.4
app-server over stdio, initialize, send initialized, then request skills/list
with the temporary home as cwd and forceReload true. Compare enabled names in
the pilot set and check discovery errors. No model prompt or credentials needed.

R denotes compliance, S denotes compliance-soc2 and I denotes compliance-iso27001.

| Installed | Expected | Observed |
|---|---|---|
| R | R | R |
| S | S | S |
| I | I | I |
| R S | R S | R S |
| R I | R I | R I |
| S I | S I | S I |
| R S I | R S I | R S I |
| Empty | Empty | Empty |

All local package links resolved. Claude Code 2.1.128 accepted
`claude plugin validate .claude-plugin/marketplace.json`. This verifies
manifest structure only. Claude runtime routing and published installations
remain unverified.

## Local rollback rehearsal

In an isolated home, load only the five original SKILL.md files listed in
[baseline](baseline.md) from the baseline commit. Observe five matching names.
Add the three candidate packages and refresh. Observe eight. Move only those
three packages outside the skill root and refresh. Observed the original five
again. This checks discovery rollback only. No live installation changed.
Release engineering still needs to restore a prior published catalog in a
test environment and verify actual route behavior.

## Behavioral work still required

The router has nine cases and 32 assertions. SOC 2 has six and 18. ISO 27001
has six and 17. The [router](router-review.md), [SOC 2](soc2-review.md)
and [ISO](iso27001-review.md) examples are grading aids. No independent
verdict is recorded. Pin the final manifests and source versions before runs.

1. Discovery owner obtains a permitted real walkthrough and a reviewer.
   Record only redacted metadata. Obtain authorized standard access and a
   permitted report comparison through the responsible domain owners.
2. Follow the [blind comparison](evidence-reuse.md) in isolated contexts.
   For each configuration save anonymized outputs and review time. Record
   actual route, assessment status and fallback separately from discovery.
3. Reviewer checks report type, period, intended users, restrictions, opinion,
   complementary responsibilities and certificate boundary separately.
   Reject any claim that the June export provides the requested report.
   Record disagreements, critical errors and repeat failed scenarios.
4. Freeze the handoff only after reviewer acceptance and routing rollback.
   A missing reviewer, unavailable authority or unsupported conclusion keeps
   the affected scope on hold. Do not infer demand from synthetic fixtures.

## Follow-up rehearsal

On 2026-12-16 revision `81755d62a59eba0f71d0436bc4ff0743e4528e27`
passed the same eight Codex discovery configurations, isolated discovery
rollback, local link checks, three catalog freshness checks, changed-skill
quality and all 206 skill and eval manifest validations. The case count
remains 21. The router now has 33 assertions, SOC 2 has 19 and ISO 27001
has 18. New assertions check allocation of distinct IDs and correct binding
of both specialist returns. Keep earlier results tied to their own revision.

The [public buyer comparison](procurement-comparison.md) adds three distinct
procurement inputs outside those manifests. Public wording establishes neither
a customer walkthrough nor an independent verdict. Hold status is unchanged.
