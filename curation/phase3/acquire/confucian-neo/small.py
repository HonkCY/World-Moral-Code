"""《朱子家訓》(朱柏廬治家格言) and 《弟子規》: parse the zh.wikisource poems and cut them into
sense groups according to the explicit tables below (judgement recorded as data)."""
from __future__ import annotations

import re

from wtext import has_markup, plain, tokenize

# ------------------------------------------------------------------ 朱子家訓
# The page prints the text as couplet groups separated by blank lines (33 groups, numbered from 1
# here).  Adjacent groups that continue one thought are merged; each tuple is one segment.
JIAXUN_GROUPS = [
    (1,), (2,), (3,), (4, 5), (6, 7), (8,), (9, 10), (11,), (12,), (13,), (14,), (15,), (16,), (17,),
    (18,), (19,), (20,), (21,), (22, 23), (24,), (25,), (26,), (27,), (28,), (29,),
]


def parse_jiaxun(raw: str) -> dict:
    body = raw[raw.index("<poem>") + 6:raw.index("</poem>")]
    groups, cur = [], []
    for line in body.split("\n"):
        if not line.strip():
            if cur:
                groups.append(cur)
                cur = []
            continue
        t = plain(line).strip()
        if has_markup(t) or any(tok[0] == "tpl" for tok in tokenize(line)):
            raise ValueError(f"markup in 家訓 line {line!r}")
        cur.append(t)
    if cur:
        groups.append(cur)
    covered = [n for g in JIAXUN_GROUPS for n in g]
    if covered != list(range(1, len(groups) + 1)):
        raise ValueError(f"家訓 groups {covered} vs {len(groups)} couplet groups")
    tail = raw[raw.index("</poem>") + 7:raw.index("</onlyinclude>")]
    signature = plain(tail).strip().lstrip(":").strip()
    return {"groups": groups, "signature": signature}


# ------------------------------------------------------------------ 弟子規
DZG_SECTIONS = ["總序", "入則孝", "出則弟", "謹", "信", "汎愛眾", "親仁", "餘力學文"]
DZG_SECTION_EN = ["General preface", "At home, be filial", "Away from home, be respectful to elders",
                  "Be cautious", "Be trustworthy", "Love all people broadly", "Draw near to the humane",
                  "With strength to spare, study"]
# Sense groups: 1-based line numbers within each section (each line = four 3-character phrases).
DZG_GROUPS = {
    "總序": [(1, 2)],
    "入則孝": [(1, 2), (3, 4), (5, 6), (7, 8), (9,), (10, 11), (12,), (13, 14)],
    "出則弟": [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11,)],
    "謹": [(1,), (2,), (3, 4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15), (16, 17)],
    "信": [(1, 2), (3,), (4, 5), (6,), (7,), (8, 9), (10, 11), (12, 13), (14, 15)],
    "汎愛眾": [(1,), (2, 3), (4,), (5,), (6,), (7,), (8, 9), (10,), (11,), (12,), (13,), (14,), (15,)],
    "親仁": [(1, 2), (3, 4)],
    "餘力學文": [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12)],
}


def _render_dzg(line: str) -> tuple[str, list[str]]:
    """{{另|A|B}} -> A, with the note 「A」一作「B」 (the page renders B as a tooltip '一作「B」')."""
    out, notes = [], []
    for tok in tokenize(line):
        if tok[0] == "text":
            out.append(tok[1])
        elif tok[1] == "另":
            a, b = tok[2][0], tok[2][1]
            out.append(a)
            notes.append(f"「{a}」一作「{b}」（維基文庫頁面以提示框標示的異文）")
        else:
            raise ValueError(f"unexpected template {tok[1]!r}")
    t = plain("".join(out)).strip()
    if has_markup(t):
        raise ValueError(f"markup left {t!r}")
    return t, notes


def parse_dizigui(raw: str) -> dict:
    sections: dict[str, list[tuple[str, list[str]]]] = {}
    cur = None
    in_poem = False
    for line in raw.split("\n"):
        m = re.match(r"^==\s*(.*?)\s*==\s*$", line)
        if m:
            title, _ = _render_dzg(m.group(1))
            cur = title
            sections[cur] = []
            continue
        if line.strip() == "<poem>":
            in_poem = True
            continue
        if line.strip() == "</poem>":
            in_poem = False
            continue
        if in_poem and line.strip():
            sections[cur].append(_render_dzg(line.strip()))
    if list(sections) != DZG_SECTIONS:
        raise ValueError(f"弟子規 sections: {list(sections)}")
    for sec, groups in DZG_GROUPS.items():
        covered = [n for g in groups for n in g]
        if covered != list(range(1, len(sections[sec]) + 1)):
            raise ValueError(f"弟子規 {sec}: groups {covered} vs {len(sections[sec])} lines")
    return sections
