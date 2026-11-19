"""Reader for the Open Scriptures Hebrew Bible (OSHB) OSIS files: text only.

For every verse it returns the consonantal text with points and accents exactly as in the source,
plus the Masoretic paragraph marks (petuchah פ / setumah ס) and the share of Aramaic words.

Cleaning performed (and nothing else):
  * morphology markup removed: the "/" morpheme separators inside <w> are deleted, and the
    lemma / morph / id attributes are not used for text;
  * <note> elements (WLC textual notes, KJV versification notes, Qere readings, alternative
    accents) are removed, so the main-line text (Ketiv where Ketiv/Qere differ) is kept;
  * Masoretic paragraph marks (<seg type="x-pe">פ</seg>, <seg type="x-samekh">ס</seg>) are taken
    out of the verse text and recorded as structure (`para_after`);
  * maqqef (־), paseq (׀), sof pasuq (׃), inverted nun (׆) and large / small / suspended letters
    are kept as characters (their <seg> wrapper is dropped);
  * whitespace between words is collapsed to one space.  No Unicode normalisation is applied
    (the OSHB README warns against NFC for this text).
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass

NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"


@dataclass
class HVerse:
    book: str
    chapter: int
    verse: int
    text: str
    para_after: str | None      # "p" (petuchah), "s" (setumah) or None — mark at the end of the verse
    para_inside: bool           # a paragraph mark in the middle of the verse (pisqa be'emtsa pasuq)
    aramaic_share: float        # share of words whose morph code starts with "A"


def _text_of(el) -> str:
    """Text of an element, dropping nested notes (and morpheme slashes in <w>)."""
    out = [el.text or ""]
    for ch in el:
        if ch.tag == NS + "note":
            out.append(ch.tail or "")
            continue
        out.append(_text_of(ch))
        out.append(ch.tail or "")
    return "".join(out)


def parse_book(path) -> list[HVerse]:
    tree = ET.parse(path)
    out: list[HVerse] = []
    for v in tree.iter(NS + "verse"):
        osis = v.get("osisID")
        book, c, n = osis.split(".")
        parts: list[str] = []
        words = aramaic = 0
        marks: list[tuple[int, str]] = []        # (position among children, kind)
        children = list(v)
        for i, ch in enumerate(children):
            tag = ch.tag.replace(NS, "")
            if tag == "w":
                words += 1
                if (ch.get("morph") or "").startswith("A"):
                    aramaic += 1
                parts.append(_text_of(ch).replace("/", ""))
            elif tag == "seg":
                kind = ch.get("type")
                if kind in ("x-pe", "x-samekh"):
                    marks.append((i, "p" if kind == "x-pe" else "s"))
                    parts.append(" ")
                else:
                    parts.append(_text_of(ch))
            elif tag == "note":
                pass
            else:
                raise ValueError(f"{osis}: unexpected element {tag}")
            tail = ch.tail or ""
            if tail.strip():
                raise ValueError(f"{osis}: unexpected text {tail!r}")
            if tail and tail.isspace():
                parts.append(" ")
        text = re.sub(r"\s+", " ", "".join(parts)).strip()
        # paragraph mark at the end = nothing but whitespace / notes after it
        para_after = None
        para_inside = False
        for i, kind in marks:
            rest = [x for x in children[i + 1:] if x.tag.replace(NS, "") not in ("note",)]
            if not rest:
                para_after = kind
            else:
                para_inside = True
        out.append(HVerse(book, int(c), int(n), text, para_after, para_inside,
                          aramaic / words if words else 0.0))
    return out


def parse_versemap(path) -> dict[str, list[tuple[str, str, str]]]:
    """{book: [(wlc_ref, kjv_ref, type)]} from OSHB wlc/VerseMap.xml (refs like "Gen.32.1", "1Kgs.18.34!a")."""
    tree = ET.parse(path)
    out: dict[str, list] = {}
    for b in tree.getroot():
        if not b.tag.endswith("book"):
            continue
        rows = []
        for v in b:
            if v.tag.endswith("verse"):
                rows.append((v.get("wlc"), v.get("kjv"), v.get("type")))
        out[b.get("osisID")] = rows
    return out
