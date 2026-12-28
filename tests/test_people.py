"""The joins of people, in builders/tables/people.csv."""
import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "builders")]
import people
from holders import split

def who(text): return [people.find(h).get("holder") for h in split(text)["holders"]]
GHICA = "o:pers-grigore-ghica-domn"


class People(unittest.TestCase):
    def test_one_prince_under_two_titles(self):
        for t in ["Măria sa Grigorie vodă Ghica", "domnul Grigore Vodă Ghica", "Grigore Ghica vodă", "cneazul Grigorie Ghica", "cneazul Grigore Ghica"]: self.assertEqual(who(t), [GHICA], t)

    def test_others_are_joined_to_nobody(self):
        for t in ["cneazul Grigorie Șuțu", "cneazul Ioan Caragea", "căminar Alecu Ghica", "Grigore Ghica", "banul Grigore Brâncoveanu", "nepoții cneazului Grigore Ghica"]: self.assertNotIn(GHICA, who(t), t)

    def test_the_table(self):
        used = {people.find(h).get("holder") for r in csv.DictReader((ROOT / "data/1831/holdings.csv").read_text(encoding="utf-8").splitlines()) for h in split(r["owner_as_printed"])["holders"]}
        self.assertEqual({r["id"] for r in people.ROWS}, used - {None})
        for r in people.ROWS: self.assertTrue(r["id"].startswith("o:pers-") and r["name"] and r["note"], r)


if __name__ == "__main__": unittest.main()
