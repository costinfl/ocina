// Every interface language has the Romanian keys and placeholders; the pages know the same languages.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { I18N } from "../site/i18n.js";
const read = (p) => readFileSync(new URL(`../site/${p}`, import.meta.url), "utf8");
const codes = [...read("lang.js").matchAll(/\{ code: "([a-z]+)"/g)].map((m) => m[1]);
const holes = (s) => [...s.matchAll(/\{(\w+)\}/g)].map((m) => m[1]).sort();
test("eight languages, the same in every file", () => {
  assert.equal(codes.length, 8);
  assert.deepEqual(Object.keys(I18N).sort(), [...codes].sort());
  for (const c of codes) assert.match(read("theme.js"), new RegExp(`\\n\\s+${c}: \\{ system:`));
});
for (const c of codes) test(`strings: ${c}`, () => {
  assert.deepEqual(Object.keys(I18N[c]), Object.keys(I18N.ro));
  for (const [k, s] of Object.entries(I18N[c])) { assert.ok(s.trim(), k); assert.deepEqual(holes(s), holes(I18N.ro[k]), k); }
});
test("every string is used, and every string used exists", () => {
  const code = read("app.js") + read("model.js") + read("index.html");
  for (const k of Object.keys(I18N.ro)) assert.ok(new RegExp(`\\b${k}\\b`).test(code), `${k} is not used`);
  for (const m of code.matchAll(/\bt\("(\w+)"/g)) assert.ok(m[1] in I18N.ro, m[1]);
  for (const m of code.matchAll(/data-i18n(?:-\w+)?="(\w+)"/g)) assert.ok(m[1] in I18N.ro, m[1]);
});
