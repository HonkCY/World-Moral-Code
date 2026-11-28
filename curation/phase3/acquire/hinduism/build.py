#!/usr/bin/env python3
"""Build the `hinduism` group of World Moral Code (phase 3) from the cached downloads.

    python3 -I curation/phase3/acquire/hinduism/fetch.py    # download (once) into .cache/sources/hinduism/
    python3 -I curation/phase3/acquire/hinduism/build.py    # write sources, works, segments
    python3 -m cekb corpus-check gita manu apastamba-ds gautama-ds yoga-sutra upanisad-tait upanisad-isa \
        upanisad-brhad5 vidura-niti

Deterministic: the output depends only on the cached files (no network, no clock).
Writes data/corpus/sources/<id>.json, data/corpus/works/<id>.json, data/corpus/segments/<id>.json
(via cekb.corpus3) and curation/phase3/acquire/hinduism/build_summary.json.
"""

from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import common as C  # noqa: E402
import dharmasutra  # noqa: E402
import gita  # noqa: E402
import manu  # noqa: E402
import upanisad  # noqa: E402
import vidura  # noqa: E402
import yoga  # noqa: E402
from cekb.corpus3 import write_source, write_work  # noqa: E402

ACQUIRED_BY = "agent:claude-opus-5-5"
DATE = C.RETRIEVED
SCRIPT = "curation/phase3/acquire/hinduism/build.py"
GRETIL_SITE = "https://gretil.sub.uni-goettingen.de/"
ST_SITE = "https://archive.sacred-texts.com/"

# ------------------------------------------------------------------------------- sources
GRETIL_LICENCE = "CC BY-NC-SA 4.0 (licence element of the GRETIL TEI header)"
GRETIL_LICENCE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
ST_LICENCE = ("Translation in the public domain (published before 1923); sacred-texts.com transcription: "
              "'These files may be used for any non-commercial purpose, provided this notice of attribution "
              "is left intact' (notice on the volume's title page)")
ST_NOTES = [
    "sacred-texts.com, 'Copyrights' page (cnote.htm, cached 2026-11-19): 'Public domain files from this site can "
    "be used for any purposes ... Public domain files prepared at sacred-texts may be licensed for commercial use "
    "as a way of supporting the Internet Sacred Text Archive'.  The files are therefore used under the "
    "non-commercial terms of the title-page notice.",
    "Pages fetched from archive.sacred-texts.com, the static mirror of the old sacred-texts.com pages "
    "(the main site now redirects these URLs to a new web application); robots.txt of the mirror allows them.",
    "sha256 = hash of the concatenation of the cached page files in the order listed in `pages`.",
]


def tei_header(name: str) -> dict:
    root = C.tei_root(name)
    h = root.find(f"{C.TEI}teiHeader")
    ts = h.find(f".//{C.TEI}titleStmt")
    resp = []
    for r in ts.findall(f"{C.TEI}respStmt"):
        rr = C.ws("".join(r.find(f"{C.TEI}resp").itertext()))
        names = [C.ws("".join(n.itertext())) for n in r.findall(f"{C.TEI}name")]
        resp.append(f"{rr}: {', '.join(names)}")
    lic = h.find(f".//{C.TEI}licence")
    date = h.find(f".//{C.TEI}publicationStmt/{C.TEI}date")
    bibl = [C.ws("".join(b.itertext())) for b in h.findall(f".//{C.TEI}sourceDesc/{C.TEI}bibl")]
    return {"title": C.ws("".join(ts.find(f"{C.TEI}title").itertext())), "resp": resp,
            "licence": C.ws("".join(lic.itertext())) if lic is not None else None,
            "licence_url": lic.get("target") if lic is not None else None,
            "date": date.get("when-iso") if date is not None else None,
            "bibl": [b for b in bibl if b]}


def gretil_tei_source(sid: str, name: str, title: str, edition: str, extra_notes: list[str]) -> dict:
    h = tei_header(name)
    path = C.GRETIL_DIR / "corpustei" / name
    if h["licence_url"] != GRETIL_LICENCE_URL:
        raise ValueError(f"{name}: unexpected licence {h['licence_url']}")
    return {
        "id": sid, "title": title,
        "urls": [f"{GRETIL_SITE}gretil/corpustei/{name}", f"{GRETIL_SITE}gretil.html"],
        "retrieved_at": DATE,
        "version": f"GRETIL TEI file {name}, header date {h['date']}",
        "sha256": {name: C.sha256_file(path)},
        "edition": edition,
        "translator": None, "language": "sa",
        "license": GRETIL_LICENCE, "license_url": GRETIL_LICENCE_URL, "redistributable": "non_commercial",
        "attribution": f"GRETIL (SUB Göttingen); {'; '.join(h['resp'])}",
        "notes": [f"TEI title: {h['title']}.",
                  f"TEI <licence>: '{h['licence']}'",
                  "TEI <availability>: 'This e-text was provided to GRETIL in good faith that no copyright rights "
                  "have been infringed. If anyone wishes to assert copyright over this file, please contact the "
                  "GRETIL management ...'"]
                 + [f"TEI sourceDesc: {b}" for b in h["bibl"][:2]] + extra_notes,
    }


