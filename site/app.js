import { KINDS, model } from "./model.js";
import { searcher } from "./search.js";
import { I18N } from "./i18n.js";

const $ = (id) => document.getElementById(id);
const L = window.L, SiteLang = window.SiteLang;
const el = (tag, props = {}, ...children) => { const e = Object.assign(document.createElement(tag), props); e.append(...children.filter((c) => c != null)); return e; };
const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();

let lang = SiteLang.pick(), data, index, find, chosen = null;
const shown = new Set(KINDS);                              // the kinds that are not switched off in the legend
const t = (key, values = {}) => I18N[lang][key].replace(/\{(\w+)\}/g, (_, k) => values[k]);
const nameOf = (e) => e.names[0].name;
const ARTICLED = { plasă: "plasa", plai: "plaiul", județ: "județul" };
const unitName = (e) => `${ARTICLED[e.type] ?? e.type} ${nameOf(e)}`;
const holderOf = () => data.holders.get(chosen);           // the holder that is chosen, if it is not a place
const visible = (p) => shown.has(p.kind) || !!holderOf()?.villages.has(p);
const number = (n) => n.toLocaleString(SiteLang.locale(lang));

// ---- the map

const map = L.map("map", { preferCanvas: true, zoomControl: false, minZoom: 6, maxZoom: 15, zoomSnap: 0.5 }).setView([44.6, 25.6], 7.5);
L.control.zoom({ position: "topright" }).addTo(map);
map.attributionControl.setPrefix(false);
for (const [name, z] of [["water", 300], ["points", 450], ["names", 640]]) map.createPane(name).style.zIndex = z;
const canvas = Object.fromEntries(["water", "points"].map((pane) => [pane, L.canvas({ pane })]));
const lines = L.layerGroup().addTo(map), names = L.layerGroup().addTo(map), dots = new Map(), ring = L.circleMarker([0, 0], { renderer: canvas.points, interactive: false, fill: false, weight: 2.5 });
const osm = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 19, attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' });

function drawLines() {
  lines.clearLayers();
  for (const w of data.water) L.polyline(w.line, { renderer: canvas.water, interactive: false, color: css("--water"), weight: w.kind === "river" ? 1 : 1.6 }).addTo(lines);
  for (const [kind, more] of [["border", {}], ["coast", { weight: 1.2 }], ["disputed", { dashArray: "2 5" }]])
    L.polyline(data.today.filter((l) => l.kind === kind).map((l) => l.line), { renderer: canvas.water, interactive: false, color: css("--today"), weight: 2.4, ...more }).addTo(lines);
  const own = lang === "rom" ? "rmy" : lang;
  for (const s of data.labels) L.tooltip({ permanent: true, direction: "center", className: "state", interactive: false }).setLatLng(s.at).setContent(el("span", {}, (s.names.find((n) => n.lang === own) ?? s.names[0]).name)).addTo(lines);
}
/** If a holder is chosen, its villages have a ring, dashed where the join is doubtful, and the others are pale.
 *  Unclear is a hollow ring and mixed is in ink, so that neither rests on a colour alone; the rare land of the state is larger. */
