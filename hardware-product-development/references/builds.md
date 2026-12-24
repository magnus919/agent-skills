# Build review and process evidence

Use [EVT, DVT and PVT](https://instrumental.com/build-better-handbook/evt-dvt-pvt) as questions. Size samples from failure consequences, variability and confidence required. Low-volume builds can share a calendar slot when each question has evidence.

| Commitment | Evidence to request | Hold example |
|---|---|---|
| Engineering validation (EVT) → tool trial | Instrumented integrated variants, critical interfaces, worst corners, review of open failures and tooling exposure | Demo depends on a hand modification missing from the drawing |
| Design validation (DVT) → pilot | Production-intent materials, firmware, packaging, fit extremes, environmental, transport, charging, radio and usability results. Map tested variants to claims | Only the open board meets range |
| Production validation (PVT) → ramp | Intended staff, line, stations, shifts and rate. Record yield, rework, escapes and traceability | Good output requires engineering intervention |
| Ramp → next lot | Compare station distributions, supplier lots and field returns against agreed control limits | Drift concentrated in one cavity or station |

## Before cutting a tool

Walk the assembly sequence with process and design owners. Annotate datums, tolerance chains, finish zones, draft, wall transitions, parting lines, fastener access, cable pinch, adhesive cure, test contacts and repair access. For a seal, minimum compression distance is minimum free height minus maximum assembled gap. Compare both extremes with supplier limits. Request tool trial parts by cavity with dimensions, fit and function. Update drawings, fixtures and inspections together. Record any temporary concession with lot limit and expiry.

## Prove the tester can fail

Scan serial and BOM. Match authorized firmware and unique provisioning result without retaining secrets. Verify current profile, controls, storage, radio, reset and representative sensor response. Record raw readings and first result before rework. Compare known good and known faulty units across operators and fixtures against an independent measurement. Challenge at setup and defined intervals. If a blocked port passes, stop that station, quarantine since last valid challenge, check other fixtures sharing its recipe, repair and independently rescreen.

Synthetic pilot P7 has 90 first passes from 100 starts and 8 recovered after rework. Report 90% first-pass and 98% final. Keep two unresolved and investigate all ten original failures by lot, station and mode. At 90 s per unit one station gives at most 320 starts per eight-hour shift before downtime. Hold a 400-per-shift ramp even if yield meets target. Validate a second station or shorter cycle under real retest load.

For a non-radio example, test a mechanical latch with max gap and min engagement. A passing nominal sample cannot clear an interference at the opposite tolerance corner. Require dimensional evidence and repeat cycle tests after geometry changes.
