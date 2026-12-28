"""The split of a cell into holders. The names are mostly invented, so that a correction of the table changes no test."""
import csv, re, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "builders")]
import kinds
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

    def test_unsure_is_said(self):
        for text, what in [("Ion și Radu Plopeanu", "surname"), ("m-rea Pasărea și Plumbuita", "type"), ("polcovnic", "no name"), ("biv vel Radu Plopeanu", "office")]:
            self.assertIn(what, [u for h in split(text)["holders"] for u in h.get("unsure", [])], text)
        self.assertNotIn("unsure", split("popa Stan, Radu Plopeanu")["holders"][0])
        self.assertEqual(split("wjhx")["rest"], ["wjhx"])


class Table(unittest.TestCase):
    cells = [r["owner_as_printed"] for r in csv.DictReader((ROOT / "data/1831/holdings.csv").read_text(encoding="utf-8").splitlines()) if r["owner_as_printed"]]

    def test_nothing_is_added_and_no_name_is_dropped(self):
        for text in self.cells:
            s = split(text); left = text
            for h in s["holders"]: self.assertIn(h["text"], text)
            for x in [x for h in s["holders"] for x in (h["text"], *h.get("with", []), *h.get("said", []), *h.get("land", []))] + s.get("rest", []): left = left.replace(x, " ", 1)
            self.assertIsNone(re.search(r"[A-Z]\w\w", kinds.fold(left)), (text, left))

    def test_no_name_is_dropped_inside_a_holder(self):
        words = lambda x: {w for v in (x.values() if isinstance(x, dict) else x) for w in ([v] if isinstance(v, str) else words(v) if isinstance(v, (dict, list)) else [])}
        for text in self.cells:
            for h in split(text)["holders"]:
                if h["type"] not in ("person", "house"): continue
                said = " ".join(words({k: v for k, v in h.items() if k != "text"})); office = r"^(?:Biv|Vel|D-?\w*)$|^" + "|^".join(p.pattern for _, p in OFFICES)
                lost = [w for w in re.findall(r"[^\W\d_][\w-]{2,}", h["text"]) if w[0].isupper() and w not in said and not re.match(office, kinds.fold(w), re.I)]
                self.assertFalse(lost, (text, h))

    def test_the_holders_have_the_kinds_of_the_row(self):
        for text in self.cells:
            row = kinds.read(text); row = {*row.get("of", [row["kind"]])} - {"unclear"}; each = {h["kind"] for h in split(text)["holders"] if "kind" in h}
            self.assertTrue(each == row or "mixed" in each and each - {"mixed"} <= row, (text, row, each))


if __name__ == "__main__": unittest.main()