function drawPoints() {
  const zoom = map.getZoom(), r = Math.max(3, Math.min(8, 3 + (zoom - 7.5) * 1.1)), edge = css("--map"), pick = css("--pick"), its = holderOf()?.villages;
  for (const [p, dot] of dots) {
    const on = visible(p), mine = its?.get(p), pale = its && !mine, hollow = p.kind === "unclear", colour = css(`--${p.kind}`);
    if (!on) { dot.remove(); continue; }
    dot.setStyle({ radius: p.kind === "state" ? r + 1.5 : hollow ? r - 0.6 : r, weight: hollow ? 1.5 : 1, color: hollow ? colour : edge, fillColor: hollow ? edge : colour, opacity: pale ? 0.25 : 1, fillOpacity: pale ? 0.15 : hollow ? 0.6 : 0.95, dashArray: null, ...(mine ? { radius: r + 1.5, color: pick, weight: 2, dashArray: mine.doubt ? "3 3" : null } : {}) });
    dot.addTo(map);
    if (mine) dot.bringToFront();
  }
  const p = data.places.get(chosen);
  if (p?.coord && p.level === "village") ring.setLatLng(p.coord).setStyle({ color: css("--pick"), radius: r + 4 }).addTo(map).bringToFront(); else ring.remove();
}
/** Names beside the villages, when there are few enough on the screen to be read. */
function drawNames() {
  names.clearLayers();
  const here = [...dots.keys()].filter((p) => (holderOf() ? holderOf().villages.has(p) : shown.has(p.kind)) && map.getBounds().contains(p.coord)), taken = [];
  if (here.length > 60) return;
  for (const p of here) {
    const at = map.latLngToContainerPoint(p.coord), box = [at.x, at.y - 8, at.x + 14 + nameOf(p).length * 7, at.y + 8];
    if (taken.some((b) => box[0] < b[2] && b[0] < box[2] && box[1] < b[3] && b[1] < box[3])) continue;
    taken.push(box); L.tooltip({ pane: "names", permanent: true, direction: "right", offset: [6, 0], className: "city", interactive: false }).setLatLng(p.coord).setContent(el("span", { lang: "ro" }, nameOf(p))).addTo(names);
  }
}
/** The villages under the pointer, the closest first. */
function placesAt(point) {
  const near = [];
  for (const p of dots.keys()) if (visible(p)) { const d = map.latLngToContainerPoint(p.coord).distanceTo(point); if (d < 11) near.push([d, p]); }
  return near.sort((a, b) => a[0] - b[0]).map(([, p]) => p);
}

// ---- the card

const mark = (kind) => el("i", { className: `mark ${kind}` });
const go = (e, text) => el("button", { type: "button", className: "unit", lang: "ro", onclick: () => choose(e.id) }, text ?? (e.level === "village" ? nameOf(e) : unitName(e)));
const quote = (text) => el("q", { className: "printed", lang: "ro", dir: "ltr" }, text);
const note = (...text) => el("span", { className: "note" }, ...text);
const doubt = (key) => el("span", { className: "doubt" }, "⚠ ", t(key));
const listed = (texts) => new Intl.ListFormat(SiteLang.locale(lang), { type: "conjunction" }).format(texts);
const line = (key, ...body) => el("div", {}, el("dt", {}, t(key)), el("dd", {}, ...body));

