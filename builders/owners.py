"""Who held one estate over time, from studies of single villages, or where the census itself tells of a sale: data/owners/holdings.csv → site/data/owners/holdings.json.

`from`, `to`: a year; `1758?` if the source puts a question mark; `?` alone: it does not know; empty: the source gives no beginning or no end. `how` it came to this holder: only what the source says.
`between`: yes, if the source only says that it was at some time between the two years. The same year twice: the source is of that year, and does not say since when.
`holder`: the same person or church in holders/; `unsure`: `yes`, if that is doubtful (only with a holder); `estate`, if it is not sure that the source means this estate; `yes|estate`: both. `note`: in our words. Heirs are not named: they can be living people.
Owners who are printed together and are joined to a holder have a row each."""
import csv, re
from catagrafie_1831 import SOURCES as CENSUS
from common import ROOT, write

TABLE = ROOT / "data/owners/holdings.csv"
HOW = {"", "marriage", "inheritance", "purchase", "agreement"}
SOURCES = {"soare1942": {"title": "Pr. Ion N. Soare, Satul Sălciile. Studiu monografic, 1942", "licence": "facts, cited"}, "prahova1897": {"title": "Paulina Brătescu, Ion Moruzi, C. Alessandrescu, Dicționar geografic al județului Prahova, 1897", "licence": "public domain", "url": "https://archive.org/details/dictionar-geografic-al-judetului-prahova"},
           "ilfov1892": {"title": "C. Alessandrescu, Dicționar geografic al județului Ilfov, 1892", "licence": "public domain", "url": "https://archive.org/details/dictionar-geografic-al-judetului-ilfov"},
           "buzau1892": {"title": "B. Iorgulescu, Dicționar geografic al județului Buzău, 1892", "licence": "public domain", "url": "https://archive.org/details/dictionar-geografic-al-judetului-buzau-iorgulescu-b.-1892"},
           "catagrafie1831": CENSUS["catagrafie1831"]}


def claim(r):
    years = [r["from"], r["to"]]
    if not all(re.fullmatch(r"(\d{4})?\??", y) for y in years) or not re.search(r"\d", "".join(years)) or r["between"] not in ("", "yes") or r["between"] and not all(y.isdigit() for y in years) or not {*r["unsure"].split("|")} <= {"", "yes", "estate"} or "yes" in r["unsure"] and not r["holder"] or r["how"] not in HOW or r["src"] not in SOURCES or not r["page"].isdigit(): raise SystemExit(f"owners: cannot read {r}")
    unsure = [k for k in ("from", "to") if r[k].endswith("?")] + ["holder"] * ("yes" in r["unsure"]) + ["estate"] * ("estate" in r["unsure"])
    return {"claim": "held", "estate": r["estate"], "asPrinted": r["owner_as_printed"], **{k: r[k] for k in ("part", "how", "holder", "note") if r[k]},
            **{k: r[k].strip("?") or None for k in ("from", "to")}, **({"between": True} if r["between"] else {}), **({"unsure": unsure} if unsure else {}), "src": [r["src"]], "page": int(r["page"])}


def build(out, estates, holders):
    """estates, holders: the ids that exist."""
    claims = [claim(r) for r in csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines())]
    for c in claims:
        if c["estate"] not in estates or c.get("holder", next(iter(holders))) not in holders: raise SystemExit(f"owners: unknown id in {c}")
    write(out / "owners/holdings.json", {"format": 1, "sources": SOURCES}, claims=claims)
    return [{"path": "owners/holdings.json", "what": "owners"}]
