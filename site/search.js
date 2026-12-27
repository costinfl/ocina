// Search by any name in any script. variantKey is IDX Finder's, copied with its test cases (tests/fixtures/variants.json,
// from commit d893a15), so that a spelling found there is found here.
// BEGIN variantKey
const VARIANT_RULES = [["x", "cs"], ["cs", "ci"], ["sz", "s"], ["zs", "j"], ["gy", "g"], ["ny", "n"], ["ly", "l"],
  ["ph", "f"], ["th", "t"], ["ck", "c"], ["k", "c"], ["q", "c"], ["w", "v"], ["y", "i"], ["ioa", "io"]];
export function variantKey(word) {
  for (const [from, to] of VARIANT_RULES) word = word.split(from).join(to);
  return word.replace(/(.)\1+/g, "$1");
}
// END variantKey
export const fold = (s) => String(s).normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
const key = (s) => variantKey(fold(s).replace(/[^\p{L}\p{N}]+/gu, " ").trim()).replace(/ /g, "");

/** The keys of a name: Câmpulung is also Cîmpulung, and both are found without diacritics. */
export function keys(name) {
  const out = new Set([key(name)]);
  if (/[âîÂÎ]/.test(name)) out.add(key(name.replace(/[âî]/g, "i").replace(/[ÂÎ]/g, "I"))).add(key(name.replace(/[âî]/g, "a").replace(/[ÂÎ]/g, "A")));
  return [...out].filter(Boolean);
}

/** Puts today's Romanian name of each place before its older ones: join() keeps the names in the order of the files, 1904 first. */
export function todayFirst(data, today) {
  const byId = new Map(data.entities.map((e) => [e.id, e]));
  for (const { id, level, names } of today.entities) {
    const now = level === "village" && names.find((n) => n.lang === "ro"), e = now && byId.get(data.alias.get(id) ?? id);
    if (e) e.names.sort((a, b) => (b.lang === "ro" && b.name === now.name) - (a.lang === "ro" && a.name === now.name));
  }
}
/** entities → a function (text, limit) → [{ entity, name }], best first: whole name, then beginning, then inside. */
export function searcher(entities, weight = () => 0) {
  const rows = entities.flatMap((entity) => entity.names.flatMap((n) => keys(n.name).map((k) => ({ k, entity, name: n.name }))));
  return (text, limit = 30) => {
    const wanted = keys(text);
    if (!wanted.length || text.trim().length < 2) return [];
    const best = new Map();
    for (const row of rows) {
      let score = 0;
      for (const w of wanted) {
        const at = row.k.indexOf(w);
        const s = at < 0 ? (w === row.k + "l" ? 3 : 0) : row.k.length === w.length ? 4 : row.k === w + "l" ? 3 : at === 0 ? 2 : w.length > 2 ? 1 : 0;
        if (s > score) score = s;
      }
      if (!score) continue;
      const old = best.get(row.entity.id);
      if (!old || score > old.score) best.set(row.entity.id, { entity: row.entity, name: row.name, score });
    }
    return [...best.values()].sort((a, b) => b.score - a.score || weight(b.entity) - weight(a.entity) || a.name.length - b.name.length || a.name.localeCompare(b.name, "ro")).slice(0, limit);
  };
}
