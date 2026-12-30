"""Builds the data of the site: data/1831/holdings.csv → site/data/.   python builders/build.py [--hotar path/to/hotar/site/data]

Only what NOTICE.md lists is published. A source that is not cleared stays in the git-ignored store/."""
import json, sys
from pathlib import Path
import catagrafie_1831, churches, owners, people, places
from common import ROOT

FORMAT = 1


def build(tables, out, hotar):
    """tables: the CSV files; out: a folder. Returns the index."""
    hotar = places.Hotar(hotar)
    rows = catagrafie_1831.load(tables)
    files, used = catagrafie_1831.build(rows, out, hotar)
    files += owners.build(out, {"o:1831-" + r["id"].removeprefix("c1831:") for r in rows}, {r["id"] for r in people.ROWS + churches.ROWS if r["id"]})
    files += places.build(used, out, hotar)
    index = {"format": FORMAT, "rows": len(rows), "hotar": hotar.made, "files": files}
    (out / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return index


def main(args):
    hotar = Path(args[args.index("--hotar") + 1]) if "--hotar" in args else ROOT.parent / "hotar/site/data"
    if not (hotar / "links.json").exists(): raise SystemExit(f"No data of Hotar in {hotar}. Clone costinfl/hotar beside this repository, or give --hotar")
    index = build([ROOT / "data/1831/holdings.csv"], ROOT / "site/data", hotar)
    print(f"{index['rows']} rows, {len(index['files'])} files")


if __name__ == "__main__": main(sys.argv[1:])
