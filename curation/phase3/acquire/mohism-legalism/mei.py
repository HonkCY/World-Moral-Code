"""Mei Yi-pao (tr.), The Ethical and Political Works of Motse (London: Probsthain, 1929;
Probsthain's Oriental Series XIX): main text from the archive.org ABBYY OCR of the Digital
Library of India scan in.ernet.dli.2015.283868, and its alignment with the Mozi segments
(mei_align.json).

Extraction (deterministic, from archive/mei-dli-283868_abbyy.gz):
  * scan pages 14-272 = book pp. 1-259 (Books I-XIII); book page = scan index - 13
  * a chapter starts on the page carrying its "CHAPTER <n>" heading (every chapter starts on a
    new page); the "BOOK <n>" line, the "CHAPTER" line and the title line under it are dropped
  * running heads (book title / chapter title and page number in the top band) dropped
  * footnotes (set in 7-8 pt against the 9-9.5 pt body) dropped: the footnote block starts at
    the first small-type line after which at least 60 % of the page's remaining lines are small
  * characters outside the text column (scan-edge noise) dropped
  * footnote reference marks dropped: the symbols in MARK_SYMBOLS unless a letter follows (then
    they are misread letters, e.g. "har^^est", and are kept), and raised digits
  * isolated small-type specks (lines with fewer than 3 letters/digits) dropped
  * line-end hyphenation: "speech-" + "less" -> "speechless" unless the hyphenated form occurs
    inside a line elsewhere in the book, in which case the hyphen is kept
  * a new paragraph starts at an indented line (relative to the fitted left margin of the page)
OCR misreadings are NOT corrected (verbatim rule).
"""
from __future__ import annotations

import gzip
import json
import re
import statistics
import xml.etree.ElementTree as ET
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "mohism-legalism"
ABBYY = CACHE / "archive" / "mei-dli-283868_abbyy.gz"
ALIGN = HERE / "mei_align.json"
NS = "{http://www.abbyy.com/FineReader_xml/FineReader6-schema-v1.xml}"

FIRST_IDX, LAST_IDX, PAGE_OFFSET = 14, 272, 13
SMALL_FS = 8.25                      # <= : footnote type (7, 7.5, 8 pt); body is 9 / 9.5 pt
NOISE_FS = 11.5                      # >= : not body type (scan-edge specks; headings handled apart)
MARK_SYMBOLS = set("®^*»«°†‡§¶■●•►◄™¹²³⁴⁵⁶⁷⁸⁹⁰❖")    # not ©: in this OCR it is always a misread "e"
# Mei's chapters (Roman numeral = Mozi chapter number); every one starts on a new page
MEI_CHAPTERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21,
                25, 26, 27, 28, 31, 32, 35, 36, 37, 39, 46, 47, 48, 49, 50]
HEAD_RE = re.compile(r"CHAPT[A-Z]{0,2}")


def _chars(line):
    out = []
    for fm in line.findall(NS + "formatting"):
        fs = float(fm.get("fs") or 0)
        for c in fm.findall(NS + "charParams"):
            ch = c.text if c.text is not None else " "
            out.append((ch, int(c.get("l")), int(c.get("t")), int(c.get("r")), int(c.get("b")), fs))
    return out


def _is_small(ch) -> bool:
    vis = [c for c in ch if c[0].strip()]
    return bool(vis) and sum(c[5] <= SMALL_FS for c in vis) >= 0.6 * len(vis)


def _text(ch) -> str:
    return "".join(c[0] for c in ch)


def _alnum(s: str) -> int:
    return sum(c.isalnum() for c in s)


def _upper_ratio(t: str) -> float:
    letters = [c for c in t if c.isalpha()]
    return sum(c.isupper() for c in letters) / len(letters) if letters else 1.0


DESC = set("gjpqyQ,;()")


