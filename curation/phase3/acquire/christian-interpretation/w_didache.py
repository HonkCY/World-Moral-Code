"""Didache: Greek (Kirsopp Lake 1912, First1KGreek, CC BY-SA 4.0) + English (ANF vol. 7, 1886,
CCEL ThML, public domain), aligned verse by verse, one segment per chapter."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from common import (ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, int_to_roman,
                    read_bytes, sha256_file, tidy_punct_space, ws)

TEI = "{http://www.tei-c.org/ns/1.0}"
GRC_FILE = "first1k/tlg1311.tlg001.1st1K-grc1.xml"
ANF_FILE = "ccel/anf07.xml"
SRC_GRC = "first1k-didache-lake1912"
SRC_EN = "ccel-anf07-didache"


def _flat_tei(el) -> str:
    out = []

    def rec(e):
        tag = e.tag.replace(TEI, "")
        if tag in ("note", "pb", "bibl"):
            out.append(" ")
        else:
            if e.text:
                out.append(e.text)
            for c in e:
                rec(c)
        if e.tail:
            out.append(e.tail)

    if el.text:
        out.append(el.text)
    for c in el:
        rec(c)
    return tidy_punct_space(ws("".join(out)))


def _greek():
    root = ET.fromstring(read_bytes(GRC_FILE))
    ed = [d for d in root.iter(TEI + "div") if d.get("type") == "edition"][0]
    head = _flat_tei(ed.find(TEI + "head"))
    chapters = {}
    for ch in ed.findall(TEI + "div"):
        chapters[int(ch.get("n"))] = [(int(s.get("n")), _flat_tei(s)) for s in ch.findall(TEI + "div")]
    return head, chapters


# ---------------------------------------------------------------- ThML (CCEL)
def _strip_thml(fragment: str) -> str:
    """Remove ThML footnotes and markup from an XML fragment string."""
    s = re.sub(r"<note\b.*?</note>", "\u0001", fragment, flags=re.S)
    s = re.sub(r"<pb\b[^>]*/>", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = (s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
         .replace("&quot;", '"').replace("&#39;", "'"))
    s = re.sub(r"\s*\u0001", "", s)
    return ws(s)


def _english():
    raw = read_bytes(ANF_FILE).decode("utf-8")
    start = raw.index('<div2 id="viii.iii"')
    end = raw.index("</div2>", start)
    block = raw[start:end]
    title_m = re.search(r'<h4 id="viii\.iii-p1\.2">(.*?)</h4>', block, flags=re.S)
    title = _strip_thml(title_m.group(1))
    chapters = {}
    titles = {}
    for m in re.finditer(r'<div3 id="viii\.iii\.([ivxl]+)"[^>]*title="([^"]*)">(.*?)</div3>', block, flags=re.S):
        num = _roman(m.group(1))
        body = m.group(3)
        h = re.search(r"<h4[^>]*>(.*?)</h4>", body, flags=re.S)
        titles[num] = _strip_thml(h.group(1)) if h else m.group(2)
        body = re.sub(r"<h4[^>]*>.*?</h4>", "", body, flags=re.S)
        paras = re.findall(r'<p class="BodyText"[^>]*>(.*?)</p>',
                           re.sub(r"<note\b.*?</note>", "\u0001", body, flags=re.S), flags=re.S)
        text = " ".join(_strip_thml(p.replace("\u0001", "<note></note>")) for p in paras)
        chapters[num] = text
    return title, titles, chapters


def _roman(s: str) -> int:
    from common import roman_to_int
    return roman_to_int(s)


VERSE = re.compile(r"(?:(?<=\s)|^)(\d{1,2})\.\s+(?=\S)")


def _split_verses(text: str, expected: int) -> list[tuple[int, str]] | None:
    """Split an ANF chapter at its inline verse numbers 1..k (consecutive, k <= expected)."""
    cuts = []
    want = 1
    for m in VERSE.finditer(text):
        if int(m.group(1)) == want:
            cuts.append((want, m.start(), m.end()))
            want += 1
    if not cuts or len(cuts) > expected:
        return None
    out = []
    for i, (n, s, e) in enumerate(cuts):
        stop = cuts[i + 1][1] if i + 1 < len(cuts) else len(text)
        out.append((n, text[e:stop].strip()))
    if text[:cuts[0][1]].strip():
        return None
    return out


def build():
    g_head, g = _greek()
    e_title, e_titles, e = _english()
    segs = []
    merged_refs: list[str] = []
    for ch in range(1, 17):
        gs = g[ch]
        es = _split_verses(e[ch], len(gs))
        if es is None:
            raise SystemExit(f"Didache: cannot align English verses of chapter {ch}")
        lines = []
        if ch == 1:
            lines.append({"ref": "title", "o": g_head, "en": e_title})
        for k, (en, et) in enumerate(es):
            gn, gt = gs[k]
            assert gn == en
            if k == len(es) - 1 and len(gs) > len(es):
                # the translation numbers fewer verses: its last verse covers the remaining sections
                rest = gs[k:]
                lines.append({"ref": f"{ch}.{gn}-{rest[-1][0]}", "o": " ".join(t for _, t in rest), "en": et})
                merged_refs.append(f"{ch}.{gn}-{rest[-1][0]}")
            else:
                lines.append({"ref": f"{ch}.{gn}", "o": gt, "en": et})
        segs.append({
            "id": f"didache.{ch:02d}",
            "work": "didache",
            "label": f"Didache {ch}",
            "label_zh": f"《十二使徒遺訓》第 {ch} 章",
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": f"Did. {ch}.1–{ch}.{len(gs)}", "chapter": str(ch)},
            "group": "didache.two-ways" if ch <= 6 else ("didache.liturgy" if ch <= 10 else
                                                         ("didache.church-order" if ch <= 15 else "didache.eschatology")),
            "context": ["Didache", e_titles[ch]],
            "line_meta": {"o": {"role": "original", "lang": "grc", "source_id": SRC_GRC},
                          "en": {"role": "translation", "lang": "en", "source_id": SRC_EN}},
            "lines": lines,
        })

    sources = [
        {
            "id": SRC_GRC,
            "title": "Didache XII Apostolorum, Greek text ed. Kirsopp Lake, The Apostolic Fathers vol. 1 "
                     "(Loeb, 1912) — First1KGreek TEI edition tlg1311.tlg001.1st1K-grc1",
            "urls": ["https://github.com/OpenGreekAndLatin/First1KGreek/blob/master/data/tlg1311/tlg001/tlg1311.tlg001.1st1K-grc1.xml",
                     "https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/master/data/tlg1311/tlg001/tlg1311.tlg001.1st1K-grc1.xml"],
            "retrieved_at": RETRIEVED_AT,
            "version": "First1KGreek master (raw file as retrieved 2026-11-19)",
            "sha256": {"tlg1311.tlg001.1st1K-grc1.xml": sha256_file(GRC_FILE)},
            "edition": "Kirsopp Lake, The Apostolic Fathers, vol. 1 (London: Heinemann; New York: Macmillan, 1912), pp. 308ff.",
            "translator": None, "language": "grc",
            "license": "CC BY-SA 4.0 (digital edition, Perseus/First1KGreek, Trustees of Tufts University); "
                       "the 1912 Greek text is public domain",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "redistributable": "yes",
            "attribution": "Open Greek and Latin / First1KGreek (Perseus Digital Library, University of Leipzig); "
                           "text corrected and encoded by Digital Divide Data",
            "notes": ["Licence stated in the TEI header <availability><licence>: 'Available under a Creative "
                      "Commons Attribution-ShareAlike 4.0 International License'."],
        },
        {
            "id": SRC_EN,
            "title": "The Teaching of the Twelve Apostles, in Ante-Nicene Fathers vol. 7 (ed. Roberts, "
                     "Donaldson, Coxe; American ed. 1886) — CCEL ThML edition anf07",
            "urls": ["https://ccel.org/ccel/schaff/anf07", "https://ccel.org/ccel/s/schaff/anf07.xml"],
            "retrieved_at": RETRIEVED_AT,
            "version": "CCEL ThML anf07.xml",
            "sha256": {"anf07.xml": sha256_file(ANF_FILE)},
            "edition": "Ante-Nicene Fathers, vol. 7 (Buffalo: Christian Literature Publishing Co., 1886), pp. 377–382",
            "translator": "ANF translation (Roberts–Donaldson series; prepared for the American edition, 1886)",
            "language": "en",
"license": "Underlying text public domain in the US (published 1886); CCEL edition: 'These books may be used for "
                       "personal, educational, or non-profit purposes. Contact us for permission to republish CCEL works or "
                       "to use them commercially.' (CCEL Copyright Policy); book page DC.Rights: 'Public Domain'",
            "license_url": "https://ccel.org/about/copyright.html",
            "redistributable": "non_commercial",
            "attribution": "Christian Classics Ethereal Library (CCEL)",
            "notes": ["CCEL status line: 'Carefully proofed except for extended Latin sections on pp. 189-190, "
                      "293-294 of the print edition' (the Didache, pp. 377ff., is not affected)."],
        },
    ]
    meta = {
        "id": "didache",
        "title_zh": "十二使徒遺訓",
        "title_orig": "Διδαχὴ τῶν δώδεκα ἀποστόλων",
        "title_en": "The Didache (Teaching of the Twelve Apostles)",
        "collection": "apostolic-fathers",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "catechism",
        "commentary_on": None,
        "interpreter": "didache-author",
        "authority_zh": "早期教會的教會規章／教理手冊（「兩條道路」倫理教導、禮儀與教會秩序）；列於「使徒教父」文獻，非正典，但東西方教會皆視為重要早期見證。",
        "date_zh": "約 1 世紀末至 2 世紀初成書（學界估計約 50–120 年）；唯一完整希臘文抄本為 1056 年的耶路撒冷抄本（Bryennios 1873 年發現、1883 年出版）。",
        "languages": ["grc", "en"],
        "sources": [SRC_GRC, SRC_EN],
        "unitization_zh": "一章為一個單位（共 16 章），章內依通行節次（如 1.1–1.6）逐節對齊希臘原文與英譯；第 1 章另含書題一行。",
        "coverage": {"complete": True, "scope_zh": "全部 16 章（含書題）", "excluded_zh": None},
        "translation_note_zh": "希臘文為 Kirsopp Lake 1912 年校訂本；英譯為《前尼西亞教父》第 7 卷（1886）所收譯本，兩者所據底本相同（耶路撒冷抄本），但個別讀法與斷句可能不同。中文由整理者依原文與英譯轉述。",
        "notes": [
            "Greek: First1KGreek TEI; <note>/<bibl> Scripture-reference apparatus and page breaks removed; "
            "whitespace normalised. The digitisation renders the Greek raised dot (ano teleia) as ':'; kept.",
            "English: CCEL ThML of ANF 7; footnotes (<note>), page breaks and markup removed; the inline "
            "verse numbers were used to split each chapter into verses and then removed from the verse "
            "text; the editor's chapter titles (e.g. 'Chapter I.—The Two Ways; The First Commandment.') are "
            "not part of the Didache and are kept only in `context`.",
            "Title line: Greek <head> of the edition and the ANF rendering of the longer title.",
            "Verse alignment: where ANF numbers fewer verses than Lake, its last verse is aligned with the "
            "remaining Greek sections as one line (merged refs: " + ", ".join(merged_refs) + ").",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return sources, [(meta, segs)]
