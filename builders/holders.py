"""The words about the holders, split into holders: who, with which office, kin of whom, holding with whom.   See docs/data-format.md.

It reads one cell of the census and joins nobody: each holder is a mention in one row. Every `text` is a piece of the cell, letter for letter.
What the rules cannot place goes into `rest`, and a doubtful split says so in `unsure`; nothing is dropped or guessed in silence."""
import csv, re
from pathlib import Path
from kinds import LAND, cuts, find, fold

OFFICES = [(r["office"], re.compile(rf"(?:{r['pattern']})")) for r in csv.DictReader(open(Path(__file__).parent / "tables/offices.csv", encoding="utf-8"))]
NUMBERS = {w: n for n, w in enumerate("un doi trei patru cinci sase sapte opt noua zece unsprezece doisprezece treisprezece paisprezece cincisprezece saisprezece saptesprezece".split(), 1)} | {"unu": 1, "doua": 2, "douazeci": 20}
# words before a holder that are not part of him: "parte stăpânită de", "însă", "și iarăși de-a valma"
LEAD = re.compile(r"(?:i\b(?= )|[\s\d()!?*'\"<>/\\|=-]+(?=\D)|(?:se |sa |si )?(?:stapanit[ae]?|stapan(?:este|esc)|stapanind|impartit[ae]|mostenit[ae])\b|de-a[ -]valma\b|devalma\b|(?:Pe |o |alta |cealalta )?part(?:e|ea|i|ile)\b(?! megies)|"
                  r"(?:si|de|din|cu|pe|la|iar|insa|anume|adica|precum|tot|toti|iarasi|impreuna|osebit|numai|moduri?)\b(?!-)|mosi[ea]\b(?= (?:se )?stapan| de | pe |$)|mosia (?:lui\b|(?=d-lui|biv\b|vel\b|[a-z]+(?:ului|esei|esii)\b))|cumparatoare de\b|clacasi sezatori\b|trupul de mosie al\b|acum au vandut-o\b|ai?\b(?= (?:lui |rap\b|casii |(?:biv |vel |vtori |treti )*[A-Za-z]+(?:ului|sei|rului)\b)))\s*")
HOUSE = re.compile(r"cas(?:a|ei|ii)\b(?: lui\b)?\s*")
LATE = re.compile(r"rap(?:osat\w*|\.|\b)\s*")
TITLE = re.compile(r"(?:popa|preotul?|proto?pop(?:ul|ului)?|diacon(?:ul?|ului)?|parintele|egumenul|eclisiarhul?|do[hf]tor(?:ul|u|ului|oaia)?|dascalul?|gramaticul?|cocoana|jupaneasa|vaduva|chir|cinstitul|negutatorul|dragoman(?:ul?|ului)?|condicarul?|starostea|d-lui|d-ei|d-na|d-lor|dumisale|excelenta sa|mos|unchiasu?|holteiul|mazal[ui]?)\b\.?\s*")
CLERGY = ("pop", "preot", "protopop", "potrapop", "diacon", "parintele", "egumen", "eclisiarh")
KIN = [("son", r"sin|san|fiul|feciorul?|feciori ai"), ("daughter", r"fata|fiica"), ("son-in-law", r"zet|ginere\w*"), ("grandson", r"vnuc"), ("nephew", r"nepot\w*|nepoata"), ("brother", r"brat|frate-sau|frati-sau|fratele"), ("sister", r"sora|soru-sa"),
       ("wife", r"sotia|sotie"), ("in-law", r"cumnat\w*"), ("cousin", r"varul"), ("heirs", r"clironomii|mostenitorii")]
