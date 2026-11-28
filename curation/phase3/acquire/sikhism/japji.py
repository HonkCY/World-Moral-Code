"""Japji Sahib: Gurmukhi from the Shabad OS database (SGPC Shabadarth text), English from
M. A. Macauliffe, The Sikh Religion vol. 1 (Oxford 1909), pp. 195-217, as transcribed on English
Wikisource (Page: namespace of 'The Sikh Religion, its gurus, sacred writings and authors Vol 1.djvu',
pages 291-313).  Macauliffe's footnotes become segment commentaries (layer 'translation')."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

import gurbani

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "sikhism"
WS_FILE = "enwikisource__macauliffe_vol1_pages_289-315.json"
WS_INDEX = "The Sikh Religion, its gurus, sacred writings and authors Vol 1.djvu"
WS_PAGES = range(291, 314)          # djvu pages; book page = djvu page - 96
BOOK_OFFSET = 96

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV",
         "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII",
         "XXVIII", "XXIX", "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII"]


def ws_pages() -> dict[int, dict]:
    d = json.loads((CACHE / WS_FILE).read_text(encoding="utf-8"))
    out = {}
    for p in d["query"]["pages"]:
        n = int(p["title"].rsplit("/", 1)[1])
        r = p["revisions"][0]
        out[n] = {"title": p["title"], "revid": r["revid"], "timestamp": r["timestamp"],
                  "quality": p.get("proofread", {}).get("quality_text"),
                  "text": r["slots"]["main"]["content"]}
    return out


# ------------------------------------------------------------------ wikitext -> text
_T_KEEP = {"sc", "larger", "larger block", "smaller", "small", "nowrap"}
_T_DROP = {"nop", "dhr", "rule", "smallrefs", "page break"}
C_OPEN, C_CLOSE = "⁣C⁣", "⁣/C⁣"     # invisible separators mark centred blocks


def _expand_templates(s: str) -> str:
    pat = re.compile(r"\{\{([^{}]*)\}\}")
    while True:
        m = pat.search(s)
        if not m:
            return s
        parts = m.group(1).split("|")
        name = parts[0].strip()
        arg = "|".join(parts[1:])
        if name in ("center", "c"):
            rep = "\n" + C_OPEN + arg + C_CLOSE + "\n"
        elif name in _T_KEEP:
            rep = arg
        elif name in _T_DROP:
            rep = ""
        else:
            raise ValueError(f"unhandled template {name!r}")
        s = s[:m.start()] + rep + s[m.end():]


def _inline(s: str) -> str:
    """Italic/bold quotes, <br>, indentation colons, entities.  Macauliffe's italics mark words
    he supplied; plain text cannot show them, so the markup is dropped (noted in the work)."""
    s = re.sub(r"'{2,5}", "", s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?m)^:+", "", s)
    return html.unescape(s)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def page_stream() -> tuple[str, list[dict], list[tuple[int, int]]]:
    """Main text of pages 291-313 with footnote tokens ⟦k⟧, the footnotes, and (offset, page)."""
    pages = ws_pages()
    text = ""
    notes: list[dict] = []
    offsets: list[tuple[int, int]] = []
    for n in WS_PAGES:
        raw = re.sub(r"(?s)<noinclude>.*?</noinclude>", "", pages[n]["text"])
        if "<ref" in raw:
            def ref(m: re.Match) -> str:
                notes.append({"page": n, "raw": m.group(1)})
                return f" ⟦{len(notes)}⟧"
            raw = re.sub(r"(?s)<ref[^>]*>(.*?)</ref>", ref, raw)
        else:
            # pages 296-297: raw transcription, footnotes as numbered paragraphs at the foot of the
            # page and reference numbers as separate tokens in the text
            m = re.search(r"(?ms)^1 [A-Z].*\Z", raw)
            body, foot = (raw[:m.start()], raw[m.start():]) if m else (raw, "")
            local = {}
            for fm in re.finditer(r"(?ms)^(\d) (.*?)(?=^\d [A-Z]|\Z)", foot):
                notes.append({"page": n, "raw": fm.group(2)})
                local[fm.group(1)] = len(notes)
            def num(m: re.Match) -> str:
                k = m.group(2)
                if k not in local:
                    return m.group(0)
                tok = f" ⟦{local.pop(k)}⟧"
                return m.group(1) + tok
            body = re.sub(r"([A-Za-z.,;:])\s+(\d)(?=\s*$|\s+[a-z])", num, body, flags=re.M)
            if local:
                raise ValueError(f"page {n}: footnote markers not found for {sorted(local)}")
            raw = body
        offsets.append((len(text), n))
        text += "\n" + _inline(_expand_templates(raw))
    for nt in notes:
        nt["text"] = norm(_inline(_expand_templates(nt["raw"])).replace(C_OPEN, "").replace(C_CLOSE, ""))
    return text, notes, offsets


def english_units() -> dict[str, dict]:
    """{unit key: {'text': str, 'notes': [footnote texts], 'pages': [book pages]}} for the units
    'mul', 'salok0', '01'..'38', 'salok38'; plus the title note."""
    text, notes, offsets = page_stream()
    # a pauri numeral transcribed as a bare line (p. 214: 'XXXIII') is a heading like the centred ones
    text = re.sub(r"(?m)^[ \t]*(" + "|".join(sorted(ROMAN, key=len, reverse=True)) + r")[ \t]*$",
                  lambda m: C_OPEN + m.group(1) + C_CLOSE, text)
    # centred blocks: headings are Roman numerals, 'SLOK' and the title block
    pieces = re.split(f"({re.escape(C_OPEN)}.*?{re.escape(C_CLOSE)})", text, flags=re.S)
    units: list[tuple[str, list[str]]] = [("title", [])]
    title_seen = False
    pos = 0
    unit_pages: dict[str, set] = {"title": set()}

    def page_of(off: int) -> int:
        p = offsets[0][1]
        for o, n in offsets:
            if o <= off:
                p = n
        return p - BOOK_OFFSET

    for pc in pieces:
        start = pos
        pos += len(pc)
        if pc.startswith(C_OPEN):
            inner = pc[len(C_OPEN):-len(C_CLOSE)]
            label = norm(re.sub(r"⟦\d+⟧", "", inner))
            if not title_seen and "THE JAPJI" in label:
                title_seen = True
                units[-1][1].append(inner)          # title block (kept apart, not segment text)
                units.append(("mul", []))
                unit_pages["mul"] = set()
                continue
            if label in ROMAN or label == "SLOK":
                key = f"{ROMAN.index(label) + 1:02d}" if label in ROMAN else "salok38"
                units.append((key, []))
                unit_pages[key] = set()
                continue
            if label == "Repeat His Name":
                units.append(("salok0", [inner]))
                unit_pages["salok0"] = {page_of(start)}
                continue
            units[-1][1].append(inner)              # centred text line (e.g. 'Hail ! Hail to Him,')
        else:
            units[-1][1].append(pc)
        if pc.strip():
            unit_pages[units[-1][0]].add(page_of(start))
            unit_pages[units[-1][0]].add(page_of(pos - 1))
    out: dict[str, dict] = {}
    for key, parts in units:
        raw = " ".join(parts)
        ids = [int(x) for x in re.findall(r"⟦(\d+)⟧", raw)]
        body = norm(re.sub(r"\s*⟦\d+⟧", "", raw))
        pg = unit_pages.get(key, set())
        out[key] = {"text": body, "notes": [notes[i - 1]["text"] for i in ids],
                    "note_pages": [notes[i - 1]["page"] - BOOK_OFFSET for i in ids],
                    "pages": list(range(min(pg), max(pg) + 1)) if pg else []}
    return out


# ------------------------------------------------------------------ Gurmukhi
def gurmukhi_units() -> dict[str, list[dict]]:
    """{unit key: [line dicts]} from the Shabad OS lines of bani JAPJ."""
    lines = gurbani.bani_lines("JAPJ")
    out: dict[str, list[dict]] = {}
    i = 0
    # Mul Mantar
    out["mul"] = [lines[0]]
    assert lines[0]["text"].startswith("ੴ ਸਤਿ ਨਾਮੁ"), lines[0]
    i = 1
    assert lines[i]["text"] == "॥ ਜਪੁ ॥", lines[i]
    key, cur = "salok0", []
    expected = 1
    while i < len(lines):
        ln = lines[i]
        cur.append(ln)
        i += 1
        m = re.search(r"॥([੦-੯]+)॥$", ln["text"])
        if key == "salok38":
            continue
        if m:
            n = gurbani.gurmukhi_int(m.group(1))
            if key == "salok0":
                assert n == 1, ln
                out[key] = cur
                key, cur = "01", []
                continue
            assert n == expected, (key, n, expected, ln)
            out[key] = cur
            expected += 1
            if expected <= 38:
                key, cur = f"{expected:02d}", []
            else:
                key, cur = "salok38", []
    out["salok38"] = cur
    assert out["salok38"][0]["text"] == "ਸਲੋਕੁ ॥", out["salok38"][0]
    assert len([k for k in out if k.isdigit()]) == 38
    return out
