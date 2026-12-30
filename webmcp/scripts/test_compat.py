"""Run the actual ES module against isolated API doubles, without a browser."""
from pathlib import Path
import shutil
import subprocess
import unittest


class CompatibilityTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node required for adapter tests")
    def test_generations(self):
        subprocess.run(["node", "--input-type=module"], cwd=Path(__file__).resolve().parents[1],
                       check=True, timeout=15, text=True, input=r"""
import assert from "node:assert/strict";
import {publishRead, invokeRead} from "./templates/compat.mjs";
const action = {name:"echo", description:"Return n", inputSchema:{type:"object"},
                outputSchema:{type:"object"}, read: input => input};
assert.equal((await publishRead({}, action)).family, "ui");
for (const family of ["draft", "document", "navigator", "named"]) {
  let calls = 0, removed = 0, tool, options;
  const api = {registerTool(t, o) {
    calls++; tool=t; options=o;
    if (family === "document") return Promise.resolve();
  }};
  if (family === "named") api.unregisterTool = n => {assert.equal(n,"echo"); removed++;};
  const win = family === "draft" ? {toolManager:api} :
    family === "document" ? {document:{modelContext:api}} : {navigator:{modelContext:api}};
  const binding = await publishRead(win,action);
  assert.equal(binding.family, family === "named" ? "navigator" : family);
  assert.equal(calls,1);
  if (family === "draft") {
    assert.equal(tool.naturalLanguageProperties.outputSchema,action.outputSchema);
    assert.deepEqual(await invokeRead(binding,tool,{n:1}),{n:1});
  } else {
    assert.equal(tool.description,action.description);
    assert.deepEqual(await tool.execute({n:1}),{n:1});
    assert.throws(()=>invokeRead(binding,tool,{}),/No page caller/);
  }
  binding.dispose(); binding.dispose();
  if (family === "named") assert.equal(removed,1);
  else assert.ok((options ?? tool).signal.aborted);
  await assert.rejects(tool.execute({}),{name:"AbortError"});
}
let legacyTool, tries=0;
const legacy = {registerTool(t){legacyTool=t},unregisterTool(){
  if (++tries === 1) throw Error("cleanup failed");
}};
const slow = await publishRead({navigator:{modelContext:legacy}}, {...action,
  read: (_,signal) => new Promise((resolve,reject) =>
    signal.addEventListener("abort",()=>{slow.dispose();reject(signal.reason)},{once:true}))});
const controller = new AbortController();
const pending = legacyTool.execute({}, {signal:controller.signal});
assert.throws(()=>slow.dispose(),/cleanup failed/);
await assert.rejects(pending,{name:"AbortError"});
slow.dispose(); slow.dispose();
assert.equal(tries,2);
let partial;
await assert.rejects(publishRead({document:{modelContext:{async registerTool(t){
  partial=t; throw Error("partial");
}}}},action), /partial/);
await assert.rejects(partial.execute({}),{name:"AbortError"});
const safe=await publishRead({document:{modelContext:{registerTool(){}}},
  get toolManager(){throw Error("unused")}},action);
safe.dispose();
let count=0;
const fail = {registerTool(){throw Error("denied")}};
const ok = {registerTool(){count++}};
const mixed = {document:{modelContext:ok}, toolManager:fail, navigator:{modelContext:fail}};
const b = await publishRead(mixed,action);
assert.equal(b.family,"document"); assert.equal(count,1);
await assert.rejects(publishRead(mixed,action,{preferDraft:true}),/denied/);
assert.equal(count,1);
assert.equal((await publishRead({document:{modelContext:{}},navigator:{modelContext:ok}},action)).family,"navigator");
let attempts=0;
ok.executeTool = (_,input) => {attempts++; return input};
assert.equal(invokeRead(b,{},{},"json"),"{}");
assert.deepEqual(invokeRead(b,{},{},"object"),{});
assert.throws(()=>invokeRead(b,{},{}),/Unknown/);
ok.executeTool = async () => {attempts++; throw TypeError("after dispatch")};
await assert.rejects(invokeRead(b,{},{},"object"),/after dispatch/);
assert.equal(attempts,3);
""")


if __name__ == "__main__":
    unittest.main()
