"""Shared helpers for the `hinduism` acquisition group (World Moral Code, phase 3).

* sacred-texts.com page parsing (SBE / Ganguli static pages from archive.sacred-texts.com)
* GRETIL TEI parsing helpers
* hashing and source-record helpers

Cleaning applied to English pages (and recorded in every work's notes):
  - page-number anchors ("p. 43") removed;
  - footnote reference markers removed (the footnotes themselves are not used);
  - all other HTML markup removed with its text kept (SBE italics/underlines that mark
    transliterated letters, e.g. Ar<I>g</I>una -> Arguna);
  - HTML entities decoded; whitespace runs collapsed to one space.
"""

from __future__ import annotations

import functools
import hashlib
import html
import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "hinduism"
GRETIL_DIR = CACHE / "gretil" / "gretil"
ST_DIR = CACHE / "sacred-texts"
IA_DIR = CACHE / "archive-org"
RETRIEVED = "2026-11-19"
TEI = "{http://www.tei-c.org/ns/1.0}"

_WS = re.compile(r"\s+")


def ws(text: str) -> str:
    return _WS.sub(" ", text).strip()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_concat(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.read_bytes())
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.relative_to(CACHE).as_posix()


# ----------------------------------------------------------------- sacred-texts
_FN_REF = re.compile(r'(?:&nbsp;|\s)*<A NAME="fr_\d+"></A><A HREF="[^"]*#fn_\d+"><FONT SIZE="1">[^<]*</FONT></A>',
                     re.I)
_PAGE = re.compile(r'<A NAME="page_[^"]*"><FONT SIZE=1 COLOR=GREEN>[^<]*</FONT></A>', re.I)
_BLOCK = re.compile(r'<(P|H[1-6])((?:\s[^>]*)?)>(.*?)</\1\s*>', re.I | re.S)
_TAG = re.compile(r"<[^>]+>")

STATS: dict[str, int] = {}


def _count(key: str, n: int = 1) -> None:
    STATS[key] = STATS.get(key, 0) + n


def st_html(rel_path: str) -> str:
    return (ST_DIR / rel_path).read_text(encoding="utf-8", errors="strict")


def st_body(raw: str) -> tuple[str, str]:
    """(main body html, footnote html) of a sacred-texts static page."""
    start = raw.find("<HR>")
    if start < 0:
        raise ValueError("no <HR> after the navigation bar")
    body = raw[start + 4:]
    end_nav = re.search(r"<HR>\s*<nav\b", body, re.I)
    if end_nav:
        body = body[:end_nav.start()]
    fn = ""
    m = re.search(r'<HR>\s*<H3 ALIGN="CENTER">Footnotes</H3>', body, re.I)
    if m:
        body, fn = body[:m.start()], body[m.end():]
    return body, fn


def st_text(fragment: str) -> str:
    """Plain text of an HTML fragment of a sacred-texts page (see module docstring)."""
    n_fn = len(_FN_REF.findall(fragment))
    if n_fn:
        _count("footnote_markers_removed", n_fn)
        fragment = _FN_REF.sub("", fragment)
    n_pg = len(_PAGE.findall(fragment))
    if n_pg:
        _count("page_markers_removed", n_pg)
        fragment = _PAGE.sub("", fragment)
    fragment = re.sub(r"<BR\s*/?>", " ", fragment, flags=re.I)
    text = html.unescape(_TAG.sub("", fragment))
    text = text.replace("\u00a0", " ")
    return ws(text)


@functools.lru_cache(maxsize=None)
def st_blocks(rel_path: str) -> list[dict]:
    """Blocks of a sacred-texts page in reading order: {'tag', 'align', 'text', 'html'}.
    Empty blocks (page-break filler, page-number paragraphs) are dropped.  Cached, so the
    cleaning counters count each page once."""
    body, _ = st_body(st_html(rel_path))
    out = []
    for m in _BLOCK.finditer(body):
        tag = m.group(1).upper()
        attrs = m.group(2) or ""
        al = re.search(r'ALIGN="?(\w+)', attrs, re.I)
        text = st_text(m.group(3))
        if not text:
            continue
        out.append({"tag": tag, "align": (al.group(1).lower() if al else ""), "text": text,
                    "html": m.group(3)})
    return out


# ---------------------------------------------------------------------- GRETIL
def tei_root(name: str) -> ET.Element:
    return ET.parse(GRETIL_DIR / "corpustei" / name).getroot()


def tei_text(el: ET.Element, *, skip_notes: bool = True, app: str = "lem") -> str:
    """Text content of a TEI element.  <note> skipped; <choice> -> <reg>; <app> -> the reading
    without @wit (the base text), counting dropped variants."""
    parts: list[str] = []

    def walk(e: ET.Element) -> None:
        tag = e.tag.replace(TEI, "")
        if tag == "note" and skip_notes:
            pass
        elif tag == "choice":
            reg = e.find(TEI + "reg")
            if reg is not None:
                walk_inner(reg)
        elif tag == "app":
            rdgs = e.findall(TEI + "rdg") + e.findall(TEI + "lem")
            base = [r for r in rdgs if not r.get("wit")]
            if len(base) != 1:
                raise ValueError(f"app without a unique base reading: {ET.tostring(e, encoding='unicode')}")
            _count("variant_readings_dropped", len(rdgs) - 1)
            walk_inner(base[0])
        else:
            walk_inner(e)
        if e.tail:
            parts.append(e.tail)

    def walk_inner(e: ET.Element) -> None:
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)

    walk_inner(el)
    return "".join(parts)


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)
