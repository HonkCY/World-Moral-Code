"""Tattvārthasūtra (Digambara recension, 10 chapters, 357 sūtras) from Vijay K. Jain (ed.),
'Ācārya Umāsvāmī's Tattvārthasūtra – With Explanation in English from Ācārya Pūjyapāda's
Sarvārthasiddhi' (Vikalp Printers, Dehradun 2018), born-digital PDF on archive.org.

Per sūtra one segment with three aligned layers (one line):
  o     Devanagari sūtra (main text; legacy Walkman-Chanakya font codes decoded, see legacy.py)
  lat   IAST transliteration printed in the book's appendix 'The Tattvārthasūtra Reader'
  en    the English rendering of the sūtra (bold lines after the Hindi gloss)
and the English explanation that follows the sūtra ("from Pūjyapāda's Sarvārthasiddhi") as a
commentary; the editor's footnotes as a second commentary.  The Hindi gloss is not included.
"""

from __future__ import annotations

import collections
import difflib
import json
import re
import unicodedata

import common
import legacy
import pdfxml
from common import ACQUIRED, CACHE, RETRIEVED, SYSTEM, TRADITION
from cekb.corpus3 import write_source, write_work

IDENT = "Tattvartha18CompleteWeb"
PDF = CACHE / "archive-org" / IDENT / "Tattvartha-18-complete-web.pdf"
META = CACHE / "archive-org" / IDENT / "_metadata.json"
WS = CACHE / "sa-wikisource" / "tattvarthasutram.json"
SRC = "vkj-tattvarthasutra-2018"
SRC_WS = "ws-sa-tattvarthasutram"
WORK = "tattvartha"
EXPECTED = {1: 33, 2: 53, 3: 39, 4: 42, 5: 42, 6: 27, 7: 39, 8: 26, 9: 47, 10: 9}
MAIN_PAGES = range(36, 451)        # pdf pages of the main text (sūtra 1.1 .. colophon of chapter 10)
PATHA_PAGES = range(453, 489)      # appendix "The 'Tattvārthasūtra' Reader"
END = re.compile(r"AA\s*(\d+)\s*AA\S?\s*$")

CHAPTER_EN = {1: "Right Faith and Knowledge", 2: "Category of the Living", 3: "The Lower World and the Middle World",
              4: "The Celestial Beings", 5: "The Category of the Non-living", 6: "Influx of Karma",
              7: "The Five Vows", 8: "Bondage of Karma", 9: "Stoppage and Shedding of Karma", 10: "Liberation"}
CHAPTER_ZH = {1: "正信與正知", 2: "有命（生命）範疇", 3: "下界與中界", 4: "天神", 5: "無命範疇", 6: "業的流入（漏）",
              7: "五誓（五戒）", 8: "業的繫縛", 9: "業的遮止與脫落", 10: "解脫"}


# ------------------------------------------------------------------ helpers
def is_walkman(fam: str) -> bool:
    return "Walkman" in fam


def decode_line(line: dict, drop_small_digits: bool = True) -> str:
    """Line text with legacy fonts decoded span by span; superscript footnote digits dropped."""
    out = []
    for fam, size, text in line["spans"]:
        if drop_small_digits and size <= line["size"] - 4 and text.strip().isdigit():
            continue                      # footnote reference marker
        if is_walkman(fam):
            out.append(legacy.walkman(text))
        elif "Palladio" in fam:
            out.append(legacy.skt(text))
        else:
            out.append(text)
    return "".join(out)


WORDS: collections.Counter = collections.Counter()


def join_lines(texts: list[str]) -> str:
    """Join printed lines; a line-final hyphen is removed only where the joined word occurs elsewhere
    in the book unhyphenated and the hyphenated form does not."""
    out = ""
    for t in texts:
        t = re.sub(r"\s+", " ", t).strip()
        if not t:
            continue
        if not out:
            out = t
            continue
        m = re.search(r"(\w+)-$", out)
        n = re.match(r"(\w+)", t)
        if m and n:
            whole, hyph = m.group(1) + n.group(1), m.group(1) + "-" + n.group(1)
            if WORDS[whole.lower()] > 0 and WORDS[hyph.lower()] == 0:
                out = out[:-1] + t
                continue
            out = out + t
            continue
        out = out + " " + t
    return unicodedata.normalize("NFC", out)


