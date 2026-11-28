"""Completeness checks for group mohism-legalism (read-only; prints a report).

    python3 -I curation/phase3/acquire/mohism-legalism/verify.py [--blocks N]

1. Chinese text: every juan of the Wikisource main text (all chapters of the juan that the build
   reads, including the 說 parts of the 儲說 chapters) is compared with the zh.wikisource
   四庫全書本 transcription of the same juan (punctuation, notes {{SK notes|…}}, chapter titles
   and anchors removed; a few interchangeable graph pairs folded).  Reports the similarity and
   every unmatched run of at least N characters (default 12) on either side, so that a missing
   passage in the main text would show up.
2. Segments: the original text of the segments of each chapter, joined, equals the chapter text
   of the page (or its 經 part), so nothing was dropped between page and corpus.
3. English: every character of Mei's chapter text (mei.py) is assigned to exactly one segment
   (the segment texts, joined, cover the chapter text apart from whitespace).
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from build import hanfei_paragraphs, jing_count, mozi_paragraphs  # noqa: E402
from chapters import HANFEI_ALL, HANFEI_JUAN, MOZI_CHAPTERS, MOZI_JUAN  # noqa: E402
from fetch_all import SKQS_HANFEI_JUAN, SKQS_MOZI_JUAN  # noqa: E402
from skqs import plain, skqs_juan  # noqa: E402

def compare(label: str, ours: str, other: str, blocks: int) -> list[str]:
    a, b = plain(ours), plain(other)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = [f"{label}: ours {len(a)} chars, 四庫本 {len(b)} chars, similarity {sm.ratio():.3f}"]
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        if (i2 - i1) >= blocks or (j2 - j1) >= blocks:
            out.append(f"    {op:7} ours[{i1}:{i2}]={a[i1:i2][:60]!r}  skqs[{j1}:{j2}]={b[j1:j2][:60]!r}")
    return out


def check_chinese(blocks: int) -> None:
    print("== 1. Wikisource main text vs 四庫全書本 (per juan)")
    for j in SKQS_MOZI_JUAN:
        chs = [n for (n, _t, _s) in MOZI_CHAPTERS if MOZI_JUAN[n] == j]
        ours = "".join(p["text"] for n in chs for p in mozi_paragraphs(n))
        for line in compare(f"墨子 卷{j:02d} (ch. {chs})", ours, skqs_juan("墨子", j), blocks):
            print(line)
    # juan 7 and 8 also hold 說林上/下 (not acquired): compare only the part of the juan that holds
    # the acquired chapters (cut at the 四庫本 chapter title)
    cut = {7: ("{{SK anchor|喻老第二十一}}", "説林上第二十二"), 8: ("{{SK anchor|觀行第二十四}}", None)}
    for j in SKQS_HANFEI_JUAN:
        chs = [n for (n, _t, s) in HANFEI_ALL if HANFEI_JUAN[n] == j and s != "stories"]
        ours = "".join(p["text"] for n in chs for p in hanfei_paragraphs(n))
        a, b = cut.get(j, (None, None))
        note = " (說林 part of the juan left out)" if j in cut else ""
        for line in compare(f"韓非子 卷{j:02d} (ch. {chs}){note}", ours, skqs_juan("韓非子", j, a, b), blocks):
            print(line)


def check_segments() -> None:
    print("== 2. segments vs page text")
    seg = {}
    for wid in ("mozi", "hanfeizi"):
        d = json.loads((ROOT / "data/corpus/segments" / f"{wid}.json").read_text(encoding="utf-8"))
        for s in d["segments"]:
            seg.setdefault((wid, s["locators"]["chapter"]), []).append(s)
    bad = 0
    for (n, _t, _s) in MOZI_CHAPTERS:
        page = "".join(p["text"] for p in mozi_paragraphs(n))
        got = "".join(t["text"] for s in seg[("mozi", n)] for t in s["texts"] if t["role"] == "original")
        if page != got:
            bad += 1
            print(f"   墨子 ch. {n}: segment text differs from page text")
    for (n, _t, s) in HANFEI_ALL:
        if s == "stories":
            continue
        paras = hanfei_paragraphs(n)
        if s == "jing":
            paras = paras[:jing_count(n, paras)]
        page = "".join(p["text"] for p in paras)
        got = "".join(t["text"] for x in seg[("hanfeizi", n)] for t in x["texts"] if t["role"] == "original")
        if page != got:
            bad += 1
            print(f"   韓非子 ch. {n}: segment text differs from page text")
    print(f"   {bad} chapter(s) differ")


def check_english() -> None:
    import mei
    from build import mei_segments
    print("== 3. Mei English: every character of each chapter assigned to exactly one segment")
    bad = 0
    for n in mei.MEI_CHAPTERS:
        text = mei.chapter_text(n)
        ids = [f"mozi.{n:02d}.{k:02d}" for k in range(1, len(mozi_paragraphs(n)) + 1)]
        spans = sorted(v["span"] for v in mei_segments(n, ids).values() if v["text"])
        pos, ok = 0, True
        for a, b in spans:
            if a != pos:
                ok = False
            pos = b
        if not ok or pos != len(text):
            bad += 1
            print(f"   ch. {n}: gaps or overlaps in the English spans {spans}")
    print(f"   {bad} chapter(s) with gaps or overlaps")


if __name__ == "__main__":
    blocks = int(sys.argv[sys.argv.index("--blocks") + 1]) if "--blocks" in sys.argv else 12
    check_chinese(blocks)
    check_segments()
    check_english()
