import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { KINDS, kindOf, kindOfPlace, model } from "../site/model.js";

const read = (p) => JSON.parse(readFileSync(new URL(`../site/data/${p}`, import.meta.url), "utf8"));
const data = model(read("index.json").files.map((f) => ({ ...read(f.path), what: f.what })));

test("Sălciile: the holder as printed, and our reading with its words", () => {
  const p = data.places.get("siruta:135155"), [e] = p.estates;
  assert.equal(e.held.asPrinted, "Luminăția sa beizadea Costache Caragea");
  assert.deepEqual([p.kind, e.kind.by, e.kind.words], ["boyar", "words", ["Luminăția sa", "beizadea"]]);
  assert.equal(e.counted.families, 200);
});
test("Sălciile over time: in order, joined to the census where they meet, and the difference said once", () => {
  const { owners } = data.places.get("siruta:135155").estates[0];
  assert.equal(owners.length, 11); assert.equal(owners[0].from, null); assert.deepEqual(owners[0].unsure, ["from", "to"]);
  assert.equal(owners[3].holder, "o:pers-costache-caragea-beizadea");
  assert.deepEqual(owners.filter((c) => c.differs).map((c) => c.asPrinted), ["Elena Bărcănescu"]);
  assert.equal([...data.estates.values()].filter((e) => e.owners).length, 574);
  assert.deepEqual(owners.filter((c) => c.between).map((c) => [c.asPrinted, c.from, c.to]), [["Scarlat Bărcănescu", "1864", "1897"]]);
});
test("a later owner can be a holder of the census, a church too; of three printed together, one can be joined", () => {
  const at = (id) => data.estates.get(id).owners.map((c) => [c.asPrinted, c.holder, !!c.unsure?.includes("holder")]);
  assert.deepEqual(at("o:1831-plasa-prahova-prahova-15"), [["Mitropolia din București", "o:inst-mitropolia", false], ["Domnica Băicoianu", undefined, false], ["Prințul Barbu Știrbei", "o:pers-barbu-stirbei-vornic", true]]);
  for (const e of data.estates.values()) for (const c of e.owners ?? []) assert.ok(!c.holder || data.holders.has(c.holder), c.holder);
});
test("one row with two villages is one estate at both; the one without a point has none", () => {
  const a = data.places.get("siruta:100772"), b = data.places.get("h:sat-colacu-plasa-jilava-ialomita");
  assert.equal(a.estates[0], b.estates[0]); assert.equal(b.coord, undefined); assert.deepEqual(b.printed, ["Colacu"]);
});
test("one name in two rows stays two holders", () => {
  const held = [...data.estates.values()].filter((e) => e.held?.asPrinted === "biv vel ban Barbu Văcărescu");
  assert.ok(held.length > 1); assert.ok(held.every((e) => !("holder" in e.held)));
});
test("a row with several holders has them split, each with its own kind", () => {
  const e = [...data.estates.values()].find((e) => e.held?.asPrinted === "stolnicul Grigorie Drugănescul și moșie megieșească stăpânită de-a valma de un moș");
  assert.deepEqual(e.holders.holders.map((h) => h.kind), ["boyar", "free"]);
});
test("one monastery under its spellings has all its estates; an unnamed Sf. Gheorghe is joined to nothing", () => {
  const spelled = (id) => new Set(data.holders.get(id).estates.flatMap((e) => e.holders.holders.filter((h) => h.holder === id).map((h) => h.name)));
  assert.ok(["m-rea Tizmana", "m-rea Tismana"].every((n) => spelled("o:inst-tismana").has(n)));
  assert.ok(data.holders.get("o:inst-tismana").estates.length > 40);
  for (const h of data.holders.values()) assert.ok(h.estates.length && h.villages.size, h.id);
  assert.ok([...data.holders.get("o:inst-margineni").villages.values()].some((v) => v.doubt) && [...data.holders.get("o:inst-tismana").villages.values()].every((v) => !v.doubt));
  for (const e of data.estates.values()) for (const h of e.holders?.holders ?? []) if (h.name === "m-rea Sf. Gheorghe" || !["church", "person", "house"].includes(h.type)) assert.equal(h.holder, undefined);
});
test("Grigore Ghica, the former prince, is one holder as vodă and as cneaz", () => {
  const h = data.holders.get("o:pers-grigore-ghica-domn"), said = [...h.printed.keys()].join("; ");
  assert.ok(/vodă/.test(said) && /cneaz/.test(said)); assert.equal(h.estates.length, 26);
  assert.ok([...h.villages.values()].every((v) => !v.doubt)); assert.ok([...data.holders.get("o:pers-gheorghe-boldescu-paharnic").villages.values()].every((v) => v.doubt));
});
test("a holder has the kind of its rows; a holder without an office is unclear", () => {
  const kind = (id) => data.holders.get(id).kind;
  assert.equal(kind("o:inst-tismana"), "church"); assert.equal(kind("o:pers-alecu-ghica-vornic"), "boyar"); assert.equal(kind("o:pers-profirita-ghica"), undefined);
  for (const h of data.holders.values()) if (!["o:pers-profirita-ghica", "o:pers-elenca-caragea", "o:pers-ralita-barcaneasca", "o:pers-costache-lipanescu", "o:pers-zmaranda-silivestru-dohtoroaia", "o:pers-tache-merisescu", "o:pers-zmaranda-perieteanu"].includes(h.id)) assert.equal(h.kind, h.type === "church" ? "church" : "boyar", h.id);
});
test("a relation is on both cards, from each side", () => {
  const as = (id, who) => data.holders.get(id).kin.find((k) => k.who === who)?.as, prince = "o:pers-grigore-ghica-domn", tache = "o:pers-tache-ghica-hatman";
  assert.equal(as(prince, tache), "nephew"); assert.equal(as(tache, prince), "uncle"); assert.equal(data.holders.get("o:pers-aleco-ghica-caminar").kin.length, 0);
});
test("every village is in the list of a plasă", () => assert.equal(new Set(data.districts.flatMap((d) => d.villages)).size, data.villages.length));
test("the colour: our reading, else the printed kind, else unclear; a disagreement is said", () => {
  const free = { kind: "free" }, boyar = { kind: "boyar" }, both = { kind: "mixed", of: ["boyar", "free"] }, none = { kind: "unclear" };
  const got = (read, printed) => { const k = kindOf({ read, printed }); return [k.kind, k.by, k.disagree]; };
  assert.deepEqual(got(boyar, undefined), ["boyar", "words", false]);
  assert.deepEqual(got(boyar, free), ["boyar", "words", true]);
  assert.deepEqual(got(both, free), ["mixed", "words", false]);
  assert.deepEqual(got(none, free), ["free", "census", false]);
  assert.deepEqual(got(undefined, undefined), ["unclear", "none", false]);
  const place = (...kinds) => kindOfPlace(kinds.map((kind) => ({ kind: { kind } })));
  assert.deepEqual([place("boyar", "unclear"), place("boyar", "free"), place("unclear"), place("mixed")], ["boyar", "mixed", "unclear", "mixed"]);
  for (const v of data.villages) assert.ok(KINDS.includes(v.kind));
});
