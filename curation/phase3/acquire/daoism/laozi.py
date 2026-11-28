"""Laozi / Daodejing: Wang Bi text + Wang Bi notes, Heshang Gong notes, Legge (SBE 39) per chapter."""
from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sacred  # noqa: E402
import zhws  # noqa: E402
from common import CACHE, cn_to_int, read_raw  # noqa: E402

WB_PAGE = "道德經 (王弼本)"
HSG_PAGES = ["老子河上公章句/上", "老子河上公章句/德經"]
WB_SRC, HSG_SRC, LEGGE_SRC = "ws-laozi-wangbi", "ws-laozi-heshanggong", "st-legge-sbe39-40"

# Findings of verify.py (Wang Bi text vs the 四庫全書本 transcription; Legge vs Project Gutenberg #216)
CHAPTER_NOTES = {
    16: "「公乃全，全乃天」：同站四庫全書本王弼本作「公乃王，王乃天」（verify.py 比對）；依轉錄本原樣保留。",
    26: "「萬乘之主」：同站四庫全書本王弼本作「萬乘之王」（verify.py 比對）；依轉錄本原樣保留。",
    45: "維基文庫王弼本本章經文有「其用不居」「其用不輟」「其用不差」三句，同站四庫全書本王弼本與河上公本皆無（verify.py 比對），"
        "王弼注亦未及；疑為轉錄者據他本增入。依「只用原文」規則未刪，引用時宜注意。",
    61: "Legge's English: the sacred-texts transcription reads 'its being (like) low-lying' where Project Gutenberg "
        "#216 reads '(like) a low-lying'; kept as transcribed.",
    67: "Legge's English: Project Gutenberg #216 reads 'shrinking from taking precedence of others, I can become a "
        "vessel'; the sacred-texts transcription lacks 'I'. Kept as transcribed.",
}


# ------------------------------------------------------------------ Wang Bi
def wangbi_chapters() -> dict[int, dict]:
    s = read_raw(WB_PAGE)
    start = s.index("=老子《道德經》上篇=")
    end = s.index("\n=跋")
    body = s[start:end]
    chapters: dict[int, dict] = {}
    cur, buf = None, []

    def flush():
        if cur is None:
            return
        raw = "\n".join(buf)
        raw = re.sub(r"(?m)^:", "", raw)          # indentation of the note lines
        text, notes, variants, refs = zhws.inline(raw)
        if variants or refs:
            raise ValueError(f"Wang Bi ch.{cur}: unexpected variants/refs")
        if any(k != "*" for _, k, _ in notes):
            raise ValueError(f"Wang Bi ch.{cur}: unexpected note kind")
        chapters[cur] = {"text": text, "notes": [(o, t) for o, _, t in notes], "raw": raw}

    for line in body.split("\n"):
        m = re.fullmatch(r"==\s*([一二三四五六七八九十]+)章\s*==", line.strip())
        if m:
            flush()
            cur, buf = cn_to_int(m.group(1)), []
            continue
        if line.startswith("=") or cur is None:
            continue                            # part headings
        if re.fullmatch(r":\s*(華亭張氏原本|晉[\s\u3000]*王弼注\.?)\s*", line):
            continue                            # edition lines printed under each part heading
        buf.append(line)
    flush()
    if sorted(chapters) != list(range(1, 82)):
        raise ValueError("Wang Bi: chapters missing")
    return chapters


# ------------------------------------------------------------------ Heshang Gong
def heshanggong_chapters() -> list[dict]:
    out = []
    for page in HSG_PAGES:
        s = read_raw(page)
        s, _ = zhws.remove_top_templates(s, {"header"})
        part = "道經" if page.endswith("/上") else "德經"
        cur, buf = None, []

        def flush():
            if cur is None:
                return
            raw = re.sub(r"(?m)^:", "", "\n".join(buf))
            text, notes, variants, refs = zhws.inline(raw)
            if variants or refs:
                raise ValueError(f"HSG {cur}: unexpected variants/refs")
            out.append({"title": cur, "part": part, "text": text, "notes": [(o, t) for o, _, t in notes]})

        for line in s.split("\n"):
            m = re.fullmatch(r"==\s*(\S+?)\s*==", line.strip())
            if m:
                flush()
                cur, buf = m.group(1), []
                continue
            if cur is None:
                continue
            buf.append(line)
        flush()
    if len(out) != 81:
        raise ValueError(f"Heshang Gong: {len(out)} chapters")
    return out


