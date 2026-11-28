"""The 禮記 text of zh.wikisource "禮記/<篇>" pages as plain paragraphs, and the location of
the 鄭注/孔疏 units (節) in it."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from wikitext import norm_index, only_included, resolve_templates, strip_markup


@dataclass
class Para:
    text: str
    heading: str | None     # wiki section heading above the paragraph (月令 only)
    notes: list[tuple[int, str]] = None   # (offset in text, editor's note) from <ref>…</ref>


def bare_record(cache: Path, n: int) -> dict:
    return json.loads((cache / "ws-liji" / f"{n:02d}.json").read_text(encoding="utf-8"))


MARK = "\ue000"


def bare_paragraphs(cache: Path, n: int) -> list[Para]:
    content = only_included(bare_record(cache, n)["content"])
    refs: list[str] = []

    def keep_ref(m: re.Match) -> str:
        refs.append(strip_markup(resolve_templates(m.group(1))).strip())
        return MARK
    content = re.sub(r"<ref[^>]*>(.*?)</ref>", keep_ref, content, flags=re.S)
    content = strip_markup(resolve_templates(content))
    paras: list[Para] = []
    heading = None
    for line in content.split("\n"):
        t = line.strip()
        if not t:
            continue
        m = re.match(r"^(=+)\s*(.*?)\s*\1$", t)
        if m:
            heading = m.group(2)
            continue
        if t.startswith(("*", "#", "|", "{", "}")):
            continue
        if not re.search(r"[一-鿿]", t):
            continue
        notes = []
        while MARK in t:
            i = t.index(MARK)
            used = sum(len(p.notes) for p in paras) + len(notes)
            notes.append((i, refs[used]))
            t = t[:i] + t[i + 1:]
        paras.append(Para(t, heading, notes))
    return paras


class BareIndex:
    """Normalised (Han-only, variant-folded) view of a chapter's paragraphs."""

    def __init__(self, paras: list[Para]):
        self.paras = paras
        chars: list[str] = []
        self.pos: list[tuple[int, int]] = []     # normalised index -> (paragraph, char offset)
        for pi, p in enumerate(paras):
            s, idx = norm_index(p.text)
            chars.append(s)
            self.pos += [(pi, i) for i in idx]
        self.norm = "".join(chars)

    def find(self, key: str, start: int, window: int | None = None) -> int:
        end = len(self.norm) if window is None else min(len(self.norm), start + window)
        return self.norm.find(key, start, end + len(key))


# Units whose opening words differ between the 注疏 transcription and the 禮記 page (a variant
# reading, a scanning slip or a lost character): the opening as it stands in the 禮記 page.
# (chapter, opening of the unit in the 注疏 transcription) -> opening in the 禮記 page.
ANCHORS: dict[tuple[int, str], str] = {
    (6, "杯城郭戒門閭"): "坏城郭，戒門閭",          # 正義 杯 (slip) / 禮記 坏
    (12, "飯：目諸飯也"): "飯：黍、稷、稻、粱",        # unit opens with one 經 character, then 注
    (13, "裘之飾也，見美也"): "裘之裼也，見美也",     # 飾 / 裼
    (17, "適者，曰：「某固願見"): "敵者曰某固願見",  # 適 / 敵
    (20, "聞君弟之喪"): "聞兄弟之喪",                # 君 / 兄
    (20, "率，諸侯、大夫皆五采"): "率帶，諸侯、大夫皆五采",
    (21, "色喪之外"): "免喪之外",                    # 色 / 免
    (21, "世柳之母死"): "泄柳之母死",                # 世 / 泄
    (21, "□長三尺"): "韠長三尺",                     # lost character in 正義
    (22, "君錦昌黼殺"): "君錦冒黼殺",                # 昌 / 冒
    (33, "子曰：「南人有言曰"): "子曰：『宋人有言曰",  # 禮記 page emended 南 -> 宋 (see its note)
}


def unit_head(u) -> str:
    """Normalised text that should begin with the unit's 經 (as far as it is known)."""
    text = u.jing
    if u.fmt == "zhushu":
        text = text.split("○", 1)[0]
    head, _ = norm_index(text)
    if u.fmt == "skqs":
        head = head.split("注", 1)[0] or head      # 四庫本 marks 注 with the character 注
    return head


def _common_prefix(a: str, b: str) -> int:
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n


def locate_units(index: BareIndex, units, short_window: int = 600, chapter: int | None = None,
                 margin: int = 4) -> list[tuple[int | None, int]]:
    """(normalised start, length of the verified 經 match) of each unit in the bare text.

    Units are located in order.  A unit's key is the start of its text, tried at decreasing
    lengths (12 … 3 characters); keys shorter than 6 characters are only accepted within
    `short_window` characters of the previous unit.  When the 疏 heading of the previous unit
    gives its last two characters (「AB」至「YZ」), a candidate preceded by YZ is preferred.
    The next unit is searched only after the part of the text already matched."""
    out: list[tuple[int | None, int]] = []
    cur = 0
    prev_yz = None
    anchors = {(norm_index(k)[0], norm_index(v)[0]) for (c, k), v in ANCHORS.items() if c == chapter}
    for u in units:
        head = unit_head(u)
        for k, v in anchors:
            if head.startswith(k):
                head = v           # search for the opening as it stands in the 禮記 page
        found, flen = None, 0
        lengths = sorted({k for k in (12, 10, 8, 6, 5, 4, 3) if k <= len(head)} | ({len(head)} if 3 <= len(head) < 12 else set()), reverse=True)
        for k in lengths:
            key = head[:k]
            limit = None if k >= 6 else cur + short_window
            cands = []
            p = index.norm.find(key, cur)
            while p >= 0 and (limit is None or p <= limit) and len(cands) < 50:
                cands.append(p)
                p = index.norm.find(key, p + 1)
            if not cands:
                continue
            pick = cands[0]
            if prev_yz:
                good = [c for c in cands if index.norm[max(0, c - len(prev_yz)):c] == prev_yz]
                if good:
                    pick = good[0]
            found = pick
            flen = max(k, _common_prefix(head, index.norm[pick:]))
            break
        out.append((found, flen))
        if found is not None:
            # a 注 that closes a unit may begin with the same characters as the next 經
            cur = found + max(1, flen - margin)
        yz = u.shu_range[1] if getattr(u, "shu_range", None) else None
        prev_yz = norm_index(yz)[0][-2:] if yz else None
    return out
