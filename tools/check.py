"""Is a table of the census of 1831 sound?   python tools/check.py table.csv [site/data of a Hotar clone]

With Hotar's data it also checks that every place and plasă exists there, now or under a former id."""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

COLUMNS = "id district no villages places place_match estate estate_kind tenure owner_as_printed families labourers scan check".split()
KINDS = {"boierească", "mănăstirească", "megieșească"}
CHECKS = {"owner", "estate", "owner missing", "families missing"}
split = lambda text: text.split("; ") if text else []


def hotar(data):
    data = Path(data); links = json.loads((data / "links.json").read_text(encoding="utf-8"))
    files = [f["path"] for f in json.loads((data / "index.json").read_text(encoding="utf-8"))["files"] if f["what"] == "units"]
    ids = {e["id"] for f in files for e in json.loads((data / f).read_text(encoding="utf-8"))["entities"]}
    return ids | {old for old, *_ in links["moved"] + links["absorbed"]}


def problems(rows, known=None):
    out = [f"{i}: used {n} times" for i, n in Counter(r["id"] for r in rows).items() if n > 1]
    for r in rows:
        say = lambda text: out.append(f"{r.get('id')}: {text}")
        if list(r) != COLUMNS: say("other columns"); continue
        if r["id"] != f"c1831:{r['district'][2:]}-{r['no']}": say("id does not fit the plasă and number")
        places = split(r["places"])
        if not places or len(places) != len(split(r["villages"])): say("as many villages as places")
        if not all(re.fullmatch(r"(siruta|rohgis):\d+|h:sat-[a-z0-9-]+", p) for p in places): say("not an id of Hotar")
        if known is not None: out += [f"{r['id']}: {p} is not in Hotar" for p in [r["district"], *places] if p not in known]
        if set(split(r["estate_kind"])) - KINDS or r["tenure"] not in ("", "de-a valma"): say("unknown kind or tenure")
        if set(split(r["check"])) - CHECKS: say("unknown check")
        if not all(r[c] == "" or r[c].isdigit() for c in ("families", "labourers")): say("not a number")
        if (r["owner_as_printed"] == "") != ("owner missing" in split(r["check"])): say("a missing owner must be marked, and only that")
        if (r["families"] == "") != ("families missing" in split(r["check"])): say("missing families must be marked, and only those")
    return out


if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    found = problems(rows, hotar(sys.argv[2]) if len(sys.argv) > 2 else None)
    print(f"{len(rows)} rows, {len(found)} problems", *found[:20], sep="\n"); sys.exit(bool(found))