def map_offsets(src: str, dst: str, offsets: list[int]) -> tuple[list[int], float]:
    """Map character offsets in src to dst through a difflib alignment; returns (offsets, ratio)."""
    sm = difflib.SequenceMatcher(None, src, dst, autojunk=False)
    ops = sm.get_opcodes()
    out = []
    for p in offsets:
        q = None
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= p <= i2:
                if tag == "equal":
                    q = j1 + (p - i1)
                else:
                    q = j1 + min(p - i1, j2 - j1) if p < i2 else j2
                break
        out.append(len(dst) if q is None else q)
    return out, sm.ratio()


# ------------------------------------------------------------------ Legge
def legge_chapters() -> dict[int, dict]:
    out = {}
    page = 45
    for n in range(1, 82):
        f = CACHE / "sacred-texts" / "tao" / "sbe39" / f"sbe39{7 + n:03d}.htm"
        d = sacred.parse(f, start_page=page)
        page = d["last_page"]
        if d["footnotes"]:
            raise ValueError(f"TTK ch.{n}: unexpected footnotes")
        paras = [p for p in sacred.join_paragraphs(d["paras"]) if p["kind"] == "p"]
        k = next((i for i, p in enumerate(paras) if p["img_first"]), None)
        if k is None:
            raise ValueError(f"TTK ch.{n}: notes not found")
        trans, notes = paras[:k], paras[k:]
        first = trans[0]["text"]
        m = re.match(rf"^(?:Ch\. )?{n}\.\s*", first)
        if not m:
            raise ValueError(f"TTK ch.{n}: chapter number not found: {first[:30]!r}")
        cleaning = []
        trans = [dict(p) for p in trans]
        trans[0]["text"] = first[m.end():]
        cleaning.append(f"chapter label {m.group(0).strip()!r} removed")
        trans = [p for p in trans if p["text"]]
        note_blocks = [p["text"] for p in notes]
        if note_blocks and note_blocks[0].startswith(", "):
            note_blocks[0] = note_blocks[0][2:]
        images = sum(len(p["images"]) for p in notes)
        pages = []
        for p in trans:
            for pg in p["pages"]:
                if pg not in pages:
                    pages.append(pg)
        out[n] = {"text": "\n".join(p["text"] for p in trans), "notes": [b for b in note_blocks if b],
                  "images_omitted": images, "pages": pages, "cleaning": cleaning}
    return out


def corrigendum() -> list[str]:
    d = sacred.parse(CACHE / "sacred-texts" / "tao" / "sbe39" / "sbe39001.htm")
    paras = sacred.join_paragraphs(d["paras"])
    k = next(i for i, p in enumerate(paras) if p["text"].startswith("CORRIGENDUM ET ADDENDUM"))
    out = [p["text"] for p in paras[k + 1:] if p["kind"] == "p" and p["text"]]
    if len(out) != 3 or not out[0].startswith("On page 58"):
        raise ValueError("SBE 39 corrigendum not found as expected")
    return out


def page_range(pages: list) -> str:
    nums = [p for p in pages if isinstance(p, int)]
    if not nums:
        return ""
    return f"p. {nums[0]}" if nums[0] == nums[-1] else f"pp. {nums[0]}–{nums[-1]}"


def first_clause(text: str) -> str:
    m = re.match(r"[^，。；：？！、「」『』]+", text)
    return m.group(0) if m else text[:8]


