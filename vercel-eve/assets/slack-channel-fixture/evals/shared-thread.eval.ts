import { createHmac } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { setTimeout } from "node:timers/promises";
import { defineEval } from "eve/evals";
import { equals } from "eve/evals/expect";

const channel = "C_FIXTURE";
const thread = "1700000000.000001";

function envelope(id: number, text: string, type: "app_mention" | "message", user: string) {
  const ts = id === 1 ? thread : `1700000001.${String(id).padStart(6, "0")}`;
  return {
    type: "event_callback",
    team_id: "T_FIXTURE",
    event_id: `EvFixture${id}`,
    authorizations: [{ is_bot: true, team_id: "T_FIXTURE", user_id: "U_EVE" }],
    event: {
      type, text, user, ts, channel, channel_type: "channel", event_ts: ts,
      ...(id === 1 ? {} : { thread_ts: thread }),
    },
  };
}

function captured() {
  return readFileSync(process.env.EVE_FIXTURE_SINK!, "utf8").trim().split("\n")
    .filter(Boolean).map((line) => JSON.parse(line));
}

async function waitForReplies(expected: number) {
  const deadline = Date.now() + 10_000;
  while (Date.now() < deadline) {
    if (captured().filter((row) => row.operation === "chat.postMessage").length >= expected) {
      return;
    }
    await setTimeout(50);
  }
  throw new Error(`Timed out waiting for ${expected} recorded Slack replies`);
}

async function waitForCapture(predicate: (row: any) => boolean) {
  const deadline = Date.now() + 10_000;
  while (Date.now() < deadline) {
    const match = captured().find(predicate);
    if (match) return match;
    await setTimeout(50);
  }
  throw new Error("Timed out waiting for a fixture capture");
}

function approvalButton(value: unknown): Record<string, unknown> | undefined {
  if (value === null || typeof value !== "object") return;
  const object = value as Record<string, unknown>;
  if (object.type === "button"
    && typeof object.action_id === "string"
    && object.action_id.startsWith("eve_input:")
    && (object.style === "primary" || /approve|allow/i.test(JSON.stringify(object.text)))) return object;
  return Object.values(object).map(approvalButton).find((button) => button !== undefined);
}

export default defineEval({
  description: "Signed Slack mention, duplicate delivery, followed reply and silent chatter",
  async test(t) {
    writeFileSync(process.env.EVE_FIXTURE_SINK!, "");
    async function send(body: string, retry = false, contentType = "application/json") {
      const timestamp = String(Math.floor(Date.now() / 1000));
      const signature = createHmac("sha256", "eve-qualification-fixture")
        .update(`v0:${timestamp}:${body}`).digest("hex");
      const result = await t.target.fetch("/eve/v1/slack", {
        method: "POST",
        headers: {
          "content-type": contentType,
          "x-slack-request-timestamp": timestamp,
          "x-slack-signature": "v0=" + signature,
          ...(retry ? { "x-slack-retry-num": "1" } : {}),
        },
        body,
      });
      t.check(result.status, equals(200));
    }

    const mention = envelope(1, "<@U_EVE> fixture-first", "app_mention", "U_ALICE");
    await send(JSON.stringify(mention));
    await waitForReplies(1);
    await send(JSON.stringify(mention), true);
    await send(JSON.stringify(envelope(2, "fixture-chatter", "message", "U_BOB")));
    await send(JSON.stringify(envelope(3, "fixture-directed", "message", "U_BOB")));
    await waitForReplies(2);

    const rows = captured();
    const replies = rows.filter((row) => row.operation === "chat.postMessage");
    const modelCalls = rows.filter((row) => row.type === "model");
    t.check(modelCalls.length, equals(2));
    t.check(replies.length, equals(2));
    t.check(replies.every((row) => row.body.channel === channel && row.body.thread_ts === thread), equals(true));
    t.check(JSON.stringify(replies).includes("fixture-chatter"), equals(false));
    t.check(JSON.stringify(replies[0]).includes("fixture-first"), equals(true));
    t.check(JSON.stringify(replies[1]).includes("fixture-directed"), equals(true));

    await send(JSON.stringify(envelope(4, "<@U_EVE> fixture-delivery-failure", "app_mention", "U_ALICE")));
    const failure = await waitForCapture((row) => row.operation === "chat.postMessage"
      && JSON.stringify(row.body).includes("couldn't deliver my answer"));
    t.check(failure.body.channel, equals(channel));
    t.check(JSON.stringify(failure.body).includes("fixture-provider-details"), equals(false));

    await send(JSON.stringify(envelope(5, "<@U_EVE> fixture-approval", "app_mention", "U_ALICE")));
    const card = await waitForCapture((row) => row.operation === "chat.postMessage"
      && approvalButton(row.body.blocks) !== undefined);
    t.check(card.body.channel, equals(channel));
    t.check(card.body.thread_ts, equals(thread));
    t.check(JSON.stringify(card.body.blocks).includes("approved-marker"), equals(true));
    const button = approvalButton(card.body.blocks)!;
    async function approve(user: string) {
      const body = new URLSearchParams({ payload: JSON.stringify({
        type: "block_actions",
        team: { id: "T_FIXTURE" },
        user: { id: user, team_id: "T_FIXTURE" },
        channel: { id: channel },
        message: { ts: card.ts, thread_ts: thread, blocks: card.body.blocks },
        actions: [button],
      }) }).toString();
      await send(body, false, "application/x-www-form-urlencoded");
    }
    await approve("U_BOB");
    const refusal = await waitForCapture((row) => row.operation === "chat.postEphemeral"
      && row.body?.user === "U_BOB");
    t.check(JSON.stringify(refusal.body).includes("Only the person who requested"), equals(true));
    t.check(captured().filter((row) => row.type === "effect").length, equals(0));
    await approve("U_ALICE");
    const effect = await waitForCapture((row) => row.type === "effect");
    t.check(effect.value, equals("approved-marker"));
    await waitForCapture((row) => row.operation === "chat.update"
      && row.body?.ts === card.ts && JSON.stringify(row.body.blocks).includes("by <@U_ALICE>"));
    await waitForCapture((row) => row.operation === "chat.postMessage"
      && JSON.stringify(row.body).includes("fixture-effect-complete"));
    t.check(captured().filter((row) => row.type === "effect").length, equals(1));
  },
});