KIN_AT = re.compile(r"\b(?:" + "|".join(f"(?P<k{i}>{p})" for i, (_, p) in enumerate(KIN)) + r")\b(?:-sau|-sa)?\s*(?P<ego>ego|lor|sau|sa|d-sale|dumisale)?\s*(?:a?l? ?lui\b)?\s*")
WIFE = re.compile(r"(?:eas[aei]|es(?:ei|ii)|oai?a)$")
WITH = re.compile(r"(?:cu |si |ai )*(?:(?:alti[iu]?|ceilalti|cativa|cei|mai|multi|toti|\d+)\b ?)*(?:cetasi|cetatii|partas|frati|devalmas|tovaras|ai (?:sai|lui|lor|ei|dumisale|d-sale)|fii\b|fiii|nepotii|copiii|l[oa]cuitor|locuri infundate|oameni|surugii|(?:brat|sin) ego$|fratii?-sau$|soru-sa$|megiesi ai|$)")
NAME = r"[A-Z][\w'-]*"
ELLIPSIS = re.compile(rf"({NAME}(?: (?:(?:de|din|lui) )?{NAME})*),? (?:stapanit[ae] )?(?:de-a valma )?(?:de|al?e?)\s+(?=[a-z])")     # "iar Vlădița de popa Radu"
SOLD = re.compile(r"s-au stapanit de (?=.* acum au vandut-o )")                          # who held it until he sold it: not a holder of 1831
NEXT = re.compile(rf"{NAME} (?:{NAME}(?:escu|eanu|anu)l?) (?={NAME} {NAME}$)")              # Tănase Râioșanu | Dincă Cioflan: a line of the book ends here, without a mark
PLURAL = re.compile(r"(?:esti|estile|encele|estii|enii?|anii?|eii|asti|astii|iii?|ovii|oii|iceni)$")
PLACE = re.compile(r"\s*\b(?:ot|din(?: (?:sud|satul|orasul))?|de la(?: sud)?|sud)\b\.? .*$")


def shares(words):
    """trei moși și jumătate → 3.5; None if the number is not read."""
    n = next((int(w) if w.isdigit() else NUMBERS[w] for w in re.findall(r"(\w+)(?: i)? (?=m[a-z]*o[a-z]*s)", words) if w.isdigit() or w in NUMBERS), None)
    return n + 0.5 if n and "jumatate" in words else n


def office(words):
    """biv vel clucer za arie → { name, grade, former }. A wife has her husband's."""
    plain = re.sub(r" ?\(\?\)", "", fold(words).lower()); core = re.sub(r"^(?:(?:biv|vel|treti|vtori|stab)\b\.? ?)+", "", plain)
    out = {"name": next((o for o, p in OFFICES if p.match(core)), None)}
    if g := re.search(r"\b(vel|vtori|treti)\b", plain): out["grade"] = g[1]
    if re.match(r"(?:\w+ )?biv\b", plain): out["former"] = True
    if WIFE.search(core): out["wife"] = True
    return {k: v for k, v in out.items() if v}


