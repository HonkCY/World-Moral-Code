"""Build the daoism group of World Moral Code (phase 3) from the cached downloads.

    python3 -I curation/phase3/acquire/daoism/fetch_all.py   # once: download / confirm the cache
    python3 -I curation/phase3/acquire/daoism/build.py       # deterministic: reads only .cache/sources/daoism/

Writes data/corpus/sources/<id>.json, data/corpus/works/<work>.json and data/corpus/segments/<work>.json for
the works daodejing, zhuangzi, ganying, yinzhiwen, gongguoge, liaofan.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import laozi  # noqa: E402
import liaofan  # noqa: E402
import shanshu  # noqa: E402
import zhuangzi  # noqa: E402
from cekb.corpus3 import write_source, write_work  # noqa: E402
from common import AGENT, CACHE, DATE, SCRIPT, concat_hash, sha256_file, ws_source  # noqa: E402

ST = "https://archive.sacred-texts.com/"

# ------------------------------------------------------------------------ sources
ZHUANGZI_PAGES = ["莊子"] + [f"莊子/{c}" for c in zhuangzi.CHAPTERS]
ZHUSHU_PAGES = ["南華真經註疏"] + [f"南華真經註疏/卷{zhuangzi.cn_num(j)}" for j in range(1, 36)]

SBE39_FILES = ["tao/sbe39/index.htm", "tao/sbe39/sbe39000.htm", "tao/sbe39/sbe39001.htm"] + \
    [f"tao/sbe39/sbe39{n:03d}.htm" for n in range(8, 89)] + [f"tao/sbe39/sbe39{n:03d}.htm" for n in range(122, 139)]
SBE40_FILES = ["tao/sbe40/index.htm", "tao/sbe40/sbe4000.htm"] + [f"tao/sbe40/sbe40{n:02d}.htm" for n in range(2, 19)]


def sources() -> list[dict]:
    out = [
        ws_source("ws-laozi-wangbi", "老子道德經注（王弼注）— 中文維基文庫「道德經 (王弼本)」",
                  ["道德經 (王弼本)"],
                  "王弼《老子道德經注》二卷，頁首題「華亭張氏原本／晉王弼注」（明張之象刻本系統）；頁內按語稱據《四部備要》本，"
                  "並附晁說之、熊克跋與陸德明《經典釋文・老子道經音義、德經音義》。頁面標 Textquality 75%。",
                  ["Used: the 81 chapters (經文 lines) and Wang Bi's notes ({{*|…}} small type). Not used: the two "
                   "colophons (晁說之跋、熊克跋) and Lu Deming's 經典釋文 phonetic glosses that follow the text.",
                   "Cross-checked (verify.py) against the zh.wikisource 四庫全書本 transcription of the same Wang Bi "
                   "edition (source record ws-laozi-skqs)."]),
        ws_source("ws-laozi-heshanggong", "老子河上公章句 — 中文維基文庫轉錄本（道經、德經兩頁）",
                  ["老子河上公章句", "老子河上公章句/上", "老子河上公章句/德經"],
                  "河上公《老子章句》八十一章（章名如「體道」「養身」）；頁面未註明底本與校勘。",
                  ["Base text (河上公本經文) and Heshang Gong's notes ({{*|…}}) are kept in the commentary records of "
                   "the daodejing segments (lemmata + base_text); the work's original text is the Wang Bi text."]),
        ws_source("ws-zhuangzi", "莊子（三十三篇）— 中文維基文庫主版本",
                  ZHUANGZI_PAGES,
                  "《莊子》郭象編次三十三篇（內篇七、外篇十五、雜篇十一），維基文庫主版本各篇標 Textquality 100%；底本未註明，"
                  "用字多舊字形（爲、眞、无），以 {{另|A|B}} 標一作之字。",
                  ["Paragraphs = blocks separated by blank lines in each chapter's wikitext."]),
        ws_source("ws-zhuangzi-zhushu", "南華真經註疏（郭象注、成玄英疏）— 中文維基文庫轉錄本（正統道藏本）",
                  ZHUSHU_PAGES,
                  "《南華真經註疏》三十五卷，郭象注、成玄英疏，頁首註明出自《正統道藏》；注以 {{*|〔注〕…}}、疏以 "
                  "{{annotation|〔疏〕…}} 標示，可清楚分開。",
                  ["Only Guo Xiang's notes (〔注〕/〔註〕) are used; Cheng Xuanying's sub-commentary (〔疏〕, 4,087 blocks) "
                   "is not used. The base text printed in this edition is used only to locate Guo Xiang's notes in the "
                   "main Wikisource text (difflib alignment).",
                   "One markup repair: in 卷八 the closing braces of a 郭象 note were typed after the following 疏 block; "
                   "the note is closed before that block (no character changed)."]),
        ws_source("ws-ganyingpian", "太上感應篇 — 中文維基文庫轉錄本", ["太上感應篇"],
                  "《太上感應篇》通行本全文（頁面未註明底本）。", []),
        ws_source("ws-yinzhiwen", "文昌帝君陰騭文 — 中文維基文庫轉錄本", ["文昌帝君陰騭文"],
                  "《文昌帝君陰騭文》通行本全文；頁面標 Textquality 75%，以 {{參|A|B}} 為少數字加通假注。", []),
        ws_source("ws-gongguoge", "太微仙君功過格 — 中文維基文庫轉錄本（正統道藏本）", ["太微仙君功過格"],
                  "《太微仙君功過格》（頁首註明出自《正統道藏》），又玄子序（署大定辛卯，1171）；頁面標 TextQuality 75%，"
                  "雙行小注以 {{*|…}} 標示。", []),
        ws_source("ws-liaofan-sixun", "了凡四訓 — 中文維基文庫轉錄本", ["了凡四訓"],
                  "袁黃（了凡）《了凡四訓》四篇（立命之學、改過之法、積善之方、謙德之效），現代標點本；底本未註明。", []),
        ws_source("ws-laozi-skqs", "老子道徳經（四庫全書本）— 中文維基文庫轉錄本（只作校對用）",
                  ["老子道徳經 (四庫全書本)"],
                  "《欽定四庫全書》子部《老子道徳經》二卷，魏王弼注（提要稱據張之象本錄出），無標點。",
                  ["Verification only: used by verify.py to check that no passage of the Wang Bi main text is missing; "
                   "no text from this source is stored in segments."]),
    ]
    st_files = SBE39_FILES + SBE40_FILES
    out.append({
        "id": "st-legge-sbe39-40",
        "title": "James Legge (tr.), The Texts of Taoism, Parts I–II (Sacred Books of the East 39–40, Oxford: Clarendon "
                 "Press, 1891) — Internet Sacred Text Archive transcription",
        "urls": [ST + "tao/sbe39/index.htm", ST + "tao/sbe40/index.htm", ST + "tao/sbe39/sbe39000.htm",
                 ST + "tao/sbe40/sbe4000.htm", ST + "cnote.htm", ST + "tos.htm"],
        "retrieved_at": DATE,
        "version": "SBE 39 and SBE 40 (1891); sacred-texts.com 'Scanned at sacred-texts 3/2001. J.B. Hare, redactor. "
                   "Reformatted July 2003' (title pages sbe39000.htm, sbe4000.htm); static pages of archive.sacred-texts.com",
        "sha256": {"concat(sha256 of the cached pages, in the order listed in notes)": concat_hash(
            [CACHE / "sacred-texts" / f for f in st_files])},
        "edition": "The Sacred Books of the East, ed. F. Max Müller, vol. 39 (The Tâo Teh King; The Writings of "
                   "Kwang-dze, Books I–XVII) and vol. 40 (Books XVIII–XXXIII; The Thâi-Shang Tractate of Actions and "
                   "their Retributions; appendices), Oxford: Clarendon Press, 1891",
        "translator": "James Legge", "language": "en",
        "license": "Translation published 1891: public domain. Transcription: 'This text is in the public domain. These "
                   "files may be used for any non-commercial purpose, provided this notice of attribution is left intact.' "
                   "(title pages sbe39000.htm / sbe4000.htm); site terms: tos.htm §5 (ISTA-produced texts: non-commercial "
                   "use with the attribution notice and a link back), cnote.htm.",
        "license_url": ST + "tos.htm",
        "redistributable": "non_commercial",
        "attribution": "James Legge (tr., 1891); Internet Sacred Text Archive (sacred-texts.com), J. B. Hare, redactor",
        "notes": [
            "Pages used, in hash order: " + ", ".join(st_files),
            "Used: the 81 chapters of the Tâo Teh King with Legge's notes printed after each chapter, the Corrigendum "
            "et addendum on the note to chapter XIV (sbe39001.htm), Kwang-dze Books I–XXXIII with Legge's footnotes, "
            "and the Thâi-Shang Tractate with its footnotes and marginal headings. Not used: Legge's Preface and "
            "Introduction, his introductory notices on each Book of Kwang-dze (sbe39089–121), Appendices I–VIII and the "
            "index.",
            "Chinese characters that the transcription reproduces as images (<IMG>) are omitted; they occur only in "
            "Legge's notes and footnotes, never in the translation text.",
            "Cross-checked (verify.py) for the Tâo Teh King against Project Gutenberg eBook #216 (independent ASCII "
            "transcription of the same translation; source record pg-legge-ttk-216).",
        ],
    })
    out.append({
        "id": "pg-legge-ttk-216",
        "title": "James Legge (tr.), The Tao Teh King, or the Tao and its Characteristics — Project Gutenberg eBook #216 "
                 "(only used for verification)",
        "urls": ["https://gutenberg.pglaf.org/2/1/216/216.txt", "https://www.gutenberg.org/ebooks/216"],
        "retrieved_at": DATE, "version": "Posting Date July 12, 2008 [EBook #216]; release February 1995; produced by Gregory Walker",
        "sha256": {"216.txt": sha256_file(CACHE / "gutenberg" / "216.txt")},
        "edition": "Plain-ASCII transcription (diacritics removed) of Legge's translation, without his notes",
        "translator": "James Legge", "language": "en",
        "license": "Public domain in the USA; Project Gutenberg License (header of 216.txt: 'This eBook is for the use of "
                   "anyone anywhere at no cost and with almost no restrictions whatsoever').",
        "license_url": "https://www.gutenberg.org/policy/license.html", "redistributable": "yes",
        "attribution": "Project Gutenberg (Gregory Walker)",
        "notes": ["Verification only (verify.py compares it word by word with the sacred-texts transcription); no text "
                  "from this source is stored in segments. Downloaded from the PGLAF mirror, as Project Gutenberg asks "
                  "automated clients to do."],
    })
    return out


# ------------------------------------------------------------------------ works
def reset_segments(wid: str) -> None:
    """write_work() carries over existing records with the same id unchanged (committed segments are
    immutable).  So that a re-run regenerates this group's uncommitted segments, the segments file is first
    reset to its git HEAD version, or removed when the work has never been committed."""
    import subprocess
    rel = f"data/corpus/segments/{wid}.json"
    path = ROOT / rel
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"], capture_output=True)
    if r.returncode == 0:
        path.write_bytes(r.stdout)
    elif path.exists():
        path.unlink()


def work(meta: dict, segs: list[dict]) -> None:
    base = {"tradition": "daoism", "layer": "primary_text", "acquired_by": AGENT, "acquired_at": DATE,
            "script": SCRIPT}
    base.update(meta)
    reset_segments(base["id"])
    write_work(base, segs)


def main() -> None:
    srcs = sources()
    for s in srcs:
        write_source(s)
    report = {}

    # --- Daodejing
    segs, st = laozi.segments()
    report["daodejing"] = st
    work({
        "id": "daodejing", "title_zh": "老子（道德經）", "title_orig": "老子道德經",
        "title_en": "Laozi (Daodejing; Legge: The Tâo Teh King)", "collection": "daoist-classics",
        "system": "daojia", "genre": "classic",
        "authority_zh": "道家根本經典，傳為老聃所作；漢以後亦為道教尊奉之《道德真經》。王弼注本是魏晉以後最通行的文本與義理詮釋系統；"
                        "河上公章句是以養生、治身治國解老的代表注本，為道教所重。",
        "date_zh": "成書約戰國中晚期（前 4–前 3 世紀；郭店楚簡節本約前 300 年）；王弼注成於曹魏正始年間（約 240 年代）；"
                   "河上公章句約成書於東漢；Legge 英譯 1891 年。",
        "languages": ["lzh", "en"],
        "sources": ["ws-laozi-wangbi", "ws-laozi-heshanggong", "st-legge-sbe39-40"],
        "unitization_zh": "依通行八十一章分章（王弼本；河上公本與 Legge 譯本章次相同），一章一段，編號 daodejing.01–81；"
                          "上篇（道經）1–37 章、下篇（德經）38–81 章記於 context。王弼注、河上公章句與 Legge 章後注分別存於 commentaries。",
        "coverage": {"complete": True,
                     "scope_zh": f"八十一章經文（王弼本）全收；王弼注 {st['wb_notes']} 則、河上公章句 {st['hsg_notes']} 則"
                                 "（含河上公本經文與章名）、Legge 英譯八十一章及其章後注全收。",
                     "excluded_zh": "王弼本頁面所附晁說之跋、熊克跋與陸德明《經典釋文・老子音義》不屬經文與王弼注，未收；"
                                    f"Legge 章後注中以圖片呈現的漢字（共 {st['legge_images']} 處）無法取得文字，已略去；"
                                    "Legge 的序言與導論未收。"},
        "translation_note_zh": "英譯為 James Legge, The Tâo Teh King（《東方聖書》第 39 冊，1891，公有領域），取自 sacred-texts.com "
                               "轉錄本（非商業使用條款）；英文保留 Legge 的段號（1. 2. …），只去掉每章開頭的章號（如「Ch. 1.」）。"
                               "Legge 的章後注另列為學術注釋層（james-legge）。中文轉述由整理者依原文與注釋撰寫。",
        "notes": [
            "Original text: zh.wikisource 道德經 (王弼本) (華亭張氏原本, Wang Bi), chapters 一章–八十一章.",
            "Cleaning (Chinese): wikitext {{*|…}} notes moved out of the text into commentaries (anchors = offsets in the "
            "chapter text); leading ':' indentation of note lines removed; -{…}- language-converter guards removed "
            "(content kept); all whitespace removed (the page has stray spaces inside a few notes); punctuation kept as "
            "transcribed (including the small-form ﹕﹗ of the page).",
            "Heshang Gong: each chapter's commentary record keeps the 河上公本 base text (base_text), the base-text "
            "phrase before each note (lemmata) and anchors computed with difflib (ratio of HSG to Wang Bi chapter text "
            f"{min(st['hsg_ratio'].values()):.2f}–{max(st['hsg_ratio'].values()):.2f}).",
            "Cleaning (English): sacred-texts HTML reduced to text; page-number anchors, '[paragraph continues]' "
            "markers and image tags removed; paragraphs split by page breaks re-joined; verse lines kept as separate "
            "lines; the chapter label at the start of each chapter ('Ch. 1.', '2.' …) removed; Legge's notes after "
            "each chapter (they begin with the image of Ho-shang Kung's chapter title) moved to commentaries.",
            "Verification: see verify.py output in the acquisition report (Wang Bi text vs 四庫全書本; Legge vs "
            "Project Gutenberg #216).",
        ],
    }, segs)

    # --- Zhuangzi
    segs, st = zhuangzi.segments()
    report["zhuangzi"] = st
    work({
        "id": "zhuangzi", "title_zh": "莊子（南華真經）", "title_orig": "莊子",
        "title_en": "Zhuangzi (Legge: The Writings of Kwang-dze)", "collection": "daoist-classics",
        "system": "daojia", "genre": "classic",
        "authority_zh": "道家經典，傳為莊周及其後學所作，郭象（約 252–312）刪定為三十三篇；唐天寶元年（742）尊為《南華真經》。"
                        "郭象注為現存最早的完整注本，亦是魏晉玄學的代表著作。",
        "date_zh": "內篇約戰國中期（前 4 世紀），外雜篇多為戰國晚期至西漢初；郭象注約西晉（3 世紀末–4 世紀初）；Legge 英譯 1891 年。",
        "languages": ["lzh", "en"],
        "sources": ["ws-zhuangzi", "ws-zhuangzi-zhushu", "st-legge-sbe39-40"],
        "unitization_zh": "依維基文庫主版本的段落：三十三篇各段為一單位，編號 zhuangzi.篇號.段號（如 zhuangzi.01.03），group 為該篇。"
                          f"英譯（Legge）較中文長數倍，{st['split_paragraphs']} 個段落的英譯超過約 4,000 字元，便在雙方都清楚對應的句首再切為 "
                          f".p01、.p02（、.p03），共 {st['units']} 單位。郭象注與 Legge 腳注存於 commentaries。",
        "coverage": {"complete": True,
                     "scope_zh": f"三十三篇全部 {st['paragraphs']} 段經文；Legge 英譯三十三篇全文逐段對齊；郭象注 {st['gx_notes']:,} 則全收；"
                                 f"Legge 腳注 {st['legge_footnotes']:,} 則全收。",
                     "excluded_zh": "成玄英疏（4,087 則）不在任務範圍，未收；Legge 對各篇的導論（SBE 39 pp. 127–163）未收；"
                                    f"Legge 腳注中以圖片呈現的漢字（{st['legge_fn_images']} 處）略去。"},
        "translation_note_zh": "英譯為 James Legge, The Writings of Kwang-dze（《東方聖書》第 39–40 冊，1891，公有領域），取自 sacred-texts.com "
                               "轉錄本（非商業使用條款）。Legge 的段落與中文段落以人工逐段比對對齊（對照表 zhuangzi_legge_align.json）；"
                               "少數幾處 Legge 的一句同時譯了兩段交界的文字，已在段落 notes 說明。中文轉述由整理者依原文與郭象注撰寫。",
        "notes": [
            "Original text: zh.wikisource 莊子 main version, 33 chapter pages (each tagged Textquality 100%).",
            "Cleaning (Chinese): {{另|A|B}} → A, the variant B kept in the segment's `variants` and notes; all "
            "whitespace removed; punctuation and bracketed editorial insertions such as （之德也，） kept as transcribed.",
            "Guo Xiang: notes taken from 南華真經註疏 (正統道藏本), 〔注〕/〔註〕 markers removed; placed in the main "
            "text by difflib alignment of the 註疏 base text with the Wikisource text (chapter ratios "
            f"{min(st['gx_ratio'].values()):.2f}–{max(st['gx_ratio'].values()):.2f}; for {st['gx_notes'] - st['gx_ctx_mismatch']} "
            f"of {st['gx_notes']} notes the three characters before the anchor agree in both texts, the rest differ "
            "mostly by variant forms such as 衆/眾, 僞/偽, 啓/啟). The 註疏 has few Guo Xiang notes on chapters 28–31 "
            f"(讓王 {st['gx_by_chapter'][28]}, 盜跖 {st['gx_by_chapter'][29]}, 說劍 {st['gx_by_chapter'][30]}, "
            f"漁父 {st['gx_by_chapter'][31]}).",
            "Cleaning (English): sacred-texts HTML reduced to text; page anchors, '[paragraph continues]' markers, "
            "footnote reference marks (and the non-breaking space before them) and image tags removed; paragraphs split "
            "by page breaks re-joined; Legge's paragraph numbers kept in the text; Legge's footnotes moved to "
            "commentaries with anchors.",
            "Alignment: curation/phase3/acquire/daoism/zhuangzi_legge_align.json (one English start snippet per Chinese "
            "paragraph, plus split points of the 24 long paragraphs); verified to occur exactly once and in order.",
        ],
    }, segs)

    # --- 太上感應篇
    segs, st = shanshu.ganying_segments()
    report["ganying"] = st
    work({
        "id": "ganying", "title_zh": "太上感應篇", "title_orig": "太上感應篇",
        "title_en": "Taishang Ganying Pian (Legge: The Thâi-Shang Tractate of Actions and their Retributions)",
        "collection": "daoist-morality-books", "system": "daojiao", "genre": "morality_book",
        "authority_zh": "託名太上老君所說的道教善書之首，宋代以後廣泛刊印流通，與《陰騭文》《覺世經》並稱三聖經；宣說司過之神依人善惡增減壽算。",
        "date_zh": "約北宋末至南宋初成書（最早見於南宋李昌齡傳本，約 12 世紀）；Legge 英譯 1891 年。",
        "languages": ["lzh", "en"],
        "sources": ["ws-ganyingpian", "st-legge-sbe39-40"],
        "unitization_zh": "依意群切分：總綱、司過之神、善行、善報各為一節；惡行條目以分號句為界，每節約 5–10 條（同類相從），"
                          "共 33 節，編號 ganying.01–33；不跨越轉錄本段落。Legge 英譯依各節起句切開對齊。",
        "coverage": {"complete": True, "scope_zh": "全文（維基文庫本十四段）與 Legge 英譯全文、腳注 28 則。",
                     "excluded_zh": None},
        "translation_note_zh": "英譯為 James Legge, The Thâi-Shang Tractate of Actions and their Retributions（《東方聖書》第 40 冊，1891，"
                               "公有領域），sacred-texts.com 轉錄本（非商業使用條款）；Legge 的旁注標題（如 The way of a bad man.）不入正文，"
                               "記於 context 與 notes。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Cleaning (Chinese): page wikitext inside <onlyinclude>; whitespace removed; the ellipsis '…' printed in "
            "the last list (無故殺龜打蛇…如是等罪) kept as transcribed.",
            "Cleaning (English): as for the other Legge texts; Legge's marginal headings (an HTML table beside the text) "
            "removed from the running text. Where Legge renders the end of one group and the start of the next in one "
            "sentence, the English is cut at the clause that begins the next group (e.g. 'this is what is called a good "
            "man', which renders 所謂善人).",
            "An alternative public-domain translation (D. T. Suzuki & P. Carus, 1906) exists on sacred-texts.com; it was "
            "not used (Legge is the assigned translation).",
        ],
    }, segs)

    # --- 文昌帝君陰騭文
    segs, st = shanshu.yinzhiwen_segments()
    report["yinzhiwen"] = st
    work({
        "id": "yinzhiwen", "title_zh": "文昌帝君陰騭文", "title_orig": "文昌帝君陰騭文",
        "title_en": "Wenchang dijun yinzhi wen (Tract of the Quiet Way / of Secret Merit)",
        "collection": "daoist-morality-books", "system": "daojiao", "genre": "morality_book",
        "authority_zh": "託名文昌帝君降筆的善書，與《太上感應篇》並為明清最流行的勸善書；勸人廣行「陰騭」（不為人知的善行），融合儒釋道三教。",
        "date_zh": "約宋元之際扶乩而成（一般認為不晚於元代，明代以後廣為流通）。",
        "languages": ["lzh"],
        "sources": ["ws-yinzhiwen"],
        "unitization_zh": "依意群切分：帝君自述、史例、德目、宗教與教化、濟貧、公平與公益、護生、各類戒條、處世、修路造橋、慎獨、總結，"
                          "共 13 節，編號 yinzhiwen.01–13；不跨越轉錄本段落。",
        "coverage": {"complete": True, "scope_zh": "全文（維基文庫本七段）。",
                     "excluded_zh": "《東方聖書》第 40 冊附錄沒有《陰騭文》的 Legge 譯本，故無英譯。"},
        "translation_note_zh": "無 Legge 英譯（SBE 40 附錄為《清靜經》《陰符經》《玉樞經》《日用經》等，未收《陰騭文》）。Suzuki 與 Carus 1906 年英譯"
                               "（公有領域，sacred-texts.com）所據底本與維基文庫本次序、文字不同（如略去于公、竇氏等史例），未納入。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Cleaning: text inside <onlyinclude>; -{于}- guard removed (content kept); {{參|A|B}} (editor's gloss on a "
            "character, e.g. 錫 通「賜」) → A, the gloss kept in the segment's `variants` and notes; whitespace removed.",
        ],
    }, segs)

    # --- 太微仙君功過格
    segs, st = shanshu.gongguoge_segments()
    report["gongguoge"] = st
    work({
        "id": "gongguoge", "title_zh": "太微仙君功過格", "title_orig": "太微仙君功過格",
        "title_en": "Ledger of Merit and Demerit of the Immortal Lord of Taiwei",
        "collection": "daoist-morality-books", "system": "daojiao", "genre": "morality_book",
        "authority_zh": "現存最早的功過格，收入《正統道藏》；又玄子自序稱夢中受於太微仙君。列功格三十六條、過律三十九條，"
                        "供修道者逐日自記功過、按月按年比對，是後世功過格（如雲谷授袁了凡者）的源頭。",
        "date_zh": "序署「大定辛卯」（金世宗大定十一年，1171）。",
        "languages": ["lzh"],
        "sources": ["ws-gongguoge"],
        "unitization_zh": "序、受持之法各一單位；功格四門、過律四門，一條一單位（編號 gongguoge.gong1.01 … gongguoge.guo4.06，"
                          "門內依轉錄本次序）。轉錄本把焚修門第一條斷成兩行（行末為逗號），合為一條；不軌門第一段含兩條（傳教法／注撰煙粉傳記），"
                          "分為兩條。原書雙行小注移入 commentaries。",
        "coverage": {"complete": True,
                     "scope_zh": "序、受持之法、功格四門（救濟、教典、焚修、用事）與過律四門（不仁、不善、不義、不軌）全部條文及小注。",
                     "excluded_zh": "書名與門類總目（只列各門條數）不另立單位，內容記於 gongguoge.fanli 的 notes。"
                                    "救濟門標十二條而轉錄本只有十一段（應有一段含兩條），依轉錄本分段，未依推測再切。"},
        "translation_note_zh": "無公有領域英譯；只收原文。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Cleaning: wikitext headings used as structure; small-type notes {{*|…}} moved to commentaries "
            f"({st['notes']} notes, interpreter 'youxuanzi' = the compiler's own notes, see report); whitespace removed.",
            "Item counts per gate (transcription paragraphs after the merge/split described in unitization_zh vs the "
            "count stated in the heading): " + "; ".join(f"{k} {a}/{b}" for k, (a, b) in st["items"].items()) + ".",
        ],
    }, segs)

    # --- 了凡四訓
    segs, st = liaofan.segments()
    report["liaofan"] = st
    work({
        "id": "liaofan", "title_zh": "了凡四訓", "title_orig": "了凡四訓",
        "title_en": "Liaofan's Four Lessons (Liaofan sixun)",
        "collection": "daoist-morality-books", "system": "daojiao", "genre": "morality_book",
        "authority_zh": "明袁黃（了凡，1533–1606）訓子之書，以自身「立命」經驗說明命運可由積善改過而轉；三教融合：受禪師雲谷之教、"
                        "用道教功過格與準提咒、引《易》《書》《孟子》等儒典。清代以後作為善書廣泛流通（亦為淨土佛教界大量助印）。"
                        "本計畫依任務分配歸入道教善書傳統（daojiao），閱讀時應注意其儒釋道合流的性質。",
        "date_zh": "約明萬曆年間（16 世紀末–17 世紀初）陸續寫成，袁黃自述時年六十九（約 1601）。",
        "languages": ["lzh"],
        "sources": ["ws-liaofan-sixun"],
        "unitization_zh": "依四篇（立命之學、改過之法、積善之方、謙德之效）及篇內子題（發心、工夫、效驗；積善十例、善之八辨、十種善行）"
                          "把相連的轉錄本段落合為意義完整的節，一節不跨篇或子題，共 41 節，編號 liaofan.篇.節（如 liaofan.3.08）。",
        "coverage": {"complete": True, "scope_zh": "四篇全文（轉錄本 119 段）。", "excluded_zh": None},
        "translation_note_zh": "無公有領域英譯；只收原文。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Syncretic character: Confucian (立命, 改過, 積善, 謙 from the Classics), Buddhist (禪師雲谷, 準提咒, 回向, 三輪體空) "
            "and Daoist (功過格, 符籙) elements; assigned to system daojiao by the coordinator.",
            "Cleaning: [[link|text]] → text (two links in 第一篇); whitespace removed; modern punctuation kept as "
            "transcribed.",
        ],
    }, segs)
    import json
    (CACHE / "build-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1, default=str),
                                              encoding="utf-8")
    for k, v in report.items():
        print(k, {a: b for a, b in v.items() if a not in ("hsg_ratio", "gx_ratio")})


if __name__ == "__main__":
    main()
