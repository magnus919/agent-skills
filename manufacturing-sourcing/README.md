# manufacturing-sourcing — Compare orders before committing cash

## Why Install This Skill

A lower unit price can cost thousands more in unsold inventory. Compare what suppliers include and how much cash each order ties up before settlement.

Get a negotiation brief, a list of missing evidence and a decision about which offers are worth pursuing. Use it for a molded tray or a connected device.

## What You Get

| Resource | Use |
|---|---|
| references/ | Supplier checks, delivery terms, inspection and calculator guide |
| templates/ | Quote comparison and lot inspection |
| scripts/ and assets/ | Offline calculator, tests and sample offers |
| evals/ | Sourcing scenarios |

## Quick Start

From this directory run `python3 scripts/compare.py assets/offers.json`. The first two orders cost $12,600 and $33,000. The third shows how delayed payment can reduce cash needed before receipts.

## Triggers

- “Which factory quote is cheaper for 250 sales?”
- “How do we negotiate a smaller MOQ?”
- “Can we accept this supplier substitution?”

## Requirements

Python 3.10+ for the optional calculator. No packages, credentials or network needed. Supply current rates and quotes.
