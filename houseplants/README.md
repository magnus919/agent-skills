# Houseplants

A practical guide to choosing, growing, rescuing, and multiplying indoor plants.

## Why Install This Skill

Give your agent the details that matter, such as what a plant looks like, how its pot drains, and what happens between waterings. It can turn those observations into a care plan for your room, help tell thirsty roots from damaged roots, and show you what to check before taking action.

Use it for a first pothos, a shelf of orchids, a closed terrarium, or a collection that has outgrown your memory. It also helps you choose the right propagation method and track which cuttings establish.

## What You Get

| Contents | What it provides |
|---|---|
| [Care references](references/) | Light, water, soil, containers, plant profiles, pests, propagation, terrariums, indoor edibles, and source guidance |
| [Templates](templates/) | Plant records, recovery plans, propagation batches, terrarium designs, and a sample watering log |
| [Scripts](scripts/) | A grow-light and potting-mix calculator plus a dry-down log summary for planning inspections |
| [Evaluation cases](evals/evals.json) | Realistic scenarios covering care decisions, rescue, propagation, and household safety |

## Quick Start

Ask your agent, “My pothos is wilting and the pot is still heavy five days after watering. What should I check first?”

To calculate the daily light from a lamp delivering 125 µmol/m²/s for 12 hours, run this from the skill directory. The result gives approximately 5.4 mol/m²/day.

```sh
python3 scripts/grow_calculator.py light --period 125 12
```

## Triggers

- Choosing plants that fit a room, budget, care routine, or household with pets
- Finding the cause of yellowing, wilting, spots, or insects
- Adjusting light, watering, potting mix, or seasonal care
- Propagating plants, getting them to flower, or building an indoor glass garden

## Requirements

Python 3.9 or newer for the optional scripts. The guides and templates work on their own. A photo and basic observations often suffice to start.
