"""Units of Jacobi's Jaina Sūtras (SBE 22, 45) as published by sacred-texts.com.

`units(work)` returns, for one of the works acaranga / kalpa-samacari / uttaradhyayana /
sutrakritanga, the list of citable units in canonical order.  A unit is a dict

    key        segment id stem, e.g. "acaranga.1.1.1"
    ref_prefix prefix of the line refs, e.g. "1.1.1"  (line ref = prefix + "." + Jacobi's number)
    lines      [{"ref", "text", "fns", "pages", "note"}]  in text order
    head_fns   footnotes cited in the headings of the unit
    label, label_zh, context, locator, page file

Jacobi's numbers "(n)" are removed from the text and become the last part of the line ref; text
after the last number of a unit becomes a line with ref "<prefix>.end".
"""

from __future__ import annotations

import re
from pathlib import Path

import markers
import sbe
import titles

ROOT = Path(__file__).resolve().parents[4]
ST = ROOT / ".cache" / "sources" / "jainism" / "sacred-texts" / "jai"

ORD = {w: i for i, w in enumerate(
    "FIRST SECOND THIRD FOURTH FIFTH SIXTH SEVENTH EIGHTH NINTH TENTH ELEVENTH TWELFTH THIRTEENTH "
    "FOURTEENTH FIFTEENTH SIXTEENTH SEVENTEENTH EIGHTEENTH NINETEENTH TWENTIETH".split(), 1)}
for tens, base in (("TWENTY", 20), ("THIRTY", 30)):
    for w, i in list(ORD.items())[:9]:
        ORD[f"{tens}-{w}"] = base + i
ORD["THIRTIETH"] = 30


def ordinal(head: str, word: str) -> int | None:
    m = re.match(r"([A-Z-]+) " + word, head.strip())
    return ORD.get(m.group(1)) if m else None


def page_file(vol: str, n: int) -> Path:
    return ST / f"sbe{vol}" / f"sbe{vol}{n:02d}.htm"


FOOTNOTES: dict[str, dict[str, tuple[str, str]]] = {"22": {}, "45": {}}


def load(vol: str, n: int) -> tuple[list[tuple], dict]:
    items, fns, stats = sbe.parse_page(page_file(vol, n))
    FOOTNOTES[vol].update(fns)
    return items, stats


def iter_pages(vol: str, numbers) -> list[tuple[int, list[tuple], str | None]]:
    """(page number of the file, items, printed page in force at the top of the file)."""
    out = []
    last = None
    for n in numbers:
        items, _ = load(vol, n)
        start = None if (items and items[0][0] == "page") else last
        pgs = [it[1] for it in items if it[0] == "page"]
        if pgs:
            last = pgs[-1]
        out.append((n, items, start))
    return out


def stream(items: list[tuple], start_page: str | None) -> tuple[str, list[str], list[str]]:
    """(text stream with placeholders, headings, heading footnote ids)."""
    parts: list[str] = []
    heads: list[str] = []
    head_fns: list[str] = []
    if start_page:
        parts.append(f"{sbe.PG}{start_page}{sbe.PG}")
    for it in items:
        if it[0] == "page":
            parts.append(f"{sbe.PG}{it[1]}{sbe.PG}")
        elif it[0] == "h":
            heads.append(sbe.strip(it[2]))
            head_fns += sbe.fn_refs(it[2])
        else:
            parts.append(it[1])
    return " ".join(parts), heads, head_fns


def make_lines(text: str, allow_restart: bool = False) -> tuple[list[dict], list[str], list[str]]:
    """Cut a stream into numbered lines; returns (lines, notes, skipped candidates)."""
    res = markers.find(text, allow_restart=allow_restart)
    out: list[dict] = []
    page = None
    m = sbe.PG_RE.match(text)
    if m:
        page = m.group(1)
    raw_lines = [(ln.ref, ln.text, ln.note) for ln in res.lines]
    if sbe.strip(res.tail):
        raw_lines.append(("end", res.tail, None))
    for ref, raw, note in raw_lines:
        pgs = sbe.pages_in(raw)
        lead = re.match(r"\s*" + sbe.PG + r"([0-9A-Za-z]+)" + sbe.PG, raw)
        first = lead.group(1) if lead else page
        last = pgs[-1] if pgs else first
        page = last
        clean = sbe.strip(raw)
        if not clean:
            continue
        out.append({"ref": ref, "text": clean, "fns": sbe.fn_refs(raw), "pages": (first, last), "note": note})
    return out, res.notes, res.skipped


def _pagespan(lines: list[dict]) -> str:
    a, b = lines[0]["pages"][0], lines[-1]["pages"][1]
    return f"p. {a}" if a == b else f"pp. {a}–{b}"


