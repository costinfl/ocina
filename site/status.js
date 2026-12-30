// The status page: how much of the plan is done, what is next, what is left. The steps are in steps.js; the numbers are counted from the data.
import { NEXT, PHASES, STRINGS, count } from "./steps.js";
const SiteLang = window.SiteLang, $ = (id) => document.getElementById(id);
const el = (tag, props = {}, ...children) => { const e = Object.assign(document.createElement(tag), props); e.append(...children.filter((c) => c != null)); return e; };
let lang = SiteLang.pick(), facts = null;                  // null: not counted yet; false: the data did not load
const t = (key, values = {}) => STRINGS[lang][key].replace(/\{(\w+)\}/g, (_, k) => values[k].toLocaleString(SiteLang.locale(lang)));
const words = (x) => lang === "ro" ? el("span", { lang: "ro", dir: "ltr" }, x.ro) : el("span", { lang: "en", dir: "ltr" }, x.en);
const percent = (n, all) => (n === all ? 1 : Math.min(n / all, 0.99)).toLocaleString(SiteLang.locale(lang), { style: "percent", maximumFractionDigits: 0 });      // 100% only when all is done
/** A bar with its words above it: the bar repeats them, so a screen reader skips it. */
const bar = (name, n, all, unit, big) => el("div", { className: big ? "bar big" : "bar" }, el("div", { className: "said" }, el("span", {}, name), el("b", {}, percent(n, all))), Object.assign(el("progress", { max: all, value: n }), { ariaHidden: "true" }), el("small", {}, t(unit, { n, all })));

function draw() {
  lang = SiteLang.apply(lang); document.title = `Ocina · ${t("title")}`;
  for (const e of document.querySelectorAll("[data-t]")) e.textContent = t(e.dataset.t);
  const steps = PHASES.flatMap((p) => p.steps), next = steps.find((s) => s.id === NEXT);
  $("overall").replaceChildren(bar(t("overall"), ...count(steps), "steps", true), ...PHASES.map((p) => bar(words(p), ...count(p.steps), "steps")));
  $("next").replaceChildren(words(next));
  for (const [id, done] of [["left", false], ["done", true]]) $(id).replaceChildren(...PHASES.flatMap((p) => { const its = p.steps.filter((s) => !!s.done === done); return its.length ? [el("h3", {}, words(p)), el("ul", {}, ...its.map((s) => el("li", {}, words(s))))] : []; }));
  $("numbers").replaceChildren(...(facts ? [bar(t("points"), ...facts.points, "of"), bar(t("churches"), ...facts.churches, "of"), bar(t("people"), ...facts.people, "of"), el("p", { className: "note" }, t("evidence")),
    el("dl", {}, ...["rows", "unsure"].map((k) => el("div", {}, el("dt", {}, t(k)), el("dd", {}, facts[k].toLocaleString(SiteLang.locale(lang))))))] : facts === false ? [t("error")] : []));
}
async function load() {
  const get = async (path) => { const r = await fetch("data/" + path); if (!r.ok) throw new Error(path); return r.json(); };
  const index = await get("index.json"), files = await Promise.all(index.files.filter((f) => ["places", "estates"].includes(f.what)).map(async (f) => ({ what: f.what, ...(await get(f.path)) })));
  const villages = files.filter((f) => f.what === "places").flatMap((f) => f.entities).filter((p) => p.level === "village"), rows = files.filter((f) => f.what === "estates").flatMap((f) => f.claims).filter((c) => c.claim === "holders");
  const joined = (...types) => { const its = rows.flatMap((c) => c.holders).filter((h) => types.includes(h.type)); return [its.filter((h) => h.holder).length, its.length]; };
  return { rows: index.rows, points: [villages.filter((p) => p.coord).length, villages.length], churches: joined("church"), people: joined("person", "house"), unsure: rows.filter((c) => c.holders.some((h) => h.unsure?.some((u) => u !== "holder"))).length };
}
SiteLang.mount($("lang-menu"), (code) => { lang = code; draw(); });
draw();
load().then((f) => { facts = f; }, () => { facts = false; }).then(draw);
