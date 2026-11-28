"""Build the stoic-roman group of World Moral Code (phase 3) from the cached downloads.

Run from the repository root (after fetch.py):
    python3 -I curation/phase3/acquire/stoic-roman/build.py [work ...]

Reads only .cache/sources/stoic-roman/ and writes
    data/corpus/sources/<source>.json
    data/corpus/works/<work>.json, data/corpus/segments/<work>.json   (via cekb.corpus3.write_work)
Output is deterministic (no timestamps other than those recorded at download time).
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))                 # this group's modules (never the download cache)
sys.path.insert(0, str(HERE.parents[3]))      # repository root, for cekb

from cekb.corpus3 import write_source, write_work  # noqa: E402

import common  # noqa: E402
import sources  # noqa: E402

BUILDERS = {}


def _register():
    import enchiridion
    BUILDERS["enchiridion"] = enchiridion.build
    for name in ("discourses", "meditations", "seneca", "officiis"):
        try:
            mod = __import__(name)
        except ImportError:
            continue
        BUILDERS[mod.WORK] = mod.build


def main(argv: list[str]) -> None:
    _register()
    want = argv or list(BUILDERS)
    for src in sources.all_sources():
        write_source(src)
    for wid in want:
        meta, segs = BUILDERS[wid]()
        meta.setdefault("acquired_by", common.ACQUIRED_BY)
        meta.setdefault("acquired_at", common.ACQUIRED_AT)
        meta.setdefault("script", common.SCRIPT)
        p = write_work(meta, segs)
        print(f"{wid:<24} {len(segs):>5} segments -> {p.relative_to(common.ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
