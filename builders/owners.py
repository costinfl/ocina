"""Who held one estate over time, from studies of single villages: data/owners/holdings.csv → site/data/owners/holdings.json.

`from`, `to`: a year; `1758?` if the source puts a question mark; `?` alone: it does not know; empty: the source gives no end. `how` it came to this holder: only what the source says.
`holder`: the same person in holders/people.json; `unsure`: yes, if that is doubtful. `note`: in our words. Heirs are not named: they can be living people."""
import csv, re
from common import ROOT, write

TABLE = ROOT / "data/owners/holdings.csv"
HOW = {"", "marriage", "inheritance", "purchase", "agreement"}
SOURCES = {"soare1942": {"title": "Pr. Ion N. Soare, Satul Sălciile. Studiu monografic, 1942", "licence": "facts, cited"}}


def claim(r):
    years = [r["from"], r["to"]]
    if not all(re.fullmatch(r"(\d{4})?\??", y) for y in years) or not years[0] or r["how"] not in HOW or r["src"] not in SOURCES or not r["page"].isdigit(): raise SystemExit(f"owners: cannot read {r}")
    unsure = [k for k in ("from", "to") if r[k].endswith("?")] + ["holder"] * (r["unsure"] == "yes")
    return {"claim": "held", "estate": r["estate"], "asPrinted": r["owner_as_printed"], **{k: r[k] for k in ("part", "how", "holder", "note") if r[k]},
            **{k: r[k].strip("?") or None for k in ("from", "to")}, **({"unsure": unsure} if unsure else {}), "src": [r["src"]], "page": int(r["page"])}


def build(out, estates, people):
    """estates, people: the ids that exist."""
    claims = [claim(r) for r in csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines())]
    for c in claims:
        if c["estate"] not in estates or c.get("holder", next(iter(people))) not in people: raise SystemExit(f"owners: unknown id in {c}")
    write(out / "owners/holdings.json", {"format": 1, "sources": SOURCES}, claims=claims)
    return [{"path": "owners/holdings.json", "what": "owners"}]
