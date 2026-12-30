"""The splits that were looked at one by one.   builders/tables/splits.csv has one line for each row of the census where the rules of holders.py had a doubt; the cell was read against the page.

`reading`: the cell cut by hand, where the rules cut it wrongly: `[Lipia; Merei] m-rea Mărcuța | Stoica Pop`. Each piece is one holder, in the order of the cell and letter for letter; the land in
brackets is theirs, up to the next brackets. Words left out are about no holder and go to `rest`, if they have a name in them. `-`: the cell names no holder.
`fields`: what the rules misread in a piece: `Plumbuita > type=church; name=m-rea Plumbuita | …`. No value takes the field away; `son=Ion` is a relation.
`open`: the doubts that stay, because the source does not settle them; all others are settled. `why`: the reason, in our words."""
import csv, re
from pathlib import Path
import holders

ROWS = {"c1831:" + r["row"]: r for r in csv.DictReader(open(Path(__file__).parent / "tables/splits.csv", encoding="utf-8"))}
LISTS, KIN = ("said", "unsure", "title", "with"), [k for k, _ in holders.KIN]


def cut(cell, reading):
    """[start, end, land] of each piece."""
    out, at, land = [], 0, None
    for piece in reading.split(" | ") if reading != "-" else []:
        if m := re.match(r"\[([^\]]*)\] ", piece): land = m[1].split("; ") if m[1] else None; piece = piece[m.end():]
        for n in land or []:
            if n not in cell: raise SystemExit(f"splits.csv: no land “{n}” in: {cell}")
        start = cell.find(piece, at)
        if start < 0: raise SystemExit(f"splits.csv: no “{piece}” in: {cell}")
        at = start + len(piece); out.append([start, at, land])
    return out


def change(h, fields):
    for f in fields.split("; "):
        k, _, v = f.partition("=")
        if k in KIN: h.setdefault("kin", []).append({"as": k, "of": v})
        elif not v: h.pop(k, 0)
        else: h[k] = [v] if k in LISTS else int(v) if k == "shares" else True if k == "member" else [{"name": v}] if k == "office" else v


def read(r):
    """The split of a row of the census: by the rules, then by hand."""
    cell, hand = r["owner_as_printed"], ROWS.get(r["id"])
    out = holders.split(cell, [r["estate"], *filter(None, r["villages"].split("; "))], cut(cell, hand["reading"]) if hand and hand["reading"] else None)
    if not hand: return out
    for f in filter(None, hand["fields"].split(" | ")):
        text, _, fields = f.partition(" > "); found = [h for h in out["holders"] if h["text"] == text]
        if not found: raise SystemExit(f"splits.csv: {r['id']} has no holder “{text}”")
        for h in found: change(h, fields)
    still = set(filter(None, hand["open"].split("; ")))
    if gone := still - {u for h in out["holders"] for u in h.get("unsure", [])}: raise SystemExit(f"splits.csv: {r['id']} has no doubt {gone}")
    for h in out["holders"]:
        if "unsure" in h: h["unsure"] = [u for u in h["unsure"] if u in still]
        if h.get("unsure") == []: del h["unsure"]
    return out
