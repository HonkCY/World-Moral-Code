"""Homer H. Dubs, The Works of Hsüntze (1928): main text from the archive.org ABBYY OCR, and
its alignment with the Xunzi segments (dubs_align.json).

Extraction (deterministic, from archive/dubs-dli-103953_abbyy.gz):
  * pages = scan pages 33-322 (book pp. 31-320, Books I-XXIII); book page = scan index - 2
  * running heads (blocks above the text block) and book headings (BOOK …, title line) dropped
  * main-text lines = lines whose characters are mostly in the page's main font size; smaller
    lines (footnotes, marginal paragraph headings set on their own line) dropped
  * characters outside the main text column (marginal headings, Wang Xianqian folio numbers)
    dropped; footnote reference marks (OCR'd as ® * ^ » … or raised digits) dropped
  * line-end hyphenation joined unless the hyphenated form occurs elsewhere inside a line
  * a new paragraph starts at an indented line; verse lines (deep indent) are kept as lines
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
CACHE = ROOT / ".cache" / "sources" / "confucian-xiaojing-xunzi"
ALIGN = HERE / "dubs_align.json"
WORDS = Path("/usr/share/dict/words")
NS = "{http://www.abbyy.com/FineReader_xml/FineReader6-schema-v1.xml}"

# two independent scans (Digital Library of India copies) of the same 1928 printing
SCANS = {
    "103953": {"file": CACHE / "archive" / "dubs-dli-103953_abbyy.gz", "head_fs": 8.5, "body_fs": 7.0},
    "280269": {"file": CACHE / "archive" / "dubs-dli-280269_abbyy.gz", "head_fs": 10.0, "body_fs": 9.0},
}
FIRST_PAGE, LAST_PAGE = 31, 321           # book pages: Book I … end of "A Gloss"
MARK_SYMBOLS = set("®^*»«°†‡§¶■●•►◄©™¹²³⁴⁵⁶⁷⁸⁹⁰")

# Book starts (book page) from Dubs's table of contents, with the Xunzi chapter of each Book.
# "GLOSS" = Dubs's "A Gloss" (pp. 319-321) = the closing eulogy of 堯問篇 (ch. 32).
BOOKS = [("I", 1, 31), ("II", 2, 43), ("IV", 4, 55), ("V", 5, 67), ("VI", 6, 77), ("VII", 7, 81),
         ("VIII", 8, 91), ("IX", 9, 121), ("X", 10, 151), ("XI", 11, 155), ("XV", 15, 157),
         ("XVI", 16, 171), ("XVII", 17, 173), ("XVIII", 18, 187), ("XIX", 19, 213), ("XX", 20, 247),
         ("XXI", 21, 257), ("XXII", 22, 281), ("XXIII", 23, 301), ("GLOSS", 32, 319)]


# first words of Books whose first page also carries the end of the previous Book
BOOK_FIRST = {"XXI": r"Every\S* that men suf"}

TITLES = {"I": "AN ENCOURAGEMENT TO STUDY", "II": "SELF-CULTIVATION", "IV": "ON HONOUR AND SHAME",
          "V": "AGAINST PHYSIOGNOMY", "VI": "AGAINST THE TEN PHILOSOPHERS", "VII": "THE CONFUCIANS",
          "VIII": "THE MERIT OF THE CONFUCIAN", "IX": "KINGLY GOVERNMENT", "X": "A RICH COUNTRY",
          "XI": "KINGS AND LORDS PROTECTOR", "XV": "A DEBATE ON MILITARY AFFAIRS", "XVI": "A STRONG COUNTRY",
          "XVII": "CONCERNING HEAVEN", "XVIII": "ON THE CORRECTION OF ERRORS",
          "XIX": "ON THE RULES OF PROPER CONDUCT", "XX": "ON MUSIC", "XXI": "THE REMOVAL OF PREJUDICES",
          "XXII": "ON THE RECTIFICATION OF TERMS", "XXIII": "THE NATURE OF MAN IS EVIL", "GLOSS": "A GLOSS"}


def _similar(a: str, b: str) -> bool:
    import difflib
    a = re.sub(r"[^A-Z]", "", a.upper()); b = re.sub(r"[^A-Z]", "", b.upper())
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.6


def _running(text: str, rom: str) -> bool:
    """Caps lines that are running heads or section labels, not translation."""
    t = re.sub(r"\b[IVXLCDM]+\b|\d+", " ", text.upper())
    return (_similar(t, "THE WORKS OF HSUNTZE") or _similar(t, TITLES[rom])
            or bool(re.search(r"PARA\w*\s+FROM\s+BOOK", t)))


def _chars(line):
    """[(char, l, t, r, b, fs)] for a <line>."""
    out = []
    for fm in line.findall(NS + "formatting"):
        fs = float(fm.get("fs") or 0)
        for c in fm.findall(NS + "charParams"):
            ch = c.text if c.text is not None else " "
            out.append((ch, int(c.get("l")), int(c.get("t")), int(c.get("r")), int(c.get("b")), fs))
    return out


def _upper_ratio(t: str) -> float:
    letters = [c for c in t if c.isalpha()]
    return sum(c.isupper() for c in letters) / len(letters) if letters else 1.0


def _page_lines(page, head_fs: float, body_fs_global: float) -> tuple[list[dict], str | None]:
    """Main-text lines of a page [{x, text, top, w}] and the running-head text."""
    lines = []
    for block in page.findall(NS + "block"):
        if block.get("blockType") != "Text":
            continue
        for line in block.iter(NS + "line"):
            ch = _chars(line)
            if any(c[0].strip() for c in ch):
                lines.append((line, ch))
    if not lines:
        return [], None
    lines.sort(key=lambda lc: int(lc[0].get("t")))
    # running head (page number, book title): everything ending in the top 8.5 % of the page
    # (the first text line ends at ~10.7 % of the page height in both scans)
    H = int(page.get("height"))
    head = " ".join("".join(c[0] for c in ch) for ln, ch in lines if int(ln.get("b")) < 0.085 * H) or None
    lines = [(ln, ch) for ln, ch in lines if int(ln.get("b")) >= 0.085 * H]
    if not lines:
        return [], head
    fs_count = Counter(c[5] for _, ch in lines for c in ch if c[0].strip())
    total = sum(fs_count.values()) or 1
    near = sum(n for f, n in fs_count.items() if abs(f - body_fs_global) <= 0.25)
    if near >= 40:          # the page has text in the book's body font: that is the main text
        main_fs = body_fs_global
    else:                   # otherwise the largest font carrying >= 15 % of the characters
        cands = [f for f, n in fs_count.items() if n >= 0.15 * total and f < head_fs]
        main_fs = max(cands) if cands else max(fs_count, key=fs_count.get)
    keep, caps = [], []
    for line, ch in lines:
        vis = [c for c in ch if c[0].strip()]
        big = [c for c in vis if main_fs - 0.25 <= c[5] < head_fs]
        if len(big) < 0.6 * len(vis) or len(big) < 2:
            # small-capital lines centred in the column are Dubs's titles taken from the Chinese
            # text (preface: "the paragraph titles placed in the middle of the page are original")
            txt = "".join(c[0] for c in ch)
            if sum(c.isalpha() for c in txt) >= 8 and _upper_ratio(txt) >= 0.8 and max(c[5] for c in vis) < head_fs:
                caps.append((line, ch))
            continue
        keep.append((line, ch, big))
    if not keep:
        return [], head
    firsts = sorted(min(c[1] for c in big) for _, _, big in keep)
    lasts = sorted(max(c[3] for c in big) for _, _, big in keep)
    Lc, Rc = firsts[len(firsts) // 5], lasts[(len(lasts) * 4) // 5]
    Wc = max(Rc - Lc, 1)
    for line, ch in caps:                      # keep only centred caps lines inside the column
        vis = [c for c in ch if c[0].strip() and Lc - 0.01 * Wc <= (c[1] + c[3]) / 2 <= Rc + 0.01 * Wc]
        if sum(c[0].isalpha() for c in vis) < 8:
            continue
        l, r = min(c[1] for c in vis), max(c[3] for c in vis)
        if abs((l - Lc) - (Rc - r)) < 0.2 * Wc:
            keep.append((line, ch, vis))
    keep.sort(key=lambda k: int(k[0].get("t")))
    L = firsts[len(firsts) // 5]
    R = lasts[(len(lasts) * 4) // 5]
    W = max(R - L, 1)
    out = []
    for line, ch, big in keep:
        base = int(line.get("baseline"))
        kept = []
        for c in ch:
            ch_, l, t, r, b, fs = c
            mid = (l + r) / 2
            if ch_.strip() and (mid < L - 0.01 * W or mid > R + 0.01 * W):
                continue
            if ch_ in MARK_SYMBOLS:
                continue
            if ch_.isdigit() and base - b > 0.007 * W:          # raised digit = footnote reference
                continue
            kept.append(c)
        txt = "".join(c[0] for c in kept)
        if txt.strip():
            vis = [c for c in kept if c[0].strip()]
            out.append({"x": (min(c[1] for c in vis) - L) / W, "end": (R - max(c[3] for c in vis)) / W,
                        "text": txt, "top": int(line.get("t")),
                        "caps": _upper_ratio(txt) >= 0.8 and sum(c.isalpha() for c in txt) >= 8})
    return out, head


@lru_cache(maxsize=2)
def extract(scan: str) -> dict[int, list[dict]]:
    """{book_page: [line dicts]} for one scan; book page = scan index - offset, where the
    offset is the most common (index - printed page number) over the running heads."""
    raw = {}
    idx = -1
    with gzip.open(SCANS[scan]["file"], "rb") as f:
        for ev, el in ET.iterparse(f, events=("end",)):
            if el.tag != NS + "page":
                continue
            idx += 1
            raw[idx] = _page_lines(el, SCANS[scan]["head_fs"], SCANS[scan]["body_fs"])
            el.clear()
    offs = Counter()
    for i, (_, head) in raw.items():
        for n in re.findall(r"(?<!\d)(\d{2,3})(?!\d)", head or ""):
            if FIRST_PAGE <= int(n) <= LAST_PAGE:
                offs[i - int(n)] += 1
    off = offs.most_common(1)[0][0]
    return {i - off: lines for i, (lines, _) in raw.items() if FIRST_PAGE <= i - off <= LAST_PAGE}


@lru_cache(maxsize=1)
def _words() -> frozenset:
    return frozenset(w.strip().lower() for w in WORDS.read_text(encoding="utf-8", errors="ignore").split())


def _bad_rate(lines: list[dict]) -> float:
    toks = [t for t in re.findall(r"[A-Za-z]+", " ".join(ln["text"] for ln in lines))
            if len(t) >= 2 and not t[0].isupper()]
    if not toks:
        return 1.0
    return sum(t.lower() not in _words() for t in toks) / len(toks)


CHOICE = HERE / "dubs_page_choice.json"


def choose_pages() -> dict[int, str]:
    """Per book page, the scan whose OCR has fewer non-dictionary words (lower-case tokens
    checked against /usr/share/dict/words; ties -> scan 103953). Run once and frozen in
    dubs_page_choice.json so that the build does not depend on the system word list."""
    a, b = extract("103953"), extract("280269")
    choice = {}
    for p in range(FIRST_PAGE, LAST_PAGE + 1):
        la, lb = a.get(p, []), b.get(p, [])
        choice[p] = "280269" if lb and (not la or _bad_rate(lb) < _bad_rate(la)) else "103953"
    return choice


@lru_cache(maxsize=1)
def pages() -> tuple[dict[int, list[dict]], dict[int, str]]:
    """Lines per book page, taken from the scan recorded in dubs_page_choice.json."""
    if CHOICE.exists():
        choice = {int(k): v for k, v in json.loads(CHOICE.read_text(encoding="utf-8"))["pages"].items()}
    else:
        choice = choose_pages()
    scans = {k: extract(k) for k in SCANS}
    return {p: scans[choice[p]].get(p, []) for p in choice}, choice


def book_paragraphs() -> dict[str, list[dict]]:
    """{book: [{'text': …, 'page': n}]} paragraphs of Dubs's translation."""
    pg, _ = pages()
    out: dict[str, list[dict]] = {}
    for k, (rom, ch, p0) in enumerate(BOOKS):
        p1 = BOOKS[k + 1][2] if k + 1 < len(BOOKS) else LAST_PAGE + 1
        lines = []
        for p in range(p0, p1):
            pl = pg.get(p, [])
            if p == p0:     # drop the 'BOOK n' line and the book title (Dubs's TOC titles)
                while pl and re.match(r"\s*BOOK\b", pl[0]["text"]):
                    pl = pl[1:]
                if pl and _upper_ratio(pl[0]["text"]) >= 0.7 and _similar(pl[0]["text"], TITLES[rom]):
                    pl = pl[1:]
            lines += [dict(ln, page=p) for ln in pl if not (ln.get("caps") and _running(ln["text"], rom))]
        out[rom] = _paragraphs(lines)
    # Books that begin in the middle of a page: move the end of the previous Book back to it
    for k, (rom, ch, p0) in enumerate(BOOKS):
        pat = BOOK_FIRST.get(rom)
        if pat:
            prev = BOOKS[k - 1][0]
            while out[rom] and not re.match(pat, out[rom][0]["text"]):
                out[prev].append(out[rom].pop(0))
            if not out[rom]:
                raise ValueError(f"Book {rom}: first words {pat!r} not found")
    return out


