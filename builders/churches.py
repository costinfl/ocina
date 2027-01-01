"""Which monastery, church or bishopric is meant?   The joins are written one by one in builders/tables/churches.csv, with the reason or the doubt.

A form is `noun:name@town county`. Noun: m monastery, s skete (schit), b church, c Catholic church, e bishopric, M Metropolis, x metoh; without a noun, m and s.
Names are compared without diacritics, and without the article of the last word: Dealu, Dealul, Dealului. `where`: only in these counties.
`unsure`: forms whose join is doubtful. A row without an id says why its forms are joined to nothing. `was`: ids of houses that turned out to be this one."""
import csv, re
from pathlib import Path
from kinds import fold

ROWS = list(csv.DictReader(open(Path(__file__).parent / "tables/churches.csv", encoding="utf-8")))
NOUNS = [("s", r"schit\w*"), ("b", r"biserica|bisericii|bis\."), ("c", r"baratia"), ("e", r"episcopi\w*"), ("M", r"mitropoli\w*|metropoli\w*"), ("x", r"metoh\w*"), ("m", r"\S*m\S*-?r\S*|\S+-rea|inrea|manastir\w*")]


def key(name, town=""):
    """m-rea Dealului → m:deal; biserica Dudu ot Craiova → b:dud@craiov."""
    plain = fold(name).lower().strip(); noun, rest = "", plain
    for n, p in NOUNS:
        if m := re.match(rf"(?:{p})(?=\W|$)", plain): noun, rest = n, plain[m.end():]; break
    rest = re.sub(r"\bsf(?:ant\w*|int\w*)?\b\.?", " sf ", re.sub(r"\bl(?=oan\b|on\b|ord)", "i", re.sub(r"\blie\b", "ilie", rest))); rest = re.sub(r"\bsf ion\b", "sf ioan", " ".join(re.sub(r"[^a-z ]", " ", rest).split()))
    return f"{noun}:{stem(rest)}" + (f"@{t}" if (t := stem(place(town))) else "")


stem = lambda name: re.sub(r"(?<=\w\w)(?:ului|ul|u)$", "", name)


def place(words):
    """ot Craiova, de la Baia, din orașul Buzău: the first name in it."""
    m = re.search(r"\b[A-Z][a-z]+", fold(words)); return m[0].lower() if m else ""


def forms(cell):
    """The forms of a cell as (key, county)."""
    for f in filter(None, cell.split("|")):
        noun, _, rest = f.rpartition(":"); name, _, town = rest.partition("@"); county = ""
        if (words := (town or name).split()) and words[-1] in COUNTIES and (len(words) > 1 or not town and noun == "M"): county = words[-1]; rest = " ".join(words[:-1]); name, town = (name, rest) if town else (rest, "")
        for n in [noun] if noun else ["m", "s"]: yield f"{n}:{stem(name)}" + (f"@{stem(town)}" if town else ""), county


COUNTIES = set("arges braila buzau dambovita dolj gorj ialomita ilfov mehedinti muscel olt prahova romanati sacuieni sarat teleorman valcea vlasca".split())
BY, UNSURE = {}, set()
for r in ROWS:
    r["unsure_keys"] = set(forms(r["unsure"]))
    for k, county in forms(r["forms"]):
        for c in [county] if county else r["where"].split("|"):
            if (k, c) in BY: raise SystemExit(f"churches.csv: {k} {c} is in two rows")
            BY[k, c] = r


def find(h, district):
    """The fields that a mention gets: { holder, unsure? }, or nothing."""
    county, town = district.rsplit("-", 1)[-1], h.get("from", "")
    for k in dict.fromkeys([key(h["name"], town), key(h["name"])]):
        for c in (county, ""):
            if r := BY.get((k, c)):
                if not r["id"]: return {}
                doubt = (k, county) in r["unsure_keys"] or (k, "") in r["unsure_keys"]
                return {"holder": r["id"], **({"unsure": [*h.get("unsure", []), "holder"]} if doubt else {})}
    return {}


def entities(used): return [{"id": r["id"], "type": "church", "names": [{"name": r["name"], "lang": "ro"}], **({"note": r["note"]} if r["note"] else {}), **({"was": r["was"].split("|")} if r["was"] else {})} for r in ROWS if r["id"] in used]
