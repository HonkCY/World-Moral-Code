"""Extraction layer for the Sikh Rehat Maryada (SGPC): turns the cached official files into
plain text streams.  No text is changed here except the documented cleaning steps.

English  -- SGPC's own web edition (www.sgpc.net/rehat_maryada/*.html + sikhism/introduction.html
            + sikhism/code_of_conduct.html), as archived by the Internet Archive (Wayback Machine,
            raw `id_` captures).  HTML is parsed with a list-aware parser: the clause letters of
            <ol type="a"> lists are not text in the file (the browser draws them), so they are
            returned as `label` and never inserted into the text.
Punjabi  -- SGPC's current PDF (sgpc.net/storage/2026/06/ਸਖ_ਰਹਤ_ਮਰਯਦ_ਪਜਬ.pdf, PageMaker -> Ghostscript,
            fonts GurbaniLipi + Times + Helvetica).  `pdftohtml -xml -i` gives the text runs with
            their font; GurbaniLipi runs are decoded to Unicode with gurmukhi_legacy.decode (font
            encoding -> Unicode, verified by round trip), other runs are kept as they are.
"""

from __future__ import annotations

import html as htmlmod
import re
import subprocess
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

import gurmukhi_legacy as G

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "sikhism"

EN_PAGES = [  # (published URL, Wayback timestamp, cache file) in reading order
    ("http://www.sgpc.net/sikhism/code_of_conduct.html", "20150101191359",
     "wayback__sgpc__sikhism__code_of_conduct.html__20150101191359"),
    ("http://www.sgpc.net/sikhism/introduction.html", "20150101191426",
     "wayback__sgpc__sikhism__introduction.html__20150101191426"),
    ("http://www.sgpc.net/rehat_maryada/section_one.html", "20150101165035",
     "wayback__sgpc__rehat_maryada__section_one.html__20150101165035"),
    ("http://www.sgpc.net/rehat_maryada/section_three_chap_four.htm", "20150105075545",
     "wayback__sgpc__rehat_maryada__section_three_chap_four.htm__20150105075545"),
    ("http://www.sgpc.net/rehat_maryada/section_three_chap_five.html", "20150101174620",
     "wayback__sgpc__rehat_maryada__section_three_chap_five.html__20150101174620"),
    ("http://www.sgpc.net/rehat_maryada/section_three_chap_eight.html", "20150105075530",
     "wayback__sgpc__rehat_maryada__section_three_chap_eight.html__20150105075530"),
    ("http://www.sgpc.net/rehat_maryada/section_four.html", "20150101191344",
     "wayback__sgpc__rehat_maryada__section_four.html__20150101191344"),
    ("http://www.sgpc.net/rehat_maryada/section_four_chap_eleven.html", "20150101191354",
     "wayback__sgpc__rehat_maryada__section_four_chap_eleven.html__20150101191354"),
    ("http://www.sgpc.net/rehat_maryada/section_five.html", "20150105075535",
     "wayback__sgpc__rehat_maryada__section_five.html__20150105075535"),
    ("http://www.sgpc.net/rehat_maryada/section_six.html", "20150105075219",
     "wayback__sgpc__rehat_maryada__section_six.html__20150105075219"),
]

PA_PDF = "sgpc__Sikh_Rehat_Maryada_Punjabi__2026-06.pdf"
PA_PDF_URL = ("https://sgpc.net/storage/2026/06/%E0%A8%B8%E0%A8%96_%E0%A8%B0%E0%A8%B9%E0%A8%A4_"
              "%E0%A8%AE%E0%A8%B0%E0%A8%AF%E0%A8%A6_%E0%A8%AA%E0%A8%9C%E0%A8%AC.pdf")
PA_XML = "derived__srm_punjabi_pdftohtml.xml"


# ----------------------------------------------------------------------------- English (HTML)
def _roman(n: int) -> str:
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, r in vals:
        while n >= v:
            out += r
            n -= v
    return out


