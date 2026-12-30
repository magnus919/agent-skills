# Evidence and update log · 2026-12-30

Question: what can an author publish, which callers see it, what runs, and
what survives failure? Searched WebMCP, Web Model Context Protocol, declarative
forms, implementation status and DevTools debugging. Compared API algorithms
with implementer guides and a controlled fixture. Excluded third-party bridges,
marketing estimates and demos as evidence of interoperable behavior.

| Source | What it establishes | Limit |
| --- | --- | --- |
| [Community report](https://webmachinelearning.github.io/webmcp/) dated Dec 29, [source snapshot](https://github.com/webmachinelearning/webmcp/blob/3fc5d8c627b0d97cdc3ef4bba6110aa69487b97e/index.bs) | sections 3–5 lifecycle, IDL, origin checks and agent exposure, section 6 risk model | Draft Community Group Report, no final W3C Recommendation |
| [Chrome overview](https://developer.chrome.com/docs/ai/webmcp) and [status](https://chromestatus.com/feature/5117755740913664) | Trial from 149 and development entry points | Check current eligibility, rollout and expiry for your origin |
| [Imperative](https://developer.chrome.com/docs/ai/webmcp/imperative-api) and [declarative](https://developer.chrome.com/docs/ai/webmcp/declarative-api) | Chrome definitions, events, lifecycle, version changes and forms | Living docs can lead installed builds |
| [Community implementation register](https://github.com/webmachinelearning/webmcp/blob/3fc5d8c627b0d97cdc3ef4bba6110aa69487b97e/implementation-status.md) | Chrome and Edge trials (149 and 150), Opera product reports, Firefox and WebKit trackers | Tracking issues do not establish shipping. Polyfill registration cannot establish browser-agent connectivity |
| [DevTools](https://developer.chrome.com/docs/devtools/application/webmcp) and [149 release notes](https://developer.chrome.com/blog/new-in-devtools-149) | Application panel and experimental flags | Inspector visibility differs from use by a model |

## Local countercheck

macOS, Google Chrome 159.0.8154.113 headless, fresh temporary profiles,
loopback HTTP, bundled probe. Three default runs reported a secure context
with neither tested API family. Three final experimental runs passed registration,
discovery of both tools, invocation of lookup_shelf with maps, and removal.
The draft manager was absent. The handle prototype exposed window where
the Chrome example used source. The JS object arrived as JSON text.
The probe accepts both representations for this exact expected result.
An earlier Blink-only flag run listed only the JS tool. Multiple flag
changes prevent attributing the difference to a single switch.

These observations support this build and fixture only. Form invocation,
agent selection, cross-origin operation, other engines, production trials,
draft examples and real transactions remain unverified. No performance
or accuracy improvement follows from these tests.

## Recheck on upgrade

Record exact source revision and build. Diff IDL, schema requirements,
signal placement, event targets, origin options, policy tokens and errors.
Check the [proposal repository](https://github.com/webmachinelearning/webmcp)
for independent explainers before treating continuations or declarative
extensions as normative. Run the default and enabled probes three times each.
Compare form submission and frame tests separately. Retain a discrepancy
until reproduced on the target, then update the relevant guide and eval.
Report upstream with a minimal page, build, settings, expected algorithm,
actual redacted output and whether ordinary UI still works.