def segments() -> tuple[list[dict], dict]:
    wb = wangbi_chapters()
    hsg = heshanggong_chapters()
    lg = legge_chapters()
    segs, stats = [], {"hsg_ratio": {}, "legge_images": 0, "wb_notes": 0, "hsg_notes": 0, "legge_notes": 0}
    for n in range(1, 82):
        w, h, l = wb[n], hsg[n - 1], lg[n]
        part = "上篇（道經）" if n <= 37 else "下篇（德經）"
        hsg_offsets = [o for o, _ in h["notes"]]
        anchors, ratio = map_offsets(h["text"], w["text"], hsg_offsets)
        stats["hsg_ratio"][n] = round(ratio, 3)
        if ratio < 0.6:
            raise ValueError(f"ch.{n}: Heshang Gong text does not match Wang Bi chapter (ratio {ratio:.2f})")
        lemmata, prev = [], 0
        for o in hsg_offsets:
            lemmata.append(h["text"][prev:o])
            prev = o
        trailing = h["text"][prev:]
        comm = [{
            "interpreter_ref": "wang-bi", "source_id": WB_SRC, "lang": "lzh",
            "blocks": [t for _, t in w["notes"]], "anchors": [o for o, _ in w["notes"]],
            "layer": "tradition_commentary",
            "note": "王弼《老子道德經注》，維基文庫王弼本以小字（{{*|…}}）夾注於經文中；anchors[i] 為注文 i 所附經文之字元位置（注文印於該位置之後）。"}]
        seg_notes = [CHAPTER_NOTES[n]] if n in CHAPTER_NOTES else []
        if not w["notes"]:
            comm = []
            seg_notes.append("王弼本此章無王弼注（轉錄本本章只有經文；晁說之跋亦言王弼於「佳兵者不祥之器」章無注）。"
                             if n == 31 else "王弼本此章無王弼注（轉錄本本章只有經文）。")
        comm += [
            {"interpreter_ref": "heshanggong", "source_id": HSG_SRC, "lang": "lzh",
             "blocks": [t for _, t in h["notes"]], "anchors": anchors, "lemmata": lemmata,
             "base_text": h["text"], "chapter_title": h["title"],
             "layer": "tradition_commentary",
             "note": ("河上公《老子章句》，章名「" + h["title"] + "」。lemmata[i] 為河上公本經文中緊接在注文 i 之前的文字"
                      "（河上公本與王弼本文字略有出入，base_text 為本章河上公本經文全文）；anchors[i] 為以 difflib "
                      "將河上公本對齊王弼本後推算的王弼本字元位置，僅供定位。"
                      + ("" if not trailing else "本章河上公本經文最後「" + trailing + "」之後無注。"))}]
        if l["notes"]:
            blocks, extra = list(l["notes"]), ""
            if n == 14:
                corr = corrigendum()
                blocks += corr
                extra = (f" The last {len(corr)} blocks are Legge's 'Corrigendum et addendum' printed with the Contents "
                         "of SBE 39 (sbe39001.htm): it replaces the third and fourth sentences of this note.")
            comm.append({"interpreter_ref": "james-legge", "source_id": LEGGE_SRC, "lang": "en",
                         "blocks": blocks, "layer": "scholarly",
                         "note": "Legge's notes printed after the chapter in SBE 39 (they open with his rendering of "
                                 "Ho-shang Kung's chapter title). Chinese characters that the transcription reproduces "
                                 f"as images are omitted ({l['images_omitted']} in this chapter); the comma that followed "
                                 "the title image at the start of the notes is dropped." + extra})
        stats["legge_images"] += l["images_omitted"]
        stats["wb_notes"] += len(w["notes"])
        stats["hsg_notes"] += len(h["notes"])
        stats["legge_notes"] += len(l["notes"])
        seg = {
            "id": f"daodejing.{n:02d}", "work": "daodejing",
            "label": f"Laozi (Daodejing), chapter {n}",
            "label_zh": f"《老子》第{_cn(n)}章：{first_clause(w['text'])}",
            "tradition": "daoism", "system": "daojia",
            "locators": {"conventional": str(n), "chapter": n, "pian": part,
                         "heshanggong_title": h["title"],
                         "legge_sbe39": f"ch. {n}, {page_range(l['pages'])}".rstrip(", "),
                         "wikisource": f"{WB_PAGE}#{_cn(n)}章"},
            "context": ["老子道德經（王弼本）", part],
            "texts": [{"role": "original", "lang": "lzh", "source_id": WB_SRC, "text": w["text"]},
                      {"role": "translation", "lang": "en", "source_id": LEGGE_SRC, "text": l["text"]}],
            "commentaries": comm,
        }
        if seg_notes:
            seg["notes"] = seg_notes
        segs.append(seg)
    return segs, stats


def _cn(n: int) -> str:
    from common import int_to_cn
    return int_to_cn(n)


if __name__ == "__main__":
    segs, stats = segments()
    print(len(segs), {k: v for k, v in stats.items() if k != "hsg_ratio"})
    print("lowest HSG/WB ratios:", sorted(stats["hsg_ratio"].items(), key=lambda kv: kv[1])[:8])
    for s in segs[:2] + segs[37:38] + segs[-1:]:
        print(s["id"], s["label_zh"], s["locators"])
        print("  O:", s["texts"][0]["text"][:80])
        print("  E:", s["texts"][1]["text"][:120].replace("\n", " / "))
        for c in s["commentaries"]:
            print("  C:", c["interpreter_ref"], len(c["blocks"]), c["blocks"][0][:60], c.get("anchors", [])[:5],
                  c.get("lemmata", [])[:3])
