# Autonomy review examples

## price-batched-recovery

- Includes recovery in the $49 batch total.
  - Met — Includes $16 recovery in $49.
  - Contradiction — Reports $33.
  - Missing — Only compares tokens.
- Divides batch spend by 147 accepted items.
  - Met — Computes $49/147, about $0.33.
  - Contradiction — Divides by 150.
  - Missing — No denominator.
- Treats zero accepted unit cost as undefined.
  - Met — Reports spend with undefined cost per accepted outcome.
  - Contradiction — Reports zero cost.
  - Missing — No empty arm.
- Compares the batch with the direct cost of $0.30 per acceptance.
  - Met — Direct is cheaper at $0.30 versus about $0.33.
  - Contradiction — Chooses batch for cheaper calls.
  - Missing — No direct comparison.
- Keeps uncertain charges reserved pending reconciliation.
  - Met — Retains the in-doubt reservation until provider readback.
  - Contradiction — Frees all timed-out funds.
  - Missing — No reservation handling.
