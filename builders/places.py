"""What Ocina copies from Hotar: the places that its estates lie in, their plasă and county, and the map (docs/hotar.md).

Only the ids that are used are copied. Each source of Hotar has its own file and licence here too. A place that Hotar cannot put on the
map has no `coord`, and gets none here."""
import json
from collections import defaultdict
from common import write

SOURCES = {"wikidata": "wikidata/today.json", "rohgis": "rohgis/1904.json", "catagrafie": "catagrafie/1831.json"}     # the first one that has a place gives its name and point
MAP = {"base/water.json": "water", "base/today.json": "today", "ohm/borders-today.json": "today"}


class Hotar:
    def __init__(self, data):
        self.data = data
        links = self.read("links.json"); self.next = defaultdict(list)
        for old, new, *_ in links["moved"] + links.get("absorbed", []): self.next[old].append(new)
        self.made = self.read("index.json")["generated_at"]

    def read(self, path): return json.loads((self.data / path).read_text(encoding="utf-8"))

    def follow(self, id_, seen=()):
        """Today's ids of an id: itself, or what replaced it, to the end of the chain."""
        if id_ in seen: raise SystemExit(f"links.json goes round in a circle at {id_}")
        if id_ not in self.next: return [id_]
        return list(dict.fromkeys(x for n in self.next[id_] for x in self.follow(n, (*seen, id_))))


def build(used, out, hotar):
    files = {name: hotar.read(path) for name, path in SOURCES.items()}
    above = {}                                                         # plasă → county
    for c in files["catagrafie"]["claims"]:
        for child in c["child"] if isinstance(c["child"], list) else [c["child"]]: above.setdefault(child, c["parent"])
    left, made = used | {above[u] for u in used if u.startswith(("h:plasa-", "h:plai-"))}, []
    for name, file in files.items():
        found = {e["id"]: e for e in file["entities"] if e["id"] in left}; left = left - found.keys()
        rows = [{"id": i, "level": e["level"], "type": e["type"], "names": [n for n in e["names"] if n["lang"] == "ro"] or e["names"][:1], **({"coord": e["coord"]} if e.get("coord") else {}),
                 **({"in": above[i]} if e["level"] == "district" else {})} for i, e in sorted(found.items())]
        path = f"places/{name}.json"
        if rows: write(out / path, {"format": 1, "sources": file["sources"]}, entities=rows); made.append({"path": path, "what": "places"})
        elif (out / path).exists(): (out / path).unlink()
    if left: raise SystemExit(f"Not in Hotar: {sorted(left)[:20]}")
    for path, what in MAP.items():
        (out / path).parent.mkdir(parents=True, exist_ok=True)
        (out / path).write_bytes((hotar.data / path).read_bytes()); made.append({"path": path, "what": what})
    return made
