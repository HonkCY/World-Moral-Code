#!/usr/bin/env python3
"""Build the Four Books corpus (analects, mencius, daxue, zhongyong) from the cached Wikisource pages.

Run:  python3 -I curation/phase3/acquire/confucian-four-books/build.py [--dry-run]

Inputs (cache, see fetch.py):  .cache/sources/confucian-four-books/{pages,html}/*, fetch-log.json
Outputs: data/corpus/sources/{ws-zh-sishu-jizhu,ws-en-legge-analects,ws-en-legge-pinyin}.json
         data/corpus/works/{analects,mencius,daxue,zhongyong}.json
         data/corpus/segments/{analects,mencius,daxue,zhongyong}.json   (via cekb.corpus3.write_work)

Deterministic: the output depends only on the cached files and the tables in this file.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
HERE = ROOT / "curation" / "phase3" / "acquire" / "confucian-four-books"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import align  # noqa: E402
import wikiparse as wp  # noqa: E402
from cekb.corpus3 import write_source, write_work  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "confucian-four-books"
PAGES = CACHE / "pages"
HTML = CACHE / "html"
LOG = json.loads((CACHE / "fetch-log.json").read_text(encoding="utf-8"))

SRC_ZH = "ws-zh-sishu-jizhu"
SRC_LA = "ws-en-legge-analects"
SRC_LP = "ws-en-legge-pinyin"
ACQ_BY = "agent:claude-opus-5-5"
ACQ_AT = "2026-11-19"
SCRIPT = "curation/phase3/acquire/confucian-four-books/build.py"

TRAD = SYSTEM = "confucianism"
EXISTING = {"analects.02.05", "analects.02.06", "analects.02.07", "analects.02.08", "analects.14.36",
            "analects.15.23", "mencius.2A.06", "mencius.4A.17", "mencius.4A.26", "mencius.6A.10"}

# Size limits used to cut very long chapters into parts (corpus-check warns above 4,000 characters
# per text for CJK works; the acquisition guide targets <= ~1,500 characters of Classical Chinese).
EN_MAX = 3600
ORIG_MAX = 1200

# ------------------------------------------------------------------ corrections (all documented)
# 1. Zhu Xi notes that the Wikisource transcription leaves outside {{annotate}} (found because they
#    have no counterpart in the independent Chinese text on Legge's pages). They are wrapped in
#    {{annotate|…}} before parsing, i.e. moved from the main text to Zhu Xi's commentary.
LEAKS = {
    "zh-mengzi-05": ["陽虎，陽貨，魯季氏家臣也。天理人欲，不容並立。虎之言此，恐為仁之害於富也；孟子引之，恐為富之害於仁也。君子小人，每相反而已矣。"],
    "zh-mengzi-06": ["羨，延面反。通功易事，謂通人之功而交易其事。羨，余也。有餘，言無所貿易，而積於無用也。梓人匠人，木工也。輪人輿人，車工也。"],
    "zh-mengzi-08": ["已，猶太也。楊氏曰：「言聖人所為，本分之外，不加毫末。非孟子真知孔子，不能以是稱之。」"],
}
LEAK_SEGMENT = {"zh-mengzi-05": "3A3", "zh-mengzi-06": "3B4", "zh-mengzi-08": "4B10"}

# 2. Paragraphs of the transcription that continue the previous chapter (line breaks inside a
#    chapter); with the merges the chapter counts equal Zhu Xi's own counts (凡N章).
LUNYU_MERGE = ("謂：「柳下惠、少連",      # 微子 18.8 (逸民章) is split over two paragraphs
               "其在宗廟朝廷")             # 鄉黨 10.1: Zhu Xi's first 節 (此一節…) = Legge X.1
MENGZI_MERGE = ("孟子曰：「大匠不為拙工改廢繩墨",)   # 盡心上 7A41 (Mencius' answer to 公孫丑)

# 3. 鄉黨: the transcription prints Zhu Xi's 節 "寢不尸…" and "升車…" as one paragraph; Zhu Xi
#    closes the first with 此一節，記孔子容貌之變 and Legge numbers them X.16 / X.17.
LUNYU_SPLIT = {("寢不尸", "此一節，記孔子容貌之變")}

# 4. Legge paragraphs (pinyin pages) that translate the end of one Zhu Xi chapter and the beginning
#    of the next: the English is cut before these anchor sentences (verbatim substrings).
EN_SPLITS = {
    ("zhongyong", "子曰：「射有似乎君子"): ["The way of the superior man may be compared"],
    ("zhongyong", "自誠明，謂之性"): ["It is only he who is possessed of the most complete sincerity"],
    ("zhongyong", "誠者自成也，而道自道也"): ["Hence to entire sincerity there belongs ceaselessness."],
    ("zhongyong", "子曰：「吾說夏禮"): ["He who attains to the sovereignty of the kingdom"],
}

# ------------------------------------------------------------------ names
LUNYU_PIAN = ["學而", "為政", "八佾", "里仁", "公冶長", "雍也", "述而", "泰伯", "子罕", "鄉黨",
              "先進", "顏淵", "子路", "憲問", "衛靈公", "季氏", "陽貨", "微子", "子張", "堯曰"]
LUNYU_PIAN_EN = ["Xue er", "Wei zheng", "Ba yi", "Li ren", "Gongye Chang", "Yong ye", "Shu er", "Tai Bo",
                 "Zi han", "Xiang dang", "Xian jin", "Yan Yuan", "Zi Lu", "Xian wen", "Wei Ling Gong",
                 "Ji shi", "Yang Huo", "Wei Zi", "Zi Zhang", "Yao yue"]
MENGZI_PIAN = ["梁惠王", "公孫丑", "滕文公", "離婁", "萬章", "告子", "盡心"]
CN = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二", "十三", "十四", "十五",
      "十六", "十七", "十八", "十九", "二十"]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV",
         "XVI", "XVII", "XVIII", "XIX", "XX"]


def cn_num(n: int) -> str:
    if n <= 20:
        return CN[n - 1]
    tens, units = divmod(n, 10)
    return CN[tens - 1] + "十" + (CN[units - 1] if units else "")


def read(key: str) -> str:
    return (PAGES / f"{key}.wiki").read_text(encoding="utf-8")


def apply_leaks(key: str, text: str) -> str:
    for s in LEAKS.get(key, []):
        if text.count(s) != 1:
            raise SystemExit(f"leak fix for {key} does not match exactly once: {s[:20]}")
        text = text.replace(s, "{{annotate|" + s + "}}")
    return text


_PUNCT_SPLIT = re.compile(r"[「」『』，。？！：；、《》〈〉（）\s]+")


def incipit(text: str) -> str:
    """First clause of a passage (verbatim), used only to make labels recognisable."""
    chunks = [c for c in _PUNCT_SPLIT.split(text) if c]
    for c in chunks:
        if len(c) >= 4 and not (c.endswith("曰") and len(c) <= 6 and c is not chunks[-1]):
            return c if len(c) <= 10 else c[:10] + "…"
    return chunks[0] if chunks else text[:8]


def collation_note(note: str) -> str:
    return ("Collation note of the modern edition behind the Wikisource transcription (not by Zhu Xi; "
            "removed from the commentary text together with its marker): " + note)


ZHU_NOTE = {
    "analects": "朱熹《論語集注》夾注，依經文次序排列；朱熹所引程子、尹氏、范氏、謝氏等說保留在其注文內。",
    "mencius": "朱熹《孟子集注》夾注，依經文次序排列；朱熹所引趙岐（趙氏）、程子、尹氏等說保留在其注文內。",
    "daxue": "朱熹《大學章句》夾注，依經文次序排列。",
    "zhongyong": "朱熹《中庸章句》夾注，依經文次序排列。",
}


def zhu(blocks: list[str], work: str, note: str | None = None) -> dict:
    return {"interpreter_ref": "zhu-xi", "source_id": SRC_ZH, "lang": "lzh", "blocks": blocks,
            "layer": "tradition_commentary", "note": note or ZHU_NOTE[work]}


# ------------------------------------------------------------------ chapter helpers
def split_chapter(ch: dict, after_block: str) -> list[dict]:
    """Split a parsed 集注 chapter after the annotate block containing `after_block`."""
    pieces = ch["pieces"]
    k = next(i for i, (kind, t) in enumerate(pieces) if kind == "a" and after_block in t)
    out = []
    for part in (pieces[:k + 1], pieces[k + 1:]):
        out.append({"main": "".join(t for kind, t in part if kind == "m"),
                    "blocks": [t for kind, t in part if kind == "a"], "notes": [], "pieces": list(part)})
    out[0]["notes"] = list(ch["notes"])
    return out


def piece_bounds(pieces: list[tuple[str, str]]) -> tuple[list[tuple[int, int]], set[int]]:
    """For a chapter's pieces: [(end offset in main text, index of block)] for every annotate, and the
    set of main-text offsets at which an annotate follows (the 節 boundaries)."""
    pos, nblock, owner, bounds = 0, 0, [], set()
    for kind, t in pieces:
        if kind == "m":
            pos += len(t)
        else:
            owner.append((pos, nblock))
            bounds.add(pos)
            nblock += 1
    return owner, bounds


# ------------------------------------------------------------------ line building (pinyin pages)
OPENERS = "「『《〈（“‘"


def build_lines(chapters: list[dict], units: list[dict], monotone: bool, work: str) -> list[list[dict]]:
    """Distribute Legge units (Chinese paragraph + its English) over Zhu Xi chapters and cut every
    chapter's original text into lines that pair with the English paragraphs.

    Returns, per chapter, a list of {'o': original, 'en': English or None, 'unit': index}."""
    mains = [c["main"] for c in chapters]
    if monotone:
        mapping = align.monotone_map(mains, [u["zh"] for u in units])
    else:
        mapping = []
        nseg = [align.normalise(m)[0] for m in mains]
        for u in units:
            nu = align.normalise(u["zh"])[0]
            cov = [align.coverage(s, nu) for s in nseg]
            best = max(range(len(nseg)), key=lambda k: cov[k][0])
            mapping.append({"len": len(nu), "counts": {best: cov[best][0]},
                            "ranges": {best: [cov[best][1], cov[best][2]]}, "best": best,
                            "matched": cov[best][0]})
    per_chapter: list[list[dict]] = [[] for _ in chapters]
    for ui, (u, m) in enumerate(zip(units, mapping)):
        targets = sorted(k for k, n in m["counts"].items() if n >= 3 or k == m["best"])
        if not targets or m["best"] is None:
            raise SystemExit(f"{work}: Legge paragraph without a match: {u['zh'][:30]}")
        en = " ".join(u["en"])
        if len(targets) > 1:
            anchors = next((a for (w, key), a in EN_SPLITS.items() if w == work and u["zh"].startswith(key)), None)
            if not anchors or len(anchors) != len(targets) - 1:
                raise SystemExit(f"{work}: Legge paragraph spans chapters {targets} but no English split is "
                                 f"configured: {u['zh'][:30]}")
            parts, rest = [], en
            for a in anchors:
                if rest.count(a) != 1:
                    raise SystemExit(f"{work}: English split anchor not unique: {a}")
                i = rest.index(a)
                parts.append(rest[:i].strip())
                rest = rest[i:]
            parts.append(rest.strip())
        else:
            parts = [en]
        for k, part in zip(targets, parts):
            per_chapter[k].append({"unit": ui, "start": m["ranges"][k][0], "end": m["ranges"][k][1],
                                   "en": part or None})
    out = []
    for c, ch in enumerate(chapters):
        entries = sorted(per_chapter[c], key=lambda e: e["start"])
        main = ch["main"]
        nmain, idx = align.normalise(main)
        cuts = [0]
        for e in entries[1:]:
            cut_n = max(e["start"], 0)
            raw = idx[cut_n] if cut_n < len(idx) else len(main)
            while raw > cuts[-1] and main[raw - 1] in OPENERS:
                raw -= 1
            if raw <= cuts[-1]:
                raise SystemExit(f"{work}: non-increasing line cut in chapter {c + 1}")
            cuts.append(raw)
        cuts.append(len(main))
        lines = []
        if not entries:
            lines.append({"o": main, "en": None, "unit": None})
        for i, e in enumerate(entries):
            lines.append({"o": main[cuts[i]:cuts[i + 1]], "en": e["en"], "unit": e["unit"]})
        assert "".join(ln["o"] for ln in lines) == main
        out.append(lines)
    return out


def plan_parts(lines: list[dict], pieces: list[tuple[str, str]], force_whole: bool) -> list[list[int]]:
    """Group line indices into parts when a chapter is too long (balanced, minimal number of parts,
    cutting only where a line boundary coincides with the end of a Zhu Xi note)."""
    total_o = sum(len(ln["o"]) for ln in lines)
    total_en = sum(len(ln["en"] or "") for ln in lines)
    if force_whole or (total_o <= ORIG_MAX and total_en <= EN_MAX):
        return [list(range(len(lines)))]
    _, bounds = piece_bounds(pieces)
    pos, valid = 0, []
    for i, ln in enumerate(lines[:-1]):
        pos += len(ln["o"])
        if pos in bounds:
            valid.append(i + 1)           # a part may start at line i+1
    # units between valid cuts
    starts = [0] + valid
    units = [list(range(a, b)) for a, b in zip(starts, starts[1:] + [len(lines)])]
    so = [sum(len(lines[i]["o"]) for i in u) for u in units]
    se = [sum(len(lines[i]["en"] or "") for i in u) for u in units]

    def cost(a: int, b: int) -> float:
        return max(sum(so[a:b]) / ORIG_MAX, sum(se[a:b]) / EN_MAX)

    n = len(units)
    best_k, best = None, None
    for k in range(1, n + 1):
        # DP: minimal possible max-cost with k groups
        INF = float("inf")
        dp = [[INF] * (n + 1) for _ in range(k + 1)]
        arg = [[0] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0.0
        for g in range(1, k + 1):
            for j in range(1, n + 1):
                for i in range(g - 1, j):
                    v = max(dp[g - 1][i], cost(i, j))
                    if v < dp[g][j]:
                        dp[g][j], arg[g][j] = v, i
        if dp[k][n] <= 1.0 or k == n:
            best_k, j, groups = k, n, []
            for g in range(k, 0, -1):
                i = arg[g][j]
                groups.append(list(range(i, j)))
                j = i
            best = [sum((units[u] for u in grp), []) for grp in reversed(groups)]
            break
    return best


# ------------------------------------------------------------------ sources
def page_record(key: str) -> dict:
    e = LOG[key]
    rec = {"key": key, "title": e["title"], "url": e["url"], "retrieved_at": e["retrieved_at"],
           "sha256": e["sha256"], "bytes": e["bytes"]}
    if e.get("origin", "").startswith("copied"):
        rec["origin"] = e["origin"]
    h = HTML / f"{key}.html"
    if h.exists():
        s = h.read_text(encoding="utf-8")
        m = re.search(r'"wgRevisionId":(\d+)', s)
        rec["revision"] = int(m.group(1)) if m else None
        m = re.search(r'id="footer-info-lastmod"[^>]*>(.*?)</li>', s, re.S)
        rec["last_edited"] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else None
    return rec


def combined_hash(keys: list[str]) -> str:
    h = hashlib.sha256()
    for k in keys:
        h.update((PAGES / f"{k}.wiki").read_bytes())
    return h.hexdigest()


ZH_KEYS = [f"zh-lunyu-{i:02d}" for i in range(1, 11)] + [f"zh-mengzi-{i:02d}" for i in range(1, 15)] + \
          ["zh-daxue", "zh-zhongyong"]
LA_KEYS = [f"en-analects-{i:02d}" for i in range(1, 21)]
LP_KEYS = ["en-daxue", "en-zhongyong"] + [f"en-mencius-{i:02d}" for i in range(1, 15)]


def build_sources(dry: bool) -> None:
    common_notes = [
        "Fetched as raw wikitext through the article path https://<host>/wiki/<title>?action=raw (robots.txt "
        "disallows /w/ and /api/ for generic bots; article paths are open to low-speed bots), >= 1.5 s between "
        "requests; revision ids and last-edit dates were read from the rendered article page fetched once.",
        "sha256 values are per cached page file; `combined_sha256` is the hash of the concatenation of the page "
        "files in the order of `pages`.",
    ]
    zh = {
        "id": SRC_ZH,
        "title": "朱熹《四書章句集註》（論語集注、孟子集注、大學章句、中庸章句），中文維基文庫轉錄本",
        "urls": ["https://zh.wikisource.org/wiki/四書章句集註"] + [LOG[k]["url"] for k in ZH_KEYS],
        "retrieved_at": "2026-11-17 (6 pages, phase-1 snapshots) / 2026-11-19 (20 pages)",
        "version": "zh.wikisource page revisions listed in `pages` (all last edited before 2026-11-17)",
        "sha256": {f"{k}.wiki": LOG[k]["sha256"] for k in ZH_KEYS},
        "combined_sha256": combined_hash(ZH_KEYS),
        "edition": "Wikisource transcription of Zhu Xi, Sishu zhangju jizhu; base edition not named on the pages. "
                   "Its collation notes (據清仿宋大字本改; 吳英…定本辨, 本書附錄) match the modern punctuated edition "
                   "of Zhonghua shuju (新編諸子集成, 1983).",
        "translator": None,
        "language": "lzh",
        "license": "Classical text and Zhu Xi's commentary: public domain (Zhu Xi d. 1200; pages tagged {{PD-old}}). "
                   "Wikisource transcription: CC BY-SA 4.0 (site footer).",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.zh",
        "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors, 《四書章句集註》; CC BY-SA 4.0",
        "pages": [page_record(k) for k in ZH_KEYS],
        "notes": common_notes + [
            "6 pages (論語集注卷一/七/八, 孟子集注卷三/七/十一) are the phase-1 snapshots of 2026-11-17 "
            "(data/corpus/snapshots/ws-*-jizhu-*.wiki, same sha256); their current revisions were last edited "
            "before that date, so the snapshots are the current text.",
            "Punctuation and the modern collation notes come from the (unnamed) modern edition behind the "
            "transcription; collation notes are kept out of the commentary and recorded in segment notes.",
            "Transcription defects found and corrected in the build (documented per segment): three Zhu Xi notes "
            "not marked as {{annotate}} (孟子 3A3, 3B4, 4B10); two chapters split over two paragraphs (論語 18.8, "
            "孟子 7A41); 鄉黨 paragraphs that do not follow Zhu Xi's 節 (10.1, 10.16–17).",
            "Prefatory pages 大學章句序, 中庸章句序 (transcription incomplete: it stops at 「…則道心之謂也」), "
            "論語序說, 讀論語孟子法, 孟子序說 were cached but are not part of these four works.",
        ],
    }
    la = {
        "id": SRC_LA,
        "title": "James Legge, Confucian Analects (The Chinese Classics, vol. I), English Wikisource text, Books I–XX",
        "urls": ["https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects"] +
                [LOG[k]["url"] for k in LA_KEYS],
        "retrieved_at": "2026-11-17 (Books II, XIV, XV, phase-1 snapshots) / 2026-11-19 (17 books)",
        "version": "en.wikisource page revisions listed in `pages`",
        "sha256": {f"{k}.wiki": LOG[k]["sha256"] for k in LA_KEYS},
        "combined_sha256": combined_hash(LA_KEYS),
        "edition": "James Legge, The Chinese Classics vol. I (1861; 2nd ed. Oxford: Clarendon Press, 1893), "
                   "Confucian Analects; Wikisource pages without scan backing (marked 'migrate to' the 1893 djvu index)",
        "translator": "James Legge",
        "language": "en",
        "license": "Translation public domain (Legge d. 1897; {{translation license|original=pd-old|translation=pd-old}} "
                   "on the work's index page). Wikisource transcription: CC BY-SA 4.0 (site footer).",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "James Legge (trans.); English Wikisource contributors; CC BY-SA 4.0",
        "pages": [page_record(k) for k in LA_KEYS],
        "notes": common_notes + [
            "Legge's romanisation is kept but printed without his diacritics (e.g. 'Mang I', 'Tsze-hsia').",
            "Only Legge's translation is used; his Chinese text on these pages served only to align chapters, and "
            "his notes are not on these pages. A scan-backed 1893 transcription exists only for Book I "
            "('Confucian Analects/Book 1') and was not used.",
            "Page defects: Book II heads two consecutive chapters 'Chapter XVII' (the second is XVIII); Book VII "
            "heading XVII lacks its period.",
        ],
    }
    lp = {
        "id": SRC_LP,
        "title": "James Legge, The Great Learning, The Doctrine of the Mean (vol. I) and The Works of Mencius "
                 "(vol. II), English Wikisource texts with pinyin-modernised names",
        "urls": [LOG[k]["url"] for k in LP_KEYS] +
                ["https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_2/The_Works_of_Mencius"],
        "retrieved_at": "2026-11-17 (Mencius chapter03/07/11, phase-1 snapshots) / 2026-11-19 (13 pages)",
        "version": "en.wikisource page revisions listed in `pages`",
        "sha256": {f"{k}.wiki": LOG[k]["sha256"] for k in LP_KEYS},
        "combined_sha256": combined_hash(LP_KEYS),
        "edition": "Legge's translations (The Chinese Classics vol. I 1861/1893; vol. II 1861/1895) as bilingual "
                   "Wikisource pages without scan backing; the digital source is not named on the pages",
        "translator": "James Legge",
        "language": "en",
        "license": "Translation public domain (Legge d. 1897; {{translation license|original=pd-old|translation=pd-old}}). "
                   "Wikisource text: CC BY-SA 4.0 (site footer).",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "James Legge (trans.); English Wikisource contributors; CC BY-SA 4.0",
        "pages": [page_record(k) for k in LP_KEYS],
        "notes": common_notes + [
            "NOT a faithful transcription of Legge's printed text in one respect: proper names are converted to "
            "pinyin ('Gong Sun Chou', 'Guan Zhong', 'Zhong-ni' / 'Zhong Ni', 'Zi-lu'), whereas Legge's Analects "
            "pages on the same site keep his spellings ('Kwan Chung', 'Chung-ni', 'Tsze-lu'); the conversion is "
            "not always consistent (both 'zhong' and 'chung' in Mencius 6A10). Quote the English as "
            "'Legge (Wikisource, names modernised)'.",
            "The pages carry their own Chinese text (paragraph by paragraph); it was used only to align Legge's "
            "paragraphs with Zhu Xi's chapters and is not stored.",
            "The Great Learning page follows the old (Liji) order of the text, not Zhu Xi's rearrangement; "
            "paragraphs were re-assigned to Zhu Xi's chapters by their Chinese text. It has no English for "
            "傳五章 「此謂知本，此謂知之至也」 (the Chinese is printed at the end of the 經 paragraph, the "
            "English is not).",
            "Four paragraphs of The Doctrine of the Mean straddle Zhu Xi's chapter boundaries (14/15, 21/22, "
            "25/26, 28/29); their English was cut at the sentence that begins the next chapter.",
        ],
    }
    for s in (zh, la, lp):
        if dry:
            print("source", s["id"], len(s["pages"]), "pages")
        else:
            write_source(s)


# ------------------------------------------------------------------ Analects
def build_analects(dry: bool) -> tuple[list[dict], dict]:
    pians = []
    for k in range(1, 11):
        pians += wp.parse_jizhu_book(read(f"zh-lunyu-{k:02d}"), LUNYU_MERGE)
    assert [p["title"] for p in pians] == [f"{n}第{cn_num(i + 1)}" for i, n in enumerate(LUNYU_PIAN)], \
        [p["title"] for p in pians]
    segs, report = [], {"chapters": 0, "legge_label_fixes": []}
    for b, pian in enumerate(pians, 1):
        chapters = []
        for ch in pian["chapters"]:
            sp = next((s for s in LUNYU_SPLIT if ch["main"].startswith(s[0])), None)
            chapters += split_chapter(ch, sp[1]) if sp else [ch]
        zc, ec = wp.parse_legge_analects(read(f"en-analects-{b:02d}"))
        if not (len(zc) == len(ec) == len(chapters)):
            raise SystemExit(f"Analects book {b}: zhu {len(chapters)} legge-zh {len(zc)} legge-en {len(ec)}")
        res = align.assign([c["main"] for c in chapters], [z["zh"] for z in zc])
        for i, r in enumerate(res):
            if r["best"] != i or r["best_cov"] < 0.8:
                raise SystemExit(f"Analects {b}.{i + 1}: Legge chapter does not align ({r['best']}, {r['best_cov']:.2f})")
        pname = LUNYU_PIAN[b - 1]
        for j, (ch, en) in enumerate(zip(chapters, ec), 1):
            sid = f"analects.{b:02d}.{j:02d}"
            notes = [collation_note(n) for n in ch["notes"]]
            if en["n"] != j:
                notes.append(f"Legge's chapter heading on the Wikisource page reads 'Chapter {en['roman']}'; by "
                             f"position this is chapter {ROMAN[b - 1]}.{j} (heading error on the page).")
                report["legge_label_fixes"].append(sid)
            loc = {"conventional": f"{b}.{j}", "zhuxi": f"論語集注卷{cn_num((b + 1) // 2)}・{pname}第{cn_num(b)}・第{j}章",
                   "legge": f"{ROMAN[b - 1]}.{j}"}
            if b == 10:
                loc["zhuxi"] = ("論語集注卷五・鄉黨第十（朱熹：舊說凡一章，今分為十七節）・"
                                + (f"第{j}節" if j < 14 else ("「入太廟每事問」重出，朱熹不計節" if j == 14 else f"第{j - 1}節")))
            inc = incipit(ch["main"])
            seg = {"id": sid, "work": "analects",
                   "label": f"論語・{pname} {b}.{j}「{inc}」",
                   "label_zh": f"《論語・{pname}第{cn_num(b)}》第{j}{'段' if b == 10 else '章'}「{inc}」",
                   "tradition": TRAD, "system": SYSTEM, "locators": loc,
                   "group": f"analects.{b:02d}", "context": ["論語", f"{pname}第{cn_num(b)}"],
                   "texts": [{"role": "original", "lang": "lzh", "source_id": SRC_ZH, "text": ch["main"]},
                             {"role": "translation", "lang": "en", "source_id": SRC_LA, "text": en["en"]}]}
            comm = []
            if j == 1:
                comm.append(zhu(pian["intro"], "analects",
                                f"朱熹篇題注：論《{pname}》全篇，原書置於本篇第一章之前。"))
                notes += [collation_note(n) for n in pian["intro_notes"]]
            if ch["blocks"]:
                comm.append(zhu(ch["blocks"], "analects"))
            if comm:
                seg["commentaries"] = comm
            if b == 18 and j == 8:
                notes.append("Markup correction: the transcription prints this chapter as two paragraphs (break after "
                             "Zhu Xi's note 「與，平聲。」); joined, as Zhu Xi counts 11 chapters in 微子.")
            if b == 10 and j == 1:
                notes.append("鄉黨: the transcription prints 「孔子於鄉黨…」 and 「其在宗廟朝廷…」 as two paragraphs; Zhu Xi "
                             "closes the pair with 「此一節，記孔子在鄉黨、宗廟、朝廷言貌之不同」 and Legge numbers it X.1, "
                             "so they form one unit.")
            if b == 10 and j in (16, 17):
                notes.append("鄉黨: the transcription prints 「寢不尸…」 and 「升車…」 as one paragraph; Zhu Xi closes each "
                             "with its own 「此一節…」 note and Legge numbers them X.16 and X.17, so they are separate units.")
            if b == 10 and j == 14:
                notes.append("Zhu Xi: 「重出。」 — duplicate of 八佾 3.15; not counted among his 17 節 of 鄉黨.")
            if notes:
                seg["notes"] = notes
            segs.append(seg)
            report["chapters"] += 1
    return segs, report


# ------------------------------------------------------------------ Mencius
def mencius_segments(k: int, pian: dict, units: list[dict], title: dict, report: dict) -> list[dict]:
    book, half = (k + 1) // 2, "A" if k % 2 else "B"
    pname = MENGZI_PIAN[book - 1]
    pfull = f"{pname}章句{'上' if half == 'A' else '下'}"
    chapters = pian["chapters"]
    lines = build_lines(chapters, units, monotone=True, work="mencius")
    out = []
    for j, (ch, lns) in enumerate(zip(chapters, lines), 1):
        cid = f"mencius.{book}{half}.{j:02d}"
        conv = f"{book}{half}{j}"
        nm = len(align.normalise(ch["main"])[0])
        covered = sum(len(align.normalise(ln["o"])[0]) for ln in lns if ln["en"])
        if covered < nm:
            report.setdefault("lines_without_english", []).append((cid, nm - covered))
        parts = plan_parts(lns, ch["pieces"], force_whole=cid in EXISTING)
        owner, _ = piece_bounds(ch["pieces"])
        offsets, pos = [], 0
        for ln in lns:
            offsets.append(pos)
            pos += len(ln["o"])
        for pi, idxs in enumerate(parts, 1):
            sid = cid if len(parts) == 1 else f"{cid}.p{pi:02d}"
            lo, hi = offsets[idxs[0]], offsets[idxs[-1]] + len(lns[idxs[-1]]["o"])
            blocks = [ch["blocks"][b] for (p, b) in owner if (lo < p <= hi) or (pi == 1 and p == 0)]
            text_o = "".join(lns[i]["o"] for i in idxs)
            inc = incipit(text_o)
            part_zh = f"（分段 {pi}/{len(parts)}）" if len(parts) > 1 else ""
            part_en = f" (part {pi}/{len(parts)})" if len(parts) > 1 else ""
            seg = {"id": sid, "work": "mencius",
                   "label": f"孟子・{pname}{'上' if half == 'A' else '下'} {conv}{part_en}「{inc}」",
                   "label_zh": f"《孟子・{pfull}》第{j}章{part_zh}「{inc}」",
                   "tradition": TRAD, "system": SYSTEM,
                   "locators": {"conventional": conv, "zhuxi": f"孟子集注卷{cn_num(k)}・{pfull}・第{j}章",
                                "lines": f"{conv}:{idxs[0] + 1}" + (f"–{conv}:{idxs[-1] + 1}" if len(idxs) > 1 else "")},
                   "group": cid if len(parts) > 1 else f"mencius.{book}{half}",
                   "context": ["孟子", pfull],
                   "line_meta": {"o": {"role": "original", "lang": "lzh", "source_id": SRC_ZH},
                                 "en": {"role": "translation", "lang": "en", "source_id": SRC_LP}},
                   "lines": []}
            if len(parts) > 1:
                seg["locators"]["part"] = f"{pi}/{len(parts)}"
            for i in idxs:
                ln = {"ref": f"{conv}:{i + 1}", "o": lns[i]["o"]}
                if lns[i]["en"]:
                    ln["en"] = lns[i]["en"]
                seg["lines"].append(ln)
            comm = []
            if j == 1 and pi == 1:
                comm.append(zhu(pian["intro"], "mencius", f"朱熹篇題注：論《{pfull}》全篇，原書置於本篇第一章之前。"))
            if blocks:
                comm.append(zhu(blocks, "mencius"))
            if comm:
                seg["commentaries"] = comm
            notes = [collation_note(n) for n in ch["notes"]] if pi == 1 else []
            if j == 1 and pi == 1:
                notes += [collation_note(n) for n in pian["intro_notes"]]
            key = f"zh-mengzi-{k:02d}"
            if LEAK_SEGMENT.get(key) == conv:
                notes.append("Markup correction: in the Wikisource transcription Zhu Xi's note 「" + LEAKS[key][0][:12]
                             + "…」 is not marked as commentary ({{annotate}} missing) and stood inside the text of "
                             "Mencius; it is absent from the independent Chinese text on Legge's page and is stored "
                             "here as a Zhu Xi commentary block.")
            if conv == "7A41" and pi == 1:
                notes.append("Markup correction: the transcription prints Gongsun Chou's question and Mencius' answer "
                             "(「孟子曰：大匠不為拙工改廢繩墨…」) as two paragraphs; joined, as Zhu Xi counts 46 "
                             "chapters in 盡心上.")
            if len(parts) > 1:
                notes.append(f"Long chapter cut into {len(parts)} parts at boundaries where a Legge paragraph ends "
                             "together with one of Zhu Xi's notes; Zhu Xi's notes go with the part they follow.")
            if notes:
                seg["notes"] = notes
            out.append(seg)
    return out


def build_mencius(dry: bool) -> tuple[list[dict], dict]:
    segs, report = [], {"chapters": 0}
    for k in range(1, 15):
        raw = apply_leaks(f"zh-mengzi-{k:02d}", read(f"zh-mengzi-{k:02d}"))
        pians = wp.parse_jizhu_book(raw, MENGZI_MERGE)
        assert len(pians) == 1
        pian = pians[0]
        book, half = (k + 1) // 2, "上" if k % 2 else "下"
        assert pian["title"] == f"{MENGZI_PIAN[book - 1]}章句{half}", pian["title"]
        stated = re.search(r"凡([一二三四五六七八九十]+)章", " ".join(pian["intro"]))
        assert stated and wp.cn_number(stated.group(1)) == len(pian["chapters"]), (k, len(pian["chapters"]))
        pairs = wp.parse_legge_bilingual(read(f"en-mencius-{k:02d}"))
        title, units = pairs[0], pairs[1:]
        segs += mencius_segments(k, pian, units, title, report)
        report["chapters"] += len(pian["chapters"])
        legge_zh.append("\n".join(u["zh"] for u in units))
    report["suspect_readings"] = suspect_notes(segs, "\n".join(legge_zh))
    return segs, report


# Probable transcription errors of the 集注 page, found by comparing its main text with the
# independent Chinese text on Legge's Wikisource pages (verify.py --diffs lists every difference).
# They are NOT corrected (verbatim rule); the segment gets a note quoting both pages. The second
# string is checked against Legge's page and the note quotes that page's actual characters.
SUSPECT = [
    ("袂諸西方", "決諸西方"),
    ("明日出弔於东郭氏，公孙丑曰:", "明日出弔於東郭氏公孫丑曰"),
    ("丈失生而願為之有室", "丈夫生而願為之有室"),
    ("末聞以割烹也", "未聞以割烹也"),
    ("君士語人曰", "尹士語人曰"),
    ("如急去，君誰與守", "如伋去君誰與守"),
    ("孔子悅於魯衛", "孔子不悅於魯衛"),
    ("其始播百榖", "其始播百穀"),
    ("谷祿不平", "穀祿不平"),
    ("余夫二十五畝", "餘夫二十五畝"),
    ("周余黎民", "周餘黎民"),
    ("郁陶思君爾", "鬱陶思君爾"),
    ("吾為之范我馳驅", "吾為之範我馳驅"),
    ("旱干水溢", "旱乾水溢"),
    ("雖有智能，不如乘勢", "雖有智慧不如乘勢"),
]
legge_zh: list[str] = []


def _original(seg: dict) -> str:
    if "lines" in seg:
        return "".join(ln["o"] for ln in seg["lines"])
    return next(t["text"] for t in seg["texts"] if t["role"] == "original")


def suspect_notes(segs: list[dict], legge_text: str) -> int:
    nL, idx = align.normalise(legge_text)
    for ours, theirs in SUSPECT:
        hits = [s for s in segs if ours in _original(s)]
        if len(hits) != 1:
            raise SystemExit(f"suspect reading {ours} found in {len(hits)} segments")
        if hits[0]["id"] in EXISTING:
            raise SystemExit(f"suspect reading {ours} is in an immutable phase-1 segment")
        nt = align.normalise(theirs)[0]
        k = nL.find(nt)
        if k < 0 or nL.find(nt, k + 1) >= 0:
            raise SystemExit(f"Legge reading {theirs} not found exactly once on Legge's pages")
        actual = legge_text[idx[k]:idx[k + len(nt) - 1] + 1]
        hits[0].setdefault("notes", []).append(
            f"Probable transcription error of the Wikisource 集注 page, not corrected: this text has 「{ours}」; "
            f"the Chinese text on Legge's Wikisource page has 「{actual}」.")
    legge_zh.clear()
    return len(SUSPECT)


# ------------------------------------------------------------------ Daxue, Zhongyong
DAXUE_NAMES = {"jing": ("經一章", "經"), "zhuan01": ("傳之首章（釋明明德）", "傳1"), "zhuan02": ("傳之二章（釋新民）", "傳2"),
               "zhuan03": ("傳之三章（釋止於至善）", "傳3"), "zhuan04": ("傳之四章（釋本末）", "傳4"),
               "zhuan05": ("傳之五章（釋格物致知；朱熹補傳）", "傳5"), "zhuan06": ("傳之六章（釋誠意）", "傳6"),
               "zhuan07": ("傳之七章（釋正心脩身）", "傳7"), "zhuan08": ("傳之八章（釋脩身齊家）", "傳8"),
               "zhuan09": ("傳之九章（釋齊家治國）", "傳9"), "zhuan10": ("傳之十章（釋治國平天下）", "傳10")}


def zhangju_segments(work: str, zj: dict, units: list[dict], monotone: bool, report: dict) -> list[dict]:
    chapters = zj["chapters"]
    lines = build_lines(chapters, units, monotone=monotone, work=work)
    title_zh = "大學章句" if work == "daxue" else "中庸章句"
    out = []
    for j, (ch, lns) in enumerate(zip(chapters, lines), 1):
        label = ch["label"]
        cid = f"{work}.{label}"
        if work == "daxue":
            name_zh, conv = DAXUE_NAMES[label]
        else:
            name_zh, conv = f"第{cn_num(int(label))}章", str(int(label))
        nm = len(align.normalise(ch["main"])[0])
        covered = sum(len(align.normalise(ln["o"])[0]) for ln in lns if ln["en"])
        if covered < nm:
            report.setdefault("lines_without_english", []).append((cid, nm - covered))
        parts = plan_parts(lns, ch["pieces"], force_whole=False)
        owner, _ = piece_bounds(ch["pieces"])
        offsets, pos = [], 0
        for ln in lns:
            offsets.append(pos)
            pos += len(ln["o"])
        for pi, idxs in enumerate(parts, 1):
            sid = cid if len(parts) == 1 else f"{cid}.p{pi:02d}"
            lo, hi = offsets[idxs[0]], offsets[idxs[-1]] + len(lns[idxs[-1]]["o"])
            blocks = [ch["blocks"][b] for (p, b) in owner if (lo < p <= hi) or (pi == 1 and p == 0)]
            text_o = "".join(lns[i]["o"] for i in idxs)
            inc = incipit(text_o)
            part_zh = f"（分段 {pi}/{len(parts)}）" if len(parts) > 1 else ""
            part_en = f" (part {pi}/{len(parts)})" if len(parts) > 1 else ""
            ref = label if work == "daxue" else str(int(label))
            seg = {"id": sid, "work": work,
                   "label": f"{'大學' if work == 'daxue' else '中庸'} {conv}{part_en}「{inc}」",
                   "label_zh": f"《{title_zh}》{name_zh}{part_zh}「{inc}」",
                   "tradition": TRAD, "system": SYSTEM,
                   "locators": {"conventional": conv, "zhuxi": f"{title_zh}・{ch['marker'][1:]}",
                                "lines": f"{ref}:{idxs[0] + 1}" + (f"–{ref}:{idxs[-1] + 1}" if len(idxs) > 1 else "")},
                   "group": cid if len(parts) > 1 else work,
                   "context": [title_zh] + ([] if work == "zhongyong" else ["經" if label == "jing" else "傳"]),
                   "line_meta": {"o": {"role": "original", "lang": "lzh", "source_id": SRC_ZH},
                                 "en": {"role": "translation", "lang": "en", "source_id": SRC_LP}},
                   "lines": []}
            if len(parts) > 1:
                seg["locators"]["part"] = f"{pi}/{len(parts)}"
            for i in idxs:
                ln = {"ref": f"{ref}:{i + 1}", "o": lns[i]["o"]}
                if lns[i]["en"]:
                    ln["en"] = lns[i]["en"]
                seg["lines"].append(ln)
            comm = []
            if j == 1 and pi == 1:
                comm.append(zhu(zj["title_blocks"] + zj["preamble_blocks"], work,
                                f"朱熹《{title_zh}》卷首：篇題下注與篇首引程子語（論全篇，原書置於第一章之前）。"))
            if blocks:
                comm.append(zhu(blocks, work))
            if pi == len(parts) and ch["after_blocks"]:
                note = f"朱熹章末按語（{ch['marker']}…），原書置於本章之後。"
                if label == "zhuan05":
                    note += "其中「閒嘗竊取程子之意以補之曰」以下為朱熹所作〈格物致知補傳〉，非《大學》原文。"
                comm.append(zhu(ch["after_blocks"], work, note))
            if comm:
                seg["commentaries"] = comm
            notes = [collation_note(n) for n in ch["notes"]] if pi == 1 else []
            if j == 1 and pi == 1:
                notes += [collation_note(n) for n in zj.get("preamble_notes", [])]
            if work == "daxue" and label == "zhuan05":
                notes.append("No English: the Wikisource Great Learning page prints 「此謂知本，此謂知之至也」 at the end "
                             "of its 經 paragraph (old Liji order) but gives no English for it.")
            if work == "daxue" and label == "jing":
                notes.append("Legge's English for the 經 is taken from the Wikisource page's first two paragraphs; the "
                             "second Chinese paragraph there also contains 「此謂知本，此謂知之至也」 (傳五章 in Zhu Xi's "
                             "arrangement), which the English does not translate.")
            if len(parts) > 1:
                notes.append(f"Long chapter cut into {len(parts)} parts at boundaries where a Legge paragraph ends "
                             "together with one of Zhu Xi's notes; Zhu Xi's notes go with the part they follow; his "
                             "chapter-end note goes with the last part.")
            if notes:
                seg["notes"] = notes
            out.append(seg)
    return out


def build_daxue(dry: bool) -> tuple[list[dict], dict]:
    zj = wp.parse_zhangju(read("zh-daxue"))
    assert [c["label"] for c in zj["chapters"]] == ["jing"] + [f"zhuan{i:02d}" for i in range(1, 11)]
    units = wp.parse_legge_bilingual(read("en-daxue"))[1:]
    report = {"chapters": len(zj["chapters"])}
    return zhangju_segments("daxue", zj, units, monotone=False, report=report), report


def build_zhongyong(dry: bool) -> tuple[list[dict], dict]:
    zj = wp.parse_zhangju(read("zh-zhongyong"))
    assert [c["label"] for c in zj["chapters"]] == [f"{i:02d}" for i in range(1, 34)]
    units = wp.parse_legge_bilingual(read("en-zhongyong"))[1:]
    report = {"chapters": len(zj["chapters"])}
    return zhangju_segments("zhongyong", zj, units, monotone=True, report=report), report


# ------------------------------------------------------------------ works
COMMON_NOTES = [
    "Original text and Zhu Xi's commentary: zh.wikisource 《四書章句集註》 (source ws-zh-sishu-jizhu). Cleaning: "
    "wikitext markup removed ({{ProperNoun}}, {{gap}}, links [[…|x]] -> x, language-conversion marks -{x}- -> x); "
    "paragraph indentation and line breaks removed; circled footnote markers (①…) removed; modern collation notes "
    "(<ref>…</ref>, ①… paragraphs, 〔一〕… inside notes) moved out of the commentary into segment notes.",
    "Every {{annotate}} of the transcription is one Zhu Xi commentary block, kept in reading order; Zhu Xi's "
    "quotations of earlier scholars (程子, 尹氏, 趙氏 …) stay inside his blocks. The ◯/○ separators of the "
    "edition are kept.",
    "The main text was checked against the independent Chinese text printed on Legge's Wikisource pages: apart "
    "from three Zhu Xi notes that the transcription had left unmarked (corrected, see segment notes) the two differ "
    "only in single graphs, nearly all variant forms (於/于, 舉/擧 …). 15 places in the Mencius look like "
    "transcription errors of the 集注 page (e.g. 袂 for 決, simplified 东/孙, a missing 不); they are NOT corrected "
    "but flagged in segment notes. Every difference is listed in "
    "curation/phase3/acquire/confucian-four-books/legge-zh-differences.tsv (verify.py --diffs).",
    "Completeness check (verify.py --chars): every Han character of the source pages is found in the segments "
    "(original + Zhu Xi blocks + collation notes); the only characters not stored are the numerals of bracketed "
    "reference markers (〔一〕), page titles and standalone chapter markers 右第N章.",
]


def work_meta(wid: str, n: int, extra: dict) -> dict:
    meta = {"id": wid, "collection": "sishu", "tradition": TRAD, "system": SYSTEM, "layer": "primary_text",
            "genre": "classic", "languages": ["lzh", "en"], "acquired_by": ACQ_BY, "acquired_at": ACQ_AT,
            "script": SCRIPT}
    meta.update(extra)
    return meta


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    build_sources(dry)
    results = {}
    an, rep_a = build_analects(dry)
    results["analects"] = (an, rep_a)
    mz, rep_m = build_mencius(dry)
    results["mencius"] = (mz, rep_m)
    dx, rep_d = build_daxue(dry)
    results["daxue"] = (dx, rep_d)
    zy, rep_z = build_zhongyong(dry)
    results["zhongyong"] = (zy, rep_z)

    metas = {
        "analects": work_meta("analects", len(an), {
            "title_zh": "論語", "title_orig": "論語", "title_en": "The Analects (Lunyu)",
            "authority_zh": "儒家核心經典，四書之一；記孔子及其弟子言行。南宋以後通行朱熹《論語集注》本，元明清科舉以之為標準注本。",
            "date_zh": "孔子（前551–前479）弟子與再傳弟子陸續編成，約戰國前中期定型；今本出於西漢《張侯論》系統。朱熹《論語集注》成於南宋淳熙年間（1177 年前後，其後屢有修訂）。",
            "sources": [SRC_ZH, SRC_LA, "ws-lunyu-jizhu-1", "ws-lunyu-jizhu-7", "ws-lunyu-jizhu-8",
                        "ws-legge-analects-2", "ws-legge-analects-14", "ws-legge-analects-15"],
            "unitization_zh": "依朱熹《論語集注》分章，一章一段（20 篇共 499 段）。鄉黨篇朱熹「分為十七節」，連同其標為「重出」的「入太廟，每事問」一節依 Legge 編為 18 段（10.01–10.18）。",
            "coverage": {"complete": True, "scope_zh": "全部 20 篇、499 段，各段附朱熹《集注》全文與 Legge 英譯", "excluded_zh": None},
            "translation_note_zh": "英譯為 James Legge《The Chinese Classics》第一卷（1861；1893 年第二版），英文維基文庫轉錄本（保留 Legge 拼法但略去附加符號）；英文已去除各章前的「Chapter N.」標題，Legge 章號記於 locators.legge。中文由整理者依原文與朱注轉述。",
            "notes": COMMON_NOTES + [
                "Legge's English per chapter is the text between his 'Chapter N' headings on the page; page-break "
                "paragraphs are joined; small-caps and italics markup removed; the 'Chapter N.' heading itself is "
                "not stored. Chapters were matched to Zhu Xi's by their Chinese text: Legge and Zhu Xi divide the "
                "Analects identically (Legge X.1–X.18 = Zhu Xi's 17 節 of 鄉黨 + the duplicate 「入太廟」).",
                "Zhu Xi's note on each book (篇題注) is attached to the first chapter of the book as a separate commentary entry.",
                "Ten phase-1 segments (2.5–2.8, 14.36, 15.23) are kept unchanged; they use the older format "
                "(embedded_commentary, English with 'Chapter N.' heading).",
            ],
        }),
        "mencius": work_meta("mencius", len(mz), {
            "title_zh": "孟子", "title_orig": "孟子", "title_en": "The Mencius (Mengzi)",
            "authority_zh": "儒家核心經典，四書之一；記孟軻言論與事蹟。北宋起升為經，南宋朱熹《孟子集注》為元明清科舉標準注本。",
            "date_zh": "孟軻（約前372–前289）與弟子萬章、公孫丑等編成，戰國中期；東漢趙岐《孟子章句》定其七篇十四卷之分。朱熹《孟子集注》成於南宋淳熙年間。",
            "sources": [SRC_ZH, SRC_LP, "ws-mengzi-jizhu-3", "ws-mengzi-jizhu-7", "ws-mengzi-jizhu-11",
                        "ws-legge-mencius-03", "ws-legge-mencius-07", "ws-legge-mencius-11"],
            "unitization_zh": "依朱熹《孟子集注》分章（7 篇 14 卷共 260 章），一章一段；英譯過長（超過約 3,600 字元）或原文超過 1,200 字的章，在 Legge 段落與朱注節點重合處切成數段（.p01、.p02…，group 記章號）。每段內以 Legge 英譯段落為行，與原文逐段對齊。",
            "coverage": {"complete": True, "scope_zh": "全部 7 篇 14 卷 260 章，各章附朱熹《集注》全文與 Legge 英譯", "excluded_zh": None},
            "translation_note_zh": "英譯為 James Legge《The Works of Mencius》（1861；1895 年第二版）英文維基文庫本；該本人名地名已被改為漢語拼音（非 Legge 原拼法），且來源未註明。中文由整理者依原文與朱注轉述。",
            "notes": COMMON_NOTES + [
                "Line-aligned segments: each line pairs the stretch of Zhu Xi's main text that a Legge paragraph "
                "translates with that paragraph (alignment by the Chinese text printed on Legge's page; cut points "
                "placed before the first character of the next paragraph, opening quotation marks moving with it). "
                "Joining the 'o' lines reproduces the chapter text exactly.",
                "Line refs are <chapter>:<n>, n = paragraph of the Wikisource Legge page within the chapter.",
                "Zhu Xi's note on each book (篇題注, e.g. 凡七章) is attached to the first chapter of the book.",
                "Four phase-1 segments (2A6, 4A17, 4A26, 6A10) are kept unchanged in their older format.",
            ],
        }),
        "daxue": work_meta("daxue", len(dx), {
            "title_zh": "大學", "title_orig": "大學", "title_en": "The Great Learning (Daxue)",
            "authority_zh": "原為《禮記》第四十二篇；北宋二程表彰，朱熹編為《大學章句》（經一章、傳十章）列四書之首，元明清科舉標準文本。",
            "date_zh": "成書約戰國至西漢初（傳統以為曾子及其門人所作）；收入《禮記》（西漢戴聖編）。朱熹《大學章句》定稿於淳熙十六年（1189）序。",
            "sources": [SRC_ZH, SRC_LP],
            "unitization_zh": "依朱熹《大學章句》：經一章、傳十章，一章一段（傳十章英譯過長，於 Legge 段落與朱注節點重合處分段）。文字次序依朱熹改定本，非《禮記》古本。",
            "coverage": {"complete": True, "scope_zh": "朱熹《大學章句》經一章、傳十章全文（含朱熹章句、章末按語與格物致知補傳）", "excluded_zh": None},
            "translation_note_zh": "英譯為 James Legge《The Great Learning》（1861/1893）英文維基文庫本（人名已改為拼音；該頁依《禮記》古本次序排列，已依中文改配朱熹章次；傳五章無英譯）。中文由整理者轉述。",
            "notes": COMMON_NOTES + [
                "Zhu Xi's own text printed in the main-text size of the 章句 — the opening quotation of Master Cheng "
                "(子程子曰…), his chapter-end notes (右經一章…, 右傳之N章…) and his supplementary 傳五章 (閒嘗竊取程子之意以補之曰…) — "
                "is stored as Zhu Xi commentary, never in the original.",
                "Legge's paragraphs on the Wikisource page are in the old Liji order; each was assigned to the Zhu Xi "
                "chapter containing its Chinese text (傳三章 gets two paragraphs, in Zhu Xi's order).",
            ],
        }),
        "zhongyong": work_meta("zhongyong", len(zy), {
            "title_zh": "中庸", "title_orig": "中庸", "title_en": "The Doctrine of the Mean (Zhongyong)",
            "authority_zh": "原為《禮記》第三十一篇，傳為子思所作；朱熹編為《中庸章句》三十三章，列四書，元明清科舉標準文本。",
            "date_zh": "成書約戰國至秦漢之際（傳統歸於子思，約前483–前402）；收入《禮記》。朱熹《中庸章句》序於淳熙十六年（1189）。",
            "sources": [SRC_ZH, SRC_LP],
            "unitization_zh": "依朱熹《中庸章句》33 章，一章一段；第二十章（哀公問政）過長，於 Legge 段落與朱注節點重合處分段。每段內以 Legge 英譯段落為行。",
            "coverage": {"complete": True, "scope_zh": "朱熹《中庸章句》全部 33 章（含朱熹章句與章末按語）", "excluded_zh": None},
            "translation_note_zh": "英譯為 James Legge《The Doctrine of the Mean》（1861/1893）英文維基文庫本（人名已改為拼音）；四處英譯段落跨越朱熹章界，已在下一章起句處切開。中文由整理者轉述。",
            "notes": COMMON_NOTES + [
                "Zhu Xi's chapter-end notes (右第N章…, written with an indent in the transcription) and the opening "
                "quotation of Master Cheng are stored as Zhu Xi commentary. Where the marker 「右第N章。」 stands "
                "alone (29 chapters; in chapters 1, 12, 21 and 33 it begins a longer sentence and is kept) it was "
                "used only to number the chapter and is not stored; the notes that follow it are stored.",
                "English split points (verbatim sentence starts): 'The way of the superior man may be compared' "
                "(14|15), 'It is only he who is possessed of the most complete sincerity' (21|22), 'Hence to entire "
                "sincerity there belongs ceaselessness.' (25|26), 'He who attains to the sovereignty of the kingdom' "
                "(28|29).",
            ],
        }),
    }
    for wid, (segs, rep) in results.items():
        ids = [s["id"] for s in segs]
        assert len(ids) == len(set(ids)), f"duplicate ids in {wid}"
        missing = sorted(i for i in EXISTING if i.startswith(wid + ".") and i not in ids)
        assert not missing, f"existing segments not produced: {missing}"
        print(f"{wid:<10} {len(segs):>4} segments  report={json.dumps(rep, ensure_ascii=False)[:400]}")
        if not dry:
            reset_to_committed(wid)
            write_work(metas[wid], segs)
    return 0


def reset_to_committed(wid: str) -> None:
    """write_work() carries over every record already present in the segments file. So that a rebuild
    regenerates this group's own (uncommitted) records while keeping committed ones untouched, the file
    is first reset to its committed state (git HEAD) — or removed if the work has no committed file."""
    import subprocess
    path = ROOT / "data" / "corpus" / "segments" / f"{wid}.json"
    try:
        raw = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:data/corpus/segments/{wid}.json"],
                             capture_output=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        raw = None
    if raw is None:
        if path.exists():
            path.unlink()
    else:
        json.loads(raw)                 # must be a valid segments file
        path.write_bytes(raw)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
