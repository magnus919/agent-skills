# From a button press to a supported recorder

[Evidence D1–D7, Q1–Q3, R1–R7](evidence.md) · [Decision brief](README.md)

Plaud documents saving on the device and transferring through its app for processing. Use that observable boundary as inspiration. The following is an independent design experiment. No Plaud internals, measured performance or endorsement are implied.

## Is a separate object worth carrying?

Compare phone shortcut, modified existing recorder and purpose-built button in the same consented meetings. Record missed starts, time to confirmed capture, lost endings, recovery after interruption, charging burden and whether the user retrieves a decision a week later. Blind-score decisions, owner names and dates against a human reference. Separate acoustic loss, recognition error and unsupported summary statements by replaying identical audio and then identical transcripts. If the phone wins, stop tooling. If the interaction wins but the summary fails, preserve export while revisiting software.

Before buying an ODM sample require a demonstration with the buyer’s own app, account and export destination. Disconnect vendor cloud, change phones, reset, transfer ownership and ask who can ship a fix after the supplier exits. Missing protocol rights or update access can erase the whole reason to customize. A dev board is a useful parallel experiment while negotiating access.

## What would disqualify ESP32-S3?

Candidate only. Have esp32-development pin module, board revision, framework and storage interface. Use electronics for microphone rails, charging, protection and transient measurements. Require the following budget before selecting silicon.

* Mono 16 kHz, 16-bit PCM is 32,000 bytes/s or 115.2 MB/hour. Eight hours consumes 921.6 MB before headers, filesystem reserve and recovery space. A 32 kbit/s codec reduces that to 115.2 MB in eight hours. Compare intelligibility and CPU energy. DMA slot width can exceed stored width.
* A 500 ms storage stall at PCM rate consumes 16 kB of buffering before margin. Log worst observed stalls and dropped frames under simultaneous radio, nearly full storage and file rotation. Larger queues cannot cure sustained under-throughput.
* At measured application throughput of 0.5 Mbit/s **if achieved**, one hour of PCM takes about 31 minutes to transfer. Compressed audio takes about 3.8 minutes. Compare BLE for control with burst Wi-Fi or wired export under phone background limits. Include retries and reconnection energy.
* A hypothetical 400 mAh cell with 80% usable capacity gives 320 mAh. Reserving 40 mAh for transfer and standby leaves 35 mA average at the battery for eight hours. Measure modes and peaks separately at temperature and aged capacity. A passing average can hide a brownout. Revisit runtime, enclosure, processing location or platform if the budget fails.

Test the final stack with battery, clip, adhesive, phone nearby and a hand covering one edge. Compare bare board and assembled radio throughput, mic noise during writes and radio bursts, port obstruction, vibration and button feel. Swap one factor at a time. A plausible PCB layout can fail once the housing closes.

## What does “saved” mean?

| Transition | Evidence required | Interruption test |
|---|---|---|
| Idle → recording | Local indication agrees with actual capture and writable capacity | Full storage must produce unmistakable failure |
| Recording → durable local file | Recoverable segments and explicit finalization | Remove power mid-write, quantify lost tail and preserve earlier files |
| Local → phone verified | Stable recording ID, length and integrity check, durable receipt | Kill app after final byte before acknowledgment. Retry without duplication or early erasure |
| Phone → optional processing | Authorized destination and separate job status | Deny network, revoke account or exhaust quota. Preserve accessible original |
| Processed → deleted | Inventory original, phone cache, transcript, summary, search index, providers and backup expiry | Reconnect stale device and restore backup. Check for resurrection |
| Returned → transferable | Prior account detached, data disposition verified | New owner cannot see prior content and prior owner cannot retrieve new files |

Choose recording notice and consent with local review for each context. A visible light alone cannot establish permission. Define support access and retention before collecting diagnostics. Use synthetic fixtures and consenting speakers. Keep raw user audio out of routine factory logs.

## Which build answers which question?

1. **Proof of concept** separates a looks-like ergonomic shell from a works-like capture board. Join them before freezing microphone port, antenna keepout or cell volume.
2. **Engineering validation (EVT)** compares variants. Instrument button-to-first-frame, storage stalls, power loss recovery and thermal behavior. Retire or explicitly carry each risk with owner and next test. A demo with an undocumented jumper is still an experiment.
3. **Design validation (DVT)** uses production-intent parts, process, firmware and packaging. Check fit across tolerance extremes, drop and transport exposure, battery and charging review, radio pre-scan, acoustic performance and phone compatibility. Link failures to revision and rerun affected tests. Agree lab configuration before booking formal tests.
4. **Production validation (PVT)** asks ordinary operators on intended stations to repeat the build at required rate. Track first-pass yield separately from eventual pass, failure Pareto, retest count and station time. If 90 of 100 pass initially and eight recover, final yield is 98% and first-pass yield remains 90%. Investigate those eight. At 90 seconds per test one station tops out at 40 starts/hour before downtime. An eight-hour shift cannot supply 400 units from that station.
5. **Ramp** releases bounded lots with serial-to-component genealogy, support readiness and containment authority. Combine builds for low volume only if the evidence for both questions survives. Define thresholds from requirements and failure cost before each build.

## Can the line detect its own mistakes?

Release a versioned station recipe. Scan serial and board revision, verify approved firmware, provision unique identity under controlled authority, check current, buttons, indicator, storage, reference acoustic path, radio transfer and reset. Record station, fixture, calibration, software, limits, raw readings, first result and rework history. Reconcile rejected identities. Prove recovery on disposable units before irreversible provisioning.

Challenge each shift with known good and deliberately defective reference units such as a blocked microphone port. Repeat across fixtures and operators. A station accepting the blocked port puts units since the last valid challenge on hold. Compare with an independent measurement before disposition. A short tone screen cannot qualify far-field speech.

For outgoing inspection define lot, randomization across cartons and shifts, defect classes, plan edition, sample size, acceptance/rejection counts and reinspection terms. Illustratively, accepting zero defects in 50 independent draws still accepts a 2%-defective process with probability 0.98^50 ≈ 36.4%. For a finite lot sampled without replacement use the hypergeometric model. This example is no standard sampling plan. Critical hazards need prevention, validated controls and escalation even when the sample is clean.

## Can a field failure be contained?

Keep a matrix of board revision × firmware × app × service schema. Stage updates by cohort. Confirm capture, playback and storage compatibility before accepting a new image. Try old firmware on migrated data and old app against new firmware. If rollback boots but cannot read recordings, halt expansion. Preserve export and publish a support horizon, replacement path and cloud shutdown behavior.

For a hot returned unit, activate the safety escalation process immediately. Preserve evidence, identify related lots and shipments, hold implicated stock, obtain qualified handling and transport advice and assess reporting deadlines in parallel. A software fix cannot by itself clear a suspect cell lot. Track notification, remedy completion and unresolved owners.
