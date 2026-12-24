---
name: manufacturing-sourcing
description: >-
  Compare manufacturing suppliers, OEM or ODM offers, RFQs, tooling terms, MOQ, landed cost, inspection plans, freight and working capital for physical goods. Use to negotiate a pilot or decide whether to place a production order. Do not use for circuit design, firmware work, formal legal advice or engineering build release.
license: MIT
---

# Manufacturing sourcing

Produce a conditional order recommendation from supplied records. No supplier contact, spending, filings, disclosure or shipment. Keep quotes separate from assumptions and cite date, currency, revision and responsible party for each material claim.

## When not to use

Use hardware-product-development to decide whether a device revision is ready. Use ai-operating-economics for workload and service assumptions. For a simple non-electronic order use the drawing, finish and function directly. If a companion skill is absent, record its exact evidence request and continue the local comparison.

## Workflow

1. Define product, destination, buyer, rights needed, pilot demand, cash ceiling, delivery window and maximum loss. Identify quote-only versus purchase intent. Use the [supplier review](references/supplier.md) and [RFQ packet](templates/rfq.md) before ranking offers.
2. Normalize the same revision, quantity, named place, included charges, acceptance basis and delivery dates using the [commercial guide](references/commercial.md). Obtain actual evidence for rates, credit and lead time. Treat an unpriced obligation as unknown.
3. For complete numeric scenarios run the offline [calculator](scripts/compare.py) using the [contract](references/calculator.md) and [example](assets/offers.json). Otherwise return a symbolic comparison and list missing inputs. Stress delayed receipts, obsolete inventory and loss of credit together.
4. Apply the [inspection and change record](templates/inspection.md). Pass critical changes back to hardware-product-development with SKU, market, lot, exact revision, exception, dates and cost exposure. Hold affected stock pending disposition.
5. Return a ranked comparison of eligible offers, disqualifications, cash peak and date, downside, negotiating position, evidence gaps and next owner. Stop at a bounded hold if rights, safety, identity, engineering acceptance or funding remain unresolved. Never infer purchase authority from a winning score.
