"""Yoga Sūtra of Patañjali with Vyāsa's Yogabhāṣya.

Sanskrit: GRETIL, Pātañjalayogaśāstra (sūtra + bhāṣya), input by Philipp A. Maas, based on
Āgāśe's Ānandāśrama edition (1904).  The sūtra is the segment's original line; the bhāṣya goes into
`commentaries` (interpreter `vyasa`), never into the original.
English: J. H. Woods, The Yoga-System of Patañjali (Harvard Oriental Series 17, 1914), from the
archive.org scan `yogasystemofpata00wooduoft` (ABBYY OCR).  Woods prints the sūtra and Vyāsa's
comment in large type and Vācaspati Miśra's sub-commentary in smaller type; the type size is
recovered from the line pitch of the OCR and only the large-type text (sūtra + bhāṣya) is used.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import abbyy
import common as C

TEI_FILE = "sa_pataJjali-yogasUtra-with-bhASya.xml"
WOODS_ID = "yogasystemofpata00wooduoft"
WOODS_ABBYY = C.IA_DIR / WOODS_ID / f"{WOODS_ID}_abbyy.gz"
WOODS_CACHE = C.CACHE / "derived" / "woods_abbyy_lines.json"
PADA = {1: "Samādhipāda", 2: "Sādhanapāda", 3: "Vibhūtipāda", 4: "Kaivalyapāda"}
PADA_ZH = {1: "三昧品", 2: "修行品", 3: "神通品", 4: "獨存品"}
COUNTS = {1: 51, 2: 55, 3: 55, 4: 34}

_SUTRA = re.compile(r"^(.*?)\|\|\s*YS_(\d)\.(\d+)\s*\|\|\s*(.*)$", re.S)
_END = re.compile(r"\s*(\d)\.(\d+)\s*$")


# ----------------------------------------------------------------------------- Sanskrit
def _tokens() -> list[tuple]:
    """Flat token list of the TEI body: ('text', str) | ('sutra', pada, n, text)."""
    root = C.tei_root(TEI_FILE)
    body = root.find(f".//{C.TEI}body")
    toks: list[tuple] = []

    def emit_text(t: str) -> None:
        t = C.ws(t)
        if t:
            toks.append(("text", t))

    for el in body:
        tag = el.tag.replace(C.TEI, "")
        if tag == "l" and el.get("rend") == "bold":
            m = _SUTRA.match(C.tei_text(el))
            if not m:
                raise ValueError(f"bold line without sūtra marker: {C.tei_text(el)[:60]}")
            toks.append(("sutra", int(m.group(2)), int(m.group(3)), C.ws(m.group(1))))
            emit_text(m.group(4))
            continue
        # p / lg: split at nested bold sūtras
        buf: list[str] = []

        def walk(e: ET.Element) -> None:
            t = e.tag.replace(C.TEI, "")
            if t == "hi" and e.get("rend") == "bold" and "YS_" in "".join(e.itertext()):
                emit_text("".join(buf))
                buf.clear()
                m = _SUTRA.match(C.tei_text(e))
                toks.append(("sutra", int(m.group(2)), int(m.group(3)), C.ws(m.group(1))))
                if m.group(4).strip():
                    buf.append(m.group(4))
            else:
                if e.text:
                    buf.append(e.text)
                for c in e:
                    walk(c)
                    if c.tail:
                        buf.append(c.tail)

        if el.text:
            buf.append(el.text)
        for c in el:
            walk(c)
            if c.tail:
                buf.append(c.tail)
        emit_text("".join(buf))
        toks.append(("break",))
    return toks


def sanskrit() -> tuple[dict[tuple[int, int], dict], str]:
    """{(pāda, n): {'sutra': str, 'bhasya': [blocks]}}, and the title paragraph."""
    toks = _tokens()
    out: dict[tuple[int, int], dict] = {}
    intro: list[str] = []
    cur: tuple[int, int] | None = None
    para: list[str] = []
    title = ""
    for tk in toks:
        if tk[0] == "sutra":
            if cur is not None and para:
                out[cur]["bhasya"].append(" ".join(para))
                para = []
            _, p, n, text = tk
            cur = (p, n)
            out[cur] = {"sutra": C.nfc(text), "bhasya": [], "intro": list(intro)}
            if intro:
                C._count("yogabhasya_introductions")
            intro = []
            continue
        if tk[0] == "break":
            if cur is not None and para:
                out[cur]["bhasya"].append(" ".join(para))
                para = []
            continue
        t = C.nfc(tk[1])
        if cur is None:
            if t == "Pātañjalayogaśāstram":
                title = t
            else:
                intro.append(t)            # maṅgala verse before YS 1.1
            continue
        mc = re.match(r"^(iti śrīpāt.*?pād\S*\s*(?:\S+\s+)?\d\.)\s*(.*)$", t)
        if t.startswith("iti śrīpāt") and mc:
            out[cur]["bhasya"].append(mc.group(1))   # pāda colophon: end of the last comment of the pāda
            C._count("yogabhasya_colophons")
            if not mc.group(2):
                continue
            t = mc.group(2)
            if out[cur].get("closed"):
                intro.append(t)
                continue
        m = _END.search(t)
        if out[cur].get("closed"):
            intro.append(t)
            continue
        if m and (int(m.group(1)), int(m.group(2))) == cur:
            body = t[:m.start()].strip()
            if body:
                para.append(body)
            out[cur]["bhasya"].append(" ".join(para)) if para else None
            para = []
            out[cur]["closed"] = True
            continue
        para.append(t)
    for k, v in out.items():
        v["bhasya"] = [b for b in v["intro"] + v["bhasya"] if b]
        v.pop("intro", None)
        v.pop("closed", None)
    return out, title


# ------------------------------------------------------------------------------ English
BOOK_START_PAGES = {1: 48, 2: 148, 3: 248, 4: 344}     # leaves of the scan where each book begins


def _classify(lines: list[dict]) -> None:
    """Add 'cls' to every line: H (running head / heading), L (large type: sūtra + bhāṣya),
    M (medium type: Vācaspati's gloss), S (small type: footnotes).

    Large type is recognised by the OCR font size (>= 11 pt in the ABBYY output, against 9-10 pt for
    the gloss and the notes); footnotes by their tighter line pitch (< 60 px at 400 dpi)."""
    n = len(lines)
    first_on_page: set[int] = set()
    for i, ln in enumerate(lines):
        if i == 0 or lines[i - 1]["page"] != ln["page"]:
            first_on_page.add(i)
    for i, ln in enumerate(lines):
        nxt = lines[i + 1] if i + 1 < n else None
        prv = lines[i - 1] if i > 0 else None
        pn = nxt["t"] - ln["t"] if nxt and nxt["page"] == ln["page"] and nxt["block"] == ln["block"] else None
        pp = ln["t"] - prv["t"] if prv and prv["page"] == ln["page"] and prv["block"] == ln["block"] else None
        ok = [p for p in (pn, pp) if p is not None and 40 <= p < 88]
        pitch = max(ok) if ok else None
        if i in first_on_page and ln["t"] < 450 and re.search(r"[\[\]]", ln["text"]):
            c = "H"
        elif ln["fs"] >= 14 or re.match(r"^BOOK\b", ln["text"]):
            c = "H"
        elif ln["fs"] >= 11:
            c = "L"
        elif (pitch is not None and pitch < 60) or (ln["t"] > 2700 and re.match(r"^\d\s", ln["text"])):
            c = "S"
        else:
            c = "M"
        ln["cls"] = c
    # the footnote area: once a footnote starts near the foot of a page, every following
    # small-type line of that page (footnote continuations, printer's signature) is a note
    zone: dict[int, int] = {}
    for ln in lines:
        if ln["cls"] == "S" and ln["t"] > 2400:
            zone[ln["page"]] = min(zone.get(ln["page"], 10 ** 6), ln["t"])
    for ln in lines:
        if ln["cls"] == "M" and ln["t"] >= zone.get(ln["page"], 10 ** 6) - 10:
            ln["cls"] = "S"
        elif ln["cls"] == "M" and ln["t"] > 3150 and re.search(r"h\.\s*o\.\s*[sb]", ln["text"], re.I):
            ln["cls"] = "S"


def _vocab(lines: list[dict]) -> Counter:
    """Word forms (lower case, hyphenated compounds kept) found inside lines (not at line ends)."""
    v: Counter = Counter()
    for ln in lines:
        words = re.findall(r"[A-Za-z][A-Za-z-]*[A-Za-z]|[A-Za-z]", ln["text"])
        for w in words[:-1]:
            v[w.lower()] += 1
            for part in w.lower().split("-"):
                if part and "-" in w:
                    v[part] += 1
    return v


def _join(lines: list[str], vocab: Counter) -> str:
    """Join OCR lines; a line-final hyphen is dropped unless the hyphenated compound is attested
    elsewhere in the book more often than the closed form."""
    out = ""
    for t in lines:
        t = t.strip()
        if not out:
            out = t
            continue
        m = re.search(r"([A-Za-z]+)-$", out)
        n = re.match(r"([A-Za-z]+)", t)
        if m and n:
            a, b = m.group(1).lower(), n.group(1).lower()
            closed, hyph = a + b, a + "-" + b
            keep = (vocab.get(hyph, 0) > vocab.get(closed, 0)
                    or (vocab.get(closed, 0) == 0 and vocab.get(a, 0) >= 2 and vocab.get(b, 0) >= 2))
            if keep:
                out = out + t                     # keep the compound hyphen (Woods hyphenates compounds)
                C._count("woods_line_end_hyphens_kept")
            else:
                out = out[:-1] + t                # typographic hyphenation
                C._count("woods_line_end_hyphens_removed")
        else:
            out = out + " " + t
    return out


_FNMARK = re.compile(r"(?<=[a-z\]\),;:.])(\d{1,2})(?=[\s,.;:]|$)")


def _clean(text: str) -> str:
    n = len(_FNMARK.findall(text))
    if n:
        C._count("woods_footnote_markers_removed", n)
        text = _FNMARK.sub("", text)
    return C.ws(text)


ROMAN_BOOK = {"i": 1, "ii": 2, "iii": 3, "iv": 4}
SYNOPSIS_PAGES = (33, 45)          # "Translation of the Yoga-sutras without the comment" (pp. xxx-xlii)


def synopsis(lines: list[dict]) -> dict[tuple[int, int], str]:
    """First words of each sūtra in Woods's separate translation of the sūtras (front matter);
    used only to locate the sūtras in the body of the book."""
    text = " ".join(ln["text"] for ln in lines if SYNOPSIS_PAGES[0] <= ln["page"] <= SYNOPSIS_PAGES[1])
    out: dict[tuple[int, int], str] = {}
    for m in re.finditer(r"\b(i|ii|iii|iv|l|li|lii)\.\s*(\d+)\s+(?![-\d])(.{0,60})", text):
        bk = ROMAN_BOOK.get(m.group(1).replace("l", "i"))
        n = int(m.group(2))
        if bk and 1 <= n <= COUNTS[bk] and (bk, n) not in out:
            out[(bk, n)] = m.group(3)
    return out


def _sim(a: str, b: str) -> float:
    from difflib import SequenceMatcher
    a = re.sub(r"[^a-z]", "", a.lower())[:28]
    b = re.sub(r"[^a-z]", "", b.lower())[:28]
    if not a or not b:
        return 0.0
    k = min(len(a), len(b))
    return SequenceMatcher(None, a[:k], b[:k]).ratio()


def _sutra_text(lines: list[dict], s0: int) -> tuple[list[str], str, int]:
    """Sūtra lines starting at line s0, the non-bold remainder of the last sūtra line (start of
    the comment) and the index of the first line after the sūtra.  The sūtra is the bold text
    (OCR formatting runs); if the OCR lost the bold attribute, it runs to the first line ending a
    sentence (at most 5 lines)."""
    first = lines[s0]
    has_bold = any(b and r.strip() for r, b in first.get("runs", []))
    sut: list[str] = []
    i = s0
    if has_bold:
        done = False
        while i < len(lines) and not done and len(sut) < 6:
            ln = lines[i]
            parts, rest = [], []
            seen_plain = False
            runs = ln.get("runs", [])
            nxt_runs = lines[i + 1].get("runs", []) if i + 1 < len(lines) else []
            nxt_bold = next((b for r, b in nxt_runs if re.search(r"[A-Za-z]", r)), 0)
            for q, (r, b) in enumerate(runs):
                if seen_plain:
                    rest.append(r)
                elif b or not re.search(r"[A-Za-z]", r):
                    parts.append(r)
                else:
                    # a short non-bold run (italic Sanskrit word, OCR glitch) inside the sūtra
                    later_bold = any(bb and re.search(r"[A-Za-z]", rr) for rr, bb in runs[q + 1:])
                    at_end = not any(re.search(r"[A-Za-z]", rr) for rr, bb in runs[q + 1:])
                    if len(r.strip()) <= 15 and (later_bold or (at_end and nxt_bold)):
                        parts.append(r)
                        C._count("woods_short_plain_runs_kept_in_sutra")
                        continue
                    seen_plain = True
                    rest.append(r)
            text = "".join(parts).strip()
            if i == s0:
                text = re.sub(r"^\W{0,2}\S{1,2}\s*\.\s*", "", text)
            if text:
                sut.append(text)
            i += 1
            while i < len(lines) and lines[i]["cls"] in ("H", "S"):
                i += 1                          # running head / footnotes at a page break
            if seen_plain:
                done = True
                rest_text = "".join(rest).strip()
                if rest_text:
                    C._count("woods_sutra_lines_split_at_bold_end")
                return sut, rest_text, i
            if i < len(lines) and (lines[i]["cls"] != "L" or not any(b and r.strip() for r, b in lines[i].get("runs", []))):
                done = True
        return sut, "", i
    while i < len(lines) and len(sut) < 5:
        t = lines[i]["text"]
        if i == s0:
            t = re.sub(r"^\W{0,2}\S{1,2}\s*\.\s*", "", t)
        sut.append(t)
        i += 1
        if re.search(r"[.?]\s*$", t):
            break
    C._count("woods_sutras_without_bold_in_ocr")
    return sut, "", i


def woods() -> dict[tuple[int, int], dict]:
    """{(pāda, n): {'sutra': str, 'bhasya': [blocks], 'pages': [leaf numbers]}} from the OCR.

    Each sūtra is located in the body (line beginning with its number, text matching the
    synopsis, in or followed by large type); its comment is the large-type text after it up to
    the next medium-type (Vācaspati) line; large-type text after Vācaspati and before the next
    sūtra is Vyāsa's introduction to that sūtra."""
    lines = abbyy.cached_lines(WOODS_ABBYY, WOODS_CACHE)
    _classify(lines)
    vocab = _vocab(lines)
    syn = synopsis(lines)
    missing_syn = [(p, n) for p in COUNTS for n in range(1, COUNTS[p] + 1) if (p, n) not in syn]
    if missing_syn:
        C.STATS["woods_synopsis_missing"] = len(missing_syn)
    starts: dict[tuple[int, int], int] = {}
    order = [(p, n) for p in (1, 2, 3, 4) for n in range(1, COUNTS[p] + 1)]
    pos = 0
    for k in order:
        p, n = k
        lo = max(pos, next(i for i, ln in enumerate(lines) if ln["page"] >= BOOK_START_PAGES[p]))
        hi_page = BOOK_START_PAGES.get(p + 1, 10 ** 6)
        ref = syn.get(k, "")
        found = None
        for i in range(lo, len(lines)):
            ln = lines[i]
            if ln["page"] >= hi_page:
                break
            m = re.match(r"^\W{0,2}(\d{1,2}|[IlSO]{1,2}|\S{1,2})\s*\.\s*(.+)$", ln["text"])
            if not m:
                continue
            num_ok = m.group(1) == str(n)
            if ln["cls"] != "L":
                continue
            sim = _sim(m.group(2), ref) if ref else 0.0
            if (num_ok and (sim >= 0.6 or not ref or ln["bold"] >= 0.5)) or (sim >= 0.85 and ln["bold"] >= 0.5):
                found = i
                break
        if found is None:
            continue
        starts[k] = found
        pos = found + 1
    out: dict[tuple[int, int], dict] = {}
    idx = sorted(starts.items(), key=lambda kv: kv[1])
    for j, (k, s0) in enumerate(idx):
        s_next = idx[j + 1][1] if j + 1 < len(idx) else None
        sut, rest_of_line, i = _sutra_text(lines, s0)
        # a sūtra is one sentence: complete it from the following large-type text if the bold
        # run stopped early, and hand anything after its first full stop to the comment
        stext = _join(sut, vocab)
        while not re.search(r"[.?][\]\)\"']*\d{0,2}$", stext.strip()):
            while i < len(lines) and lines[i]["cls"] in ("H", "S"):
                i += 1
            if rest_of_line:
                piece, rest_of_line = rest_of_line, ""
            elif i < len(lines) and lines[i]["cls"] == "L" and (s_next is None or i < s_next):
                piece = lines[i]["text"]
                i += 1
            else:
                break
            m_end = re.search(r"[.?][\]\)\"']*\d{0,2}(?=\s|$)", piece)
            if m_end:
                stext = _join([stext, piece[:m_end.end()]], vocab)
                rest_of_line = piece[m_end.end():].strip()
                C._count("woods_sutras_completed_to_full_stop")
                break
            stext = _join([stext, piece], vocab)
        m_end = re.search(r"[.?][\]\)\"']*\d{0,2}(?=\s+\S)", stext)
        if m_end:
            rest_of_line = (stext[m_end.end():].strip() + " " + rest_of_line).strip()
            stext = stext[:m_end.end()]
            C._count("woods_sutra_tails_moved_to_comment")
        sut = [stext]
        # comment after the sūtra: large type up to the first medium-type line (or next sūtra)
        runs: list[list[str]] = []
        run: list[str] = [rest_of_line] if rest_of_line else []
        pages = {lines[s0]["page"]}
        end = s_next if s_next is not None else len(lines)
        last_book_page = BOOK_START_PAGES.get(k[0] + 1, 10 ** 6)
        while i < end:
            ln = lines[i]
            if ln["page"] >= last_book_page:
                break
            if ln["cls"] == "M":
                break
            if ln["cls"] == "L":
                run.append(ln["text"])
                pages.add(ln["page"])
            i += 1
        if run:
            runs.append(run)
        # Vyāsa's introduction to the NEXT sūtra: large type after the last medium-type line
        intro: list[str] = []
        if s_next is not None:
            last_m = None
            for q in range(i, s_next):
                if lines[q]["cls"] == "M":
                    last_m = q
            if last_m is not None:
                intro = [lines[q]["text"] for q in range(last_m + 1, s_next) if lines[q]["cls"] == "L"]
        out[k] = {"sutra": _clean(_join(sut, vocab)), "bhasya_runs": runs, "pages": sorted(pages),
                  "intro_next": intro}
    res: dict[tuple[int, int], dict] = {}
    keys = [k for k in order if k in out]
    for j, k in enumerate(keys):
        prev = keys[j - 1] if j > 0 else None
        blocks = []
        if prev is not None and out[prev]["intro_next"] and prev[0] == k[0]:
            blocks.append(_clean(_join(out[prev]["intro_next"], vocab)))
        blocks += [_clean(_join(r, vocab)) for r in out[k]["bhasya_runs"]]
        res[k] = {"sutra": out[k]["sutra"], "bhasya": [b for b in blocks if b], "pages": out[k]["pages"]}
    # Book I: the invocation printed before sūtra 1.1 (large type after the heading)
    if (1, 1) in starts:
        inv = [ln["text"] for ln in lines[:starts[(1, 1)]]
               if ln["page"] == BOOK_START_PAGES[1] and ln["cls"] == "L"]
        if inv:
            res[(1, 1)]["bhasya"].insert(0, _clean(_join(inv, vocab)))
    return res


# ----------------------------------------------------------------------------- segments
def build() -> tuple[list[dict], dict]:
    sa, title = sanskrit()
    en = woods()
    if len(sa) != 195 or len(en) != 195:
        raise ValueError(f"Yoga Sūtra: {len(sa)} Sanskrit / {len(en)} Woods sūtras")
    segs = []
    stats = {"sutras": 0, "bhasya_sa_blocks": 0, "bhasya_en_blocks": 0, "bhasya_sa_chars": 0,
             "bhasya_en_chars": 0}
    for p in (1, 2, 3, 4):
        for n in range(1, COUNTS[p] + 1):
            k = (p, n)
            s, e = sa[k], en[k]
            seg = {
                "id": f"yogasutra.{p}.{n:02d}",
                "work": "yoga-sutra",
                "label": f"Yoga Sūtra {p}.{n}",
                "label_zh": f"《瑜伽經》第 {p} 品（{PADA_ZH[p]}）第 {n} 經",
                "tradition": "hinduism",
                "system": "hinduism",
                "locators": {"conventional": f"YS {p}.{n}",
                             "woods_hos17": f"{['', 'i', 'ii', 'iii', 'iv'][p]}. {n}",
                             "woods_scan_leaves": ", ".join(str(x) for x in e["pages"])},
                "group": f"yogasutra.{p}",
                "context": ["Pātañjalayogaśāstra (Yoga Sūtra with Vyāsa's Bhāṣya)", PADA[p]],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-yogasutra-bhasya"},
                              "en": {"role": "translation", "lang": "en", "source_id": "ia-woods-yogasystem-1914"}},
                "lines": [{"ref": f"{p}.{n}", "o": s["sutra"], "en": e["sutra"]}],
            }
            comm = []
            if s["bhasya"]:
                comm.append({"interpreter_ref": "vyasa", "source_id": "gretil-yogasutra-bhasya", "lang": "sa",
                             "blocks": s["bhasya"], "layer": "tradition_commentary"})
            if e["bhasya"]:
                comm.append({"interpreter_ref": "vyasa", "source_id": "ia-woods-yogasystem-1914", "lang": "en",
                             "blocks": e["bhasya"], "layer": "tradition_commentary",
                             "note": "Vyāsa's comment in J. H. Woods's translation (1914); text from the archive.org "
                                     "OCR of the printed book, not proofread (diacritics in italic Sanskrit words "
                                     "are often garbled)."})
            if comm:
                seg["commentaries"] = comm
            if not s["bhasya"] and not e["bhasya"]:
                seg["notes"] = ["Vyāsa gives no comment on this sūtra (as in both the Sanskrit e-text and Woods)."]
            segs.append(seg)
            stats["sutras"] += 1
            stats["bhasya_sa_blocks"] += len(s["bhasya"])
            stats["bhasya_en_blocks"] += len(e["bhasya"])
            stats["bhasya_sa_chars"] += sum(len(b) for b in s["bhasya"])
            stats["bhasya_en_chars"] += sum(len(b) for b in e["bhasya"])
    return segs, stats
