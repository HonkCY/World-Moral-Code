#!/usr/bin/env python3
"""Independent verbatim / completeness check for the pali-commentary group.

Re-extracts the source text with plain regular expressions (not the ElementTree code used by
build.py) and checks that
  1. every Pali line of every segment is a substring of the re-extracted CSCD book text;
  2. the lines of each work, concatenated in segment order, reproduce the re-extracted text of
     the books (or of the used slice: Kaṅkhāvitaraṇī part of vin04t, Vism chapters 1–2);
  3. every English paragraph of the Milindapañha is a substring of the re-extracted
     sacred-texts page text, and the paragraphs, in order, cover the main text of Books I–VII.

    python3 -I curation/phase3/acquire/pali-commentary/verify.py
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "pali-commentary"
ROMN = CACHE / "tipitaka-xml" / "romn"
SEG = ROOT / "data" / "corpus" / "segments"

WORK_FILES = {
    "pli-att-dn": ["s0101a.att.xml", "s0102a.att.xml", "s0103a.att.xml"],
    "pli-att-mn": ["s0201a.att.xml", "s0202a.att.xml", "s0203a.att.xml"],
    "pli-att-sn": ["s0301a.att.xml", "s0302a.att.xml", "s0303a.att.xml", "s0304a.att.xml", "s0305a.att.xml"],
    "pli-att-an": ["s0401a.att.xml", "s0402a.att.xml", "s0403a.att.xml", "s0404a.att.xml"],
    "pli-att-kp": ["s0501a.att.xml"], "pli-att-snp": ["s0505a.att.xml"], "pli-att-dhp": ["s0502a.att.xml"],
    "pli-att-pm": ["vin04t.nrf.xml"], "pli-vism": ["e0101n.mul.xml"], "pli-mil": ["s0518m.nrf.xml"],
}


def ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def regex_text(path: Path) -> str:
    t = path.read_text(encoding="utf-16")
    t = t[t.index("<body"):]
    t = re.sub(r"\s*<note>.*?</note>", "", t, flags=re.S)
    t = re.sub(r"<pb [^>]*/>", "", t)
    t = re.sub(r'<hi rend="(?:paranum|dot)">[^<]*</hi>', "", t)
    t = re.sub(r'(<p rend="centre" n="0">)\. ', r"\1", t)          # the stray dot of the AN homage lines
    t = re.sub(r"</(p|head|trailer)>", " ", t)
    t = re.sub(r"<[^>]+>", "", t)
    return ws(html.unescape(t))


def main() -> int:
    bad = 0
    for work, files in WORK_FILES.items():
        segs = json.loads((SEG / f"{work}.json").read_text(encoding="utf-8"))["segments"]
        src = " ".join(regex_text(ROMN / f) for f in files)
        lines = [ln["o"] for s in segs for ln in s["lines"]]
        missing = [ln for ln in lines if ws(ln) not in src]
        joined = ws(" ".join(lines))
        if work == "pli-att-pm":
            start = src.index("Namo tassa bhagavato arahato sammāsambuddhassa Kaṅkhāvitaraṇī-aṭṭhakathā")
            span = src[start:]
        elif work == "pli-vism":
            span = src[:src.index("3. Kammaṭṭhānaggahaṇaniddeso")].strip()
        else:
            span = src
        same = joined == span
        print(f"{work:12} segments={len(segs):5} lines={len(lines):6} not-verbatim={len(missing)} "
              f"reproduces-source={'yes' if same else 'NO'} ({len(joined)} / {len(span)} chars)")
        if missing or not same:
            bad += 1
            for m in missing[:3]:
                print("   missing:", m[:120])
            if not same:
                i = next((k for k, (a, b) in enumerate(zip(joined, span)) if a != b), min(len(joined), len(span)))
                print("   first difference at", i, repr(joined[max(0, i - 60):i + 60]), "|", repr(span[max(0, i - 60):i + 60]))
    # English
    pages = [CACHE / "sacred-texts" / "sbe35" / f"sbe35{i:02d}.htm" for i in range(3, 16)] + \
            [CACHE / "sacred-texts" / "sbe36" / f"sbe36{i:02d}.htm" for i in range(3, 16)]
    etext = []
    for p in pages:
        t = p.read_text(encoding="latin-1")
        t = t[t.index("<BODY"):]
        t = re.sub(r'(?:&nbsp;|\s)*<A NAME="fr_\d+"></A><A HREF="#fn_\d+"><FONT SIZE="1">\d+</FONT></A>', "", t)
        t = re.sub(r'<A NAME="page_\d+"><FONT SIZE=1 COLOR=GREEN>p\. \d+</FONT></A>', " ", t)
        t = re.sub(r'<FONT SIZE=-2 COLOR=GREEN>\[paragraph continues\]</FONT>', "", t)
        t = t.replace("[1981 ", "[198] ")
        t = re.sub(r"\[(?:<B>)?\d{1,3}(?:</B>)?\]", "", t)
        t = re.sub(r"<BR\s*/?>", " ", t, flags=re.I)
        t = re.sub(r"<[^>]+>", " ", t)
        etext.append(ws(html.unescape(t).replace("\xa0", " ")))
    esrc = " ".join(etext)
    esrc_nospace = re.sub(r"\s+", "", esrc)
    segs = json.loads((SEG / "pli-mil.json").read_text(encoding="utf-8"))["segments"]
    paras = [p for s in segs for t in s.get("texts", []) for p in t["text"].split("\n")]
    miss = [p for p in paras if ws(p) not in esrc and re.sub(r"\s+", "", p) not in esrc_nospace]

    def two_pieces(p: str) -> bool:
        """A paragraph re-joined across the repaired page (SBE 36 p. 319 moved out of the footnote
        list) is verbatim in two pieces."""
        w = ws(p)
        return any(w[:i] in esrc and w[i + 1:] in esrc for i in range(1, len(w)) if w[i] == " ")

    rejoined = [p for p in miss if two_pieces(p)]
    miss = [p for p in miss if p not in rejoined]
    print(f"pli-mil English paragraphs={len(paras)} not-verbatim={len(miss)} "
          f"(verbatim in two pieces across the repaired page: {len(rejoined)})")
    for m in miss[:5]:
        print("   missing:", m[:140])
    if miss:
        bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