function kindPart(e) {
  const k = e.kind, out = [el("span", { className: "kind" }, mark(k.kind), t(k.kind)), k.of ? `: ${listed(k.of.map((x) => t(x)))}` : null];
  if (k.by === "words") out.push(note(t("readFrom"), " ", ...k.words.flatMap((w, i) => [i ? ", " : "", quote(w)])));
  if (k.by === "census") out.push(note(t("onlyCensus")));
  if (k.by === "none" && e.held) out.push(note(t(k.rule ? "institution" : "noWords")));
  if (k.partly) out.push(note(t("partly")));
  if (e.printed) out.push(note(t("censusSays"), " ", quote(e.printed.asPrinted)));
  if (k.disagree) out.push(doubt("disagree"));
  if (e.read?.check && k.by === "words") out.push(note(t("kindDoubt")));
  return out;
}
const goHolder = (id, text) => el("button", { type: "button", className: "unit", lang: "ro", dir: "ltr", onclick: () => choose(id) }, text);
const doubtWords = (holder) => t(holder.type === "church" ? "joinDoubt" : "joinDoubtPerson");
const joinDoubt = (h) => h.unsure?.includes("holder") ? note("⚠ ", doubtWords(data.holders.get(h.holder))) : null;
/** The cell split into holders, where there are several. */
function splitPart(e) {
  const list = e.holders?.holders ?? [];
  if (list.length < 2) return null;
  return line("each", el("ul", { className: "each" }, ...list.map((h) => el("li", {}, mark(h.kind ?? "unclear"), h.holder ? goHolder(h.holder, h.text) : el("span", { lang: "ro", dir: "ltr" }, h.text), joinDoubt(h), h.unsure?.some((u) => u !== "holder") ? note("⚠ ", t("unsureSplit")) : null))), note(t("splitByUs")));
}
const HOW = { marriage: () => t("byMarriage"), inheritance: () => t("inherited"), purchase: () => t("bought"), agreement: () => t("byAgreement") };
/** Who held it over time, by other sources than the census; each with its years, a question mark where the source has one. */
function ownersPart(e) {
  if (!e.owners) return null;
  const year = (c, k) => c[k] ? c[k] + (c.unsure?.includes(k) ? " (?)" : "") : c.unsure?.includes(k) ? "?" : "";
  const years = (c) => c.between ? el("span", { className: "years" }, t("between", { from: c.from, to: c.to })) : el("span", { className: "years", dir: "ltr" }, c.from && c.from === c.to ? c.from : `${year(c, "from")} – ${year(c, "to")}`.trim());
  return line("ownersOver", el("ol", { className: "each owners" }, ...e.owners.map((c) => el("li", {},
    years(c), c.holder ? goHolder(c.holder, c.asPrinted) : el("span", { lang: "ro", dir: "ltr" }, c.asPrinted),
    note(...[c.part ? el("span", { lang: "ro" }, c.part) : null, c.how ? HOW[c.how]() : null, t("bookPage", { n: c.page })].filter(Boolean).flatMap((x, i) => [i ? " · " : "", x])),
    c.note ? el("span", { className: "note", lang: "en", dir: "ltr" }, c.note) : null, joinDoubt(c), c.unsure?.includes("estate") ? doubt("unsureEstate") : null, c.differs ? doubt("notAsCensus") : null))),
    note(e.owners.some((c) => c.unsure?.some((u) => u === "from" || u === "to")) ? t("questionMarks") + " " : "", ...[...new Set(e.owners.flatMap((c) => c.src))].flatMap((s, i) => [i ? "; " : "", el("span", { lang: "ro" }, data.sources[s].title)])));
}
function estatePart(e, place) {
  const { held, counted } = e, [one, more] = e.holders?.holders ?? [], others = [...new Set(e.lies.place)].filter((id) => id !== place.id).map((id) => data.places.get(id));
  const name = e.names[0], missing = (what) => el("span", { className: "muted" }, t(what));
  return el("section", { className: "estate" },
    el("h3", {}, name ? el("span", { lang: "ro" }, `${t("estate")} ${name.name}`) : t("landAt", { name: e.lies.asPrinted[e.lies.place.indexOf(place.id)] })),
    name?.check || e.check ? doubt("checkEstate") : null,
    el("dl", {},
      line("holder", ...(held ? [quote(held.asPrinted), held.tenure ? note(t("undivided")) : null, held.check ? doubt("checkOwner") : null,
        ...(one?.holder && !more ? [el("div", {}, goHolder(one.holder, nameOf(data.holders.get(one.holder)))), joinDoubt(one)] : [])] : [missing("noOwner")])),
      splitPart(e),
      line("kind", ...kindPart(e)),
      line("families", counted?.families != null ? number(counted.families) : missing("notInBook"), others.length ? note(t("wholeRow")) : null),
      line("labourers", counted?.labourers != null ? number(counted.labourers) : missing("notInBook")),
      others.length ? line("together", ...others.flatMap((p, i) => [i ? ", " : "", go(p)])) : null,
      e.lies.check ? line("place", doubt("checkPlace")) : null,
      line("source", ...e.lies.src.map((s) => el("a", { href: data.sources[s].url, rel: "noopener", lang: "ro" }, data.sources[s].title)), note(t("scan", { n: e.scan }))),
      ownersPart(e),
    ));
}
function placeCard(p) {
  const units = [...new Set(p.estates.map((e) => e.district))].map((id) => data.places.get(id));
  return [
    el("p", { className: "where" }, ...units.flatMap((u, i) => [i ? "; " : "", go(u), " · ", el("span", { lang: "ro" }, unitName(data.places.get(u.in)))])),
    el("p", { className: "muted" }, t("in1831"), " ", el("span", { lang: "ro" }, p.printed.join(", "))),
    p.coord ? null : el("p", { className: "near" }, t("noPoint")),
    p.estates.length > 1 ? el("p", { className: "muted" }, t("severalRows", { n: p.estates.length })) : null,
    ...p.estates.map((e) => estatePart(e, p)),
    el("p", {}, el("a", { href: `https://www.costinfl.dev/hotar/#place=${p.id}&date=1831-07-01&lang=${lang}`, rel: "noopener" }, t("inHotar"))),
  ];
}
const villageList = (all) => el("ul", { className: "villages" }, ...all.map((p) => el("li", {}, mark(p.kind), go(p, p.printed[0]), nameOf(p) === p.printed[0] ? null : el("span", { className: "muted" }, ` ${nameOf(p)}`))));
function districtCard(d) {
  const on = d.villages.filter((p) => p.coord), off = d.villages.filter((p) => !p.coord);
  return [
    el("p", { className: "where", lang: "ro" }, unitName(data.places.get(d.in))),
    el("h3", {}, `${t("onMap")} (${number(on.length)})`), villageList(on),
    ...(off.length ? [el("h3", {}, `${t("offMap")} (${number(off.length)})`), note(t("noPoint")), villageList(off)] : []),
  ];
}
const kindOfHolder = (h) => h.kind ?? "unclear";        // what the words of its rows say
const KIN = { brother: () => t("brother"), uncle: () => t("uncle"), nephew: () => t("nephew"), brotherInLaw: () => t("brotherInLaw") };
/** A holder: its spellings, and its villages under their counties, the doubtful ones apart. */
function holderCard(h) {
  const list = (doubt) => {
    const here = [...h.villages].filter(([, v]) => v.doubt === doubt), of = Map.groupBy(here, ([p]) => data.places.get(p.estates.find((e) => h.estates.includes(e)).district).in), byName = (a, b) => a.localeCompare(b, "ro");
    return [...of].map(([id, ps]) => [unitName(data.places.get(id)), ps]).sort((a, b) => byName(a[0], b[0])).flatMap(([county, ps]) => [el("h4", { lang: "ro" }, county), el("ul", { className: "villages" }, ...ps.sort((a, b) => byName(a[0].printed[0], b[0].printed[0])).map(([p, v]) =>
      el("li", {}, mark(p.kind), go(p, p.printed[0]), el("span", { className: "muted" }, nameOf(p) === p.printed[0] ? "" : ` ${nameOf(p)}`, v.shared ? ` · ${t("shared")}` : "", p.coord ? "" : ` · ${t("noPointShort")}`))))]);
  };
  const sure = list(false), doubtful = list(true);
  return [
    el("p", { className: "where" }, mark(kindOfHolder(h)), t(kindOfHolder(h))),
    el("p", {}, t("holderCount", { e: number(h.estates.length), v: number(h.villages.size) })),
    el("p", { className: "muted" }, t("spelled"), " ", ...[...h.printed].sort((a, b) => b[1] - a[1]).flatMap(([name, n], i) => [i ? ", " : "", quote(name), n > 1 ? ` ×${number(n)}` : ""])),
    note(t("joinedByUs"), " ", el("a", { href: `https://github.com/costinfl/ocina/blob/main/builders/tables/${h.type === "church" ? "churches" : "people"}.csv`, rel: "noopener" }, t("joinTable"))),
    h.note ? el("p", { className: "near", lang: "en", dir: "ltr" }, h.note) : null,
    ...(h.kin.length ? [el("h3", {}, t("relatives")), el("ul", { className: "each" }, ...h.kin.map((k) => el("li", {}, `${KIN[k.as]()}: `, goHolder(k.who, nameOf(data.holders.get(k.who))), k.unsure ? note("⚠ ", t("kinDoubt")) : null,
      el("p", { className: "muted", lang: "en", dir: "ltr" }, k.note, ". ", el("a", { href: k.url, rel: "noopener" }, k.src[0])))))] : []),
    ...(sure.length ? [el("h3", {}, t("itsVillages")), ...sure] : []),
    ...(doubtful.length ? [el("h3", {}, "⚠ ", doubtWords(h)), ...doubtful] : []),
  ];
}
/** Nothing chosen: every plasă under its county, so that a village without a point can be reached too. */
function overview() {
  const counties = Map.groupBy(data.districts, (d) => d.in), byName = (a, b) => nameOf(a).localeCompare(nameOf(b), "ro");
  return [el("h2", {}, t("units")), ...[...counties].map(([id, ds]) => [data.places.get(id), ds]).sort((a, b) => byName(a[0], b[0])).map(([c, ds]) =>
    el("details", { open: counties.size === 1 }, el("summary", { lang: "ro" }, unitName(c)), el("ul", { className: "villages" }, ...ds.sort(byName).map((d) => el("li", {}, go(d), el("span", { className: "muted" }, ` ${number(d.villages.length)}`))))))];
}
function drawCard() {
  const e = data.places.get(chosen) ?? holderOf(), close = () => el("button", { type: "button", className: "icon", title: t("close"), ariaLabel: t("close"), onclick: () => choose(null) }, "×");
  if (!e) { $("card").replaceChildren(...overview()); return; }
  $("card").replaceChildren(el("div", { className: "head" }, el("h2", { lang: "ro" }, e.level && e.level !== "village" ? unitName(e) : nameOf(e)), close()), ...(!e.level ? holderCard(e) : e.level === "village" ? placeCard(e) : districtCard(e)).filter(Boolean));
}