def person(text, plain, found, start, end):
    """One person or house in text[start:end]."""
    out, at = {"text": text[start:end], "type": "person"}, start
    if m := HOUSE.match(plain, at, end): out["type"] = "house"; at = m.end()
    if m := LATE.match(plain, at, end): out["late"] = True; at = m.end()
    kin = next((m for m in KIN_AT.finditer(plain, at, end)), None)
    of = re.compile(r"\s(ai?|al)\s+(?=(?:(?:lui|biv|vel|treti|vtori|rap\.|raposatului) )*(?:[a-z]+(?:ului|lui|sei)\b|lui [A-Z])|rap\. )").search(plain, at, end)      # Tița a postelnicului Ion, Manda a răp. aga Rasti
    if of and (not kin or of.start() < kin.start()): kin = None; out["kin"] = [{"as": "of", "of": text[of.end():end].strip()}]; main = (at, of.start())
    elif kin:
        what = next(KIN[int(k[1:])][0] for k, v in kin.groupdict().items() if k != "ego" and v); rest = text[kin.end():end].strip()
        if kin.start() == at or not text[at:kin.start()].strip():       # "brat ego Dumitrache": he is the brother; "soția lui Ion": she is named only by him
            if kin["ego"] or what in ("brother", "sister", "cousin", "in-law", "nephew"): out["kin"] = [{"as": what, "to": "previous"}]; main = (kin.end(), end)
            else: out["kin"] = [{"as": what, "of": rest}]; main = (at, at)
        else: out["kin"] = [{"as": what, **({"of": rest} if rest and not kin["ego"] else {"to": "previous"})}]; main = (at, kin.start())
    else: main = (at, end)
    name = plain[main[0]:main[1]]; keep = [True] * len(name)
    offices = [f for f in found if main[0] <= f[0] < main[1] and f[2] in ("rank", "arms", "title", "princely")]
    for a, b in zip(offices[:-1], offices[1:]):                             # biv vel (?) vistier, biv vel căpitan: one office
        if (gap := re.match(r"(?: \(\?\))? ?$", plain[a[1]:b[0]])) and re.fullmatch(r"(?:biv|vel|vtori|treti| )+", plain[a[0]:a[1]].lower()) and "name" in office(plain[b[0]:b[1]]):
            offices[offices.index(a):offices.index(b) + 1] = [(a[0], *b[1:])]
            if "?" in gap[0]: out.setdefault("unsure", []).append("office")  # the editors ask whether it is read right
    for i, f in enumerate(offices):
        stop = f[1]
        if m := re.match(r" (?:za|da|de) (?:arie|\w+)", plain[stop:main[1]]): stop += m.end()
        got = office(text[f[0]:stop])
        if got.get("name") in [o["name"] for o in out.get("office", [])]: pass       # domnul Alexandru Vodă
        elif got.get("name"): out.setdefault("office", []).append(got)
        elif re.search(r"\bsa$", plain[f[0]:f[1]], re.I): out.setdefault("title", []).append(text[f[0]:f[1]])
        elif "former" in got: out.setdefault("unsure", []).append("office")          # biv vel and nothing that can be read
        keep[f[0] - main[0]:stop - main[0]] = [False] * (stop - f[0])
    for m in TITLE.finditer(name):
        if keep[m.start()] and (m.start() == 0 or not name[m.start() - 1].isalnum()): out.setdefault("title", []).append(text[main[0] + m.start():main[0] + m.end()].strip()); keep[m.start():m.end()] = [False] * (m.end() - m.start())
    for m in LATE.finditer(name):
        if keep[m.start()] and (m.start() == 0 or not name[m.start() - 1].isalnum()): out["late"] = True; keep[m.start():m.end()] = [False] * (m.end() - m.start())
    left = "".join(c if k else " " for c, k in zip(text[main[0]:main[1]], keep))
    if m := PLACE.search(fold(left)): out["from"] = left[m.start():].strip(); left = left[:m.start()]
    left = " ".join(re.sub(r"\(\W*(?:sic|\d)?\W*\)|[()\"„”!?<>|\\/=*]", " ", left).split()).strip(" .,'-")
    if (m := re.search(r" (?:pe|are|partea|o parte|fara|prin|care|alaturea|impreuna|de-valma|numai)\b.*", fold(left))) and m.start() > 2: out["said"] = [left[m.start():].strip()]; left = left[:m.start()]
    if kin and kin["ego"] and rest and main[1] == kin.start():               # Ștefan brat ego Dobroneni; Ion brat ego Plopeanu
        if PLURAL.search(fold(rest)) and " " not in rest: out["family"] = rest
        else: out.setdefault("said", []).append(rest)
    if left: out["name"] = left
    words = [w for w in left.split() if w[0].isupper()]
    if not words and not out.get("kin"): out.setdefault("unsure", []).append("name" if left else "no name")
    elif len([w for w in words if fold(w).lower() != "hagi"]) > 3 or re.search(r"\d|\b[a-z]{1,2}\b", re.sub(r"\b(?:al|lui|de|cu|la|ai)\b", "", fold(left))): out.setdefault("unsure", []).append("name")
    return out


