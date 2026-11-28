"""Build the `sikhism` group corpus (World Moral Code, phase 3) from cached downloads.

Deterministic: reads only .cache/sources/sikhism/ (run fetch.py first) and writes
  data/corpus/sources/<id>.json, data/corpus/works/<work>.json, data/corpus/segments/<work>.json
for the works rehat-maryada, japji, sukhmani, plus curation/phase3/acquire/sikhism/cleaning_stats.json.

Run from the repository root:
    python3 -I curation/phase3/acquire/sikhism/fetch.py
    python3 -I curation/phase3/acquire/sikhism/build.py [--fresh]
    python3 -I curation/phase3/acquire/sikhism/verify.py
    python3 -m cekb corpus-check rehat-maryada japji sukhmani

--fresh deletes this group's segment files first (only if git does not track them), because
write_work() carries over existing records with the same id unchanged.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import SEGMENTS, write_source, write_work  # noqa: E402

import fetch as F  # noqa: E402
import gurbani  # noqa: E402
import japji as J  # noqa: E402
import rm_build  # noqa: E402
import rm_extract  # noqa: E402
import sukhmani as S  # noqa: E402

RETRIEVED = "2026-11-19"
ACQUIRED = {"acquired_by": "agent:claude-opus-5-5", "acquired_at": "2026-11-19",
            "script": "curation/phase3/acquire/sikhism/build.py"}
TRADITION = SYSTEM = "sikhism"
CACHE = rm_extract.CACHE
WORK_IDS = ["rehat-maryada", "japji", "sukhmani"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def poppler_version() -> str:
    out = subprocess.run(["pdftohtml", "-v"], capture_output=True, text=True)
    return (out.stdout + out.stderr).splitlines()[0].strip()


# ============================================================================ sources
def sources() -> list[dict]:
    en_files = [rm_extract.EN_PAGES[i][2] for i in range(len(rm_extract.EN_PAGES))]
    return [
        {
            "id": "sgpc-srm-pa-pdf-2026",
            "title": "ਸਿੱਖ ਰਹਿਤ ਮਰਯਾਦਾ (Sikh Rehat Maryada, Punjabi), official PDF of the Shiromani Gurdwara "
                     "Parbandhak Committee, Amritsar",
            "urls": [rm_extract.PA_PDF_URL, "https://sgpc.net/sikh-rehat-maryada-in-english/"],
            "retrieved_at": RETRIEVED,
            "version": "PDF 'Sikh Rehat Maryada Punjabi.pmd' (PageMaker 7.0 -> GPL Ghostscript 9.06, created "
                       "2019-07-08; served by sgpc.net with Last-Modified 2026-06-26), 32 pages",
            "sha256": {rm_extract.PA_PDF: sha256(CACHE / rm_extract.PA_PDF)},
            "edition": "SGPC (Dharam Parchar Committee) Punjabi edition as currently published on sgpc.net",
            "translator": None, "language": "pa",
            "license": "© SGPC — all rights reserved. sgpc.net footer: 'Copyrights © SGPC'; the archived SGPC "
                       "Terms of Use (2015) say: 'No material from this site ... may be copied, reproduced, "
                       "republished, transmitted, downloaded, uploaded or in any other manner for commercial use "
                       "or otherwise without written permission of SGPC.' No licence for reuse.",
            "license_url": "https://web.archive.org/web/20150121004712/http://www.sgpc.net:80/disclamier.html",
            "redistributable": "quotes_only",
            "attribution": "Shiromani Gurdwara Parbandhak Committee (SGPC), Sri Amritsar",
            "notes": [
                "The PDF sets the Punjabi text in the legacy ASCII-mapped font GurbaniLipi (plus Times for em dashes "
                "and Helvetica for a few Latin words). Text was extracted with `" + poppler_version() +
                "` (`pdftohtml -xml -i`, cached as " + rm_extract.PA_XML + ") and the GurbaniLipi runs were decoded "
                "to Unicode Gurmukhi (gurmukhi_legacy.py); every decoded run re-encodes to its original codes "
                "(verify.py).",
                "sgpc.net's HTML pages returned 'Database Error' (HTTP 500) on 2026-11-19, but the PDF under "
                "/storage/ was served; the link to it is in the site menu (Wayback capture of "
                "https://sgpc.net/sikh-rehat-maryada-in-english/, 2026-10-30).",
                "Kept for personal, non-commercial research under fair dealing; full-text redistribution is not "
                "permitted by the copyright holder (redistributable = quotes_only).",
            ],
        },
        {
            "id": "sgpc-srm-en-web",
            "title": "Sikh Reht Maryada — The Code of Sikh Conduct and Conventions (SGPC official English version, "
                     "web edition at www.sgpc.net/rehat_maryada/)",
            "urls": [rm_extract.EN_PAGES[i][0] for i in range(len(rm_extract.EN_PAGES))] +
                    ["https://web.archive.org/web/2015/http://www.sgpc.net/rehat_maryada/section_one.html"],
            "retrieved_at": RETRIEVED,
            "version": "Internet Archive Wayback captures (raw 'id_' responses) of 2015-01-01/05 of the ten pages; "
                       "the same page versions (identical Wayback digests) were served from 2007 to 2015",
            "sha256": {f: sha256(CACHE / f) for f in en_files},
            "edition": "SGPC web edition; footer of section_six.html: 'The above text is edited and taken from "
                       "the Book Sikh Reht Maryada published by Dharam Parchar Committee (Shiromani Gurdwara "
                       "Parbhandak Committee, Amritsar) in July, 1997. NOTE: The above text is not for legal use.'",
            "translator": "Kulraj Singh (preface of the English version dated Patiala, 31 August 1994, printed in "
                          "SGPC's 2023 English PDF)",
            "language": "en",
            "license": "© SGPC — all rights reserved. The archived SGPC Terms of Use (2015): 'No material from this "
                       "site ... may be copied, reproduced, republished ... for commercial use or otherwise without "
                       "written permission of SGPC.' No licence for reuse.",
            "license_url": "https://web.archive.org/web/20150121004712/http://www.sgpc.net:80/disclamier.html",
            "redistributable": "quotes_only",
            "attribution": "Shiromani Gurdwara Parbandhak Committee (SGPC), Amritsar; English version by Kulraj Singh",
            "notes": [
                "sgpc.net was down for HTML on 2026-11-19 (WordPress 'Database Error'); its current English version "
                "is a 64-page PDF (CorelDRAW X7, 2023-01-24; https://sgpc.net/storage/2026/06/Sikh_Rehat_Maryada_"
                "English.pdf) whose text is drawn as curves (no text layer), so it was read only to compare passages. "
                "The machine-readable official English is the old SGPC web edition, archived by the Internet Archive.",
                "Comparison (report §2): the web edition agrees with the 2023 PDF in wording except for small "
                "revisions (e.g. Art. I 'from Guru Nanak Sahib to Guru Gobind Singh Sahib' vs PDF 'from Guru Nanak "
                "Dev to Guru Gobind Singh'; Art. XII(d) 'two piece' vs PDF 'two pice'; 'should he put' vs 'should "
                "be put'), and prints the footnotes inline in parentheses; the Sikh Missionary Society (UK) mirror "
                "reproduces the web edition (with 'pice'); sikhs.org carries an edited text.",
                "The HTML is pure ASCII. <ol type=\"a\"> clause letters are drawn by the browser and are not in "
                "the text; they appear only in the line refs.",
                "Kept for personal, non-commercial research under fair dealing; full-text redistribution is not "
                "permitted by the copyright holder (redistributable = quotes_only).",
            ],
        },
        {
            "id": "shabados-sggs",
            "title": "Shabad OS Database — Sri Guru Granth Sahib text (asset SSA2: SGPC 'Shabadaarth', 2009–2012)",
            "urls": [gurbani.REPO_URL + "/tree/" + gurbani.COMMIT + "/database",
                     "https://github.com/shabados/database"],
            "retrieved_at": RETRIEVED,
            "version": f"shabados/shabados@{gurbani.COMMIT} (database/collections; banis JAPJ and SKMI and the "
                       "2,412 line files they list)",
            "sha256": {"banis+lines (sorted path + bytes)": gurbani.files_sha256(["JAPJ", "SKMI"])},
            "edition": "Shabad OS Database (sangat-proofread digital text of the SGGS following SGPC's Shabadaarth, "
                       "4 vols., Amritsar 2009–2012)",
            "translator": None, "language": "pa",
            "license": "Gurbani text: public domain (Shabad OS README, 'Gurbani and Panthic Compositions': 'We "
                       "identify it as being in the public domain ... The honor and reputation of the original "
                       "works are to be maintained. Derogatory treatments (including adding to, deleting from, "
                       "altering of, or adapting) the words in a way that distorts or mutilates the original work "
                       "is forbidden.'); database code MIT.",
            "license_url": "https://github.com/shabados/shabados/blob/" + gurbani.COMMIT + "/database/README.md",
            "redistributable": "yes",
            "attribution": "Shabad OS Organization and Contributors (Shabad OS Database); text after SGPC Shabadaarth",
            "notes": [
                "Fetched as a blobless depth-1 git clone with sparse checkout (fetch.py); the archived predecessor "
                "repository shabados/database@918c1d42d02e385e7ed48ef44994c75a2cb50293 was compared: the 2,411 "
                "shared lines are identical except that the monorepo dropped the pause mark from the Mul Mantar; "
                "the archived Sukhmani list referred to a non-existent line SEXD where the monorepo has SEBD.",
                "Removed as reading apparatus: the vishraam (pause) marks ';' ',' '.' that the database adds from the "
                "Damdami Taksal Vishraam Pothi (README: 'Vishraam / Pauses'); Gurbani uses only ॥ and । as "
                "punctuation. No other change.",
                "Line refs 'SGGS p:l ID' = page (ang) and line of the standard 1430-page SGGS, plus the Shabad OS "
                "line id.",
            ],
        },
        {
            "id": "ws-en-macauliffe-v1",
            "title": "M. A. Macauliffe, The Sikh Religion: Its Gurus, Sacred Writings and Authors, vol. I (Oxford: "
                     "Clarendon Press, 1909), pp. 195–217 'The Japji' — English Wikisource transcription",
            "urls": ["https://en.wikisource.org/wiki/The_Sikh_Religion/Volume_1/Japji",
                     "https://en.wikisource.org/wiki/Index:The_Sikh_Religion,_its_gurus,_sacred_writings_and_authors_Vol_1.djvu",
                     F.WS_URL],
            "retrieved_at": RETRIEVED,
            "version": "Wikisource Page: revisions " + ", ".join(
                f"{n}:{r['revid']}" for n, r in sorted(J.ws_pages().items()) if 291 <= n <= 313),
            "sha256": {J.WS_FILE: sha256(CACHE / J.WS_FILE)},
            "edition": "Oxford, Clarendon Press, 1909, vol. I (scan: Internet Archive thesikhreligion01macauoft, "
                       "University of Toronto)",
            "translator": "Max Arthur Macauliffe (1841–1913)",
            "language": "en",
            "license": "Public domain (published 1909; translator died 1913). Wikisource transcription under CC BY-SA "
                       "4.0 per Wikimedia terms; the work page carries {{PD-old}}.",
            "license_url": "https://en.wikisource.org/wiki/The_Sikh_Religion",
            "redistributable": "yes",
            "attribution": "M. A. Macauliffe (1909); transcription by English Wikisource contributors (CC BY-SA 4.0)",
            "notes": [
                "Pages 291–313 have Wikisource status 'Not proofread' (quality 1). Pages 296–297 (book pp. 200–201) "
                "are a raw transcription (footnotes as numbered paragraphs, OCR word splits such as 'under standeth', "
                "'fathom able'); the other 21 pages are formatted (footnotes as <ref>, italics). Page 306 (p. 210) "
                "was checked against the scan image.",
                "Compared with the sacred-texts.com transcription (2000–2001, archive.sacred-texts.com/skh/tsr1/"
                "tsr121.htm): sacred-texts lacks pp. 210–211 (most of pauri XXVII) and misplaces the blank-verse "
                "paraphrase footnote of p. 211 into p. 212, so Wikisource was used; differences are counted in "
                "verify.py.",
            ],
        },
        {
            "id": "ia-macauliffe-v3-ocr",
            "title": "M. A. Macauliffe, The Sikh Religion, vol. III (Oxford: Clarendon Press, 1909), pp. 197–271 "
                     "'Sukhmani' — ABBYY FineReader OCR of the University of Toronto copy (Internet Archive)",
            "urls": ["https://archive.org/details/thesikhreligio203macauoft",
                     "https://archive.org/download/thesikhreligio203macauoft/thesikhreligio203macauoft_abbyy.gz"],
            "retrieved_at": RETRIEVED,
            "version": "Internet Archive item thesikhreligio203macauoft (Robarts Library, University of Toronto; "
                       "scanned by UofT, sponsor MSN), ABBYY XML; leaves 212–286 (book pp. 197–271)",
            "sha256": {S.ABBYY: sha256(CACHE / S.ABBYY),
                       S.HYPHEN_WITNESS: sha256(CACHE / S.HYPHEN_WITNESS)},
            "edition": "Oxford, Clarendon Press, 1909, vol. III",
            "translator": "Max Arthur Macauliffe (1841–1913)",
            "language": "en",
            "license": "Public domain (published 1909; translator died 1913); Internet Archive metadata "
                       "'possible-copyright-status: NOT_IN_COPYRIGHT'.",
            "license_url": "https://archive.org/details/thesikhreligio203macauoft",
            "redistributable": "yes",
            "attribution": "M. A. Macauliffe (1909); OCR by the Internet Archive",
            "notes": [
                "No proofread transcription of these pages exists (English Wikisource has not transcribed them), so "
                "the OCR is used as it is: OCR errors are not corrected (e.g. '0' for the vocative 'O', a few words "
                "split by the OCR). See the report for counts.",
                "Line-break hyphenation: the Toronto OCR mostly drops the printed hyphen; the OCR of another scan of "
                "the same printing (Internet Archive sikhreligionitsg015799mbp, Digital Library of India) keeps it, "
                "and is used only as evidence that a hyphen was printed at that line break (sukhmani.join_lines).",
                "Footnote reference marks were taken from ABBYY's superscript attribute (and one stand-alone '*').",
            ],
        },
    ]


# ============================================================================ works
def rehat_maryada() -> tuple[dict, list[dict], dict]:
    segs, stats = rm_build.build_segments()
    meta = {
        "id": "rehat-maryada",
        "title_zh": "《錫克教行為準則》（Sikh Rehat Maryada）",
        "title_orig": "ਸਿੱਖ ਰਹਿਤ ਮਰਯਾਦਾ",
        "title_en": "Sikh Rehat Maryada — The Code of Sikh Conduct and Conventions",
        "collection": "sgpc",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "law_code",
        "commentary_on": None, "interpreter": "sgpc",
        "authority_zh": "錫克教最高谷德瓦拉管理委員會（Shiromani Gurdwara Parbandhak Committee，SGPC，阿姆利則）頒行的"
                        "錫克教徒個人與教團（Panth）生活準則。依書前說明：草案由 SGPC 行為準則小組委員會於 1931–1932 年"
                        "起草，1936 年 8 月 1 日獲全印錫克傳教委員會（Sarab Hind Sikh Mission Board）第 1 號決議、"
                        "1936 年 10 月 12 日獲 SGPC 第 149 號決議接受；1945 年 1 月 7 日 SGPC 宗教顧問委員會建議增刪，"
                        "1945 年 2 月 3 日 SGPC 第 97 號決議通過。它不是聖典，而是教團機構對古魯教導的規範性整理"
                        "（故本專案列為 tradition_commentary）。",
        "date_zh": "1931–1932 年起草，1936 年接受，1945 年定本；旁遮普文 PDF 為 2019 年排版、2026 年上傳之現行官方版；"
                   "英譯本為 Kulraj Singh 1994 年譯本，網頁版注明取自 SGPC Dharam Parchar Committee 1997 年 7 月版。",
        "languages": ["pa", "en"],
        "sources": ["sgpc-srm-pa-pdf-2026", "sgpc-srm-en-web"],
        "unitization_zh": "依英譯本的條（Article I–XXVII）切分，每條一段；超過大小上限的第 24 條（受甘露入教儀式）在條款"
                          "之間分成兩部分；書前的序（審定經過）與導言（小組委員會報告、提出意見的個人與團體名單）另成 4 段。"
                          "段內逐款（clause）對齊旁遮普原文與英譯（行號如 SRM XVI.j）；旁遮普原文的頁腳註另列為 "
                          "'…fnN' 行，緊接在引用它的條款之後。",
        "coverage": {"complete": True,
                     "scope_zh": "全文：序、導言（含兩份名單）、第 1–27 條全部條款與原文腳註（旁遮普文與英譯皆全）",
                     "excluded_zh": None},
        "translation_note_zh": "旁遮普文原文為 SGPC 現行官方 PDF；此 PDF 以舊式 GurbaniLipi 字型編碼，已逐段轉為 Unicode "
                               "古魯穆奇文字（可逆驗證）。英譯為 SGPC 官方英譯（Kulraj Singh 譯），取自 SGPC 舊官網網頁版"
                               "（Internet Archive 2015 年存檔）；英譯把原文腳註與譯者說明以括號夾入正文。版權屬 SGPC 且"
                               "其網站條款禁止未經書面許可轉載，故來源標為 quotes_only（僅供個人研究與引用）。中文由整理者"
                               "依旁遮普原文與英譯轉述。",
        "notes": [
            "Interpreter (registry addition requested): 'sgpc' (Shiromani Gurdwara Parbandhak Committee), community "
            "'ic-sgpc'.",
            "Punjabi: SGPC PDF (2026 upload of a 2019 PageMaker file). Cleaning: running heads ('ਸਿੱਖ ਰਹਿਤ ਮਰਯਾਦਾ') and "
            "page numbers '(੧)'... removed; footnote reference numerals (superscripts) removed from the running text "
            "and the footnotes placed as separate lines; legacy-font decoding (GurbaniLipi -> Unicode, with the "
            "visual-order fixes described in gurmukhi_legacy.py: sihari after its consonant, nasal sign/adhak after "
            "the vowel sign, independent vowels as single letters, NFC); runs on one visual line joined with a "
            "space where the PDF leaves a gap; lines joined with a space, except after a word hyphen at line end "
            "(joined without space, hyphen kept); whitespace collapsed. Typos of the PDF are kept (e.g. clause "
            "label '(ਙ)' printed twice in Art. XVIII; 'ਵੱਖਰੇੇ', 'ਜੋੋਤ').",
            "English: SGPC web edition (10 HTML pages). Cleaning: site navigation, headers and footers removed; "
            "markup stripped with a list-aware HTML parser (<br> inside a list item = space; <ol> letters not "
            "inserted); entities decoded; a block consisting of punctuation only is attached to the preceding "
            "block; whitespace collapsed. Typos of the web edition are kept (e.g. 'should he put', 'two piece', "
            "'congragation', 'Indvidual', 'Holi Scriptures').",
            "Headings (Section/Chapter/Article titles of the English version; ਸਿਰਲੇਖ of the Punjabi) are not part "
            "of the segment texts; they are given in `context` and `label`. Excluded as non-text: running heads, "
            "page numbers, the closing slogan 'ਗੁਰਮਤਿ ਪ੍ਰਚਾਰ ਹਿੱਤ ਆਪ ਪੜ੍ਹੋ—ਹੋਰਨਾਂ ਨੂੰ ਪੜ੍ਹਾਓ' (back of the PDF) and the "
            "web edition's closing note on its source (recorded in the source record).",
            "Alignment: rm_spec.py lists, for every unit and clause, a verbatim anchor in each language; build "
            "checks that every anchor occurs exactly once in its unit and that the units tile both texts (the text "
            "between units consists only of headings: cleaning_stats.json 'excluded_between_units').",
            "The clause letters follow the English version (a, b, c ... = ੳ, ਅ, ੲ ...). Deviations: Art. IV.3 — the "
            "Punjabi (ੳ) contains both the Ardas text (English 3(a)) and the following instruction (English 3(b)), "
            "so English c–e = Punjabi (ਅ)–(ਸ); Art. VII — the English adds a translator's note on 'Hukam' (line "
            "VII.note, English only); Art. X — one Punjabi paragraph is split at its second sentence to match the "
            "two English paragraphs; Art. III/XXII — the Punjabi lists under the headings ਸ਼ਖ਼ਸੀ ਰਹਿਣੀ / ਪੰਥਕ ਰਹਿਣੀ "
            "align with the English lead-in sentences.",
        ],
        **ACQUIRED,
    }
    return meta, segs, stats


def _gm_lines(lines: list[dict]) -> list[dict]:
    return [{"ref": f"SGGS {ln['page']}:{ln['line']} {ln['id']}", "o": ln["text"]} for ln in lines]


def _sggs_range(lines: list[dict]) -> str:
    a, b = lines[0], lines[-1]
    return f"SGGS {a['page']}:{a['line']}" + ("" if (a["page"], a["line"]) == (b["page"], b["line"])
                                              else f"–{b['page']}:{b['line']}")


def _pages(p: list[int]) -> str:
    if not p:
        return ""
    return f"p. {p[0]}" if p[0] == p[-1] else f"pp. {p[0]}–{p[-1]}"


def japji() -> tuple[dict, list[dict], dict]:
    en = J.english_units()
    gm = J.gurmukhi_units()
    order = ["mul", "salok0"] + [f"{i:02d}" for i in range(1, 39)] + ["salok38"]
    segs = []
    n_notes = 0
    for key in order:
        sid = {"mul": "japji.00-mul", "salok0": "japji.00-salok", "salok38": "japji.38-salok"}.get(key, f"japji.{key}")
        if key == "mul":
            label, label_zh, conv = "Japji Sahib, Mūl Mantar", "《賈普吉》根本頌（Mūl Mantar）", "Japji, Mul Mantar"
        elif key == "salok0":
            label, label_zh, conv = ("Japji Sahib, title ‘Jap’ and opening salok (Ād sach)",
                                     "《賈普吉》標題「ਜਪੁ」與開篇頌偈（Ād sach）", "Japji, opening salok")
        elif key == "salok38":
            label, label_zh, conv = "Japji Sahib, closing salok", "《賈普吉》結尾頌偈（salok）", "Japji, closing salok"
        else:
            n = int(key)
            label, label_zh, conv = f"Japji Sahib, Pauṛī {n}", f"《賈普吉》第 {n} 段（pauṛī {n}）", f"Japji {n}"
        e = en[key]
        notes = list(e["notes"])
        note_pages = list(e["note_pages"])
        if key == "mul":   # Macauliffe's note on the title 'The Japji' is attached to the first segment
            notes = en["title"]["notes"] + notes
            note_pages = en["title"]["note_pages"] + note_pages
        seg = {
            "id": sid, "work": "japji", "label": label, "label_zh": label_zh,
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": conv, "sggs": _sggs_range(gm[key]),
                         "macauliffe": f"Macauliffe, The Sikh Religion I (1909), {_pages(e['pages'])}"},
            "group": "japji",
            "context": ["Sri Guru Granth Sahib", "Japji Sahib (Guru Nanak)"],
            "line_meta": {"o": {"role": "original", "lang": "pa", "source_id": "shabados-sggs"}},
            "lines": _gm_lines(gm[key]),
            "texts": [{"role": "translation", "lang": "en", "source_id": "ws-en-macauliffe-v1", "text": e["text"]}],
        }
        if notes:
            seg["commentaries"] = [{"interpreter_ref": "macauliffe", "source_id": "ws-en-macauliffe-v1", "lang": "en",
                                    "blocks": notes, "layer": "translation",
                                    "note": "Macauliffe's footnotes (1909), in order; book pages "
                                            + ", ".join(str(p) for p in note_pages)
                                            + (" (the first one is his note on the title 'The Japji')"
                                               if key == "mul" else "")}]
            n_notes += len(notes)
        if key == "salok38":
            seg["notes"] = ["Macauliffe's last footnote here states that this salok is generally believed to be "
                            "the composition of Guru Angad."]
        segs.append(seg)
    meta = {
        "id": "japji",
        "title_zh": "《賈普吉・薩希卜》（Japji Sahib）",
        "title_orig": "ਜਪੁ (ਜਪੁਜੀ ਸਾਹਿਬ)",
        "title_en": "Japji Sahib (Jap)",
        "collection": "sri-guru-granth-sahib",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "scripture",
        "authority_zh": "《古魯・格蘭特・薩希卜》（Sri Guru Granth Sahib，錫克教以之為永恆古魯的聖典）卷首第一篇（SGGS 1–8），"
                        "傳統歸於古魯那納克（Guru Nanak，1469–1539）；《錫克教行為準則》第 4 條列為每日晨課。卷首的"
                        "根本頌（Mūl Mantar）是錫克教最基本的信條。",
        "date_zh": "古魯那納克（16 世紀初）；1604 年由古魯阿爾瓊（Guru Arjan）編入《阿底・格蘭特》（Ādi Granth）。"
                   "英譯：Macauliffe 1909 年。",
        "languages": ["pa", "en"],
        "sources": ["shabados-sggs", "ws-en-macauliffe-v1"],
        "unitization_zh": "依原典結構：根本頌一段、標題「ਜਪੁ」與開篇頌偈一段、38 段 pauṛī 各一段、結尾頌偈一段，共 41 段。"
                          "古魯穆奇原文逐行保存（行號 SGGS 頁:行 + Shabad OS 行 id）；Macauliffe 英譯以段為單位，不逐行對齊。",
        "coverage": {"complete": True,
                     "scope_zh": "全篇：根本頌、開篇頌偈、第 1–38 段 pauṛī、結尾頌偈（原文 385 行與英譯全文、Macauliffe 腳註全部）",
                     "excluded_zh": None},
        "translation_note_zh": "古魯穆奇原文取自 Shabad OS 資料庫（依 SGPC《Shabadaarth》本，公有領域），只刪去資料庫附加的"
                               "停頓符號（vishraam）。英譯為 M. A. Macauliffe《The Sikh Religion》第 1 卷（1909，公有領域），"
                               "取英文維基文庫轉錄（CC BY-SA）；Macauliffe 的腳註（多為異譯與名詞解釋）存於 commentaries。"
                               "Macauliffe 以斜體標示自己補入的字，純文字無法保留斜體。中文由整理者依原文與英譯轉述。",
        "notes": [
            "Gurmukhi: Shabad OS Database, bani JAPJ (385 lines), primary content asset SSA2 (SGPC Shabadaarth). "
            "Cleaning: vishraam marks ';' ',' '.' removed (gurbani.py); nothing else.",
            "English: Wikisource Page: namespace, 'The Sikh Religion, its gurus, sacred writings and authors Vol 1.djvu' "
            "pages 291–313 (book pp. 195–217). Cleaning: <noinclude> headers/footers (page numbers, running heads) "
            "dropped; templates {{center}}/{{c}}/{{sc}}/{{larger block}} reduced to their text, {{nop}} dropped; "
            "italic/bold quote marks and <br> removed; footnotes (<ref>, and on pp. 200–201 the numbered paragraphs at "
            "the foot of the page) moved to `commentaries`, their reference marks removed; whitespace collapsed.",
            "Macauliffe's centred headings are not text: the title 'DIVINE SERVICES BY GURU NANAK AND OTHER GURUS / "
            "THE JAPJI', the pauri numerals I–XXXVIII and 'SLOK'. 'Repeat His Name' (his rendering of the title "
            "॥ ਜਪੁ ॥) and the refrain 'Hail ! Hail to Him,' are kept as text.",
            "Macauliffe translated the Japji as a whole and his lines do not correspond one-to-one with the Gurmukhi "
            "lines, so the English is stored per segment (texts[]), not per line.",
            f"{n_notes} footnotes of Macauliffe are stored as commentaries (interpreter 'macauliffe', layer translation; "
            "registry addition requested).",
        ],
        **ACQUIRED,
    }
    return meta, segs, {"segments": len(segs), "gurmukhi_lines": sum(len(s["lines"]) for s in segs),
                        "macauliffe_notes": n_notes}


def sukhmani() -> tuple[dict, list[dict], dict]:
    en, stats = S.english_units()
    hyph_log = stats.pop("hyphenation_log")
    gm = S.gurmukhi_units()
    segs = []
    n_notes = 0
    for a in range(1, 25):
        for p in ["0-salok"] + [str(i) for i in range(1, 9)]:
            key = f"{a:02d}.{p}"
            e, g = en[key], gm[key]
            if p == "0-salok":
                label = f"Sukhmani Sahib, Ashtapadi {a}, opening salok"
                label_zh = f"《蘇赫瑪尼》第 {a} 首八段頌（aṣṭapadī）前的頌偈（salok）"
                conv = f"Sukhmani {a}, salok"
            else:
                label = f"Sukhmani Sahib, Ashtapadi {a}, stanza {p}"
                label_zh = f"《蘇赫瑪尼》第 {a} 首八段頌（aṣṭapadī）第 {p} 段"
                conv = f"Sukhmani {a}.{p}"
            seg = {
                "id": f"sukhmani.{key}", "work": "sukhmani", "label": label, "label_zh": label_zh,
                "tradition": TRADITION, "system": SYSTEM,
                "locators": {"conventional": conv, "sggs": _sggs_range(g),
                             "macauliffe": f"Macauliffe, The Sikh Religion III (1909), {_pages(e['pages'])}"},
                "group": f"sukhmani.{a:02d}",
                "context": ["Sri Guru Granth Sahib", "Raag Gauri", "Gauri Sukhmani, Mahalla 5 (Guru Arjan)",
                            f"Ashtapadi {a}"],
                "line_meta": {"o": {"role": "original", "lang": "pa", "source_id": "shabados-sggs"}},
                "lines": _gm_lines(g),
                "texts": [{"role": "translation", "lang": "en", "source_id": "ia-macauliffe-v3-ocr", "text": e["text"]}],
            }
            notes = []
            if e["notes"]:
                pages = ", ".join(str(leaf - S.LEAF_OFFSET) for leaf, _, _ in e["notes"])
                seg["commentaries"] = [{"interpreter_ref": "macauliffe", "source_id": "ia-macauliffe-v3-ocr",
                                        "lang": "en", "blocks": [t for _, _, t in e["notes"]], "layer": "translation",
                                        "note": "Macauliffe's footnotes (1909), in order; book pages " + pages
                                                + (" (the first one is his note on the title 'Sukhmani')"
                                                   if key == "01.0-salok" else "")}]
                n_notes += len(e["notes"])
            if e.get("unplaced_notes"):
                notes.append("The OCR lost the reference mark of footnote(s) " + ", ".join(
                    str(k) for k in e["unplaced_notes"]) + " of this page; the note is attached to the first segment "
                    "with text on that page.")
            if key == "01.1":
                notes.append("Includes the Rahāu couplet (ਸੁਖਮਨੀ ਸੁਖ ਅੰਮ੍ਰਿਤ ਪ੍ਰਭ ਨਾਮੁ ...) that follows the first stanza.")
            if key == "01.0-salok":
                notes.append("Includes the composition heading ਗਉੜੀ ਸੁਖਮਨੀ ਮਃ ੫ ॥ and the invocation ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥.")
            if p == "1":
                notes.append("The Gurmukhi begins with the heading ਅਸਟਪਦੀ ॥.")
            if notes:
                seg["notes"] = notes
            segs.append(seg)
    numbered = sum(1 for k, u in en.items() if u.get("number_line"))
    meta = {
        "id": "sukhmani",
        "title_zh": "《蘇赫瑪尼・薩希卜》（Sukhmani Sahib，「心安之寶」）",
        "title_orig": "ਗਉੜੀ ਸੁਖਮਨੀ ਮਃ ੫ (ਸੁਖਮਨੀ ਸਾਹਿਬ)",
        "title_en": "Sukhmani Sahib (Gauri Sukhmani, Guru Arjan)",
        "collection": "sri-guru-granth-sahib",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "scripture",
        "authority_zh": "收於《古魯・格蘭特・薩希卜》Gauri 調（SGGS 262–296），古魯阿爾瓊（Guru Arjan，1563–1606）所作；"
                        "以默念神名（simran）、聖者團契（sādh sangat）、梵智者（brahm-giānī）、謙卑與服務為主題，"
                        "許多錫克教徒每日晨間誦讀。",
        "date_zh": "古魯阿爾瓊作（17 世紀初）；1604 年編入《阿底・格蘭特》。英譯：Macauliffe 1909 年。",
        "languages": ["pa", "en"],
        "sources": ["shabados-sggs", "ia-macauliffe-v3-ocr"],
        "unitization_zh": "全篇 24 首八段頌（aṣṭapadī），每首先有一則頌偈（salok），後接 8 段（pad）。每則頌偈一段、每個 pad "
                          "一段，共 216 段；第 1 首第 1 段後的「Rahāu」副歌併入該段，篇首標題與「ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥」併入第 1 "
                          "則頌偈。古魯穆奇原文逐行保存；Macauliffe 英譯以段為單位。",
        "coverage": {"complete": True,
                     "scope_zh": "全篇：24 則頌偈與 24×8 段（原文 2,027 行；Macauliffe 英譯全部 216 個單位與其腳註）",
                     "excluded_zh": None},
        "translation_note_zh": "古魯穆奇原文取自 Shabad OS 資料庫（依 SGPC《Shabadaarth》本），只刪去停頓符號。英譯為 Macauliffe"
                               "《The Sikh Religion》第 3 卷（1909，公有領域）；因無校對過的電子本，使用 Internet Archive 的 OCR "
                               "原樣文字，含少量 OCR 錯誤（例如以數字 0 代替呼格的 O），未作更正。中文由整理者依原文與英譯轉述。",
        "notes": [
            "Gurmukhi: Shabad OS Database, bani SKMI (2,027 lines), asset SSA2. Cleaning: vishraam marks removed.",
            "English: ABBYY OCR of IA thesikhreligio203macauoft, leaves 212–286. Cleaning: running heads (page "
            "number + title) and the footnote blocks at the foot of each page removed from the text; footnote "
            "reference marks (ABBYY superscripts, and one stand-alone '*') removed and the notes moved to "
            "`commentaries`; the headings 'SLOK n' / 'ASHTAPADI n' and the stanza numbers are structure, not text; "
            "line-break hyphenation undone as described in sukhmani.join_lines; lines joined with a space; whitespace "
            "collapsed. No OCR error was corrected.",
            f"Stanza boundaries: {numbered} of the 192 stanzas carry the printed stanza number as recognised by "
            "the OCR (digits, or the OCR variants i/I/l/D); for the stanzas whose number the OCR lost, "
            "sukhmani_spec.py gives the verbatim start of the first line (27 anchors, chosen by comparison with "
            "the Gurmukhi pads and the page images); build checks that every ashtapadi has a salok and stanzas 1–8.",
            f"Hyphenation: {stats.get('hyphen_removed', 0)} line-break hyphens removed, "
            f"{stats.get('hyphen_kept', 0)} kept as a compound hyphen ({stats.get('hyphen_from_witness', 0)} of them "
            "attested only by the second scan's OCR); see cleaning_stats.json.",
            f"Footnotes: {n_notes} of Macauliffe's footnotes are stored as commentaries (interpreter 'macauliffe'); "
            f"{stats.get('notes_without_marker', 0)} had no recognisable reference mark and are attached to the "
            "first segment on their page (noted on the segment).",
        ],
        **ACQUIRED,
    }
    st = {k: v for k, v in stats.items()}
    st["hyphenation_log"] = hyph_log
    st["segments"] = len(segs)
    st["gurmukhi_lines"] = sum(len(s["lines"]) for s in segs)
    st["macauliffe_notes"] = n_notes
    return meta, segs, st


# ============================================================================ main
def main() -> None:
    if "--fresh" in sys.argv:
        for wid in WORK_IDS:
            p = SEGMENTS / f"{wid}.json"
            tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", str(p)],
                                     capture_output=True).returncode == 0
            if tracked:
                raise SystemExit(f"--fresh refused: {p} is tracked by git")
            if p.exists():
                p.unlink()
    for src in sources():
        write_source(src)
    stats = {}
    for name, fn in (("rehat-maryada", rehat_maryada), ("japji", japji), ("sukhmani", sukhmani)):
        meta, segs, st = fn()
        write_work(meta, segs)
        stats[name] = st
        print(f"{name}: {len(segs)} segments")
    (HERE / "cleaning_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n",
                                              encoding="utf-8")


if __name__ == "__main__":
    main()
