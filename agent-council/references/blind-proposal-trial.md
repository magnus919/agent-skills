# Two-brief blind proposal comparison

This exploratory trial used two synthetic architecture tasks. The brief and
criteria for each task were fixed before either arm ran. Neither brief was a
production change request.

## Briefs and common rubric

| Brief | Criteria used by both arms and for the desk review |
|---|---|
| Design a small SaaS team's webhook sender for 5,000 events/day. Partners can be down for 24 hours. After acknowledgment, a sender crash must not lose the event. Duplicate deliveries are acceptable if receivers can deduplicate. Operators need replay of failed deliveries without repeating business effects. Compare two plausible designs and recommend one with uncertainties. | Durable ownership before acknowledgment. Stable identity and receiver deduplication across retry and replay. Bounded backoff and operator-visible replay. A concrete operational tradeoff and failure assumption. |
| Design a conference check-in system for 3,000 attendees at two entrances. Either entrance must continue through a 45-minute internet outage, including when entrances lose connectivity to each other. Detect duplicate admissions after reconnect, support organizer corrections, and keep email addresses off the devices. Compare two plausible designs and recommend one with uncertainties. | Offline eligibility and local durable event capture at both doors. No global uniqueness promise during a partition. Stable IDs and explicit reconciliation/correction policy. Local data minimization. |

Desk review scores each item as explicit, partial, or missing in the recorded
design. For example, a webhook design that passes a stable ID and assumes
partner idempotency gets partial credit on repeat effects unless it explains
how the receiver durably couples deduplication to the effect. A check-in
design promising global uniqueness while both isolated doors continue has a
material conflict even if its sync design is sound.

## Arms and budgets

- **Existing council.** Ran the actual CLI from repository revision
  `04d145f2` with `--mode quick --agents 3 --max-rounds 1 --json`, using
  the same brief and criteria as the pilot. The served model was
  `openai/gpt-6-luna-pro`, with generated personas. The harness enforced
  16 upstream calls and a 125-second timeout per brief. Each request asked
  for up to 1,800 completion tokens.
- **Pilot.** Generated two independent proposals in clean calls on
  `openai/gpt-6-luna-pro` and `google/gemini-4-hydrogen`. The initial
  requested completion limit was 1,800 per proposal. The Gemini response truncated for each
  brief, so each received one new independent attempt requesting up to 5,000
  completion tokens.
  Both original attempts are counted. Judges
  `openai/gpt-6.1-sol-pro` and `stepfun/step-3.7-flash:free` saw neutral
  candidate IDs, the brief, criteria and finished proposals. Each judge got both
  orders in fresh calls, requesting up to 3,500 completion tokens per call with a
  42-second timeout per request. The maximum was three generation and four
  judging requests per brief. P1 was the OpenAI draft for webhooks and the
  Google draft for check-in, with both ID-to-artifact mappings fixed on reversal.
- The served model identifiers were verified against the gateway's model
  registry and response metadata. Immutable weight snapshots were unavailable.
  The gateway reported some OpenAI completions above their requested limits.
  The token parameters describe the requests, while the table uses actual
  reported usage. No reference answer, author mapping or previous judge output was supplied to
  the judges. Distinctive model writing styles may still reveal authorship.

## Observations

The elapsed time is the per-arm wall clock, adding both pilot attempts and
excluding the break between them. Token totals sum all upstream responses,
including the truncated generation calls. The model gateway supplied
response costs for all baseline requests and five of seven pilot requests
per brief. These are reported request costs in USD. The provider invoice
was unavailable, as were cost records for two calls per brief.
Setup probes were outside both arms and are excluded.

| Brief and arm | Requests | Tokens | Elapsed | Reported cost | Decision evidence |
|---|---:|---:|---:|---:|---|
| Webhooks, existing | 12 | 107,457 | 94.28 s | $0.02005 | Explicit on all four criteria. Recommends a transactional outbox and requires atomic receiver deduplication. Broker value depends on measured database headroom and backlog isolation. |
| Webhooks, pilot | 7 | 25,679 | 98.80 s | $0.08074, 2 missing | Primary judge returned P1 in both orders. P1 is explicit on all four criteria. P2 provides a concrete 36-hour retry horizon and per-partner isolation concerns, with receiver idempotency left as an assumption. Actual partner deduplication support is unresolved. |
| Check-in, existing | 12 | 104,037 | 107.03 s | $0.01979 | Explicit on all four criteria. Recommends a minimized local roster and an append-only log. Retention and missing-credential handling depend on organizer policy. |
| Check-in, pilot | 7 | 32,175 | 152.33 s | $0.09128, 2 missing | Primary judge returned P2 in both orders. P2 is explicit on all four criteria. It recommends per-entrance relays with local durable fallback and rejects timestamp-only duplicate resolution. Relays add operations, while P1's simpler local logs and central reconciliation leave more duplicate handling to organizers. |

The secondary judge produced no valid order pairs. Three replies used an
unexpected structure with multiple preference fields. The other check-in
reply truncated. Preserve all four as missing verdicts rather than treating
apparent rankings as votes. The primary judge produced four valid verdicts
with no abstentions or flips in this sample. There is no cross-family
agreement result. The synthetic reversal in the
[procedure](blind-proposal-comparison.md#worked-reversal) covers the explicit
unstable-ranking decision case.

Both configurations produced recommendations that met the brief-level
criteria in this desk review. The pilot surfaced tradeoffs and used fewer
tokens, while the reported costs and elapsed time were higher on both briefs.
This is a two-case, single-run comparison. The criterion review was performed
for this trial by the contributing model after seeing outputs and is neither
blinded nor independently adjudicated. Different model mixes, request counts,
phase structures and output budgets preclude attributing the observations
to blinding or diversity. No design was deployed or tested under failure.
These results support documenting the procedure as optional guidance.