def land_at(plain, names, start):
    """Pârșcoveni a biv vel clucerului …, Coțofeanca de …, Argații pe moșia …, Gorganu megieșească: the land by its name, then its holder. → [the names' places], where the holder begins."""
    if not names: return None
    name = "(?:" + "|".join(re.escape(re.sub(r"ii$", "i", n)) for n in names) + ")i?"
    m = re.compile(rf"(?:mosia )?({name}(?:(?:, | si ){name})*)(?:,? (?:numai )?(?:pe mosia (?=[a-z])|de (?=[a-z]|{NAME} {NAME})|a[il]? (?:lui |(?=rap\b|m-rii |schitului |(?:biv |vel )*[a-z]+(?:ului|esei|esii)\b)))|,? (?=(?:mosi[ei]i? )?(?:megies|stapanit[ae] )))").match(plain, start)
    return m and ([(m.start(1) + x.start(), m.start(1) + x.end()) for x in re.finditer(name, m[1])], m.end())


def pieces(text, plain, found, rest):
    """The cell cut at its marks: [mark before, start, end], and a free peasants' phrase cut from the names on either side of it."""
    out, start, mark = [], 0, ""
    for m in [*cuts(rest), None]:
        end = m.start() if m else len(text); free = [f for f in found if start <= f[0] < end and f[2] == "free"]
        at = [start, end]
        if free:
            if (m1 := re.search(r"(?:\bp[ea]\b(?: \S+){0,3} ?|\((?:\S+ )?)$", plain[start:free[0][0]])) and re.search(rf"{NAME}", plain[start:start + m1.start()]): at.insert(1, start + m1.start())                # Stan | pe trei moși
            if m2 := re.compile(rf"(?:\s+(?:stapanit[ae]|de-a valma|impartit[ae]|numit[ae]))*\s+(?:de|a|ai)\s+(?=(?:casa|popa|preotul|diaconul?|cocoana|{NAME})\b|$)").match(plain, free[-1][1], end):
                if m2.end() < end: at.insert(-1, m2.end())                     # moșie megieșească stăpânită de | Ioan al Ghinii
            elif (f := next((f for f in found if free[-1][1] < f[0] < end and f[2] != "free"), None)) and re.search(r"\b(?:de|a) $", plain[free[-1][1]:f[0]]): at.insert(-1, f[0])
        for a in at[:-1]:                                                      # two names with an office each, and no mark between them
            b = at[at.index(a) + 1]
            for f in found:
                if a < f[0] < b and f[2] in ("rank", "arms") and re.search(rf"{NAME} {NAME} $", plain[a:f[0]]) and re.match(rf"\S*(?: za \w+)? {NAME} {NAME}", plain[f[1] - 1:b]) and not KIN_AT.search(plain, a, f[0]): at.insert(-1, f[0])
            if d := re.search(rf"{NAME} {NAME} (?=d-lui {NAME})", plain[a:b]): at.insert(-1, a + d.end())
            if d := NEXT.search(plain, a, b): at.insert(-1, d.end())
        at = sorted(set(at))
        for k, (a, b) in enumerate(zip(at, at[1:])): out.append([mark if k == 0 else "|", a, b])
        if m: start, mark = m.end(), m[0]
    return out


