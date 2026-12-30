"""The split of a cell into holders. The names are mostly invented, so that a correction of the table changes no test."""
import csv, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "builders")]
import kinds, splits
from holders import OFFICES, split

def short(text, *keys): return [tuple(h.get(k) for k in keys) for h in split(text)["holders"]]


class Split(unittest.TestCase):
    def test_offices(self):
        a, b = split("biv vel clucer za arie Radu Plopeanu și clucereasa Anica Plopeanca")["holders"]
        self.assertEqual((a["name"], a["office"]), ("Radu Plopeanu", [{"name": "clucer", "grade": "vel", "former": True}]))
        self.assertEqual((b["name"], b["office"]), ("Anica Plopeanca", [{"name": "clucer", "wife": True}]))

    def test_kin(self):
        a, b, c = split("Radu sin popa Ion, Stan brat ego și casa răp. Matei Plopeanu cu frații lui")["holders"]
        self.assertEqual((a["name"], a["kin"]), ("Radu", [{"as": "son", "of": "popa Ion"}]))
        self.assertEqual((b["name"], b["kin"]), ("Stan", [{"as": "brother", "to": "previous"}]))
        self.assertEqual((c["type"], c["late"], c["name"], c["with"]), ("house", True, "Matei Plopeanu", ["frații lui"]))
        self.assertEqual(short("Nicolae și Barbu, feciori ai șetrarului Plopeanu", "name", "kind"), [("Nicolae", "boyar"), ("Barbu", "boyar")])

    def test_a_point_ends_a_holder_but_not_an_abbreviation(self):
        self.assertEqual(short("m-rea Bistrița. m-rea Sf. Gheorghe. ban Gr. Plopeanu", "name"), [("m-rea Bistrița",), ("m-rea Sf. Gheorghe",), ("Gr. Plopeanu",)])

    def test_free_peasants(self):
        self.assertEqual(short("trei moși și jumătate", "type", "shares"), [("free", 3.5)])
        self.assertEqual(short("moșie megieșească stăpânită de-a valma, pe patru moși", "type", "shares"), [("free", 4)])
        self.assertEqual(short("moșnenii Plopeni și Sălceni", "type", "name"), [("free", "Plopeni"), ("free", "Sălceni")])
        self.assertEqual(short("doi moși: Stan Lungu și Radu sin Ion", "name", "member"), [(None, None), ("Stan Lungu", True), ("Radu", True)])
        self.assertEqual(short("Stan Lungu și trei moși", "name", "member"), [("Stan Lungu", None), (None, None)])
        self.assertEqual(short("Anica Plopeanca. moșie megieșească", "name", "member"), [("Anica Plopeanca", None), (None, None)])

    def test_a_surname_in_the_plural_is_a_family(self):
        self.assertEqual(short("banul Plopeanu. Sălceștii și Stan Lungu", "type", "name"), [("person", "Plopeanu"), ("family", "Sălceștii"), ("person", "Stan Lungu")])

    def test_land(self):
        self.assertEqual(short("moșia Plopi stăpânită de m-rea Cozia, iar moșia Sălcii de boierii Plopeni", "name", "land"), [("m-rea Cozia", ["Plopi"]), ("Plopeni", ["Sălcii"])])

    def test_land_that_the_row_names(self):
        for text, want in [("Plopi a biv vel clucerului Radu Sălceanu, iar Sălcii de Stan Lungu", [("Radu Sălceanu", ["Plopi"]), ("Stan Lungu", ["Sălcii"])]), ("Plopi și Sălcii, stăpânite de banul Radu Lungu", [("Radu Lungu", ["Plopi", "Sălcii"])]),
                           ("Plopi megieșească, stăpânită de doi moși", [(None, ["Plopi"])])]:
            self.assertEqual([(h.get("name"), h.get("land")) for h in split(text, ["Plopi și Sălcii"])["holders"]], want)
        self.assertEqual(split("Tița a postelnicului Ion", ["Plopi"])["holders"][0]["name"], "Tița")

    def test_a_row_with_several_lands_keeps_all_their_names(self):
        cell = "moșia Plopeni a clucerului Radu Plopeanu, Strâmba megieșească, stăpânită de patru moși; iar Oaneasca, numai de stolnic"
        self.assertEqual([(h["type"], h["land"]) for h in split(cell, ["Plopeni, Strâmba și Oaneasca"])["holders"]], [("person", ["Plopeni"]), ("free", ["Strâmba"]), ("person", ["Oaneasca"])])

    def test_peasants_named_after_a_village_of_the_row_are_people(self):
        self.assertEqual([h.get("name") for h in split("moșie a moșnenilor Plopești și Ulmești, stăpânită de numiții", ["Ulmești"])["holders"]], ["Plopești", "Ulmești"])

    def test_the_editors_word_belongs_to_the_name(self):
        self.assertEqual(short("Episcopia [Buzăului], Radu Plopeanu", "name"), [("Episcopia Buzăului",), ("Radu Plopeanu",)])

    def test_holders_without_a_mark_between_them(self):
        self.assertEqual(short("comis Radu Plopeanu căminăreasa Anica Lungeanca", "name"), [("Radu Plopeanu",), ("Anica Lungeanca",)])
        self.assertEqual(short("sluger Radu Plopescu d-lui Stan Lungu", "name"), [("Radu Plopescu",), ("Stan Lungu",)])
        self.assertEqual(short("sluger Radu Plopeanu Stan Lungu", "name"), [("Radu Plopeanu",), ("Stan Lungu",)])
        self.assertEqual(short("Radu Plopeanu i vtori portar Stan", "name"), [("Radu Plopeanu",), ("Stan",)])
        self.assertEqual(short("comis. Radu Plopeanu", "name", "kind"), [("Radu Plopeanu", "boyar")])

    def test_one_who_sold_is_no_holder(self):
        s = split("s-au stăpânit de stolnic Radu Plopeanu și acum au vândut-o hatman Stan Lungu")
        self.assertEqual(([h["name"] for h in s["holders"]], [h["name"] for h in s["before"]]), (["Stan Lungu"], ["Radu Plopeanu"]))

    def test_two_words_for_one_office(self):
        a = split("biv vel (?) vistier Radu Plopeanu")["holders"][0]
        self.assertEqual((a["name"], a["office"], a["unsure"]), ("Radu Plopeanu", [{"name": "vistier", "grade": "vel", "former": True}], ["office"]))
        self.assertNotIn("unsure", split("biv vel căpitan za dorobanți Radu Plopeanu")["holders"][0])

    def test_whose_wife(self):
        a, b = split("Manda a răp. aga Plopeanu, a casii postelnicului Ion")["holders"]
        self.assertEqual((a["name"], a["kin"], "late" in a), ("Manda", [{"as": "of", "of": "răp. aga Plopeanu"}], False)); self.assertEqual((b["type"], b["name"]), ("house", "Ion"))

    def test_who_has_a_whole_name(self):
        for text in ("popa Radu și Stan Plopeanu", "Radu logofăt și Stan Plopeanu", "sluger Lungescu și Stan Plopeanu", "Marica și Bălașa Plopencele", "P. Plopeanu"):
            self.assertFalse([h for h in split(text)["holders"] if "unsure" in h], text)

    def test_by_hand(self):
        cell = "pe părțile de moșie Plopi și Sălcii: Radu Lungu cu alți moșneni; are și m-rea Cozia și Tismana"; row = {"id": "c1831:x", "owner_as_printed": cell, "estate": "", "villages": ""}
        self.assertIn("unsure", split(cell)["holders"][0])
        splits.ROWS["c1831:x"] = {"reading": "[Plopi; Sălcii] Radu Lungu | alți moșneni | [] m-rea Cozia | Tismana", "fields": "Tismana > type=church; name=m-rea Tismana; kind=church", "open": "", "why": "x"}
        try:
            got = splits.read(row)["holders"]
            self.assertEqual([(h["type"], h.get("name"), h.get("land")) for h in got], [("person", "Radu Lungu", ["Plopi", "Sălcii"]), ("free", None, ["Plopi", "Sălcii"]), ("church", "m-rea Cozia", None), ("church", "m-rea Tismana", None)])
            for k, v in {"reading": "Radu Scurtu", "fields": "Cozia > name=x", "open": "surname"}.items():       # the table and the cell must agree
                splits.ROWS["c1831:x"] = {"reading": "", "fields": "", "open": "", k: v}; self.assertRaises(SystemExit, splits.read, row)
        finally: del splits.ROWS["c1831:x"]

    def test_unsure_is_said(self):
        for text, what in [("Ion și Radu Plopeanu", "surname"), ("m-rea Pasărea și Plumbuita", "type"), ("polcovnic", "no name"), ("biv vel Radu Plopeanu", "office")]:
            self.assertIn(what, [u for h in split(text)["holders"] for u in h.get("unsure", [])], text)
        self.assertNotIn("unsure", split("popa Stan, Radu Plopeanu")["holders"][0])
        self.assertEqual(split("wjhx")["rest"], ["wjhx"])


