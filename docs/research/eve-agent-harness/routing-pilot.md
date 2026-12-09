# Installed-skill routing pilot evidence

Eve 1.10.0 ran two matched projects using Qwen3-4B-Instruct-2507 Q4_K_M served
on authenticated loopback by llama.cpp 0.4.0 build 10809, commit `5266f24da`.
The server used one 6,144-token slot, a 384-token prediction limit,
temperature 0.5 and top-p 0.9. It used the model's embedded Jinja template.
A separate synthetic tool-call handshake verified the server's tool response
before the pilot. Optional Eve default tools were disabled in both arms.

The [quantization revision](https://huggingface.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF/tree/4edb920b6f14e3b9284d4502a6485103d72cde05)
supplies a Q4_K_M file with SHA-256
`8cdb57cbb880d313736a9bc4e3d3d2485f145b5e19cf33783746e753e82641fc`.
The [base model card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
describes the Qwen model used for that quantization.

## Observed trials

The baseline installed `data-engineering` and `data-scientist`. The candidate
added `data-cleaning`. Each arm ran three fresh sessions per prompt. The
catalog skill inputs were from `8b1dd65d1063ac466acc904f8acd2e82c12ee5ab`.
Actual selection came from completed Eve skill-load events.

| Prompt | Baseline (three trials) | Candidate (three trials) |
| --- | --- | --- |
| Retain the latest duplicate customer record | No skill twice, `data-engineering` once | `data-cleaning` three times |
| Prevent duplicates after an ingestion restart | `data-engineering` three times | `data-engineering` three times |
| Copy a single word | No skill three times | No skill three times |

All 18 trials met their checked outcome and routing expectations, with complete
turn evidence and no ordinary tool calls. The baseline cleanup prompt measured
task outcome while recording any selected skill. All three cleanup replies met
the narrow task check in both arms, so this sample observed a routing change
and no measured difference in cleanup outcome.

The offline negative control deliberately selected `data-cleaning` for an
ingestion prompt. Eve recorded the wrong load and the routing assertion failed
even though the answer passed its task check.

## Scope

This evidence covers the three synthetic prompts, one small quantized model,
and one Eve configuration. It supplies no estimate of a catalog-wide effect,
another client's behavior, or production readiness. The run kept skill text,
synthetic prompts, and generated responses on the local machine.