def st_source(sid: str, title: str, pages: list[str], edition: str, translator: str, extra: list[str]) -> dict:
    paths = [C.ST_DIR / p for p in pages]
    return {
        "id": sid, "title": title,
        "urls": [ST_SITE + pages[0]] + [ST_SITE + "cnote.htm"],
        "retrieved_at": DATE,
        "version": f"archive.sacred-texts.com static pages, retrieved {DATE}",
        "sha256": {"concatenation_of_pages": C.sha256_concat(paths)},
        "edition": edition, "translator": translator, "language": "en",
        "license": ST_LICENCE, "license_url": ST_SITE + "cnote.htm", "redistributable": "non_commercial",
        "attribution": f"{translator}, {edition}; transcription by the Internet Sacred Text Archive (sacred-texts.com)",
        "notes": ST_NOTES + extra,
        "pages": pages,
    }


def sources() -> list[dict]:
    out = []
    out.append(gretil_tei_source(
        "gretil-manusmrti", "sa_manusmRti.xml", "Manusmṛti, GRETIL e-text (Yano & Ikari; TEI version)",
        "Text of Kullūka's commentary edition (J. L. Shastri 1983, compared with Śāstrī 1982); Medhātithi's "
        "variants and verses given separately",
        ["Variant readings (<app>, readings of M = Medhātithi's text) are not used: the base reading (the "
         "<rdg> without @wit) is taken. <note> elements and the 'analysis' (sandhi-split) copy of every verse are "
         "skipped."]))
    out.append(gretil_tei_source(
        "gretil-apastamba-ds", "sa_ApastambadharmasUtra.xml",
        "Āpastamba Dharmasūtra, GRETIL e-text (Y. Ikari; TEI version)",
        "Bühler's edition (Bombay Sanskrit Series 44 and 50), 3rd ed. 1932, with variants of the Kashi Sanskrit "
        "Series edition",
        ["The e-text is a grammatically analysed text: '.' marks compound boundaries and '-' dissolved sandhi; "
         "verb forms carry root analyses in brackets.  The brackets, stem notes, variant notes and markers are "
         "removed (see the work notes); the '.' and '-' separators are kept because the sandhi cannot be "
         "restored mechanically."]))
    out.append(gretil_tei_source(
        "gretil-gautama-ds", "sa_gautama-dharmasUtra.xml",
        "Gautama Dharmasūtra, GRETIL e-text (N. Watase; TEI version)",
        "Ānandāśrama Sanskrit Series 61 (Gokhale 1910), sūtra numbers of Stenzler 1876 (= Bühler's translation)",
        ["The variant notes (VAR_St) of the e-text are not used."]))
    out.append(gretil_tei_source(
        "gretil-yogasutra-bhasya", "sa_pataJjali-yogasUtra-with-bhASya.xml",
        "Pātañjalayogaśāstra (Yoga Sūtra with Vyāsa's Bhāṣya), GRETIL e-text (Ph. A. Maas; TEI version)",
        "Āgāśe, Ānandāśrama Sanskrit Series 47, Pune 1904", []))
    out.append(gretil_tei_source(
        "gretil-taittiriya-up", "sa_taittirIyopaniSad-zaMkarabhASya.xml",
        "Taittirīya Upaniṣad with Śaṅkara's Bhāṣya, GRETIL e-text (I. Andrijanić; TEI version)",
        "Ten Principal Upaniṣads with Śaṅkarabhāṣya (Motilal Banarsidass 1964, repr. 2007)",
        ["Only the root text (<p xml:id='TaittU_...'>) is used; Śaṅkara's commentary is not."]))
    out.append(gretil_tei_source(
        "gretil-isa-up", "sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml",
        "Īśā Upaniṣad (Kāṇva recension) with the commentary ascribed to Śaṅkara, GRETIL e-text (Sansknet)",
        "Sansknet project input (edition not stated)",
        ["Only the root verses (bold, marked '|| IsUp_n ||') and the opening peace invocation are used; the "
         "commentary is not."]))
    out.append(gretil_tei_source(
        "gretil-brhadaranyaka-up", "sa_bRhadAraNyakopaniSadkANva-recension-comm.xml",
        "Bṛhadāraṇyaka Upaniṣad (Kāṇva recension) with the commentary ascribed to Śaṅkara, GRETIL e-text (Sansknet)",
        "Sansknet project input (edition not stated)",
        ["Only the root text of adhyāya 5 (bold, marked '|| BrhUp_5,b.p ||') is used; the commentary is not."]))
    bhg = C.GRETIL_DIR / "1_sanskr" / "2_epic" / "mbh" / "ext" / "bhgce__u.htm"
    out.append({
        "id": "gretil-bhagavadgita", "title": "Bhagavadgītā, BORI critical edition text (GRETIL extract of the "
                                              "Tokunaga/Smith Mahābhārata e-text)",
        "urls": [GRETIL_SITE + "gretil/1_sanskr/2_epic/mbh/ext/bhgce__u.htm",
                 "http://bombay.indology.info/mahabharata/statement.html"],
        "retrieved_at": DATE, "version": "GRETIL 'Revised GRETIL version' HTML file bhgce__u.htm",
        "sha256": {"bhgce__u.htm": C.sha256_file(bhg)},
        "edition": "Mahābhārata critical edition (BORI, Pune), Bhīṣmaparvan 6.23-40; e-text entered by M. Tokunaga "
                   "et al., revised by J. Smith (Cambridge)",
        "translator": None, "language": "sa",
        "license": "unclear: GRETIL file header 'THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND "
                   "TERMS OF USAGE AS FOR SOURCE FILE'; the source e-text is '(C) Bhandarkar Oriental Research "
                   "Institute, Pune, India, 1999' and 'made available with BORI's agreement' (no licence terms stated)",
        "license_url": "http://bombay.indology.info/mahabharata/statement.html",
        "redistributable": "unclear",
        "attribution": "BORI critical edition; e-text by Muneo Tokunaga et al., revised by John Smith; via GRETIL",
        "notes": ["The copyright line '(C) Bhandarkar Oriental Research Institute, Pune, India, 1999' is printed in the "
                  "header of GRETIL's Udyogaparvan file of the same e-text (mbh_05_u.htm).",
                  "Lines are 'pāda-pair Bhg_cc.vvv[ace] [=MBh_06,ccc.vvv]'; the speaker lines ('X uvāca') carry the "
                  "bare verse number."]}
    )
    mbh5 = C.GRETIL_DIR / "1_sanskr" / "2_epic" / "mbh" / "mbh_05_u.htm"
    out.append({
        "id": "gretil-mbh-udyoga", "title": "Mahābhārata, Udyogaparvan, BORI critical edition text with apparatus "
                                            "passages (GRETIL, Tokunaga/Smith e-text)",
        "urls": [GRETIL_SITE + "gretil/1_sanskr/2_epic/mbh/mbh_05_u.htm",
                 "http://bombay.indology.info/mahabharata/statement.html"],
        "retrieved_at": DATE, "version": "GRETIL HTML file mbh_05_u.htm",
        "sha256": {"mbh_05_u.htm": C.sha256_file(mbh5)},
        "edition": "Mahābhārata critical edition (BORI, Pune), vol. 5 Udyogaparvan; star (*) passages and appendix "
                   "(@) passages of the critical apparatus included in the e-text",
        "translator": None, "language": "sa",
        "license": "unclear: file header '% Electronic text (C) Bhandarkar Oriental Research Institute, Pune, India, "
                   "1999' and 'THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND TERMS OF USAGE AS "
                   "FOR SOURCE FILE'; J. Smith's site: 'made available with BORI's agreement' (no licence terms)",
        "license_url": "http://bombay.indology.info/mahabharata/statement.html",
        "redistributable": "unclear",
        "attribution": "BORI critical edition; e-text by Muneo Tokunaga et al., revised by John Smith; via GRETIL",
        "notes": []})
    out.append(st_source(
        "st-telang-sbe08", "K. T. Telang, The Bhagavadgîtâ (Sacred Books of the East 8, 1882), sacred-texts.com",
        ["hin/sbe08/sbe0800.htm"] + [gita.G.TELANG_PAGES[c] for c in range(1, 19)],
        "Sacred Books of the East vol. 8, Oxford: Clarendon Press 1882", "Kâshinâth Trimbak Telang",
        ["Title-page notice: 'Scanned at sacred-texts.com, April-May, 2002. J.B. Hare, Redactor. This text is in "
         "the public domain. These files may be used for any non-commercial purpose, provided this notice of "
         "attribution is left intact.'",
         "Telang's footnotes are not used."]))
    out.append(st_source(
        "st-buhler-manu-sbe25", "G. Bühler, The Laws of Manu (Sacred Books of the East 25, 1886), sacred-texts.com",
        ["hin/manu.htm"] + manu.EN_PAGES,
        "Sacred Books of the East vol. 25, Oxford: Clarendon Press 1886 (sacred-texts e-text without Bühler's notes "
        "and without diacritics)", "Georg Bühler",
        ["The Manu pages carry no title-page notice of their own (meta tag 'Public Domain and Creative Commons'); "
         "the site-wide terms of cnote.htm apply."]))
    out.append(st_source(
        "st-buhler-sbe02", "G. Bühler, The Sacred Laws of the Âryas I: Âpastamba and Gautama (Sacred Books of the "
                           "East 2, 1879), sacred-texts.com",
        ["hin/sbe02/sbe0200.htm"] + list(dharmasutra.AP_PAGES.values()) + list(dharmasutra.GA_PAGES.values()),
        "Sacred Books of the East vol. 2, Oxford: Clarendon Press 1879", "Georg Bühler",
        ["Title-page notice: 'Scanned and proofed at sacred-texts.com, June 2000. Proofed and formatted by John "
         "Bruno Hare. Additional formatting and proofing, June 2005. This text is in the public domain in the "
         "United States because it was published prior to 1923. These files may be used for any non-commercial "
         "purpose, provided this notice of attribution is left intact in all copies.'",
         "Bühler's footnotes are not used."]))
    out.append(st_source(
        "st-muller-sbe01", "F. Max Müller, The Upanishads I (Sacred Books of the East 1, 1879): Vâgasaneyi-samhitâ- "
                           "(Îsâ-)upanishad, sacred-texts.com",
        ["hin/sbe01/sbe01000.htm", upanisad.ISA_PAGE], "Sacred Books of the East vol. 1, Oxford 1879",
        "F. Max Müller", ["Müller's notes printed after the translation are not used."]))
    out.append(st_source(
        "st-muller-sbe15", "F. Max Müller, The Upanishads II (Sacred Books of the East 15, 1884): Taittirîyaka- and "
                           "Brihadâranyaka-upanishad, sacred-texts.com",
        ["hin/sbe15/sbe15000.htm"] + upanisad.TAITT_PAGES + upanisad.BAU5_PAGES,
        "Sacred Books of the East vol. 15, Oxford 1884", "F. Max Müller", ["Müller's footnotes are not used."]))
    out.append(st_source(
        "st-ganguli-udyoga", "K. M. Ganguli, The Mahabharata, Book 5: Udyoga Parva, sections XXXIII-XL (Prajagara "
                             "Parva), sacred-texts.com",
        ["hin/m05/m05000.htm"] + vidura.EN_PAGES,
        "The Mahabharata of Krishna-Dwaipayana Vyasa, translated into English prose (Calcutta: Bharata Press, "
        "1883-1896)", "Kisari Mohan Ganguli",
        ["Ganguli translated the vulgate (Calcutta/Bombay) text, not the critical edition; see the work notes for "
         "the alignment.", "Ganguli's footnotes are not used."]))
    meta = json.loads((C.IA_DIR / yoga.WOODS_ID / "_metadata.json").read_text(encoding="utf-8"))
    md = meta.get("metadata", {})
    out.append({
        "id": "ia-woods-yogasystem-1914",
        "title": "J. H. Woods, The Yoga-System of Patañjali (Harvard Oriental Series 17, 1914), archive.org scan "
                 "and OCR",
        "urls": [f"https://archive.org/details/{yoga.WOODS_ID}",
                 f"https://archive.org/download/{yoga.WOODS_ID}/{yoga.WOODS_ID}_abbyy.gz"],
        "retrieved_at": DATE, "version": f"archive.org item {yoga.WOODS_ID} (scan: {md.get('contributor')}), ABBYY OCR",
        "sha256": {f"{yoga.WOODS_ID}_abbyy.gz": C.sha256_file(yoga.WOODS_ABBYY)},
        "edition": "Harvard Oriental Series vol. 17, Cambridge, Mass.: Harvard University Press 1914",
        "translator": "James Haughton Woods", "language": "en",
        "license": "Public domain (published 1914; archive.org item metadata possible-copyright-status "
                   f"'{md.get('possible-copyright-status')}')",
        "license_url": f"https://archive.org/details/{yoga.WOODS_ID}",
        "redistributable": "yes",
        "attribution": "James Haughton Woods (trans.), The Yoga-System of Patañjali (1914); scan by University of "
                       "Toronto (Robarts) via the Internet Archive",
        "notes": ["Only Woods's translation of the sūtras and of Vyāsa's Comment (large type) is used; Vācaspati Miśra's "
                  "sub-commentary (smaller type), the footnotes and the front matter are not.",
                  "The text is the uncorrected OCR of the scan: misread letters occur, above all in italic Sanskrit "
                  "words with diacritics (e.g. 'ksipi&' for kṣipta).",
                  "Woods also prints, in the front matter, a separate translation of the sūtras alone; it is used only "
                  "to locate the sūtras in the body and its wording (which sometimes differs) is not used."]})
    return out