class Table(unittest.TestCase):
    rows = {r["id"]: r for r in csv.DictReader((ROOT / "data/1831/holdings.csv").read_text(encoding="utf-8").splitlines()) if r["owner_as_printed"]}
    cells = [(r["owner_as_printed"], splits.read(r)) for r in rows.values()]

    def test_every_doubt_was_looked_at(self):
        """The rules are not sure of a row: then builders/tables/splits.csv says what a person found there."""
        for id_, (_, s) in zip(self.rows, self.cells):
            doubts = {u for h in s["holders"] for u in h.get("unsure", [])}
            self.assertEqual(doubts, set(filter(None, splits.ROWS[id_]["open"].split("; "))) if id_ in splits.ROWS else set(), id_)
        for id_, r in splits.ROWS.items(): self.assertIn(id_, self.rows); self.assertTrue(r["why"], id_)

    def test_nothing_is_added_and_no_name_is_dropped(self):
        for text, s in self.cells:
            left = text
            for h in s["holders"] + s.get("before", []): self.assertIn(h["text"], text)
            for x in [x for h in s["holders"] + s.get("before", []) for x in (h["text"], *h.get("with", []), *h.get("said", []), *h.get("land", []))] + s.get("rest", []): left = left.replace(x, " ", 1)
            self.assertIsNone(re.search(r"[A-Z]\w\w", kinds.fold(left)), (text, left))

    def test_no_name_is_dropped_inside_a_holder(self):
        words = lambda x: {w for v in (x.values() if isinstance(x, dict) else x) for w in ([v] if isinstance(v, str) else words(v) if isinstance(v, (dict, list)) else [])}
        for text, s in self.cells:
            for h in s["holders"]:
                if h["type"] not in ("person", "house"): continue
                said = " ".join(words({k: v for k, v in h.items() if k != "text"})); office = r"^(?:Biv|Vel|D-?\w*)$|^" + "|^".join(p.pattern for _, p in OFFICES)
                lost = [w for w in re.findall(r"[^\W\d_][\w-]{2,}", h["text"]) if w[0].isupper() and w not in said and not re.match(office, kinds.fold(w), re.I)]
                self.assertFalse(lost, (text, h))

    def test_the_holders_have_the_kinds_of_the_row(self):
        for text, s in self.cells:
            row = kinds.read(text); row = {*row.get("of", [row["kind"]])} - {"unclear"}; each = {h["kind"] for h in s["holders"] if "kind" in h}
            self.assertTrue(each == row or "mixed" in each and each - {"mixed"} <= row, (text, row, each))


if __name__ == "__main__": unittest.main()
