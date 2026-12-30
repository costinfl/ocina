"""What kind of holder do the words of the source tell? The rules are in builders/tables/kinds.csv, one row each, with an example and its limits.

A rule is a regular expression on the text without diacritics; capitals are kept, because they tell a surname from a rank. The rules are
tried from the top and each takes its words out, so that "m-rea Radu Vodă" is a monastery and not a prince. A name alone is no evidence."""
import csv, re, unicodedata
from pathlib import Path

RULES = [{**r, "find": re.compile(r["pattern"])} for r in csv.DictReader(open(Path(__file__).parent / "tables/kinds.csv", encoding="utf-8"))]
PRINTED = {"boierească": "boyar", "mănăstirească": "church", "megieșească": "free"}     # estate_kind of the census
KINDS = ["church", "boyar", "free", "state"]                                          # in this order in `of`
NAMED = re.compile(r"(?:(?:(?:\.| :)(?= (?:Sf|Gorgota)\b))? *-?(?:S[fl]\b\.?|sf[a-z]+\b|l(?:oan|on|ie|ord\w+)\b|De un Lemn\b|de Arama\b|de Munte\b|lui Enache\b|[A-Z][\w-]*|(?:\. )?[Vv]oda\b|cel\b|spitalului\b|schitului\b|noua\b|a(?= S[f])))*")     # the name after a church: Sf. Gheorghe Nou, Mihai Vodă
SPLIT = re.compile(r"[,;:]|\.(?='? )|\b(?:si|cu|iar)\b|(?<= )s(?= )|(?<= )i(?= (?!mosi|[^\w\0]|\0{1,5}(?!\0)))")
SHORT = re.compile(r"\b(?:Sf|sf|rap|post|Gh|Gr|Grig|Cost|Alex|sud|Al|d|C|D|G|I|N|P)$")          # a point after these ends no holder
LAND = re.compile(r"\bmosi(?:a|ile)\b(?:[^,;:.]|\.(?! mosi))*?(?=\bstapan|\bimpart|\bmosten|(?<!-)\bal?e?\b)")      # "moșiile A și B stăpânite de": names of land, not of holders
fold = lambda text: "".join(unicodedata.normalize("NFD", c)[0] for c in text)         # letter by letter, so that places in the text stay


def find(text):
    """The words that tell a kind: [start, end, rule, kind, end with the name], in the order of the text; and the text without them."""
    rest, found = fold(text), []
    for r in RULES:
        while m := r["find"].search(rest):
            end = m.end()
            if r["rule"] == "church": end = NAMED.match(rest, end).end()
            found.append([m.start(), m.end(), r["rule"], r["kind"], end])
            rest = rest[:m.start()] + "\0" * (end - m.start()) + rest[end:]
        if r["rule"] == "boieri" and re.match(r"[A-Z]", rest): rest = rest[0].lower() + rest[1:]      # a rank at the start of the cell has a capital
        rest = re.sub(r"(?<=\brap\. )[A-Z]", lambda c: c[0].lower(), rest)
    return sorted(found), rest


def cuts(rest):
    """Where one holder may end and the next begin: the marks between them, in the text without the words of find()."""
    rest = LAND.sub(lambda m: "\0" * len(m[0]), rest)
    return [m for m in SPLIT.finditer(rest) if not (m[0] == "." and SHORT.search(rest[:m.start()]))]


def others(text, found, rest):
    """Is there a holder without any word that tells the kind? Names around moșneni can be theirs: a list after "moșneni" or "trei moși:",
    the names before "pe trei moși", "și alți moșneni" or ", moșneni". In "Ion Popa și trei moși" the first is another holder."""
    plain, rest, marks = fold(text), LAND.sub(lambda m: "\0" * len(m[0]), rest), cuts(rest)
    unknown, before, theirs, start = 0, 0, False, 0              # holders without a word: in all, and since the last one of another kind
    for m in [*marks, None]:
        end = m.start() if m else len(rest)
        here = [f for f in found if start <= f[0] < end]
        if any(f[3] == "unclear" for f in here): return True
        if here:
            if here[0][2] == "free" and (re.search(r"\bp[ea] [\w -]*$|\balti $", plain[start:here[0][0]]) or re.search(r"[,.] *$", plain[:here[0][0]])): unknown -= before
            theirs, before = here[-1][2] == "free" and not (m and m[0] in ("si", "cu")), 0
        elif not theirs and re.search(r"\b[A-Z][a-z]{2}|\b(?:cetas|partas|locuitor|lacuitor)", rest[start:end]): unknown += 1; before += 1
        if m: start = m.end()
    return unknown > 0


def read(text):
    """The kind claim's own fields: kind, of (the kinds of a mixed one), partly, words, rule."""
    found, rest = find(text)
    kinds = [k for k in KINDS if any(f[3] == k for f in found)]
    pairs = list(dict.fromkeys((text[a:b], rule) for a, b, rule, *_ in found))
    out = {"kind": kinds[0] if len(kinds) == 1 else "mixed" if kinds else "unclear"}
    if len(kinds) > 1: out["of"] = kinds
    if kinds and others(text, found, rest): out["partly"] = True
    if pairs: out["words"], out["rule"] = [p[0] for p in pairs], [p[1] for p in pairs]
    return out


def printed(estate_kind):
    kinds = [k for k in KINDS if k in {PRINTED[w] for w in estate_kind.split("; ")}]
    return {"kind": kinds[0]} if len(kinds) == 1 else {"kind": "mixed", "of": kinds}
