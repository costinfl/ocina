"""Who held an estate over time: data/owners/holdings.csv."""
import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "builders"))
import owners

ROW = {"estate": "o:1831-x-1", "part": "", "owner_as_printed": "Ion", "from": "1780?", "to": "?", "how": "", "holder": "", "unsure": "", "src": "soare1942", "page": "24", "note": ""}


class Owners(unittest.TestCase):
    def test_years(self):
        c = owners.claim(ROW); self.assertEqual((c["from"], c["to"], c["unsure"]), ("1780", None, ["from", "to"]))
        c = owners.claim(ROW | {"from": "1913", "to": ""}); self.assertEqual((c["from"], c["to"]), ("1913", None)); self.assertNotIn("unsure", c)

    def test_what_cannot_be_read_is_refused(self):
        for bad in {"from": "c. 1780"}, {"from": "", "to": ""}, {"from": "", "to": "?"}, {"how": "theft"}, {"src": "somebody"}, {"page": ""}:
            with self.assertRaises(SystemExit, msg=bad): owners.claim(ROW | bad)

    def test_the_source_is_in_the_notice(self):
        self.assertIn("*Satul Sălciile. Studiu monografic*, 1942", (ROOT / "NOTICE.md").read_text(encoding="utf-8"))
        for r in csv.DictReader(owners.TABLE.read_text(encoding="utf-8").splitlines()): owners.claim(r)


if __name__ == "__main__": unittest.main()