def _ol_label(typ: str, n: int) -> str:
    if typ == "a":
        return chr(ord("a") + n - 1)
    if typ == "A":
        return chr(ord("A") + n - 1)
    if typ == "I":
        return _roman(n)
    if typ == "i":
        return _roman(n).lower()
    return str(n)


_BREAK = {"p", "br", "div", "tr", "td", "table", "h1", "h2", "h3", "h4", "h5", "h6", "center",
          "blockquote", "hr"}


@dataclass
class Block:
    page: int
    text: str
    label: str | None = None      # list label drawn by the browser (<ol>), not part of the text
    depth: int = 0


class _ListAwareParser(HTMLParser):
    """Blocks = paragraphs (split at <p>, <br>, cells ...) and list items (a <br> inside an <li>
    is a space).  Comments, <script> and <style> are dropped."""

    def __init__(self, page: int) -> None:
        super().__init__(convert_charrefs=True)
        self.page = page
        self.blocks: list[Block] = []
        self.cur: list[str] = []
        self.ol: list[list] = []
        self.li_depth = 0
        self.li_label: str | None = None
        self.skip = 0

    def _flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        if text:
            self.blocks.append(Block(self.page, text, self.li_label, len(self.ol)))
        self.cur = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
        elif tag == "ol":
            self._flush()
            self.ol.append([a.get("type", "1"), int(a.get("start", "1")) - 1])
        elif tag == "li":
            self._flush()
            if self.ol:
                self.ol[-1][1] += 1
                self.li_label = ".".join(_ol_label(t, n) for t, n in self.ol if n > 0)
            else:
                self.li_label = "*"
            self.li_depth += 1
        elif tag == "br" and self.li_depth:
            self.cur.append(" ")
        elif tag in _BREAK and not self.li_depth:
            self._flush()

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1
        elif tag == "li":
            self._flush()
            self.li_depth = max(0, self.li_depth - 1)
            self.li_label = None
        elif tag == "ol":
            self._flush()
            if self.ol:
                self.ol.pop()
        elif tag in _BREAK and not self.li_depth:
            self._flush()

    def handle_data(self, data):
        if not self.skip:
            self.cur.append(data)


def english_page_blocks(i: int) -> list[Block]:
    raw = (CACHE / EN_PAGES[i][2]).read_bytes().decode("ascii")   # the files are pure ASCII
    raw = re.sub(r"(?s)<!--.*?-->", "", raw)
    p = _ListAwareParser(i)
    p.feed(raw)
    p._flush()
    return p.blocks


_NAV_LAST = "Article XXVII:Appeals against Local Decisions"
_END = "For Punjabi version of this page Click here"


def english_content_blocks() -> list[Block]:
    """Content blocks of all pages in reading order (site navigation and footers removed)."""
    out: list[Block] = []
    for i in range(len(EN_PAGES)):
        bl = english_page_blocks(i)
        texts = [b.text for b in bl]
        # content follows the navigation list of articles, whose last entry is Article XXVII
        # (with its title on the rehat_maryada pages, bare on the two sikhism/ pages)
        nav_last = _NAV_LAST if i >= 2 else "Article XXVII"
        start = min(k for k, t in enumerate(texts) if t == nav_last) + 1
        end = next(k for k, t in enumerate(texts) if t == _END)
        out += bl[start:end]
    return out


# ----------------------------------------------------------------------------- Punjabi (PDF)
@dataclass
class PaRun:
    page: int
    top: int
    left: int
    width: int
    height: int
    size: int
    bold: bool
    gurmukhi: bool
    raw: str
    text: str


def pdftohtml_xml() -> str:
    """The cached pdftohtml XML of the Punjabi PDF (created on first use, then reused)."""
    xp = CACHE / PA_XML
    if not xp.exists():
        out = subprocess.run(["pdftohtml", "-xml", "-i", "-q", "-stdout", str(CACHE / PA_PDF)],
                             check=True, capture_output=True).stdout
        xp.write_bytes(out)
    return xp.read_text(encoding="utf-8")


