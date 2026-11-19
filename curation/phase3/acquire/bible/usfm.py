"""Minimal USFM reader for the ebible.org USFM files used by the bible group.

Returns, per book, the verses of every chapter with their verbatim text (markup removed)
and the paragraph structure around them (which paragraph / heading markers precede each verse).

Cleaning performed (and nothing else):
  * footnotes (\\f … \\f*), endnotes (\\fe … \\fe*) and cross references (\\x … \\x*) are removed;
  * USFM 3 word attributes (``|strong="G1234"`` …) are removed;
  * character-style markers (\\w, \\wj, \\add, \\pn, \\nd, \\qs, \\k, \\bk, \\+…) are removed and
    their content kept;
  * headings (\\s, \\ms, \\mr, \\r, \\sp, \\qa), book headers and introductions are not verse text;
    they are recorded as structure only.  \\d (psalm superscriptions) is kept separately as the
    chapter title;
  * whitespace is collapsed to single spaces (poetry line breaks become spaces).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

NOTE_RE = re.compile(r"\\(f|fe|x|ef|ex)\s.*?\\\1\*", re.S)
ATTR_RE = re.compile(r"\|[^\\|]*?(?=\\\+?[a-z]+[0-9]*\*)")
TOKEN_RE = re.compile(r"\\(\+?[a-z]+[0-9]*)(\*|[ \t]?)|([^\\]+)")   # one space after an opening marker is a delimiter
VNUM_RE = re.compile(r"\s*(\d+[a-z]?(?:[-–]\d+[a-z]?)?)\s?")
CNUM_RE = re.compile(r"\s*(\d+)")

# markers whose content runs to the end of the line and is NOT verse text
HEADER_MARKERS = {"id", "ide", "h", "h1", "h2", "toc1", "toc2", "toc3", "toca1", "toca2", "toca3",
                  "mt", "mt1", "mt2", "mt3", "mt4", "mte", "mte1", "mte2", "imt", "imt1", "imt2",
                  "is", "is1", "is2", "ip", "ipi", "im", "imi", "ipq", "imq", "ipr", "iq", "iq1",
                  "iq2", "ib", "ili", "ili1", "ili2", "iot", "io", "io1", "io2", "ior", "iex", "ie",
                  "rem", "sts", "usfm", "cl", "cd", "cp", "ca"}
HEADING_MARKERS = {"s", "s1", "s2", "s3", "s4", "ms", "ms1", "ms2", "mr", "sr", "r", "sp", "qa",
                   "sd", "sd1", "sd2", "d"}
PARA_MARKERS = {"p", "m", "pi", "pi1", "pi2", "pi3", "pmo", "pm", "pmc", "pmr", "po", "pr", "pc",
                "cls", "li", "li1", "li2", "li3", "lh", "lf", "lim", "lim1", "lim2", "q", "q1", "q2",
                "q3", "q4", "qc", "qr", "qm", "qm1", "qm2", "qd", "nb", "b", "mi", "ph", "ph1", "ph2",
                "tr", "pb"}


@dataclass
class Verse:
    chapter: int
    num: str                      # "13", "13-14" (range in source), "1b" (lettered)
    text: str = ""
    breaks: set = field(default_factory=set)        # markers between the previous verse's text and this one
    headings: list = field(default_factory=list)    # heading texts immediately before this verse
    inner: set = field(default_factory=set)         # paragraph markers inside the verse


@dataclass
class Chapter:
    num: int
    title: str | None = None      # \d before the first verse (psalm superscription)
    verses: list = field(default_factory=list)
    title_from_text: bool = False  # title came from unnumbered paragraph text, not \d


@dataclass
class Book:
    code: str
    chapters: dict = field(default_factory=dict)


def _clean_inline(s: str) -> str:
    s = TOKEN_RE.sub(lambda m: m.group(3) if m.group(3) is not None else "", s)
    return re.sub(r"\s+", " ", s).strip()


def parse(path, code: str | None = None, heading_d_chapters: set | None = None, cjk: bool = False) -> Book:
    """Parse one USFM file.  `heading_d_chapters`: chapters in which \\d lines are stanza headings
    (Psalm 119's ALEPH, BETH …) rather than a superscription."""
    raw = open(path, encoding="utf-8-sig").read()
    raw = NOTE_RE.sub("", raw)
    raw = ATTR_RE.sub("", raw)
    book = Book(code or "")
    chap: Chapter | None = None
    verse: Verse | None = None
    pending: set = set()
    pending_head: list = []
    for line in raw.split("\n"):
        s = line.strip()
        if not s:
            continue
        m = re.match(r"\\([a-z]+[0-9]*)(?:\s+|$)(.*)$", s)
        if m and m.group(1) == "id" and not book.code:
            book.code = m.group(2).split()[0]
        if m and m.group(1) in HEADER_MARKERS:
            continue
        if m and m.group(1) in HEADING_MARKERS:
            mk, content = m.group(1), _clean_inline(m.group(2))
            if mk == "d" and chap is not None and not chap.verses and not (
                    heading_d_chapters and chap.num in heading_d_chapters):
                chap.title = (chap.title + " " + content).strip() if chap.title else content
                pending.add("d")
            else:
                pending.add(re.sub(r"\d", "", mk))
                if content and mk not in ("r",):
                    pending_head.append(content)
            continue
        if verse is not None and verse.text:
            verse.text += " "          # a new source line inside a verse = a line break
        for tok in TOKEN_RE.finditer(s):
            mk, star, text = tok.group(1), tok.group(2), tok.group(3)
            if mk is not None:
                if star == "*":
                    continue
                base = mk.lstrip("+")
                if base == "c":
                    continue           # number handled with the following text token
                if base == "v":
                    continue
                if base in PARA_MARKERS:
                    pending.add(re.sub(r"\d", "", base))
                continue               # character marker: drop, keep content
            # text token: what marker precedes it?
            prev = s[:tok.start()]
            pm = re.search(r"\\(\+?[a-z]+[0-9]*)(\*?)\s?$", prev)
            if pm and pm.group(1) == "c" and not pm.group(2):
                cm = CNUM_RE.match(text)
                num = int(cm.group(1))
                chap = Chapter(num)
                book.chapters[num] = chap
                verse = None
                pending = {"c"}
                pending_head = []
                text = text[cm.end():]
                if not text.strip():
                    continue
            elif pm and pm.group(1) == "v" and not pm.group(2):
                vm = VNUM_RE.match(text)
                verse = Verse(chap.num, vm.group(1).replace("–", "-"), breaks=pending, headings=pending_head)
                chap.verses.append(verse)
                pending, pending_head = set(), []
                text = text[vm.end():]
            if verse is None:
                if text.strip():
                    if chap is None:
                        raise ValueError(f"{path}: text outside a chapter: {text[:60]!r}")
                    # text before the first verse of a chapter (e.g. Sirach 51 "A Prayer of …")
                    t = re.sub(r"\s+", " ", text).strip()
                    chap.title = (chap.title + " " + t) if chap.title else t
                    chap.title_from_text = True
                continue
            if text.strip() and pending:
                verse.inner |= pending
                pending = set()
            verse.text += text
    ws = (lambda t: re.sub(r"\s+", "", t)) if cjk else (lambda t: re.sub(r"\s+", " ", t).strip())
    for ch in book.chapters.values():
        if ch.title:
            ch.title = ws(ch.title)
        for v in ch.verses:
            v.text = ws(v.text)
            v.headings = [ws(h) for h in v.headings]
    return book
