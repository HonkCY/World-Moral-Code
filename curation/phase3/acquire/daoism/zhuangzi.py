"""Zhuangzi: zh.wikisource paragraphs + Legge (SBE 39-40) aligned per paragraph + Guo Xiang's notes.

Used by build.py.  Run directly to print an alignment report:
    python3 -I curation/phase3/acquire/daoism/zhuangzi.py [book ...]
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sacred  # noqa: E402
import zhws  # noqa: E402

CACHE = Path("/run/media/honk/Data/SideProjects/world-moral-code/.cache/sources/daoism")
ALIGN = HERE / "zhuangzi_legge_align.json"

CHAPTERS = ("逍遙遊 齊物論 養生主 人間世 德充符 大宗師 應帝王 駢拇 馬蹄 胠篋 在宥 天地 天道 天運 刻意 "
            "繕性 秋水 至樂 達生 山木 田子方 知北遊 庚桑楚 徐無鬼 則陽 外物 寓言 讓王 盜跖 說劍 漁父 "
            "列禦寇 天下").split()
NUMERALS = "一 二 三 四 五 六 七 八 九 十".split()


def cn_num(n: int) -> str:
    if n <= 10:
        return NUMERALS[n - 1]
    t, u = divmod(n, 10)
    return ("" if t == 1 else NUMERALS[t - 1]) + "十" + (NUMERALS[u - 1] if u else "")


def section(i: int) -> tuple[str, str]:
    """(內篇|外篇|雜篇, Legge's Part)"""
    if i <= 7:
        return "內篇", "Part I"
    if i <= 22:
        return "外篇", "Part II"
    return "雜篇", "Part III"


# ----------------------------------------------------------------- Chinese
def zh_chapter(i: int) -> list[dict]:
    t = CHAPTERS[i - 1]
    s = (CACHE / "zhws" / "raw" / f"莊子__{t}.wiki").read_text(encoding="utf-8")
    s, removed = zhws.remove_top_templates(s, {"header2", "Textquality", "footer"})
    out = []
    for p in zhws.paragraphs(s):
        text, notes, variants, refs = zhws.inline(p)
        if notes or refs:
            raise ValueError(f"unexpected note in 莊子/{t}")
        out.append({"text": text, "variants": variants})
    return out


# ----------------------------------------------------------------- Legge
def legge_file(i: int) -> Path:
    if i <= 17:
        return CACHE / "sacred-texts" / "tao" / "sbe39" / f"sbe39{121 + i:03d}.htm"
    return CACHE / "sacred-texts" / "tao" / "sbe40" / f"sbe40{i - 16:02d}.htm"


def legge_book(i: int) -> dict:
    d = sacred.parse(legge_file(i))
    paras = sacred.join_paragraphs(d["paras"])
    heads = [p for p in paras if p["kind"] != "p"]
    body = [p for p in paras if p["kind"] == "p"]
    # Book title heading = the last heading before the text (e.g. "Hsiâo-yâo Yû, or '…'")
    title = None
    for h in heads:
        if h["text"] and not re.match(r"^(THE|WRITINGS OF|BOOK|PART|THE TEXTS OF TAOISM)", h["text"]) \
                and h["text"] != "Footnotes":
            title = h
    return {"paras": body, "title": title, "footnotes": d["footnotes"], "heads": heads}


def _find(paras: list[dict], snippet: str, start: tuple[int, int]) -> tuple[int, int]:
    """Position (para index, offset) of the unique occurrence of snippet at/after start."""
    hits = []
    for k in range(start[0], len(paras)):
        t = paras[k]["text"]
        off = 0 if k > start[0] else start[1]
        j = t.find(snippet, off)
        while j >= 0:
            hits.append((k, j))
            j = t.find(snippet, j + 1)
    if len(hits) != 1:
        raise ValueError(f"snippet {snippet!r}: {len(hits)} occurrences after {start}")
    return hits[0]


def _slice(paras: list[dict], a: tuple[int, int], b: tuple[int, int] | None) -> dict:
    """English text between positions a and b, paragraphs joined with '\n'; footnote refs,
    image positions and pages carried along with offsets in the new text."""
    parts, fnrefs, marks = [], [], []
    end = b or (len(paras) - 1, len(paras[-1]["text"]))
    pos = 0
    for k in range(a[0], end[0] + 1):
        t = paras[k]["text"]
        lo = a[1] if k == a[0] else 0
        hi = end[1] if k == end[0] else len(t)
        if k == end[0] and b is not None and hi == 0:
            break
        piece = t[lo:hi]
        lead = len(piece) - len(piece.lstrip())
        piece_s = piece.strip()
        if not piece_s:
            continue
        if parts:
            pos += 1                       # the '\n'
        for o, f in paras[k]["fnrefs"]:
            if lo <= o <= hi and not (k == end[0] and b is not None and o == hi and hi != len(t)):
                fnrefs.append((pos + max(0, min(len(piece_s), o - lo - lead)), f))
        for o, pg in paras[k]["page_marks"]:
            if o <= lo:
                o = lo
            if o < hi or (o == lo):
                marks.append((pos + max(0, min(len(piece_s), o - lo - lead)), pg))
        parts.append(piece_s)
        pos += len(piece_s)
    # keep, for each offset, the last page mark at or before it
    clean = []
    for o, pg in sorted(marks, key=lambda x: x[0]):
        if clean and clean[-1][0] == o:
            clean[-1] = (o, pg)
        else:
            clean.append((o, pg))
    pages = []
    for _, pg in clean:
        if pg not in pages:
            pages.append(pg)
    return {"text": "\n".join(parts), "fnrefs": fnrefs, "pages": pages, "page_marks": clean}


def align_book(i: int, align: dict | None = None) -> list[dict]:
    align = align or json.loads(ALIGN.read_text(encoding="utf-8"))
    starts = align["books"][str(i)]
    zh = zh_chapter(i)
    if len(starts) != len(zh):
        raise ValueError(f"book {i}: {len(starts)} English starts for {len(zh)} Chinese paragraphs")
    lb = legge_book(i)
    paras = lb["paras"]
    pos = []
    cur = (0, 0)
    for s in starts:
        if s == "^":
            p = (0, 0)
        else:
            p = _find(paras, s, cur)
        if pos and p <= pos[-1]:
            raise ValueError(f"book {i}: snippet {s!r} out of order")
        pos.append(p)
        cur = (p[0], p[1] + 1)
    out = []
    for n, (z, p) in enumerate(zip(zh, pos)):
        nxt = pos[n + 1] if n + 1 < len(pos) else None
        en = _slice(paras, p, nxt)
        out.append({"n": n + 1, "zh": z, "en": en})
    return out


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI",
         "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX",
         "XXX", "XXXI", "XXXII", "XXXIII"]
