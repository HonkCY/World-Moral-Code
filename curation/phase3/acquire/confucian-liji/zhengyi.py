"""Units (節) of the 禮記 as divided in the 鄭玄注・孔穎達疏 transcriptions on zh.wikisource, and
the 鄭玄注 where the transcription marks it.

Four page formats occur:
  "yw"     禮記正義 卷1–14 (曲禮上/下, 檀弓上/下): 經 in {{yw|…}}, 注 in {{*|…}} followed (inside the
           same template) by "【疏】正義曰…"; one paragraph = one 節.  注 is cleanly separable.
  "shu"    the other 禮記正義 / 禮記注疏 pages: paragraphs of 經 and 注 run together (注 not marked),
           each followed by a "[疏]「AB」至「YZ」…" paragraph.  Only the division is used.
  "zhushu" 禮記註疏/王制: one line of 經+注 ("○注：…○音義：…") followed by a "疏　「AB」至「YZ」" line.
  "skqs"   禮記注疏 (四庫全書本) 卷14 (月令, 孟春 only): unpunctuated, each unit closed by 疏{{SK notes|…}}.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from wikitext import resolve_templates, strip_markup

# chapter number -> [(cache key, format, part of page: chapter heading to start at / stop at)]
PAGES: dict[int, list[tuple[str, str]]] = {
    1: [("01", "yw"), ("02", "yw"), ("03", "yw"), ("04", "yw"), ("05", "yw")],
    2: [("05", "yw"), ("06", "yw"), ("07", "yw")],
    3: [("08", "yw"), ("09", "yw"), ("10", "yw"), ("11", "yw")],
    4: [("12", "yw"), ("13", "yw"), ("14", "yw")],
    5: [("zhushu-wangzhi", "zhushu")],
    6: [("skqs-14", "skqs"), ("15", "shu"), ("16", "shu"), ("17", "shu")],
    7: [("18", "shu"), ("19", "shu")],
    8: [("20", "shu")],
    9: [("21", "shu"), ("22", "shu")],
    10: [("23", "shu"), ("24", "shu")],
    11: [("25", "shu"), ("26", "shu")],
    12: [("27", "shu"), ("28", "shu")],
    13: [("29", "shu"), ("30", "shu")],
    14: [("31", "shu")],
    15: [("32", "shu"), ("33", "shu")],
    16: [("34", "shu")],
    17: [("35", "shu")],
    18: [("36", "shu")],
    19: [("37", "shu"), ("38", "shu"), ("39", "shu")],
    20: [("40", "shu"), ("41", "shu")],
    21: [("42", "shu"), ("43", "shu")],
    22: [("44", "shu"), ("45", "shu")],
    23: [("46", "shu")],
    24: [("47", "shu"), ("48", "shu")],
    25: [("49", "shu")],
    26: [("50.1", "shu")],
    27: [("50.2", "shu")],
    28: [("50.3", "shu")],
    29: [("51.1", "shu")],
    30: [("51.2", "shu")],
    32: [("54", "shu")],
    33: [("55", "shu")],
    34: [("56.1", "shu")],
    35: [("56.2", "shu")],
    36: [("57.1", "shu")],
    37: [("57.2", "shu")],
    38: [("58", "shu")],
    39: [("59.1", "shu")],
    40: [("59.2", "shu")],
    41: [("59.3", "shu")],
    43: [("61.1", "shu")],
    44: [("61.2", "shu")],
    45: [("61.3", "shu")],
    46: [("62.1", "shu")],
    47: [("62.2", "shu")],
    48: [("63.1", "shu")],
    49: [("63.2", "shu")],
}
# page 05 holds the end of 曲禮上 and the start of 曲禮下 (split at the "== 曲禮下第二 ==" heading)
SPLIT_AT = {"05": "曲禮下第二"}


@dataclass
class Unit:
    page: str
    fmt: str
    raw: str                      # paragraph wikitext
    jing: str                     # 經 text (yw) or 經+注 mixed text (other formats), markup removed
    jing_exact: bool              # True if `jing` is 經 only
    zhu: list[str] = field(default_factory=list)   # 鄭玄注 blocks (yw format only)
    zhu_after: list[str] = field(default_factory=list)  # the 經 phrase each 注 block follows
    shu_range: tuple[str, str] | None = None        # 「AB」至「YZ」 of the 疏 that follows


def _top_templates(text: str):
    """Yield (start, end, inner) for each top-level {{…}} in text."""
    depth, start = 0, None
    i = 0
    while i < len(text) - 1:
        two = text[i:i + 2]
        if two == "{{":
            if depth == 0:
                start = i
            depth += 1
            i += 2
            continue
        if two == "}}" and depth:
            depth -= 1
            i += 2
            if depth == 0:
                yield start, i, text[start + 2:i - 2]
            continue
        i += 1


def _plain(text: str) -> str:
    return strip_markup(resolve_templates(strip_markup(text))).strip()


def _page(cache: Path, key: str) -> str:
    return json.loads((cache / "ws-zhengyi" / f"{key}.json").read_text(encoding="utf-8"))["content"]


def _chapter_part(content: str, key: str, chapter: int) -> str:
    if key in SPLIT_AT:
        head = SPLIT_AT[key]
        m = re.search(r"^=+\s*" + re.escape(head) + r"\s*=+\s*$", content, flags=re.M)
        if not m:
            raise ValueError(f"heading {head} not found on page {key}")
        line_start = m.start()
        return content[line_start:] if chapter == 2 else content[:line_start]
    return content


def _units_yw(content: str, key: str) -> list[Unit]:
    out = []
    for para in re.split(r"\n\s*\n", content):
        if "{{yw|" not in para:
            continue
        jing, zhu, after = [], [], []
        for st, en, inner in _top_templates(para):
            name = inner.split("|", 1)[0].strip()
            body = inner.split("|", 1)[1] if "|" in inner else ""
            if name == "yw":
                jing.append(_plain(body))
            elif name == "*":
                note = body.split("【疏】", 1)[0]
                note = _plain(note).rstrip("　 ")
                if note:
                    zhu.append(note)
                    after.append(jing[-1] if jing else "")
        out.append(Unit(key, "yw", para, "".join(jing), True, zhu, after))
    return out


_SHU_HEAD = re.compile(r"^(?:\[疏\]|疏)\s*(注)?\s*「([^」]*)」(?:至「([^」]*)」)?")


def _units_shu(content: str, key: str, fmt: str) -> list[Unit]:
    body = re.sub(r"^\{\{header.*?\n\}\}", "", content, flags=re.S | re.I)
    paras = [p.strip() for p in re.split(r"\n", body) if p.strip()]
    out: list[Unit] = []
    for p in paras:
        t = p.lstrip("　 ")
        if t.startswith("{{") and t.endswith("}}") and "yw|" not in t:
            continue
        if t.startswith(("[疏]", "疏　", "疏 ")):
            m = _SHU_HEAD.match(t)
            if m and out and not m.group(1) and out[-1].shu_range is None:
                out[-1].shu_range = (m.group(2), m.group(3) or m.group(2))
            continue
        if t.startswith(("陸曰", "[[", "=", "<", "○")):
            continue
        txt = _plain(t)
        if not re.search(r"[一-鿿]", txt):
            continue
        out.append(Unit(key, fmt, p, txt, False))
    return out


def _units_skqs(content: str, key: str) -> list[Unit]:
    m = re.search(r"\{\{SK anchor\|月令\}\}\s*\n(.*?)\n", content, flags=re.S)
    line = m.group(1)
    out = []
    pos = 0
    for st, en, inner in _top_templates(line):
        if not inner.startswith("SK notes|"):
            continue
        if line[max(0, st - 1):st] != "疏":
            continue
        raw = line[pos:st - 1]
        pos = en
        # 經 + "注" + 注 + "音義" + {{SK notes|…}}: drop the bracketed 音義 notes for matching
        txt = _plain(re.sub(r"\{\{SK notes\|[^{}]*\}\}", "", raw))
        out.append(Unit(key, "skqs", raw, txt.lstrip("　 "), False))
    return out


def chapter_units(cache: Path, chapter: int) -> list[Unit]:
    units: list[Unit] = []
    for key, fmt in PAGES.get(chapter, []):
        content = _chapter_part(_page(cache, key), key, chapter)
        if fmt == "yw":
            units += _units_yw(content, key)
        elif fmt in ("shu", "zhushu"):
            units += _units_shu(content, key, fmt)
        elif fmt == "skqs":
            units += _units_skqs(content, key)
    return units
