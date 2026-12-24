# Buy evidence before tooling

For each option record the promise it can test, investment at risk, dependency on third parties, time to reverse and measurable reason to abandon it.

| Option | First test | Reconsider when |
|---|---|---|
| Phone shortcut | Same consenting users alternate shortcut and prop across matched sessions. Count missed starts, first captured words and later retrieval | If the phone meets the agreed target as well, stop hardware spend |
| Supplier design | Demonstrate independent export, reset, offline capture, account transfer and update rights | A vendor exit would strand data or fixes |
| Module on carrier | Compare instrumented bare board and closed representative shell | Stack height, heat, radio or energy misses budget |
| Custom electronics | Quantify measured improvement over carrier and lifetime savings net of qualification and respins | Savings rely on unvalidated demand |

Separate a looks-like ergonomic model from a works-like prototype. Join them before fixing port positions, control travel, cell volume and antenna placement. For an ESP32-S3 use the [target layout guide](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html) and exact module instructions. Compare throughput and mic noise with clip, hand, charger and nearby phone. Vary one factor at a time.

## Synthetic example R1 / US / rev B / pilot P7

BOM 4, PCB B, shell 3, firmware 1.2, app 2, service v1. Assume eight hours mono at 16 kHz × 16 bits. Storage needs 32,000 bytes/s × 28,800 s = 921.6 MB plus overhead. A 500 ms write stall consumes 16 kB before margin. Instrument longest stalls, frame loss and recovery near full storage while radio runs. DMA width may differ from stored width.

At hypothetical 0.5 Mbit/s effective payload, an hour takes 1,843 s to transfer. At 32 kbit/s encoded it takes 230 s. Verify energy and speech quality on matched recordings before choosing compression. For 400 mAh at 80% usable with 40 mAh reserved, capture must average at most 35 mA at battery. A measured 38 mA would require 344 mAh including reserve versus 320 available. Hold the eight-hour claim. Measure peak brownouts separately and repeat with aged cells and temperature extremes.

Test capture indication against persisted frames. Interrupt writes and retry transfer after losing the acknowledgment. Require one verified durable copy before erasure. Compare transcript and summary against consented reference decisions independently. Define consent, offline behavior, deletion and provider retention before collection.
