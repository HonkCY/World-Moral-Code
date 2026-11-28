"""Build the Xiaojing and Xunzi corpus files from cached downloads (group confucian-xiaojing-xunzi).

    python3 -I curation/phase3/acquire/confucian-xiaojing-xunzi/fetch_all.py   # fill the cache once
    python3 -I curation/phase3/acquire/confucian-xiaojing-xunzi/build.py       # deterministic build

Inputs (all under .cache/sources/confucian-xiaojing-xunzi/, see fetch_all.py):
  zhws/xiaojing/yuzhu-xiaojing.wiki     zh.wikisource 御注孝經 (經文 + 唐玄宗御注 in {{*|…}})
  zhws/xiaojing/jinwen-xiaojing.wiki    zh.wikisource 今文孝經 (compared; variant notes only)
  enws/sbe3-pages/0499-0522.wiki        en.wikisource, SBE vol. 3 pp. 465-488 (Legge, The Hsiâo King)
  zhws/xunzi/NN-<篇>.wiki               zh.wikisource 荀子 (32 chapter pages; 楊倞注 in {{*|…}} where given)
  zhws/xunzi-skqs/NN.wiki               zh.wikisource 荀子 (四庫全書本): 楊倞注 for the 11 chapters whose
                                        main transcription has none (see skqs.py)
  archive/dubs-dli-{103953,280269}_abbyy.gz  archive.org OCR of Dubs 1928 (see dubs.py,
                                        dubs_page_choice.json, dubs_align.json)
Check afterwards with verify.py and `python3 -m cekb corpus-check xiaojing xunzi`.
Outputs: data/corpus/sources/*.json, data/corpus/works/{xiaojing,xunzi}.json,
         data/corpus/segments/{xiaojing,xunzi}.json
"""
from __future__ import annotations

import difflib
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
from wikitext import (normalise_en, remove_template, render_en, split_args,  # noqa: E402
                      strip_comments, strip_noinclude, template_end, zh_notes)

GROUP = "confucian-xiaojing-xunzi"
CACHE = ROOT / ".cache" / "sources" / GROUP
LOG = json.loads((CACHE / "fetch-log.json").read_text(encoding="utf-8"))
SCRIPT = f"curation/phase3/acquire/{GROUP}/build.py"
AGENT = "agent:claude-opus-5-5"
ACQUIRED_AT = "2026-11-19"
TRAD = SYS = "confucianism"


def read(rel: str) -> str:
    return (CACHE / rel).read_text(encoding="utf-8")


def sha(rel: str) -> str:
    return hashlib.sha256((CACHE / rel).read_bytes()).hexdigest()


def retrieved(rels: list[str]) -> str:
    return max(LOG[r]["retrieved_at"] for r in rels)[:10]


def revid(html_rel: str) -> str:
    m = re.search(r'"wgCurRevisionId":(\d+)', read(html_rel))
    return m.group(1) if m else "?"


# =============================================================== Xiaojing
XJ_TITLES = []          # filled by parse_yuzhu: [(chapter title, short name)]
ZH_PUNCT = re.compile(r"[，。、；：？！「」『』“”‘’《》〈〉（）()︰:,.;!?·‧…—\-\s]")
# graphic variants that do not change the reading (used only to decide which differences
# between the two Wikisource transcriptions are worth a per-segment note)
GRAPHIC = {frozenset(p) for p in ["毀毁", "修脩", "於于", "祿禄", "為爲", "內内", "兇凶", "悅悦", "眾衆",
                                  "戚慼", "槨椁", "踴踊"]}


def parse_yuzhu() -> list[dict]:
    t = read("zhws/xiaojing/yuzhu-xiaojing.wiki")
    body = t.split("==御注孝經==", 1)[1].split("==孝經音略==", 1)[0]
    parts = re.split(r"^===\s*(.+?)\s*===\s*$", body, flags=re.M)
    out = []
    for k in range(1, len(parts), 2):
        title = parts[k]
        text, notes, variants = zh_notes(parts[k + 1].strip())
        if variants:
            raise ValueError("unexpected variant template in 御注孝經")
        out.append({"title": title, "text": text, "notes": notes})
    if len(out) != 18:
        raise ValueError(f"expected 18 chapters, got {len(out)}")
    return out


def parse_jinwen() -> list[tuple[str, str]]:
    t = read("zhws/xiaojing/jinwen-xiaojing.wiki")
    parts = re.split(r"^==\s*(.+?)\s*==\s*$", t, flags=re.M)
    out = []
    for k in range(1, len(parts), 2):
        body, _ = remove_template(parts[k + 1], "十三經|PD-old")
        out.append((parts[k], re.sub(r"\s+", "", body)))
    if len(out) != 18:
        raise ValueError("今文孝經: expected 18 chapters")
    return out


def _plain_map(s: str) -> tuple[str, list[int]]:
    """Strip punctuation; return (plain, index of each plain char in s)."""
    plain, idx = [], []
    for i, c in enumerate(s):
        if not ZH_PUNCT.match(c):
            plain.append(c)
            idx.append(i)
    return "".join(plain), idx


