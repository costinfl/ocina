"""Shared by the builders: writing data files, as in Hotar."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def write(path, head, **lists):
    """One JSON file: the head's keys, then each list with one record per line, so that a change can be reviewed."""
    parts = [f"{dump(k)}:{dump(v)}" for k, v in head.items()]
    parts += [f"{dump(name)}:[\n" + ",\n".join(map(dump, rows)) + "\n]" for name, rows in lists.items()]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("{" + ",\n".join(parts) + "}\n", encoding="utf-8")
