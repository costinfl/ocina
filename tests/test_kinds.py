"""The rules that read the kind of holder. The names here are invented, from the published sample, or of well-known monasteries: no row of the whole table."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "builders"))
from kinds import RULES, printed, read

CASES = {
    # church, and the names after it
    "m-rea Mihai Vodă": "church", "m-rea Doamna Bălașa": "church", "schitul Plopeni și m-rea Sf. Gheorghe Nou": "church", "metohul Episcopiei Buzău": "church", "mn-rea Plopeni": "church",
    # a churchman, or a churchman's heirs, is not the church
    "popa Ion": "unclear", "clironomii mitropolitului Dionisie": "unclear",
    # ranks; also at the start of the cell, of the husband, abbreviated, or lost in the scan
    "biv vel ban Radu Plopeanu": "boyar", "Clucereasa Ana Plopeanca": "boyar", "casa răp. Medelnicer Radu Plopeanu": "boyar", "treti log. Radu Plopeanu": "boyar", "biv vel ... Radu Plopeanu": "boyar", "boierii Plopeni": "boyar",
    "Ana a postelnicului Radu": "boyar", "biv clucer za arie Radu Plopeanu": "boyar", "Măria sa Radu Vodă Plopeanu": "boyar", "baronul Radu Plopeanu": "boyar",
    # surnames and small servants are not ranks; a name alone is no evidence
    "Dinu Vornicescu": "unclear", "Dinu Pitaru": "unclear", "Radu postelnicelul": "unclear", "Barbu Văcărescu": "unclear", "cocoana Ana Plopeanca": "unclear", "d-lui Radu Plopeanu": "unclear", "": "unclear",
    # free peasants; the land (moșia, moșii) and heirs (moștenitori) are no evidence
    "trei moși": "free", "un moș mare": "free", "megiașii Plopeni": "free", "moșneni devălmași": "free", "moșteni de-a valma pe doi moși": "free", "meziași": "free",
    "moșia Plopeni": "unclear", "moșiile Plopeni și Ulmeni": "unclear", "moșie moștenită de Radu Plopeanu": "unclear", "moștenitorii lui Radu": "unclear",
    # the state holds; holding on three shares is not the state
    "Stăpânirea": "state", "moșneni cu stăpânire pe trei moși": "free",
    "Școalele Obștești": "unclear", "spitalul Plopeni": "unclear", "biserica spitalului Plopeni": "church",
}


class Kinds(unittest.TestCase):
    def test_cases(self):
        for text, kind in CASES.items():
            with self.subTest(text): self.assertEqual(read(text)["kind"], kind)

    def test_each_rule_has_an_example_that_only_it_explains(self):
        for r in RULES:
            with self.subTest(r["rule"]):
                got = read(r["example"]); self.assertEqual((got["kind"], set(got["rule"])), (r["kind"], {r["rule"]}))

    def test_mixed(self):
        got = read("m-rea Radu Vodă, serdarul Ion Plopeanu și trei moși")
        self.assertEqual((got["kind"], got["of"]), ("mixed", ["church", "boyar", "free"]))
        self.assertEqual(got["words"], ["m-rea", "serdarul", "moși"]); self.assertEqual(got["rule"], ["church", "rank", "free"])

    def test_partly(self):
        for text in ("slugerul Nicolae Blehan și Dumitrache Ranete", "Ion Plopeanu și trei moși", "m-rea Plopeni și Școalele Obștești", "serdarul Ion cu cetașii săi"): self.assertTrue(read(text).get("partly"), text)
        # the names are those of the free peasants themselves; "moșia Plopeni" is land and not a holder
        for text in ("trei moși: Ion Plopeanu, Radu Ulmeanu și Stan", "Ion Plopeanu, Radu Ulmeanu și Stan pe trei moși", "Ion Plopeanu, Radu și alți moșneni", "biv vel ban Barbu Văcărescu",
                     "moșia Plopeni stăpânită de serdarul Ion", "m-rea Sf. Gheorghe Nou", "biv vel hatman Alex. Plopeanu"): self.assertNotIn("partly", read(text), text)

    def test_the_sample_row_with_several_holders(self):
        got = read("preotul popa Damaschin, slugerul Nicolae Blehan, șetrar Dumitrache Sorescu și Dumitrache Ranete cu cetașii săi")
        self.assertEqual(got, {"kind": "boyar", "partly": True, "words": ["slugerul", "șetrar"], "rule": ["rank", "rank"]})

    def test_printed_kinds(self):
        self.assertEqual(printed("megieșească"), {"kind": "free"}); self.assertEqual(printed("boierească; megieșească"), {"kind": "mixed", "of": ["boyar", "free"]})


if __name__ == "__main__": unittest.main()
