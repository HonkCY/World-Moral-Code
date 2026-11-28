"""Lotsawa House (www.lotsawahouse.org) page parsing.

A text page has its translation (or, under /bo/, the Tibetan) inside <div id="maintext"> … up to
the comment <!-- end index -->.  We keep the <h2>/<h3>/<p> blocks of that region in document order,
excluding the translator's introduction (<div id="intro-…">) and the end notes
(<div class="footnotes">).  Inside a block:
  * footnote reference anchors (<a class="footnote">[n]</a>) are removed (apparatus);
  * every other tag is dropped and its text kept; HTML entities are decoded;
  * <br> splits the block into lines; each line is whitespace-normalised.
Nothing else is changed.
"""

from __future__ import annotations

import html
import re

from common import read, ws

LH = "https://www.lotsawahouse.org"

_BLOCK = re.compile(r"<(p|h[1-6])(\s[^>]*)?>(.*?)</\1\s*>", re.S | re.I)


def _main_region(page: str) -> str:
    i = page.find('<div id="maintext"')
    j = page.find("<!-- end index -->", i)
    if i < 0 or j < 0:
        raise ValueError("no maintext region")
    seg = page[i:j]
    # drop translator's introduction and the footnotes list
    seg = re.sub(r'<div id="intro-[^"]*".*?</div>', "", seg, flags=re.S)
    seg = re.sub(r'<div class="translator-intro".*?</div>', "", seg, flags=re.S)
    k = seg.find('<div class="footnotes"')
    if k >= 0:
        seg = seg[:k]
    return seg


def _clean_inline(fragment: str) -> list[str]:
    s = re.sub(r'<a [^>]*class="footnote"[^>]*>.*?</a>', "", fragment, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return [ws(x) for x in s.split("\n") if ws(x)]


def blocks(url: str) -> list[dict]:
    """[{tag, cls, lines:[...], text}] for the text region of a Lotsawa House page."""
    page = read(url)
    seg = _main_region(page)
    out = []
    for m in _BLOCK.finditer(seg):
        tag, attrs, inner = m.group(1).lower(), m.group(2) or "", m.group(3)
        lines = _clean_inline(inner)
        if not lines:
            continue
        cls = re.search(r'class="([^"]*)"', attrs)
        out.append({"tag": tag, "cls": cls.group(1) if cls else "", "lines": lines,
                    "text": " ".join(lines)})
    return out


def credits(url: str) -> dict:
    """Translator credit line, version string and Tibetan-source bibliography of a page."""
    page = read(url)
    seg = page[page.find('<div id="maintext"'):page.find("<!-- end index -->")]
    seg = re.sub(r"<(?:/p|br\s*/?|/h\d|/div|/li)\s*>", " ", seg, flags=re.I)
    text = ws(html.unescape(re.sub(r"<[^>]+>", "", seg)))
    out = {}
    m = re.search(r"\|\s*(Translat(?:ed|ion) by .*?)(?= Bibliography| Version:| Source:| Secondary Sources|$)", text)
    if m:
        out["credit"] = m.group(1).strip()
    m = re.search(r"Version:\s*([0-9][0-9.]*\s*[–-]\s*\d{8})", text)
    if m:
        out["version"] = m.group(1).replace(" ", "")
    m = re.search(r"(?:Tibetan Source|Tibetan Edition|Source:)\s*(.*?)(?= Version:| Notes| Secondary Sources|$)", text)
    if m:
        out["tibetan_source"] = m.group(1).strip()
    return out


def is_credit_block(b: dict) -> bool:
    t = b["text"]
    return bool(re.match(r"^\|?\s*(Translated by|Translation by|Version:|Bibliography$|Tibetan Source|Tibetan Edition|Source:)", t))
