#!/usr/bin/env python3
"""Print the proposed Chinese ↔ Legge alignment of chapters for review (not used by build.py).

    python3 curation/phase3/acquire/confucian-liji/review.py 1 2 3   [--width 60]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chapters import CHAPTERS  # noqa: E402
from legge import parse_book  # noqa: E402
from segment import chapter_segments  # noqa: E402
from wikitext import norm_index  # noqa: E402
from align import align  # noqa: E402

ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "confucian-liji"
ROW = {r[0]: r for r in CHAPTERS}
_BOOKS: dict[str, list] = {}


def legge_for(n: int):
    _, name, book, sec, page, *_ = ROW[n]
    if book not in _BOOKS:
        _BOOKS[book] = parse_book((CACHE / "legge" / page.replace("/", "__")).read_text(encoding="utf-8"), book)[0]
    paras = _BOOKS[book]
    if sec:
        paras = [p for p in paras if p.section == sec]
    return paras


def resolve_corrections(n: int, segs, lp):
    """Turn the reviewed corrections for chapter n into (forced, nostart) for align()."""
    from corrections import CORRECTIONS
    forced, nostart = {}, set()
    refs = {short_ref(p): j for j, p in enumerate(lp)}
    for item in CORRECTIONS.get(n, []):
        seg_no, what = item
        if what == "merge":
            nostart.add(seg_no - 1)
        elif what == "none":                 # trailing segment(s) without English
            forced[seg_no - 1] = len(lp)
        else:
            if what not in refs:
                raise KeyError(f"chapter {n}: no Legge paragraph {what}")
            forced[seg_no - 1] = refs[what]
    return forced, nostart


def chapter_alignment(n: int, use_corrections: bool = True):
    segs, units, locs = chapter_segments(CACHE, n)
    lp = legge_for(n)
    forced, nostart = resolve_corrections(n, segs, lp) if use_corrections else ({}, set())
    zh_texts = [s.text for s in segs]
    zh_lens = [len(norm_index(s.text)[0]) for s in segs]
    zh_breaks = {i for i in range(1, len(segs)) if segs[i].para != segs[i - 1].para}
    en_breaks = {j for j in range(1, len(lp)) if (lp[j].section, lp[j].part) != (lp[j - 1].section, lp[j - 1].part)}
    run = longest = 0
    for i in range(len(segs)):
        run = run + 1 if i in nostart else 0
        longest = max(longest, run)
    groups, c = align(zh_texts, zh_lens, [p.text for p in lp], zh_breaks, en_breaks,
                      forced=forced, nostart=nostart, max_m=max(5, longest + 1))
    return segs, lp, groups, c, zh_breaks, en_breaks


def short_ref(p) -> str:
    s = ""
    if p.section:
        s += f"S{p.section}"
    if p.part:
        s += f"P{p.part}"
    return f"{s}¶{p.num}" if s else f"¶{p.num}"


def show(n: int, width: int = 42) -> None:
    segs, lp, groups, c, zb, eb = chapter_alignment(n)
    print(f"=== {n:02d} {ROW[n][1]}  segs={len(segs)} legge={len(lp)} c={c:.2f} breaks zh={len(zb)} en={len(eb)}")
    for (i0, i1), (j0, j1) in groups:
        zh = "".join(s.text for s in segs[i0:i1])
        ids = f"{i0 + 1:03d}" + (f"-{i1:03d}" if i1 - i0 > 1 else "")
        brk = "‖" if i0 in zb else " "
        ebk = "‖" if j0 in eb else " "
        en = " ".join(p.text for p in lp[j0:j1])
        refs = (short_ref(lp[j0]) + (f"–{lp[j1 - 1].num}" if j1 - j0 > 1 else "")) if j1 > j0 else "—"
        print(f"{brk}{ids:8s} {zh[:11]}…{zh[-6:]} ({len(zh)}) {ebk}{refs:12s} {en[:width]} … {en[-40:]}")


def freeze(path: Path) -> None:
    """Write the reviewed alignment of every chapter (proposal + corrections) to `path`."""
    import json
    out = {"note": ("Reviewed alignment of the 禮記 segments (liji.CC.PPP, in order) with James Legge's "
                    "paragraphs.  Produced by review.py --freeze from align.py + corrections.py after "
                    "every group was checked by reading both texts; build.py uses only this file."),
           "chapters": {}}
    for n, *_ in CHAPTERS:
        segs, lp, groups, c, zb, eb = chapter_alignment(n)
        rows = []
        for (i0, i1), (j0, j1) in groups:
            rows.append({"segs": [i0 + 1, i1], "zh_start": segs[i0].text[:8],
                         "legge": [lp[j].key for j in range(j0, j1)]})
        out["chapters"][str(n)] = rows
        print(f"{n:02d} {ROW[n][1]}: {len(segs)} segments, {len(lp)} Legge paragraphs, {len(rows)} groups")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def _main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--freeze" in sys.argv:
        freeze(HERE / "alignment.json")
        return
    if "--para" in sys.argv:
        show_paras(int(args[0]), args[1:])
        return
    for a in args:
        show(int(a))


def show_paras(n: int, refs: list[str]) -> None:
    lp = legge_for(n)
    for p in lp:
        if short_ref(p) in refs:
            print(f"[{short_ref(p)}] {p.text}\n")


if __name__ == "__main__":
    _main()
