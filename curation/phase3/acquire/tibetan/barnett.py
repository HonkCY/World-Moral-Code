"""L. D. Barnett, The Path of Light (London: John Murray, 1909; Wisdom of the East series) —
an abridged English rendering of the Bodhicaryāvatāra, chapters I–IX — as transcribed by the
Internet Sacred Text Archive (archive.sacred-texts.com/bud/tpol/tpol04.htm … tpol12.htm).

Parsing:
  * the text region of each chapter page lies between the page header ('… at sacred-texts.com')
    and the closing navigation (<div class="filenav">);
  * page-number paragraphs (<a name="page_37">p. 37</a>) are removed, but their numbers are kept
    as locators of the paragraphs that follow; a paragraph cut by a page break (the next part
    starts with a lower-case letter, or the first part does not end in sentence punctuation) is
    re-joined with one space;
  * chapter headings (<h3>) give the chapter number and title;
  * references to Barnett's notes, '(1)', '(2)' …, are removed (apparatus); HTML entities are
    decoded; whitespace is normalised.  OCR errors of the transcription are NOT corrected.
Sentences: a paragraph is cut after '.', '?' or '!' (optionally followed by a closing quote or
bracket) when followed by a space and an upper-case letter or an opening quote, and after
Barnett's omission mark '. . .' when it ends a sentence.  Each sentence keeps its exact text.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read, ws  # noqa: E402

BASE = "https://archive.sacred-texts.com/bud/tpol/"
CHAPTER_PAGES = {i: f"{BASE}tpol{i + 3:02d}.htm" for i in range(1, 10)}   # ch I = tpol04 … ch IX = tpol12
OTHER_PAGES = [BASE + "index.htm", BASE + "tpol00.htm", BASE + "tpol01.htm", BASE + "tpol02.htm",
               BASE + "tpol13.htm", BASE + "tpol14.htm", BASE + "errata.htm"]

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9}
NOTE_REF = re.compile(r"\s?\(((?=[0-9IlO]*[0-9])[0-9IlO]{1,3})\)")


def _region(page: str) -> str:
    i = page.find("at sacred-texts.com")
    i = page.find("</P>", i) if page.find("</P>", i) >= 0 else i
    j = page.find('<div class="filenav">', i)
    return page[i:j]


def paragraphs(ch: int) -> dict:
    """{'title': …, 'paras': [{'page': first page, 'pages': [..], 'text': …, 'note_refs': [...]}]}"""
    page = read(CHAPTER_PAGES[ch])
    seg = _region(page)
    title_parts = [ws(html.unescape(re.sub(r"<[^>]+>", "", h))) for h in
                   re.findall(r"<h3[^>]*>(.*?)</h3>", seg, flags=re.S | re.I)]
    items = []   # ('page', n) | ('p', text) | ('cont', text)
    for m in re.finditer(r"<p[^>]*>(.*?)</p>", seg, flags=re.S | re.I):
        inner = m.group(1)
        pm = re.search(r'<a name="page_(\d+)"', inner, flags=re.I)
        if pm and not ws(re.sub(r"<[^>]+>", "", inner)).replace(f"p. {pm.group(1)}", "").strip():
            items.append(("page", int(pm.group(1))))
            continue
        # the transcriber's '[paragraph continues]' flag (<span class="contnote">) marks a paragraph
        # that continues across a page break: drop the flag, join the paragraph to the previous one
        cont = bool(re.search(r'<span class="contnote">', inner, flags=re.I))
        inner = re.sub(r'<span class="contnote">.*?</span>', "", inner, flags=re.S | re.I)
        txt = ws(html.unescape(re.sub(r"<[^>]+>", "", inner)))
        if txt:
            items.append(("cont" if cont else "p", txt))
    paras = []
    page_no = None
    after_break = False
    for kind, val in items:
        if kind == "page":
            page_no = val
            after_break = True
            continue
        refs = NOTE_REF.findall(val)
        text = NOTE_REF.sub("", val)
        if paras and (kind == "cont" or (after_break and (
                re.match(r"^[a-z]", text) or not re.search(r"""[.?!:;'"”’)—]\s*$""", paras[-1]["text"])))):
            paras[-1]["text"] += " " + text
            paras[-1]["pages"].append(page_no)
            paras[-1]["note_refs"] += refs
        else:
            paras.append({"page": page_no, "pages": [page_no], "text": text, "note_refs": refs})
        after_break = False
    return {"title": " ".join(title_parts), "paras": paras}


_SENT_END = re.compile(r"""(?:(?<=[.?!])|(?<=[.?!]["'”’)\]]))\s+(?=["'“‘(]?[A-Z])""")


def sentences(text: str) -> list[str]:
    out = [s for s in _SENT_END.split(text) if s.strip()]
    return out


def all_sentences() -> list[dict]:
    """Every sentence of chapters I–IX: {ch, para, sent, page, text}."""
    rows = []
    for ch in range(1, 10):
        d = paragraphs(ch)
        for pi, p in enumerate(d["paras"], 1):
            for si, s in enumerate(sentences(p["text"]), 1):
                rows.append({"ch": ch, "para": pi, "sent": si, "page": p["page"], "text": s})
    return rows


if __name__ == "__main__":
    for ch in range(1, 10):
        d = paragraphs(ch)
        print(f"== {ch} {d['title']} paras={len(d['paras'])}")
        for pi, p in enumerate(d["paras"], 1):
            ss = sentences(p["text"])
            for si, s in enumerate(ss, 1):
                print(f"{ch}.{pi}.{si}\tp{p['page']}\t{s}")
