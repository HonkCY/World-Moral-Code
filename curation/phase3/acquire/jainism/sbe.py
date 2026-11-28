"""Parse sacred-texts.com pages of Jacobi's Jaina Sūtras (SBE 22, 1884; SBE 45, 1895).

A page becomes a flat list of items
    ("page", "12")          printed page marker <a name="page_12">p. 12</a>
    ("h", level, text)      heading (h1..h6) of the printed book
    ("p", text)             paragraph text
plus its footnotes {fn_id: (label "page:note", text)}.

Footnote references stay in the text as placeholders FN + "fn_12" + FN until the text has been
cut into units (so that every footnote can be attached to the unit that cites it); `strip()`
removes them.  Cleaning (recorded in the work notes):
  * HTML tags stripped, entities decoded, Unicode NFC, whitespace collapsed;
  * footnote reference markers (&nbsp;<A NAME="fr_n"></A><A HREF="#fn_m"><FONT SIZE="1">k</FONT></A>)
    removed from the text; the footnotes are kept in `commentaries`, never in the text;
  * printed page markers ("p. 12") removed (kept as locators);
  * the site's "[paragraph continues]" marker (inserted where a paragraph runs over a page
    break) removed;
  * paragraphs consisting only of underscores (the transcription's rendering of a printed rule)
    dropped.
SBE italic transliteration letters (e.g. italic g = j, italic k = c) lose their italics when the
markup is stripped; the letters themselves are kept as printed.
"""

from __future__ import annotations

import html
import re
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

FN = "\u0000"   # delimiter of footnote placeholders (never written out)
PG = "\u0001"   # delimiter of page placeholders (never written out)

_FNREF = re.compile(r'(?:&nbsp;)?<A NAME="fr_\d+"></A><A HREF="(?:sbe\d+\.htm)?#(fn_\d+)"><FONT SIZE="1">\d+</FONT></A>')
_PAGE = re.compile(r'<a name="page_([0-9A-Za-z]+)"><font size="1" color="green">p\. [0-9A-Za-z]+</font></A>')
_PCONT = re.compile(r'<span[^>]*><FONT SIZE=-2 COLOR=GREEN>\[paragraph continues\]</FONT></span>')
_FOOTNOTE = re.compile(r'<P><A NAME="(fn_\d+)"></A><A HREF="sbe\d+\.htm#fr_\d+">([^<]*)</A>(.*?)'
                       r'(?=<P><A NAME="fn_\d+">|<p><HR>|\Z)', re.S)
_WS = re.compile(r"\s+")
_TAG = re.compile(r"<[^>]+>")
FN_RE = re.compile(FN + r"(fn_\d+)" + FN)
PG_RE = re.compile(PG + r"([0-9A-Za-z]+)" + PG)
RULE_RE = re.compile(r"_{5,}")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s.replace(" ", " "))
    return _WS.sub(" ", s).strip()


def strip(s: str) -> str:
    """Remove footnote and page placeholders and re-normalise whitespace."""
    s = FN_RE.sub("", s)
    s = PG_RE.sub(" ", s)
    s = _WS.sub(" ", s).strip()
    # a placeholder that stood between a word and following punctuation leaves "word ," only if
    # the source itself had a space there; nothing to repair here.
    return s


def fn_refs(s: str) -> list[str]:
    return FN_RE.findall(s)


def pages_in(s: str) -> list[str]:
    return PG_RE.findall(s)


def strip_tags(fragment: str) -> str:
    return norm(html.unescape(_TAG.sub("", fragment)))


class _Blocks(HTMLParser):
    """Split the (pre-processed) main region into <p> and <hN> blocks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[tuple] = []
        self.kind: tuple | None = None
        self.buf: list[str] = []

    def _flush(self) -> None:
        if self.kind is not None:
            self.blocks.append((self.kind, "".join(self.buf)))
        self.kind, self.buf = None, []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == "p":
            self._flush()
            self.kind = ("p",)
        elif re.fullmatch(r"h[1-6]", t):
            self._flush()
            self.kind = ("h", int(t[1]))
        elif t == "br":
            self.buf.append(" ")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t == "p" or re.fullmatch(r"h[1-6]", t):
            self._flush()

    def handle_data(self, data):
        if self.kind is None:
            if not data.strip():
                return
            self.kind = ("p",)          # stray text outside a block
        self.buf.append(data)

    def close(self):
        super().close()
        self._flush()


def regions(raw: str) -> tuple[str, str]:
    """(main text region, footnote region) of a page."""
    banner = raw.find("at sacred-texts.com</FONT></P><HR>")
    if banner < 0:
        raise ValueError("sacred-texts banner not found")
    start = raw.find("<HR>", banner) + 4
    nav = raw.find("<p><HR>\n <CENTER>", start)
    if nav < 0:
        nav = raw.find("<p><HR>", start)
    if nav < 0:
        raise ValueError("navigation footer not found")
    region = raw[start:nav]
    fn_head = region.find('<H3 ALIGN="CENTER">Footnotes</H3>')
    if fn_head < 0:
        return region, ""
    main = region[:fn_head]
    if main.rstrip().endswith("<HR>"):
        main = main.rstrip()[:-4]
    return main, region[fn_head:]


def parse_page(path: Path) -> tuple[list[tuple], dict[str, tuple[str, str]], dict]:
    raw = path.read_text(encoding="ascii")
    main, fnreg = regions(raw)
    stats = {"fnrefs": len(_FNREF.findall(main)), "pages": len(_PAGE.findall(main)),
             "pcont": len(_PCONT.findall(main)), "rules": 0}
    main = _FNREF.sub(lambda m: FN + m.group(1) + FN, main)
    main = _PAGE.sub(lambda m: PG + m.group(1) + PG, main)
    main = _PCONT.sub(" ", main)
    if "paragraph continues" in main or "#fn_" in main:
        raise ValueError(f"{path.name}: unhandled marker")
    parser = _Blocks()
    parser.feed(main)
    parser.close()
    items: list[tuple] = []
    for kind, rawtext in parser.blocks:
        text = norm(rawtext)            # entities were decoded by the parser (convert_charrefs)
        pages = pages_in(text)
        if pages:
            if PG_RE.sub("", text).strip():
                raise ValueError(f"{path.name}: page marker inside a text block: {text[:60]}")
            for pg in pages:
                items.append(("page", pg))
            continue
        if not text:
            continue
        if RULE_RE.fullmatch(text):
            stats["rules"] += 1
            continue
        items.append(("h", kind[1], text) if kind[0] == "h" else ("p", text))
    footnotes: dict[str, tuple[str, str]] = {}
    for m in _FOOTNOTE.finditer(fnreg):
        footnotes[m.group(1)] = (strip_tags(m.group(2)), strip_tags(m.group(3)))
    if fnreg.count('<P><A NAME="fn_') != len(footnotes):
        raise ValueError(f"{path.name}: footnote paragraphs not all parsed")
    stats["footnotes"] = len(footnotes)
    return items, footnotes, stats
