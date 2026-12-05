# Advisory skill security screening

The [Advisory skill security scan](../.github/workflows/skill-security-scan.yml)
checks changed canonical skills on same-repository pull requests to `main`.
It uses the PR head commit and the merge base with the target branch. Changes to
any tracked file under a skill select the owning skill, including bundled
sub-skills. Removed skills have no candidate to scan. A change that selects more
than ten skills reports the scan as skipped.

Cisco Skill Scanner runs its local static checks with the balanced policy.
Snyk Agent Scan runs when the repository has a `SNYK_TOKEN` secret with access
to hosted analysis. Enable it only when the account owner has approved the
service and sending the staged public skill files to Snyk. Fork PRs, private
repositories, and manual dispatches off `main` are skipped. The job runs on a
GitHub-hosted runner with read-only repository permissions.

The workflow stages regular Git blobs from the candidate commit. It includes
top-level public skill files and files in `assets/`, `examples/`,
`references/`, `scripts/`, and `templates/`. It excludes evaluation fixtures,
hidden paths, common credential file types, MCP configuration files, links,
and submodules. The scanners receive an explicit skill target in a temporary
directory. The Snyk invocation uses an empty scanner config and leaves MCP
execution disabled.

Find verdicts in the job summary and inspect the `skill-security-scan` JSON
artifact for scanner pins, revisions, staged paths, severities, evidence, and
missing or failed scans. Treat an advisory finding as a review lead. Use the
evidence and matched source before deciding what to change. A skipped or failed
scan leaves an evidence gap.

## Magnus Mode comparison

Manually run the workflow on `main` to compare revisions `3715f81` and
`6dc5faf`. For the initial comparison, Cisco's static scanner reported no
findings on either revision. Snyk's hosted scan was skipped because a token
was unavailable. The marketplace reported [W011 on the original instructions](https://www.skills.sh/magnus919/agent-skills/magnus-mode/security/snyk).
The keyless scan did not reproduce that finding. Use a credentialed comparison
to see whether the CLI reports `third_party_content_exposure` and record the
marketplace audit date when comparing results.

See [Cisco's static analyzer](https://github.com/cisco-ai-defense/skill-scanner/blob/main/docs/architecture/analyzers/static-analyzer.md)
and [Snyk Agent Scan's scanning guide](https://github.com/snyk/agent-scan/blob/main/docs/scanning.md)
for scanner scope and limits.