# ------------------------------------------------------------------------------- works
def wmeta(**kw) -> dict:
    base = {"tradition": "hinduism", "system": "hinduism", "layer": "primary_text",
            "acquired_by": ACQUIRED_BY, "acquired_at": DATE, "script": SCRIPT}
    base.update(kw)
    return base


ST_CLEAN = ("English cleaning (sacred-texts pages): HTML markup removed with its text kept (SBE italics/underlines "
            "marking transliterated letters are thereby flattened, e.g. Ar<I>g</I>una -> Arguna), page-number anchors "
            "and footnote reference markers removed (footnotes not used), '[paragraph continues]' markers removed, "
            "paragraphs split by a page break rejoined, entities decoded, whitespace collapsed.")


def build_all() -> dict:
    summary: dict = {"works": {}, "cleaning": {}}
    for s in sources():
        write_source(s)
    summary["sources"] = [s["id"] for s in sources()]

    # --- Bhagavad Gītā
    segs, st = gita.build()
    write_work(wmeta(
        id="gita", title_zh="薄伽梵歌", title_orig="Bhagavadgītā", title_en="The Bhagavad Gita",
        collection="mahabharata", genre="scripture",
        authority_zh="印度教各派共同尊奉的聖典（smṛti），吠檀多「三根本典籍」（prasthānatraya）之一；毗濕奴派視為黑天（克里希納）親口所說。",
        date_zh="約前 2 世紀至後 2 世紀間成形（學界估計），屬《摩訶婆羅多》第 6 篇〈毗濕摩篇〉第 23–40 章。",
        languages=["sa", "en"], sources=["gretil-bhagavadgita", "st-telang-sbe08"],
        unitization_zh="全 18 章 700 頌，依內容轉換處每 3–8 頌為一單位（說話者轉換處優先切分）；梵文每頌一行（「某某說」另成一行，ref 以 u 結尾），Telang 英譯為不分頌的散文，按各單位起首文字切出、作為整段譯文附上。",
        coverage={"complete": True, "scope_zh": "批判版全部 18 章 700 頌；Telang 英譯全部 18 章逐段對應。", "excluded_zh": None},
        translation_note_zh="英譯為 K. T. Telang（1882，SBE 8，公有領域）；Telang 譯文為散文、未標頌號，各單位的英譯起訖依句子邊界切分，少數句子跨兩頌時歸入前一單位（見各片段 notes）。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): Vedānta / bhakti.",
               "Sanskrit: BORI critical edition text of Bhīṣmaparvan 6.23-40 as extracted by GRETIL (bhgce__u.htm, "
               "Tokunaga e-text revised by J. Smith); one line per verse, the two half-verse lines of the file joined "
               "with a space; 'X uvāca' lines as their own line (ref '<ch>.<v>u'). No characters changed.",
               "English: Telang, SBE 8 (1882), chapters I-XVIII from sacred-texts.com. " + ST_CLEAN,
               "Alignment: GROUPS in gita.py lists, for every unit, the first verse and the first words of the unit "
               "in Telang's chapter text (each phrase must occur exactly once); the translation of a unit runs to "
               "the next unit's first words. Telang does not number verses, so the cut is at the sentence boundary "
               "closest to the verse boundary; four units with a sentence spanning a verse boundary carry a note.",
               "Locators: BhG chapter.verse and the corresponding Mahābhārata critical-edition reference (6.23-40).",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["gita"] = st

    # --- Manusmṛti
    segs, st = manu.build()
    write_work(wmeta(
        id="manu", title_zh="摩奴法論", title_orig="Manusmṛti (Mānava-dharmaśāstra)", title_en="The Laws of Manu",
        collection="dharmasastra", genre="law_code",
        authority_zh="婆羅門法論（dharmaśāstra）中最具權威的聖傳經典（smṛti），歷代注家（Medhātithi、Kullūka 等）注釋不絕。",
        date_zh="約前 2 世紀至後 2 世紀間編成（學界估計）。",
        languages=["sa", "en"], sources=["gretil-manusmrti", "st-buhler-manu-sbe25"],
        unitization_zh="12 章逐頌對齊（梵文與 Bühler 英譯每頌一行）。每章先在宣告或結語套語（如「請聽」「以上已說明」）處切開，超過 15 頌的段落再於英譯詞彙連貫度最低處切分，每單位不超過 15 頌。",
        coverage={"complete": True,
                  "scope_zh": "全部 12 章：GRETIL 所收 Kullūka 本 2,684 頌及只見於 Medhātithi 本的 4 頌（共 2,688 行梵文）；Bühler 英譯 2,684 段全部對齊。",
                  "excluded_zh": None},
        translation_note_zh="英譯為 G. Bühler（1886，SBE 25，公有領域；sacred-texts 版無注釋、無變音符號）。只見於 Medhātithi 本的 4 頌無英譯；Bühler 第 11 章第 52 頌在 GRETIL 本中沒有對應梵文，單獨成行。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): dharmaśāstra.",
               "Sanskrit: GRETIL TEI sa_manusmRti.xml. Base readings only (<app>: the <rdg> without @wit; "
               f"{C.STATS.get('variant_readings_dropped', 0)} variant readings of the whole group's TEI input were "
               "dropped, almost all of them Manu's M-variants); <note> and the analysis copies skipped. Pāda segments "
               "joined with single spaces; the verse-final '//' kept.",
               "GRETIL verse ids with typos: the second 'Manu_3.168' is 3.178, 'Manu_7.255' is 7.225 (both in place "
               "by position); verses 7.87m, 7.207m-209m are Medhātithi-only verses (ref with 'm').",
               "English: Bühler, SBE 25, sacred-texts chapters I-XII. " + ST_CLEAN + " The verse number at the start "
               "of each paragraph is removed (it is the line ref); two paragraphs printed the number without the "
               "full stop (1.39, 3.180).",
               "Numbering: Bühler = GRETIL (Kullūka) numbering except XI, where Bühler's 11.52 ('The stealer of a "
               "lamp ...') has no counterpart in the GRETIL text (line ref 11.B52) and Bühler's numbers from 53 on "
               "are one higher; Bühler prints 6.76-77 as one paragraph (one line). The `buhler_sbe25` locator gives "
               "Bühler's numbers.",
               "Grouping: manu.py (formula regexes SA_OPEN/SA_CLOSE/EN_OPEN/EN_CLOSE) + grouping.py (TextTiling-style "
               "split at cohesion minima within the middle half of a run); one-verse groups produced by a formula are "
               "merged into a neighbour.",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["manu"] = st

    # --- Āpastamba
    segs, st = dharmasutra.build_apastamba()
    write_work(wmeta(
        id="apastamba-ds", title_zh="阿帕斯坦巴法經", title_orig="Āpastambadharmasūtra",
        title_en="Āpastamba Dharmasūtra", collection="dharmasutra", genre="law_code",
        authority_zh="屬黑夜柔吠陀 Āpastamba 派劫波經（Kalpasūtra）的一部分，是婆羅門法經（dharmasūtra）中最早的一批之一。",
        date_zh="約前 3 世紀至前 2 世紀（學界估計）。",
        languages=["sa", "en"], sources=["gretil-apastamba-ds", "st-buhler-sbe02"],
        unitization_zh="依原書 2 問（praśna）、61 節（khaṇḍa）分段，每節超過 15 條時平均切成數段（每段不超過 15 條）；梵文與 Bühler 英譯逐條對齊（梵文電子本合併數條處以範圍為一行）。",
        coverage={"complete": True, "scope_zh": "全部 2 問 61 節，梵文 1,310 行（含卷末題記一行）與 Bühler 英譯全部對齊。",
                  "excluded_zh": None},
        translation_note_zh="英譯為 G. Bühler（1879，SBE 2，公有領域）。梵文電子本為池田（Y. Ikari）的語法分析本：「.」標複合詞界、「-」標拆開的連音，未能機械還原成連寫形式，故保留。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): dharmaśāstra (dharmasūtra).",
               "Sanskrit cleaning (ap_clean in dharmasutra.py): '[form[analysis]' -> form; 'form[analysis]' -> form; "
               "bare '[' before analysed forms removed; editorial notes in parentheses on K readings, numbering, "
               "variants and stems removed; '(ś)' verse markers, '#'/'*' variant markers and the inputter's "
               "'[*ed. ...]' notes removed; five editorial remarks removed literally (AP_SPECIAL). Every removed item "
               "is apparatus or analysis, not text; '.' and '-' separators kept.",
               "Locator typos tolerated: 'Ap.1.11.31.2'; sūtra parts a/b/c joined; one unnumbered continuation line "
               "(after 1.10.28.9) joined; the closing colophon is its own line (ref 2.11.29.colophon).",
               "Numbering: lines follow Bühler's sūtra numbers. Where the e-text numbers differently, the table "
               "AP_RENUMBER in dharmasutra.py maps it: 2.6.13 (e-text 2 = Bühler 2-3, then +1) and 2.10.27 (e-text "
               "18 + 19-20 = Bühler 18-19, 21 = 20). Where Bühler or the e-text combine sūtras, one line covers the "
               "range (e.g. 1.1.1.2-3).",
               "English: Bühler, SBE 2, sacred-texts pages sbe0204-sbe0264. " + ST_CLEAN + " One printed number "
               "typo corrected by position (I,3,10: the first of two '24.' is 23); four sūtras whose number was lost "
               "in the transcription assigned by position (I,1,2 §11; I,1,3 §26; I,1,4 §3; I,11,30 §3).",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["apastamba-ds"] = st

    # --- Gautama
    segs, st = dharmasutra.build_gautama()
    write_work(wmeta(
        id="gautama-ds", title_zh="喬達摩法經", title_orig="Gautamadharmasūtra", title_en="Gautama Dharmasūtra",
        collection="dharmasutra", genre="law_code",
        authority_zh="婆羅門法經（dharmasūtra）之一，傳統上被視為現存最古的法經，後世法論常引用。",
        date_zh="約前 3 世紀前後（學界估計）。",
        languages=["sa", "en"], sources=["gretil-gautama-ds", "st-buhler-sbe02"],
        unitization_zh="依 28 章（adhyāya）分段，每章超過 15 條時平均切成數段（每段不超過 15 條）；梵文與 Bühler 英譯逐條對齊（Stenzler 條號）。",
        coverage={"complete": True, "scope_zh": "全部 28 章 1,000 條，梵文與英譯全部對齊。", "excluded_zh": None},
        translation_note_zh="英譯為 G. Bühler（1879，SBE 2，公有領域），條號依 Stenzler 本，與梵文電子本的 GautSt 編號一致。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): dharmaśāstra (dharmasūtra).",
               "Sanskrit: GRETIL TEI (Watase), one <p> per sūtra with Stenzler id GautSt_c.s; entries that share a "
               "Stenzler number (parts a-d, or AA sūtras that Stenzler counts as one) are joined with a space. "
               "Id typos corrected by the Ānandāśrama correspondence: first 'GautSt_6.2' (AA 1.6.1) = 6.1, second "
               "'GautSt_14.32' (AA 2.5.31) = 14.33, first 'GautSt_23.5' (AA 3.5.4) = 23.4. Entries with only an AA "
               "id: AA 1.7.10 = Stenzler 7.10, AA 3.10.51 'iti dharmo dharmaḥ' = 28.53 (Bühler's last sūtra), the "
               "other four are joined to the preceding sūtra (GA_AA_ONLY). VAR_St notes not used.",
               "English: Bühler, SBE 2, sacred-texts pages sbe0265-sbe0292. " + ST_CLEAN + " Printed number typo "
               "'8.' (V, should be 28) corrected by position; '3,' (XIV) read as 3.",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["gautama-ds"] = st

    # --- Yoga Sūtra
    segs, st = yoga.build()
    write_work(wmeta(
        id="yoga-sutra", title_zh="瑜伽經（附毘耶娑注）", title_orig="Yogasūtra (Pātañjalayogaśāstra)",
        title_en="The Yoga Sūtra of Patañjali, with Vyāsa's Comment", collection="darsana", genre="philosophy",
        authority_zh="印度六派哲學中瑜伽派的根本經典；毘耶娑（Vyāsa）的注（Yogabhāṣya）是現存最早、傳統公認的權威注釋，常與經文合稱《帕坦伽利瑜伽論》。",
        date_zh="經文與毘耶娑注約成於 4–5 世紀（學界估計；部分學者認為經與注為同一作者所編）。",
        languages=["sa", "en"], sources=["gretil-yogasutra-bhasya", "ia-woods-yogasystem-1914"],
        unitization_zh="一經（sūtra）一單位，共 4 品 195 經；經文梵英對齊為一行，毘耶娑注（梵文原文與 Woods 英譯）附於 commentaries，不混入經文。注文中引出下一經的導語（avataraṇikā）歸入下一經。",
        coverage={"complete": True,
                  "scope_zh": "全部 4 品 195 經及毘耶娑注全文（梵文）；Woods 英譯的經文與毘耶娑注全部取得（OCR 文字，未校對）。",
                  "excluded_zh": "Woods 書中 Vācaspati Miśra 的複注（Tattvavaiśāradī）、腳注與前言不收。"},
        translation_note_zh="英譯為 J. H. Woods（1914，Harvard Oriental Series 17，公有領域），取自 archive.org 掃描本的 OCR，未經人工校對，斜體梵文詞常有錯字。中文由整理者依梵文與英譯轉述。",
        commentary_on=None, interpreter=None,
        notes=["School (as assigned): Yoga.",
               "Sanskrit: GRETIL TEI (Maas; Āgāśe 1904). Sūtras are the bold elements marked '|| YS_p.n ||' (marker "
               "removed). Bhāṣya blocks = Vyāsa's text from the end of the previous comment (marked 'p.n') to this "
               "sūtra (his introduction) plus the comment after the sūtra up to the closing number 'p.n' (removed); "
               "the maṅgala verse is the first block of 1.1; the four pāda colophons end the last comment of each "
               "pāda. The heading 'Pātañjalayogaśāstram' is not a segment text.",
               "English: Woods (1914), archive.org item yogasystemofpata00wooduoft, ABBYY OCR (abbyy.py). Large "
               "type (OCR font size >= 11) = sūtra + Comment; smaller type = Vācaspati's gloss (not used); "
               "footnotes recognised by line pitch and position (not used); running heads dropped. Each sūtra is "
               "located by its number and similarity to Woods's separate sūtra translation in the front matter; "
               "the sūtra text is the bold text (completed to its full stop when the OCR lost the bold); the "
               "Comment is the large type after it, plus Vyāsa's introduction printed before it.",
               "English cleaning: line-break hyphens removed unless the hyphenated compound occurs elsewhere in the "
               "book more often than the closed form (Woods hyphenates many compounds, e.g. mind-stuff); "
               "footnote reference digits glued to words removed; whitespace collapsed. OCR errors are NOT "
               "corrected (verbatim rule).",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["yoga-sutra"] = st

    # --- Upaniṣads
    segs, st = upanisad.taittiriya()
    write_work(wmeta(
        id="upanisad-tait", title_zh="鷓鴣氏奧義書", title_orig="Taittirīyopaniṣad", title_en="Taittirīya Upaniṣad",
        collection="upanisad", genre="scripture",
        authority_zh="天啟（śruti）：黑夜柔吠陀泰帝利耶派《森林書》的一部分；吠檀多各派的根本奧義書之一。",
        date_zh="約前 6 至前 5 世紀（學界估計）。",
        languages=["sa", "en"], sources=["gretil-taittiriya-up", "st-muller-sbe15"],
        unitization_zh="三篇（vallī）共 31 章（anuvāka），一章一單位；梵文依 GRETIL 的小節（kaṇḍikā）分行，Max Müller 英譯以整章附上（其段落編號與小節不一致）。",
        coverage={"complete": True, "scope_zh": "〈教學篇〉12 章、〈梵喜篇〉9 章、〈婆利古篇〉10 章，全部 31 章。", "excluded_zh": None},
        translation_note_zh="英譯為 F. Max Müller（1884，SBE 15，公有領域）。第 2 篇開頭的祈禱文（saha nāv avatu）只見於英譯。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): Vedānta.",
               "Sanskrit: GRETIL TEI (Andrijanić), root-text paragraphs TaittU_v.a.k only (Śaṅkara's bhāṣya "
               "skipped); text unchanged apart from whitespace.",
               "English: Müller, SBE 15, sacred-texts pages sbe15022-sbe15052. " + ST_CLEAN + " The running header "
               "line of each page and page-number-only paragraphs are dropped.",
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["upanisad-tait"] = st

    segs, st = upanisad.isa()
    write_work(wmeta(
        id="upanisad-isa", title_zh="伊莎奧義書", title_orig="Īśopaniṣad (Īśāvāsyopaniṣad)", title_en="Īśā Upaniṣad",
        collection="upanisad", genre="scripture",
        authority_zh="天啟（śruti）：白夜柔吠陀《婆闍薩尼本集》第 40 章；吠檀多各派的根本奧義書之一。",
        date_zh="約前 5 至前 3 世紀（學界估計）。",
        languages=["sa", "en"], sources=["gretil-isa-up", "st-muller-sbe01"],
        unitization_zh="全 18 頌依主題分為 4 單位（1–3、4–8、9–14、15–18），梵英逐頌對齊；開頭的祈禱文（pūrṇam adaḥ）只有梵文。",
        coverage={"complete": True, "scope_zh": "全部 18 頌及開頭祈禱文。", "excluded_zh": None},
        translation_note_zh="英譯為 F. Max Müller（1879，SBE 1，題為 Vâgasaneyi-samhitâ-upanishad），頌序與 GRETIL 的 Kāṇva 本一致。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): Vedānta.",
               "Sanskrit: GRETIL TEI (Sansknet; Kāṇva recension with the commentary ascribed to Śaṅkara); verses = "
               "bold elements marked '|| IsUp_n ||' (marker removed), the peace invocation = the first <lg>; "
               "commentary skipped.",
               "English: Müller, SBE 1, sacred-texts page sbe01243 (verses 1-18; Müller's notes after the "
               "separator line are not used). " + ST_CLEAN,
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["upanisad-isa"] = st

    segs, st = upanisad.brhadaranyaka5()
    write_work(wmeta(
        id="upanisad-brhad5", title_zh="大森林奧義書（第五章）", title_orig="Bṛhadāraṇyakopaniṣad, adhyāya 5",
        title_en="Bṛhadāraṇyaka Upaniṣad, Book 5", collection="upanisad", genre="scripture",
        authority_zh="天啟（śruti）：白夜柔吠陀《百道梵書》的末尾部分；第 5 章是附加的「補遺篇」（khila-kāṇḍa），含著名的「da da da」（自制、布施、慈悲）一節。",
        date_zh="奧義書主體約前 7 至前 6 世紀（學界估計）；第 5 章為較晚附加的補遺。",
        languages=["sa", "en"], sources=["gretil-brhadaranyaka-up", "st-muller-sbe15"],
        unitization_zh="第 5 章 15 個梵書（brāhmaṇa），一梵書一單位；梵文依 GRETIL 段號分行，Max Müller 英譯以整段附上。",
        coverage={"complete": True, "scope_zh": "第 5 章全部 15 個梵書（指派範圍只含第 5 章）。", "excluded_zh": None},
        translation_note_zh="英譯為 F. Max Müller（1884，SBE 15，公有領域），依 Kāṇva 本。中文由整理者依梵文與英譯轉述。",
        notes=["School (as assigned): Vedānta.",
               "Sanskrit: GRETIL TEI (Sansknet), bold root passages marked '|| BrhUp_5,b.p ||' (marker removed); "
               "the commentary and the editorial headings ('atha pañcamo 'dhyāyaḥ ...') are skipped.",
               "English: Müller, SBE 15, sacred-texts pages sbe15079-sbe15093. " + ST_CLEAN,
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["upanisad-brhad5"] = st

    # --- Vidura-nīti
    segs, st = vidura.build()
    write_work(wmeta(
        id="vidura-niti", title_zh="維杜羅治世箴言（《摩訶婆羅多・斡旋篇》第 33–40 章）",
        title_orig="Viduranīti (Mahābhārata 5.33-40, Prajāgaraparvan)",
        title_en="Vidura's Counsel (Mahābhārata, Udyogaparvan 33-40)", collection="mahabharata", genre="wisdom",
        authority_zh="史詩（itihāsa）《摩訶婆羅多》中維杜羅（Vidura）夜間向持國王進言的一組倫理、治國格言，在印度傳統中廣為傳誦。",
        date_zh="《摩訶婆羅多》約前 4 世紀至後 4 世紀間逐步成形（學界估計）。",
        languages=["sa", "en"], sources=["gretil-mbh-udyoga", "st-ganguli-udyoga"],
        unitization_zh=vidura.UNITIZATION_ZH,
        coverage={"complete": True, "scope_zh": vidura.SCOPE_ZH, "excluded_zh": None},
        translation_note_zh=vidura.TRANSLATION_NOTE_ZH,
        notes=["School (as assigned): Itihāsa (epic)."] + vidura.NOTES + [
               "English: Ganguli, Udyoga Parva sections XXXIII-XL, sacred-texts pages m05033-m05040. " + ST_CLEAN,
               f"Build statistics: {json.dumps(st)}."]),
        segs)
    summary["works"]["vidura-niti"] = st

    summary["cleaning"] = dict(sorted(C.STATS.items()))
    (HERE / "build_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
                                             encoding="utf-8")
    return summary


if __name__ == "__main__":
    s = build_all()
    for w, st in s["works"].items():
        print(f"{w:<18} {st}")
