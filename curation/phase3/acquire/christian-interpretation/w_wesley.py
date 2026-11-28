"""John Wesley (and Charles Wesley), The Nature, Design, and General Rules of the United Societies
(dated May 1, 1743), as printed in The Works of the Rev. John Wesley, vol. V (American edition
from the latest London edition, ed. John Emory).  Text: five archive.org OCRs of this edition
(1831, 1832, 1856/1866, 1865, n.d.) combined by a qualified-majority vote (ocrvote)."""

from __future__ import annotations

import re

import ocrvote
from common import ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, read_bytes, sha256_file, ws

WITNESSES = [  # base first
    ("ia/worksofrevjohnwe05wesluoft_djvu.txt", "worksofrevjohnwe05wesluoft",
     "New York: Carlton & Phillips, 1866 printing of the 3rd American complete and standard edition (1856), vol. V, pp. 190–191"),
    ("ia/worksofreverendj05wesl_djvu.txt", "worksofreverendj05wesl", "New York: J. Emory and B. Waugh, 1831, vol. V"),
    ("ia/worksofreverendj0005wesl_djvu.txt", "worksofreverendj0005wesl", "New York: B. Waugh and T. Mason, 1832, vol. V"),
    ("ia/worksofrevjohnwe0005john_djvu.txt", "worksofrevjohnwe0005john", "1865 printing, vol. V"),
    ("ia/theworksofwesley05wesluoft_djvu.txt", "theworksofwesley05wesluoft", "New York: Carlton & Porter, n.d., vol. V"),
]
SOURCE_ID = "ia-wesley-works-v5-ocr-consensus"
START = r"1\.\s+I[nN]\s+the\s+latter\s+end\s+of\s+the\s+year\s+1739"
END = r"\n\s*M\S{1,2}\s+\S{1,2}\s*,\s*1\d{3}\.[^\n]*"
HEAD = re.compile(r"^\s*\d{0,4}\s*(?:THE\s+UNITED\s+SOCIETIES|RULES\s+OF\s+THE\s+BAND\s+SOCIETIES|GENERAL\s+RULES\s+OF)"
                  r"[\s.,\d]*$|^\s*\d{1,4}\s*$|^\s*\S{1,2}\s*$")


def _passage(path: str):
    t = read_bytes(path).decode("utf-8", "replace")
    m = re.search(START, t)
    if not m:
        raise SystemExit(f"Wesley: start not found in {path}")
    start = t.rfind("\n", 0, m.start()) + 1
    e = re.search(END, t[start:])
    if not e or e.end() > 15000:
        raise SystemExit(f"Wesley: end not found in {path}")
    block = t[start:start + e.end()]
    # title: the non-empty lines between the author line and the first paragraph
    pre = [ln.strip() for ln in t[max(0, start - 600):start].split("\n") if ln.strip()]
    k = max(i for i, ln in enumerate(pre) if re.search(r"NATURE,\s+DESIGN", ln, flags=re.I))
    title = ws(" ".join(pre[k:]))
    paras: list[str] = []
    for b in [b for b in re.split(r"\n\s*\n", block) if b.strip()]:
        lines = [ln for ln in b.split("\n") if ln.strip() and not HEAD.match(ln)]
        if not lines:
            continue
        txt = "\n".join(lines)
        if paras and (re.match(r"^\s*[a-z]", txt) or not re.search(r"[.:;,!?\"”’)]\s*$", paras[-1])):
            paras[-1] = paras[-1] + "\n" + txt
        else:
            paras.append(txt)
    paras = [ws(ocrvote.dehyphenate(p)) for p in paras]
    return title, paras


def _tidy(p: str) -> str:
    p = re.sub(r"(?<=[\w)\]'\"’”])\s+([,;:?!.])(?=\s|$)", r"\1", p)
    p = re.sub(r'(^|\s)(")\s+(?=\w)', r"\1\2", p)
    return p