# ----------------------------------------------------------------------------- Ācārāṅga
def acaranga_units() -> list[dict]:
    out = []
    book, lecture = None, None
    for n, items, start in iter_pages("22", range(3, 81)):
        heads = [sbe.strip(it[2]) for it in items if it[0] == "h"]
        for h in heads:
            if h.startswith("SECOND BOOK"):
                book = 2
            elif h.startswith("FIRST BOOK"):
                book = 1
            v = ordinal(h, "LECTURE")
            if v:
                lecture = v
        lesson = next((ordinal(h, "LESSON") for h in heads if ordinal(h, "LESSON")), None)
        text, _, head_fns = stream(items, start)
        pfile = page_file("22", n).name
        if book == 2 and lecture == 15:
            out += acaranga_ii15(text, head_fns, pfile)
            continue
        lines, notes, skipped = make_lines(text, allow_restart=(n == 17))
        key_parts = [str(book), str(lecture)] + ([str(lesson)] if lesson else [])
        prefix = ".".join(key_parts)
        unit = {"key": "acaranga." + ".".join([str(book), f"{lecture:02d}"] + ([f"{lesson:02d}"] if lesson else [])),
                "ref_prefix": prefix, "lines": lines, "head_fns": head_fns, "notes": notes,
                "skipped": skipped, "file": pfile, "book": book, "lecture": lecture, "lesson": lesson}
        unit.update(titles.acaranga_labels(book, lecture, lesson))
        out.append(unit)
    return out


def acaranga_ii15(text: str, head_fns: list[str], pfile: str) -> list[dict]:
    """Book II Lecture 15 'The Clauses': narrative §§ 1-29, then the five great vows, each with
    its statement, five clauses (1)-(5) and closing words; then the closing paragraph."""
    vow_starts = [m.start() for m in re.finditer(r"\b(i|ii|iii|iv|v)\. The (first|second|third|fourth|fifth) great vow", text)]
    assert len(vow_starts) == 5, vow_starts
    coda_at = text.find("He who is well provided with these great vows")
    assert coda_at > vow_starts[-1]
    pieces = [("narr", text[:vow_starts[0]])]
    bounds = vow_starts + [coda_at]
    for i in range(5):
        pieces.append((f"vow{i + 1}", text[bounds[i]:bounds[i + 1]]))
    pieces.append(("coda", text[coda_at:]))
    units = []
    # the page placeholder in force at the start of each piece
    def page_before(pos: int) -> str | None:
        found = None
        for m in sbe.PG_RE.finditer(text[:pos]):
            found = m.group(1)
        return found

    offset = 0
    for name, piece in pieces:
        pb = page_before(offset)
        offset += len(piece)
        if pb and not sbe.PG_RE.match(piece.lstrip()):
            piece = f"{sbe.PG}{pb}{sbe.PG} " + piece
        if name == "narr":
            lines, notes, skipped = make_lines(piece)
            u = {"key": "acaranga.2.15", "ref_prefix": "2.15", "lines": lines, "head_fns": head_fns,
                 "notes": notes, "skipped": skipped, "file": pfile, "book": 2, "lecture": 15, "lesson": None}
            u.update(titles.acaranga_labels(2, 15, None))
            units.append(u)
        elif name.startswith("vow"):
            k = int(name[3:])
            roman = ["i", "ii", "iii", "iv", "v"][k - 1]
            cut = piece.find("There are five clauses.")
            assert cut > 0, name
            cut += len("There are five clauses.")
            stmt = piece[:cut]
            lines, notes, skipped = make_lines(piece[cut:])
            first_page = sbe.PG_RE.match(stmt.lstrip())
            pg = first_page.group(1) if first_page else None
            spgs = sbe.pages_in(stmt)
            stmt_line = {"ref": "statement", "text": sbe.strip(stmt), "fns": sbe.fn_refs(stmt),
                         "pages": (pg, spgs[-1] if spgs else pg), "note": None}
            u = {"key": f"acaranga.2.15.vow{k}", "ref_prefix": f"2.15.{roman}", "lines": [stmt_line] + lines,
                 "head_fns": [], "notes": notes, "skipped": skipped, "file": pfile, "book": 2, "lecture": 15,
                 "lesson": None, "vow": k}
            u.update(titles.acaranga_vow_labels(k))
            units.append(u)
        else:
            pgs = sbe.pages_in(piece)
            line = {"ref": "end", "text": sbe.strip(piece), "fns": sbe.fn_refs(piece),
                    "pages": (pgs[0] if pgs else None, pgs[-1] if pgs else None), "note": None}
            u = {"key": "acaranga.2.15.coda", "ref_prefix": "2.15", "lines": [line], "head_fns": [],
                 "notes": [], "skipped": [], "file": pfile, "book": 2, "lecture": 15, "lesson": None}
            u.update(titles.acaranga_coda_labels())
            units.append(u)
    return units