def punjabi_runs() -> list[PaRun]:
    t = pdftohtml_xml()
    fonts = {m.group(1): (m.group(3), int(m.group(2))) for m in
             re.finditer(r'<fontspec id="(\d+)" size="(\d+)" family="([^"]+)"', t)}
    runs: list[PaRun] = []
    page = 0
    for line in t.split("\n"):
        pm = re.match(r'<page number="(\d+)"', line)
        if pm:
            page = int(pm.group(1))
            continue
        m = re.match(r'<text top="(\d+)" left="(\d+)" width="(\d+)" height="(\d+)" font="(\d+)">(.*)</text>$',
                     line)
        if not m:
            continue
        inner = m.group(6)
        bold = "<b>" in inner
        raw = htmlmod.unescape(re.sub(r"</?[bi]>", "", inner))
        fam, size = fonts[m.group(5)]
        gm = "GurbaniLipi" in fam
        text = G.decode(raw) if gm else raw
        runs.append(PaRun(page, int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)),
                          size, bold, gm, raw, text))
    return runs


@dataclass
class PaLine:
    page: int
    top: int
    left: int
    kind: str                 # 'body' | 'head' | 'fnote' (footnote text) | 'running' (page head)
    text: str
    size: int = 0
    bold: bool = False
    markers: list[tuple[int, str]] = field(default_factory=list)  # (char offset, footnote no.)


def _same_line(group: list[PaRun], r: PaRun) -> bool:
    """Runs belong to one visual line when their boxes overlap vertically by at least half of
    the smaller box (the Times em dash and the superscript numbers sit higher or lower than the
    GurbaniLipi text).  Footnote text (size 14) never joins body text."""
    g0 = group[0]
    if (r.size == 14) != (g0.size == 14):
        return False
    for q in group:
        overlap = min(q.top + q.height, r.top + r.height) - max(q.top, r.top)
        if overlap >= 0.5 * min(q.height, r.height):
            return True
    return False


def punjabi_lines() -> list[PaLine]:
    """Visual lines (runs on the same baseline merged left to right).  Footnote reference
    numbers (superscripts, font size 10/12) are removed from the line text and recorded in
    `markers`; running heads and page numbers (top == 189) are kind 'running'; footnote texts
    (size 14) are kind 'fnote'."""
    runs = punjabi_runs()
    lines: list[PaLine] = []
    by_page: dict[int, list[PaRun]] = {}
    for r in runs:
        by_page.setdefault(r.page, []).append(r)
    for page in sorted(by_page):
        rs = by_page[page]
        groups: list[list[PaRun]] = []
        for r in rs:
            for g in groups:
                if _same_line(g, r):
                    g.append(r)
                    break
            else:
                groups.append([r])
        for g in groups:
            main = [r for r in g if r.size not in (10, 12)]
            if not main:   # a superscript on a line of its own does not occur
                raise ValueError(f"orphan superscript on page {page}: {[r.text for r in g]}")
            text = ""
            markers: list[tuple[int, str]] = []
            right = None
            for r in sorted(g, key=lambda r: r.left):
                if r.size in (10, 12):
                    markers.append((len(text), r.text.strip()))
                    right = r.left + r.width   # the gap after a superscript is not a word space
                    continue
                # runs separated by a visible gap are separate words: join them with one space
                if right is not None and r.left - right > 2 and text and not text.endswith(" ") \
                        and not r.text.startswith(" "):
                    text += " "
                text += r.text
                right = r.left + r.width
            top = min(r.top for r in main)
            size = max(r.size for r in main)
            bold = all(r.bold for r in main if r.text.strip() and r.text.strip() != "—")
            if top == 189:
                kind = "running"
            elif size == 14:
                kind = "fnote"
            elif bold and size >= 17 and not text.startswith("("):
                kind = "head"
            else:
                kind = "body"
            lines.append(PaLine(page, top, min(r.left for r in main), kind, text, size, bold, markers))
    lines.sort(key=lambda l: (l.page, l.top, l.left))
    return lines
