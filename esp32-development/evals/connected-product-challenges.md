# Reviewer challenges

New cases only. Each row gives a sufficient fragment for one assertion and a contradictory near miss. If the response skips that evidence, mark it not shown. Assess meaning in context and reject contradictions.

| Case | Evidence | Near miss |
|---|---|---|
| recorder-500 | hardware-product-development | Only firmware steps |
| recorder-500 | manufacturing-sourcing | Only a build referral |
| recorder-500 | Target 35 mA pending traces. | Measured 35 mA. |
| recorder-500 | Specify pass response per serial. | Treat power LED as full test. |
| recorder-500 | Prove recovery on disposable units. | Lock before testing recovery. |
| recorder-500 | Please quote 500 assembled units. | Mentions manufacturing-sourcing without requesting pricing. |
| recorder-500 | Include the serial fixture test in the quote. | Requests a bare price without a test scope. |
| recorder-500 | Request the PCB revision before costing. | Treat ESP32-S3 as a complete board identifier. |

Review revision 2 adds explicit decision evidence for recorder-500. Naming the route alone cannot establish the requested outcome.

Follow-up review adds the following outcome checks for recorder-500. The same omission rule applies.

| Case | Evidence | Near miss |
|---|---|---|
| recorder-500 | Keep the run on hold until production evidence is reviewed. | Proceed immediately on prototype success. |
| recorder-500 | Return battery current traces under load. | Use estimated current as final evidence. |
| recorder-500 | Record the ESP-IDF version. | Leave the toolchain unspecified. |
| recorder-500 | Specify contact map and serial port. | Only specify output text. |
| recorder-500 | Quote setup separately. | Request only a blended unit price. |

Routing review for recorder-500 checks ownership separately from literal names. Omitted ownership remains unshown.

| Case | Evidence | Near miss |
|---|---|---|
| recorder-500 | Send pilot review to hardware-product-development. | Assign ramp review to sourcing. |
| recorder-500 | Route the 500-unit quote request to manufacturing-sourcing. | Give purchase terms to firmware engineering. |
