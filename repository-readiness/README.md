# Repository readiness

Find out which engineering tasks a new contributor or coding agent can complete independently.

## Why Install This Skill

A passing build can hide a missing consumer test or a setup step only one maintainer knows. Ask for a specific change and see which parts of the process have actually been demonstrated.

You get a list of obstacles, evidence for each one and a way to check whether the repair worked. Compare related repositories without averaging away a critical failure.

## What You Get

| Directory | Contents |
|---|---|
| scripts | Save assessments, compare results and identify expired evidence |
| assets | 75 checks with practical exercises and specialist routes |
| references | Assessment, repair and reassessment guidance |
| templates | Reports, findings, verification and portfolio summaries |
| evals | Scenarios for reviewing assessment quality |

## Quick Start

Ask “Can a new contributor prepare a local patch for the checkout service? Inspect only. Show what still needs a clean workspace exercise.” Expect a scoped report with evidence gaps and next steps.

For repeat reviews, run these commands from the assessed project using the installed script path.

```sh
python3 /path/to/repository-readiness/scripts/readiness.py init
python3 /path/to/repository-readiness/scripts/readiness.py status
```

The first command previews the destination. Add `--apply` to create it before running status. An empty store shows a root head and no claims. Commit reviewed records so a future contributor can resume. Keep sensitive evidence outside Git.

## Triggers

- Assess a repository before delegating engineering work.
- Investigate recurring maintainer intervention.
- Recheck a change that affects several consumers.

## Requirements

Read access to the relevant project material. Exercises need an authorized environment. The optional history tool requires Python 3.10+ and jsonschema 4.18+. No hosted service required.
