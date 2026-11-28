"""了凡四訓 (袁黃): four lessons, cut into sense-units of whole Wikisource paragraphs."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import zhws  # noqa: E402
from common import read_raw  # noqa: E402

PAGE = "了凡四訓"
SRC = "ws-liaofan-sixun"
PIAN_EN = {1: "Establishing destiny", 2: "Correcting faults", 3: "Accumulating goodness", 4: "The efficacy of humility"}
# first Wikisource paragraph (numbered from 1 within each lesson) of every unit
GROUP_STARTS = {
    1: [1, 8, 16, 24, 31, 40],
    2: [1, 4, 10, 19, 21],
    3: [1, 3, 5, 7, 10, 12, 14, 15, 17, 18, 19, 21, 23, 26, 27, 28, 29, 31, 32, 34, 35, 36, 37, 38, 39, 40],
    4: [1, 3, 6, 9],
}


def lessons() -> list[dict]:
    s = read_raw(PAGE)
    s, _ = zhws.remove_top_templates(s, {"header", "明朝作品"})
    out, cur, sub = [], None, None
    for line in s.split("\n"):
        st = line.strip()
        if not st:
            continue
        m = re.fullmatch(r"==\s*第([一二三四])篇\s*(\S+)\s*==", st)
        if m:
            cur = {"n": "一二三四".index(m.group(1)) + 1, "title": m.group(2), "head": st.strip("= "), "paras": []}
            out.append(cur)
            sub = None
            continue
        m = re.fullmatch(r"===\s*(\S+)\s*===", st)
        if m:
            sub = m.group(1)
            continue
        if cur is None:
            raise ValueError(f"{PAGE}: text before the first lesson heading: {st[:30]}")
        text, notes, variants, refs = zhws.inline(st)
        if notes or variants or refs:
            raise ValueError(f"{PAGE}: unexpected markup in {st[:30]}")
        cur["paras"].append({"text": text, "sub": sub, "linked": "[[" in st})
    if [l["n"] for l in out] != [1, 2, 3, 4]:
        raise ValueError(f"{PAGE}: lessons not found")
    return out


def first_clause(text: str) -> str:
    m = re.match(r"[^，。；：？！、「」『』]+", text)
    return m.group(0) if m else text[:8]


def segments() -> tuple[list[dict], dict]:
    segs, stats = [], {"paragraphs": 0}
    for les in lessons():
        n = les["n"]
        starts = GROUP_STARTS[n]
        paras = les["paras"]
        stats["paragraphs"] += len(paras)
        if starts[0] != 1 or starts != sorted(starts) or starts[-1] > len(paras):
            raise ValueError(f"lesson {n}: bad group starts")
        # a sub-heading (發心 / 工夫 / 效驗) must start a unit
        for k in range(1, len(paras)):
            if paras[k]["sub"] != paras[k - 1]["sub"] and (k + 1) not in starts:
                raise ValueError(f"lesson {n}: sub-heading inside a unit at paragraph {k + 1}")
        for g, a in enumerate(starts):
            b = starts[g + 1] if g + 1 < len(starts) else len(paras) + 1
            ps = paras[a - 1:b - 1]
            text = "".join(p["text"] for p in ps)
            sub = ps[0]["sub"]
            rng = f"{a}" if b - a == 1 else f"{a}–{b - 1}"
            seg = {
                "id": f"liaofan.{n}.{g + 1:02d}", "work": "liaofan",
                "label": f"Liaofan sixun, lesson {n} ({PIAN_EN[n]}), section {g + 1}",
                "label_zh": f"《了凡四訓・{les['title']}》第 {g + 1} 節：{first_clause(text)}",
                "tradition": "daoism", "system": "daojiao",
                "locators": {"conventional": f"{les['title']} {g + 1}", "lesson": n, "section": g + 1,
                             "paragraphs": rng, "wikisource": PAGE},
                "context": ["了凡四訓", les["head"]] + ([sub] if sub else []),
                "texts": [{"role": "original", "lang": "lzh", "source_id": SRC, "text": text}],
            }
            if len(ps) > 1:
                seg["notes"] = [f"由轉錄本第 {rng} 段（本篇內編號）合成；各段原文直接相接。"]
            segs.append(seg)
    stats["units"] = len(segs)
    return segs, stats


if __name__ == "__main__":
    segs, st = segments()
    print(st)
    for s in segs:
        print(s["id"], len(s["texts"][0]["text"]), s["locators"]["paragraphs"], s["context"][1:], s["label_zh"])