// ---- choosing, searching, the address

function choose(id, move = true) {
  const e = data.places.get(id) ?? data.holders.get(id), had = holderOf();
  chosen = e && e.level !== "county" ? id : null;
  drawCard(); drawPoints(); remember(); if (had || holderOf()) drawNames();
  if (!e || !move) return;
  const at = e.villages ? [...(e.level ? e.villages : e.villages.keys())].filter((p) => p.coord).map((p) => p.coord) : e.coord ? [e.coord] : [];
  if (at.length > 1) map.fitBounds(at, { padding: [40, 40], maxZoom: 12 });
  else if (at.length && (map.getZoom() < 9 || !map.getBounds().contains(at[0]))) map.setView(at[0], Math.max(map.getZoom(), 10));
}
function remember() {
  const hash = new URLSearchParams(); if (chosen) hash.set(holderOf() ? "holder" : "place", chosen); hash.set("lang", lang);
  history.replaceState(null, "", "#" + hash.toString().replaceAll("%3A", ":"));
}
function readHash() {
  const hash = new URLSearchParams(location.hash.slice(1)), id = hash.get("place"), old = hash.get("holder"), holder = [...data.holders.values()].find((h) => h.was?.includes(old))?.id ?? old;
  if (I18N[hash.get("lang")]) lang = hash.get("lang");
  // a link with another id of the place in Hotar, from before it was replaced, still works
  const now = data.places.has(id) ? id : [...data.estates.values()].flatMap((e) => Object.entries(e.lies.was ?? {})).find(([, old]) => old === id)?.[0];
  chosen = data.holders.has(holder) ? holder : now && data.places.get(now).level !== "county" ? now : null;
}
/** Joined holders by their name and every spelling. Villages by today's name and the printed one, plăși, estates, and the words of the holder. The same words in two rows are two results, unless people.csv joins them. */
function entries() {
  const names = (...all) => [...new Set(all)].map((name) => ({ name }));
  return [
    ...[...data.holders.values()].map((h) => ({ id: h.id, what: kindOfHolder(h), title: nameOf(h), names: names(nameOf(h).replace(/^\S+ /, ""), nameOf(h), ...[...h.printed.keys()].flatMap((n) => [n, n.replace(/^\S+ /, "")])), to: h.id, where: () => t("holderCount", { e: number(h.estates.length), v: number(h.villages.size) }) })),
    ...data.villages.map((p) => ({ id: p.id, what: "village", names: names(...p.names.map((n) => n.name), ...p.printed), to: p.id, where: () => p.estates.map((e) => unitName(data.places.get(e.district)))[0] })),
    ...data.districts.map((d) => ({ id: d.id, what: "unit", names: names(nameOf(d)), to: d.id, where: () => unitName(data.places.get(d.in)) })),
    ...[...data.estates.values()].flatMap((e) => {
      const to = e.lies.place[0], where = () => `${e.lies.asPrinted.join(", ")} · ${unitName(data.places.get(e.district))}`;
      return [e.names[0] && { id: `${e.id} n`, what: "estate", names: names(e.names[0].name), to, where }, e.held && { id: `${e.id} h`, what: "holder", names: names(e.held.asPrinted), to, where }].filter(Boolean);
    }),
  ];
}
function setUpSearch() {
  const rank = { village: 3, church: 2.5, boyar: 2.5, unclear: 2.5, unit: 2, estate: 1, holder: 0 }; find = searcher(entries(), (e) => rank[e.what]);
  const q = $("q"), box = $("results"); let found = [], active = -1, timer;
  const close = () => { box.hidden = true; active = -1; q.setAttribute("aria-expanded", "false"); q.removeAttribute("aria-activedescendant"); };
  const pick = (i) => { if (!found[i]) return; close(); q.value = (found[i].entity.title ?? found[i].name).slice(0, 80); choose(found[i].entity.to); };
  const point = (i) => { active = i; [...box.children].forEach((li, k) => li.setAttribute("aria-selected", k === i)); q.setAttribute("aria-activedescendant", `r${i}`); box.children[i]?.scrollIntoView({ block: "nearest" }); };
  const run = () => {
    if (q.value.trim().length < 2) return close();
    found = find(q.value); active = -1;
    box.replaceChildren(...(found.length ? found.map(({ entity: e, name }, i) => el("li", { id: `r${i}`, role: "option", onmousedown: (ev) => { ev.preventDefault(); pick(i); } },
      el("b", { lang: "ro", dir: "ltr" }, e.title ?? name), " ", el("span", { className: "muted" }, t(e.what)), el("small", e.title ? {} : { lang: "ro" }, e.where()))) : [el("li", { className: "muted" }, t("noResult"))]));
    box.hidden = false; q.setAttribute("aria-expanded", "true");
  };
  q.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(run, 120); });
  q.addEventListener("focus", () => { if (box.hidden) run(); });
  q.addEventListener("blur", () => setTimeout(close, 100));
  q.addEventListener("keydown", (ev) => {
    if (ev.key === "ArrowDown" || ev.key === "ArrowUp") { ev.preventDefault(); if (found.length && !box.hidden) point((active + (ev.key === "ArrowDown" ? 1 : -1) + found.length) % found.length); }
    else if (ev.key === "Enter") { clearTimeout(timer); if (box.hidden || active < 0) run(); pick(Math.max(active, 0)); }
    else if (ev.key === "Escape") close();
  });
}