ZH_SRC, GX_SRC, LEGGE_SRC = "ws-zhuangzi", "ws-zhuangzi-zhushu", "st-legge-sbe39-40"


def _cut(text: str, snippet: str, what: str) -> int:
    k = text.find(snippet)
    if k < 0 or text.find(snippet, k + 1) >= 0:
        raise ValueError(f"{what}: snippet {snippet!r} not found exactly once")
    return k


def _sub_en(en: dict, a: int, b: int | None) -> dict:
    """Part of an aligned English slice (character offsets a..b), with footnote refs re-based."""
    t = en["text"]
    b = len(t) if b is None else b
    piece = t[a:b]
    lead = len(piece) - len(piece.lstrip())
    piece = piece.strip()
    refs = [(o - a - lead, f) for o, f in en["fnrefs"] if a <= o < b or (b == len(t) and o == b)]
    refs = [(max(0, min(len(piece), o)), f) for o, f in refs]
    pg0 = None
    marks = []
    for o, pg in en["page_marks"]:
        if o <= a:
            pg0 = pg
        elif o < b:
            marks.append((o - a - lead, pg))
    marks = [(0, pg0)] + marks if pg0 is not None else marks
    pages = []
    for _, pg in marks:
        if pg not in pages:
            pages.append(pg)
    return {"text": piece, "fnrefs": refs, "pages": pages, "page_marks": marks}


def book_units(i: int, align: dict) -> list[dict]:
    """Aligned units of one Book after applying 'parts': each has zh (text, offset in the chapter's
    paragraph, variants), en, paragraph number and part number (or None)."""
    units = []
    for s in align_book(i, align):
        n, zh, en = s["n"], s["zh"], s["en"]
        cuts = align.get("parts", {}).get(f"{i}.{n}")
        if not cuts:
            units.append({"para": n, "part": None, "zh": zh["text"], "zh_off": 0,
                          "variants": zh["variants"], "en": en})
            continue
        zc = [0] + [_cut(zh["text"], c[0], f"{i}.{n} zh") for c in cuts] + [len(zh["text"])]
        ec = [0] + [_cut(en["text"], c[1], f"{i}.{n} en") for c in cuts] + [len(en["text"])]
        if zc != sorted(zc) or ec != sorted(ec):
            raise ValueError(f"{i}.{n}: part cuts out of order")
        for k in range(len(cuts) + 1):
            za, zb = zc[k], zc[k + 1]
            units.append({"para": n, "part": k + 1, "zh": zh["text"][za:zb], "zh_off": za,
                          "variants": [(o - za, kind, a, b) for o, kind, a, b in zh["variants"] if za <= o < zb],
                          "en": _sub_en(en, ec[k], ec[k + 1] if k + 1 < len(cuts) + 1 else None)})
    return units