def count_words(L: list[dict]) -> None:
    for ln in L:
        if is_walkman(ln["font"]):
            continue
        txt = decode_line(ln)
        for w in re.findall(r"\w+(?:-\w+)*", txt.lower()):
            WORDS[w] += 1
            for part in w.split("-"):
                WORDS[part] += 0


def deva_join(raws: list[str]) -> str:
    s = ""
    for r in raws:
        r = r.strip()
        if s.endswith("&"):
            s = s[:-1] + r          # line-break hyphen inside a compound
        else:
            s = (s + " " + r).strip()
    return s


# ------------------------------------------------------------------ parsing
def classify(ln: dict) -> str:
    f, s = ln["font"], ln["size"]
    t = ln["text"].strip()
    if is_walkman(f) and s == 27 and ln["bold"]:
        return "sutra"
    if is_walkman(f) and s == 24:
        return "hindi"
    if is_walkman(f) and s == 23 and re.match(r"AA\s*bfr", t):
        return "colophon"
    if ln["top"] < 100 and ((f.startswith("CenturySchoolbook") and s == 15) or (is_walkman(f) and s == 18)):
        return "runninghead"
    if f.startswith("NimbusRom") and t.isdigit():
        return "pagenumber"
    if f.startswith(("ZapfDingbats", "Symbol", "WoodtypeOrnaments")):
        return "ornament"
    if f.startswith("ZurichBT") or (is_walkman(f) and s <= 15):
        return "figure"
    if f.startswith("CenturySchoolbook") and s == 21 and t.isupper():
        return "chapterhead"
    if f.startswith(("CenturySchoolbook", "URWPalladio")) and s == 20:
        return "translation"
    if f.startswith(("CenturySchoolbook", "URWPalladio")) and s in (14, 15, 16) and ln["top"] > 600:
        return "footnote"
    return "comment"


def blocks_of(lines: list[dict]) -> list[str]:
    """Group consecutive comment lines into paragraphs: a new paragraph starts at a change of style
    (Devanagari quotation / Latin text, type size) or at a larger vertical gap; across a page break
    a paragraph continues unless the previous line ended a sentence."""
    out: list[str] = []
    cur: list[str] = []
    prev = None
    for ln in lines:
        style = ("deva" if is_walkman(ln["font"]) else "lat", ln["size"])
        if prev is None or style != prev[0]:
            newpar = True
        elif ln["page"] == prev[1]:
            newpar = ln["top"] - prev[2] > 1.6 * max(ln["size"], 14) + 4
        else:
            newpar = bool(cur) and bool(re.search(r"[.:;!?’”)]\s*$", cur[-1]))
        if newpar and cur:
            out.append(join_lines(cur))
            cur = []
        cur.append(decode_line(ln))
        prev = (style, ln["page"], ln["top"])
    if cur:
        out.append(join_lines(cur))
    return [b for b in out if b.strip()]


def parse_main(L: list[dict]) -> tuple[list[dict], list[str]]:
    sutras: list[dict] = []
    problems: list[str] = []
    chapter = 0
    state = None
    pending_intro: list[dict] = []      # chapter-opening explanation before its first sūtra
    buf: list[dict] = []
    cur: dict | None = None
    for ln in L:
        if ln["page"] not in MAIN_PAGES:
            continue
        kind = classify(ln)
        if kind in ("runninghead", "pagenumber", "ornament", "figure"):
            continue
        if kind == "sutra":
            buf.append(ln)
            m = END.search(ln["text"])
            if not m:
                continue
            n = int(m.group(1))
            raws = [b["text"] for b in buf]
            raws[-1] = raws[-1][:END.search(raws[-1]).start()]
            if n == 1:
                chapter += 1
            cur = {"ch": chapter, "n": n, "raw": deva_join(raws), "en_lines": [], "comment": [], "foot": [],
                   "pages": (buf[0]["page"], buf[-1]["page"]), "intro": pending_intro if n == 1 else [],
                   "colophon": None}
            pending_intro = []
            sutras.append(cur)
            buf = []
            state = "after_sutra"
            continue
        if buf:
            problems.append(f"unterminated sūtra line on p. {buf[0]['page']}: {buf[0]['text']!r}")
            buf = []
        if cur is None:
            if kind in ("comment", "translation"):
                pending_intro.append(ln)
            continue
        if kind == "hindi":
            if state in ("after_sutra", "hindi"):
                state = "hindi"
                continue
            cur["comment"].append(ln)          # a Hindi quotation inside the explanation
            continue
        if kind == "translation" and state in ("hindi", "after_sutra", "translation"):
            cur["en_lines"].append(ln)
            state = "translation"
            continue
        if kind == "colophon":
            cur["colophon"] = ln
            state = "colophon"
            continue
        if kind == "chapterhead":
            state = "chapterhead"
            continue
        if state in ("colophon", "chapterhead"):
            if kind != "footnote":
                pending_intro.append(ln)
                continue
        state = "comment"
        (cur["foot"] if kind == "footnote" else cur["comment"]).append(ln)
    return sutras, problems