def _paragraphs(lines: list[dict]) -> list[dict]:
    paras: list[dict] = []
    cur: list[str] = []
    cur_page = None

    def flush():
        nonlocal cur
        if cur:
            paras.append({"text": _join(cur), "page": cur_page})
        cur = []
    for ln in lines:
        x, t = ln["x"], ln["text"].strip()
        if ln.get("caps"):                         # centred title lines: a paragraph of their own
            flush()
            cur_page = ln["page"]
            if paras and paras[-1].get("caps"):
                prev = paras[-1]["text"]
                paras[-1]["text"] = prev[:-1] + "-\u00ad" + t if prev.endswith("-") else prev + " " + t
            else:
                paras.append({"text": t, "page": cur_page, "caps": True})
            continue
        verse = x > 0.12 and ln["end"] > 0.08
        if 0.025 < x <= 0.12 or (x > 0.12 and not verse):
            flush()
            cur_page = ln["page"]
        if cur_page is None:
            cur_page = ln["page"]
        cur.append(("\n" if verse else " ") + t + ("\n" if verse else ""))
    flush()
    return paras


def _join(parts: list[str]) -> str:
    s = ""
    for part in parts:
        if s.endswith("-") and part[:1] == " " and part[1:2].islower():
            s = s + "\u00ad" + part[1:]          # provisional: decided in _resolve_hyphens
        else:
            s += part
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" *\n+ *", "\n", s).strip()
    return s