# ----------------------------------------------------------------------------- Kalpa Sūtra, Sāmācārī
def samacari_units() -> list[dict]:
    items, _ = load("22", 91)
    text, heads, head_fns = stream(items, None)
    lines, notes, skipped = make_lines(text)
    # Jacobi's rule numbers "1." .. "27." open a paragraph; a rule ends with the line whose
    # successor opens the next rule.
    rule_of_line: list[int] = []
    rule = 0
    for ln in lines:
        # the next rule number opens a paragraph, normally at the start of a line; once (rule 23)
        # it follows an unnumbered closing sentence of the previous rule inside the same line
        m = re.search(r"(?:^|(?<=[.?!'’]) )(\d{1,2})\. (?=[A-Z'‘])", ln["text"])
        if m and int(m.group(1)) == rule + 1:
            rule += 1
        rule_of_line.append(rule)
    # the closing lines (63), (64), end are not part of rule 27
    units: list[dict] = []
    groups: dict[int, list[dict]] = {}
    for ln, r in zip(lines, rule_of_line):
        groups.setdefault(r, []).append(ln)
    # split off the conclusion: lines after (62)
    last_rule = max(groups)
    tail = [ln for ln in groups[last_rule] if ln["ref"] in ("63", "64", "end")]
    groups[last_rule] = [ln for ln in groups[last_rule] if ln not in tail]
    for r in sorted(groups):
        ls = groups[r]
        extra = []
        m = re.search(r"(?:^|(?<=[.?!'’]) )(\d{1,2})\. (?=[A-Z'‘])", ls[0]["text"])
        if m and m.start() > 0:
            extra.append(f"§ {ls[0]['ref']} begins with the closing sentence of rule {r - 1} "
                         f"({ls[0]['text'][:m.start()].strip()!r}); rule {r} starts inside § {ls[0]['ref']}, "
                         f"so the whole § is kept with rule {r}.")
        u = {"key": f"kalpa-samacari.{r:02d}", "ref_prefix": "", "lines": ls,
             "head_fns": head_fns if r == 1 else [],
             "notes": [], "extra_notes": extra,
             "skipped": skipped if r == 1 else [], "file": "sbe2291.htm", "rule": r}
        u.update(titles.samacari_labels(r, ls))
        units.append(u)
    u = {"key": "kalpa-samacari.concl", "ref_prefix": "", "lines": tail, "head_fns": [], "notes": [],
         "skipped": [], "file": "sbe2291.htm", "rule": None}
    u.update(titles.samacari_labels(None, tail))
    units.append(u)
    return units


# ----------------------------------------------------------------------------- Uttarādhyayana
def uttaradhyayana_units() -> list[dict]:
    out = []
    for n, items, start in iter_pages("45", range(3, 39)):
        text, heads, head_fns = stream(items, start)
        lec = next(ordinal(h, "LECTURE") for h in heads if ordinal(h, "LECTURE"))
        assert lec == n - 2, (n, heads)
        lines, notes, skipped = make_lines(text)
        u = {"key": f"uttaradhyayana.{lec:02d}", "ref_prefix": str(lec), "lines": lines, "head_fns": head_fns,
             "notes": notes, "skipped": skipped, "file": page_file("45", n).name, "lecture": lec}
        u.update(titles.uttara_labels(lec))
        out.append(u)
    return out


# ----------------------------------------------------------------------------- Sūtrakṛtāṅga
def sutrakritanga_units() -> list[dict]:
    out = []
    book, lecture = None, None
    for n, items, start in iter_pages("45", range(39, 72)):
        text, heads, head_fns = stream(items, start)
        for h in heads:
            if h.startswith("FIRST BOOK"):
                book = 1
            elif h.startswith("SECOND BOOK"):
                book = 2
            v = ordinal(h, "LECTURE")
            if v:
                lecture = v
        chapter = next((ordinal(h, "CHAPTER") for h in heads if ordinal(h, "CHAPTER")), None)
        lines, notes, skipped = make_lines(text)
        key = f"sutrakritanga.{book}.{lecture:02d}" + (f".{chapter}" if chapter else "")
        prefix = f"{book}.{lecture}" + (f".{chapter}" if chapter else "")
        u = {"key": key, "ref_prefix": prefix, "lines": lines, "head_fns": head_fns, "notes": notes,
             "skipped": skipped, "file": page_file("45", n).name, "book": book, "lecture": lecture,
             "chapter": chapter}
        u.update(titles.sutrakritanga_labels(book, lecture, chapter))
        out.append(u)
    return out


UNITS = {"acaranga": acaranga_units, "kalpa-samacari": samacari_units,
         "uttaradhyayana": uttaradhyayana_units, "sutrakritanga": sutrakritanga_units}


def units(work: str) -> list[dict]:
    return UNITS[work]()
