"""Which person is meant?   The joins are written one by one in builders/tables/people.csv, each with its reason; the owner approves each. A name in no row is joined to nobody.

A form is `Given Surname:office`, the office as in offices.csv. Names are compared without diacritics, without the article of the surname (Drugănescu, Drugănescul),
and with one spelling of a given name. A wife is not her husband, so a mention by his office (clucereasa) is joined to nobody here; nor are the kin of the one who is named."""
import csv, re
from pathlib import Path
from kinds import fold

ROWS = list(csv.DictReader(open(Path(__file__).parent / "tables/people.csv", encoding="utf-8")))
GIVEN = {w: ws.split()[0] for ws in ["grigore grigorie gligore grig gr"] for w in ws.split()}      # add a name here with the first join that needs it


def key(name):
    """Grigorie Ghica → grigore ghica."""
    words = [w.strip(".,") for w in fold(name).lower().split()]
    return " ".join([GIVEN.get(words[0], words[0]), *words[1:-1], *(re.sub(r"(?<=\w\w\w)(?:ul|u)$", "", w) for w in words[1:][-1:])]) if words else ""


BY = {}
for r in ROWS:
    for f in r["forms"].split("|"):
        name, _, office = f.rpartition(":")
        if BY.setdefault((key(name), office), r) is not r: raise SystemExit(f"people.csv: {f} is in two rows")


def find(h):
    """The field that a mention gets: { holder }, or nothing."""
    if "name" in h.get("unsure", []) or re.match(r"(nepo[tț]|fii|frați|moștenitor|clironom)", h["text"], re.I): return {}
    for o in h.get("office", []):
        if "wife" not in o and (r := BY.get((key(h.get("name", "")), o["name"]))): return {"holder": r["id"]}
    return {}


def entities(used): return [{"id": r["id"], "type": "person", "names": [{"name": r["name"], "lang": "ro"}], "note": r["note"]} for r in ROWS if r["id"] in used]
