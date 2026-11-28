"""zh.wikisource 四庫全書本 transcriptions of 墨子 and 韓非子 (group mohism-legalism): plain juan text
for the completeness check (verify.py) and for the variant notes that quote it (build.py)."""
from __future__ import annotations

import re
from pathlib import Path

CACHE = Path(__file__).resolve().parents[4] / ".cache" / "sources" / "mohism-legalism"


def _raw_rel(title: str) -> str:
    return "zhws/raw/" + title.replace("/", "__").replace(" ", "_").replace(":", "_") + ".wiki"


PUNCT = re.compile(r"[，。、；：？！「」『』“”‘’《》〈〉（）()‧・·…—\-\s,.;:!?□○]")
FOLD = str.maketrans({"爲": "為", "衆": "眾", "於": "于", "脩": "修", "曽": "曾", "逺": "遠", "髙": "高",
                      "徳": "德", "寳": "寶", "乗": "乘", "盖": "蓋", "䛕": "諛", "閒": "間", "䘮": "喪",
                      "强": "強", "彊": "強", "敎": "教", "吿": "告", "絶": "絕", "説": "說", "賔": "賓",
                      "况": "況", "冦": "寇", "尒": "爾", "亓": "其", "姦": "奸", "効": "效", "㓕": "滅",
                      "勅": "敕", "鬭": "鬥", "鬬": "鬥", "竪": "豎", "叅": "參", "叄": "參", "峯": "峰",
                      "隣": "鄰", "衛": "衞", "囘": "回", "迹": "跡", "蹟": "跡", "皁": "皂", "䝉": "蒙",
                      "黒": "黑", "冨": "富", "恠": "怪", "旣": "既", "卽": "即", "淸": "清", "靑": "青",
                      "禄": "祿", "内": "內", "羣": "群", "户": "戶", "荆": "荊", "臯": "皋", "槨": "椁",
                      "悳": "德", "壻": "婿", "觧": "解", "辤": "辭", "辝": "辭", "醻": "酬", "畧": "略"})


def plain(s: str) -> str:
    return PUNCT.sub("", s).translate(FOLD)


def skqs_juan(work: str, j: int, start: str | None = None, end: str | None = None) -> str:
    """Plain text of one juan (titles, notes, anchors removed).  `start` / `end`: markers in the
    page wikitext; only the text after the first `start` / before the first `end` is used."""
    raw = (CACHE / _raw_rel(f"{work} (四庫全書本)/卷{j:02d}")).read_text(encoding="utf-8")
    m = re.search(r"<onlyinclude>(.*?)</onlyinclude>", raw, flags=re.S)
    body = m.group(1) if m else raw
    if start:
        body = body[body.index(start) + len(start):]
    if end:
        body = body[:body.index(end)]
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"\{\{SK notes\|(?:[^{}]|\{\{[^{}]*\}\})*\}\}", "", body)   # small-type notes
    body = re.sub(r"\{\{SK anchor\|[^{}]*\}\}", "\n", body)                  # titles used as anchors
    body = re.sub(r"\{\{SKchar\|[^{}]*\}\}", "□", body)
    body = re.sub(r"\{\{[^{}]*\}\}", "", body)
    body = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", body)
    body = re.sub(r"</?poem>", "\n", body)
    keep = []
    for line in body.split("\n"):
        t = line.strip().strip("　")
        if not t or t == "欽定四庫全書" or re.fullmatch(rf"{work}卷[一二三四五六七八九十]+", t):
            continue
        if re.fullmatch(r"[一-鿿]{1,10}第[一二三四五六七八九十]+", t) and len(t) <= 12:
            continue                                                       # chapter title line
        if re.search(r"(撰|注)$", t) and len(t) < 20:
            continue
        keep.append(t)
    return "".join(keep)


def plain_map(s: str) -> tuple[str, list[int]]:
    """(plain(s), index in s of every character of plain(s))"""
    out, idx = [], []
    for k, c in enumerate(s):
        if not PUNCT.match(c):
            out.append(c.translate(FOLD))
            idx.append(k)
    return "".join(out), idx


def find_raw(work: str, j: int, folded: str) -> str:
    """The passage of the 四庫本 juan whose plain/folded form is `folded`, as printed (unique)."""
    raw = skqs_juan(work, j)
    p, idx = plain_map(raw)
    k = p.find(folded)
    if k < 0 or p.find(folded, k + 1) >= 0:
        raise ValueError(f"{work} 卷{j}: passage not found exactly once: {folded}")
    return raw[idx[k]:idx[k + len(folded) - 1] + 1]
