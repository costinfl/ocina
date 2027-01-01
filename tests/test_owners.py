"""Who held an estate over time: data/owners/holdings.csv."""
import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "builders"))
import owners

ROW = {"estate": "o:1831-x-1", "part": "", "owner_as_printed": "Ion", "from": "1780?", "to": "?", "between": "", "how": "", "holder": "", "unsure": "", "src": "soare1942", "page": "24", "note": ""}


class Owners(unittest.TestCase):
    def test_years(self):
        c = owners.claim(ROW); self.assertEqual((c["from"], c["to"], c["unsure"]), ("1780", None, ["from", "to"]))
        c = owners.claim(ROW | {"from": "1913", "to": ""}); self.assertEqual((c["from"], c["to"]), ("1913", None)); self.assertNotIn("unsure", c)

    def test_between(self):
        c = owners.claim(ROW | {"from": "1864", "to": "1897", "between": "yes", "unsure": "estate"}); self.assertTrue(c["between"]); self.assertEqual(c["unsure"], ["estate"]); self.assertEqual(owners.claim(ROW | {"from": "1832", "to": "1832", "holder": "o:pers-x", "unsure": "yes|estate"})["unsure"], ["holder", "estate"])

    def test_what_cannot_be_read_is_refused(self):
        for bad in {"from": "c. 1780"}, {"from": "", "to": ""}, {"from": "", "to": "?"}, {"how": "theft"}, {"src": "somebody"}, {"page": ""}, {"between": "yes"}, {"unsure": "perhaps"}, {"unsure": "yes"}:
            with self.assertRaises(SystemExit, msg=bad): owners.claim(ROW | bad)

    def test_the_source_is_in_the_notice(self):
        self.assertIn("*Satul Sălciile. Studiu monografic*, 1942", notice := (ROOT / "NOTICE.md").read_text(encoding="utf-8")); self.assertIn("*Dicționar geografic al județului Prahova*, 1897", notice); self.assertIn("*Dicționar geografic al județului Ilfov*, 1892", notice)
        for r in csv.DictReader(owners.TABLE.read_text(encoding="utf-8").splitlines()): owners.claim(r)


if __name__ == "__main__": unittest.main()
