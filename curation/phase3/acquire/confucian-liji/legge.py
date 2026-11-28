"""Parse James Legge's "The Lî Kî" (SBE 27-28) as scanned by sacred-texts.com (archive mirror)
into numbered paragraphs.

Cleaning (all recorded in the work notes):
  * footnote blocks (<FONT SIZE=2>…</FONT>) are dropped, and footnote markers such as "[1]" removed;
  * paragraphs split by a page break (and by the footnotes printed at the foot of the page) are
    joined again; all <P>, <BR> and <DIR> boundaries inside one numbered paragraph become a single
    space (whitespace normalisation); HTML entities are decoded;
  * Legge's paragraph numbers are kept as data (`num`, `chap`) and removed from the text.

Legge numbers paragraphs within each Section / Part ("SECTION I. PART II."); in Book I a <P>
starts with a chapter number and a paragraph number ("4. 6. If a man be sitting …"), with further
paragraphs of the same chapter numbered inline.  Numbers are recognised strictly in sequence
(the next paragraph must carry the next number), which keeps stray numbers in the text (years,
OCR noise) from splitting paragraphs.  Anomalies are reported in `issues`.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field

_FOOT = re.compile(r"<FONT SIZE=2>.*?(?:</FONT>|\Z)", re.S | re.I)
_TOKEN = re.compile(r"<H([1-6])[^>]*>(.*?)</H\1>|<P([^>]*)>(.*?)</P>", re.S | re.I)
_TAG = re.compile(r"<[^>]+>")
_NOTE_MARK = re.compile(r"\[(?:\d{1,2}|\*)\]")
_WS = re.compile(r"\s+")
_ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "L": 1}


@dataclass
class LPara:
    book: str
    section: str | None
    part: str | None
    num: int
    chap: int | None
    text: str
    order: int = 0
    pieces: list[str] = field(default_factory=list)

    @property
    def key(self) -> str:
        s = f"{self.book}"
        if self.section:
            s += f".S{self.section}"
        if self.part:
            s += f".P{self.part}"
        return f"{s}.{self.num}"

    @property
    def ref(self) -> str:
        """Human-readable Legge reference, e.g. 'Book I, Section I, Part III, ¶ 12'."""
        s = f"Book {self.book}"
        if self.section:
            s += f", Section {self.section}"
        if self.part:
            s += f", Part {self.part}"
        return s + f", ¶ {self.num}"


def _clean(fragment: str) -> str:
    t = re.sub(r"<BR\s*/?>", " ", fragment, flags=re.I)
    t = _TAG.sub(" ", t)
    t = html.unescape(t)
    t = _NOTE_MARK.sub("", t)
    t = t.replace(" ", " ")
    return _WS.sub(" ", t).strip()


def _num(tok: str) -> int:
    return int(tok.replace("I", "1").replace("l", "1"))


def _roman(label: str) -> str | None:
    m = re.match(r"^([IVXL]+|\d+)\b", label.strip())
    if not m:
        return None
    v = m.group(1)
    if v.isdigit():
        return {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}.get(int(v), v)
    return "I" if v == "L" else v


# Explicit corrections for scan / markup defects on the sacred-texts pages (book -> dict).
#   drop:   <P> blocks (by text prefix) that are footnotes printed without their <FONT SIZE=2> wrapper
#   strip:  a spurious prefix to remove from a <P> of main text (text prefix -> prefix to strip)
#   number: <P> blocks (by text prefix) whose leading paragraph number was mis-scanned; the
#           correct number is the only one that fits the sequence (previous and next paragraphs)
#   replace: an inline mis-scanned paragraph number (exact substring -> corrected substring)
FIXES: dict[str, dict] = {
    # footnote references printed without brackets in the scan ("teacher[4]" -> "teacher 4")
    "I": {"replace": {"following his teacher 4, he should": "following his teacher, he should"}},
    "II": {"replace": {"2S. Bowing to the (condoling) visitor": "23. Bowing to the (condoling) visitor"},
           "number": {"20. When Dze-hsi\u00e2 was introduced": ("20", "30")}},
    "III": {"drop": ["[1. The Khien-lung editors think", "2. Outside the royal domain, the feudal states",
                     "See the Shih, Part I, xv, Ode 6"],
            "replace": {"in the different states) 3, that he might": "in the different states), that he might"}},
    "IV": {"drop": ["[1. Kio corresponds to"]},
    "XIX": {"number": {"2. At the mourning rites of a Great officer, they were about": ("2", "12")}},
    "XXI": {"strip": {"[1. When one has mastered (the principle of) ceremonies": "[1. "}},
    "XXIV": {"number": {"113. The duke said, 'I venture to ask what is meant by \"respecting": ("113", "13")}},
    "XLIV": {"drop": ["[1. See introductory notice, vol. xxvii, pages 57, 58.]"]},
}
# Centred lines after which the page carries no more translation (Legge's own appendix).
STOP_AT = ("APPENDIX TO BOOK",)
PSEP = "\u2029"     # marks a <P> boundary inside a section's text stream


def _num_re(n: int) -> str:
    """Regex for the number n with OCR noise between digits ("2 7", "2.4" for 24)."""
    ocr = {"1": "[1Il]", "0": "[0oO]"}
    return r"[\s.]?".join(ocr.get(d, d) for d in str(n))


def _find(stream: str, pos: int, n: int, double: bool, pstart_only: bool):
    """Next occurrence of paragraph number n at or after pos.  Accepted forms (OCR variants
    seen on these pages): "12. ", "12, ", "12- ", "12: ", "12., ", ",12. ", ".12. ", and
    "12 " before a capital letter.  Book I may carry a chapter number first ("5. 27. ")."""
    chap = r"(?:Ch\.\s*)?(?:([0-9]{1,2})\s?\.\s+)?" if double else ""
    before = r"(?:(?<=\u2029)|^)" if pstart_only else r"(?:(?<=[\s\u2029.,:;])|^)"
    # "12. " may be followed by anything a paragraph can begin with (Book I has inline
    # paragraphs opening in lower case: "14. nor are …"); the OCR variants ("12, " "12- " "12: "
    # "12 ") only before a capital letter, quotation mark or bracket, so that numerals inside
    # lists ("…of the upper class, 8, of one of the lower…") are not taken for paragraphs.
    pat = (before + chap + _num_re(n)
           + r"(?:\s?\.(?:\s?[.,])?\s*(?=[A-Za-z(\'\"\u2018\u201c])"
           + r"|(?:\s?[,:;\-]){1,2}\s*(?=[A-Z(\'\"\u2018\u201c])|\s+(?=[A-Z]))")
    return re.compile(pat).search(stream, pos)


def _split_section(ptexts: list[str], book: str, section, part, issues: list[str]) -> list[LPara]:
    stream = PSEP.join(ptexts)
    double = book == "I"
    out: list[LPara] = []
    pos, expect, chap = 0, 1, None
    cuts: list[tuple[int, int, int, int | None]] = []     # (start, end-of-number, num, chap)
    while True:
        m = _find(stream, pos, expect, double, False)
        alt = None
        for k in (1, 2):
            alt = _find(stream, pos, expect + k, double, True)
            if alt:
                alt = (alt, expect + k)
                break
        if m and (alt is None or m.start() < alt[0].start()):
            num = expect
        elif alt:
            m, num = alt
            issues.append(f"{section}/{part}: no number {expect} found; next is {num} (paragraph(s) "
                          f"{expect}..{num - 1} merged into the previous one or skipped in the print)")
        else:
            break
        if double and m.group(1):
            chap = int(m.group(1))
        cuts.append((m.start(), m.end(), num, chap))
        pos, expect = m.end(), num + 1
    lead = stream[:cuts[0][0]] if cuts else stream
    if lead.replace(PSEP, " ").strip():
        issues.append(f"{section}/{part}: un-numbered opening text taken as ¶1: {lead.strip()[:40]!r}")
        cuts.insert(0, (0, 0, 1, None))
        if len(cuts) > 1 and cuts[1][2] == 1:
            issues.append(f"{section}/{part}: two paragraphs numbered 1")
    for i, (st, en, num, ch) in enumerate(cuts):
        stop = cuts[i + 1][0] if i + 1 < len(cuts) else len(stream)
        text = _WS.sub(" ", stream[en:stop].replace(PSEP, " ")).strip()
        out.append(LPara(book, section, part, num, ch, text))
    return out


def parse_book(html_text: str, book: str) -> tuple[list[LPara], list[str]]:
    """Paragraphs of one Legge book page, in order, plus a list of parsing issues."""
    body = html_text
    m_end = re.search(r"<HR>\s*(?:<CENTER><A HREF=|<nav)", body, flags=re.I)
    if m_end:
        body = body[:m_end.start()]
    body = _FOOT.sub(" ", body)
    fx = FIXES.get(book, {})
    issues: list[str] = []
    sections: list[tuple[str | None, str | None, list[str]]] = []
    section = part = None
    started = False
    for m in _TOKEN.finditer(body):
        if m.group(1):
            label = _clean(m.group(2))
            up = label.upper()
            if up.startswith("BOOK"):
                started = True
                sections.append((None, None, []))
                continue
            if up.startswith("SECTION") or up.startswith("PART") or up.startswith("SUPPLEMENTARY"):
                ms = re.search(r"SECTION\s+([IVXL]+|\d+)", up)
                mp = re.search(r"PART\s+([IVXL]+|\d+)", up)
                if up.startswith("SUPPLEMENTARY"):
                    section, part = "Suppl", None
                else:
                    if ms:
                        section = _roman(ms.group(1))
                        part = None
                    if mp:
                        part = _roman(mp.group(1))
                sections.append((section, part, []))
            continue
        if not started:
            continue
        text = _clean(m.group(4))
        if not text:
            continue
        if re.search(r"align\s*=\s*\"?center", m.group(3) or "", re.I):
            if text.upper().startswith(STOP_AT):
                issues.append(f"stopped at editorial appendix: {text!r}")
                break
            issues.append(f"skipped centred line: {text[:50]!r}")
            continue
        if any(text.startswith(d) for d in fx.get("drop", [])):
            issues.append(f"dropped leaked footnote: {text[:50]!r}")
            continue
        for pre, cut in fx.get("strip", {}).items():
            if text.startswith(pre):
                text = text[len(cut):]
                issues.append(f"stripped spurious {cut!r} before: {text[:40]!r}")
        for bad, good in fx.get("replace", {}).items():
            if bad in text:
                text = text.replace(bad, good)
                issues.append(f"mis-scanned inline number corrected: {bad[:12]!r} -> {good[:12]!r}")
        for pre, (bad, good) in fx.get("number", {}).items():
            if text.startswith(pre):
                text = good + text[len(bad):]
                issues.append(f"mis-scanned paragraph number {bad} read as {good}: {text[:40]!r}")
        if text.startswith("["):
            if re.search(r"\][.'\"]*$", text):
                issues.append(f"dropped bracketed note: {text[:50]!r}")
                continue
            issues.append(f"WARNING bracket-initial text kept: {text[:60]!r}")
        sections[-1][2].append(text)
    paras: list[LPara] = []
    for sec, prt, ptexts in sections:
        if ptexts:
            paras += _split_section(ptexts, book, sec, prt, issues)
    for i, p in enumerate(paras, 1):
        p.order = i
    return paras, issues
