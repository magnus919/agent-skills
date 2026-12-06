# Integrate KeyMind Cascade into MeshCore

The requested outcome is a repeater operator who can identify the right release, commission and upgrade the exact hardware, tune and diagnose it with evidence, and explain the code behind the result. The existing MeshCore skill remains the entry point.

| Work, in dependency order | Output | Acceptance evidence |
|---|---|---|
| Establish source and asset identity | Cascade source and release references | Record stable and preview separately, link published pages, pin code and identify asset refreshes |
| Document bench installation and recovery before remote changes | Installation reference and change record | Cover board/role/profile, ESP32 layout, nRF52 bootloader and post-reboot identity and relay checks |
| Document staging and update method | OTA reference | Cover source, relay and destination, package/base and storage rules, separate install approval, and recovery |
| Trace RF and admin settings from CLI to code | Operations reference and source map | Cover settings and actual gates for direct/flood retries, filter phases, profile crossing, power and observer output |
| Route and validate | MeshCore entry point, README, links, activation probes and output evals | Representative questions route to the right guide, old eval IDs are preserved, and catalog validators pass |

The source pin and actual release packaging are prerequisites. Installation and RF/source work can proceed independently once pinned. The update runbook depends on the installation identity and recovery contract. The catalog maintainer owns routing, source refresh and release readiness. A repeater operator owns hardware qualification, credential handling and physical recovery. The test evidence needed for a field rollout is in the change record. If a stable artifact or exact matching fallback cannot be verified, stop at read-only diagnosis. Canary first on a recoverable device, then verify the same checks on one representative remote unit before expanding.

Use a worksheet for repeated evidence capture. Keep commands tied to the selected upstream capability and documentation. The upstream flasher, OTA browser, motatool and firmware picker already implement the device-specific transitions, so the catalog change adds no second flash or configuration script. A stable self-contained parser would need a demonstrated offline use case and a versioned input contract before adding it.

Verification of this content uses the pinned source, release metadata, focused host fixtures, catalog validators and rubric challenge examples. Actual RF behavior, wattage, storage transitions, and reboot/recovery on physical devices remain bench acceptance work. Reverting the catalog patch removes the new routes and files. Restoring a flashed repeater follows its separately recorded recovery route.