// ---- texts and start

function drawLegend() {
  $("kinds").setAttribute("aria-label", t("lblKinds"));
  $("kinds").replaceChildren(...KINDS.map((k) => el("button", { type: "button", ariaPressed: String(shown.has(k)), title: t("toggle"), onclick: () => { if (!shown.delete(k)) shown.add(k); drawLegend(); drawPoints(); drawNames(); } },
    mark(k), `${t(k)} `, el("small", {}, number(data.villages.filter((p) => p.kind === k && p.coord).length)))));
  const off = data.villages.filter((p) => !p.coord).length;
  $("pointless").replaceChildren(off ? el("button", { type: "button", className: "unit", onclick: () => choose(null) }, t("pointless", { n: number(off), all: number(data.villages.length) })) : "");
}
function translate() {
  lang = SiteLang.apply(lang);
  for (const e of document.querySelectorAll("[data-i18n]")) e.textContent = t(e.dataset.i18n);
  for (const e of document.querySelectorAll("[data-i18n-placeholder]")) e.placeholder = t(e.dataset.i18nPlaceholder);
  document.title = `Ocina · ${t("tagline")}`;
  $("map").setAttribute("aria-label", t("mapLabel"));
  if (!data) return;
  const link = (text, href) => el("a", { href, rel: "noopener" }, text), credits = Object.values(data.sources).flatMap((s, i) => [i ? "; " : "", s.url ? link(s.title, s.url) : s.title, " (", s.licence_url ? link(s.licence, s.licence_url) : s.licence, ")"]);
  $("footer").replaceChildren(t("footer"), " ", ...credits, ". ", el("a", { href: "status.html" }, t("progress")), " · ", link(t("report"), "https://github.com/costinfl/ocina/issues/new"), " · ", link("GitHub", "https://github.com/costinfl/ocina"));
  drawLegend();
}
const drawAll = () => { drawLines(); drawPoints(); };

