"""Reader for the SBL Greek New Testament (LogosBible/SBLGNT on GitHub).

Verse text comes from data/sblgnt/text/<Book>.txt ("Matt 5:38<TAB>text"); paragraph structure
comes from data/sblgnt/xml/<Book>.xml (<p> elements containing <verse-number id="Matthew 5:38">).

Cleaning performed (and nothing else):
  * the variation-unit sigla ⸀ ⸁ ⸂ ⸃ ⸄ ⸅ (and the digit that numbers a repeated ⸀, e.g. "⸀1")
    are removed, as in the phase-1 Matthew extraction;
  * whitespace is collapsed.  Editorial brackets [ ] and double brackets ⟦ ⟧ (passages the
    editor regards as later additions, e.g. Mark 16:9–20, John 7:53–8:11) are kept.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET

SIGLA_RE = re.compile(r"[⸀⸁⸂⸃⸄⸅]\d?")


def parse_text(path) -> dict[tuple[int, int], str]:
    out = {}
    with open(path, encoding="utf-8-sig") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if "\t" not in line:
                continue                      # book title line
            ref, text = line.split("\t", 1)
            cv = ref.rsplit(" ", 1)[1]
            c, v = cv.split(":")
            text = SIGLA_RE.sub("", text)
            out[(int(c), int(v))] = re.sub(r"\s+", " ", text).strip()
    return out


def paragraph_starts(path) -> set[tuple[int, int]]:
    """Verses that begin a <p> paragraph in the SBLGNT XML."""
    root = ET.parse(path).getroot()
    starts = set()
    for p in root.iter("p"):
        for ch in p:
            if ch.tag == "verse-number":
                cv = ch.get("id").rsplit(" ", 1)[1]
                c, v = cv.split(":")
                # only if the verse number is the first content of the paragraph
                first = next(iter(p), None)
                if first is ch:
                    starts.add((int(c), int(v)))
                break
    return starts
