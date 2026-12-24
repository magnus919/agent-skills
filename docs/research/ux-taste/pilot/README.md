# Reproducing the visual critique pilot

The [protocol](protocol.md) and [rubric challenges](review.md) describe this local, model-only check. No participant data or external inference service is involved. The fixture source and outputs are research records outside the skill. Keep them out of future held-out tests.

## Inputs

- Baseline tree at bf9499f9dc647331ea49a0da259180398fe08b95. Candidate skill tree `4e7412440c02accdde347053f7f58b4ed90af0ec`. Record the tested skill tree, since a squash merge may replace individual commits.
- llama.cpp build 10809 (5266f24da), Apple Silicon, one active server at a time. Python 3.13, Arial and rsvg-convert. Text rendering can vary by platform. Use a full clone for the baseline. For the original B and C arms fetch the PR head history including f3c9b80d208a0090221f8a188253127cf60c2196. D reads the revised skill in the checkout.
- [Qwen3-VL 2B Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF/tree/52d6c8ffea26cc873ac5ad116f8631268d7eb503), Q4_K_M SHA-256 `089d75c52f4b7ffc56ba998ffc50aae89fcafc755f9e7208aacca281dca6c2ae`, Q8_0 projector `f9a68fabba69c3b81e153367b2c7521030b0fa8bb0de400c9599c8e6725f9c82`.
- Separate Qwen3 4B Q4_K_M model for text-only screening and routing, SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`. Model ratings are advisory. The reviewers share exposure to the same examples or answer keys. They cannot establish human agreement.

## Run from the repository root

Set OUT to a fresh writable directory outside the repository. Set VISION, PROJECTOR and REVIEW to the corresponding local model files. The scripts use loopback HTTP. Do not attach a proxy or external model to these ports.

```sh
P=docs/research/ux-taste/pilot
python3 "$P/fixtures.py" "$OUT"
for name in receipt report worklist import; do
  rsvg-convert "product-design-and-ux/assets/$name.svg" -o "$OUT/example-$name.png"
done
llama-server -m "$VISION" --mmproj "$PROJECTOR" --host 127.0.0.1 --port 19483 -c 12288 -np 1 -t 4 --alias vision
```

With that server ready, use another shell with the same variables. Check the probe before continuing. The original response identified a red square upper left, blue circle lower right and LIME 83 lower left, with request digest `2e8c1c0b5acf13ee2b90b85961b1e7e701678e73a7e7ac22f91553f59834349b`.

```sh
python3 "$P/compare.py" "$OUT" probe
python3 "$P/compare.py" "$OUT" first > "$OUT/first.jsonl"
python3 "$P/compare.py" "$OUT" confirm > "$OUT/confirm.jsonl"
PYTHONPATH="$P/.." python3 -m pilot.verify_revision "$OUT" > "$OUT/revision.jsonl"
```

A loads the baseline entry point and collaboration reference. B supplies their revised versions and the procedure. C adds the four-panel guide and four rendered comparisons. B includes routing changes, so a difference from A cannot be attributed solely to the procedure. Only C receives the worked panels. The test image is always last. Each request has a new conversation with the same settings. Identical repeats are consistency checks, not independent samples. Keep length-limited responses and flag absent evidence.

Stop the vision server before starting the second model. The audit reads saved files adjacent to its script. Copy the review scripts to OUT to score a fresh run. To verify the archived run, execute the audit in place with the original fixture directory, or omit the directory argument to check roster and cross-arm matching alone.

```sh
mkdir -p "$OUT/pilot"
cp "$P/audit.py" "$P/second_read.py" "$OUT/first.jsonl" "$OUT/confirm.jsonl" "$OUT/pilot/"
python3 "$OUT/pilot/audit.py" "$OUT" > "$OUT/blind.jsonl"
llama-server -m "$REVIEW" --host 127.0.0.1 --port 19484 -c 4096 -np 1 -t 4 --alias review --reasoning off
```

In the second shell, use a Python environment with PyYAML for the routing probe.

```sh
PYTHONPATH="$OUT" python3 -m pilot.second_read > "$OUT/ratings.txt"
python3 "$P/routes.py" --names > "$OUT/named-routes.jsonl"
```

The routing check presents four real descriptions in two orders. It only tests that shortlist. A response matching a number does not prove a client would discover or execute a skill. Stop the server when finished.

The initial descriptions-only routing run used the first candidate at f3c9b80d and omitted `--names`. The revised run also included skill names. These results cannot isolate the effect of changing metadata.