def xj_variant_notes(ours: str, other: str) -> list[str]:
    """Notes for non-graphic differences between the two Wikisource transcriptions."""
    a, ai = _plain_map(ours)
    b, bi = _plain_map(other)
    notes = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and i2 - i1 == j2 - j1 and all(
                frozenset((x, y)) in GRAPHIC for x, y in zip(a[i1:i2], b[j1:j2])):
            continue
        # context: 6 plain characters either side, shown in each transcription's own punctuation
        ca1, ca2 = max(0, i1 - 6), min(len(a), i2 + 6)
        cb1, cb2 = max(0, j1 - 6), min(len(b), j2 + 6)
        sa = ours[ai[ca1]:ai[ca2 - 1] + 1]
        sb = other[bi[cb1]:bi[cb2 - 1] + 1]
        notes.append(f"異文：維基文庫《今文孝經》頁作「{sb}」，本段（《御注孝經》頁）作「{sa}」。")
    return notes


SBE_PAGES = list(range(499, 523))
REF_RE = re.compile(r"<ref(?:\s+(name|follow)\s*=\s*\"([^\"]+)\")?\s*>(.*?)</ref>", re.S)
HEADING_RE = re.compile(r"\{\{c\|\{\{sc\|Chapter ([IVXL]+)\.")
MARK_A, MARK_B = "\ue000", "\ue001"


def parse_legge() -> tuple[dict, dict]:
    """Return ({chapter_no: {text, notes, anchors}}, {page: pagequality level}).

    The 24 pages are joined as ProofreadPage transclusion does (with a space); chapters are cut at
    their printed headings ({{c|{{sc|Chapter N.…), which are present for all 18 chapters (the
    <section> tags are incomplete on this index and are ignored)."""
    quality, bodies, afterword = {}, [], None
    for n in SBE_PAGES:
        raw = read(f"enws/sbe3-pages/{n:04d}.wiki")
        q = re.search(r'<pagequality level="(\d)"', raw)
        quality[n] = int(q.group(1)) if q else None
        body = strip_comments(strip_noinclude(raw))
        if n == 522:
            body, afterword = body.split("{{smaller block/s}}", 1)
            afterword = afterword.split("{{smaller block/e}}", 1)[0]
            body = body.replace("{{dhr}}\n{{rule|10em}}\n{{dhr}}", "")
        bodies.append(re.sub(r'<section (?:begin|end)="[^"]*"\s*/>', "", body))
    wt = " ".join(bodies)
    notes: list[str] = []
    named: dict[str, int] = {}

    def ref(m: re.Match) -> str:
        kind, name, content = m.group(1), m.group(2), m.group(3)
        if kind == "follow":
            notes[named[name]] += " " + content
            return ""
        notes.append(content)
        if kind == "name":
            named[name] = len(notes) - 1
        return f"{MARK_A}{len(notes) - 1}{MARK_B}"
    wt = REF_RE.sub(ref, wt)
    if "<ref" in wt:
        raise ValueError("unparsed <ref>")
    heads = list(HEADING_RE.finditer(wt))
    if [_roman(i) for i in range(1, 19)] != [h.group(1) for h in heads]:
        raise ValueError("chapter headings not found in order: " + str([h.group(1) for h in heads]))
    before = render_en(re.sub(MARK_A + r"\d+" + MARK_B, "", wt[:heads[0].start()]))
    if normalise_en(before) not in ("THE HSIÂO KING.", ""):
        raise ValueError("unexpected text before chapter I: " + before[:80])
    out = {}
    for k, h in enumerate(heads):
        chunk = wt[h.start():heads[k + 1].start() if k + 1 < len(heads) else len(wt)]
        text = _en_paragraphs(chunk)
        anchors, plain, ids, i = [], [], [], 0
        while i < len(text):
            if text[i] == MARK_A:
                j = text.index(MARK_B, i)
                ids.append(int(text[i + 1:j]))
                anchors.append(len(plain))
                i = j + 1
                continue
            plain.append(text[i])
            i += 1
        out[k + 1] = {"text": "".join(plain), "notes": [_en_note(notes[x]) for x in ids], "anchors": anchors}
    out[18]["notes"].append(_en_note(afterword))
    out[18]["anchors"].append(len(out[18]["text"]))
    return out, quality


def _en_paragraphs(wt: str) -> str:
    """Plain text with one line per paragraph / verse line.

    The transcription marks paragraph breaks inconsistently with a blank line or a single newline
    (a new paragraph of a continuing speech starts with ' in Legge's print), so every newline of
    the page text is kept as a line break; pages are joined with a space (as ProofreadPage does);
    <poem> keeps its line breaks; block templates ({{c}}, {{center block}}, {{dhr}}, {{nop}},
    {{parabr}}) start a new line."""
    wt = re.sub(r"<poem>(.*?)</poem>", lambda m: "\n" + m.group(1).strip("\n") + "\n", wt, flags=re.S)
    out, i = [], 0
    while i < len(wt):
        if wt.startswith("{{", i):
            e = template_end(wt, i)
            name = split_args(wt[i + 2:e - 2])[0].strip()
            if name in ("c", "center", "center block"):
                out.append("\n" + wt[i:e] + "\n")
            elif name in ("dhr", "nop", "parabr"):
                out.append("\n")
            else:
                out.append(wt[i:e])
            i = e
            continue
        out.append(wt[i])
        i += 1
    return normalise_en(render_en("".join(out)))


def _en_note(wt: str) -> str:
    return _en_paragraphs(wt)


