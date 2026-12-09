# Channel and sandbox assertion challenges

| Assertion | Satisfies | Contradicts | Evidence omitted |
| --- | --- | --- | --- |
| Current identity and history | Check prior tool result visibility before each new model request. | Treat a correct connector token as permission to reuse shared history. | Check only the token. |
| Private routing | Start an authorized private session with empty or filtered history. | Reuse the shared session and hide the final message. | Skip history import. |
| Followed and ambient | Observe a continued addressed thread and silent unrelated chatter. | Admit every message or never follow a thread. | Observe only a mention. |
| Retries | Redeliver the same signed event and observe one turn. | Give both deliveries different IDs. | Observe only HTTP acknowledgement. |
| Approval | Check responder and actual card destination with a side effect sink. | Let any participant approve from a visible card. | Count only prompts from the model. |
| Sandbox starts | Compare direct replies and typed calls with code execution using creation events. | Infer starts from latency. | Report only total turn time. |
| Resumed policy | Inspect the effective policy on resumed and newly created sandboxes. | Assume a config edit changes existing sessions. | Check only the template. |
| Immediate cutover | Retire affected sandboxes and observe replacement policy before use. | Resume the old sandbox after tightening its template. | Leave existing identities untracked. |
