---
name: hardware-product-development
description: >-
  Plan and review physical product development from a smart device idea or working prototype through design for manufacture (DFM), EVT, DVT, PVT, factory test, production ramp and field support. Use for deciding whether to cut tooling, build 500 units, accept a hardware revision or contain a field defect. Do not use for firmware debugging alone, supplier quote comparison alone or formal certification.
license: MIT
---

# Hardware product development

Return a **decision for one commitment** with conditions, evidence and owner. Work from supplied evidence. Do not place orders, provision units, contact labs or authorize shipment.

## When not to use

Use esp32-development for ESP-IDF bring-up and recovery, electronics for circuit limits, product-discovery for customer interviews and manufacturing-sourcing for quotes and purchase terms. For a mixed request retain the build decision here. If a specialist is absent, give the precise work request and mark its result pending.

## Choose the entry point

1. Identify the user promise, alternative, target market, cost ceiling, service horizon, volumes and decision due. Ask only for unknowns that could reverse it. Separate measured, sourced, assumed and missing values with dates.
2. Start a [build record](templates/build.md) keyed by SKU, region, revision and lot. Preserve earlier evidence on change. Treat an undocumented substitution as a separate configuration until equivalence is established.
3. For an idea, compare a phone or manual workaround, adapted supplier design, module carrier and custom design using the [experiment and budget guide](references/architecture.md). Test the cheapest unresolved assumption first. Stop if the separate object adds no observable value.
4. For a prototype or line use the [build and station guide](references/builds.md). Work backward from the requested commitment. Identify which earlier evidence transfers, missing prerequisites and what would falsify readiness. Do not force repeated work when evidence already applies.
5. For market entry, changes, incidents or retirement use the [field and market review](references/field.md) and [containment record](templates/containment.md). Escalate a plausible safety issue immediately, even if diagnosis is incomplete.

## Interfaces

Send esp32-development exact module, board, peripheral interfaces, framework, power envelope, recovery constraints and requested traces. Ask electronics for component corners, protection and measurements. Route software regressions to qa-methodology, staged updates to release-engineering and lifetime workload scenarios to ai-operating-economics.

Send manufacturing-sourcing the record key, critical characteristics, allowed alternates, acceptance tests and current release limits. Request site, lots, exceptions, lead time and cash exposure. Permit conditional RFQs before freeze. Reopen affected checks when the reply differs from the baseline.

## Finish

Give the narrowest supported next action (experiment, tool trial, pilot, bounded ramp, containment or stop), excluded actions, evidence table, responsible reviewer and next decision trigger. With missing evidence return a hold and a discriminating test with a threshold justified by the requirement. A successful demo, supplier promise or software release cannot release a physical lot.
