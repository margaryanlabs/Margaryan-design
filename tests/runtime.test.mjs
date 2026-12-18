import test from "node:test";
import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
const source=await readFile(new URL("../engines/living-ui/task-state.js",import.meta.url),"utf8");
const {createTaskState}=await import("data:text/javascript;base64,"+Buffer.from(source).toString("base64"));
test("success, empty and error",async()=>{
 const states=[];const c=createTaskState(s=>states.push(s.status));
 await c.run(async()=>[1]);await c.run(async()=>[]);await c.run(async()=>{throw Error("fixture")});
 assert.deepEqual(states,["loading","success","loading","empty","loading","error"]);
});
test("stale request cannot overwrite new result",async()=>{
 const states=[];const c=createTaskState(s=>states.push(s));let finish;
 const old=c.run(()=>new Promise(r=>finish=r));
 await c.run(async()=>["new"]);finish(["old"]);await old;
 assert.deepEqual(states.at(-1).data,["new"]);
});
test("cancel and dispose suppress stale completion",async()=>{
 const states=[];const c=createTaskState(s=>states.push(s.status));let finish;
 const old=c.run(()=>new Promise(r=>finish=r));c.cancel();finish(1);await old;
 assert.deepEqual(states,["loading","idle"]);c.dispose();
 await assert.rejects(c.run(async()=>1));
});
