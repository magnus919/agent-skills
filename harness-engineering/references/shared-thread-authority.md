# Authority in shared conversations

Use this contract when several people share an agent conversation. Keep the
conversation address, turn caller, credential subject, approver and audience
distinct.

| Boundary | Trusted decision |
| --- | --- |
| Ingress | Authenticate the sender and bind the workspace and thread. |
| Turn | Keep the caller fixed. Queue other speakers under their own identities by default. If they can steer the current turn, hold use of the caller's delegated authority until the caller confirms. |
| Context | Before constructing the model request, filter prior messages, tool results, attachments and summaries by the new caller's current access and purpose. Preserve provenance and access scope through compaction and history import. Withhold private content with missing labels. |
| Action | Resolve the current grant for this tool, target and exact operation. Bind approval to that operation and check the responder's role. |
| Delivery | Verify the actual recipients before rendering text, attachments, links or cards. Withhold restricted content or use a separately authorized destination. |

A private read can be valid for one turn and unavailable to the next speaker.
Filtering the reply still leaves the model request exposed if it reused private
context. Use a separately authorized session for private work when the adapter
cannot isolate context within a thread. Apply the same checks when importing
thread history or summaries into that session.

## Exercise the boundary

Use Alice, Bob, an invented private value and a public control. Confirm Alice
can receive the private value in an authorized delivery. Start Bob's turn at
the same conversation address and capture its assembled model input and delivered
reply. The public control should reach both sinks and the private value neither.
Exercise delivery separately with an Alice-authorized result and a shared
audience. In a separate steering case, require Alice's confirmation before
restoring her delegated grant and deny Bob's attempt to confirm for her.

Run `python3 -m unittest discover -s scripts -p 'test_shared_thread_authority.py'`
from this skill directory. The offline model uses exact synthetic values and an
echoing responder. Qualify the real adapter with the same observations before
admitting sensitive data.

See the [workshop and source notes](../../docs/research/eve-agent-harness/README.md).