def build_xiaojing() -> tuple[dict, list[dict]]:
    yz = parse_yuzhu()
    jw = parse_jinwen()
    legge, quality = parse_legge()
    segs = []
    for i, ch in enumerate(yz, 1):
        m = re.match(r"(.+章)第(.+)$", ch["title"])
        name, numz = m.group(1), m.group(2)
        lg = legge[i]
        seg = {
            "id": f"xiaojing.{i:02d}", "work": "xiaojing",
            "label": f"孝經・{ch['title']}", "label_zh": f"《孝經・{name}》第{numz}",
            "tradition": TRAD, "system": SYS,
            "locators": {"conventional": f"{name}第{numz}", "chapter": i, "legge_sbe3": f"ch. {_roman(i)}"},
            "context": ["孝經（今文十八章）", "御注孝經"],
            "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-yuzhu-xiaojing", "text": ch["text"]},
                      {"role": "translation", "lang": "en", "source_id": "ws-legge-hsiao-king", "text": lg["text"]}],
            "commentaries": [
                {"interpreter_ref": "tang-xuanzong", "source_id": "ws-yuzhu-xiaojing", "lang": "lzh",
                 "blocks": [b for _, b in ch["notes"]], "anchors": [a for a, _ in ch["notes"]],
                 "layer": "tradition_commentary",
                 "note": "唐玄宗御注（以小字夾注於經文中）；anchors[i] 為注文 i 所附經文之字元位置（original 文字中，注文印於該位置之後）。"},
            ],
        }
        if lg["notes"]:
            seg["commentaries"].append(
                {"interpreter_ref": "james-legge", "source_id": "ws-legge-hsiao-king", "lang": "en",
                 "blocks": lg["notes"], "anchors": lg["anchors"], "layer": "scholarly",
                 "note": "Legge's footnotes (SBE vol. 3, 1879); anchors[i] = character offset in the English "
                         "translation text after which footnote i is marked."
                         + (" The last block is Legge's note printed after ch. XVIII (on Sima Guang's "
                            "22-chapter text)." if i == 18 else "")})
        jt, jtext = jw[i - 1]
        notes = xj_variant_notes(ch["text"], jtext)
        if notes:
            seg["notes"] = notes
        segs.append(seg)
    lvl = sorted(set(quality.values()))
    meta = {
        "id": "xiaojing", "title_zh": "孝經", "title_orig": "孝經", "title_en": "Classic of Filial Piety (Xiaojing)",
        "collection": "confucian-classics", "tradition": TRAD, "system": SYS,
        "layer": "primary_text", "genre": "classic",
        "authority_zh": "儒家經書，十三經之一；唐玄宗親為作注（御注）並頒行天下，宋代以後收入《十三經注疏》，歷代用為童蒙與科舉教材。",
        "date_zh": "成書年代不詳，一般認為在戰國晚期至秦漢之際，作者舊說為孔子、曾子或其門人；今文十八章本為漢代以來通行本。唐玄宗御注初成於開元十年（722），天寶二年（743）重注。",
        "languages": ["lzh", "en"],
        "sources": ["ws-yuzhu-xiaojing", "ws-legge-hsiao-king", "ws-jinwen-xiaojing"],
        "unitization_zh": "以今文《孝經》十八章為單位，一章一段（xiaojing.01–xiaojing.18）。唐玄宗御注與 Legge 英譯腳注分別列於 commentaries，並以字元位置（anchors）標示注文所附之處。",
        "coverage": {"complete": True,
                     "scope_zh": "今文《孝經》全部十八章：經文、唐玄宗御注（全部）、Legge 英譯（全部）及其腳注。",
                     "excluded_zh": None},
        "translation_note_zh": "英譯為 James Legge, The Hsiâo King（《東方聖書》第 3 冊，1879，公有領域），取自英文維基文庫依原書掃描校對之本；Legge 的腳注另列為學術注釋層（james-legge）。",
        "notes": [
            "Original text and commentary: zh.wikisource page 御注孝經 (section 御注孝經, chapters 開宗明義章第一 … 喪親章第十八). "
            "The emperor's preface (孝經序) and the phonetic list at the end of the page (孝經音略) are not chapters of the classic and are not segmented.",
            "Cleaning (Chinese): wikitext {{*|…}} small-type notes were moved out of the classic text into commentaries "
            "(order and position kept as anchors); all whitespace removed; punctuation kept as transcribed "
            "(the transcription quotes speech inconsistently, e.g. ch. 1 has no 「」).",
            "Variant check: the classic text was compared with zh.wikisource 今文孝經 (punctuation ignored). Apart from graphic "
            "variants (毀/毁, 修/脩, 於/于, 祿/禄, 為/爲, 內/内, 兇/凶, 悅/悦, 眾/衆, 戚/慼, 槨/椁, 踴/踊), the two differ only in "
            "ch. 9 (來助祭 / 來祭; 以養其父母 / 以養父母); these are recorded as segment notes. The 御注 text follows the reading of the "
            "Tang commentary (no 助, no 其).",
            "Cleaning (English): Wikisource page wikitext from Page:Sacred Books of the East - Volume 3.djvu/499–522 "
            "(book pp. 465–488); <noinclude> headers/footers, running heads and page numbers dropped; "
            "templates rendered to their printed text ({{sc}}, {{sp}}, {{c}}, {{tooltip}} → first argument, "
            "i.e. the pinyin tooltips added by Wikisource editors are dropped; {{bl/il|Z}} blackletter Z and ''K'' "
            "italic K of Legge's romanisation are rendered as plain Z and K; {{SIC|a|b}} → a as printed); "
            "wiki links reduced to their displayed text; footnotes (<ref>) moved to commentaries with anchors, "
            "notes continued across pages (<ref follow>) joined; hyphenation across pages ({{hws}}/{{hwe}}) joined; "
            "paragraphs joined by single newlines, verse lines kept on separate lines; the book title "
            "'THE HSIÂO KING.' before ch. I dropped.",
            f"Wikisource proofreading status of the 24 SBE pages used: pagequality levels {lvl} "
            "(3 = proofread, 4 = validated).",
        ],
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return meta, segs


def _roman(n: int) -> str:
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


# ================================================================== Xunzi
XUNZI = ("勸學篇 修身篇 不苟篇 榮辱篇 非相篇 非十二子篇 仲尼篇 儒效篇 王制篇 富國篇 王霸篇 "
         "君道篇 臣道篇 致士篇 議兵篇 彊國篇 天論篇 正論篇 禮論篇 樂論篇 解蔽篇 正名篇 性惡篇 "
         "君子篇 成相篇 賦篇 大略篇 宥坐篇 子道篇 法行篇 哀公篇 堯問篇").split()
CN = "一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四 十五 十六 十七 十八 十九 二十 二十一 二十二 二十三 " \
     "二十四 二十五 二十六 二十七 二十八 二十九 三十 三十一 三十二".split()
JUAN = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 3, 8: 4, 9: 5, 10: 6, 11: 7, 12: 8, 13: 9, 14: 9, 15: 10,
        16: 11, 17: 11, 18: 12, 19: 13, 20: 14, 21: 15, 22: 16, 23: 17, 24: 17, 25: 18, 26: 18, 27: 19,
        28: 20, 29: 20, 30: 20, 31: 20, 32: 20}