def parse_patha(L: list[dict]) -> dict:
    out: dict = {}
    chapter = 0
    buf: list[dict] = []
    last = None
    for ln in L:
        if ln["page"] not in PATHA_PAGES:
            continue
        t = ln["text"].strip()
        if is_walkman(ln["font"]) and ln["size"] == 24 and "Chapter" in t:
            chapter += 1
            continue
        if is_walkman(ln["font"]) and ln["size"] == 20:
            buf.append(ln)
            m = END.search(t)
            if m:
                raws = [b["text"] for b in buf]
                raws[-1] = raws[-1][:END.search(raws[-1]).start()]
                last = (chapter, int(m.group(1)))
                out[last] = {"raw": deva_join(raws), "iast_lines": []}
                buf = []
            continue
        if last and ln["font"].startswith(("CenturySchoolbook", "URWPalladio")) and ln["size"] == 17:
            out[last]["iast_lines"].append(ln)
    for k, v in out.items():
        parts = [decode_line(x) for x in v["iast_lines"]]
        s = ""
        for p in parts:
            p = p.strip()
            if s.endswith("-"):
                s = s[:-1] + p
            else:
                s = (s + " " + p).strip()
        v["iast"] = unicodedata.normalize("NFC", re.sub(r"\s+", " ", s))
    return out


# ------------------------------------------------------------------ checks
def _norm_iast(s: str) -> str:
    s = unicodedata.normalize("NFC", s.lower())
    s = re.sub(r"[\s'’‘\-.,|]", "", s)
    s = re.sub(r"[ṃṁṅñṇnm](?=[kgcjṭḍtdpbśṣsh])", "N", s)     # nasal before a stop/sibilant
    s = s.replace("ṃ", "m").replace("ṁ", "m")
    return s


def ws_sutras() -> list[str]:
    data = json.loads(WS.read_text(encoding="utf-8"))
    out = []
    for p in data["query"]["pages"]:
        if "/" not in p["title"]:
            continue
        t = p["revisions"][0]["slots"]["main"]["content"]
        t = re.sub(r"\[\[[^\]]*\]\]", "", t)
        t = re.sub(r"</?poem>|<br\s*/?>", "\n", t)
        for part in re.split(r"\|\s*[०-९0-9]+\s*\||।।|॥|\n\s*\n", t):
            part = part.strip()
            if part and not part.startswith("इति") and len(part) > 3:
                out.append(part)
    return out


def _norm_deva(x: str) -> str:
    x = unicodedata.normalize("NFC", x)
    x = re.sub(r"[\s\-–।॥|:ऽ0-9०-९.,]", "", x)
    for a in ("ं", "ङ्", "ञ्", "ण्", "न्"):
        x = x.replace(a, "म्")
    return x.replace("ँ", "")