# ----------------------------------------------------------------- Guo Xiang (南華真經註疏)
JUAN_NUM = None


def zhushu_juans() -> list[dict]:
    from common import cn_to_int
    out = []
    for j in range(1, 36):
        title = "南華真經註疏/卷" + cn_num(j)
        s = (CACHE / "zhws" / "raw" / f"南華真經註疏__卷{cn_num(j)}.wiki").read_text(encoding="utf-8")
        m = re.search(r"\{\{Novel\|\[\[\.\./\]\]\|卷[^|]*?第([一二三四五六七八九十]+)\|", s)
        if not m:
            raise ValueError(f"{title}: chapter number not found")
        chap = cn_to_int(m.group(1))
        body = s[s.index("<onlyinclude>") + len("<onlyinclude>"):s.index("</onlyinclude>")]
        lines = []
        for line in body.split("\n"):
            st = line.strip()
            if re.fullmatch(r"南華真經[註注]疏卷之[一二三四五六七八九十]+|河南郭象[註注]|唐西華法師成玄英疏|==[^=]+==", st):
                continue
            lines.append(line)
        # 成玄英疏 ({{annotation|〔疏〕…}}) is not used: remove it before parsing (one 疏 block in 卷五 carries
        # stray ''' markup, which is thus never read)
        joined, repaired = unnest_annotations("\n".join(lines))
        REPAIRS.extend(f"{title}: {r}" for r in repaired)
        joined, shu = zhws.remove_top_templates(joined, {"annotation"})
        text, notes, variants, refs = zhws.inline(joined)
        if variants or refs:
            raise ValueError(f"{title}: unexpected variants/refs")
        out.append({"juan": j, "title": title, "chapter": chap, "text": text, "notes": notes, "shu": len(shu)})
    return out


REPAIRS: list[str] = []


def unnest_annotations(s: str) -> tuple[str, list[str]]:
    """Repair a {{*|…}} note whose closing braces were typed after the following 疏 block
    ({{*|注… {{annotation|疏…}}}}): close the note before the nested block.  Markup only."""
    out, i, repaired = [], 0, []
    while True:
        k = s.find("{{*|", i)
        if k < 0:
            out.append(s[i:])
            break
        e = zhws.template_end(s, k)
        inner = s[k + 4:e - 2]
        j = inner.find("{{annotation|")
        if j >= 0:
            note = inner[:j].rstrip("\n")
            out.append(s[i:k] + "{{*|" + note + "}}\n\n" + inner[j:])
            repaired.append("closing braces of the note ending …" + zhws.WS.sub("", note)[-12:]
                            + " were placed after the following 疏 block; note closed before it")
        else:
            out.append(s[i:e])
        i = e
    return "".join(out), repaired


GX_MARK = re.compile(r"^[〔［][註注][〕］]")
NORM = str.maketrans({"爲": "為", "无": "無", "衞": "衛", "眞": "真", "旣": "既", "鯤": "鲲", "敎": "教",
                      "鼔": "鼓", "㝢": "宇", "劒": "劍", "强": "強", "淸": "清", "淨": "淨", "耼": "聃"})


def guoxiang_by_chapter() -> dict[int, dict]:
    """{chapter: {"text": 註疏 base text, "notes": [(offset, text)], "shu": count, "juans": [...]} }"""
    by: dict[int, dict] = {}
    for j in zhushu_juans():
        d = by.setdefault(j["chapter"], {"text": "", "notes": [], "shu": 0, "juans": [], "unmarked": []})
        base = len(d["text"])
        for o, kind, t in j["notes"]:
            if kind != "*":
                raise ValueError(f"{j['title']}: unexpected note kind {kind}")
            m = GX_MARK.match(t)
            if not m:
                d["unmarked"].append(t[:20])
            d["notes"].append((base + o, t[m.end():] if m else t))
        d["shu"] += j["shu"]
        d["text"] += j["text"]
        d["juans"].append(j["title"])
    return by


