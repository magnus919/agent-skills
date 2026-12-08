# Qualify an Eve Slack channel

Use the docs bundled with the installed Eve release. This recipe uses
`eve@1.10.0`. Review bot scopes, route authentication, workspace identity
mapping and the approval policy before connecting a test workspace.

## Configure behavior

1. Start with the Slack scaffold and explicit mentions in a test channel.
   Use `defaultSlackAuth` or a verified equivalent for per-sender identity.
   Apply the channel access decision to both inbound messages and approval
   callbacks. Configure tool and connection approval when the action requires it.
2. Keep followed-thread replies and ambient listening distinct. A followed
   thread has an active session to continue. Ambient listening also admits
   unmentioned messages from explicitly chosen channels and needs additional
   message subscriptions and history scope. Filter before invoking the model,
   then verify irrelevant chatter produces no reply or activity status.
3. Keep responses and approval cards in their authorized destination. Authorize
   the responder and exact requested operation before dispatch. Recheck current
   authority after a parked approval resumes. Render recoverable delivery
   failures with a safe reference an operator can correlate. Avoid returning the
   raw exception, tool inputs, or another participant's private data.

## Isolate sensitive work

Eve's Slack routing uses the thread as its session address. Per-turn credentials
and steering controls do not filter earlier tool results in a shared session.
Use the shared channel for public-to-that-audience tasks. Route private work to
a separately authorized session. When implementing that route, verify the
recipient and destination, start with empty context or import only explicitly
authorized records, and keep the result out of the shared thread. A session ID
is a lookup address. Enforce resource authorization independently.

Exercise two speakers with the same thread address and capture what the later
model request receives as well as the delivered text and cards. Use the catalog
[shared conversation contract](../../harness-engineering/references/shared-thread-authority.md).
Track proposed per-speaker behavior at [Eve issue #7190](https://github.com/vercel/eve/issues/7190).

## Verify ingress and delivery

Run a fixture against the same Eve release with a fixture signing secret,
deterministic model, and recorded Slack API sink. Use a separate test-workspace
smoke for installed scopes and platform rendering. Eve's
[conformance driver](https://github.com/vercel/eve/blob/5908b422eda62a99daf7daec667a02184b9976b6/packages/eve/src/internal/testing/channel-conformance/slack-driver.ts)
shows the outgoing recording seam at `api.fetch`.

| Exercise | Observe |
| --- | --- |
| Signed mention, then Slack redelivery with the same event ID | One admitted turn and one final reply in the expected thread. |
| Followed-thread reply and an irrelevant ambient message | One continuation for the directed reply and no status or reply for irrelevant chatter. |
| Approval card and two people | Correct destination and intended responder. The wrong responder generates no tool effect. The eligible response is recorded once. |
| Delivery API fails | Record the failed send independently of a completed turn. Capture a sanitized fallback or an operator-visible delivery failure. |
| Private workflow opened from a shared thread | The private session imports only allowed context and the shared destination receives none of its results. |

To run the bundled offline qualification, copy `assets/slack-channel-fixture/`
to a disposable checkout or scratch volume and enter that directory:

```sh
npm install --no-package-lock --no-audit --no-fund
EVE_FIXTURE_SINK="$PWD/slack-fixture-events.jsonl" npm test
```

The fixture uses Node.js 24+, Eve 1.10.0, a local mock model and a fake Slack
API sink. It checks mentions, redelivery, followed-thread replies, silence,
approval actor and destination, sanitized failure messages and just-bash
startup. It uses an artificial signing secret and calls no live Slack API.
The managed Vercel sandbox and the organization's actual identity/delivery
setup need their own observations. Remove generated dependency and cache
directories after testing.

Keep signed adapter tests separate from evals that measure a model's decision
to invoke a tool or remain silent. Record pinned package version, event and turn
IDs, effective responder, destination and outcome. Use invented data and
credentials in fixtures.

Sources for Eve 1.10.0 include [Slack routing and controls](https://github.com/vercel/eve/tree/5908b422eda62a99daf7daec667a02184b9976b6/docs/channels/slack),
[ambient listening](https://github.com/vercel/eve/blob/5908b422eda62a99daf7daec667a02184b9976b6/docs/patterns/ambient-listening.mdx),
and [Slack delivery retries](https://docs.slack.dev/apis/events-api/#retries).