# ------------------------------------------------------------------ build
def build() -> dict:
    doc = pdfxml.xml(PDF, CACHE / "derived")
    L = pdfxml.lines(doc)
    count_words(L)
    sutras, problems = parse_main(L)
    patha = parse_patha(L)
    stats: dict = collections.Counter()
    counts = collections.Counter(s["ch"] for s in sutras)
    assert dict(counts) == EXPECTED, dict(counts)
    assert len(patha) == sum(EXPECTED.values()), len(patha)
    ws_list = [_norm_deva(w) for w in ws_sutras()]
    check_rows = []
    segs = []
    for s in sutras:
        key = (s["ch"], s["n"])
        deva = legacy.walkman(s["raw"])
        p = patha[key]
        deva_p = legacy.walkman(p["raw"])
        notes = []
        if _norm_deva(deva) != _norm_deva(deva_p):
            notes.append(f"The Devanagari of the main text and of the appendix ('Tattvārthasūtra Reader') differ: "
                         f"appendix reads {deva_p!r}.")
            stats["main_vs_appendix_diff"] += 1
        # transliteration check (decoded Devanagari vs. the book's own IAST)
        r_iast = difflib.SequenceMatcher(None, _norm_iast(legacy.iast(deva)), _norm_iast(p["iast"])).ratio()
        r_ws = max((difflib.SequenceMatcher(None, _norm_deva(deva), w).ratio() for w in ws_list), default=0)
        check_rows.append((key, round(r_iast, 3), round(r_ws, 3), deva, p["iast"]))
        if r_iast < 0.9:
            notes.append(f"Check: the decoded Devanagari and the book's IAST transliteration differ noticeably "
                         f"(similarity {r_iast:.2f}); a glyph may be missing from the PDF text layer.")
            stats["iast_low"] += 1
        if re.search(r"[A-Za-z]", deva):
            notes.append("Undecoded legacy-font characters remain in the Devanagari line.")
            stats["undecoded"] += 1
        en = join_lines([decode_line(x) for x in s["en_lines"]])
        if not en:
            problems.append(f"{key}: no English rendering found")
        comment = blocks_of(s["intro"] + s["comment"])
        foot = blocks_of(s["foot"])
        sid = f"tattvartha.{s['ch']:02d}.{s['n']:02d}"
        line = {"ref": f"{s['ch']}.{s['n']}", "o": deva, "lat": p["iast"]}
        if en:
            line["en"] = en
        lines = [line]
        if s["colophon"] is not None:
            lines.append({"ref": f"{s['ch']}.colophon", "o": legacy.walkman(s["colophon"]["text"]).strip()})
        seg = {
            "id": sid, "work": WORK,
            "label": f"Tattvārthasūtra {s['ch']}.{s['n']}",
            "label_zh": f"《諦義證得經》第{s['ch']}章第{s['n']}經",
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": f"Tattvārthasūtra {s['ch']}.{s['n']} (Digambara recension)",
                         "pdf_page": f"{s['pages'][0]}" if s['pages'][0] == s['pages'][1] else f"{s['pages'][0]}–{s['pages'][1]}"},
            "group": f"tattvartha.{s['ch']:02d}",
            "context": ["Tattvārthasūtra (Digambara recension; ed. Vijay K. Jain 2018)",
                        f"Chapter {s['ch']}: {CHAPTER_EN[s['ch']]}"],
            "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": SRC},
                          "lat": {"role": "original", "lang": "sa-Latn", "source_id": SRC},
                          "en": {"role": "translation", "lang": "en", "source_id": SRC}},
            "lines": lines,
        }
        comms = []
        if comment:
            comms.append({"interpreter_ref": "pujyapada", "source_id": SRC, "lang": "en", "blocks": comment,
                          "layer": "tradition_commentary",
                          "note": "Explanation of this sūtra 'in English from Ācārya Pūjyapāda's Sarvārthasiddhi' "
                                  "(Vijay K. Jain 2018; by his own account partly reproducing S. A. Jain's 'Reality', "
                                  "1960). An English rendering, not Pūjyapāda's Sanskrit; it also contains the "
                                  "sentence that introduces the next sūtra and occasional quotations."})
            stats["comment_blocks"] += len(comment)
        if foot:
            comms.append({"interpreter_ref": "vijay-k-jain", "source_id": SRC, "lang": "en", "blocks": foot,
                          "layer": "translation", "note": "Editor's footnotes (Vijay K. Jain 2018)."})
            stats["footnotes"] += len(foot)
        if comms:
            seg["commentaries"] = comms
        if notes:
            seg["notes"] = notes
        segs.append(seg)
    # chapter-level checks summary
    low = [r for r in check_rows if r[1] < 0.9]
    out_rows = sorted(check_rows, key=lambda r: r[1])[:40]
    (common.HERE / "tattvartha_checks.json").write_text(json.dumps(
        {"iast_similarity_lowest": out_rows, "problems": problems}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    write_sources()
    meta = work_meta(len(segs), stats, low)
    write_work(meta, segs)
    return {"segments": len(segs), "problems": problems, **dict(stats),
            "iast_mean_similarity": round(sum(r[1] for r in check_rows) / len(check_rows), 4),
            "ws_mean_similarity": round(sum(r[2] for r in check_rows) / len(check_rows), 4)}


def write_sources() -> None:
    meta = json.loads(META.read_text(encoding="utf-8"))
    m = meta.get("metadata", {})
    write_source({
        "id": SRC,
        "title": "Vijay K. Jain (ed.), Ācārya Umāsvāmī's Tattvārthasūtra – With Explanation in English from "
                 "Ācārya Pūjyapāda's Sarvārthasiddhi (Dehradun: Vikalp Printers, 2018)",
        "urls": [f"https://archive.org/details/{IDENT}",
                 f"https://archive.org/download/{IDENT}/Tattvartha-18-complete-web.pdf"],
        "retrieved_at": RETRIEVED,
        "version": f"PDF uploaded to archive.org by the publisher ({m.get('uploader')}, {m.get('addeddate')}); "
                   f"ISBN 978-81-932726-2-6; text read with {pdfxml.poppler_version()}",
        "sha256": {"Tattvartha-18-complete-web.pdf": common.sha256(PDF)},
        "edition": "Vikalp Printers, Dehradun, 2018 (Digambara recension of the sūtras; Devanagari, Hindi gloss, "
                   "English rendering, explanation, IAST reader appendix)",
        "translator": "Vijay K. Jain (English); explanation based on Pūjyapāda's Sarvārthasiddhi and on S. A. Jain, "
                      "Reality (1960)",
        "language": "sa, en",
        "license": "Book's own notice (p. iv): 'Non-Copyright. This work may be reproduced, translated and published "
                   "in any language without any special permission provided that it is true to the original.' "
                   "The Sanskrit sūtras are ancient (public domain).",
        "license_url": f"https://archive.org/details/{IDENT}",
        "redistributable": "unclear",
        "attribution": "Vijay K. Jain (ed.), Ācārya Umāsvāmī's Tattvārthasūtra (Vikalp Printers, Dehradun, 2018)",
        "notes": [
            "redistributable is 'unclear' only because the editor states (Preface) that he 'unashamedly excerpted' "
            "from S. A. Jain's 1960 English translation of the Sarvārthasiddhi ('Reality', Vira Sasana Sangha; "
            "S. A. Jain 1905–1976), and no permission from that work's rights holder is stated. The publisher's "
            "non-copyright notice itself permits verbatim reproduction.",
            "Devanagari is set in the legacy font Walkman-Chanakya 901: the PDF text layer stores the font codes. "
            "They were decoded with curation/phase3/acquire/jainism/legacy.py and checked against the book's own "
            "IAST transliteration (appendix) and against Sanskrit Wikisource (ws-sa-tattvarthasutram).",
            "IAST letters are set in URW Palladio SKT, whose 8-bit codes were decoded (È=ṣ, É=ṃ, õ=ṇ, Í=ḥ, Ã=ṛ, "
            "ç=ḍ, Ç=ṭ, ô=ṅ, ð=ñ, Ú=ṁ, ...), verified against the book's 'Guide to transliteration' (p. 420).",
        ],
    })
    ws = json.loads(WS.read_text(encoding="utf-8"))
    revs = {p["title"]: p["revisions"][0]["revid"] for p in ws["query"]["pages"]}
    write_source({
        "id": SRC_WS,
        "title": "तत्त्वार्थसूत्रम् (Sanskrit Wikisource), used only to cross-check the decoded Devanagari",
        "urls": ["https://sa.wikisource.org/wiki/तत्त्वार्थसूत्रम्"],
        "retrieved_at": RETRIEVED,
        "version": "revision ids " + ", ".join(f"{k}: {v}" for k, v in sorted(revs.items())),
        "sha256": {"tattvarthasutram.json": common.sha256(WS)},
        "edition": "Anonymous Wikisource transcription (no source edition stated; many typing errors; the "
                   "chapter-8 page also contains chapter 7)",
        "translator": None, "language": "sa",
        "license": "CC BY-SA 4.0 (Wikisource text; the Sanskrit itself is public domain)",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "Wikisource contributors",
        "notes": ["Not used as text in any segment; cross-check only (see tattvartha_checks.json)."],
    })


def work_meta(n: int, stats: dict, low: list) -> dict:
    return {
        "id": WORK, "title_zh": "《諦義證得經》（Tattvārthasūtra，又名《解脫論》Mokṣaśāstra）",
        "title_orig": "तत्त्वार्थसूत्रम् (Tattvārthasūtra / Tattvārthādhigamasūtra)",
        "title_en": "Tattvārthasūtra (That Which Is), Digambara recension",
        "collection": "jaina-sastra", "tradition": TRADITION, "system": SYSTEM,
        "branch": "digambara",
        "affiliation_zh": "白衣派與天衣派共同尊奉的經典（作者白衣派稱烏瑪斯伐蒂 Umāsvāti，天衣派稱烏瑪斯伐彌 Umāsvāmī）。兩派傳本經文略有出入：本作品收的是天衣派傳本（全 357 經，依布吉耶帕達《一切義成就》Sarvārthasiddhi 所注的本子）。",
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "耆那教第一部梵文體系性經典，白衣、天衣兩派都視為權威綱要；天衣派又稱《解脫論》。",
        "date_zh": "成書年代說法不一，一般推定在 2–5 世紀之間。本版（Vijay K. Jain 編，2018）附布吉耶帕達（Pūjyapāda，約 5–6 世紀）《一切義成就》的英文解說。",
        "languages": ["sa", "en"], "sources": [SRC],
        "unitization_zh": "一經（sūtra）一個單位，共 357 個；編號依天衣派傳本「章.經」（如 7.13）。每單位一行，含天城體原文、本書附錄的 IAST 轉寫與英譯；各章末經另加該章的結尾題記一行。經後的英文解說（出自《一切義成就》）放在 commentaries。",
        "coverage": {"complete": True, "scope_zh": "天衣派傳本 10 章全部 357 經（33、53、39、42、42、27、39、26、47、9）。",
                     "excluded_zh": "未收：本書的印地文逐詞釋義、前言、序、索引；白衣派傳本（344 經）及其自注（Svopajña-bhāṣya）不在本版。"},
        "translation_note_zh": "英譯與解說為 Vijay K. Jain（2018），自述部分沿用 S. A. Jain《Reality》（1960）的譯文；授權標記為 unclear（見來源紀錄）。中文由整理者依原文與英譯轉述。",
        "notes": [
            "Devanagari: decoded from the PDF text layer (legacy font Walkman-Chanakya 901 → Unicode) with "
            "legacy.py; decoding = code-to-character mapping plus the font's visual reordering (short i before its "
            "consonant cluster, reph after it). Line-break hyphens inside sūtra compounds removed; the sūtra numbers "
            "'॥n॥' removed (kept as refs).",
            "Checks: every decoded sūtra was compared with the book's own IAST transliteration (appendix) and with "
            f"Sanskrit Wikisource; {len(low)} sūtras fall below 0.9 IAST similarity (listed in the segment notes and "
            "curation/phase3/acquire/jainism/tattvartha_checks.json).",
            "English: lines of the sūtra's English rendering (set in a larger type than the explanation); hyphens at "
            "line ends removed only where the unhyphenated word occurs elsewhere in the book and the hyphenated one "
            "does not; superscript footnote numbers removed; URW Palladio SKT codes decoded to IAST letters.",
            "Commentary: the explanation paragraphs following each sūtra (up to the next sūtra) — they also contain "
            "the sentence introducing the next sūtra, as in the Sarvārthasiddhi; chapter introductions are attached "
            "to the chapter's first sūtra. Figures and running heads are not included.",
            CHINESE_NOTE,
        ],
        **ACQUIRED,
    }


CHINESE_NOTE = ("Chinese title: 《諦義證得經》 is a rendering used in Chinese scholarship for Tattvārthādhigama-sūtra; "
                "chapter names in label_zh are the curator's translations of the English chapter titles.")
