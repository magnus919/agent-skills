# Ontology engineering

Turn disputed definitions into a shared model you can test.

## Why Install This Skill

A pump changes service providers at midnight. Both systems run their queries successfully, yet one sends two crews. Your agent can trace the disagreement to the meaning of an end date, show a failing example and test a correction.

Use the same approach for multilingual catalogs, shared customer definitions or a formal ontology. Start with a simple vocabulary when it suffices. When inference matters, see which conclusions follow, what data is missing and what still needs a domain expert.

## What You Get

| Resource | Benefit |
|---|---|
| references/ | Methods, reuse decisions, modeling patterns and worked cases |
| templates/ | Question cards, mapping agreements, evidence and release worksheets |
| fixtures/ | Sales examples where the right total hides the wrong region |
| scripts/ | Local checks for traceability, joins, answer changes and dependencies |
| evals/ | Review scenarios and examples of misleading responses |

## Quick Start

From this folder run

~~~sh
python3 scripts/profile_mapping.py --left fixtures/assignments.csv --right fixtures/providers.csv --contract templates/mapping.json
~~~

You should see four joined rows and `"ok": true`. Substitute `fixtures/duplicate.csv` for the provider file to see how a repeated key produces five rows and fails the check.

## Triggers

- “Sales and finance disagree about who counts as a customer.”
- “Should we reuse this ontology or maintain a local crosswalk?”
- “Why does the reasoner accept a record that fails validation?”
- “Which decisions depend on this withdrawn claim?”

## Requirements

Reading the guide requires no software. The local checks use Python 3.10 or later. The optional dispatch demo uses RDFLib 7.6.0. Additional semantic tests use pySHACL, Owlready2 and Java. The optional Python dependencies are pinned in [requirements.txt](requirements.txt). No service account is required.
