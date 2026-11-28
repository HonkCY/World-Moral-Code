"""Build the christian-interpretation group of the World Moral Code corpus (phase 3).

Reads only the cached downloads in .cache/sources/christian-interpretation/ (run fetch_all.py first)
and writes, deterministically:
  data/corpus/sources/<source>.json, data/corpus/works/<work>.json, data/corpus/segments/<work>.json

Works: westminster-lc, westminster-sc, luther-small-catechism, roman-catechism, didache,
chrysostom-matthew, aquinas-st, wesley-general-rules.
Run:  python3 -I curation/phase3/acquire/christian-interpretation/build.py
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[3]))          # repository root (cekb package)

from cekb.corpus3 import write_source, write_work  # noqa: E402

import w_aquinas  # noqa: E402
import w_chrysostom  # noqa: E402
import w_didache  # noqa: E402
import w_luther  # noqa: E402
import w_trent  # noqa: E402
import w_wesley  # noqa: E402
import w_westminster  # noqa: E402

MODULES = [w_westminster, w_luther, w_trent, w_didache, w_chrysostom, w_aquinas, w_wesley]
ROOT = HERE.parents[3]


def _fresh(work_id: str) -> None:
    """write_work() carries existing segment records over unchanged (committed records are immutable).
    This group's own segment files are regenerated from scratch as long as they are not committed:
    remove the file first unless git HEAD contains it."""
    import subprocess
    rel = f"data/corpus/segments/{work_id}.json"
    path = ROOT / rel
    if not path.exists():
        return
    r = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"HEAD:{rel}"], capture_output=True)
    if r.returncode != 0:
        path.unlink()


def main(only: list[str] | None = None) -> None:
    for mod in MODULES:
        out = mod.build()
        sources, works = out[0], out[1]
        if only and not any(meta["id"] in only for meta, _ in works):
            continue
        for src in sources:
            write_source(src)
        for meta, segs in works:
            ids = [s["id"] for s in segs]
            if len(ids) != len(set(ids)):
                raise SystemExit(f"{meta['id']}: duplicate segment ids")
            _fresh(meta["id"])
            write_work(meta, segs)
            print(f"{meta['id']:<26} {len(segs):>5} segments  sources: {', '.join(meta['sources'])}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
