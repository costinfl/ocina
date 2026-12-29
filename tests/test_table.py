import csv, subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from check import problems

ROWS = list(csv.DictReader(open(ROOT / "data/1831/holdings.csv", encoding="utf-8")))

GOOD = next(r for r in ROWS if r["id"] == "c1831:plasa-jilava-ialomita-1")


class Table(unittest.TestCase):
    def test_the_table_is_sound(self): self.assertEqual((len(ROWS), problems(ROWS)), (3552, []))

    def test_salciile(self):
        r = next(r for r in ROWS if "siruta:135155" in r["places"])
        self.assertEqual((r["district"], r["owner_as_printed"]), ("h:plasa-jilava-ialomita", "Luminăția sa beizadea Costache Caragea"))

    def test_bad_rows_are_found(self):
        bad = [dict(GOOD, places="Sălciile", families="x"), dict(GOOD, owner_as_printed="")]
        text = "\n".join(problems(bad))
        for part in ("used 2 times", "not an id of Hotar", "not a number", "missing owner"): self.assertIn(part, text)

    def test_nothing_of_the_store_is_in_git(self):
        self.assertEqual(subprocess.run(["git", "ls-files", "store"], cwd=ROOT, capture_output=True, text=True).stdout, "")


if __name__ == "__main__": unittest.main()
