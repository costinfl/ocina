// The status page says what PLAN.md says, in 8 languages, and only about Ocina.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { NEXT, PHASES, STRINGS } from "../site/steps.js";
import { I18N } from "../site/i18n.js";
const read = (p) => readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
test("the steps are those of PLAN.md, done and open, in its order", () => {
  const plan = read("PLAN.md").split(/^### /m).slice(1, 4).map((part) => [...part.matchAll(/^- \[(.)\]/gm)].map((m) => m[1] === "x"));
  assert.deepEqual(PHASES.map((p) => p.steps.map((s) => !!s.done)), plan);
  assert.deepEqual(PHASES.flatMap((p) => p.steps).filter((s) => s.id === NEXT).map((s) => !!s.done), [false]);      // the next step is not done
  for (const x of PHASES.flatMap((p) => [p, ...p.steps])) assert.ok(x.ro && x.en);
});
test("the strings are in every language, and all are used", () => {
  const holes = (s) => (s.match(/\{\w+\}/g) ?? []).sort(), code = read("site/status.js") + read("site/status.html");
  assert.deepEqual(Object.keys(STRINGS).sort(), Object.keys(I18N).sort());
  for (const s of Object.values(STRINGS)) { assert.deepEqual(Object.keys(s), Object.keys(STRINGS.ro)); for (const k in s) assert.deepEqual(holes(s[k]), holes(STRINGS.ro[k]), k); }
  for (const k of Object.keys(STRINGS.ro)) assert.match(code, new RegExp(`"${k}"`));
});
test("the page is about Ocina only", () => { for (const f of ["steps.js", "status.js", "status.html"]) assert.doesNotMatch(read("site/" + f), /hotar\b|meridian/i); });
