"""Bhagavad Gītā sources: GRETIL Sanskrit (BORI critical edition as revised by J. Smith, from the
Tokunaga e-text) and K. T. Telang's translation (SBE 8, 1882; sacred-texts.com).

The Sanskrit is parsed into verses (with the speaker formula 'X uvāca' that the edition attaches
to a verse number).  Telang's chapter text is parsed into a sequence of blocks: speaker headings
("The Deity said:") and prose paragraphs; page-break splits are rejoined.
"""

from __future__ import annotations

import re

import common as C

BHG_FILE = C.GRETIL_DIR / "1_sanskr" / "2_epic" / "mbh" / "ext" / "bhgce__u.htm"
TELANG_PAGES = {ch: f"hin/sbe08/sbe08{ch + 2:02d}.htm" for ch in range(1, 19)}

_LINE = re.compile(r"^(.*?)\s+Bhg_(\d\d)\.(\d\d\d)([ace]?)\s+\[=MBh_06,(\d\d\d)\.(\d\d\d)([ace]?)\]$")


def sanskrit() -> dict[int, list[dict]]:
    """chapter -> [{'v': verse, 'speaker': str|None, 'text': str, 'mbh': '6.23.1'}]"""
    raw = BHG_FILE.read_text(encoding="utf-8")
    out: dict[int, dict[int, dict]] = {}
    for line in raw.split("<BR>"):
        line = C.nfc(line.strip())
        m = _LINE.match(line)
        if not m:
            continue
        text, ch, v, pada, mch, mv, mpada = m.groups()
        ch, v = int(ch), int(v)
        rec = out.setdefault(ch, {}).setdefault(v, {"v": v, "speaker": None, "half": [],
                                                     "mbh": f"6.{int(mch)}.{int(mv)}"})
        if pada == "":
            rec["speaker"] = text                     # 'X uvāca' line carries the bare verse number
        else:
            rec["half"].append(text)
    res: dict[int, list[dict]] = {}
    for ch, verses in out.items():
        rows = []
        for v in sorted(verses):
            r = verses[v]
            rows.append({"v": v, "speaker": r["speaker"], "text": " ".join(r["half"]), "mbh": r["mbh"]})
        res[ch] = rows
    return res


def telang(ch: int) -> str:
    """Telang's translation of one chapter as one string: speaker headings and paragraphs joined
    by single spaces (paragraphs split by page breaks are thereby rejoined)."""
    parts = []
    for b in C.st_blocks(TELANG_PAGES[ch]):
        if b["tag"] != "P":
            continue
        t = b["text"]
        if t.startswith("[paragraph continues]"):
            t = t[len("[paragraph continues]"):].strip()
        parts.append(t)
    return C.ws(" ".join(parts))


def telang_heads(ch: int) -> list[str]:
    return [b["text"] for b in C.st_blocks(TELANG_PAGES[ch]) if b["tag"].startswith("H")]
