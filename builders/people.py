"""Which person is meant?   The joins are written one by one in builders/tables/people.csv, each with its reason; the owner approves each. A name in no row is joined to nobody.

A form is `Given Surname:office`, the office as in offices.csv; `wife of` before it for a woman who is named by her husband's office (clucereasa). Names are compared
without diacritics, without the article of the surname (Drugănescu, Drugănescul), and with one spelling of a given name. The kin of the one who is
named are joined to nobody. Without an office, a title as printed (cocoana), only where a source tells who it is.
A surname alone with an office, or a name without an office (`Mihai Filipescu:?`), only where the table has it so. `?` after the office: this form is doubtful, the others are not;
`@arges` after that: only in the plăși of this county; `@parscovului-buzau`: only in this plasă.
`son of serdar Iamandi` in place of the office: the father as printed, where he is what tells who it is; `wife of Costandin Periețeanu`: so the husband.
`unsure`: yes, if the whole join is doubtful; the note says why. `was`: ids of people who turned out to be this one."""
import csv, re
from pathlib import Path
from kinds import fold

ROWS = list(csv.DictReader(open(Path(__file__).parent / "tables/people.csv", encoding="utf-8")))
GIVEN = {w: ws.split()[0] for ws in """grigore grigorie gligore grig gr|costandin constandin constantin|nicolae neculae niculae nicolac nicalae|gheorghe gh|ioan ion ioau|alecu aleco|raducan raducanu
dumitrache dimitrache|elenca elenco elena|luxandra lucsandra ruxandra|iancu iancul|manolache manolaiche|alexandru alex|mihai mihail|teodorache tudorache|serban sarban|dinu dinul|nitu nitul
barbu barbul barbului|dumitrascu dumitrasco|stefan stefani""".replace("\n", "|").split("|") for w in ws.split()}


def key(name):
    """lancu Otetelișanul → iancu otetelisan. Signs, and one letter after the surname, are dirt of the scan."""
    words = [w.strip(".,") for w in re.sub(r"[^\w\s.-]", "", fold(name)).lower().split() if w[0].isalpha()]
    if len(words) == 3 and len(words[2]) == 1: words.pop()
    if not words: return ""
    first = re.sub(r"^l(?=ancu|on|oan|ord|en[ae]|an[ea])", "i", words[0]).replace("gliit", "ghit")
    return " ".join([*([GIVEN.get(first, first)] if len(words) > 1 else []), *words[1:-1], re.sub(r"(?<=\w\w\w)(?:ul|u)$", "", words[-1]).replace("gliic", "ghic")])


BY = {}
for r in ROWS:
    for f in r["forms"].split("|"):
        name, _, office = f.rpartition(":"); office, _, county = office.partition("@")
        sure = not (r["unsure"] or office.endswith("?"))
        if BY.setdefault((key(name), office.rstrip("?"), county), (r, sure))[0] is not r: raise SystemExit(f"people.csv: {f} is in two rows")


def find(h, district=""):
    """The fields that a mention gets: { holder, unsure? }, or nothing."""
    # Grigore, Costache și Alecu Lipăneștii: the surname stands once, for all
    name = key(" ".join(dict.fromkeys(f"{h.get('name', '')} {h.get('family', '')}".split())))
    by = lambda office: next((hit for where in ("", district.rsplit("-", 1)[-1], re.sub(r"^h:[a-z]+-", "", district)) if (hit := BY.get((name, office, where)))), None)
    if "name" in h.get("unsure", []) or re.match(r"(nepo[tț]|fii|frați|moștenitor|clironom)", h["text"], re.I): return {}
    for k in h.get("kin", []):
        if k.get("as") in ("son", "wife") and k.get("of") and (hit := by(f"{k['as']} of {k['of'].removeprefix('răp. ')}")): return joined(h, *hit)
    for o in h.get("office", []):
        if hit := by("wife of " * ("wife" in o) + o["name"]): return joined(h, *hit)
    for title in h.get("title", []):
        if hit := by(title): return joined(h, *hit)
    if not h.get("office") and not h.get("title") and (hit := by("")): return joined(h, *hit)
    return {}


def joined(h, r, sure): return {"holder": r["id"], **({} if sure else {"unsure": [*h.get("unsure", []), "holder"]})}


def entities(used): return [{"id": r["id"], "type": "person", "names": [{"name": r["name"], "lang": "ro"}], "note": r["note"], **({"was": r["was"].split("|")} if r["was"] else {})} for r in ROWS if r["id"] in used]


KIN = list(csv.DictReader(open(Path(__file__).parent / "tables/kin.csv", encoding="utf-8")))
KIN_SOURCES = {"ghika.net": {"title": "Famille Ghika: arbre généalogique, Mona & Florian Budu-Ghyka, 2022", "url": "https://ghika.net/", "licence": "facts, cited"}}


def kin():
    """The relations between holders: `person` is the brother, nephew … `of` the other. Only between two who are both holders: this is no genealogy."""
    return [{"claim": "kin", "person": r["person"], "is": r["is"], "of": r["of"], "src": ["ghika.net"], "url": KIN_SOURCES["ghika.net"]["url"] + r["page"], "note": r["reason"], **({"unsure": True} if r["unsure"] else {})} for r in KIN]