def _raised(col, k) -> bool:
    """A digit whose bottom sits clearly above the bottoms of the nearest letters (no descenders)
    and that is not part of a number written on the line."""
    c = col[k]
    prev = col[k - 1][0] if k > 0 else " "
    nxt = col[k + 1][0] if k + 1 < len(col) else " "
    if prev.isdigit() or nxt.isdigit():
        return False
    near = sorted((abs(o[1] - c[1]), o[4]) for j, o in enumerate(col)
                  if j != k and o[0].isalpha() and o[0] not in DESC)[:6]
    if len(near) < 3:
        return False
    local = statistics.median(b for _, b in near)
    height = max(c[4] - c[2], 1)
    return local - c[4] > 0.25 * height


def _trim_edge_specks(col, gap: float):
    """Drop up to two visible characters at either end of a line that stand apart from the rest
    of the line by more than `gap` (scan-edge noise such as '[', '!', 'I' in the margin)."""
    vis = [k for k, c in enumerate(col) if c[0].strip()]
    if len(vis) < 4:
        return col
    drop = set()
    for n in (1, 2):
        a, b = vis[n - 1], vis[n]
        if col[b][1] - col[a][3] > gap:
            drop.update(vis[:n])
            break
    for n in (1, 2):
        a, b = vis[-n - 1], vis[-n]
        if col[b][1] - col[a][3] > gap:
            drop.update(vis[-n:])
            break
    if not drop:
        return col
    out = [c for k, c in enumerate(col) if k not in drop]
    while out and not out[0][0].strip():
        out = out[1:]
    while out and not out[-1][0].strip():
        out = out[:-1]
    return out


