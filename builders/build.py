"""Builds the data of the site.   python builders/build.py [--local] [--hotar path/to/hotar/site/data]

By default: the sample in data/1831/ → site/data/, which is published. With --local: the whole table in store/1831/holdings.csv →
store/site-data/. Both sides of --local are in the git-ignored store/, so the whole table never reaches site/. See NOTICE.md."""
import json, sys
from pathlib import Path
import catagrafie_1831, places
from common import ROOT

FORMAT = 1


def build(tables, out, scope, hotar):
    """tables: the CSV files; out: a folder. Returns the index."""
    hotar = places.Hotar(hotar)
    rows = catagrafie_1831.load(tables)
    files, used = catagrafie_1831.build(rows, out, hotar)
    files += places.build(used, out, hotar)
    index = {"format": FORMAT, "scope": scope, "rows": len(rows), "hotar": hotar.made, "files": files}
    (out / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return index


def main(args):
    local = "--local" in args
    hotar = Path(args[args.index("--hotar") + 1]) if "--hotar" in args else ROOT.parent / "hotar/site/data"
    if not (hotar / "links.json").exists(): raise SystemExit(f"No data of Hotar in {hotar}. Clone costinfl/hotar beside this repository, or give --hotar")
    if local:
        table = ROOT / "store/1831/holdings.csv"
        if not table.exists(): raise SystemExit("store/1831/holdings.csv is missing. It is not public; ask the owner for it")
        index = build([table], ROOT / "store/site-data", "all", hotar)
    else: index = build(sorted((ROOT / "data/1831").glob("sample-*.csv")), ROOT / "site/data", "sample", hotar)
    print(f"{index['scope']}: {index['rows']} rows, {len(index['files'])} files")


if __name__ == "__main__": main(sys.argv[1:])
