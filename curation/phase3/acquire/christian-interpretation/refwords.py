"""Reference English word lists for OCR consensus decisions (ocrvote vocab/forms):
all words of two large, proofread English texts of the period in the cache — CCEL's NPNF1 vol. 10
(1888) and Project Gutenberg's Summa Theologica II-II (Benziger, 1920)."""

from __future__ import annotations

import html
import re

from common import read_bytes

FILES = ["ccel/npnf110.xml", "gutenberg/18755/18755-8.txt"]
_WORDS: list[str] = []


def _words() -> list[str]:
    if not _WORDS:
        npnf = read_bytes(FILES[0]).decode("utf-8")
        npnf = html.unescape(re.sub(r"<[^>]+>", " ", npnf))
        summa = read_bytes(FILES[1]).decode("latin-1")
        _WORDS.extend(re.findall(r"[A-Za-z]+", npnf + "\n" + summa))
    return _WORDS


def vocab() -> set[str]:
    """Lower-cased words."""
    return {w.lower() for w in _words()}


def forms() -> set[str]:
    """Case-sensitive word forms."""
    return set(_words())