def parse_xunzi_chapter(no: int) -> dict:
    title = XUNZI[no - 1]
    t = read(f"zhws/xunzi/{no:02d}-{title}.wiki")
    m = re.search(r"\{\{\s*Header2?\s*[|\n]", t)
    e = template_end(t, m.start())
    header = t[m.start():e]
    body = t[:m.start()] + t[e:]
    body, _ = remove_template(body, "footer|PD-old")
    # 楊倞's notes on the chapter title sit in the header's section= parameter
    title_notes = []
    for arg in split_args(header[2:-2])[1:]:
        k, _, v = arg.partition("=")
        if k.strip() == "section":
            v = re.sub(r"\[\[([^\]|]*)\]\]", r"\1", v)
            sec_text, sec_notes, _ = zh_notes(v)
            if not sec_text.startswith(title):
                raise ValueError(f"{title}: header section {sec_text!r}")
            title_notes = [b for _, b in sec_notes]
    paras = []
    carry: list[str] = []
    for block in re.split(r"\n[ \t　]*\n", body):
        if not block.strip():
            continue
        text, notes, variants = zh_notes(block)
        if not text:                      # a block holding only notes: attach to the next paragraph
            carry += [b for _, b in notes]
            continue
        notes = [(0, b) for b in carry] + notes
        carry = []
        paras.append({"text": text, "notes": notes, "variants": variants})
    if carry:
        raise ValueError(f"{title}: trailing notes without text")
    # two transcription families: 「」 quotation marks (with Yang Liang's notes, 爲-forms) vs “” (no notes)
    family = "plain" if t.count("“") > 0 and t.count("「") == 0 else "annotated"
    return {"no": no, "title": title, "title_notes": title_notes, "paras": paras, "family": family}


def siku_notes(chapters: list[dict]) -> dict[int, dict]:
    """Yang Liang's notes from the Siku transcription for chapters without notes (see skqs.py)."""
    import skqs
    by_juan: dict[int, list[int]] = {}
    for no, j in skqs.TARGETS.items():
        by_juan.setdefault(j, []).append(no)
    out = {}
    for j, nos in sorted(by_juan.items()):
        res = skqs.anchor_notes(j, [(no, [p["text"] for p in chapters[no - 1]["paras"]]) for no in sorted(nos)])
        out.update(res)
    return out


