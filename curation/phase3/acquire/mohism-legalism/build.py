"""Build the Mozi and Han Feizi corpus files from cached downloads (group mohism-legalism).

    python3 -I curation/phase3/acquire/mohism-legalism/fetch_all.py   # fill the cache once
    python3 -I curation/phase3/acquire/mohism-legalism/build.py       # deterministic build
    python3 -I curation/phase3/acquire/mohism-legalism/verify.py      # completeness checks

Inputs (all under .cache/sources/mohism-legalism/, see fetch_all.py):
  zhws/raw/墨子__<篇>.wiki, zhws/html/…     zh.wikisource 墨子 (main version), 38 chapter pages
  zhws/raw/韓非子__<篇>.wiki, zhws/html/…   zh.wikisource 韓非子 (main version), 53 chapter pages
  zhws/raw/{墨子,韓非子}_(四庫全書本)__卷NN.wiki   四庫全書本 transcriptions (variant notes only, skqs.py)
  archive/mei-dli-283868_abbyy.gz          archive.org OCR of Mei 1929 (see mei.py, mei_align.json)
Outputs: data/corpus/sources/{ws-mozi,ws-hanfeizi,ws-mozi-skqs,ws-hanfeizi-skqs,mei-1929-motse}.json,
         data/corpus/works/{mozi,hanfeizi}.json, data/corpus/segments/{mozi,hanfeizi}.json
Helpers: chapters.py (chapter lists and scope), zhtext.py (wikitext reader), mei.py (OCR
extraction), skqs.py (四庫本 text); align_propose.py and mei_grep.py were only aids for writing
mei_align.json by hand.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import SEGMENTS, _git_head_segments, write_source, write_work  # noqa: E402
from chapters import (HANFEI_ALL, HANFEI_CHAPTERS, HANFEI_JUAN, MOZI_ALL,  # noqa: E402
                      MOZI_CHAPTERS, MOZI_JUAN)
from fetch_all import SKQS_HANFEI_JUAN, SKQS_MOZI_JUAN  # noqa: E402
from fetch import q, ws_name  # noqa: E402
import zhtext  # noqa: E402
from skqs import find_raw, plain  # noqa: E402

GROUP = "mohism-legalism"
CACHE = ROOT / ".cache" / "sources" / GROUP
SCRIPT = f"curation/phase3/acquire/{GROUP}/build.py"
AGENT = "agent:claude-opus-5-5"
ACQUIRED_AT = "2026-11-19"
ZH = "https://zh.wikisource.org/wiki/"

SRC_MOZI = "ws-mozi"
SRC_HANFEI = "ws-hanfeizi"
SRC_MEI = "mei-1929-motse"
SRC_MOZI_SKQS = "ws-mozi-skqs"
SRC_HANFEI_SKQS = "ws-hanfeizi-skqs"


def _log() -> dict:
    return json.loads((CACHE / "fetch-log.json").read_text(encoding="utf-8"))


def read(rel: str) -> str:
    return (CACHE / rel).read_text(encoding="utf-8")


def raw_rel(title: str) -> str:
    return f"zhws/raw/{ws_name(title)}.wiki"


def html_rel(title: str) -> str:
    return f"zhws/html/{ws_name(title)}.html"


CN = "零一二三四五六七八九"


def cn(n: int) -> str:
    """1..99 -> 一 … 九十九"""
    if n < 10:
        return CN[n]
    t, u = divmod(n, 10)
    return ("" if t == 1 else CN[t]) + "十" + (CN[u] if u else "")


# ====================================================================== Chinese text
def mozi_title(n: int) -> str:
    return next(t for (m, t, _s) in MOZI_ALL if m == n)


def hanfei_title(n: int) -> str:
    return next(t for (m, t, _s) in HANFEI_ALL if m == n)


def mozi_paragraphs(n: int) -> list[dict]:
    return zhtext.paragraphs(read(raw_rel(f"墨子/{mozi_title(n)}")))


def hanfei_paragraphs(n: int) -> list[dict]:
    return zhtext.paragraphs(read(raw_rel(f"韓非子/{hanfei_title(n)}")))


def jing_count(n: int, paras: list[dict]) -> int:
    """Number of leading paragraphs of a 儲說 chapter that form its 經 (summary + canons).
    The 經 ends with the paragraph labelled …右經 where the transcription prints that label;
    otherwise (外儲說左上/左下) just before the second paragraph numbered 一。 (the first 說)."""
    for i, p in enumerate(paras):
        if p["label"] and p["label"].endswith("右經"):
            return i + 1
    starts = [i for i, p in enumerate(paras) if p["text"].startswith("一。")]
    if len(starts) < 2:
        raise ValueError(f"韓非子 ch. {n}: cannot find the end of the 經")
    k = starts[1]
    nums = [paras[i]["text"][:2] for i in range(k)]
    if nums != [cn(i + 1) + "。" for i in range(k)]:
        raise ValueError(f"韓非子 ch. {n}: 經 paragraphs not numbered 一。…: {nums}")
    return k


def variant_notes(p: dict) -> list[str]:
    out = []
    for off, a, b in p["variants"]:
        ctx = p["text"][max(0, off - 12):off + len(a) + 4]
        out.append(f"異文：維基文庫轉錄者於「{ctx}」之「{a}」字標注「一作『{b}』」（{{{{另}}}} 模板）；本段文字取「{a}」。")
    for r in p["refs"]:
        out.append(f"維基文庫編者註（<ref>，已自原文移出）：{r}")
    return out


# ====================================================================== Mei 1929
def mei_segments(n: int, seg_ids: list[str]) -> dict[str, dict]:
    """{segment id: {'text', 'pages', 'note'}} for Mozi chapter n, cut by mei_align.json.

    mei_align.json maps a segment id to
      * "<snippet>"   the English for the segment starts at the first occurrence of the snippet
                      after the start of the previous segment's English (segment order);
      * null          no English for this paragraph (Mei omits it, or it is rendered together
                      with a neighbouring paragraph: see the note);
      * {"start": "<snippet>", "anywhere": true, "note": "…"}   for paragraphs Mei places in a
                      different order: the snippet must then occur exactly once in the chapter.
    The first segment of a chapter starts at the beginning of the chapter unless given.  Each
    segment's English runs from its start to the next start (of any segment) in Mei's text."""
    import mei
    align = mei.load_align()
    text, page_at = mei.chapter_text_pages(n)
    cuts: list[tuple[str, int | None, str | None]] = []
    pos = 0
    for k, sid in enumerate(seg_ids):
        spec = align.get(sid, "" if k == 0 else "MISSING")
        if spec == "MISSING":
            raise ValueError(f"{sid}: no entry in mei_align.json")
        note, anywhere = None, False
        if isinstance(spec, dict):
            note = spec.get("note")
            anywhere = bool(spec.get("anywhere"))
            spec = spec.get("start")
        if spec is None:                       # no English for this paragraph
            cuts.append((sid, None, note))
            continue
        if spec == "":
            at = 0
        elif anywhere:
            at = text.find(spec)
            if at < 0 or text.find(spec, at + 1) >= 0:
                raise ValueError(f"{sid}: 'anywhere' snippet must occur exactly once: {spec!r}")
        else:
            at = text.find(spec, pos)
            if at < 0:
                raise ValueError(f"{sid}: alignment snippet not found after offset {pos}: {spec!r}")
        cuts.append((sid, at, note))
        pos = at + 1
    starts = sorted(c[1] for c in cuts if c[1] is not None)
    if len(set(starts)) != len(starts):
        raise ValueError(f"Mei chapter {n}: two segments start at the same place")
    if starts and starts[0] != 0:
        raise ValueError(f"Mei chapter {n}: the English before the first cut is not assigned")
    out = {}
    for sid, at, note in cuts:
        if at is None:
            out[sid] = {"text": None, "pages": None, "note": note}
            continue
        later = [s for s in starts if s > at]
        end = later[0] if later else len(text)
        seg = text[at:end].strip()
        p0, p1 = page_at(at), page_at(max(at, end - 2))
        out[sid] = {"text": seg, "pages": (p0, p1), "note": note, "span": (at, end)}
    return out


MEI_BOOK = {}
for _b, _chs in enumerate([(1, 7), (8, 10), (11, 13), (14, 16), (17, 19), (20, 25), (26, 28), (29, 32),
                           (33, 39), (40, 43), (44, 46), (47, 48), (49, 51)], 1):
    for _n in range(_chs[0], _chs[1] + 1):
        MEI_BOOK[_n] = _b

ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
         (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n: int) -> str:
    out = ""
    for v, s in ROMAN:
        while n >= v:
            out += s
            n -= v
    return out


# ====================================================================== segments
def mozi_segments() -> tuple[list[dict], dict]:
    import mei
    segs: list[dict] = []
    stats = {"chapters": 0, "paragraphs": 0, "with_en": 0, "chars": 0, "en_chapters": set()}
    for n, title, _s in MOZI_CHAPTERS:
        paras = mozi_paragraphs(n)
        ids = [f"mozi.{n:02d}.{k:02d}" for k in range(1, len(paras) + 1)]
        en = mei_segments(n, ids) if n in mei.MEI_CHAPTERS else {}
        stats["chapters"] += 1
        for k, (sid, p) in enumerate(zip(ids, paras), 1):
            seg = {
                "id": sid, "work": "mozi",
                "label": f"墨子・{title}第{cn(n)} 第{k}段",
                "label_zh": f"《墨子・{title}》第 {k} 段",
                "tradition": "mohism", "system": "mohism",
                "locators": {"conventional": f"{title} {k}", "chapter": n, "paragraph": k,
                             "wikisource": f"墨子/{title}"},
                "group": f"mozi.{n:02d}",
                "context": ["墨子", f"卷{cn(MOZI_JUAN[n])}", f"{title}第{cn(n)}"],
                "texts": [{"role": "original", "lang": "lzh", "source_id": SRC_MOZI, "text": p["text"]}],
            }
            notes = variant_notes(p)
            e = en.get(sid)
            if e and e["text"]:
                seg["texts"].append({"role": "translation", "lang": "en", "source_id": SRC_MEI,
                                     "text": e["text"]})
                pp = e["pages"]
                seg["locators"]["mei_1929"] = (f"Book {roman(MEI_BOOK[n])}, ch. {roman(n)}, "
                                               + (f"p. {pp[0]}" if pp[0] == pp[1] else f"pp. {pp[0]}–{pp[1]}"))
                stats["with_en"] += 1
                stats["en_chapters"].add(n)
            if e and e["note"]:
                notes.append("英譯對齊：" + e["note"])
            elif e is not None and not e["text"]:
                notes.append("英譯對齊：Mei 1929 此段無對應英譯。")
            if notes:
                seg["notes"] = notes
            segs.append(seg)
            stats["paragraphs"] += 1
            stats["chars"] += len(p["text"])
    stats["en_chapters"] = sorted(stats["en_chapters"])
    return segs, stats


# Editor's structural notes (整理者註) that keep speakers apart for later claim extraction.
CUNHAN_LISI = {"hanfeizi.02.04", "hanfeizi.02.05", "hanfeizi.02.06", "hanfeizi.02.07",
               "hanfeizi.02.08", "hanfeizi.02.09"}
CUNHAN_NOTE = ("整理者註：〈存韓〉第 1–3 段為韓非上秦王書；第 4–6 段為李斯駁議（「下臣斯。臣斯甚以爲不然」），"
               "第 7 段為記事，第 8–9 段為李斯上韓王書。本段屬李斯之辭或記事，不是韓非的主張。")
# 難一–難四: paragraphs that continue the preceding 或曰 refutation without opening with 或曰
NAN_CONTINUATION = {"hanfeizi.37.11", "hanfeizi.38.09", "hanfeizi.38.10", "hanfeizi.38.11"}
NAN_CASE = ("整理者註：〈難〉篇體例：本段記一則史事及其中人物的言論或評斷（包括孔子等人的評語），"
            "是其後「或曰」段駁難的對象，不代表本書作者的主張。")
NAN_RIPOSTE = "整理者註：〈難〉篇體例：本段「或曰」是對上段史事或評語的駁難。"
NAN_SECOND = "整理者註：〈難四〉體例：每則有兩段「或曰」，本段再駁上一段「或曰」的論點。"
NAN_CONT = "整理者註：〈難〉篇體例：本段接續上段「或曰」的駁難。"


def structure_note(sid: str, n: int, text: str, prev_text: str | None) -> str | None:
    if sid in CUNHAN_LISI:
        return CUNHAN_NOTE
    if 36 <= n <= 39:
        if sid in NAN_CONTINUATION:
            return NAN_CONT
        if text.startswith(("或曰", "或問")):
            if n == 39 and prev_text is not None and prev_text.startswith("或曰"):
                return NAN_SECOND
            return NAN_RIPOSTE
        return NAN_CASE
    return None


CHUQIAN_NOTE = ("本篇亦見《戰國策・秦策一》「張儀說秦王」，文字大同；維基文庫頁首註「可能係後人誤入《韓非子》」。"
                "作者歸屬有爭議（舊說以為張儀或范雎之辭）。")


def hanfei_segments() -> tuple[list[dict], dict]:
    segs: list[dict] = []
    stats = {"chapters_full": 0, "chapters_jing": 0, "paragraphs": 0, "chars": 0,
             "shuo_excluded": {}, "jing": {}}
    for n, title, status in HANFEI_CHAPTERS:
        paras = hanfei_paragraphs(n)
        if status == "jing":
            k_jing = jing_count(n, paras)
            stats["jing"][n] = k_jing
            stats["shuo_excluded"][n] = (len(paras) - k_jing, sum(len(p["text"]) for p in paras[k_jing:]))
            paras = paras[:k_jing]
            stats["chapters_jing"] += 1
        else:
            stats["chapters_full"] += 1
        full_title = f"{title}第{cn(n)}"
        for k, p in enumerate(paras, 1):
            sid = f"hanfeizi.{n:02d}.{k:02d}"
            lab = f"韓非子・{full_title} 第{k}段"
            lab_zh = f"《韓非子・{title}》第 {k} 段"
            ctx = ["韓非子", f"卷第{cn(HANFEI_JUAN[n])}", full_title]
            if status == "jing":
                part = "經" + (f"：{p['label']}" if p["label"] else "")
                lab += f"（{part}）"
                lab_zh += f"（{part}）"
                ctx.append("經")
            elif p["label"]:
                lab += f"（{p['label']}）"
                lab_zh += f"（{p['label']}）"
            seg = {
                "id": sid, "work": "hanfeizi", "label": lab, "label_zh": lab_zh,
                "tradition": "legalism", "system": "legalism",
                "locators": {"conventional": f"{title} {k}", "chapter": n, "paragraph": k,
                             "wikisource": f"韓非子/{title}"},
                "group": f"hanfeizi.{n:02d}",
                "context": ctx,
                "texts": [{"role": "original", "lang": "lzh", "source_id": SRC_HANFEI, "text": p["text"]}],
            }
            notes = variant_notes(p)
            sn = structure_note(sid, n, p["text"], paras[k - 2]["text"] if k > 1 else None)
            if sn:
                notes.append(sn)
            if p["label"]:
                notes.append(f"段末「{p['label']}」為維基文庫本以獨立行（粗體）印於本段之後的篇內小題，已接於本段文字之末。")
            if n == 1:
                notes.append(CHUQIAN_NOTE)
            if notes:
                seg["notes"] = notes
            segs.append(seg)
            stats["paragraphs"] += 1
            stats["chars"] += len(p["text"])
    return segs, stats


# ====================================================================== 四庫本 variants
# Places where the zh.wikisource 四庫全書本 transcription has words that the Wikisource main text
# lacks and that do not occur elsewhere in the chapter (found by verify.py, section 1).  The main
# text is NOT changed; the segment gets a note quoting both readings.
# (work, chapter, main-text span, 四庫本 work, juan, 四庫本 span as printed, remark)
SKQS_VARIANTS = [
    ("mozi", 32, "其說將必與人。不與君子聽之，廢君子聽治", "墨子", 8,
     "其説將必與賤人不與君子聴之與君子聴之廢君子聴治", ""),
    ("mozi", 37, "以尚皆無之也", "墨子", 9, "以尚皆無之将何若者也", ""),
    ("hanfeizi", 37, "言非聽者也。所謂不度於義", "韓非子", 15, "言非聼者也則辯非說者也所謂不度於義", ""),
    ("hanfeizi", 40, "吾所爲言勢者，言人之所設也。夫堯、舜生而在上位", "韓非子", 17,
     "吾所為言勢者言人之所設也今曰堯舜得勢而治桀得勢而亂吾非以堯舜為不然也雖然非一人之所得設也夫堯舜生而在上位", ""),
    ("hanfeizi", 53, "國好言，此謂以易攻。", "韓非子", 20,
     "國好言此謂以易攻其能勝其害輕其任而道壞餘力於心莫負乘宮之責於君内無伏怨使明者不相干故莫訟使士不兼官故技長使人不同功故莫爭言此謂易攻",
     "四庫本多出的文句與〈用人〉篇（hanfeizi.27）「明君使事不相干，故莫訟；使士不兼官，故技長；使人不同功，故莫爭」相近。"),
]


def add_variant_notes(segs: list[dict], work: str) -> int:
    n_added = 0
    for (w, ch, ours, sk_work, juan, sk_span, remark) in SKQS_VARIANTS:
        if w != work:
            continue
        hits = [x for x in segs if x["locators"]["chapter"] == ch and ours in x["texts"][0]["text"]]
        if len(hits) != 1:
            raise ValueError(f"{work} ch. {ch}: main-text span found in {len(hits)} segments: {ours}")
        printed = find_raw(sk_work, juan, plain(sk_span))
        if printed != sk_span:
            raise ValueError(f"{sk_work} 卷{juan}: 四庫本 span differs from the page: {printed!r}")
        src = SRC_MOZI_SKQS if sk_work == "墨子" else SRC_HANFEI_SKQS
        note = (f"異文（與四庫全書本對勘，source {src}，卷{cn(juan)}）：本段「{ours}」，四庫本作「{sk_span}」；"
                f"主版本此處疑有脫文。本段文字依主版本，未補。" + remark)
        hits[0].setdefault("notes", []).append(note)
        n_added += 1
    return n_added


# ====================================================================== sources
def page_versions(work: str, titles: list[str]) -> tuple[list[str], str, str, dict]:
    urls = [ZH + q(work)] + [ZH + q(f"{work}/{t}") for t in titles]
    revs = [f"{t}:{zhtext.revid(read(html_rel(f'{work}/{t}')))}" for t in titles]
    h = hashlib.sha256()
    for t in titles:
        h.update(hashlib.sha256((CACHE / raw_rel(f"{work}/{t}")).read_bytes()).hexdigest().encode())
    log = _log()
    dates = [log[raw_rel(f"{work}/{t}")]["retrieved_at"][:10] for t in titles]
    return urls, ", ".join(revs), max(dates), {"concat": h.hexdigest()}


def footer_licence(title: str) -> str:
    html = read(html_rel(title))
    m = re.search(r'id="footer-info-copyright"[^>]*>(.*?)</li>', html, flags=re.S)
    if not m:
        raise ValueError("no licence footer in " + title)
    return re.sub(r"<[^>]+>", "", m.group(1)).split("（")[0].strip()


def sources() -> list[dict]:
    out = []
    titles = [t for (_n, t, _s) in MOZI_CHAPTERS]
    urls, revs, date, h = page_versions("墨子", titles)
    out.append({
        "id": SRC_MOZI,
        "title": "墨子 — 中文維基文庫轉錄本（主版本，各篇子頁面）",
        "urls": urls, "retrieved_at": date,
        "version": "zh.wikisource revisions " + revs,
        "sha256": {"concat(sha256 hex of zhws/raw/墨子__<篇>.wiki, in chapter order)": h["concat"]},
        "edition": "《墨子》維基文庫主版本（標點分段本；底本未標明；索引頁註「原文無分段及標點句讀」）",
        "translator": None, "language": "lzh",
        "license": ("Classical text: public domain (author d. c. 391 BCE). Wikisource transcription, punctuation "
                    "and paragraphing: CC BY-SA 4.0 (site footer: 「" + footer_licence("墨子/親士") + "」)."),
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": [
            "Chapter pages 墨子/親士 … 墨子/公輸 (38 pages: chapters 1–39, 44–50 of the traditional 71-chapter numbering, lost chapters absent).",
            "Text-quality tags on the pages: 尚賢上 100%; chapters 1–18 except 尚賢上 75%; chapters 19–50 untagged.",
            "Read through /wiki/<title>?action=raw (wikitext) and /wiki/<title> (revision id, licence footer); "
            "sha256 = sha256 of the concatenated per-page hex digests of the wikitext files.",
        ],
    })
    titles = [t for (_n, t, _s) in HANFEI_CHAPTERS]
    urls, revs, date, h = page_versions("韓非子", titles)
    out.append({
        "id": SRC_HANFEI,
        "title": "韓非子 — 中文維基文庫轉錄本（主版本，各篇子頁面）",
        "urls": urls, "retrieved_at": date,
        "version": "zh.wikisource revisions " + revs,
        "sha256": {"concat(sha256 hex of zhws/raw/韓非子__<篇>.wiki, in chapter order)": h["concat"]},
        "edition": "《韓非子》五十五篇維基文庫主版本（標點分段本，各頁標 textquality 100%；底本未標明）",
        "translator": None, "language": "lzh",
        "license": ("Classical text: public domain (author d. 233 BCE); index page tagged {{PD-old}}. Wikisource "
                    "transcription, punctuation and paragraphing: CC BY-SA 4.0 (site footer: 「"
                    + footer_licence("韓非子/主道") + "」)."),
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": [
            "Chapter pages 韓非子/初見秦 … 韓非子/制分 (53 pages; 說林上, 說林下 not used).",
            "Read through /wiki/<title>?action=raw (wikitext) and /wiki/<title> (revision id, licence footer); "
            "sha256 = sha256 of the concatenated per-page hex digests of the wikitext files.",
        ],
    })
    for sid, work, juans in ((SRC_MOZI_SKQS, "墨子", SKQS_MOZI_JUAN), (SRC_HANFEI_SKQS, "韓非子", SKQS_HANFEI_JUAN)):
        base = f"{work} (四庫全書本)"
        titles = [f"{base}/卷{j:02d}" for j in juans]
        h = hashlib.sha256()
        for t in titles:
            h.update(hashlib.sha256((CACHE / raw_rel(t)).read_bytes()).hexdigest().encode())
        log = _log()
        out.append({
            "id": sid,
            "title": f"{work}（四庫全書本）— 中文維基文庫轉錄本（只用於完整性比對與異文註）",
            "urls": [ZH + q(base)] + [ZH + q(t) for t in titles],
            "retrieved_at": max(log[raw_rel(t)]["retrieved_at"][:10] for t in titles),
            "version": "zh.wikisource revisions " + ", ".join(
                f"卷{j:02d}:{zhtext.revid(read(html_rel(t)))}" for j, t in zip(juans, titles)),
            "sha256": {f"concat(sha256 hex of zhws/raw/{work}_(四庫全書本)__卷NN.wiki, juan order)": h.hexdigest()},
            "edition": f"文淵閣《四庫全書》本《{work}》的維基文庫轉錄（無標點，小字注以 {{{{SK notes}}}} 標示）",
            "translator": None, "language": "lzh",
            "license": ("Public domain (Qing imperial manuscript, 18th c.; pages tagged {{PD-old}}). Wikisource "
                        "transcription: CC BY-SA 4.0 (site footer: 「" + footer_licence(base) + "」)."),
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
            "redistributable": "yes",
            "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
            "notes": ["Juan pages " + ", ".join(f"卷{j:02d}" for j in juans) + " (the juan holding the "
                      "acquired chapters). Not used for segment text: only compared with the main version "
                      "(verify.py) and quoted in variant notes where the main version seems to omit words."],
        })
    meta = json.loads(read("archive/meta-in.ernet.dli.2015.283868.json"))
    out.append({
        "id": SRC_MEI,
        "title": ("Mei Yi-pao (tr.), The Ethical and Political Works of Motse (London: Arthur Probsthain, 1929; "
                  "Probsthain's Oriental Series XIX) — archive.org scan (Digital Library of India) with ABBYY OCR"),
        "urls": ["https://archive.org/details/in.ernet.dli.2015.283868",
                 "https://archive.org/download/in.ernet.dli.2015.283868/2015.283868.The-Works_abbyy.gz"],
        "retrieved_at": _log()["archive/mei-dli-283868_abbyy.gz"]["retrieved_at"][:10],
        "version": (f"archive.org item {meta['metadata']['identifier']} (DLI barcode 05990010904947; "
                    f"OCR: ABBYY FineReader via LuraTech XML exporter; {meta['metadata'].get('ocr_converted', '')})"),
        "sha256": {"archive/mei-dli-283868_abbyy.gz":
                   hashlib.sha256((CACHE / "archive/mei-dli-283868_abbyy.gz").read_bytes()).hexdigest()},
        "edition": "1st edition, 1929, pp. 1–259 (Books I–XIII; the scan's title is 'The Works Of Motse From The Chinese')",
        "translator": "Mei Yi-pao 梅貽寶 (Y. P. Mei, 1900–1997)",
        "language": "en",
        "license": ("Public domain in the United States (published 1929; the 95-year US term expired on 1 January 2025). "
                    "NOT public domain in life+50/70 jurisdictions: the translator died in 1997, so the translation "
                    "remains protected e.g. in Taiwan and mainland China (life+50, until the end of 2047) and in the "
                    "UK/EU (life+70, until the end of 2067). Digital Library of India metadata carries no rights statement."),
        "license_url": "https://archive.org/details/in.ernet.dli.2015.283868",
        "redistributable": "yes",
        "attribution": "Mei Yi-pao (1929); scan: Digital Library of India / Internet Archive",
        "notes": [
            "redistributable = yes refers to the United States only (see licence); the coordinator should confirm use "
            "outside the US.",
            "Text = the uncorrected ABBYY OCR of the scan, restricted to the main text by font size and position: running "
            "heads, page numbers, chapter headings, footnotes (7–8 pt) and scan-edge noise removed; footnote reference "
            "marks (OCR'd as ^ ® * » …) removed unless a letter follows (then they are misread letters and kept), raised "
            "digits removed; line-end hyphenation "
            "joined (hyphen kept where the hyphenated form occurs inside a line elsewhere in the book); OCR misreadings "
            "left as they are (verbatim rule). See curation/phase3/acquire/mohism-legalism/mei.py.",
            "Mei translated all extant chapters except 40–45 (經上 … 小取) and 52–71 (defence chapters); his English is "
            "attached to the Mozi paragraphs by hand alignment (mei_align.json: one start snippet per segment).",
        ],
    })
    return out


# ====================================================================== works
def works(mz_stats: dict, hf_stats: dict) -> tuple[dict, dict]:
    lost = [f"{t}第{cn(n)}" if not t.startswith("（") else f"第{cn(n)}篇（篇名亦佚）"
            for (n, t, s) in MOZI_ALL if s == "lost" and n <= 51]
    mozi = {
        "id": "mozi", "title_zh": "墨子", "title_orig": "墨子", "title_en": "Mozi (The Works of Motse)",
        "collection": "pre-qin-masters", "tradition": "mohism", "system": "mohism",
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": ("墨家唯一傳世的基本典籍，記墨翟（墨子）及其後學之說；《漢書・藝文志》著錄七十一篇，今存五十三篇。"
                         "〈尚賢〉至〈非命〉十論各分上中下三篇，一般視為墨家核心學說；〈耕柱〉至〈公輸〉記墨子言行。"),
        "date_zh": ("戰國時期（約前 5 世紀末至前 3 世紀）由墨子門人及後學陸續寫成；西漢劉向校定。"
                    "清畢沅（1783）始為作注，孫詒讓《墨子閒詁》（1894）集其大成。"),
        "languages": ["lzh", "en"],
        "sources": [SRC_MOZI, SRC_MEI, SRC_MOZI_SKQS],
        "unitization_zh": ("依維基文庫轉錄本的段落：一段為一單位，編號 mozi.篇號.段號（篇號依傳統七十一篇次序，佚篇保留篇號），"
                           "group 為該篇（mozi.14）。Mei 英譯依人工比對切到各段（每段一個起始片段，見 mei_align.json）。"),
        "coverage": {
            "complete": True,
            "scope_zh": (f"指定範圍全部完成：第 1–39 篇（親士…非儒下）、第 44 大取、45 小取、46–50 篇（耕柱、貴義、公孟、魯問、公輸），"
                         f"共 {mz_stats['chapters']} 篇現存篇章、{mz_stats['paragraphs']} 段、約 {mz_stats['chars']:,} 字（含標點）。"
                         f"Mei 1929 英譯附於 {mz_stats['with_en']} 段（{len(mz_stats['en_chapters'])} 篇）。"),
            "excluded_zh": ("範圍內之佚篇（原書已佚，僅存篇名或篇名亦佚）：" + "、".join(lost) + "。"
                            "依指派不收：第 40–43 篇〈經上〉〈經下〉〈經說上〉〈經說下〉（墨辯中的名學、知識論、光學、力學等定義條目，"
                            "不是倫理或政治主張；Mei 1929 序言亦因此不譯）；"
                            "第 52–71 篇〈備城門〉以下（城防工程與守城號令，其中十一篇現存）。"
                            "英譯：Mei 未譯第 44 大取、45 小取，此二篇只有原文。"),
        },
        "translation_note_zh": ("英譯為 Mei Yi-pao（梅貽寶）, The Ethical and Political Works of Motse（London: Probsthain, 1929；"
                                "美國已屬公有領域，台灣與中國大陸至 2047 年底、英歐至 2067 年底仍受保護），取自 archive.org 所藏印度數位圖書館"
                                "掃描本之 OCR 文字，保留 OCR 錯誤未改；Mei 依孫詒讓《墨子閒詁》本及其注翻譯（見其序言 p. xii），分段與維基文庫本不同，"
                                "以人工比對切段。中文由整理者依原文與英譯轉述。"),
        "notes": [
            "Text: zh.wikisource 墨子 (main version), chapter subpages 墨子/親士 … 墨子/公輸; the base edition is not stated "
            "(index page: 「原文無分段及標點句讀」, i.e. punctuation and paragraphing are the transcribers').",
            "Chapter numbers follow the traditional 71-chapter order (Sun Yirang, Mei 1929): lost chapters keep their "
            "numbers, so mozi.25 = 節葬下, mozi.31 = 明鬼下, mozi.39 = 非儒下, mozi.46 = 耕柱 … mozi.50 = 公輸.",
            "Cleaning: text taken from between <onlyinclude> tags; all whitespace removed; punctuation kept as transcribed. "
            "No templates, notes or editor's references occur inside the Mozi chapter texts.",
            "Paragraphs = blocks separated by blank lines in the page wikitext (MediaWiki paragraph semantics).",
            "English: Mei 1929, uncorrected OCR (source mei-1929-motse); Mei's paragraphs are his own (he translated from "
            "Sun Yirang's text) and were cut to the Wikisource paragraphs by hand (mei_align.json: one start snippet per "
            "segment). Where Mei omits or relocates a passage the segment carries a note.",
            "Mei's order differs from the Wikisource text in two places (貴義 6/7: 「必去六辟」; 公孟 17–20, which Mei "
            "has as 19, 20, 17, 18); the English is assigned by content and the segments carry notes. verify.py checks "
            "that every character of Mei's chapter text is assigned to exactly one segment.",
            "Long-segment warnings of corpus-check (mozi.19.04, mozi.50.01) come from the English (4,079 and 4,182 "
            "chars); the Chinese paragraphs are 677 and 732 characters, and 公輸 is a single paragraph on the page.",
            "Completeness check (verify.py): every juan compared with zh.wikisource 墨子 (四庫全書本) "
            "(source ws-mozi-skqs): similarity 0.91–0.97 per juan; the differences are variant graphs, transposed "
            "sentences and dittographies of the 四庫本, apart from two short places where the main version seems to "
            "omit words (非樂上, 非命下), which carry variant notes quoting the 四庫本.",
        ],
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    jing_desc = "、".join(f"{hanfei_title(n)}（經 {k} 段；說 {hf_stats['shuo_excluded'][n][0]} 段未收）"
                         for n, k in sorted(hf_stats["jing"].items()))
    full = [f"{t}" for (n, t, s) in HANFEI_CHAPTERS if s == "full"]
    hanfeizi = {
        "id": "hanfeizi", "title_zh": "韓非子", "title_orig": "韓非子", "title_en": "Han Feizi",
        "collection": "pre-qin-masters", "tradition": "legalism", "system": "legalism",
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": ("法家集大成之作，主要出自韓非（約前 280–前 233）及其後學；《漢書・藝文志》著錄五十五篇，今本五十五篇俱存。"
                         "論法、術、勢與賞罰二柄，為法家思想最完整的傳世文獻。"),
        "date_zh": ("戰國晚期（約前 3 世紀中葉）；西漢劉向校定。部分篇章（如〈初見秦〉〈存韓〉中李斯之文、〈解老〉〈喻老〉等）"
                    "作者或成篇年代有爭議。清王先慎《韓非子集解》（1896）為通行注本。"),
        "languages": ["lzh"],
        "sources": [SRC_HANFEI, SRC_HANFEI_SKQS],
        "unitization_zh": ("依維基文庫轉錄本的段落：一段為一單位，編號 hanfeizi.篇號.段號，group 為該篇（hanfeizi.49）。"
                           "內外儲說六篇只收「經」：篇首總綱與各條經文（含其後所附小題，如「參觀一」「右經」），"
                           "段號沿用全篇段序；〈八經〉各節小題同樣接於該節之末。"),
        "coverage": {
            "complete": True,
            "scope_zh": (f"指定範圍全部完成：凡論說學說之篇全文收錄，共 {hf_stats['chapters_full']} 篇："
                         + "、".join(full) + "；"
                         f"另內外儲說六篇只收經文：{jing_desc}。合計 {hf_stats['paragraphs']} 段、"
                         f"約 {hf_stats['chars']:,} 字（含標點）。無英譯。"),
            "excluded_zh": ("依指派不收故事彙編：第 22〈說林上〉、第 23〈說林下〉全篇；內外儲說六篇（第 30–35 篇）的「說」"
                            "（逐條故事）部分，共 "
                            + str(sum(v[0] for v in hf_stats["shuo_excluded"].values())) + " 段、約 "
                            + f"{sum(v[1] for v in hf_stats['shuo_excluded'].values()):,}" + " 字。"),
        },
        "translation_note_zh": "依指派只收原文，無英譯。中文由整理者依原文轉述。",
        "notes": [
            "Text: zh.wikisource 韓非子 (main version), chapter subpages 韓非子/初見秦 … 韓非子/制分 (all tagged textquality "
            "100%); the base edition is not stated.",
            "Chapter numbers 1–55 as on the Wikisource index (= the received 55-chapter order).",
            "Cleaning: text taken from between <onlyinclude> tags; all whitespace removed; punctuation kept as transcribed; "
            "{{另|A|B}} (variant tooltip) -> A, B kept as a segment note (one case, 五蠹 1); section-title lines "
            ":'''…''' (內儲說上/下 經 titles, 右經, 八經 section titles) appended to the end of the paragraph they follow "
            "and recorded in the segment label and notes.",
            "Paragraphs = blocks separated by blank lines in the page wikitext (MediaWiki paragraph semantics).",
            "儲說 chapters: the 經 = the opening summary and the numbered canons up to the label 右經 (內儲說上/下, 外儲說右上/右下) "
            "or up to the paragraph before the second paragraph numbered 一。, where the 說 begin (外儲說左上/左下, which "
            "print no 右經 label).",
            "初見秦 (ch. 1) is also found in 戰國策・秦策一 as a speech of Zhang Yi; the Wikisource page notes it may have "
            "entered the Han Feizi by mistake. It is kept (an argumentative memorial, not a story collection) and flagged in "
            "each of its segments.",
            "Completeness check (verify.py): every juan compared with zh.wikisource 韓非子 (四庫全書本) (source "
            "ws-hanfeizi-skqs; for juan 7 and 8 without their 說林 parts): similarity 0.96–0.98 per juan. Three places "
            "where the main version seems to omit words carry variant notes quoting the 四庫本: 難二 (6 characters), "
            "難勢 (31 characters: 今曰堯舜得勢而治…非一人之所得設也) and 飭令 (57 characters: 其能勝其害…言此謂易攻).",
            "Editor's structural notes (整理者註) mark the speakers in 存韓 (paragraphs 4–9 are Li Si's memorials and a "
            "narrative line) and the case / 或曰 refutation structure of 難一–難四, so that later claim extraction does "
            "not attribute the refuted views to the book.",
            "hanfeizi.10.05 (十過, the story of Zhi Bo) is 1,617 characters, slightly above the ~1,500 target; it is one "
            "narrative paragraph on the page and is kept whole.",
        ],
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return mozi, hanfeizi


def main() -> None:
    mz, mz_stats = mozi_segments()
    hf, hf_stats = hanfei_segments()
    add_variant_notes(mz, "mozi")
    add_variant_notes(hf, "hanfeizi")
    for s in sources():
        write_source(s)
    w_mozi, w_hf = works(mz_stats, hf_stats)
    for wid in ("mozi", "hanfeizi"):
        # write_work() carries existing records over unchanged.  Records that are not yet
        # committed are this script's own output: drop them so that the build depends on the
        # cache only.  Committed records are left in place (they are immutable).
        path = SEGMENTS / f"{wid}.json"
        if path.exists() and _git_head_segments(path) is None:
            path.unlink()
    write_work(w_mozi, mz)
    write_work(w_hf, hf)
    print("mozi", len(mz), "segments;", mz_stats["with_en"], "with Mei English")
    print("hanfeizi", len(hf), "segments; jing:", hf_stats["jing"])


if __name__ == "__main__":
    main()
