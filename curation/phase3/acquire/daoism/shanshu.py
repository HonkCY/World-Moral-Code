"""Daoist morality books: 太上感應篇 (+ Legge, SBE 40), 文昌帝君陰騭文, 太微仙君功過格."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sacred  # noqa: E402
import zhws  # noqa: E402
from common import CACHE, read_raw  # noqa: E402

LEGGE_SRC = "st-legge-sbe39-40"


def first_clause(text: str) -> str:
    m = re.match(r"[^，。；：？！、「」『』…]+", text)
    return m.group(0) if m else text[:8]


def onlyinclude_paragraphs(title: str) -> list[dict]:
    s = read_raw(title)
    body = s[s.index("<onlyinclude>") + len("<onlyinclude>"):s.index("</onlyinclude>")]
    out = []
    for p in zhws.paragraphs(body):
        text, notes, variants, refs = zhws.inline(p)
        if notes or refs:
            raise ValueError(f"{title}: unexpected notes")
        out.append({"text": text, "variants": variants})
    return out


def split_by_snippets(paras: list[dict], groups: list[tuple], what: str) -> list[dict]:
    """groups: [(zh snippet that starts the group, ...)] in order; every snippet must occur exactly once in
    the whole text and the first must start a paragraph.  A group never crosses a paragraph boundary: a
    paragraph start always starts a group (checked)."""
    full, starts = "", []
    for p in paras:
        starts.append(len(full))
        full += p["text"]
    cuts = []
    for g in groups:
        sn = g[0]
        k = full.find(sn)
        if k < 0 or full.find(sn, k + 1) >= 0:
            raise ValueError(f"{what}: snippet {sn!r} not found exactly once")
        cuts.append(k)
    if cuts != sorted(cuts) or cuts[0] != 0:
        raise ValueError(f"{what}: snippets out of order")
    missing = [s for s in starts if s not in cuts]
    if missing:
        raise ValueError(f"{what}: paragraph starts {missing} are not group starts")
    out = []
    for n, (a, g) in enumerate(zip(cuts, groups)):
        b = cuts[n + 1] if n + 1 < len(cuts) else len(full)
        para = max(k for k, s in enumerate(starts) if s <= a)
        p0 = starts[para]
        variants = [(o + p0 - a, kind, x, y) for o, kind, x, y in paras[para]["variants"] if a <= o + p0 < b]
        part_no = sum(1 for c in cuts if p0 <= c <= a)
        nparts = sum(1 for c in cuts if p0 <= c < p0 + len(paras[para]["text"]))
        out.append({"n": n + 1, "text": full[a:b], "para": para + 1, "part": part_no if nparts > 1 else None,
                    "group": g, "variants": variants})
    return out


# ================================================================== 太上感應篇
GANYING_PAGE = "太上感應篇"
GANYING_SRC = "ws-ganyingpian"
# (Chinese snippet that starts the sense-group, English snippet where Legge's rendering of it starts)
GANYING_GROUPS = [
    ("太上曰", "^"),
    ("是以天地有司過之神", "2. 'Accordingly, in heaven and earth"),
    ("又有三台、北斗神君", "'There also are the Spirit-rulers"),
    ("是道則進", "3. 'Is his way right"),
    ("宜憫人之凶", "'He ought to pity the malignant tendencies"),
    ("所謂善人", "this is what is called a good man"),
    ("苟或非義而動", "4. 'But if the movements"),
    ("剛強不仁", "if he is hard, violent, and without humanity"),
    ("輕蔑天民", "if he slights and makes no account of Heaven's people"),
    ("以直為曲", "holds the right to be wrong"),
    ("射飛逐走", "if he shoots birds and hunts beasts"),
    ("願人有失", "if he wishes others to have misfortunes"),
    ("竊人之能", "if he takes credit to himself for the ability of others"),
    ("逞志作威", "gives the reins to his will"),
    ("認恩推過", "if he owns to favours"),
    ("乘威迫脅", "if he takes advantage of his dignity"),
    ("破人之家", "if he ruins the families of others"),
    ("見他榮貴", "if, seeing others in glory and honour"),
    ("埋蠱厭人", "if he buries the image of another"),
    ("賞罰不平", "if he rewards and punishes unfairly"),
    ("用妻妾語", "is led by the words of his wife"),
    ("毀人稱直", "defames others and calls it being straightforward"),
    ("施與後悔", "if he gives and afterwards repents"),
    ("短尺狹度", "if he uses a short cubit"),
    ("嗜酒悖亂", "and in his liking for drink"),
    ("輕慢先靈", "if he treats with slight and disrespect the spirits"),
    ("晦臘歌舞", "if he sings and dances on the"),
    ("唾流星", "if he spits at a shooting star"),
    ("如是等罪", "'In the case of crimes such as these"),
    ("又諸橫取人財者", "5. 'Moreover, when parties by wrong and violence"),
    ("又枉殺人者", "Further, those who wrongfully kill men"),
    ("夫心起於善", "'Now when the thought of doing good"),
    ("故吉人語善", "Therefore the good man speaks what is good"),
]


def legge_tractate() -> dict:
    d = sacred.parse(CACHE / "sacred-texts" / "tao" / "sbe40" / "sbe4018.htm", start_page=235)
    paras = sacred.join_paragraphs(d["paras"])
    heads = [p for p in paras if p["kind"] != "p"]
    body = [p for p in paras if p["kind"] == "p"]
    title_fns = [f for h in heads for _, f in h["fnrefs"]]
    return {"paras": body, "footnotes": d["footnotes"], "title_fns": title_fns,
            "title": " ".join(h["text"] for h in heads if h["text"] != "Footnotes")}


def _english_cuts(paras: list[dict], snippets: list[str]) -> list[tuple[int, int]]:
    pos, cur = [], (0, 0)
    for sn in snippets:
        if sn == "^":
            p = (0, 0)
        else:
            hits = []
            for k in range(cur[0], len(paras)):
                t = paras[k]["text"]
                off = cur[1] if k == cur[0] else 0
                j = t.find(sn, off)
                while j >= 0:
                    hits.append((k, j))
                    j = t.find(sn, j + 1)
            if len(hits) != 1:
                raise ValueError(f"Tractate: snippet {sn!r}: {len(hits)} occurrences")
            p = hits[0]
        if pos and p <= pos[-1]:
            raise ValueError(f"Tractate: snippet {sn!r} out of order")
        pos.append(p)
        cur = (p[0], p[1] + 1)
    return pos


def _en_slice(paras: list[dict], a: tuple[int, int], b: tuple[int, int] | None) -> dict:
    parts, fnrefs, margins, pages = [], [], [], []
    end = b or (len(paras) - 1, len(paras[-1]["text"]))
    pos = 0
    for k in range(a[0], end[0] + 1):
        t = paras[k]["text"]
        lo = a[1] if k == a[0] else 0
        hi = end[1] if k == end[0] else len(t)
        piece = t[lo:hi]
        lead = len(piece) - len(piece.lstrip())
        ps = piece.strip()
        if not ps:
            continue
        if parts:
            pos += 1
        for o, f in paras[k]["fnrefs"]:
            if lo <= o < hi or (o == hi and hi == len(t)):
                fnrefs.append((pos + max(0, min(len(ps), o - lo - lead)), f))
        for o, m in paras[k]["margin"]:
            if lo <= o < hi or (o == hi and hi == len(t)):
                margins.append(m)
        for o in range(lo, hi):
            pass
        pg_a, pg_b = sacred.page_at(paras[k], lo), sacred.page_at(paras[k], max(lo, hi - 1))
        for pg in (pg_a, pg_b):
            if pg not in pages:
                pages.append(pg)
        parts.append(ps)
        pos += len(ps)
    return {"text": "\n".join(parts), "fnrefs": fnrefs, "margins": margins, "pages": pages}


def ganying_segments() -> tuple[list[dict], dict]:
    paras = onlyinclude_paragraphs(GANYING_PAGE)
    groups = split_by_snippets(paras, GANYING_GROUPS, GANYING_PAGE)
    lg = legge_tractate()
    cuts = _english_cuts(lg["paras"], [g[1] for g in GANYING_GROUPS])
    fns = lg["footnotes"]
    segs, used_fns, heading = [], set(), None
    stats = {"legge_footnotes": 0, "fn_images": 0}
    for n, g in enumerate(groups):
        en = _en_slice(lg["paras"], cuts[n], cuts[n + 1] if n + 1 < len(cuts) else None)
        if en["margins"]:
            heading = en["margins"][0]
        refs = ([(None, f) for f in lg["title_fns"]] if n == 0 else []) + en["fnrefs"]
        blocks, anchors, labels, imgs = [], [], [], 0
        for o, f in refs:
            if f in used_fns:
                continue
            used_fns.add(f)
            fn = fns[f]
            blocks.append(fn["text"])
            anchors.append(o)
            labels.append(fn["label"])
            imgs += len(fn["images"])
        stats["legge_footnotes"] += len(blocks)
        stats["fn_images"] += imgs
        pages = [p for p in en["pages"] if isinstance(p, int)]
        seg = {
            "id": f"ganying.{n + 1:02d}", "work": "ganying",
            "label": f"Taishang Ganying Pian, section {n + 1}",
            "label_zh": f"《太上感應篇》第 {n + 1} 節：{first_clause(g['text'])}",
            "tradition": "daoism", "system": "daojiao",
            "locators": {"conventional": f"感應篇 {n + 1}", "section": n + 1, "paragraph": g["para"],
                         **({"part": g["part"]} if g["part"] else {}),
                         "wikisource": GANYING_PAGE,
                         "legge": "SBE 40, The Thâi-Shang Tractate, "
                                  + (f"p. {pages[0]}" if len(set(pages)) == 1 else f"pp. {pages[0]}–{pages[-1]}")},
            "context": ["太上感應篇"] + ([f"Legge: {heading}"] if heading else []),
            "texts": [{"role": "original", "lang": "lzh", "source_id": GANYING_SRC, "text": g["text"]},
                      {"role": "translation", "lang": "en", "source_id": LEGGE_SRC, "text": en["text"]}],
        }
        if blocks:
            seg["commentaries"] = [{
                "interpreter_ref": "james-legge", "source_id": LEGGE_SRC, "lang": "en", "blocks": blocks,
                "anchors": anchors, "labels": labels, "layer": "scholarly",
                "note": "Legge's footnotes (labels = SBE 40 page:number); anchors[i] = offset in this segment's English "
                        "(null = note on the title)." + (f" Chinese characters printed as images are omitted ({imgs})."
                                                          if imgs else "")}]
        if en["margins"]:
            seg["notes"] = ["Legge's marginal heading(s) printed beside this passage: " + "; ".join(en["margins"])]
        segs.append(seg)
    unused = [f for f in fns if f not in used_fns]
    if unused:
        raise ValueError(f"Tractate: footnotes never referenced: {unused}")
    stats["groups"] = len(segs)
    return segs, stats


# ================================================================== 文昌帝君陰騭文
YZW_PAGE = "文昌帝君陰騭文"
YZW_SRC = "ws-yinzhiwen"
YZW_GROUPS = [("帝君曰",), ("於是訓於人曰",), ("欲廣福田",), ("或奉真朝斗",), ("濟急如濟涸轍之魚",),
              ("斗秤須要公平",), ("或買物而放生",), ("勿登山而網禽鳥",), ("勿謀人之財產",),
              ("依本分而致謙恭",), ("翦礙道之荊榛",), ("作事須循天理",), ("諸惡莫作",)]


def yinzhiwen_segments() -> tuple[list[dict], dict]:
    paras = onlyinclude_paragraphs(YZW_PAGE)
    groups = split_by_snippets(paras, YZW_GROUPS, YZW_PAGE)
    segs = []
    for g in groups:
        seg = {
            "id": f"yinzhiwen.{g['n']:02d}", "work": "yinzhiwen",
            "label": f"Wenchang dijun yinzhi wen, section {g['n']}",
            "label_zh": f"《文昌帝君陰騭文》第 {g['n']} 節：{first_clause(g['text'])}",
            "tradition": "daoism", "system": "daojiao",
            "locators": {"conventional": f"陰騭文 {g['n']}", "section": g["n"], "paragraph": g["para"],
                         **({"part": g["part"]} if g["part"] else {}), "wikisource": YZW_PAGE},
            "context": ["文昌帝君陰騭文"],
            "texts": [{"role": "original", "lang": "lzh", "source_id": YZW_SRC, "text": g["text"]}],
        }
        if g["variants"]:
            seg["variants"] = [{"offset": o, "kind": kind, "printed": a, "other": b} for o, kind, a, b in g["variants"]]
            seg["notes"] = ["維基文庫以 {{參|A|B}} 為字加注（正文印 A，B 為整理者的通假／異體說明）：" + "；".join(
                f"{a}（{b}）" for _, kind, a, b in g["variants"])]
        segs.append(seg)
    return segs, {"groups": len(segs)}


# ================================================================== 太微仙君功過格
GGG_PAGE = "太微仙君功過格"
GGG_SRC = "ws-gongguoge"
MEN = {"救濟門": ("gong", 1, 12), "教典門": ("gong", 2, 7), "焚修門": ("gong", 3, 5), "用事門": ("gong", 4, 12),
       "不仁門": ("guo", 1, 15), "不善門": ("guo", 2, 8), "不義門": ("guo", 3, 10), "不軌門": ("guo", 4, 6)}
# a transcription paragraph that ends with "，" continues in the next line (焚修門 條 1);
# a transcription paragraph that holds two 條 (不軌門: 傳教法… / 注撰煙粉傳記…) is split at the second
GGG_SPLIT_AT = ["注撰煙粉傳記"]


def gongguoge_segments() -> tuple[list[dict], dict]:
    s = read_raw(GGG_PAGE)
    s, _ = zhws.remove_top_templates(s, {"Header", "TextQuality", "元朝作品"})
    s = re.sub(r"\[\[分类:[^\]]*\]\]", "", s)
    sections: list[dict] = []
    cur = {"head": "序", "level": 2, "lines": []}
    for line in s.split("\n"):
        m = re.fullmatch(r"(==+)\s*(.+?)\s*\1", line.strip())
        if m:
            sections.append(cur)
            cur = {"head": m.group(2), "level": len(m.group(1)), "lines": []}
            continue
        if line.strip():
            cur["lines"].append(line)
    sections.append(cur)
    segs, stats = [], {"items": {}, "notes": 0}
    toc_lines = []

    def make(sid, label, label_zh, context, text, notes, locators, extra_notes=None):
        seg = {"id": sid, "work": "gongguoge", "label": label, "label_zh": label_zh,
               "tradition": "daoism", "system": "daojiao", "locators": locators, "context": context,
               "texts": [{"role": "original", "lang": "lzh", "source_id": GGG_SRC, "text": text}]}
        if notes:
            seg["commentaries"] = [{
                "interpreter_ref": "youxuanzi", "source_id": GGG_SRC, "lang": "lzh",
                "blocks": [t for _, t in notes], "anchors": [o for o, _ in notes], "layer": "tradition_commentary",
                "note": "原書雙行小字注（維基文庫以 {{*|…}} 標示；說明條目的適用範圍與計算方式，一般視為作者又玄子自注），"
                        "移出正文以免與條文混讀；anchors[i] 為小注所在正文字元位置。"}]
            stats["notes"] += len(notes)
        if extra_notes:
            seg["notes"] = extra_notes
        segs.append(seg)

    for sec in sections:
        head = sec["head"]
        if head == "序":
            continue
        if head == "太微仙君功過格序":
            lines = sec["lines"]
            # preface paragraph + signature line; then the title, table of contents and the 凡例 paragraph
            pre, sig = lines[0], lines[1]
            if not sig.strip().endswith("又玄子序"):
                raise ValueError("功過格: preface signature not found")
            t1, n1, v1, r1 = zhws.inline(pre)
            t2, n2, v2, r2 = zhws.inline(sig)
            make("gongguoge.xu", "Taiwei xianjun gongguo ge, preface", "《太微仙君功過格》序：《易》曰：積善之家",
                 ["太微仙君功過格", "太微仙君功過格序"], t1 + t2, [], {"conventional": "序", "wikisource": GGG_PAGE},
                 ["序文後的署名行「西山會真堂無憂軒又玄子序」為轉錄本的獨立一行，接在序文之後。"])
            rest = lines[2:]
            fanli = [ln for ln in rest if ln.strip().startswith("凡受持之道")]
            toc_lines = [ln for ln in rest if not ln.strip().startswith("凡受持之道")]
            if len(fanli) != 1:
                raise ValueError("功過格: 凡受持之道 paragraph not found")
            t, notes, v, r = zhws.inline(fanli[0])
            toc = []
            for ln in toc_lines:
                tt, nn, _, _ = zhws.inline(ln)
                pos = 0
                parts = []
                for o, _, nt in nn:
                    parts.append(tt[pos:o] + "（" + nt + "）")
                    pos = o
                parts.append(tt[pos:])
                toc.append("".join(parts))
            make("gongguoge.fanli", "Taiwei xianjun gongguo ge, directions for use",
                 "《太微仙君功過格》受持之法：凡受持之道", ["太微仙君功過格", "受持之法"], t, [(o, nt) for o, _, nt in notes],
                 {"conventional": "凡例", "wikisource": GGG_PAGE},
                 ["轉錄本在本段之前列有書名與門類總目（小字條數以括號表示）：" + "／".join(toc)])
            continue
        mm = re.match(r"(\S+?門)\{\{\*\|(\S+?)條\}\}", head)
        if not mm:
            continue                                  # 功格三十六條 / 過律三十九條 headings
        men = mm.group(1)
        kind, num, expected = MEN[men]
        # merge continuation lines (paragraph ending with "，") and split at the known item starts
        items: list[str] = []
        for ln in sec["lines"]:
            if items and items[-1].rstrip().endswith("，"):
                items[-1] = items[-1] + ln
            else:
                items.append(ln)
        split_items = []
        for it in items:
            cut = next((c for c in GGG_SPLIT_AT if c in it), None)
            if cut:
                k = it.index(cut)
                split_items += [it[:k], it[k:]]
            else:
                split_items.append(it)
        items = split_items
        stats["items"][men] = (len(items), expected)
        gate_title = f"{'功格' if kind == 'gong' else '過律'}・{men}（{mm.group(2)}條）"
        for n, it in enumerate(items, 1):
            text, notes, v, r = zhws.inline(it)
            extra = []
            if len(items) != expected and n == len(items):
                extra.append(f"門下標「{expected}條」，轉錄本分為 {len(items)} 段；本整理一段一單位，未依推測再切分。")
            make(f"gongguoge.{kind}{num}.{n:02d}",
                 f"Taiwei xianjun gongguo ge, {'merit' if kind == 'gong' else 'demerit'} rules, {men} {n}",
                 f"《太微仙君功過格》{'功格' if kind == 'gong' else '過律'}・{men}第 {n} 條：{first_clause(text)}",
                 ["太微仙君功過格", "功格三十六條" if kind == "gong" else "過律三十九條", gate_title],
                 text, [(o, nt) for o, _, nt in notes],
                 {"conventional": f"{men} {n}", "kind": "功格" if kind == "gong" else "過律", "men": men, "item": n,
                  "wikisource": GGG_PAGE}, extra or None)
    return segs, stats


if __name__ == "__main__":
    for fn in (ganying_segments, yinzhiwen_segments, gongguoge_segments):
        segs, st = fn()
        print(fn.__name__, len(segs), st)
        for s in segs[:3] + segs[-2:]:
            print(" ", s["id"], s["label_zh"], s["locators"], s.get("context"))
            for t in s["texts"]:
                print("    ", t["role"], t["text"][:90].replace("\n", " / "))
            for c in s.get("commentaries", []):
                print("     C", c["interpreter_ref"], c["blocks"][:2], c["anchors"][:3])
            if s.get("notes"):
                print("     N", s["notes"])
