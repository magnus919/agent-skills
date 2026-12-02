# Workflow delivery and fan-out research

Collected 2026-12-02. The investigation used the conference case to ask how a
delivery adapter should choose an output and how a workflow should decide which
branches to run and wait for. GroktoCrawl searches covered workflow contracts,
topology, partial search results and supporting controls. The first captured
upstream page was inspected for each query, including its continuation offsets.
Primary documentation, papers and operator reports were reviewed. Secondary
recaps and later upstream pages were outside this targeted review. The
[retrieval receipts](retrieval-receipts.json) record selected captures and
queries with hashes of the original responses.

| Evidence | Retained finding | Scope |
|---|---|---|
| [Ayaz's talk, 21:40–29:40](https://www.youtube.com/watch?v=aHcf51UADUY&t=1300s) and [slides](https://hosted-files.sched.co/agntconmcpconeu26/3d/An%20Orchestra%20of%20Agents%20%28AGNTCon%2025-min%29.pdf) | A fast dev.to branch returned an error. The Discord consumer stopped at its final event and published the error. The development viewer drained the stream, so the test missed the incident path. The speaker also showed queries going to irrelevant branches. | Operator report. Production samples, deployed revision and concurrency remain unverified. |
| [Pinned bot source](https://github.com/AhsanAyaz/code-with-ahsan/blob/29feea3e4a7a065ba872b3a1426d72f9d47505e7/agent/discord_bot/bot.py#L368) and [ADK 2.14.1 event source](https://github.com/google/adk-python/blob/v2.14.1/src/google/adk/events/event.py) | The inspected adapter selects the last nonempty final text after draining. Multiple agents can emit final responses in one invocation. | A later public snapshot. An isolated replay of the helper selected leaf text when synthesis was absent and when a synthetic late leaf followed synthesis. The actual sequential wrapper normally orders synthesis after its branches. |
| [LangGraph stream types](https://docs.langchain.com/oss/python/langgraph/streaming), [Amazon States Language](https://states-language.net/spec.html#parallel-state), [Elasticsearch search API](https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-search) and [The Tail at Scale](https://cs.brown.edu/courses/csci2950-u/s18/papers/p74-dean.pdf#page=6) | Worker events, workflow output and partial-coverage policy have independently documented precedents. Unhandled parallel branch failures, optional search coverage and equivalent replica races call for distinct contracts. | Documented mechanisms and distributed-systems experience. Required evidence for an agent answer still depends on the request. |
| [Kim et al. v3](https://arxiv.org/html/2512.08296v3), [Anthropic Research](https://www.anthropic.com/engineering/built-multi-agent-research-system), [The Illusion of Multi-Agent Advantage](https://arxiv.org/html/2606.13003v1) and [OrchBench](https://arxiv.org/html/2607.25656) | Match budget and task for topology comparisons, measure synthesis independently, and test proposed plans separately from runtime behavior. | Different workloads, methods and evidence surfaces. No estimate of improvement for this workflow. |

The GroktoCrawl fetch of the author-hosted *Tail at Scale* PDF failed. The
authors' text was inspected through the Brown University copy. The Temporal
CAPTCHA and unsuccessful AdaptOrch extraction were excluded from the
conclusions. The initial generic English captions returned HTTP 429. The
original English caption track succeeded, covering speech from 00:06.560 to
30:58.311 of a 30:59 video. The original VTT SHA-256 was
`f8195b9a2c940c5d069ecf750fe13f6153509e304a80a2c88483854481a3fe82`.

## Reproduce the scoped behavior

Run the [offline delivery fixture](../../../harness-engineering/scripts/test_workflow_delivery.py)
and the [offline plan challenge](../../../multi-agent-coordination/scripts/test_source_selection_plan.py)
from the repository root.

```sh
python3 -m unittest discover -s harness-engineering/scripts -p test_workflow_delivery.py
python3 -m unittest discover -s multi-agent-coordination/scripts -p test_source_selection_plan.py
```

The delivery fixture observes a Python TaskGroup cancellation on explicit early
close and accepted payloads or missing receipts at a fake destination. It
does not exercise the ADK runner, deployed Discord handler or a real service.
The plan fixture validates proposed source selections and supported coverage
against fixed inputs. The [matched comparison design](../../../agent-evals-and-observability/references/agent-interface-enrichment.md#compare-source-selection-and-synthesis)
requires separate live evidence for answer, latency and cost claims.
