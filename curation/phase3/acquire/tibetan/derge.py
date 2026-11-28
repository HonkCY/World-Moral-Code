"""Derge Tengyur (Esukhia / Barom Theksum Choling digital edition) text extraction.

Source files: github.com/Esukhia/derge-tengyur, text/<volume>.txt at a pinned commit (README:
"This work is a mechanical reproduction of a Public domain work, and as such is also in the
Public domain").  A text runs from its marker {D<Tohoku no.>} to the next text's marker.

Cleaning (README conventions, all recorded in the work notes):
  * folio/line markers at line starts ([166b], [166b.1]) are removed; the line text is
    concatenated as is (the edition puts the needed space at line ends);
  * '#' (Peydurma note re-insertion points) and {D…} text markers are removed;
  * '(reading,suggestion)' -> reading  (the editors' error suggestion is dropped, the
    printed reading kept);  '{archaic,modern}' -> archaic (the printed spelling kept);
    '[x]' (flag on a suspicious or untranscribable reading) -> x;
  * Unicode NFD (as distributed) -> NFC; whitespace runs -> one space.
The cleaned text keeps a map from character offsets to folio-line labels for locators.
"""

from __future__ import annotations

import re
import unicodedata
import urllib.parse

from common import read

COMMIT = "174653137d62af481f53c6ae3dc842bf8629323e"
REPO = "https://github.com/Esukhia/derge-tengyur"
RAW = f"https://raw.githubusercontent.com/Esukhia/derge-tengyur/{COMMIT}/text/"
VOLUMES = {  # Tohoku no. -> (volume file, next text's Tohoku no., section and volume in Wylie)
    "3947": ("111_དབུ་མ།_ཁི.txt", "3948", "dbu ma, khi"),
    "4081": ("138_སེམས་ཙམ།_ཧི.txt", "4082", "sems tsam, hi"),
    "4182": ("173_སྤྲིང་ཡིག_ངེ.txt", "4183", "spring yig, nge"),
}


def volume_url(toh: str) -> str:
    return RAW + urllib.parse.quote(VOLUMES[toh][0])


_FOLIO_LINE = re.compile(r"^\[(\d+[ab]x?)(?:\.(\d+))?\]")


def _clean_fragment(s: str) -> str:
    s = s.replace("#", "")
    s = re.sub(r"\{D\d+[a-z]?\}", "", s)
    s = re.sub(r"\(([^,()]*),[^()]*\)", r"\1", s)
    s = re.sub(r"\{([^,{}]*),[^{}]*\}", r"\1", s)
    s = re.sub(r"\[([^\]\[]*)\]", r"\1", s)
    return s


def extract(toh: str) -> tuple[str, list[tuple[int, str]]]:
    """(clean_text, [(offset, 'folio.line'), …]) for Tohoku text `toh`."""
    vol, nxt, _ = VOLUMES[toh]
    raw = read(volume_url(toh))
    start = raw.index("{D%s}" % toh)
    end = raw.index("{D%s}" % nxt)
    # walk the physical lines that overlap [start, end)
    line_start = raw.rfind("\n", 0, start) + 1
    pieces: list[tuple[str, str]] = []
    pos = line_start
    while pos < end:
        nl = raw.find("\n", pos)
        if nl < 0:
            nl = len(raw)
        line = raw[pos:nl]
        m = _FOLIO_LINE.match(line)
        label = None
        body_off = 0
        if m:
            label = m.group(1) + (("." + m.group(2)) if m.group(2) else "")
            body_off = m.end()
        lo = max(pos + body_off, start)
        hi = min(nl, end)
        if hi > lo and (m is None or m.group(2) is not None):   # page-only markers carry no text
            pieces.append((label or "", raw[lo:hi]))
        pos = nl + 1
    text = ""
    fmap: list[tuple[int, str]] = []
    for label, frag in pieces:
        frag = unicodedata.normalize("NFC", _clean_fragment(frag))
        if not frag:
            continue
        fmap.append((len(text), label))
        text += frag
    # whitespace normalisation, keeping the offset map consistent
    out, new_map, j = [], [], 0
    k = 0
    for i, ch in enumerate(text):
        while k < len(fmap) and fmap[k][0] == i:
            new_map.append((len(out), fmap[k][1]))
            k += 1
        if ch.isspace():
            if out and out[-1] == " ":
                continue
            out.append(" ")
        else:
            out.append(ch)
    clean = "".join(out)
    lead = len(clean) - len(clean.lstrip())
    clean = clean.strip()
    new_map = [(max(0, o - lead), lab) for o, lab in new_map]
    return clean, new_map


def folio_at(fmap: list[tuple[int, str]], offset: int) -> str:
    lab = fmap[0][1]
    for o, l in fmap:
        if o <= offset:
            lab = l
        else:
            break
    return lab


PADA_SEP = re.compile(r"།? །\s*")


def padas(text: str) -> list[tuple[int, int]]:
    """Spans (start, end) of the units between pāda separators; each span includes its
    trailing separator ('། །' or ' །' after a ga-final syllable)."""
    spans, start = [], 0
    for m in PADA_SEP.finditer(text):
        spans.append((start, m.end()))
        start = m.end()
    if start < len(text):
        spans.append((start, len(text)))
    return spans
