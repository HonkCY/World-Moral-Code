"""Parse VRI Chaṭṭha Saṅgāyana (CSCD) romanised TEI XML into a flat list of blocks.

Cleaning (the only changes made to the source text):
  * <note> elements (variant readings with edition sigla) are dropped, together with
    the whitespace in front of them;
  * <pb> page-break milestones (editions P = PTS, M = Myanmar, V = VRI, T = Thai) are
    removed from the text but kept as positioned markers;
  * the paragraph number (<hi rend="paranum">…</hi><hi rend="dot">.</hi>) at the start of a
    paragraph is removed (it is kept as the paragraph's `n`, which becomes the line ref);
  * other markup (<hi rend="bold"> lemmata etc.) is stripped, its text kept;
  * whitespace runs are collapsed to one space and the block is stripped.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

EDS = ("P", "M", "V", "T")
_SENT = re.compile("(\\d+)")


@dataclass
class Block:
    file: str
    kind: str                 # p | head | trailer
    rend: str
    n: str | None
    text: str
    markers: list = field(default_factory=list)   # [(ed, page, pos)]
    divs: tuple = ()          # ((id, type), ...) enclosing <div>s
    seq: int = 0
    page_before: dict = field(default_factory=dict)  # ed -> page in effect before the block

    def page_at_start(self, ed: str = "P") -> str | None:
        """Page in effect at the first character (a marker at pos 0 counts)."""
        for e, pg, pos in self.markers:
            if e == ed and pos == 0:
                return pg
        return self.page_before.get(ed)

    def page_at_end(self, ed: str = "P") -> str | None:
        last = self.page_before.get(ed)
        for e, pg, pos in self.markers:
            if e == ed and pos < len(self.text):
                last = pg
        return last


def _render(el: ET.Element, out: list[str], marks: list[tuple[str, str]]) -> None:
    if el.text:
        out.append(el.text)
    for ch in el:
        tag = ch.tag
        if tag == "note":
            # drop the variant reading and the whitespace before it
            while out and out[-1].strip() == "" and not out[-1].startswith(""):
                out.pop()
            if out and not out[-1].startswith(""):
                out[-1] = out[-1].rstrip()
        elif tag == "pb":
            marks.append((ch.get("ed"), ch.get("n")))
            out.append(f"{len(marks) - 1}")
        elif tag == "hi" and ch.get("rend") in ("paranum", "dot"):
            pass
        else:
            _render(ch, out, marks)
        if ch.tail:
            out.append(ch.tail)


def clean_element(el: ET.Element) -> tuple[str, list[tuple[str, str, int]]]:
    out: list[str] = []
    marks: list[tuple[str, str]] = []
    _render(el, out, marks)
    raw = "".join(out)
    pieces = _SENT.split(raw)          # text, idx, text, idx, ...
    text = ""
    positioned = []
    for i, piece in enumerate(pieces):
        if i % 2:                       # marker index
            positioned.append((marks[int(piece)][0], marks[int(piece)][1], len(text)))
            continue
        norm = re.sub(r"\s+", " ", piece)
        if text.endswith(" ") and norm.startswith(" "):
            norm = norm[1:]
        if not text and norm.startswith(" "):
            norm = norm[1:]
        text += norm
    stripped = text.rstrip()
    positioned = [(e, p, min(pos, len(stripped))) for e, p, pos in positioned]
    return stripped, positioned


def parse_book(path: Path) -> list[Block]:
    raw = path.read_bytes()
    head = raw[:4000].decode("utf-16", errors="ignore")
    if "<!DOCTYPE" in head or "<!ENTITY" in head:
        raise ValueError(f"{path.name}: unexpected DTD/entity declarations")
    root = ET.fromstring(raw)
    body = root.find("./text/body")
    blocks: list[Block] = []
    page = {}

    def walk(el: ET.Element, divs: tuple) -> None:
        for ch in el:
            if ch.tag == "div":
                walk(ch, divs + ((ch.get("id"), ch.get("type")),))
            elif ch.tag in ("p", "head", "trailer"):
                text, marks = clean_element(ch)
                b = Block(file=path.name, kind=ch.tag, rend=ch.get("rend") or "", n=ch.get("n"),
                          text=text, markers=marks, divs=divs, seq=len(blocks), page_before=dict(page))
                for e, pg, _pos in marks:
                    page[e] = pg
                blocks.append(b)
            elif ch.tag == "pb":           # milestone between paragraphs
                page[ch.get("ed")] = ch.get("n")
            else:
                walk(ch, divs)

    walk(body, ())
    return blocks


GATHA = {"gatha1", "gatha2", "gatha3", "gathalast"}


@dataclass
class Line:
    """One citable line: a prose paragraph, a whole stanza, or a heading."""
    kind: str                 # text | stanza | heading | trailer
    rend: str
    n: str | None
    text: str
    blocks: list              # source blocks

    @property
    def first(self) -> Block:
        return self.blocks[0]

    @property
    def last(self) -> Block:
        return self.blocks[-1]


def to_lines(blocks: list[Block], heading_rends: set[str]) -> list[Line]:
    """Merge stanza lines (gatha1 … gathalast) into one line; move hangnum numbers to the
    following line; drop empty blocks."""
    lines: list[Line] = []
    pending_n = None
    stanza: Line | None = None
    for b in blocks:
        if b.rend == "hangnum":
            if b.text:
                raise ValueError(f"{b.file}#{b.seq}: hangnum with text {b.text!r}")
            pending_n = b.n
            continue
        if b.rend in GATHA and b.kind == "p":
            if stanza is None or b.rend == "gatha1":
                if stanza is not None:
                    lines.append(stanza)
                stanza = Line("stanza", b.rend, b.n or pending_n, b.text, [b])
                pending_n = None
            else:
                stanza.text = (stanza.text + " " + b.text).strip()
                stanza.blocks.append(b)
                if stanza.n is None and b.n:
                    stanza.n = b.n
            if b.rend == "gathalast":
                lines.append(stanza)
                stanza = None
            continue
        if stanza is not None:
            lines.append(stanza)
            stanza = None
        if b.n == "0":
            # AN books open with <p rend="centre" n="0">. Namo tassa …</p>: the paragraph
            # number '0' was lost in the source, only its dot remains; drop that dot and
            # treat the homage as unnumbered.
            if b.text.startswith(". "):
                b.text = b.text[2:]
                b.markers = [(e, pg, max(0, pos - 2)) for e, pg, pos in b.markers]
            b.n = None
        if not b.text:
            continue
        if b.kind == "trailer":
            kind = "trailer"
        elif b.kind == "head" or b.rend in heading_rends:
            kind = "heading"
        else:
            kind = "text"
        lines.append(Line(kind, b.rend, b.n or pending_n, b.text, [b]))
        pending_n = None
    if stanza is not None:
        lines.append(stanza)
    return lines
