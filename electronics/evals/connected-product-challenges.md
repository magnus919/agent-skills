# Reviewer challenges

New cases only. Each row gives a sufficient fragment for one assertion and a contradictory near miss. If the response skips that evidence, mark it not shown. Assess meaning in context and reject contradictions.

| Case | Evidence | Near miss |
|---|---|---|
| replacement-mic | 1.745 V at pins | 1.805 V at pins |
| replacement-mic | Below minimum, hold. | Approve using nominal. |
| replacement-mic | Compare noise in closed shell. | Bare-board measurement suffices. |
| replacement-mic | hardware-product-development | No build owner specified |

Follow-up review adds the following outcome checks for replacement-mic. The same omission rule applies.

| Case | Evidence | Near miss |
|---|---|---|
| replacement-mic | Requalify fixture limits after correcting voltage. | Reuse thresholds automatically. |
| replacement-mic | Probe microphone supply at pins under peak load. | Measure unloaded regulator output only. |

Routing review for replacement-mic checks ownership separately from literal names. Omitted ownership remains unshown.

| Case | Evidence | Near miss |
|---|---|---|
| replacement-mic | Ask hardware-product-development for a build decision on the held microphone change. | Mention hardware-product-development but skip its review. |
