"""The joins of monasteries and churches, in builders/tables/churches.csv."""
import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "builders")]
import churches, splits
from holders import split

def who(text, county="ilfov"): return [churches.find(h, "h:plasa-x-" + county) for h in split(text)["holders"]]


class Churches(unittest.TestCase):
    def test_one_house_under_its_spellings(self):
        for house, texts in {"dealu": ["m-rea Dealu", "m-rea Dealul", "m-rca Dealului"], "tismana": ["m-rea Tizmana", "mn-rea Tismana"], "sf-ioan-focsani": ["m-rea Sf. Ioan ot Focșani", "m-rea Sf.loan ot Focșani"],
                             "dudu": ["biserica Dudu ot Craiova", "bis. Maicii Precistii ot Dudu din Craiova"], "arges-episcopia": ["Episcopia Argeș", "Episcopiei Argeșului"]}.items():
            for t in texts: self.assertEqual(who(t), [{"holder": "o:inst-" + house}], t)

    def test_the_same_name_is_not_always_the_same_house(self):
        self.assertNotEqual(who("schitul Crasna", "gorj"), who("schitul Crasna", "sacuieni"))
        self.assertNotEqual(who("m-rea Râmnic", "sarat"), who("Episcopia Râmnic", "sarat"))
        self.assertEqual(who("Mitropolia"), who("Mitropolia ot Târgoviște"))

    def test_doubt_is_said_and_a_guess_is_not_made(self):
        self.assertEqual(who("m-rea Orezul", "arges"), [{"holder": "o:inst-horezu", "unsure": ["holder"]}])
        self.assertEqual(who("m-rea Sf. Gheorghe și m-rea Necunoscuta"), [{}, {}])

    def test_a_misread_name_is_joined_with_a_doubt(self):
        self.assertEqual(who("schitul Cârciu", "sacuieni"), [{"holder": "o:inst-carnu", "unsure": ["holder"]}])
        self.assertEqual(who("schitul Cârnul", "sacuieni"), [{"holder": "o:inst-carnu"}])

    def test_a_dependency_is_one_holder(self):
        [h] = split("schitul Seaca, metohul m-rii Cozia")["holders"]
        self.assertEqual((h["name"], h["under"]), ("schitul Seaca", "m-rii Cozia"))

    def test_the_table(self):
        ids = [r["id"] for r in churches.ROWS if r["id"]]
        self.assertEqual(len(ids), len(set(ids)))
        for r in churches.ROWS:
            self.assertTrue(r["id"] or r["note"], r)
            self.assertTrue(not r["unsure"] or r["note"], r)                    # a doubt has its reason
            for k, _ in r["unsure_keys"]: self.assertIn(k, [f for f, _ in churches.forms(r["forms"])], r)

    def test_every_row_is_used_and_most_churches_are_joined(self):
        found, all_ = [], 0
        for r in csv.DictReader((ROOT / "data/1831/holdings.csv").read_text(encoding="utf-8").splitlines()):
            for h in splits.read(r)["holders"]:
                if h["type"] == "church": all_ += 1; found.append(churches.find(h, r["district"]).get("holder"))
        self.assertEqual({r["id"] for r in churches.ROWS if r["id"]}, set(filter(None, found)))
        self.assertLess(found.count(None), all_ * 0.02)


if __name__ == "__main__": unittest.main()
