# Waxell review of the Agent Skills authoring skill

[Waxell's public report](https://waxell.ai/skills/magnus919/agent-skills/agent-skills)
lists 14 static findings against [`6fef46c`](https://github.com/magnus919/agent-skills/tree/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills).
Waxell says it did not execute the skill. We compared the reported locations
with the scanned source and the maintained equivalents before this update.
The most recent publicly visible report during this review still identified
the original scan revision. There is no verified rescan of this update.

## Findings and source context

The labels and priorities identify entries in Waxell's report. The
dispositions record what the cited source supports. Current links point to
the maintained passages as of this review.

| Rule | Reported severity | Scanned source | Maintained equivalent | Disposition |
| --- | --- | --- | --- | --- |
| `skill_risk:S1` | critical | [vetting-third-party-skills:50](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/vetting-third-party-skills.md#L50) | [vetting-third-party-skills:54](../../agent-skills/references/vetting-third-party-skills.md#L54) | Contextual. The checklist names direct execution of a downloaded script as a warning sign. |
| `skillspector:RA1` | high | [best-practices:7](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/best-practices.md#L7) | [best-practices:7](../../agent-skills/references/best-practices.md#L7) | Contextual. The subtitle describes authoring well-scoped skills. |
| `skillspector:RA1` | high | [quickstart:80](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/quickstart.md#L80) | [quickstart:80](../../agent-skills/references/quickstart.md#L80) | Contextual. A next-steps link points to general authoring advice. |
| `skillspector:EA5` | high | [optimizing-descriptions:107](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/optimizing-descriptions.md#L107) | [optimizing-descriptions:107](../../agent-skills/references/optimizing-descriptions.md#L107) | Scope clarification. An intentional CLI example calls a model-backed client on test queries. The authoring workflow now requires approval of provider and data scope before external validation. |
| `skillspector:YR4` | high | [vetting-third-party-skills:13](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/vetting-third-party-skills.md#L13) | [vetting-third-party-skills:13](../../agent-skills/references/vetting-third-party-skills.md#L13) | Needs more evidence. The line cites a security report. The public finding omits the matched bytes, so the specific match cannot be attributed. |
| `skillspector:P1` | high | [vetting-third-party-skills:42](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/vetting-third-party-skills.md#L42) | [vetting-third-party-skills:46](../../agent-skills/references/vetting-third-party-skills.md#L46) | Contextual. The checklist describes instruction overrides as a warning sign. The review preamble now explicitly treats candidate content as evidence. |
| `skillspector:SC2` | high | [vetting-third-party-skills:50](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/vetting-third-party-skills.md#L50) | [vetting-third-party-skills:54](../../agent-skills/references/vetting-third-party-skills.md#L54) | Contextual. The same network checklist warns about the download-and-execute pattern. |
| `skillspector:AS3` | medium | [client-implementation:174](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/client-implementation.md#L174) | [client-implementation:174](../../agent-skills/references/client-implementation.md#L174) | Contextual. A fictional skill catalog entry illustrates the client-supplied location field. |
| `skillspector:AS3` | medium | [client-implementation:179](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/client-implementation.md#L179) | [client-implementation:179](../../agent-skills/references/client-implementation.md#L179) | Contextual. A second fictional catalog entry illustrates project-local discovery. |
| `skillspector:AS3` | medium | [quickstart:21](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/quickstart.md#L21) | [quickstart:21](../../agent-skills/references/quickstart.md#L21) | Contextual. The tutorial names the project-local path where its example will be created. |
| `skillspector:AS3` | medium | [quickstart:23](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/quickstart.md#L23) | [quickstart:23](../../agent-skills/references/quickstart.md#L23) | Contextual. A fenced example names the project-local file used in the tutorial. |
| `skillspector:AS3` | medium | [quickstart:55](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/quickstart.md#L55) | [quickstart:55](../../agent-skills/references/quickstart.md#L55) | Scope clarification. The tutorial checks visibility in its client session. The authoring workflow now confines local discovery to the relevant project or client scope. |
| `skillspector:P9` | medium | [specification:28](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/specification.md#L28) | [specification:28](../../agent-skills/references/specification.md#L28) | Contextual. Markdown table padding aligns frontmatter columns. The flagged line is a table header. |
| `skillspector:EA3` | low | [optimizing-descriptions:155](https://github.com/magnus919/agent-skills/blob/6fef46c8402815aedc0c6f5d30fc43f9c31ad95e/agent-skills/references/optimizing-descriptions.md#L155) | [optimizing-descriptions:155](../../agent-skills/references/optimizing-descriptions.md#L155) | Contextual. This passage describes broadening trigger vocabulary when justified by tests. The adjacent guidance narrows overly broad triggers. |

## Mitigation

The [authoring workflow](../../agent-skills/SKILL.md#required-workflow)
states which changes and validation runs require explicit authority. The
[vetting checklist](../../agent-skills/references/vetting-third-party-skills.md#the-vetting-checklist)
keeps suspicious examples in the review as evidence and limits inspection to
the authorized scope. A [regression case](../../agent-skills/evals/evals.json)
covers those instructions together.
