"""Render Perseus EpiDoc/TEI elements to plain text (group stoic-roman).

Cleaning policy (recorded in every work's `notes`):

* markup is stripped and its text content kept (q, quote, hi, emph, foreign, title, placeName,
  bibl, cit, sp, speaker, ...).  No quotation marks are added for <q>/<quote> (the Perseus files
  declare <quotation marks="none"/>: the marks are not in the transcription).
* <del>X</del> (editor's deletion, printed in square brackets)      -> "[X]"
* <add>X</add> (editor's supplement, printed in angle brackets)     -> "⟨X⟩"
  except <add resp="perseus"> (supplied by the Perseus encoders, not in the printed edition) -> dropped
* <choice><sic>X</sic><corr>Y</corr></choice> (Perseus correction of a transcription error) -> "Y"
* a bare <sic>X</sic> (editor's doubt about a reading)              -> "X" (marker dropped)
* <gap rend="R"/> (lacuna / omission shown as dots in print)        -> R (whitespace-trimmed);
  <gap/> without @rend                                              -> "" (nothing printed)
* <lb/> and verse lines <l>                                         -> line breaks
* <pb/>, <milestone/>, <label> (page numbers, section-number labels) -> dropped
* <note>                                                            -> removed from the text; collected
  separately (translators' notes become commentary blocks; apparatus notes are discarded)
* whitespace is collapsed to single spaces (line breaks kept for verse and paragraph breaks).
"""
from __future__ import annotations

import re
import unicodedata
import xml.etree.ElementTree as ET

TEI = "{http://www.tei-c.org/ns/1.0}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
NL = "\u2028"          # placeholder for a hard line break while whitespace is collapsed
CUT = "\u2063"         # placeholder where an element was removed (note, label, empty gap)
PB = "\u2064"          # placeholder for a page break (<pb/>): a word hyphenated across it is rejoined

DROP = {"pb", "milestone", "label", "figure", "graphic"}
MS_OPEN, MS_CLOSE = "\ue000", "\ue001"        # milestone markers (markers=True)
NOTE_OPEN, NOTE_CLOSE = "\ue002", "\ue003"    # note-position markers (markers=True)
MS_RE = re.compile(MS_OPEN + r"([^:" + MS_CLOSE + r"]+):([^" + MS_CLOSE + r"]*)" + MS_CLOSE)
NOTE_RE = re.compile(NOTE_OPEN + r"(\d+)" + NOTE_CLOSE)


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse(path) -> ET.Element:
    return ET.parse(path).getroot()


BETA_LETTERS = dict(zip("abgdezhqiklmncoprstufxyw", "αβγδεζηθικλμνξοπρστυφχψω"))
BETA_MARKS = {")": "\u0313", "(": "\u0314", "/": "\u0301", "\\": "\u0300", "=": "\u0342",
              "+": "\u0308", "|": "\u0345"}


def beta_to_unicode(s: str) -> str:
    """Mechanical transcoding of (lower-case) Perseus Beta Code to Unicode Greek, NFC."""
    out = []
    for ch in s:
        low = ch.lower()
        if low in BETA_LETTERS:
            out.append(BETA_LETTERS[low])
        elif ch in BETA_MARKS:
            out.append(BETA_MARKS[ch])
        else:
            out.append(ch)
    t = "".join(out)
    t = re.sub(r"σ(?![\u0300-\u036f]*[α-ω])", "ς", t)        # final sigma
    return unicodedata.normalize("NFC", t)


