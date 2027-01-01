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
const OTHER_WAY = { brother: "brother", nephew: "uncle", brotherInLaw: "brotherInLaw" };
/** One mention of a holder: its estate, its spelling, and its villages. A village is doubtful, or shared, only if every mention there is. */
function addMention(holder, h, e, places) {
  if (!holder.estates.includes(e)) holder.estates.push(e);
  const doubt = !!h.unsure?.includes("holder"), shared = e.holders.holders.length > 1;
  if (h.kind && (!holder.kind || holder.kindDoubt && !doubt)) { holder.kind = h.kind; holder.kindDoubt = doubt; }       // a mention that is surely of this person decides
  const words = h.type === "church" ? h.name : h.text;      // a person: with the office, which the join rests on
  holder.printed.set(words, (holder.printed.get(words) ?? 0) + 1);
  for (const id of new Set(e.lies.place)) { const p = places.get(id), old = holder.villages.get(p); holder.villages.set(p, { doubt: doubt && (old?.doubt ?? true), shared: shared && (old?.shared ?? true) }); }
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
  const holders = new Map(of("holders").flatMap((f) => f.entities).map((h) => [h.id, { ...h, kin: [], estates: [], villages: new Map(), printed: new Map() }]));
  // On each card: what the other one is to this one.
  for (const c of of("holders").flatMap((f) => f.claims ?? [])) { holders.get(c.of).kin.push({ ...c, who: c.person, as: c.is }); holders.get(c.person).kin.push({ ...c, who: c.of, as: OTHER_WAY[c.is] }); }
  for (const e of estates.values()) {
    e.kind = kindOf(e);
    e.lies.place.forEach((id, i) => {
      const p = places.get(id);
      if (!p.estates.includes(e)) p.estates.push(e);
      if (!p.printed.includes(e.lies.asPrinted[i])) p.printed.push(e.lies.asPrinted[i]);
    });
  }
  // Who held it over time, by other sources. `differs`: a holder of this time whom the census of 1831 does not name; one we cannot compare is not said to differ.
  for (const c of of("owners").flatMap((f) => f.claims)) {
    const e = estates.get(c.estate), named = (e.holders?.holders ?? []).map((h) => h.holder);
    (e.owners ??= []).push({ ...c, differs: !!c.holder && c.from < "1831" && (!c.to || c.to > "1831") && named.length > 0 && named.every((id) => id && id !== c.holder) });
  }
  for (const e of estates.values()) for (const h of e.holders?.holders ?? []) if (h.holder) addMention(holders.get(h.holder), h, e, places);
  const villages = [...places.values()].filter((p) => p.level === "village");
  for (const p of villages) p.kind = kindOfPlace(p.estates);
  const districts = [...places.values()].filter((p) => p.level === "district");
  for (const d of districts) d.villages = villages.filter((p) => p.estates.some((e) => e.district === d.id));
  return { sources, estates, holders, places, villages, districts, water: of("water").flatMap((f) => f.lines), today: of("today").flatMap((f) => f.lines), labels: of("today").flatMap((f) => f.labels ?? []) };
}
