"""Milindapañha: Pali (VRI CSCD s0518m.nrf.xml) cut into pañhas with SuttaCentral uids
(mil1 … mil8), and T. W. Rhys Davids' translation (SBE 35–36, sacred-texts.com static pages)
cut into the same units.

Alignment of the translation: both texts carry the page numbers of Trenckner's PTS edition
(CSCD <pb ed="P">, Rhys Davids' bracketed '[25]').  Each Pali unit start is placed on a
continuous 'Trenckner page' scale (page + fraction of the page), every English paragraph
start likewise, and a monotone dynamic-programming alignment picks, for every Pali unit
start, an English paragraph start — strongly preferring Rhys Davids' own headings
('[ON HONOURS PAID TO THE BUDDHA.]', 'CHAPTER 2.') and numbered sections."""

from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path

import cscd
from units import Unit

HEADING_RENDS = {"subhead", "subsubhead", "chapter", "title", "book", "nikaya"}


# ------------------------------------------------------------------- Pali units
def pali_units(path: Path, sc_titles: dict[str, str]) -> list[Unit]:
    lines = cscd.to_lines(cscd.parse_book(path), HEADING_RENDS)
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    section = vagga = 0
    k = 0
    ctx: list[str] = ["Milindapañha"]

    def open_unit(uid: str, heading: str, ln) -> None:
        nonlocal cur
        cur = Unit("panha", heading, list(ctx), key=uid, on=[])
        cur.lines = list(pending) + ([ln] if ln is not None else [])
        pending.clear()
        units.append(cur)

    for ln in lines:
        t = ln.text
        r = ln.first.rend
        if ln.kind == "heading":
            if r == "chapter" and t == "Milindapañhapāḷi":
                ctx = ["Milindapañha"]
                pending.append(ln)
                continue
            if t == "1. Bāhirakathā":
                section = 2
                ctx = ["Milindapañha", t]
                open_unit("mil2", t, ln)
                continue
            if r == "chapter":
                section = {"2-3. Milindapañho": 3, "4. Meṇḍakapañho": 5, "5. Anumānapañho": 6,
                           "6. Opammakathāpañho": 7}[t]
                ctx = ["Milindapañha", t]
                vagga = 0
                pending.append(ln)
                continue
            if r == "title":
                if t == "Milindapañhapucchāvisajjanā":
                    open_unit("mil3.8", t, ln)
                    continue
                if t == "Meṇḍakapañhārambhakathā":
                    section, k = 4, 0
                    ctx = ["Milindapañha", t]
                    pending.append(ln)
                    continue
                vagga = int(re.match(r"(\d+)\.", t).group(1)) + (1 if section == 7 else 0)
                ctx = ctx[:2] + [t]
                pending.append(ln)
                continue
            if r == "nikaya" and t == "Mātikā":
                open_unit("mil7.1", t, ln)
                continue
            if r == "nikaya" and t == "Nigamanaṃ":
                ctx = ["Milindapañha"]
                open_unit("mil8", t, ln)
                continue
            if r == "subhead" and section in (3, 5, 6, 7):
                n = int(re.match(r"(\d+)\.", t).group(1))
                open_unit(f"mil{section}.{vagga}.{n}", t, ln)
                continue
            if r == "subhead" and section == 4:
                k += 1
                open_unit(f"mil4.{k}", t, ln)
                continue
            if r == "subhead" and section == 2:          # 'Pubbayogādi' inside the Bāhirakathā
                cur.lines.append(ln)
                continue
        if cur is None and section == 0 and ln.n:      # opening stanzas → mil1
            open_unit("mil1", "Milindapañhapāḷi", None)
            cur.lines.append(ln)
            continue
        if cur is None:
            pending.append(ln)
            continue
        cur.lines.append(ln)
    if pending:
        cur.lines += pending
    for u in units:
        u.on = []
        u.sc_title = sc_titles.get(u.key, "")
    return units


# ------------------------------------------------------------------ English text
@dataclass
class EPara:
    kind: str                  # heading | text
    text: str
    file: str
    tmarks: list = field(default_factory=list)   # [(trenckner page, pos)]
    sbe: tuple = (None, None)                   # SBE (volume, page) at start
    sbe_end: tuple = (None, None)
    number: int | None = None  # Rhys Davids' section number ('25. …')
    pos: int = 0               # offset in the concatenated English stream
    y: float = 0.0             # Trenckner page coordinate of the paragraph start