class Renderer:
    """Turns TEI elements into text.  Notes met on the way are appended to `self.notes`
    (as rendered strings, in document order) together with their @type."""

    def __init__(self, keep_notes: bool = True, quotes: str | None = None, markers: bool = False):
        """quotes=None: <q>/<quote> rendered without marks; quotes="english": “…” (nested ‘…’).
        markers=True: milestones are rendered as MS_OPEN unit:n MS_CLOSE and notes as
        NOTE_OPEN index NOTE_CLOSE, so that a caller can split the stream (see split_markers)."""
        self.keep_notes = keep_notes
        self.quotes = quotes
        self.markers = markers
        self.qdepth = 0
        self.notes: list[tuple[str | None, str]] = []
        self.stats: dict[str, int] = {}

    def _count(self, key: str) -> None:
        self.stats[key] = self.stats.get(key, 0) + 1

    def inner(self, el: ET.Element) -> str:
        s = el.text or ""
        for ch in el:
            s += self.node(ch)
            s += ch.tail or ""
        return s

    def node(self, el: ET.Element) -> str:
        tag = local(el.tag)
        if tag == "pb":
            return PB
        if tag == "milestone" and self.markers:
            return f"{MS_OPEN}{el.get('unit')}:{el.get('n')}{MS_CLOSE}"
        if tag in DROP:
            if tag == "label":
                self._count("label_dropped")
            return CUT
        if tag == "note":
            self._count("note")
            if self.keep_notes:
                sub = Renderer(keep_notes=False, quotes=self.quotes)
                txt = finish(sub.note_text(el))
                if txt:
                    self.notes.append((el.get("type"), txt))
                    if self.markers:
                        return f"{NOTE_OPEN}{len(self.notes) - 1}{NOTE_CLOSE}"
            return CUT
        if tag == "del":
            self._count("del")
            return "[" + self.inner(el) + "]"
        if tag == "add":
            if el.get("resp") == "perseus":
                self._count("add_perseus_dropped")
                return CUT
            self._count("add")
            return "⟨" + self.inner(el) + "⟩"
        if tag == "choice":
            self._count("choice")
            for want in ("corr", "reg", "expan"):
                for ch in el:
                    if local(ch.tag) == want:
                        return self.inner(ch)
            return self.inner(el[0]) if len(el) else ""
        if tag == "sic":
            self._count("sic")
            return self.inner(el)
        if tag == "gap":
            self._count("gap")
            rend = (el.get("rend") or "").strip()
            return (" " + rend + " ") if rend else CUT
        if tag == "lb":
            return NL
        if tag == "l":
            return NL + self.inner(el) + NL
        if tag in ("p", "lg", "head"):
            return NL + self.inner(el) + NL
        block = el.get("rend", "").find("blockquote") >= 0 or any(
            local(d.tag) in ("l", "lg", "p") for d in el.iter() if d is not el)
        if tag == "quote" and block:
            return NL + self.inner(el) + NL
        if tag in ("q", "quote") and self.quotes == "english":
            self._count("quote_marks")
            o, c = ("“", "”") if self.qdepth % 2 == 0 else ("‘", "’")
            self.qdepth += 1
            try:
                return o + self.inner(el) + c
            finally:
                self.qdepth -= 1
        if tag == "foreign" and el.get(XML_LANG) == "greek":
            self._count("betacode")
            return beta_to_unicode(self.inner(el))
        return self.inner(el)

    def note_text(self, el: ET.Element) -> str:
        return self.inner(el)


_WS = re.compile(r"[ \t\r\n\f\v ]+")


def finish(s: str) -> str:
    """Collapse whitespace; keep hard line breaks (verse, paragraphs) as single '\n'.
    Where an element was removed (CUT) right before punctuation, the whitespace that the
    removal left in front of the punctuation mark is dropped as well."""
    s = re.sub(r"(\w)-[ \t\r\n]*" + PB + r"[ \t\r\n]*(?=[a-z])", r"\1", s)   # philo- <pb/> sopher
    s = s.replace(PB, CUT)
    s = re.sub(r"[ \t\r\n\f\v\u00a0]*" + CUT + r"[ \t\r\n\f\v\u00a0" + CUT + r"]*(?=[,.;:·!?)\]])", "", s)
    s = s.replace(CUT, "")
    s = _WS.sub(" ", s)
    parts = [p.strip() for p in s.split(NL)]
    parts = [p for p in parts if p]
    return "\n".join(parts)


def render(el: ET.Element, keep_notes: bool = True, quotes: str | None = None
           ) -> tuple[str, list[tuple[str | None, str]], dict]:
    r = Renderer(keep_notes=keep_notes, quotes=quotes)
    txt = finish(r.inner(el))
    return txt, r.notes, r.stats


def children(el: ET.Element, tag: str | None = None, subtype: str | None = None) -> list[ET.Element]:
    out = []
    for ch in el:
        if tag and local(ch.tag) != tag:
            continue
        if subtype and ch.get("subtype") != subtype:
            continue
        out.append(ch)
    return out


def body(root: ET.Element) -> ET.Element:
    b = root.find(f".//{TEI}body")
    assert b is not None
    return b


def split_markers(raw: str, unit: str) -> list[tuple[str | None, str]]:
    """Split a raw (unfinished) rendered stream at milestones of `unit`.
    Returns [(n or None for text before the first milestone, raw piece)]."""
    out: list[tuple[str | None, str]] = []
    pos = 0
    cur = None
    for m in MS_RE.finditer(raw):
        if m.group(1) != unit:
            continue
        out.append((cur, raw[pos:m.start()]))
        cur = m.group(2)
        pos = m.end()
    out.append((cur, raw[pos:]))
    return out


def finish_piece(raw: str) -> tuple[str, list[int], list[tuple[str, str, int]]]:
    """Finish one piece of a marker stream: returns (text, note indices in order,
    [(unit, n, char offset in the finished text)] for the remaining milestones)."""
    notes = [int(x) for x in NOTE_RE.findall(raw)]
    raw = NOTE_RE.sub(CUT, raw)
    ms = []
    # measure milestone offsets on the finished text: finish the prefix before each milestone
    for m in MS_RE.finditer(raw):
        prefix = MS_RE.sub("", raw[:m.start()])
        ms.append((m.group(1), m.group(2), len(finish(prefix))))
    return finish(MS_RE.sub("", raw)), notes, ms