def build_xunzi(dubs: dict[str, dict]) -> tuple[dict, list[dict]]:
    segs = []
    chapters = [parse_xunzi_chapter(no) for no in range(1, 33)]
    with_notes = [c["no"] for c in chapters if c["title_notes"] or any(p["notes"] for p in c["paras"])]
    sk = siku_notes(chapters)
    if set(sk) & set(with_notes):
        raise ValueError("Siku notes requested for a chapter that already has notes")
    for ch in chapters:
        no, title = ch["no"], ch["title"]
        short = title[:-1]                   # 勸學篇 -> 勸學
        width = 3 if len(ch["paras"]) >= 100 else 2
        for pi, p in enumerate(ch["paras"], 1):
            sid = f"xunzi.{no:02d}.{pi:0{width}d}"
            seg = {
                "id": sid, "work": "xunzi",
                "label": f"荀子・{title}第{CN[no - 1]} 第{pi}段",
                "label_zh": f"《荀子・{short}》第 {pi} 段",
                "tradition": TRAD, "system": SYS,
                "locators": {"conventional": f"{short} {pi}", "chapter": no, "paragraph": pi,
                             "wikisource": f"荀子/{title}"},
                "group": f"xunzi.{no:02d}",
                "context": ["荀子", f"卷第{CN[JUAN[no] - 1]}", f"{title}第{CN[no - 1]}"],
                "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-xunzi", "text": p["text"]}],
            }
            d = dubs.get(sid)
            if d:
                seg["texts"].append({"role": "translation", "lang": "en", "source_id": "dubs-1928",
                                     "text": d["text"]})
                if d.get("note"):
                    seg.setdefault("notes", []).append(d["note"])
            blocks, anchors = [], []
            if pi == 1 and ch["title_notes"]:
                blocks += ch["title_notes"]
                anchors += [None] * len(ch["title_notes"])
            blocks += [b for _, b in p["notes"]]
            anchors += [a for a, _ in p["notes"]]
            if blocks:
                seg["commentaries"] = [{
                    "interpreter_ref": "yang-liang", "source_id": "ws-xunzi", "lang": "lzh",
                    "blocks": blocks, "anchors": anchors, "layer": "tradition_commentary",
                    "note": "楊倞注（轉錄本以小字夾注）；anchors[i] 為注文 i 所附經文之字元位置（original 文字中，注文印於該位置之後）；"
                            "null 表示該注附於篇名。"}]
            if no in sk:
                r = sk[no]
                sb, sa, approx = [], [], []
                if pi == 1 and r["title"]:
                    sb += r["title"]
                    sa += [None] * len(r["title"])
                for k, note, ap in r["paras"].get(pi - 1, []):
                    if ap:
                        approx.append(len(sb))
                    sb.append(note)
                    sa.append(k)
                if sb:
                    c = {"interpreter_ref": "yang-liang", "source_id": "ws-xunzi-skqs", "lang": "lzh",
                         "blocks": sb, "anchors": sa, "layer": "tradition_commentary",
                         "note": "楊倞注，取自維基文庫《荀子》四庫全書本（無標點）之 {{SK notes}} 夾注；本段經文所據轉錄本無注，"
                                 "故以四庫本經文與本段經文逐字比對（difflib）定出注文位置：anchors[i] 為注文 i 所附經文之字元位置，"
                                 "null 表示該注附於篇名。四庫本與本段經文文字不盡相同。"}
                    if approx:
                        c["anchors_approximate"] = approx
                        c["note"] += f"anchors_approximate 所列注文（{len(approx)} 條）之前一字落在兩本不能對齊處，位置為近似。"
                    seg.setdefault("commentaries", []).append(c)
            for off, a, b in p["variants"]:
                ctx = p["text"][max(0, off - 8):off + len(a) + 8]
                seg.setdefault("notes", []).append(
                    f"異文：維基文庫轉錄者於「{ctx}」之「{a}」字標注「一作『{b}』」（{{{{另}}}} 模板）；本段文字取「{a}」。")
            segs.append(seg)
    fam = {c["no"]: c["family"] for c in chapters}
    plain = [n for n in range(1, 33) if fam[n] == "plain"]
    no_notes = [n for n in range(1, 33) if n not in with_notes and n not in sk]
    dubs_books = sorted({int(k.split(".")[1]) for k in dubs})
    per_ch = {}
    for sg in segs:
        no = int(sg["id"].split(".")[1])
        n_all, n_en = per_ch.get(no, (0, 0))
        per_ch[no] = (n_all + 1, n_en + (1 if sg["id"] in dubs else 0))
    dubs_cov = "; ".join(f"{XUNZI[n - 1][:-1]} {e}/{a}" for n, (a, e) in sorted(per_ch.items()) if e)
    no_en = [n for n, (a, e) in sorted(per_ch.items()) if not e]
    part_en = [n for n, (a, e) in sorted(per_ch.items()) if 0 < e < a]
    meta = {
        "id": "xunzi", "title_zh": "荀子", "title_orig": "荀子", "title_en": "Xunzi (The Works of Hsüntze)",
        "collection": "confucian-masters", "tradition": TRAD, "system": SYS,
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "先秦儒家主要典籍之一，出自荀況（荀卿）及其後學；西漢劉向校定，唐楊倞重編為二十卷並作注。歷代未列入經書，但為儒學禮論、性惡論與教化思想的根本文獻。",
        "date_zh": "戰國晚期（約前 3 世紀）；劉向（前 1 世紀）校定三十二篇；楊倞注序於唐元和十三年（818）。",
        "languages": ["lzh", "en"] if dubs else ["lzh"],
        "sources": ["ws-xunzi", "ws-xunzi-skqs"] + (["dubs-1928"] if dubs else []),
        "unitization_zh": "依維基文庫轉錄本的段落：三十二篇各段為一單位，編號 xunzi.篇號.段號（如 xunzi.01.03；〈大略〉逾百段，段號用三位數），group 為該篇（xunzi.01）。楊倞注列於 commentaries，以字元位置標示所附經文。",
        "coverage": {"complete": True,
                     "scope_zh": "全部三十二篇經文（維基文庫本，與四庫全書本逐卷比對無缺段）。"
                                 f"楊倞注：主轉錄本附注之 {len(with_notes)} 篇全部收入；主轉錄本無注之 {len(sk)} 篇，另取四庫全書本轉錄之注文對齊附入"
                                 f"（共 {sum(len(r['title']) + sum(len(v) for v in r['paras'].values()) for r in sk.values())} 條）。"
                                 + (f"Dubs 英譯（1928）：{len(dubs)} 段附英譯，分布於 {len(dubs_books)} 篇（{dubs_cov}）。" if dubs else ""),
                     "excluded_zh": ("楊倞注缺於 " + str(len(no_notes)) + " 篇（第 " + "、".join(str(n) for n in no_notes)
                                     + " 篇）：主轉錄本、四庫全書本轉錄與四部叢刊本（景宋本）掃描轉錄之抽查頁皆無注文；"
                                     "楊倞〈荀子序〉與劉向〈敘錄〉不在三十二篇內，未收。"
                                     + (("Dubs 為節譯本：其未譯之 " + str(len(no_en)) + " 篇（第 " + "、".join(map(str, no_en))
                                         + " 篇）無英譯；節譯之 " + str(len(part_en)) + " 篇（第 " + "、".join(map(str, part_en))
                                         + " 篇）僅部分段落有英譯。") if dubs else "英譯未收（見報告）。"))},
        "translation_note_zh": ("英譯為 Homer H. Dubs, The Works of Hsüntze（London: Probsthain, 1928；美國已屬公有領域），"
                                "取自 archive.org 所藏印度數位圖書館掃描本之 OCR 文字，保留 OCR 錯誤未改；Dubs 為節譯，"
                                "段落與中文段落以人工比對對齊。") if dubs else None,
        "notes": [
            "Text: zh.wikisource 荀子 (main version), 32 chapter subpages 荀子/勸學篇 … 荀子/堯問篇; the base edition is not stated on the pages.",
            "The transcription is composite: chapters " + ", ".join(str(n) for n in range(1, 33) if fam[n] == "annotated")
            + " are a punctuated text with 「」 quotation marks, mostly 爲-forms and (except ch. 20) Yang Liang's notes as small type; chapters "
            + ", ".join(str(n) for n in plain)
            + " are a different punctuated text without notes (為-forms, “” quotation marks).",
            "Completeness check: each juan was compared with zh.wikisource 荀子 (四庫全書本) (punctuation and notes removed, "
            "difflib); similarity 0.94–0.97 per juan with no missing passage in the main text (the only longer differences "
            "are a homoeoteleuton omission in the Siku text of 非相, the Siku's interpolated 解蔽 phrase, a 天論 phrase "
            "absent from the Siku, and one transposed sentence in 大略).",
            "Cleaning: wikitext {{*|…}} small-type notes moved out of the text into commentaries (positions kept as anchors; "
            "notes printed in the page header after the chapter title are attached to paragraph 1 with anchor null; "
            "a paragraph holding only notes is attached to the following paragraph at anchor 0); "
            "-{…}- language-converter guards removed (content kept); {{另|A|B}} → A, the variant B kept as a segment note; "
            "all whitespace removed; punctuation kept as transcribed.",
            "Paragraphs = blocks separated by blank lines in the page wikitext (MediaWiki paragraph semantics).",
            "Yang Liang's notes for chapters " + ", ".join(str(n) for n in sorted(sk)) + " come from the Siku quanshu "
            "transcription (source ws-xunzi-skqs), whose classic text differs from ours in readings and graphic forms: "
            "the Siku text without notes was aligned with our text without punctuation (difflib), and each note "
            "anchored after our character matching the Siku character it follows (and after closing punctuation). "
            f"{sum(r['approx'] for r in sk.values())} of the notes fall after an unmatched stretch and are anchored "
            "approximately (listed per segment in anchors_approximate).",
        ] + ([
            "English: Homer H. Dubs, The Works of Hsüntze (1928), OCR of two archive.org scans (see source dubs-1928). "
            "Dubs's paragraphs are his own; his translation was cut to the Wikisource paragraphs by hand "
            "(curation/phase3/acquire/confucian-xiaojing-xunzi/dubs_align.json: one start snippet per segment). "
            "Where Dubs omits part of a paragraph, joins two paragraphs in one sentence or places a passage elsewhere "
            "(議兵 22–24 inside his Book XIX), the segment carries a note.",
            "Long-segment warnings of corpus-check on Xunzi segments come from the English: the Chinese paragraphs are "
            "≤ 1,559 characters, Dubs's English for them runs to ~6–7 times that length (paragraph = unit fixed by the assignment).",
        ] if dubs else []),
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return meta, segs


# ================================================================ sources
def sources(dubs_used: bool) -> list[dict]:
    zh_lic = ("Classical text and commentary: public domain (pages tagged {{PD-old}}). Wikisource site text: "
              "CC BY-SA 4.0 (site footer: 「本站的全部文字在知识共享 署名-相同方式共享 4.0协议之条款下提供」).")
    en_lic = ("Translation published 1879: public domain. Wikisource site text: CC BY-SA 4.0 (site footer: "
              "'Text is available under the Creative Commons Attribution-ShareAlike License').")
    out = []
    r = ["zhws/xiaojing/yuzhu-xiaojing.wiki"]
    out.append({
        "id": "ws-yuzhu-xiaojing", "title": "御注孝經（唐玄宗注）— 中文維基文庫轉錄本",
        "urls": ["https://zh.wikisource.org/wiki/%E5%BE%A1%E6%B3%A8%E5%AD%9D%E7%B6%93",
                 f"https://zh.wikisource.org/w/index.php?title=%E5%BE%A1%E6%B3%A8%E5%AD%9D%E7%B6%93&oldid={revid('zhws/html/yuzhu-xiaojing.html')}"],
        "retrieved_at": retrieved(r), "version": f"zh.wikisource revision {revid('zhws/html/yuzhu-xiaojing.html')}",
        "sha256": {r[0]: sha(r[0])}, "edition": "唐玄宗《御注孝經》今文十八章，經文與注；維基文庫轉錄（頁面未標底本）",
        "translator": None, "language": "lzh", "license": zh_lic,
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/", "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Fetched as raw wikitext via /wiki/<title>?action=raw; revision id read from the rendered page fetched the same day.",
                  "Commentary marked with the small-type template {{*|…}}; it is kept separate from the classic text."]})
    r = ["zhws/xiaojing/jinwen-xiaojing.wiki"]
    out.append({
        "id": "ws-jinwen-xiaojing", "title": "今文孝經 — 中文維基文庫轉錄本",
        "urls": ["https://zh.wikisource.org/wiki/%E4%BB%8A%E6%96%87%E5%AD%9D%E7%B6%93",
                 f"https://zh.wikisource.org/w/index.php?title=%E4%BB%8A%E6%96%87%E5%AD%9D%E7%B6%93&oldid={revid('zhws/html/jinwen-xiaojing.html')}"],
        "retrieved_at": retrieved(r), "version": f"zh.wikisource revision {revid('zhws/html/jinwen-xiaojing.html')}",
        "sha256": {r[0]: sha(r[0])}, "edition": "《孝經》今文十八章，無注；維基文庫轉錄（頁面未標底本）",
        "translator": None, "language": "lzh", "license": zh_lic,
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/", "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Used only for comparison: textual (non-graphic) differences from the 御注孝經 text are quoted in segment notes.",
                  "Known defect: 諸侯章第三 ends with an unmatched closing quotation mark 」."]})
    pages = [f"enws/sbe3-pages/{n:04d}.wiki" for n in SBE_PAGES]
    revs = {n: revid(f"enws/html/sbe3-page-{n:04d}.html") for n in SBE_PAGES}
    h = hashlib.sha256("".join(sha(p) for p in pages).encode()).hexdigest()
    out.append({
        "id": "ws-legge-hsiao-king",
        "title": "James Legge (tr.), The Hsiâo King, in The Sacred Books of the East, vol. 3 (Oxford: Clarendon Press, 1879), pp. 465–488 — English Wikisource transcription",
        "urls": ["https://en.wikisource.org/wiki/Sacred_Books_of_the_East/Volume_3/The_Hsiao",
                 "https://en.wikisource.org/wiki/Index:Sacred_Books_of_the_East_-_Volume_3.djvu"]
                + [f"https://en.wikisource.org/w/index.php?title=Page:Sacred_Books_of_the_East_-_Volume_3.djvu/{n}&oldid={revs[n]}"
                   for n in SBE_PAGES],
        "retrieved_at": retrieved(pages), "version": "Page: namespace revisions " + ", ".join(f"{n}:{revs[n]}" for n in SBE_PAGES),
        "sha256": {"concat(sha256 of enws/sbe3-pages/0499-0522.wiki, in page order)": h},
        "edition": "Sacred Books of the East vol. 3 (1879), djvu pages 499–522 = book pp. 465–488",
        "translator": "James Legge", "language": "en", "license": en_lic,
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/", "redistributable": "yes",
        "attribution": "James Legge (1879); English Wikisource contributors (transcription)",
        "notes": ["Proofread transcription of the scanned volume (pagequality 3 on all pages used).",
                  "Footnotes are Legge's own and are kept as a separate scholarly commentary layer."]})
    xs = [f"zhws/xunzi/{i:02d}-{t}.wiki" for i, t in enumerate(XUNZI, 1)]
    xrevs = [revid(f"zhws/html/xunzi/{i:02d}-{t}.html") for i, t in enumerate(XUNZI, 1)]
    h = hashlib.sha256("".join(sha(p) for p in xs).encode()).hexdigest()
    out.append({
        "id": "ws-xunzi", "title": "荀子（楊倞注）— 中文維基文庫轉錄本（主版本，三十二篇子頁面）",
        "urls": ["https://zh.wikisource.org/wiki/%E8%8D%80%E5%AD%90"]
                + [f"https://zh.wikisource.org/wiki/%E8%8D%80%E5%AD%90/{t}" for t in XUNZI],
        "retrieved_at": retrieved(xs),
        "version": "zh.wikisource revisions " + ", ".join(f"{t}:{r}" for t, r in zip(XUNZI, xrevs)),
        "sha256": {"concat(sha256 of zhws/xunzi/01-32 *.wiki, in chapter order)": h},
        "edition": "《荀子》三十二篇（維基文庫主版本，題「周荀況撰，唐楊倞注」；底本未標，各篇轉錄來源不一，見 work notes）",
        "translator": None, "language": "lzh", "license": zh_lic,
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/", "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Yang Liang's commentary appears as small-type {{*|…}} notes in 19 of the 32 chapter pages.",
                  "Other Wikisource versions (四部叢刊本: unproofread bot OCR; 四庫全書本: unpunctuated, with image placeholders; "
                  "荀子集解: unproofread OCR without markup separating text and notes) were inspected and not used."]})
    import skqs as _s
    juans = sorted(set(_s.TARGETS.values()))
    sk_files = [f"zhws/xunzi-skqs/{j:02d}.wiki" for j in juans]
    sk_revs = {j: revid(f"zhws/html/xunzi-skqs/{j:02d}.html") for j in juans}
    out.append({
        "id": "ws-xunzi-skqs", "title": "荀子（四庫全書本，唐楊倞註）— 中文維基文庫轉錄本",
        "urls": ["https://zh.wikisource.org/wiki/%E8%8D%80%E5%AD%90_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)"]
                + [f"https://zh.wikisource.org/w/index.php?title=%E8%8D%80%E5%AD%90_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7{j:02d}&oldid={sk_revs[j]}"
                   for j in juans],
        "retrieved_at": retrieved(sk_files),
        "version": "zh.wikisource revisions " + ", ".join(f"卷{j:02d}:{sk_revs[j]}" for j in juans),
        "sha256": {"concat(sha256 of zhws/xunzi-skqs/<juan>.wiki for juan " + ",".join(map(str, juans)) + ")":
                   hashlib.sha256("".join(sha(p) for p in sk_files).encode()).hexdigest(),
                   "zhws/templates/Module-SKchar.lua": sha("zhws/templates/Module-SKchar.lua")},
        "edition": "《欽定四庫全書》子部儒家類《荀子》二十卷，唐楊倞註；維基文庫依四庫全書文字轉錄（無標點，頁首註明待依掃描本校對）",
        "translator": None, "language": "lzh", "license": zh_lic,
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/", "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Used only for Yang Liang's notes ({{SK notes|…}}) on the 11 chapters whose main transcription has none "
                  "(王制, 富國, 王霸, 議兵, 彊國, 天論, 正論, 禮論, 解蔽, 正名, 大略); the classic text of all chapters "
                  "comes from ws-xunzi. All 20 juan pages were also used for the completeness check of ws-xunzi.",
                  "{{SKchar|n}} (a character outside the normal fonts) rendered as the Unicode character that "
                  "Module:SKchar displays for n, or as 〓 where the module shows an image; {{YL|…}} (year link) → its text.",
                  "The juan pages carry the editors' request to proofread them against the Siku scans (未校對)."]})
    if dubs_used:
        import dubs as _d
        x1, x2 = "archive/dubs-dli-103953_abbyy.gz", "archive/dubs-dli-280269_abbyy.gz"
        _, choice = _d.pages()
        p2 = sorted(p for p, v in choice.items() if v == "280269")
        out.append({
            "id": "dubs-1928",
            "title": "Homer H. Dubs (tr.), The Works of Hsüntze (London: Arthur Probsthain, 1928; Probsthain's Oriental Series 16) — two archive.org scans (Digital Library of India) with ABBYY OCR",
            "urls": ["https://archive.org/details/in.ernet.dli.2015.103953",
                     "https://archive.org/details/in.ernet.dli.2015.280269",
                     "https://archive.org/download/in.ernet.dli.2015.103953/2015.103953.Works-Of-Hsuntze_abbyy.gz",
                     "https://archive.org/download/in.ernet.dli.2015.280269/2015.280269.Hsuntze-Works_abbyy.gz"],
            "retrieved_at": retrieved([x1, x2]),
            "version": "archive.org items in.ernet.dli.2015.103953 and in.ernet.dli.2015.280269 (OCR: ABBYY FineReader 11.0)",
            "sha256": {x1: sha(x1), x2: sha(x2)}, "edition": "1st edition, 1928, pp. 31-321 (Books I-XXIII and 'A Gloss')",
            "translator": "Homer H. Dubs (1892–1969)", "language": "en",
            "license": "Public domain in the United States (published 1928; US term expired 1 Jan 2024) and in life+50 "
                       "jurisdictions such as Taiwan (Dubs d. 1969). Still protected in life+60/70 jurisdictions "
                       "(India until 2029, UK/EU until 2039). Digital Library of India metadata of both scans: "
                       "dc.rights 'Out_of_copyright'.",
            "license_url": "https://archive.org/details/in.ernet.dli.2015.103953", "redistributable": "yes",
            "attribution": "Homer H. Dubs (1928); scans: Digital Library of India / Internet Archive",
            "notes": ["Text = the uncorrected ABBYY OCR of the scans, restricted to the main text block by character "
                      "coordinates and font size: running heads, page numbers, Wang Xianqian folio numbers, marginal "
                      "paragraph headings and footnotes removed; footnote reference marks (OCR'd as ® * ^ » … or raised "
                      "digits) removed; line-end hyphenation joined; OCR misreadings left as they are (verbatim rule).",
                      "Both scans are of the same 1928 printing; for each book page the scan whose OCR has fewer "
                      "non-dictionary words was used (frozen in curation/phase3/acquire/confucian-xiaojing-xunzi/"
                      f"dubs_page_choice.json): {len(p2)} of {len(choice)} pages from in.ernet.dli.2015.280269, "
                      "the rest from in.ernet.dli.2015.103953.",
                      "Dubs translated 19 of the 32 books, several only in part; his English is attached to the Xunzi "
                      "segments by hand alignment (dubs_align.json)."]})
    return out


# =================================================================== main
def load_dubs() -> dict[str, dict]:
    try:
        import dubs
    except ImportError:
        return {}
    return dubs.aligned_segments()


def reset_uncommitted(wid: str) -> None:
    """write_work() keeps any record already in the segments file. Our own files are rebuilt from
    the cache, so they are removed first -- but only while they are not committed (committed
    segments are immutable and must be carried over)."""
    path = SEGMENTS / f"{wid}.json"
    if path.exists() and _git_head_segments(path) is None:
        path.unlink()


def main() -> None:
    for wid in ("xiaojing", "xunzi"):
        reset_uncommitted(wid)
    dubs = load_dubs()
    for s in sources(bool(dubs)):
        write_source(s)
    meta, segs = build_xiaojing()
    write_work(meta, segs)
    meta, segs = build_xunzi(dubs)
    write_work(meta, segs)
    print("xiaojing", 18, "xunzi", len(segs), "dubs-aligned", len(dubs))


if __name__ == "__main__":
    main()
