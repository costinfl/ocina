// The files of the site → estates and places that the page can show. No imports and no DOM: tests/model.test.mjs runs it in Node.

/** The kinds of holder, in the order of the legend. */
export const KINDS = ["church", "boyar", "free", "state", "mixed", "unclear"];
const parts = (k) => k.of ?? (k.kind === "unclear" ? [] : [k.kind]);

/** What the page says about the kind: our reading of the holder's words, or, if they tell nothing, what the census prints. */
export function kindOf({ read, printed }) {
  if (read && read.kind !== "unclear") return { ...read, by: "words", disagree: !!printed && !parts(read).some((k) => parts(printed).includes(k)) };
  if (printed) return { ...printed, by: "census", disagree: false };
  return { kind: "unclear", rule: read?.rule, by: "none", disagree: false };
}
/** The colour of a village: mixed only if two kinds are named; an unclear estate beside a clear one changes nothing. */
export function kindOfPlace(estates) {
  const kinds = new Set(estates.map((e) => e.kind.kind)); kinds.delete("unclear");
  return kinds.size > 1 ? "mixed" : [...kinds][0] ?? "unclear";
}
/** files: the parsed JSON of index.files, each with its `what`. */
export function model(files) {
  const of = (what) => files.filter((f) => f.what === what), sources = {}, estates = new Map(), places = new Map();
  for (const f of files) Object.assign(sources, f.sources);
  for (const f of of("places")) for (const e of f.entities) places.set(e.id, { ...e, estates: [], printed: [] });
  for (const f of of("estates")) {
    for (const e of f.entities) estates.set(e.id, { ...e });
    for (const c of f.claims) {
      const e = estates.get(c.estate);
      if (c.claim === "kind") e[c.src.includes("ocina-rules") ? "read" : "printed"] = c; else e[c.claim] = c;
    }
  }
  const holders = new Map(of("holders").flatMap((f) => f.entities).map((h) => [h.id, { ...h, estates: [] }]));
  for (const e of estates.values()) {
    for (const h of e.holders?.holders ?? []) if (h.holder && !holders.get(h.holder).estates.includes(e)) holders.get(h.holder).estates.push(e);
    e.kind = kindOf(e);
    e.lies.place.forEach((id, i) => {
      const p = places.get(id);
      if (!p.estates.includes(e)) p.estates.push(e);
      if (!p.printed.includes(e.lies.asPrinted[i])) p.printed.push(e.lies.asPrinted[i]);
    });
  }
  const villages = [...places.values()].filter((p) => p.level === "village");
  for (const p of villages) p.kind = kindOfPlace(p.estates);
  const districts = [...places.values()].filter((p) => p.level === "district");
  for (const d of districts) d.villages = villages.filter((p) => p.estates.some((e) => e.district === d.id));
  return { sources, estates, holders, places, villages, districts, water: of("water").flatMap((f) => f.lines), today: of("today").flatMap((f) => f.lines), labels: of("today").flatMap((f) => f.labels ?? []) };
}