def map_offsets(src: str, dst: str, offsets: list[int]) -> tuple[list[int], float]:
    sm = difflib.SequenceMatcher(None, src.translate(NORM), dst.translate(NORM), autojunk=False)
    ops = sm.get_opcodes()
    out = []
    for p in offsets:
        q = None
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= p <= i2:
                q = j1 + (p - i1) if tag == "equal" else (j1 + min(p - i1, j2 - j1) if p < i2 else j2)
                break
        out.append(len(dst) if q is None else q)
    return out, sm.ratio()


PUNCT = re.compile(r"[，。；：？！、「」『』（）《》〈〉—…\s]")


def legge_par_numbers(text: str, before: str) -> tuple[str | None, list[str]]:
    """(the Legge § in force at the start of a slice, the § numbers that begin inside it)."""
    prev = re.findall(r"(?m)^(\d+)[.,] ", before)
    inside = re.findall(r"(?m)^(\d+)[.,] ", text)
    return (prev[-1] if prev else None), inside


def segments() -> tuple[list[dict], dict]:
    align = json.loads(ALIGN.read_text(encoding="utf-8"))
    gx = guoxiang_by_chapter()
    stats = {"gx_notes": 0, "gx_ctx_mismatch": 0, "gx_ratio": {}, "legge_footnotes": 0,
             "legge_fn_images": 0, "units": 0, "parts": 0}
    out = []
    for i in range(1, 34):
        title = CHAPTERS[i - 1]
        sec_zh, sec_en = section(i)
        units = book_units(i, align)
        lb = legge_book(i)
        fns = lb["footnotes"]
        # --- Guo Xiang: map note offsets into the chapter's running text
        chapter_text = "".join(p["text"] for p in zh_chapter(i))
        d = gx[i]
        q, ratio = map_offsets(d["text"], chapter_text, [o for o, _ in d["notes"]])
        stats["gx_ratio"][i] = round(ratio, 3)
        for (o, t), qq in zip(d["notes"], q):
            a = PUNCT.sub("", d["text"][:o])[-3:].translate(NORM)
            b = PUNCT.sub("", chapter_text[:qq])[-3:].translate(NORM)
            stats["gx_ctx_mismatch"] += a != b
        # unit spans in the chapter text
        spans, pos, para_start = [], 0, {}
        paras = zh_chapter(i)
        starts = []
        acc = 0
        for p in paras:
            starts.append(acc)
            acc += len(p["text"])
        for u in units:
            a = starts[u["para"] - 1] + u["zh_off"]
            spans.append((a, a + len(u["zh"])))
        gx_by_unit = [[] for _ in units]
        for (o, t), qq in zip(d["notes"], q):
            k = 0 if qq == 0 else next(n for n, (a, b) in enumerate(spans) if a < qq <= b)
            gx_by_unit[k].append((qq - spans[k][0], t))
        stats["gx_notes"] += len(d["notes"])
        stats.setdefault("gx_by_chapter", {})[i] = len(d["notes"])
        # --- Legge book title (and its footnote) for context
        book_title = lb["title"]["text"] if lb["title"] else ""
        title_fns = [f for _, f in (lb["title"]["fnrefs"] if lb["title"] else [])]
        en_so_far = ""
        for k, u in enumerate(units):
            sid = f"zhuangzi.{i:02d}.{u['para']:02d}" + (f".p{u['part']:02d}" if u["part"] else "")
            en = u["en"]
            prev_par, inside = legge_par_numbers(en["text"], en_so_far)
            en_so_far += "\n" + en["text"]
            pars = ([prev_par] if prev_par and not en["text"].startswith(f"{inside[0]}. " if inside else "\0") else []) + inside
            # footnotes of this unit (first reference wins); the title's footnote goes to the first unit
            seen, blocks, anchors, labels, imgs = set(), [], [], [], 0
            refs = ([(None, f) for f in title_fns] if k == 0 else []) + list(en["fnrefs"])
            for o, f in refs:
                if f in seen or f not in fns:
                    if f not in fns:
                        raise ValueError(f"{sid}: footnote {f} missing")
                    continue
                seen.add(f)
                fn = fns[f]
                if fn["text"]:
                    blocks.append(fn["text"])
                    anchors.append(o)
                    labels.append(fn["label"])
                    imgs += len(fn["images"])
            stats["legge_footnotes"] += len(blocks)
            stats["legge_fn_images"] += imgs
            comm = []
            if gx_by_unit[k]:
                comm.append({"interpreter_ref": "guo-xiang", "source_id": GX_SRC, "lang": "lzh",
                             "blocks": [t for _, t in gx_by_unit[k]], "anchors": [o for o, _ in gx_by_unit[k]],
                             "layer": "tradition_commentary",
                             "note": "郭象注，取自《南華真經註疏》（正統道藏本，郭象注、成玄英疏）之〔注〕；去掉〔注〕/〔註〕標記。"
                                     "anchors[i] 為注文 i 所附本段經文的字元位置：以 difflib 將註疏本經文對齊本段所用之維基文庫本後推算，"
                                     "兩本用字略有出入（如衆／眾、僞／偽），位置僅供定位。成玄英疏未收。"})
            if blocks:
                comm.append({"interpreter_ref": "james-legge", "source_id": LEGGE_SRC, "lang": "en",
                             "blocks": blocks, "anchors": anchors, "labels": labels, "layer": "scholarly",
                             "note": "Legge's footnotes (labels = SBE page:number). anchors[i] = character offset in this "
                                     "segment's English where the reference mark stood (null = note on the Book title)."
                                     + (f" Chinese characters printed as images in the transcription are omitted ({imgs})." if imgs else "")})
            variants = [{"offset": o, "kind": kind, "printed": a, "other": b} for o, kind, a, b in u["variants"]]
            notes = []
            if variants:
                notes.append("維基文庫以 {{另|A|B}} 標出異文（正文印 A，B 為「一作」之字）：" + "；".join(
                    f"{v['printed']}（一作{v['other']}）" for v in variants))
            key = f"zhuangzi.{i:02d}.{u['para']:02d}"
            if key in align["notes"]:
                notes.append(align["notes"][key])
            pages = [p for p in en["pages"] if isinstance(p, int)]
            vol = "SBE 39" if i <= 17 else "SBE 40"
            legge_loc = f"{vol}, Book {ROMAN[i - 1]}" + (f", § {pars[0]}" + (f"–{pars[-1]}" if len(pars) > 1 else "") if pars else "") \
                + (f", pp. {pages[0]}–{pages[-1]}" if len(pages) > 1 and pages[0] != pages[-1] else (f", p. {pages[0]}" if pages else ""))
            seg = {
                "id": sid, "work": "zhuangzi",
                "label": f"Zhuangzi {i} ({title}), paragraph {u['para']}" + (f", part {u['part']}" if u["part"] else ""),
                "label_zh": f"《莊子・{title}》第 {u['para']} 段" + (f"（{u['part']}）" if u["part"] else "") + f"：{first_clause(u['zh'])}",
                "tradition": "daoism", "system": "daojia",
                "locators": {"conventional": f"{title} {u['para']}" + (f".{u['part']}" if u["part"] else ""),
                             "chapter": i, "paragraph": u["para"], **({"part": u["part"]} if u["part"] else {}),
                             "wikisource": f"莊子/{title}", "legge": legge_loc},
                "group": f"zhuangzi.{i:02d}",
                "context": ["莊子", sec_zh, f"{title}第{cn_num(i)}"] + ([f"Legge: {book_title}"] if book_title else []),
                "texts": [{"role": "original", "lang": "lzh", "source_id": ZH_SRC, "text": u["zh"]},
                          {"role": "translation", "lang": "en", "source_id": LEGGE_SRC, "text": en["text"]}],
            }
            if comm:
                seg["commentaries"] = comm
            if variants:
                seg["variants"] = variants
            if notes:
                seg["notes"] = notes
            out.append(seg)
            stats["units"] += 1
            stats["parts"] += bool(u["part"])
    stats["paragraphs"] = len({(s["locators"]["chapter"], s["locators"]["paragraph"]) for s in out})
    stats["split_paragraphs"] = len({(s["locators"]["chapter"], s["locators"]["paragraph"]) for s in out
                                     if "part" in s["locators"]})
    return out, stats


def first_clause(text: str) -> str:
    m = re.match(r"[^，。；：？！、「」『』]+", text)
    return m.group(0) if m else text[:8]


def report(books) -> None:
    align = json.loads(ALIGN.read_text(encoding="utf-8"))
    for i in books:
        try:
            units = book_units(i, align)
        except ValueError as e:
            print(f"BOOK {i}: ERROR {e}")
            continue
        for u in units:
            en = u["en"]["text"]
            flag = " LONG" if len(en) > 4000 else ""
            pid = f"{i:02d}.{u['para']:02d}" + (f".p{u['part']:02d}" if u["part"] else "")
            print(f"{pid:12s} zh={len(u['zh']):4d} en={len(en):5d}{flag} | {u['zh'][:12]} | {en[:50]!r} … {en[-30:]!r}")


if __name__ == "__main__":
    report([int(x) for x in sys.argv[1:]] or range(1, 34))