def split(text, names=(), hand=None):
    """The fields of the claim `holders`: holders, and rest, the words that were not placed. `before`: who had sold it by then.
    `names`: of the estates and villages of the row, to tell land from people. `hand`: [start, end, land] of each piece, where a person cut the cell (splits.py)."""
    names = [*names, *(n.replace(a, b) for n in names for a, b in (("de Jos", "de Sus"), ("de Sus", "de Jos")))]
    names = sorted({fold(n).strip() for name in names for n in re.split(r" și |, ", name) if len(n) > 3}, key=len, reverse=True)
    plain, (found, rest) = fold(text), find(text)
    lands = [(m.end(), [n for n in re.findall(rf"{NAME}(?: (?:(?:de|din|lui) )?{NAME})*", plain[m.start():m.end()])], m.start()) for m in LAND.finditer(rest) if "\0" not in m[0]]
    lands = [(end, [text[start:end][m.start():m.end()] for m in re.finditer(rf"{NAME}(?: (?:(?:de|din|lui) )?{NAME})*", plain[start:end])]) for end, _, start in lands]
    out, left, sold, land, landing, carry, skip = [], [], [], [], False, None, 0
    free_list, since = False, 0                                                # names after "trei moși:" are its members; `since`: the holders after the last one of another kind
    cut = pieces(text, plain, found, rest)
    if hand is not None:
        lands, cut, at = [], [], 0
        for a, b, own in [*hand, (len(text), len(text), None)]:
            gap = text[at:a]; marks = re.findall(r"[;,:.]|\b(?:si|cu|iar)\b", plain[at:a])
            for n in {x for h in hand for x in h[2] or []}: gap = gap.replace(n, "")
            if re.search(r"[A-Z]\w\w", fold(gap)): left.append(text[at:a].strip(" .,;"))       # words that are about no holder
            if own is not None or a < b: cut.append([marks[-1] if marks else "|" if at else "", a, b])
            at = b
    for n, (mark, start, end) in enumerate(cut):
        for e, own in lands:                                                   # the land comes first, its holders after it
            if start < e <= end: land, start, landing = own, e, False
        if carry is not None: start, carry = carry, None
        start = max(start, skip)
        while start < end and (m := LEAD.match(plain, start, end)) and m.end() > start: start = m.end()
        if hand is not None: land = hand[n][2]
        if m := SOLD.match(plain[start:]): sold.append(person(text, plain, found, start + m.end(), start + len(plain[start:end].rstrip()))); continue
        people = mark == "si" and out and out[-1]["type"] == "free" and "name" in out[-1] and re.search(r"\bmosn\w+ \S+$", fold(out[-1]["text"]))      # moșnenilor Colțești și Cărăimănești, stăpânită de …
        if not people and hand is None and (at := land_at(plain, names, start)):
            land, start, landing = (land if landing else []) + [text[a:b] for a, b in at[0]], at[1], False
            if start >= end: skip = start; continue
            while start < end and (m := LEAD.match(plain, start, end)) and m.end() > start: start = m.end()
        elif hand is None and (m := ELLIPSIS.match(plain, start, end)) and (mark in ("iar", ";") or mark in (".", ",", "si") and lands) and not re.match(r"\s*al?e? ", plain[m.end(1):m.end()] if not lands else ""):
            land = (land if landing else []) + [text[m.start(1):m.end(1)]]; start, landing = m.end(), False
            while (m := LEAD.match(plain, start, end)) and m.end() > start: start = m.end()
        while start < end and plain[end - 1] in " .,;:'\"-|": end -= 1
        if (m := re.search(r"\s*[,.]?\s*(?:stapanit[ae]\s*)?(?:cu stapanire\s*)?\bde-a valma(?: (?:cu|pe|de))?$", plain[start:end])) and m.start() > 0: end = start + m.start()
        if m := re.match(rf"mosi(?:a|ile) ({NAME}(?: (?:si )?{NAME})*) de (?=\S)", plain[start:end]): land = [text[start:end][m.start(1):m.end(1)]]; start += m.end()      # moșia Greci de boierii Comești
        listing = re.search(r"(?: stapanit[ae])?(?: de-a valma)? (?:de|ai?)$", plain[start:end])                  # "parte megieșească stăpânită de": the names follow
        if listing and listing.start() > 0: end = start + listing.start()
        end = start + len(re.sub(r" impartit[ae] in \w+$", "", plain[start:end]))
        if start >= end: continue
        if re.match(r"cas(?:a|ei)(?: lui)?(?: rap\w*)?$", plain[start:end]): carry = start; continue                # casa răposat. paharnic Gh. Bengescu
        if text[end:end + 2] == ". " and re.match(NAME, plain[end + 2:]) and any((f[0], f[1]) == (start, end) and f[2] == "rank" for f in found): carry = start; continue      # comis. Grigore
        if out and re.match(r"(?:Sus|Jos|Mijloc)$", plain[start:end]): out[-1]["text"] = text[text.rindex(out[-1]["text"], 0, start):end]; continue      # Sibiceni de Sus și de Jos
        here = [f for f in found if start <= f[0] < end]
        if not here and (m := re.match(rf"mosi(a|e|ile)\s+({NAME}(?: {NAME})*)$", plain[start:end])): land = [text[start:end][m.start(2):m.end(2)]]; landing = m[1] == "ile"; continue
        if landing and not here and re.match(rf"{NAME}$", plain[start:end]): land = [*land, text[start:end]]; continue
        landing = False
        if re.match(r"ce (?:este|sunt|sta|se|tine)\b", plain[start:end]): left.append(text[start:end]); continue
        words = plain[start:end]
        rules = [f[2] for f in here]; first = rules[0] if rules else None
        if out and re.match(r"(?:o )?jumatate\b|doi mici|un mos mic", words) and out[-1]["type"] == "free" and "shares" in out[-1] and mark == "si":
            if "jumatate" in words: out[-1]["shares"] = int(out[-1]["shares"]) + 0.5
            out[-1]["text"] = text[text.rindex(out[-1]["text"], 0, start):end]; continue
        if out and out[-1]["type"] == "free" and not {"shares", "name"} & {*out[-1]} and mark in (",", ".", ":", "|") and first == "free" and re.match(r"(?:\S+ ){0,2}mosi(?: mari)?$", words):       # moșneni, pe patru moși
            if n := shares(words): out[-1]["shares"] = n
            out[-1]["text"] = text[text.rindex(out[-1]["text"], 0, start):end]; free_list = text[end:].lstrip()[:1] in (":", ",", ".", ""); continue
        if out and not here and out[-1]["type"] in ("free", "family", "others") and "name" in out[-1] and re.match(r"[A-Z][a-z]*(?:esti|eni|ani|oii?|i)$", words):       # moșnenii Tărculești și Murfulești
            out.append({"text": text[start:end], "type": out[-1]["type"], "name": text[start:end], **({"kind": out[-1]["kind"]} if "kind" in out[-1] else {}), **({"land": land} if land else {})}); since = len(out); continue
        if out and not here and out[-1]["type"] == "free" and mark == "si" and re.match(r"[A-Z][a-z]+(?:esti|eni)$", words) and re.search(r"(?:esti|eni)$", fold(out[-1]["text"])):       # doi moși Stâlpeni și Balotești
            out.append({"text": text[start:end], "type": "free", "name": text[start:end], "kind": "free", "unsure": ["type"]}); since = len(out); continue
        if not here and (m := re.match(rf"(frati[ie]?|partasii) ({NAME})$", words)): out.append({"text": text[start:end], "type": "family" if m[1] != "partasii" else "others", "name": text[start:end][m.start(2):]}); continue
        if not here and not re.match(NAME, words) and re.search(r"\b(?:l[ao]cuitori|salasluitori|bulgarii)|\bsinesti$", words) and not out: out.append({"text": text[start:end], "type": "others"}); continue
        if not here and WITH.match(words) and not re.match(NAME, words):       # cu cetașii săi, și alți părtași
            if out: out[-1].setdefault("with", []).append(text[start:end])
            else: out.append({"text": text[start:end], "type": "others"})
            continue
        if first in ("church", "state", "institution") and not (first == "church" and HOUSE.match(words)):
            f = here[0]; h = {"text": text[start:end], "type": first}
            if first == "church":
                h["name"] = " ".join(text[f[0]:max(f[4], f[1])].split()).strip(" .,"); tail = plain[f[4]:end]
                if m := re.match(r" ?\[([^\]]+)\]", text[f[4]:end]): h["name"] += " " + m[1]; tail = tail[m.end():]           # Episcopia [Buzăului]: the editor's word
                if m := re.match(r" (?:al|ai) (?=\S)|(?: ce este)?,? metoh\w* (?:al )?(?=\S)", tail): h["under"] = text[f[4] + m.end():end]
                elif m := PLACE.search(tail): h["from"] = text[f[4] + m.start():end].strip(" .,")
        elif "free" in rules and not (first in ("rank", "arms", "boieri", "title", "princely") and re.search(NAME, plain[here[0][1]:here[rules.index("free")][0]])):
            h = {"text": text[start:end], "type": "free"}
            if n := shares(words.lower()): h["shares"] = n
            last = max(f[1] for f in here if f[2] == "free"); named = re.match(rf"\s+((?=\w\w\w){NAME}(?: {NAME})*)", plain[last:end])
            if named and not re.search(r"mosi$", plain[:last]): h["name"] = text[last:end][named.start(1):named.end(1)]
        elif first == "boieri":
            f = here[0]; one = re.match(r"\w+(?:as|er|asul|erul)\b", plain[f[0]:]) and not re.match(r"boieri", plain[f[0]:f[1]]) or re.match(r"boiern?i?e?r?a[ns]\w*(?<!i)\b", plain[f[0]:f[1]])
            if re.match(r"\w+\s*(?:de\s*:?\s*neam)?\W*$", plain[f[0]:end]):    # Ion Popescu, boierinaș de neam
                before = text[start:f[0]].strip(" ,.")
                if before and re.search(NAME, fold(before)): h = person(text, plain, found, start, start + len(text[start:f[0]].rstrip(" ,."))); h["text"] = text[start:end]; h["kind"] = "boyar"
                elif out and out[-1]["type"] in ("person", "house"):
                    for o in out[-1:] if one else [o for o in out[since:] if o["type"] in ("person", "house")]: o["kind"] = "boyar"
                    out[-1].setdefault("said", []).append(text[start:end]); continue
                else: h = {"text": text[start:end], "type": "family", "unsure": ["no name"]}
            else: h = {"text": text[start:end], "type": "family", "name": text[f[1]:end].strip(" ,.")}
        elif (m := re.match(r"(?:fiii|feciorii?) (?:ai )?(?:lui )?(?=\S)", words)) and not re.match(r"(?:fiii|feciorii?) (?:sai|lor|lui$|ei)", words) and out and out[-1]["type"] == "person":      # Nicolae și Barbu, feciori ai lui Ion
            run = [out[-1]]
            for o in reversed(out[:-1]):
                if o["type"] == "person" and len(o.get("name", "").split()) == 1 and "kin" not in o: run.append(o)
                else: break
            for o in run:
                o.setdefault("kin", []).append({"as": "son", "of": text[start + m.end():end]})
                if len({f[3] for f in here}) == 1: o["kind"] = here[0][3]
            out[-1].setdefault("said", []).append(text[start:end]); continue
        elif re.search(NAME, PLACE.sub("", words)) or here: h = person(text, plain, found, start, end)
        else: left.append(text[start:end]); continue
        kinds = {f[3] for f in here} - {"unclear"}
        if len(kinds) == 1: h["kind"] = kinds.pop()
        elif len(kinds) > 1: h["kind"] = "mixed"; h.setdefault("unsure", []).append("kinds")
        if land: h["land"] = land
        if h["type"] == "free":
            lead = plain[:start].rstrip()
            if re.match(r"(?:mosi[ea]|parte[a]?)\b", words) and not lead.endswith(" pe"): pass              # X. moșie megieșească: another holder's land
            elif lead.endswith((" pe", " pa", " alti", ",", ".")) or re.match(r"alti\b|ceilalti\b", words) or re.search(r"[,.]$", lead):
                for o in out[since:]:
                    if o["type"] in ("person", "house") and "kind" not in o: o["kind"] = "free"; o["member"] = True
            out.append(h); since = len(out); free_list = text[end:].lstrip()[:1] in (":", ",", ".", "") or bool(listing)
            continue
        if free_list and h["type"] in ("person", "house") and "kind" not in h: h["kind"] = "free"; h["member"] = True
        elif "kind" in h: free_list = False; since = len(out) + 1
        elif mark in ("si", "cu") and since == len(out): free_list = False
        if h["type"] == "person" and "name" not in h and "office" in h and mark == "," and out and out[-1]["type"] == "person" and "office" not in out[-1]:      # Ioniță Ralea, vtori vistier
            for k in ("office", "kin", "kind"):
                if k in h: out[-1][k] = h[k]
            out[-1].pop("member", 0); out[-1].setdefault("said", []).append(h["text"]); continue
        if h["type"] == "church" and re.match(r"metoh", words) and out and out[-1]["type"] == "church" and mark in (",", ".") and "under" not in out[-1]:      # schitul Seaca, metohul m-rii Cozia
            out[-1]["under"] = re.sub(r"^\S+\s+(?:al )?", "", h["text"]); out[-1].setdefault("said", []).append(h["text"]); continue
        if out and out[-1]["type"] == "church" and h["type"] == "person" and set(h) <= {"text", "type", "name", "land"} and " " not in h["name"] and not re.search(r"estii$", fold(h["name"])): h["unsure"] = ["type"]      # m-rea Pasărea și Plumbuita
        if h["type"] == "person" and set(h) <= {"text", "type", "name", "land"}:
            name = fold(h["name"])
            if re.match(r"[A-Z]\w+(?:estii?|enii)$", name): h["type"] = "family"                                # Dolățeștii
            elif re.match(r"(?:catun|sat|mosi)", name) or land and not re.search(r" (?!de )", name.replace(" de ", "\0")): h["unsure"] = ["type"]      # a name of land, or of a person?
        out.append(h)
    if land and hand is None and not any(h.get("land") == land for h in out): left += land      # land whose holder was not found
    if hand is None and re.search(r"\bpart(?:ile|ea) de mosie [A-Z]", plain):                     # names of land and of people cannot be told apart here
        for h in out:
            if h["type"] == "person": h["unsure"] = [*h.get("unsure", []), "land"]
    if carry is not None: left.append(text[carry:].strip(" .,;"))
    # one surname for several: "Costache și Alecu Plopeștii" is read; "Ion și Radu Plopeanu" is only asked. Not of a priest, of "Ion logofăt", or of one with a surname
    whole = lambda o: re.match(r"(?:popa|preot\w*) ", fold(o["text"]).lower()) or re.search(r"(?:escu|eanu)l?$", fold(o["name"])) or o.get("office") and re.match(re.escape(o["name"]) + " ", o["text"])
    for i, h in enumerate(out[1:], 1):
        full = h.get("name", "").split()
        if h["type"] != "person" or len(full) < 2 or h.get("member"): continue
        run = []
        for o in reversed(out[:i]):
            if o["type"] == "person" and len(o.get("name", "").split()) == 1 and not o.get("member") and not o.get("kin") and o.get("land") == h.get("land"): run.append(o)
            else: break
        if not run: continue
        if PLURAL.search(fold(full[-1])):
            for o in [h, *run]:
                o["family"] = full[-1]
                if o.get("unsure") == ["type"]: del o["unsure"]              # he shares a surname, so he is a person
        elif re.search(re.escape(run[0]["text"]) + r"\s+(?:și|si|i)\s+" + re.escape(h["text"]), text) and not whole(run[0]): run[0].setdefault("unsure", []).append("surname")
    return {"holders": out, **({"before": sold} if sold else {}), **({"rest": left} if left else {})}