def _resolve_hyphens(text: str, vocab: set[str]) -> str:
    def rep(m: re.Match) -> str:
        a, b = m.group(1), m.group(2)
        return f"{a}-{b}" if f"{a}-{b}".lower() in vocab else f"{a}{b}"
    text = re.sub(r"([A-Za-z'‘’]+)-\u00ad([a-z]+)", rep, text)
    return re.sub(r"([A-Z]+)-\u00ad([A-Z]+)", r"\1\2", text)     # caps titles: CON- SEQUENCES


@lru_cache(maxsize=1)
def books() -> dict[str, list[dict]]:
    bp = book_paragraphs()
    allt = " ".join(p["text"] for ps in bp.values() for p in ps)
    vocab = {w.lower() for w in re.findall(r"[A-Za-z'‘’]+-[a-z]+", allt.replace("-­", "­"))}
    for ps in bp.values():
        for p in ps:
            p["text"] = _resolve_hyphens(p["text"], vocab)
    return bp


# ------------------------------------------------------------- alignment
_BOUNDARY = re.compile(r"(?:[.?!;:]['’”\"]*\s+|\n)")


def _sentence_start(text: str, pos: int) -> int:
    """Move a cut back to the start of the sentence / line holding the snippet (snippets are
    chosen inside the first words of the segment's first sentence; OCR may garble its first word)."""
    window = text[max(0, pos - 80):pos]
    m = list(_BOUNDARY.finditer(window))
    return pos - len(window) + m[-1].end() if m else pos


