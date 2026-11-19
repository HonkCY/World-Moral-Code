"""Chinese-text alignment between Zhu Xi's chapters and Legge's paragraphs/chapters.

Legge's pages carry their own Chinese text (another edition, different punctuation and some variant
graphs). We never copy that Chinese text; we only use it to find which Zhu Xi chapter (and which
place inside it) each English paragraph translates.
"""
from __future__ import annotations

import difflib
import unicodedata

# variant graphs that differ between the 集注 transcription and the Chinese text on Legge's pages
VARIANTS = {
    "爲": "為", "吿": "告", "卽": "即", "衆": "眾", "説": "說", "敎": "教", "淸": "清", "尙": "尚",
    "旣": "既", "兌": "兑", "脩": "修", "閒": "閑", "后": "後", "敺": "驅", "徧": "遍",
    "强": "強", "弔": "吊", "悅": "說", "鉅": "巨", "飮": "飲", "黃": "黄", "眞": "真", "靑": "青",
    "敍": "敘", "毋": "無", "无": "無", "徵": "征", "裏": "裡", "隻": "只", "峯": "峰", "羣": "群",
    "粧": "妝", "牀": "床", "鷄": "雞", "鴈": "雁", "歎": "嘆", "歡": "懽", "嘗": "甞", "况": "況",
    "凉": "涼", "决": "決", "冲": "沖", "効": "效", "姦": "奸", "卻": "却", "叙": "敘", "囘": "回",
    "辭": "辞", "揜": "掩", "閑": "閒", "辟": "避", "鄕": "鄉", "嚮": "鄉", "曏": "鄉", "倣": "仿",
    "汙": "污", "汚": "污", "疎": "疏", "踰": "逾", "迺": "乃", "兇": "凶", "峩": "峨", "菑": "災",
    "灾": "災", "个": "介", "茍": "苟", "躕": "蹰", "并": "並", "竝": "並", "啓": "啟",
    "崑": "昆", "顔": "顏", "産": "產", "絶": "絕", "爭": "争", "爾": "尔", "鑪": "爐", "飢": "饑",
    "太": "大",   # 太廟 / 大廟, 太甲 / 大甲: written either way
}
# remove accidental cycles, then resolve chains (a -> b -> c becomes a -> c)
for _k in list(VARIANTS):
    if VARIANTS.get(VARIANTS[_k]) == _k:
        del VARIANTS[_k]
for _k in list(VARIANTS):
    _seen, _v = {_k}, VARIANTS[_k]
    while _v in VARIANTS and _v not in _seen:
        _seen.add(_v)
        _v = VARIANTS[_v]
    VARIANTS[_k] = _v


def _is_han(ch: str) -> bool:
    o = ord(ch)
    return (0x3400 <= o <= 0x9FFF) or (0xF900 <= o <= 0xFAFF) or (0x20000 <= o <= 0x3FFFF)


def normalise(text: str) -> tuple[str, list[int]]:
    """Han characters only, variants folded; returns (normalised string, index into `text` per char)."""
    out, idx = [], []
    for i, ch in enumerate(unicodedata.normalize("NFC", text)):
        if _is_han(ch):
            out.append(VARIANTS.get(ch, ch))
            idx.append(i)
    return "".join(out), idx


def coverage(seg: str, par: str, min_block: int = 2) -> tuple[int, int, int]:
    """(matched chars, first matched position in seg, end of last matched position in seg)."""
    sm = difflib.SequenceMatcher(None, seg, par, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size >= min_block]
    if not blocks:
        return 0, -1, -1
    return sum(b.size for b in blocks), blocks[0].a, blocks[-1].a + blocks[-1].size


def assign(segments: list[str], paragraphs: list[str], monotone_hint: bool = True) -> list[dict]:
    """For every paragraph: matched characters per segment, the best segment, and (if the paragraph
    is spread over two segments) the second one. Inputs are raw texts; normalisation is internal."""
    nseg = [normalise(s)[0] for s in segments]
    res = []
    for p in paragraphs:
        npar = normalise(p)[0]
        scores = []
        for k, s in enumerate(nseg):
            if not npar or not s:
                scores.append((0, -1, -1))
                continue
            scores.append(coverage(s, npar))
        order = sorted(range(len(nseg)), key=lambda k: -scores[k][0])
        best = order[0] if order else None
        second = order[1] if len(order) > 1 else None
        res.append({"len": len(npar), "scores": scores, "best": best, "second": second,
                    "best_cov": scores[best][0] / len(npar) if npar and best is not None else 0.0,
                    "second_cov": scores[second][0] / len(npar) if npar and second is not None else 0.0})
    return res


def monotone_map(segments: list[str], paragraphs: list[str]) -> list[dict]:
    """Order-preserving alignment of paragraphs (in reading order) onto segments (in reading order).

    Both sides are normalised and concatenated; difflib finds the matching character blocks; every
    paragraph then gets the number of its characters that fall into each segment, plus the matched
    range inside each segment (in normalised characters)."""
    nsegs = [normalise(s)[0] for s in segments]
    npars = [normalise(p)[0] for p in paragraphs]
    Z = "".join(nsegs)
    L = "".join(npars)
    seg_of = []
    for k, s in enumerate(nsegs):
        seg_of += [k] * len(s)
    seg_start = []
    pos = 0
    for s in nsegs:
        seg_start.append(pos)
        pos += len(s)
    l2z = [None] * len(L)
    sm = difflib.SequenceMatcher(None, Z, L, autojunk=False)
    for b in sm.get_matching_blocks():
        for t in range(b.size):
            l2z[b.b + t] = b.a + t
    out, pos = [], 0
    for p in npars:
        counts: dict[int, int] = {}
        ranges: dict[int, list[int]] = {}
        for t in range(pos, pos + len(p)):
            z = l2z[t]
            if z is None:
                continue
            k = seg_of[z]
            counts[k] = counts.get(k, 0) + 1
            r = ranges.setdefault(k, [z - seg_start[k], z - seg_start[k] + 1])
            r[0] = min(r[0], z - seg_start[k])
            r[1] = max(r[1], z - seg_start[k] + 1)
        pos += len(p)
        best = max(counts, key=lambda k: counts[k]) if counts else None
        out.append({"len": len(p), "counts": counts, "ranges": ranges, "best": best,
                    "matched": sum(counts.values())})
    return out