def build():
    wit = [_passage(p) for p, _, _ in WITNESSES]
    # the title takes part in the vote; OCR spacing around punctuation is normalised first
    import refwords
    from w_chrysostom import _norm_quotes
    toks = [ocrvote.tokens([_norm_quotes(ocrvote.tidy_spacing(p)) for p in [w[0]] + w[1]]) for w in wit]
    voted, changes = ocrvote.vote(toks[0], toks[1:], min_agree=2, vocab=refwords.vocab(), forms=refwords.forms())
    paras = [_tidy(p) for p in ocrvote.untokens(voted)]
    title, paras = paras[0], paras[1:]
    # group into the seven numbered paragraphs (the signature belongs to the last)
    sections: list[list[str]] = []
    for p in paras:
        m = re.match(r"^(\d)\.\s", p)
        if m:
            if int(m.group(1)) != len(sections) + 1:
                raise SystemExit(f"Wesley: paragraph numbering out of order at {p[:40]!r}")
            sections.append([p])
        elif sections:
            sections[-1].append(p)
        else:
            raise SystemExit(f"Wesley: text before paragraph 1: {p[:40]!r}")
    if len(sections) != 7:
        raise SystemExit(f"Wesley: expected 7 numbered paragraphs, found {len(sections)}")
    names = {1: "Origin of the United Society", 2: "Definition of a society", 3: "Classes and leaders",
             4: "First: doing no harm", 5: "Secondly: doing good", 6: "Thirdly: attending upon the ordinances of God",
             7: "Conclusion and discipline"}
    names_zh = {1: "聯合會社的緣起", 2: "會社的定義", 3: "班與班長", 4: "第一：不行惡", 5: "第二：行善",
                6: "第三：守神的一切典章", 7: "結語與紀律"}
    segs = []
    for n, ps in enumerate(sections, 1):
        text = "\n".join(([title] if n == 1 else []) + ps)
        segs.append({
            "id": f"wesley-gr.{n:02d}", "work": "wesley-general-rules",
            "label": f"Wesley, General Rules of the United Societies §{n} ({names[n]})",
            "label_zh": f"衛斯理《聯合會社總規則》第 {n} 段（{names_zh[n]}）",
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": f"General Rules {n}", "paragraph": str(n)},
            "group": "wesley-general-rules",
            "context": ["The Nature, Design, and General Rules of the United Societies"],
            "texts": [{"role": "original", "lang": "en", "source_id": SOURCE_ID, "text": text}],
        })
    source = {
        "id": SOURCE_ID,
        "title": "John Wesley, The Nature, Design, and General Rules of the United Societies, in The Works of the "
                 "Rev. John Wesley, vol. V (American edition, ed. John Emory) — five archive.org OCR texts combined",
        "urls": [f"https://archive.org/details/{ident}" for _, ident, _ in WITNESSES],
        "retrieved_at": RETRIEVED_AT,
        "version": "archive.org *_djvu.txt OCR files as retrieved 2026-11-19",
        "sha256": {p.split("/")[-1]: sha256_file(p) for p, _, _ in WITNESSES},
        "edition": "The Works of the Rev. John Wesley, A.M. ... from the latest London edition, with the last "
                   "corrections of the author (ed. John Emory), vol. V; witnesses: " + "; ".join(d for _, _, d in WITNESSES),
        "translator": None, "language": "en",
        "license": "Public domain (19th-century printings; text first published 1743)",
        "license_url": "https://archive.org/details/worksofrevjohnwe05wesluoft",
        "redistributable": "yes",
        "attribution": "Internet Archive (scans from the University of Toronto and other libraries)",
        "notes": [
            "Base witness: worksofrevjohnwe05wesluoft. A base token span was replaced where at least 2 of the 4 other "
            "witnesses gave the identical reading for the identical span and that reading had more support than "
            "the base's own reading (plurality of the five witnesses); a tie was decided for the reading whose "
            "words are all attested word forms of those two texts when the base reading's are not.",
            f"Vote changes applied ({len(changes)}): " + "; ".join(f"{a!r}->{b!r}" for a, b in changes),
            "A base word that is not an English word (by the word lists of CCEL's NPNF vol. 10 and Gutenberg's Summa II-II texts) was replaced by "
            "the aligned word of another witness when that word is one.",
            "Cleaning: running heads and page numbers removed; paragraphs broken by page breaks re-joined; line-end "
            "hyphenation joined; spacing around punctuation and em dashes normalised and quotation marks normalised "
            "to straight quotes before voting.",
        ],
    }
    meta = {
        "id": "wesley-general-rules",
        "title_zh": "衛斯理《聯合會社的性質、宗旨與總規則》",
        "title_orig": "The Nature, Design, and General Rules of the United Societies",
        "title_en": "John Wesley, The General Rules of the United Societies",
        "collection": "wesley",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "other",
        "commentary_on": None,
        "interpreter": "john-wesley",
        "authority_zh": "約翰與查理・衛斯理為循道會（衛理公會）聯合會社訂立的成員生活規則；至今仍收於聯合衛理公會等教會的《教規》（Book of Discipline），具教會法規效力。",
        "date_zh": "署期 1743 年 5 月 1 日；此處文本為衛斯理《著作集》第五卷美國版（Emory 編，據倫敦最後版）。",
        "languages": ["en"],
        "sources": [SOURCE_ID],
        "unitization_zh": "依原文的七個編號段落各為一個單位；第 1 段前附標題，第 7 段含署名與日期。",
        "coverage": {"complete": True, "scope_zh": "全文（七段與署名）", "excluded_zh": None},
        "translation_note_zh": "原文即英文；中文由整理者依原文轉述。此為衛斯理《著作集》所收的通行文本，非 1743 年初版印本；美國衛理公會後來在《教規》中加入的條文（如禁止買賣人口）不在此文本中。",
        "notes": [
            "Text reconstructed from five OCRs of the same edition by a qualified-majority vote (see source notes); "
            "remaining OCR errors are possible but the witnesses agree closely.",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return [source], [(meta, segs)], changes