def aligned_segments() -> dict[str, dict]:
    """{segment id: {'text': Dubs English, 'note': …}} following dubs_align.json."""
    if not ALIGN.exists():
        return {}
    spec = json.loads(ALIGN.read_text(encoding="utf-8"))
    bp = books()
    out = {}
    for rom, entry in spec["books"].items():
        text = "\n\n".join(p["text"] for p in bp[rom])
        cuts = []
        for sid, start in entry["starts"]:          # [segment id, start snippet; "^" = book start]
            if start == "^":
                cuts.append((0, sid))
                continue
            pos = text.find(start)
            if pos < 0 or text.find(start, pos + 1) >= 0:
                raise ValueError(f"Dubs {rom}: start snippet for {sid} not unique/found: {start!r}")
            # a snippet starting with a capital (or an opening quote) marks the exact start;
            # otherwise it lies inside the first sentence and the cut moves back to its start
            exact = start[0].isupper() or start[0] in "“\"‘'"
            cuts.append((pos if exact else _sentence_start(text, pos), sid))
        cuts.sort()
        ends = entry.get("ends", {})                # {segment id: end snippet} where Dubs stops early
        for k, (pos, sid) in enumerate(cuts):
            stop = cuts[k + 1][0] if k + 1 < len(cuts) else len(text)
            if sid in ends:
                e = text.find(ends[sid], pos)
                if e < 0 or e > stop:
                    raise ValueError(f"Dubs {rom}: end snippet for {sid} not found")
                stop = e + len(ends[sid])
            chunk = text[pos:stop].strip()
            chunk = re.sub(r"\n\n+", "\n", chunk)
            out[sid] = {"text": chunk, "note": entry.get("notes", {}).get(sid)}
    return out


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "freeze-pages":
        ch = choose_pages()
        CHOICE.write_text(json.dumps({"note": "Book page -> archive.org scan whose OCR text is used (fewer "
                                      "non-dictionary words; see dubs.choose_pages).",
                                      "pages": {str(k): v for k, v in sorted(ch.items())}}, indent=0),
                          encoding="utf-8")
        print("frozen", len(ch))
        sys.exit(0)
    bp = books()
    if len(sys.argv) > 1 and sys.argv[1] == "dump":
        for rom, ps in bp.items():
            print(f"===== BOOK {rom}: {len(ps)} paragraphs")
            for i, p in enumerate(ps):
                print(f"[{rom}:{i} p{p['page']}] {p['text']}")
    else:
        for rom, ps in bp.items():
            print(rom, len(ps), sum(len(p["text"]) for p in ps))
