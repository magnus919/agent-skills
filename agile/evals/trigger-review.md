# Manual trigger review

Check each decision against the description and the nearby specialist descriptions.
These prompts exercise routing and stay outside the portable output-quality cases.

| Prompt | Expected | Reason |
|---|---|---|
| We call ourselves Agile but users never see completed software. Which feedback loop should we fix first? | Load agile | Agile delivery diagnosis |
| Help me launch a Scrum team and decide what to do in its first review. | Load agile | Method setup, team charter, Scrum events |
| Our retrospectives always end with a task list and no follow-up. Can you coach us through the next one? | Load agile | Retrospective facilitation and coaching follow-through |
| Calibrate service expectations and WIP limits from my Kanban cycle-time history. | Load kanban-guru | Flow-system design |
| Turn this validated problem into a six-week Shape Up pitch with an appetite and rabbit holes. | Load product-shaping | Shaping a bounded bet |
| Compress this approved AI task into a BMad contract and track its execution status. | Load bmad | Agent-specific method contract |
| Our PM and two engineers use coding agents. Help us handle review limits and decide which Agile meetings to keep. | Load agile | Human-led team delivery design with AI assistance |
| Configure an agent runner's tools, permissions, and provider retries. | Route to the agent operations or tool skill | Runtime controls are the primary work |
