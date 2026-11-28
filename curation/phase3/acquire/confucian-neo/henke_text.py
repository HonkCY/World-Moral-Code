"""Clean the archive.org OCR text (djvu.txt) of F. G. Henke, The Philosophy of Wang Yang-ming (1916)
into a list of paragraphs.  Only cleaning permitted by the acquisition guide is applied: page
headers/numbers and footnotes removed, footnote markers and folio markers removed, line-break
hyphenation joined, whitespace normalised.  OCR misreadings are NOT corrected."""
from __future__ import annotations

import re

# running heads, e.g. "48     PHILOSOPHY  OF  WANG  YANG-MING", "INSTRUCTIONS  FOR  PRACTICAL  LIFE   49",
# "RECORD  OF  DISCOURSES  149", "LETTERS  223" (OCR variants such as INSTEUCTIONS FOE PEACTICAL)
_HEAD_EVEN = re.compile(r"^\s*\d{1,3}\s+PHILOSOPHY\s+OF\s+\S+\s+\S+\s*$", re.I)
_HEAD_ODD = re.compile(r"^\s*[A-Z][A-Z'\-,. ]{3,60}?\s+\d{1,3}\s*$")


def is_running_head(line: str) -> bool:
    s = line.strip()
    if _HEAD_EVEN.match(s):
        return True
    if _HEAD_ODD.match(s):
        letters = re.sub(r"[^A-Za-z]", "", s)
        return bool(letters) and sum(c.isupper() for c in letters) / len(letters) > 0.8
    return False


def pages(lines: list[str]) -> list[list[str]]:
    """Split OCR lines into pages at running heads (the head line itself is dropped)."""
    out, cur = [], []
    for ln in lines:
        if is_running_head(ln):
            out.append(cur)
            cur = []
        else:
            cur.append(ln.rstrip())
    out.append(cur)
    return out


def blocks(page: list[str]) -> list[list[str]]:
    out, cur = [], []
    for ln in page:
        if ln.strip():
            cur.append(ln)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def strip_footnotes(bl: list[list[str]]) -> tuple[list[list[str]], list[list[str]]]:
    """Footnotes sit at the foot of a page as blocks that start with a note marker; peel them off."""
    k = len(bl)
    while k > 1 and is_note_block(bl[k - 1]):
        k -= 1
    return bl[:k], bl[k:]


_MARK = re.compile(r"""^\s*([0-9]{1,2}[*T«]?|[*^'"§%°»«]{1,2}|i«|s)\s{1,3}(\S+)""")


def is_note_block(block: list[str]) -> bool:
    m = _MARK.match(block[0])
    if not m:
        return False
    mark, word = m.group(1), m.group(2)
    # "1  made inquiry", "1  asked" = OCR of the pronoun I opening a paragraph of the main text
    if mark in ("1", "I") and word[:1].islower():
        return False
    return True


def dehyphenate(lines: list[str]) -> str:
    """Join lines; remove line-break hyphens ('con-' + 'sidered')."""
    out = ""
    for ln in lines:
        ln = ln.strip()
        if out.endswith("-") and ln[:1].islower():
            out = out[:-1] + ln
        elif out:
            out += " " + ln
        else:
            out = ln
    return out


_MARKERS = [
    (re.compile(r"\s?\(\s?\d{1,3}\s?\)"), ""),                 # folio numbers of the Chinese text: (2), ( 23 )
    (re.compile(r"[«»°■®©•]"), ""),                            # note markers / OCR specks
    (re.compile(r"[\^*]+"), ""),                               # superscript note markers OCR'd as ^ or *
    (re.compile(r"(?<=[.,;:!?'\"])\s?\d{1,2}(?=[\s'\"]|$)"), ""),   # note numbers after punctuation
]


def clean_para(text: str) -> str:
    for rx, rep in _MARKERS:
        text = rx.sub(rep, text)
    text = re.sub(r"\(\s*\)", "", text)                        # emptied parentheses
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,;:.?!])", r"\1", text)
    return text


_DIGIT_NOTE = re.compile(r"""^\s*[0-9]{1,2}[*T«»]?\s{1,3}[\s'"(]*[A-Z]""")
_CITE_NOTE = re.compile(r"""^\s*[«»*^'"§%°]{1,2}\s{0,3}(Vide\s+)?(Analects|Mencius|Ibid|Ihid|lUd|Doctrine of the Mean|"""
                        r"""Great Learning|Book of|Confucian Analects)""")


def is_digit_note(block: list[str]) -> bool:
    """A numbered (or citation-only) footnote wherever OCR placed it ('22  The famous commentary …')."""
    if _CITE_NOTE.match(block[0]):
        return True
    return bool(_DIGIT_NOTE.match(block[0])) and not re.match(r"^\s*1\s+[a-z]", block[0])


def paragraphs(lines: list[str]) -> list[dict]:
    """Paragraphs of the main text, joined across page breaks, with the page they start on.
    Henke's own topical headings are returned as {'heading': ...} entries."""
    out: list[dict] = []
    pg = pages(lines)
    for pno, page in enumerate(pg):
        main, _notes = strip_footnotes(blocks(page))
        main = [b for b in main if not is_digit_note(b)]
        for bi, b in enumerate(main):
            raw = dehyphenate(b)
            first = bi == 0
            if first and out and "text" in out[-1] and (raw[:1].islower() or not re.search(r"[.?!:\"']\s*$", out[-1]["raw"])):
                # continuation of the paragraph broken by the page boundary
                prev = out[-1]["raw"]
                out[-1]["raw"] = (prev[:-1] + raw) if prev.endswith("-") and raw[:1].islower() else prev + " " + raw
                continue
            if _is_heading(b):
                out.append({"heading": raw, "page_index": pno})
            else:
                out.append({"raw": raw, "page_index": pno, "text": None})
    for p in out:
        if "raw" in p:
            p["text"] = clean_para(p["raw"])
    return out


def _is_heading(block: list[str]) -> bool:
    if len(block) > 2:
        return False
    s = " ".join(x.strip() for x in block)
    if len(s) > 90 or re.search(r"[.;:?\"]\s*$", s):
        return False
    words = re.findall(r"[A-Za-z'\-]+", s)
    if not words:
        return False
    small = {"a", "an", "the", "of", "and", "or", "in", "is", "are", "to", "be", "by", "for", "with", "on", "as",
             "its", "his", "at", "from", "not", "may", "should", "does", "do", "upon", "both", "but", "than", "into"}
    caps = sum(1 for w in words if w[0].isupper() or w.lower() in small)
    return caps / len(words) > 0.85 and words[0][0].isupper()
