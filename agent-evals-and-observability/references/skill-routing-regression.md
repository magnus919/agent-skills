# Compare skill routing with realistic installed sets

Use this check when adding a skill, changing its description or exposing new
tools to a client that selects capabilities automatically. A skill tested alone
can still displace a neighboring skill when the client discovers both.

## Design the comparison

1. Pin the client, model and model settings, tool policy, runtime inputs and
   current installed skill revisions. Record the eligible skills and any
   requested additions. Start with a few neighbors that overlap in actual
   requests, then repeat against a representative installed set if needed.
2. Compare the current set with the candidate set under the same fresh-session
   conditions. Change one description or capability at a time. Keep the
   prompts ordinary and run through the client's natural selection path.
   Explicitly invoking a skill bypasses the decision under test.
3. Include a request for the changed capability, a neighboring workflow
   whose routing should stay stable, and a request that needs no skill.
   Add an ambiguous case only if the intended behavior can be observed.
4. Capture actual load events, tool calls and task outcomes. Inspect runtime
   receipts or artifacts for effects. Failure to observe a trace is missing
   evidence. Treat a successful turn with complete events and no skill load
   as a genuine no-load result.
5. Run repeated matched trials and report per-case counts. Verify that the
   oracle detects a deliberately broad description or an injected false load.
   An offline control checks the measurement path. Only real-model trials
   observe how the selected client responds to the installed descriptions.

The catalog's standard paired runner stages one skill snapshot per side.
Use a client-level project that discovers the selected set for these trials.
Keep pilot runs opt-in and preserve unresolved or missing evidence without
claiming a semantic verdict. [Eve skill-load assertions](https://github.com/vercel/eve/blob/41d3f710bd7e8e86b88a2f093984b8600baa06e8/docs/evals/assertions.mdx)

## Run the supplied pilot

The Eve 1.10.0 example compares data engineering and data science with the
same set plus data cleaning. It uses the catalog's actual skill directories
and matched synthetic requests for selecting the candidate, preserving a
neighbor, and replying without a skill. Use a clean catalog checkout for
recorded trials. From that checkout, supply an existing scratch volume and a
new reports directory:

```sh
python3 agent-evals-and-observability/scripts/run_skill_routing_pilot.py \
  --work-root /path/to/scratch --reports /path/to/reports --repeats 1
```

Node.js 24+, npm and Python 3 are required. This installs the pinned Eve package
in the scratch project. The mock responder drives the controls without sending
model requests. Rerun with a new reports path and `--inject-collision`. The
negative control intentionally invokes data cleaning for the pipeline request.
Expect a failed candidate gate on that one prompt and a recorded wrong load.

For local real-model trials, start a tool-capable OpenAI-compatible model
server on loopback. Pass `--model reported-model-id --local-api-port 8080
--local-context-tokens 8192 --repeats 3` to use it. Supply the context size
configured per slot on the local server. Set `ROUTING_LOCAL_API_KEY` if the
loopback endpoint requires authentication. The pilot disables optional default tools and the local
transport rejects redirects. For an authorized Vercel AI Gateway account,
pass `--model provider/model --repeats 3` without a port. Keep the model
and its settings fixed across the paired projects. The work directory
is temporary. The output directory keeps raw per-arm eval reports, the package
and server logs, and `run.json` with catalog revision, entry hashes, expected
sample size and per-case observations. Check that each arm has every case and
repeat before drawing a comparison. The fixture's lightweight answer checks
cover only the expected properties of these prompts.

See the [worked local trial](../../docs/research/eve-agent-harness/routing-pilot.md)
for the model, repeated selections and scope.