FN_REF = re.compile(r'(?:&nbsp;|\s)*<A NAME="fr_\d+"></A><A HREF="#fn_\d+"><FONT SIZE="1">\d+</FONT></A>', re.I)
TPAGE = re.compile(r"\[(?:<B>)?(\d{1,3})(?:</B>)?\]", re.I)
CONT = re.compile(r'<FONT SIZE=-2 COLOR=GREEN>\[paragraph continues\]</FONT>\s*', re.I)
SBEPAGE = re.compile(r'<A NAME="page_(\d+)"><FONT SIZE=1 COLOR=GREEN>p\. \d+</FONT></A>', re.I)


def _clean(fragment: str) -> tuple[str, list[tuple[int, int]]]:
    """HTML fragment → plain text + Trenckner page markers (page, pos)."""
    s = FN_REF.sub("", fragment)
    s = re.sub(r"<BR\s*/?>", " ", s, flags=re.I)
    s = TPAGE.sub(lambda m: f"{m.group(1)}", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = s.replace("\xa0", " ")
    s = re.sub(r"\s+", " ", s)
    out = ""
    marks = []
    for i, piece in enumerate(re.split("(\\d+)", s)):
        if i % 2:
            marks.append((int(piece), len(out)))
            continue
        if out.endswith(" ") and piece.startswith(" "):
            piece = piece[1:]
        if not out and piece.startswith(" "):
            piece = piece[1:]
        out += piece
    text = out.rstrip()
    return text, [(p, min(pos, len(text))) for p, pos in marks]


TERMINAL = tuple(".!?:;'\"’”)]—")


# transcription slips in Trenckner page markers (the only one: '[1981' for '[198]')
MARKER_TYPOS = {"sbe3515.htm": [("[1981 ", "[<B>198</B>] ")]}
FOOTNOTE_P = re.compile(r'^\s*(<A NAME="fn_\d+">|\d+:\d+\s)', re.I)
REPAIRS: list[str] = []


def _items(path: Path) -> list[tuple[str, str]]:
    """Body of one sacred-texts page as [(tag, inner html)] in reading order, footnotes
    removed.  sbe3611.htm misplaces the text of SBE 36 p. 319 inside its footnote list; any
    such block (a page anchor inside the footnotes, up to the next footnote) is moved back in
    front of the first later page of the main text."""
    raw = path.read_text(encoding="latin-1")
    body = raw[raw.index("<BODY"):]
    body = body[body.index("<HR>") + 4:]                          # drop top navigation
    items = [(m.group(1).upper(), m.group(2)) if m.group(1) else ("P", m.group(3))
             for m in re.finditer(r"<(H[1-6])[^>]*>(.*?)</\1>|<P[^>]*>(.*?)</P>", body, flags=re.S | re.I)]
    fn = next((i for i, (tag, h) in enumerate(items) if tag.startswith("H") and
               re.sub(r"<[^>]+>", "", h).strip() == "Footnotes"), len(items))
    main, rest = items[:fn], items[fn + 1:]
    blocks, cur = [], None
    for tag, h in rest:
        if tag == "P" and SBEPAGE.search(h) and re.fullmatch(r"\s*p\.\s*\d+\s*", re.sub(r"<[^>]+>", "", h)):
            cur = [(tag, h)]
            blocks.append(cur)
        elif cur is not None and tag == "P" and FOOTNOTE_P.match(re.sub(r"^\s+", "", h)):
            cur = None
        elif cur is not None and tag == "P" and FOOTNOTE_P.match(re.sub(r"<[^>]+>", "", h).strip()):
            cur = None
        elif cur is not None:
            cur.append((tag, h))
    for blk in blocks:
        pg = int(SBEPAGE.search(blk[0][1]).group(1))
        at = next((i for i, (tag, h) in enumerate(main)
                   if tag == "P" and SBEPAGE.search(h) and int(SBEPAGE.search(h).group(1)) > pg), len(main))
        main[at:at] = blk
        REPAIRS.append(f"{path.name}: text of SBE page {pg} found inside the footnote list, moved before main-text "
                       f"page {int(SBEPAGE.search(main[at + len(blk)][1]).group(1)) if at + len(blk) < len(main) else 'end'}")
    return main


def english_paragraphs(files: list[tuple[Path, int]]) -> list[EPara]:
    """files: (path, SBE volume).  Returns the translation as headings and paragraphs, with
    page breaks removed and paragraphs split by a page break re-joined."""
    paras: list[EPara] = []
    REPAIRS.clear()
    for path, vol in files:
        sbe_page = None
        page_break = False
        for tag, inner in _items(path):
            if tag.startswith("H"):
                text, marks = _clean(inner)
                if text:
                    paras.append(EPara("heading", text, path.name, marks, (vol, sbe_page), (vol, sbe_page)))
                page_break = False
                continue
            pm = SBEPAGE.search(inner)
            start_page = sbe_page
            if pm:
                before = re.sub(r"<[^>]+>|&nbsp;|\s", "", inner[:pm.start()])
                sbe_page = int(pm.group(1))
                if not before:                     # page break before this paragraph
                    page_break = True
                    start_page = sbe_page
                inner = SBEPAGE.sub("", inner)
            cont = bool(CONT.search(inner))
            inner = CONT.sub("", inner)
            for bad, good in MARKER_TYPOS.get(path.name, []):
                if bad in inner:
                    inner = inner.replace(bad, good)
                    REPAIRS.append(f"{path.name}: garbled page marker {bad.strip()!r} read as {good.strip()!r}")
            text, marks = _clean(inner)
            if not text or re.fullmatch(r"_+", text):
                continue
            prev = paras[-1] if paras else None
            joinable = (prev is not None and prev.kind == "text" and prev.file == path.name and page_break and
                        (cont or text[:1].islower() or not prev.text.endswith(TERMINAL)))
            if joinable:
                off = len(prev.text) + 1
                prev.text = prev.text + " " + text
                prev.tmarks += [(p, pos + off) for p, pos in marks]
                prev.sbe_end = (vol, sbe_page)
            else:
                num = re.match(r"(\d+)\.\s", text)
                paras.append(EPara("text", text, path.name, marks, (vol, start_page), (vol, sbe_page),
                                   int(num.group(1)) if num else None))
            page_break = False
    pos = 0
    for p in paras:
        p.pos = pos
        pos += len(p.text) + 1
    return paras


def page_scale(starts: list[int], marks: list[tuple[int, int]], total: int) -> list[float]:
    """Map stream positions to a continuous page coordinate using (page, pos) markers: page p
    begins at pos, positions between two markers are interpolated linearly (before the first
    marker / after the last one, 2,500 characters per page are assumed).  `total` is unused."""
    marks = sorted(marks, key=lambda x: x[1])
    out = []
    j = -1
    for s in starts:
        while j + 1 < len(marks) and marks[j + 1][1] <= s:
            j += 1
        if j < 0:
            first_p, first_pos = marks[0]
            out.append(first_p - 1 + max(0.0, 1 - (first_pos - s) / 2500))
            continue
        p, ppos = marks[j]
        if j + 1 < len(marks):
            q, qpos = marks[j + 1]
            span = max(qpos - ppos, 1) / max(q - p, 1)
        else:
            span = 2500
        out.append(p + min((s - ppos) / span, 0.999 * max(1, (marks[j + 1][0] - p) if j + 1 < len(marks) else 1)))
    return out


def page_interval(starts: list[int], marks: list[tuple[int, int]]) -> list[tuple[float, float]]:
    """Like page_scale, but where consecutive markers skip pages (the translator left a
    passage out) a position may lie anywhere in the skipped range: return (lo, hi) with
    lo = forward estimate from the previous marker and hi = backward estimate from the next
    one, both at the typical characters-per-page rate of the stream."""
    marks = sorted(marks, key=lambda x: x[1])
    rates = sorted((b[1] - a[1]) for a, b in zip(marks, marks[1:]) if b[0] - a[0] == 1)
    rate = rates[len(rates) // 2] if rates else 2000
    point = page_scale(starts, marks, 0)
    out = []
    j = -1
    for s, y in zip(starts, point):
        while j + 1 < len(marks) and marks[j + 1][1] <= s:
            j += 1
        if 0 <= j < len(marks) - 1 and marks[j + 1][0] - marks[j][0] >= 2:
            (p, ppos), (q, qpos) = marks[j], marks[j + 1]
            lo = min(p + (s - ppos) / rate, q - 0.001)
            hi = max(q - (qpos - s) / rate, p)
            out.append((lo, hi) if lo <= hi else (y, y))
        else:
            out.append((y, y))
    return out


# -------------------------------------------------------------------- alignment
def line_markers(line, ed: str = "P") -> list[tuple[int, int]]:
    """(page, position in line.text) for the page breaks inside a (possibly merged) line."""
    out = []
    off = 0
    for b in line.blocks:
        for e, pg, pos in b.markers:
            if e == ed:
                out.append((int(pg.split(".")[-1]), off + pos))
        off += len(b.text) + 1
    return out


def classify(paras: list[EPara]) -> None:
    """Mark Rhys Davids' bracketed titles as headings, '[Here ends …]' lines as ends, and
    record the Book each paragraph belongs to."""
    book = "I"
    for p in paras:
        m = re.match(r"BOOK ([IVX]+)\.", p.text)
        if p.kind == "heading" and m:
            book = m.group(1)
        bare = re.sub(r"[^A-Za-zÀ-ÿ]", "", p.text)
        if p.kind == "text" and re.match(r"^\[(Here ends|Here end)", p.text):
            p.kind = "end"
        elif p.kind == "text" and p.text.startswith("[") and len(p.text) < 200 and bare and bare == bare.upper():
            p.kind = "heading"
        elif p.kind == "text" and re.match(r"^Here ends the", p.text):
            p.kind = "end"
        p.book = book


def align(units: list, paras: list[EPara]) -> list[int]:
    """Index of the first English paragraph of every Pali unit (monotone)."""
    # Pali page coordinates of unit starts
    pos = 0
    starts, marks = [], []
    for u in units:
        starts.append(pos)
        for ln in u.lines:
            marks += [(pg, pos + p) for pg, p in line_markers(ln)]
            pos += len(ln.text) + 1
    X = page_scale(starts, marks, pos)
    emarks = [(pg, p.pos + q) for p in paras for pg, q in p.tmarks]
    YI = page_interval([p.pos for p in paras], emarks)
    Y = [lo for lo, _hi in YI]
    classify(paras)
    N, M = len(units), len(paras)

    def kindcost(j: int) -> float:
        p = paras[j]
        if p.kind == "heading":
            return 0.0
        if j > 0 and paras[j - 1].kind == "end":
            return 0.05
        if p.number is not None:
            return 0.25 if p.book in ("II", "III") else 0.6
        if p.kind == "end":
            return 5.0
        return 0.9

    def skipcost(j: int) -> float:
        p = paras[j]
        if p.kind == "heading":
            # a heading inside a unit is fine only if the previous paragraph is also a heading
            return 0.0 if (j > 0 and paras[j - 1].kind == "heading") else 1.2
        if p.number is not None and p.book in ("II", "III"):
            return 0.35
        return 0.0

    S = [0.0]
    for j in range(M):
        S.append(S[-1] + skipcost(j))
    INF = float("inf")
    EMPTY = 2.0          # a unit whose English would contain no text paragraph
    prev = [INF] * M
    back = [[0] * M for _ in range(N)]
    for i in range(N):
        cur = [INF] * M
        pm, pm_arg = INF, -1         # best predecessor j' with a text paragraph in [j', j)
        run, run_arg = INF, -1       # best predecessor j' after the last text paragraph
        for j in range(M):
            lo, hi = YI[j]
            c = min(max(lo - X[i], 0.0, X[i] - hi), 3.0) + kindcost(j)
            if i == 0:
                if j == 0:
                    cur[j] = c
                continue
            if j > 0 and prev[j - 1] < INF:      # admit j-1 as predecessor
                val = prev[j - 1] - S[j]
                if paras[j - 1].kind == "text":
                    if run < pm:
                        pm, pm_arg = run, run_arg
                    if val < pm:
                        pm, pm_arg = val, j - 1
                    run, run_arg = INF, -1
                elif val < run:
                    run, run_arg = val, j - 1
            if pm_arg >= 0 and pm + S[j] + c < cur[j]:
                cur[j] = pm + S[j] + c
                back[i][j] = pm_arg
            if run_arg >= 0 and run + EMPTY + S[j] + c < cur[j]:
                cur[j] = run + EMPTY + S[j] + c
                back[i][j] = run_arg
            if prev[j] < INF and prev[j] + c + EMPTY < cur[j]:     # same paragraph as previous unit
                cur[j] = prev[j] + c + EMPTY
                back[i][j] = j
        prev = cur
    j = min(range(M), key=lambda k: prev[k] + (S[M] - S[k + 1]))
    path = [0] * N
    for i in range(N - 1, -1, -1):
        path[i] = j
        j = back[i][j]
    align.X, align.Y = X, Y
    return path
