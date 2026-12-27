"""The builder, on a small Hotar made here, and on the sample with the real one (OCINA_HOTAR, or a clone beside this repository)."""
import csv, json, os, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "builders"))
import build, catagrafie_1831, places

SAMPLE = ROOT / "data/1831/sample-jilava.csv"
HOTAR = Path(os.environ.get("OCINA_HOTAR") or ROOT.parent / "hotar/site/data")
read = lambda path: json.loads(path.read_text(encoding="utf-8"))
ROW = dict.fromkeys(next(csv.reader(open(SAMPLE, encoding="utf-8"))), "") | {"id": "c1831:plasa-x-y-1", "district": "h:plasa-x-y", "no": "1", "villages": "Plopeni", "places": "h:sat-a", "owner_as_printed": "trei moși", "families": "5", "scan": "9"}


def small_hotar(folder):
    unit = lambda i, level, **more: {"id": i, "level": level, "type": "sat", "names": [{"name": i[-1].upper(), "lang": "ro"}], **more}
    files = {"index.json": {"generated_at": "then"}, "links.json": {"moved": [["h:sat-a", "h:sat-b", "found"], ["h:sat-b", "siruta:1", "found"], ["h:sat-c", "siruta:1", "is"], ["h:sat-c", "siruta:2", "is"]], "absorbed": [["h:sat-d", "siruta:2", "merged"]]},
             "wikidata/today.json": {"sources": {"w": {}}, "entities": [unit("siruta:1", "village", coord=[44, 26]), unit("siruta:2", "village", coord=[45, 26])]}, "rohgis/1904.json": {"sources": {"r": {}}, "entities": []},
             "catagrafie/1831.json": {"sources": {"c": {}}, "entities": [unit("h:plasa-x-y", "district"), unit("h:judet-y", "county"), unit("h:sat-e", "village")], "claims": [{"child": ["h:plasa-x-y"], "parent": "h:judet-y"}]},
             **{p: {} for p in places.MAP}}
    for path, data in files.items(): (folder / path).parent.mkdir(parents=True, exist_ok=True); (folder / path).write_text(json.dumps(data))
    return places.Hotar(folder)


class Small(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.out = Path(temp.name) / "out"; self.hotar = small_hotar(Path(temp.name) / "hotar")

    def claims(self, **changes):
        return {(c["claim"], c["src"][0]): c for c in catagrafie_1831.claims_of(ROW | changes, "o:1831-plasa-x-y-1", self.hotar)}

    def test_replaced_ids_are_followed_to_the_end(self):
        lies = self.claims()["lies", "catagrafie1831"]
        self.assertEqual((lies["place"], lies["was"]), (["siruta:1"], {"siruta:1": "h:sat-a"})); self.assertNotIn("check", lies)
        self.assertEqual(self.hotar.follow("h:sat-d"), ["siruta:2"])

    def test_a_place_that_became_several_is_not_chosen(self):
        lies = self.claims(places="h:sat-c")["lies", "catagrafie1831"]
        self.assertEqual((lies["place"], lies["check"]), (["siruta:1", "siruta:2"], ["place"]))

    def test_no_coordinates_are_invented(self):
        catagrafie_1831.build([ROW | {"places": "h:sat-e"}], self.out, self.hotar); places.build({"h:sat-e", "h:plasa-x-y"}, self.out, self.hotar)
        self.assertNotIn("coord", next(e for e in read(self.out / "places/catagrafie.json")["entities"] if e["id"] == "h:sat-e"))

    def test_an_unknown_place_stops_the_builder(self):
        with self.assertRaises(SystemExit): places.build({"siruta:9"}, self.out, self.hotar)

    def test_checks_and_gaps_stay_where_they_belong(self):
        row = ROW | {"estate": "Plopeni", "check": "owner; estate", "estate_kind": "boierească", "tenure": "de-a valma"}
        c = self.claims(**row)
        self.assertEqual([c["held", "catagrafie1831"]["check"], c["kind", "ocina-rules"]["check"]], [["owner"]] * 2)
        for k in ("lies", "counted", "kind"): self.assertNotIn("check", c[k, "catagrafie1831"])
        self.assertEqual((c["kind", "catagrafie1831"]["kind"], c["kind", "ocina-rules"]["kind"]), ("boyar", "free"))       # they disagree, and both are kept
        self.assertEqual(c["held", "catagrafie1831"]["tenure"], "de-a valma")
        gap = ROW | {"id": "c1831:plasa-x-y-2", "no": "2", "owner_as_printed": "", "families": "", "check": "owner missing; families missing"}
        catagrafie_1831.build([row, gap], self.out, self.hotar); data = read(self.out / "catagrafie/1831.json")
        self.assertEqual(data["entities"][0]["names"], [{"name": "Plopeni", "lang": "ro", "check": ["estate"]}])
        self.assertEqual((data["entities"][1]["names"], data["entities"][1]["missing"]), ([], ["owner", "families"]))
        self.assertEqual([c["claim"] for c in data["claims"] if c["estate"].endswith("-2")], ["lies"])

    def test_an_unsound_table_is_refused(self):
        bad = self.out.parent / "bad.csv"
        with open(bad, "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, ROW); w.writeheader(); w.writerow(ROW | {"families": "many"})
        with self.assertRaises(SystemExit): catagrafie_1831.load([bad])

    def test_the_whole_table_goes_only_to_the_store(self):
        root = self.out.parent; table = root / "store/1831/holdings.csv"
        with mock.patch.object(build, "ROOT", root), mock.patch.object(build, "build", return_value={"scope": "", "rows": 0, "files": []}) as made:
            with self.assertRaises(SystemExit): build.main(["--local", "--hotar", str(self.hotar.data)])
            table.parent.mkdir(parents=True); table.write_text("")
            build.main(["--local", "--hotar", str(self.hotar.data)]); build.main(["--hotar", str(self.hotar.data)])
        self.assertEqual([c.args[:3] for c in made.call_args_list], [([table], root / "store/site-data", "all"), ([], root / "site/data", "sample")])


class Published(unittest.TestCase):
    def test_only_the_sample_is_in_the_site(self):
        rows = {r["id"]: r for r in catagrafie_1831.load([SAMPLE])}
        index, data = read(ROOT / "site/data/index.json"), read(ROOT / "site/data/catagrafie/1831.json")
        self.assertEqual((index["scope"], index["rows"]), ("sample", len(rows)))
        self.assertEqual({e["row"] for e in data["entities"]}, set(rows))
        self.assertEqual({c["estate"] for c in data["claims"]}, {e["id"] for e in data["entities"]})
        for e in data["entities"]: self.assertEqual([c["asPrinted"] for c in data["claims"] if c["claim"] == "held" and c["estate"] == e["id"]], [rows[e["row"]]["owner_as_printed"]])
        self.assertEqual({str(p.relative_to(ROOT / "site/data")) for p in (ROOT / "site/data").rglob("*.json")}, {"index.json"} | {f["path"] for f in index["files"]})

    def test_the_site_is_what_the_builder_makes(self):
        if not HOTAR.exists():
            if os.environ.get("CI"): self.fail("CI must have Hotar's data")
            self.skipTest("no clone of Hotar")
        with tempfile.TemporaryDirectory() as folder:
            build.build([SAMPLE], Path(folder), "sample", HOTAR)
            for p in Path(folder).rglob("*.json"):
                here = ROOT / "site/data" / p.relative_to(folder)
                self.assertEqual(here.read_bytes(), p.read_bytes(), f"{here} is not up to date: python builders/build.py")


if __name__ == "__main__": unittest.main()
