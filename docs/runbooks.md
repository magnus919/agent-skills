# Runbooks

This document references incident response procedures for the agent-skills repository.

## When Something Goes Wrong

### CI Validation Failure

1. Check the [GitHub Actions validate workflow](https://github.com/magnus919/agent-skills/actions/workflows/validate.yml)
2. Review the failing step output for specific error messages
3. Common failures and resolutions:

| Failure | Likely Cause | Resolution |
|---------|-------------|------------|
| `ruff check` fails | Code style violation | Run `make format` locally, then `make lint` |
| `mypy` fails | Type annotation error | Fix type annotations per mypy output |
| `radon` fails | Complexity threshold exceeded | Refactor complex function into smaller units |
| `pytest` fails | Test regression | Reproduce locally with `make test` |
| `deptry` fails | Unused or missing dependency | Run `make deps` and update requirements-dev.txt |
| `validate-skills.rb` fails | Invalid SKILL.md format | Check frontmatter YAML, relative links |
| `eval-coverage` ratchet fails | Schema-valid manifest coverage decreased | Add evals/evals.json to modified/new skills |

### Generated Artifact Staleness

If CI reports stale catalog artifacts:

```sh
ruby scripts/gen-claude-marketplace.rb --write
ruby scripts/gen-codex-plugin.rb --write
ruby scripts/gen-llms-txt.rb --write
git add .claude-plugin/ .codex-plugin/ llms.txt
git commit -m "chore: refresh generated artifacts"
```

### Security Vulnerability in Dependency

1. Review the bandit or Dependabot alert
2. Update the affected dependency in `requirements-dev.txt`
3. Run `make validate` to confirm no regressions
4. Review the changelog of the updated dependency for breaking changes

### Pre-commit Hook Issues

If pre-commit hooks are blocking commits:

```sh
# Run all hooks manually to see errors
pre-commit run --all-files

# Update hooks to latest versions
pre-commit autoupdate
```

## Deployment

This repository has no deployment step. All changes are validated in CI and merged to `main`. Catalog artifacts (`llms.txt`, marketplace.json, plugin.json) are tracked in the repository and refreshed on each change.

## Monitoring

### Dashboards
- [GitHub Actions dashboard](https://github.com/magnus919/agent-skills/actions) — CI pipeline health and deploy status
- [GitHub Actions validate workflow](https://github.com/magnus919/agent-skills/actions/workflows/validate.yml) — Primary validation pipeline
- [GitHub Security Advisories](https://github.com/magnus919/agent-skills/security) — Vulnerability alerts and advisory history
- [Dependabot alerts](https://github.com/magnus919/agent-skills/security/dependabot) — Dependency update PRs and security notifications

### Deploy Impact Visibility
- All changes flow through the validate workflow on each push and PR
- CI status is visible in PR checks and on the [Actions tab](https://github.com/magnus919/agent-skills/actions)
- Release notes are auto-generated in [CHANGELOG.md](https://github.com/magnus919/agent-skills/blob/main/CHANGELOG.md)
- Release history is tracked in [GitHub Releases](https://github.com/magnus919/agent-skills/releases)
- CI failures on `main` automatically create tracking issues (via `ci-failure-to-issue.yml` workflow)

## Validation queue and runner comparison

Required PR validation uses the isolated CPU pool. A push to main runs the same complete validation on GitHub-hosted Ubuntu 24.04 so the next PR can use the CPU worker. The evaluator stays separate. Both events execute checkout, history-dependent checks and all tests afresh. No result cache or skipped path can satisfy validation. Other jobs can still contend for CPU workers.

For a same-repository comparison, open a branch beginning with `ci/compare-`. In the Validate skills run, compare `validate` with `compare-hosted`. Check identical checkout and tree IDs, manifest digests, test counts, skipped cases, failures and generated artifacts. Investigate differences before rollout. A skipped comparison on an ordinary PR is expected. The comparison never replaces the required check.

Collect job data with `gh api --paginate 'repos/magnus919/agent-skills/actions/runs/RUN_ID/jobs?filter=all&per_page=100' --jq '.jobs[] | [.run_id,.run_attempt,.name,.runner_name,.created_at,.started_at,.completed_at,.conclusion]'`. Use run_attempt 1 for the first-run cohort. For consecutive PRs opened during main validation, compare median and p95 creation-to-start and creation-to-finish against equivalent pre-change cohorts. Record sample size, runner minutes, reruns and failures separately. Target 30% lower median end-to-end time without p95 regression. A single comparison establishes compatibility only for that revision.

If hosted validation diverges, pause dependent merges and revert the routing change via a reviewed PR. Restore the fixed `[self-hosted, linux, x64, agent-skills-ci]` selector and its contract test together. Check that the next push executes the full suite. Preserve required checks, external contributor approval and credential boundaries throughout.
