# Source and Status Index

Use sources for their demonstrated scope. This skill synthesizes portable decision methods; it does not reproduce vendor component specifications or turn examples into universal requirements. General source status and URLs were checked 2026-07-13; external-agent sources below were checked 2026-10-04.

| Source | Status | Use in this skill | Do not infer |
|---|---|---|---|
| [ISO 9241-210:2019](https://www.iso.org/standard/77520.html) | International Standard for human-centred design for interactive systems, second edition published 2019 and confirmed 2025 | Lifecycle framing: understand context, specify user requirements, produce design solutions, and evaluate them iteratively | A detailed interface-pattern catalog, fixed research protocol, or certification verdict |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | W3C Recommendation; current published page dated 2024-12-12 | Establish that accessibility criteria require a separate, scoped contract and evidence path | That a usability session, design review, or automated scan establishes conformance |
| [W3C Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) | W3C Working Group Note whose status section describes the material as work in progress | Supplemental inclusive-content and interaction considerations for cognitive and learning disabilities | WCAG success criteria, legal requirements, or universally applicable prescriptions |
| [GOV.UK Government Design Principles](https://www.gov.uk/guidance/government-design-principles) | Rolling United Kingdom government guidance | Examples of user-need, whole-service, evidence, accessibility, and iteration framing | A universal product lifecycle or proof a pattern fits another domain |
| [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) | Rolling United Kingdom government service guidance | Example considerations for task-based, moderated observation and session conduct | A mandatory method, participant count, or success threshold |
| [GOV.UK research consent](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research) | Rolling United Kingdom government service guidance | Example consent transparency, recording, withdrawal, and data-use considerations | Legal advice or a consent form valid in every organization or jurisdiction |
| [USWDS Design Principles](https://designsystem.digital.gov/design-principles/) | Rolling United States government design-system guidance | Examples of accessibility, continuity, trust, evidence, and device/context considerations | A mandatory component library, breakpoint model, or universal government policy |
| [Microsoft HAX Toolkit: Human-AI Interaction Guidelines](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) | Maintained toolkit; describes 18 guidelines synthesized from research, first presented in a 2019 CHI paper | Observable user-facing control and recovery considerations across initial, ongoing, failure, and long-term interaction | That every guideline applies to every product or substitutes for local evidence |
| [Google People + AI Guidebook: Feedback + Control](https://pair.withgoogle.com/guidebook-v2/chapter/feedback-controls/) | Rolling product-design guide; page checked 2026-10-04 | Consider users' control, opt-out, attention, and accurate expectations about feedback impact | A guarantee that a control or feedback pattern will improve outcomes in a particular product |
| [Model Context Protocol: Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | Versioned MCP specification, 2026-07-28; checked 2026-10-04 | Protocol-specific evidence that authorization is for a target resource, useful when scoping an MCP integration | Proof that an arbitrary agent host, client, or product supports MCP or has authenticated a human |
| [Model Context Protocol: Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | Versioned MCP specification, 2026-07-28; checked 2026-10-04 | Tool descriptions, input/output contracts, and protocol distinction between calls, results, and errors | Proof that a tool call is safe, authorized for a product action, or visible to the human in a usable way |
| [MCP Tasks Extension](https://tasks.extensions.modelcontextprotocol.io/) | Extension documentation for task status, input, and cancellation; checked 2026-10-04 | Example protocol task states and explicit note that cancellation is cooperative and may not be honored | A user-facing cancellation guarantee, durable task availability, or product completion evidence |
| [Sarah Simionescu, “Dashboards Are Dead” (Composio)](https://www.youtube.com/watch?v=YiFqcu9YA38) | User-supplied talk, title and link checked 2026-10-04; used as orientation only | Motivates examining external-agent interaction as an interface-design problem | Evidence that dashboards are obsolete, users prefer agents, or any specific interface pattern works |
| [Web Accessibility skill source index](../../web-accessibility/references/source-index.md) | Maintained local catalog source index | WCAG, ARIA, HTML, accessible-name, pattern, and accessibility-evidence authority | That this UX skill owns conformance interpretation |

## Source Discipline

1. Record the exact source, version or page status, retrieval date, and the decision it informed.
2. Separate normative requirements, informative guidance, examples, and this skill's synthesis.
3. Verify live status before making a current-standard claim. A rolling page can change without a versioned release.
4. If a source conflicts with user evidence, policy, legal advice, platform behavior, or the supported accessibility environment, preserve the conflict and route it to the accountable owner; do not silently choose the prettier rule.
5. Do not cite a source merely because its vocabulary resembles the decision. Show the link from source scope to the artifact field or acceptance criterion it supports.

## Visual judgment and its limits

Research reviewed 2026-12-24. The critique procedure and illustrations are design proposals. These sources bound the predictions a reviewer can make.

| Evidence | Use | Limit |
|---|---|---|
| [Tuch et al.](https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/) and [Reinecke and Gajos](https://www.eecs.harvard.edu/~kgajos/papers/2014/reinecke14visual.pdf) | Compare visual complexity and category familiarity at first glance. | Appeal varies across viewers. Brief exposures do not evaluate practiced work. |
| [ProcessGallery](https://ejane.me/assets/pdf/papers/yen2024processgallery.pdf), studies 2–3 | Isolate one improvement for critique. | Novices spotted more issues in isolated edits. The gallery comparison did not establish superior learning gains. |
| [UICrit](https://arxiv.org/abs/2407.08850), table 6, and [UI Judge](https://arxiv.org/abs/2510.08783), figure 3 | Use examples and flag close calls. | Expert-rated feedback and predicted preference do not establish better user outcomes. |
| [Smartphone experiment](https://doi.org/10.3389/fpsyg.2023.1113842) and [performance synthesis](https://doi.org/10.1080/10447318.2026.2664081) | Measure task performance separately from ease. | The experiment found no significant time or score difference. A positive pooled effect varied across studies. |
| [Button feedback](https://theses.gla.ac.uk/7075/1/2016kaaresojaphd.pdf), ch. 4, and [online waits](https://aisel.aisnet.org/jais/vol18/iss3/1/) | Inspect feedback latency and uncertainty. | A storyboard cannot establish device timing or perceived duration. |
| [Split menus](https://doi.org/10.1145/985692.985704) and [choice overload review](https://doi.org/10.1016/j.jcps.2014.08.002) | Test stable locations and decision complexity. | No fixed item count or retention benefit follows. |
