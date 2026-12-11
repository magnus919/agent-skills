# Gemini Decision 1

Gemini Decision 1 evaluates closed-set questions over shared multimodal input.
Use it for judgments such as ticket routing, applicability of a document, or
whether a proposed call matches a request. The application owns policy and
effects. This guide reflects public documentation reviewed on 2026-12-11.
Availability, pricing, and schemas are route-specific.

## Choose the route first

| | Google Gemini Developer API | OpenRouter |
|---|---|---|
| Model | `gemini-decision-1` | `google/gemini-decision-1` |
| Transport | Beta `POST https://generativelanguage.googleapis.com/v1beta/decisions`; Python `client.decisions.create` | `POST https://openrouter.ai/api/alpha/decisions` |
| Authentication | Gemini API key in `x-goog-api-key` with REST | Bearer OpenRouter key |
| Shared evidence field | `input` accepts text or typed media blocks | `state` accepts text, structured data, or supported content parts |
| Binary criteria shape | Optional `true_description` and `false_description` inside `criteria` | Gateway examples use `true` and `false` inside `criteria` |

Use the route's own media and serialization contract. Google's documentation
covers text, images, audio, video, and PDFs, up to 1,000 questions per shared
input within 262,144 tokens across input and all questions. Question
instructions are text. Serialize multi-turn context as text and attach
approved media in the shared input. Check route limits, supported MIME
types, and representation of document or video segments before using them.
Media resolution and segment selection affect both evidence and token usage.
Verify availability and limits against the account and deployment you will
use, including enterprise availability if required. [Google REST reference](https://aistudio.google.com/api-reference/decisions/create-decision) · [Google Codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api) · [OpenRouter model listing](https://openrouter.ai/google/gemini-decision-1)

For PDF evidence, Google accepts a `document` block in `input` and documents
page ranges and content layers. OpenRouter accepts a top-level `file` part
in `state`. Its Gemini adapter accepts supported files as base64 data URLs
or public HTTPS URLs with compatible file extensions. Use the route-specific
schema and avoid assuming a direct API media option survives gateway
translation. Check whether the selected representation retains the evidence
needed for the question. [Google REST reference](https://aistudio.google.com/api-reference/decisions/create-decision) · [OpenRouter multimodal guide](https://openrouter.ai/docs/guides/community/multimodal-decisions)

For Google's direct route, multiple questions share one billed input prefix.
Each question adds input tokens for its own wording and criteria. Across
requests, repeated input is billed again. The documented Decisions API
supports neither context caching nor Google's offline Batch API. Measure
cost and failure impact at representative batch sizes. [Google Decisions limits](https://aistudio.google.com/docs/decisions-api#limitations) · [Pricing](https://aistudio.google.com/docs/pricing#gemini-decision)

## Interpret the answer before applying policy

- **Noul** returns the probability that the proposition holds. Confidence can
  be high when the proposition is false. Google's Codelab illustrates
  `noul=0.02` with `confidence=0.98`. A positive-evidence threshold uses
  `noul` for a positively worded proposition. The direct API documents a
  Noul range of 0.01 through 0.99.
- **Choice** returns the winning supplied key and per-key probabilities.
  Include an explicit out-of-scope candidate when the workload needs one.
  Google's direct API sorts keys in UTF-8 byte order and resolves exact
  ties to the first key. Reordering the JSON map alone leaves model option
  positions fixed. To vary positions, use explicit position keys and
  permute the candidate-to-key mapping while preserving it for scoring.
- **Score** returns the expected index on the ordered rubric. Preserve the
  legend and distribution so a mean between two levels remains distinguishable
  from mass concentrated at the middle. Google documents 2–255 candidates or
  levels for Choice and Score. [Google question types](https://aistudio.google.com/docs/decisions-api#question-types)

Make each question self-contained. Google's guide says the model sees
neither the question key nor answers to sibling questions. Compose dependent
decisions in application code or in a later bounded request with updated
evidence. [Google request contract](https://aistudio.google.com/docs/decisions-api#request)

A documentation-shaped Google text request for one benign routing judgment:

```json
{
  "model": "gemini-decision-1",
  "input": "Where can I track my order?",
  "questions": {
    "asks_for_tracking": {
      "type": "noul",
      "instructions": "Does the message ask how to track an existing order?",
      "criteria": {
        "true_description": "The message explicitly requests shipment tracking.",
        "false_description": "The message concerns a different topic or lacks a tracking request."
      }
    }
  }
}
```

## Qualify the integration

1. Check the current API version, model or dated route, supported inputs,
   response fields, pricing, quotas, and data terms. Use only approved data and
   minimally scoped evidence. Review retention, logging, region, and provider
   routing before sending production state. Google distinguishes paid and
   unpaid terms. A gateway adds another party to the data path.
2. Test one small authorized input per primitive. Join answers by question ID.
   Validate IDs, type, legal keys, finite values, distribution mass within a
   rounding tolerance, and Score legend order. Test refusals, missing answers,
   timeouts, and malformed data against the application's review or fallback
   path. Google documents whole-request safety blocks as HTTP 400 with an
   error code and no answers. Keep those distinct from validation failures
   and valid negative model answers. Preserve the first-stage ordering or
   refer to review for blocked rerank queries, according to task policy.
   Record the requested model and the returned revision when exposed.
   Treat an omitted revision as unknown.
3. For a migration, replay the same authorized evidence through each validated
   adapter. Record differences required by the wire contracts. Test singleton
   and production batch sizes and each intended modality. Fit thresholds on
   target data, then freeze them for held-out evaluation. Compare completion,
   error rates, p95 latency and cost with fallback included. Use
   [matched comparisons](comparison-design.md) and [request-shape evaluation](request-shape-evaluation.md).
4. For tool-call intent alignment, use the
   [gate qualification procedure](tool-call-gate-evaluation.md) before rollout.

## Source record and limits

**Research question.** What is established about Gemini Decision 1's hosted
contract, and what can System One learn from measured gate and reranking
behavior? Public primary sources were reviewed on 2026-12-11. The search
covered Google's release, model, API and pricing documentation, OpenRouter's
Gemini adapter, the tool-call study's run record and operating points, and
independent workload evidence. The follow-up used direct source retrieval.
Earlier GroktoCrawl REST and MCP connections timed out before retrieval.

**Synthesis.** The provider guides establish distinct adapter contracts and
expose request-size, option-order and refusal cases worth testing explicitly.
The tool-call study makes Gemini a candidate for a shadow comparison. The
reranking preprint shows why request coverage matters even on public data.
The studies address different tasks and neither independently replicates the
other. The [tool-call guide](tool-call-gate-evaluation.md) preserves the gate
operating points and their uncertainty.

| Source | Evidence retained |
|---|---|
| [Google launch](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | Announced on 2026-11-11. Shared prefix, multimodal input, no output-token generation. Launch latency and cost describe Google's setup. |
| [Google developer guide](https://aistudio.google.com/docs/decisions-api), [REST schema](https://aistudio.google.com/api-reference/decisions/create-decision) and [Codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api) | Direct beta route, independent questions, key ordering, answer semantics, whole-request blocks, media, and SDK examples. The sample here was checked against the schema without live inference. |
| [Google model card](https://aistudio.google.com/docs/models/gemini-decision-1) | Hosted model ID and supported feature matrix. Batch processing and caching are unavailable on the direct route. |
| [Google terms](https://aistudio.google.com/docs/terms) and [pricing](https://aistudio.google.com/docs/pricing) | Refresh for billing and data-handling decisions. |
| [OpenRouter contract](https://openrouter.ai/docs/guides/features/decisions), [multimodal adapter](https://openrouter.ai/docs/guides/community/multimodal-decisions), and [model listing](https://openrouter.ai/google/gemini-decision-1) | Gateway schema, criteria, and media translation. The catalog's dated URL displays the same model ID. Verify a pinnable ID and the resolved revision on the intended route. |
| [Study protocol and results](https://github.com/Katawwr/decision-models-review) and [run record](https://raw.githubusercontent.com/Katawwr/decision-models-review/main/runs/raw/RUN_INFO.md) | The run record reports that the gateway returned `google/gemini-decision-1-20261111` on 2026-11-19. The study observed matching probabilities for 100 four-option route checks. Binary serialization differed in that experiment. Current Google docs describe optional structured binary criteria, so verify adapter behavior with the current endpoints. |
| [Independent reranking preprint](https://arxiv.org/html/2611.35121v1#S6.SS4) | Google blocked 409 of 6,003 queries in the evaluated multiple-choice reranking workflow. Each block removed every candidate score for that query. The benchmark used public retrieval collections. Treat the rate as workload-specific and measure all-query ranking quality, successful-call quality, and fallback separately. |

Keep public provider documentation and published measurements as separate
evidence. SDK behavior on the target deployment, route equivalence for media
and binary requests, task-specific calibration, and current end-to-end cost
remain deployment checks. Search-result summaries and forum roadmap
speculation were excluded as evidence for availability. Broad rankings and
different Gemini models were excluded as evidence of Decision 1 workload
performance.