async function main() {
  SiteLang.mount($("lang-menu"), (code) => { lang = code; translate(); drawLines(); drawCard(); remember(); });
  translate();
  $("footer").textContent = t("loading");
  const get = async (path) => { const r = await fetch("data/" + path); if (!r.ok) throw new Error(`${path}: ${r.status}`); return r.json(); };
  try {
    index = await get("index.json");
    data = model(await Promise.all(index.files.map(async (f) => ({ ...(await get(f.path)), what: f.what }))));
  } catch (error) { $("footer").textContent = t("error", { e: error.message }); return; }
  for (const p of data.villages) if (p.coord) dots.set(p, L.circleMarker(p.coord, { renderer: canvas.points, interactive: false }));      // placesAt finds the circle
  readHash(); translate(); setUpSearch(); drawLines(); drawCard();
  map.invalidateSize({ animate: false }).fitBounds([...dots.keys()].map((p) => p.coord), { padding: [30, 30], maxZoom: 10, animate: false });
  if (chosen) choose(chosen); else drawPoints();
  $("osm").addEventListener("change", (e) => { if (e.target.checked) osm.addTo(map); else osm.remove(); });
  map.on("zoomend", drawPoints); map.on("moveend", drawNames); drawNames();
  new ResizeObserver(() => map.invalidateSize({ animate: false })).observe($("map"));
  const hint = L.tooltip({ direction: "top", offset: [0, -6] }); let moving = 0;
  map.on("mousemove", (e) => {
    cancelAnimationFrame(moving);
    moving = requestAnimationFrame(() => {
      const [p] = placesAt(e.containerPoint);
      $("map").classList.toggle("pick", !!p);
      if (p) hint.setContent(el("span", {}, el("b", { lang: "ro" }, nameOf(p)), el("br"), t(p.kind))).setLatLng(p.coord).addTo(map); else hint.remove();
    });
  });
  map.on("mouseout", () => { cancelAnimationFrame(moving); hint.remove(); });
  map.on("click", (e) => { const found = placesAt(e.containerPoint); if (found.length) choose(found[(found.findIndex((p) => p.id === chosen) + 1) % found.length].id, false); });     // a second click takes the next one on the same spot
  window.addEventListener("hashchange", () => { readHash(); translate(); drawCard(); drawAll(); drawNames(); });
  new MutationObserver(drawAll).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", drawAll);
  document.body.dataset.ready = "1";
}
main();
