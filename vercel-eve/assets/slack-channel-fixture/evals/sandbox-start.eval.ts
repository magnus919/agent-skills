import { readFileSync, writeFileSync } from "node:fs";
import { defineEval } from "eve/evals";
import { equals } from "eve/evals/expect";

const probes = [
  { input: "fixture-text", opens: 0 },
  { input: "fixture-typed", opens: 0 },
  { input: "fixture-code", opens: 1 },
];

export default probes.map((probe) => defineEval({
  description: probe.input,
  async test(t) {
    const sink = process.env.EVE_FIXTURE_SINK!;
    writeFileSync(sink, "");
    await t.send(probe.input);
    t.succeeded();
    t.noFailedCalls();
    if (probe.input !== "fixture-text") t.calledTool("fixture_probe");
    const starts = readFileSync(sink, "utf8").split("\n").filter((line) =>
      line && JSON.parse(line).type === "sandbox-open"
    );
    t.check(starts.length, equals(probe.opens));
  },
}));