def _page(page) -> dict:
    """{'lines': [...], 'heading': bool, 'dropped': [...]} for one scan page."""
    H, W = int(page.get("height")), int(page.get("width"))
    raw = []
    for block in page.findall(NS + "block"):
        if block.get("blockType") != "Text":
            continue
        for line in block.iter(NS + "line"):
            ch = _chars(line)
            if any(c[0].strip() for c in ch):
                raw.append({"t": int(line.get("t")), "b": int(line.get("b")),
                            "base": int(line.get("baseline")), "ch": ch})
    raw.sort(key=lambda r: r["t"])
    dropped: list[str] = []
    heading = False
    # ---- chapter heading (BOOK / CHAPTER / title) or running head
    head_i = next((i for i, r in enumerate(raw[:4])
                   if HEAD_RE.search(re.sub(r"[^A-Z]", "", _text(r["ch"]).upper()))
                   and r["t"] < 0.3 * H), None)
    if head_i is not None:
        heading = True
        dropped += [_text(r["ch"]) for r in raw[:head_i + 2]]
        raw = raw[head_i + 2:]
    else:
        while raw and raw[0]["b"] < 0.13 * H and (
                _upper_ratio(_text(raw[0]["ch"])) >= 0.7 or _alnum(_text(raw[0]["ch"])) <= 4):
            dropped.append(_text(raw[0]["ch"]))
            raw = raw[1:]
    # ---- footnote block
    small = [_is_small(r["ch"]) for r in raw]
    real = [_alnum(_text(r["ch"])) >= 3 for r in raw]          # specks do not count
    foot = len(raw)
    for i, s in enumerate(small):
        if s and i >= 1 and real[i]:
            rest = [x for x, ok in zip(small[i:], real[i:]) if ok]
            if sum(rest) >= 0.6 * len(rest):
                foot = i
                break
    dropped += ["[fn] " + _text(r["ch"]) for r in raw[foot:]]
    body = []
    for r, s in zip(raw[:foot], small[:foot]):
        if s and _alnum(_text(r["ch"])) < 3:
            dropped.append("[speck] " + _text(r["ch"]))
            continue
        vis = [c for c in r["ch"] if c[0].strip()]
        if sum(c[5] >= NOISE_FS for c in vis) > 0.5 * len(vis):          # oversized specks
            dropped.append("[speck] " + _text(r["ch"]))
            continue
        r = dict(r, ch=[c for c in r["ch"] if c[5] < NOISE_FS])
        body.append(r)
    if not body:
        return {"lines": [], "heading": heading, "dropped": dropped}
    # ---- text column
    starts = sorted(min(c[1] for c in r["ch"] if c[0].strip()) for r in body)
    ends = sorted(max(c[3] for c in r["ch"] if c[0].strip()) for r in body)
    L = starts[len(starts) // 5]
    R = ends[(len(ends) * 4) // 5]
    Wc = max(R - L, 1)
    lines = []
    for r in body:
        col = [c for c in r["ch"] if not (c[0].strip() and not (L - 0.03 * Wc <= (c[1] + c[3]) / 2
                                                                  <= R + 0.02 * Wc))]
        col = _trim_edge_specks(col, 0.03 * Wc)
        kept = []
        for k, c in enumerate(col):
            ch_, l, t, rr, b, fs = c
            if ch_ in MARK_SYMBOLS:
                z = k + 1
                while z < len(col) and col[z][0] in MARK_SYMBOLS:
                    z += 1
                nxt = col[z][0] if z < len(col) else " "
                if not nxt.isalpha():          # a note mark follows a word; before a letter it is
                    continue                   # a misread letter and is kept
            if ch_.isdigit() and _raised(col, k):                   # raised digit = note reference
                continue
            kept.append(c)
        txt = _text(kept)
        vis = [c for c in kept if c[0].strip()]
        if not vis or _alnum(txt) < 2:
            if txt.strip():
                dropped.append("[speck] " + txt)
            continue
        colvis = [c for c in col if c[0].strip()]           # marks included: a leading note mark
        lines.append({"t": r["t"], "left": min(c[1] for c in colvis),   # is not an indentation
                      "right": max(c[3] for c in vis), "text": txt})
    if not lines:
        return {"lines": [], "heading": heading, "dropped": dropped}
    # ---- indentation: fit the left margin as a line through the non-indented lines
    lefts = [ln["left"] for ln in lines]
    base = sorted(lefts)[max(0, len(lefts) // 10)]
    unind = [ln for ln in lines if ln["left"] - base < 0.02 * Wc]
    if len(unind) >= 2 and len({ln["t"] for ln in unind}) >= 2:
        mt = statistics.mean(ln["t"] for ln in unind)
        ml = statistics.mean(ln["left"] for ln in unind)
        var = sum((ln["t"] - mt) ** 2 for ln in unind)
        slope = sum((ln["t"] - mt) * (ln["left"] - ml) for ln in unind) / var if var else 0.0
    else:
        mt, ml, slope = 0.0, float(base), 0.0
    for ln in lines:
        margin = ml + slope * (ln["t"] - mt)
        ln["indent"] = (ln["left"] - margin) / Wc
        ln["short"] = (R - ln["right"]) / Wc
    return {"lines": lines, "heading": heading, "dropped": dropped}


@lru_cache(maxsize=1)
def pages() -> dict[int, dict]:
    out = {}
    idx = -1
    with gzip.open(ABBYY, "rb") as f:
        for _ev, el in ET.iterparse(f, events=("end",)):
            if el.tag != NS + "page":
                continue
            idx += 1
            if FIRST_IDX <= idx <= LAST_IDX:
                out[idx] = _page(el)
            el.clear()
    return out


INDENT = 0.022            # fraction of the column width (~45 px at 600 dpi); Mei's indent is ~0.04


def _append(out: str, ln: str, hyph_keep: frozenset) -> str:
    """Append one OCR line to a paragraph, joining line-end hyphenation."""
    ln = re.sub(r"\s+", " ", ln).strip()
    if not out:
        return ln
    m = re.search(r"(\w+)-$", out)
    if m and ln[:1].isalpha():
        nxt = re.match(r"[\w’']+", ln)
        word = m.group(1) + "-" + (nxt.group(0) if nxt else "")
        if word.lower() in hyph_keep:
            return out + ln
        return out[:-1] + ln
    return out + " " + ln


@lru_cache(maxsize=1)
def _hyphen_words() -> frozenset:
    """Hyphenated words that occur inside a line somewhere in the book (keep their hyphen)."""
    c = set()
    for p in pages().values():
        for ln in p["lines"]:
            for w in re.findall(r"\b[A-Za-z]+-[A-Za-z’']+\b", ln["text"].strip()[:-1]):
                c.add(w.lower())
    return frozenset(c)


@lru_cache(maxsize=1)
def _assembled() -> dict[int, tuple[list[str], list[tuple[int, int]]]]:
    """{chapter: ([paragraph texts], [(offset in the '\n'-joined chapter text, book page)])}"""
    pg = pages()
    starts = [i for i in sorted(pg) if pg[i]["heading"]]
    if len(starts) != len(MEI_CHAPTERS):
        raise ValueError(f"expected {len(MEI_CHAPTERS)} chapter headings, found {len(starts)}: {starts}")
    keep = _hyphen_words()
    out = {}
    for k, (n, s) in enumerate(zip(MEI_CHAPTERS, starts)):
        e = starts[k + 1] if k + 1 < len(starts) else LAST_IDX + 1
        paras: list[str] = []
        marks: list[tuple[int, int]] = []
        cur = ""
        done = 0                      # length of the text of finished paragraphs incl. separators
        prev = None
        for i in range(s, e):
            page = i - PAGE_OFFSET
            for ln in pg[i]["lines"]:
                # a new paragraph starts at an indented line, unless the line before it is a full
                # line that does not end a sentence (an indented continuation is an OCR artefact);
                # "1" / "'1" at a line end is the OCR's usual misreading of "?"
                ends = bool(re.search(r"(?:[.?!:;\"”’']|\s'?1)\s*$", prev["text"])) if prev else True
                if ln["indent"] > INDENT and cur and (prev is None or prev["short"] > 0.04 or ends):
                    paras.append(cur)
                    done += len(cur) + 1
                    cur = ""
                before = len(cur)
                cur = _append(cur, ln["text"], keep)
                prev = ln
                if not marks or marks[-1][1] != page:
                    # the page starts at the first character this line contributed
                    marks.append((done + min(before + (1 if before else 0), len(cur)), page))
        if cur:
            paras.append(cur)
        out[n] = (paras, marks)
    return out


def chapters() -> dict[int, list[dict]]:
    """{mozi chapter number: [{'text': paragraph, 'page': first book page}]}"""
    out = {}
    for n, (paras, marks) in _assembled().items():
        res, off = [], 0
        for ptxt in paras:
            page = max((pg for (o, pg) in marks if o <= off), default=marks[0][1])
            res.append({"text": ptxt, "page": page})
            off += len(ptxt) + 1
        out[n] = res
    return out


def chapter_text_pages(n: int):
    """(chapter text with paragraphs joined by '\n', function offset -> book page)"""
    paras, marks = _assembled()[n]
    text = "\n".join(paras)

    def page_at(off: int) -> int:
        return max((pg for (o, pg) in marks if o <= off), default=marks[0][1])
    return text, page_at


def chapter_text(n: int) -> str:
    return chapter_text_pages(n)[0]


def load_align() -> dict:
    return json.loads(ALIGN.read_text(encoding="utf-8")) if ALIGN.exists() else {}


if __name__ == "__main__":
    import sys
    chs = chapters()
    sel = [int(a) for a in sys.argv[1:]] or sorted(chs)
    for n in sel:
        print(f"===== chapter {n}: {len(chs[n])} paragraphs")
        for k, p in enumerate(chs[n], 1):
            print(f"[{k} p.{p['page']}] {p['text']}")
