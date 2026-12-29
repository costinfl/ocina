"""Estates and their holders in Wallachia in 1831 → catagrafie/1831.json. The format is in docs/data-format.md.

One row of the census is one estate, with up to six claims: where it lies, who held it (as printed), how many people were counted, the
kind of holder that the census prints, and what we read from the holder's words: the kind (kinds.py) and each holder (holders.py)."""
import csv, sys
import churches, holders, kinds, people
from common import ROOT, write
sys.path.insert(0, str(ROOT / "tools"))
from check import problems, split

DAY = {"from": "1831-01-01", "to": "1832-01-01", "fromAttested": True, "toAttested": True}     # the year is known, not the day
SOURCES = {
    "catagrafie1831": {
        "title": "Catagrafia obștească a Țării Românești din 1831, ed. I. Donat, I. Pătroiu, D. Ciobotea, Craiova, 1999",
        "url": "https://archive.org/details/catagrafia-tarii-romanesti-din-1831", "credit": "Ion Donat, Ion Pătroiu, Dinică Ciobotea",
        "licence": "CC0 1.0", "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "changes": "Our transcription of facts; places matched by Hotar.",
    },
    "ocina-rules": {
        "title": "Ocina: the holders and their kind, read from the words of the source by rules", "url": "https://github.com/costinfl/ocina/tree/main/builders",
        "licence": "CC0 1.0", "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
}


def load(tables):
    rows = [r for t in tables for r in csv.DictReader(t.read_text(encoding="utf-8").splitlines())]
    if found := problems(rows): raise SystemExit("\n".join(["The table is not sound (tools/check.py):", *found[:20]]))
    return rows


def claims_of(r, estate, hotar):
    """The claims of one row. Each keeps the `check` that is about it."""
    check = split(r["check"]); doubt = {"check": ["owner"]} if "owner" in check else {}
    claim = lambda what, fields, src="catagrafie1831": {"claim": what, "estate": estate, **fields, **DAY, "src": [src]}
    place, printed, was, several = [], [], {}, False
    for old, name in zip(split(r["places"]), split(r["villages"])):
        now = hotar.follow(old); several |= len(now) > 1
        for p in now:
            if p != old: was[p] = old
            place.append(p); printed.append(name)
    yield claim("lies", {"place": place, "asPrinted": printed, **({"was": was} if was else {}), **({"check": ["place"]} if several else {})})
    if r["owner_as_printed"]: yield claim("held", {"asPrinted": r["owner_as_printed"], **({"tenure": r["tenure"]} if r["tenure"] else {}), **doubt})
    counted = {c: int(r[c]) for c in ("families", "labourers") if r[c]}
    if counted: yield claim("counted", counted)
    if r["estate_kind"]: yield claim("kind", kinds.printed(r["estate_kind"]) | {"asPrinted": r["estate_kind"]})
    if r["owner_as_printed"]: yield claim("kind", kinds.read(r["owner_as_printed"]) | doubt, "ocina-rules"); yield claim("holders", joined(holders.split(r["owner_as_printed"], [r["estate"], *split(r["villages"])]), r["district"]) | doubt, "ocina-rules")


def joined(split, district):
    """Churches (churches.py), and the people that people.py joins, get the id of the one that is meant."""
    for h in [*split["holders"], *split.get("before", [])]:
        if h["type"] == "church": h.update(churches.find(h, district))
        elif h["type"] in ("person", "house"): h.update(people.find(h, district))
    return split


def build(rows, out, hotar):
    """Writes the file. Returns it for the index, and the ids of Hotar that are used."""
    entities, claims = [], []
    for r in rows:
        check, id_ = split(r["check"]), "o:1831-" + r["id"].removeprefix("c1831:")
        name = [{"name": r["estate"], "lang": "ro", **({"check": ["estate"]} if "estate" in check else {})}] if r["estate"] else []
        missing = [c.removesuffix(" missing") for c in check if c.endswith(" missing")]
        entities.append({"id": id_, "type": "moșie", "names": name, "district": hotar.follow(r["district"])[0], "row": r["id"], "scan": int(r["scan"]),
                         **({"check": ["estate"]} if "estate" in check and not name else {}), **({"missing": missing} if missing else {})})
        claims += claims_of(r, id_, hotar)
    write(out / "catagrafie/1831.json", {"format": 1, "sources": SOURCES}, entities=entities, claims=claims)
    named = {h["holder"] for c in claims if c["claim"] == "holders" for h in c["holders"] if "holder" in h}
    ours = {"ocina-rules": SOURCES["ocina-rules"]}
    write(out / "holders/churches.json", {"format": 1, "sources": ours}, entities=churches.entities(named))
    write(out / "holders/people.json", {"format": 1, "sources": ours | people.KIN_SOURCES}, entities=people.entities(named), claims=people.kin())
    used = {p for c in claims if c["claim"] == "lies" for p in c["place"]} | {e["district"] for e in entities}
    return [{"path": "catagrafie/1831.json", "what": "estates"}, {"path": "holders/churches.json", "what": "holders"}, {"path": "holders/people.json", "what": "holders"}], used
