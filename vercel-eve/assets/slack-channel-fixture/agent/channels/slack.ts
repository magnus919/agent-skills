import { appendFileSync } from "node:fs";
import { defaultSlackAuth, slackChannel } from "eve/channels/slack";

let messageCount = 0;

export default slackChannel({
  credentials: {
    botToken: "xoxb-fixture-only",
    signingSecret: "eve-qualification-fixture",
  },
  async onMessage(ctx, message) {
    if (message.text.includes("fixture-directed") && await ctx.isSubscribed()) {
      return { auth: defaultSlackAuth(message, ctx) };
    }
    return null;
  },
  onAppMention(ctx, message) {
    return { auth: defaultSlackAuth(message, ctx) };
  },
  api: {
    async fetch(input, init) {
      const request = new Request(input, init);
      const operation = new URL(request.url).pathname.split("/").at(-1);
      const raw = await request.text();
      const body = request.headers.get("content-type")?.includes("application/json")
        ? JSON.parse(raw) : Object.fromEntries(new URLSearchParams(raw));
      if (typeof body.blocks === "string") body.blocks = JSON.parse(body.blocks);
      messageCount += 1;
      const ts = `1700000002.${String(messageCount).padStart(6, "0")}`;
      appendFileSync(process.env.EVE_FIXTURE_SINK!, JSON.stringify({
        type: "slack", operation, body, ts,
      }) + "\n");
      if (operation === "chat.postMessage" && JSON.stringify(body).includes("fixture-delivery-failure")) {
        return Response.json({ ok: false, error: "fixture-provider-details" });
      }
      return Response.json({
        ok: true, ts, team_id: "T_FIXTURE", user_id: "U_EVE", bot_id: "B_EVE",
        channel: operation === "conversations.info"
          ? { id: "C_FIXTURE", is_private: false } : "C_FIXTURE",
        message: { ts },
        messages: [],
      });
    },
  },
});
