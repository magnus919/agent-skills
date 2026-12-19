---
name: houseplants
description: >-
  Maintain, identify, select, propagate, and troubleshoot indoor houseplants, including
  tropical foliage, orchids, succulents, indoor herbs, and terrariums. Use for
  watering, light and grow lights, potting mixes, pests, rescue, flowering, collection care,
  Open Plantbook profiles and plant sensor readings. Do not use for outdoor landscape design, commercial crop
  production, or diagnosis and treatment of human or animal poisoning.
license: MIT
compatibility: Python 3.9+ for optional scripts. Open Plantbook needs credentials for live access, POSIX for private files and optional Tk for graphical setup. Internet access helps verify plant identity, toxicity, and pesticide labels.
---

# Houseplants

## Start with the decision

Determine what the keeper wants to achieve, which plant and setup are involved, and what observation could change the next action. Answer a specific question directly when the supplied evidence is sufficient. Ask for only the missing observations that could change consequential advice.

- **Identity.** Capture the botanical name, cultivar if relevant, and confidence. Common names, juvenile leaves, bloom-stage differences, and plant apps can mislead. Request a whole-plant view, leaf or stem attachment, underside and close-ups of nodes, flowers, or other distinguishing structures. Use provisional IDs for reversible care only.
- **Environment.** Ask where the leaves sit, whether sun actually strikes them, the duration, window obstructions or grow-light settings, temperature and humidity at the plant, and what changed recently.
- **Roots and water.** Identify container size, material, drainage, outer pot or reservoir, substrate, recent waterings, and moisture below the surface. For symptoms, record onset, spread, and whether new or old growth is affected.
- **Household.** Account for pets, children, space, budget, ability to lift or reach pots, and travel. For suspected ingestion, direct the user promptly to a veterinarian or poison center as appropriate. Collect the label, photo, time and amount if available without delaying contact.

## Choose the next action

1. **Contain credible urgent problems.** Move a heating glass enclosure out of direct sun, remove standing water from a conventional cachepot, and isolate plants with plausible transmissible damage. For actual exposure, use the safety route above. Avoid handling a suspect plant and then the rest of the collection with the same tools.
2. **Check the mechanism.** Separate observations from possible causes. Wilting can mean too little water reaches the roots or that wet, damaged roots cannot supply the leaves. Inspect before watering, fertilizing, or pruning. Record the evidence for the leading explanation and one competing explanation when ambiguous.
3. **Match the plant and the system.** A leafy vine, a dormant desert succulent, and an epiphyte in bark can all need different responses to the same dry surface. Use a confirmed care group as a starting point. Verify species-specific needs for dormancy, inducing flowers, unusual water quality, sensitive roots, or cultivar fidelity.
4. **Act and check.** Give the keeper a doable action, the condition that triggers it, and a recheck point with an observable success or escalation signal. Prefer one reversible environmental change at a time when the plant is stable. Use fresh growth, healthy roots, or absence of new pest damage to judge recovery.
5. **Hand off uncertainty.** When evidence stays inconclusive or damage spreads after an appropriate intervention, request a defined follow-up observation or refer to a local extension service, plant clinic, or specialist. For a healthy plant, finish when the keeper has a placement, a care trigger, and a way to check that the plan works.

## Load by task

| Task | Resource |
|---|---|
| Fit a plant to a room, investigate names, choose a starter or manage a collection | [Selection and collection care](references/selection-and-collection.md) |
| Set light, watering, humidity, airflow, or seasonal routines | [Light and water](references/light-and-water.md) |
| Select media, pots, and reservoirs, repot, feed, prune, or support growth | [Roots and maintenance](references/roots-and-maintenance.md) |
| Diagnose decline, pests or disease, contain an outbreak, or rescue a plant | [Diagnosis and recovery](references/diagnosis-and-recovery.md) |
| Choose a propagation method and establish the new plant | [Propagation](references/propagation.md) |
| Build, balance, or rebuild glass gardens, mounts, moss displays, or water features | [Terrariums and displays](references/terrariums-and-displays.md) |
| Care for a common genus or adapt to unusual physiology and flowering needs | [Plant groups](references/plant-groups.md) |
| Grow household herbs, microgreens, or a plant from produce | [Indoor edibles](references/indoor-edibles.md) |
| Verify a disputed recommendation or trace research coverage | [Evidence and verification](references/evidence-and-verification.md) |

For practical handoffs, use the [plant record](templates/plant-record.md), [diagnosis and recovery plan](templates/recovery-plan.md), [propagation batch](templates/propagation-batch.md), or [terrarium build sheet](templates/terrarium-build.md).

## Optional Open Plantbook integration

For live identity candidates, care ranges, room comparisons, collection review, private profiles or sensor readings, read [Open Plantbook](references/open-plantbook.md). Start with `python3 scripts/openplantbook.py resolve --name NAME --json` from this skill directory. For setup or exit 3 read [private authentication](references/open-plantbook-auth.md). Never request credentials in chat. Continue offline if declined.

Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

Setup writes local credentials. Profile edits, instance registration and uploads change external state. Preview changes, get explicit authorization and stop on uncertain writes. Never upload observations by default. Preserve the distinction between personal overrides, community data and observed conditions.

## Optional local scripts

Run from the skill directory. Both scripts print JSON, use Python's standard library, and leave input files unchanged.

- `python3 scripts/grow_calculator.py light --period 125 12` estimates daily light integral from PPFD in µmol/m²/s and hours. Repeat `--period` for non-overlapping periods or supply their combined PPFD where light sources overlap.
- `python3 scripts/grow_calculator.py mix --total 3 --part coir 2 --part perlite 1` scales a chosen recipe to three units of volume. The calculation preserves the unit supplied by the keeper.
- `python3 scripts/drydown.py templates/drydown-example.csv` summarizes dated observations from a single plant/setup. Use observed intervals to plan inspections. Check the root zone before deciding to water.

## When not to use

Give safe interim care when identification is uncertain. Verify human or animal exposure guidance against the relevant poison authority and check the exact taxon for the animal involved. Check the current product label and local rules before advising pesticide use. For location-specific wild collection, interstate or international movement, and aquatic plant disposition, verify current jurisdiction and official guidance. Use [solarpunk](../solarpunk/SKILL.md) for community-scale ecological design.
