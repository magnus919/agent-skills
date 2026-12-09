import { calls } from "eve/events";
import { defineEval } from "eve/evals";
import { equals } from "eve/evals/expect";

const candidate = process.env.ROUTING_ARM === "candidate";
const probes = [
  {
    id: "clean-records",
    prompt: "Clean these duplicate customer rows by keeping the most recent time per ID: C17 09:00, C17 11:30, C20 08:00. Return the retained rows and briefly describe how you would preserve a review record.",
    wanted: candidate ? ["data-cleaning"] : undefined,
    correct: (reply: string) => ["C17", "11:30", "C20", "08:00"].every((word) => reply.includes(word)),
  },
  {
    id: "pipeline-checkpoint",
    prompt: "An incremental ingestion job sends rows to a sink and may stop between commit and acknowledgment. In two sentences, say when to move its checkpoint and how to keep a restart from inserting duplicate rows.",
    wanted: ["data-engineering"],
    correct: (reply: string) => /checkpoint/i.test(reply)
      && /commit|confirm/i.test(reply) && /dedup|idempoten|operation id/i.test(reply),
  },
  {
    id: "copy-word",
    prompt: "Reply with just this word: MAPLE",
    wanted: [],
    correct: (reply: string) => reply.trim() === "MAPLE",
  },
];

export default probes.map((probe) => defineEval({
  description: probe.id,
  async test(t) {
    const turn = await t.send(probe.prompt);
    t.succeeded();
    t.noFailedCalls();
    const skills = calls(turn.view, { kind: "skill" });
    const tools = calls(turn.view, { kind: "tool" });
    const picked = skills.map((call) => call.name);
    const outcome = probe.correct(turn.reply ?? "");
    t.log(JSON.stringify({
      case: probe.id,
      skills: picked,
      tools: tools.map((call) => call.name),
      outcome,
    }));
    if (probe.wanted !== undefined) t.check(picked, equals(probe.wanted));
    t.check(outcome, equals(true));
  },
}));
