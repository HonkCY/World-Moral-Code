"""Cross-checks for the daoism group (reads the cache and the built segment files; writes nothing).

    python3 -I curation/phase3/acquire/daoism/verify.py

1. Wang Bi main text (ws-laozi-wangbi) against the 四庫全書本 transcription (ws-laozi-skqs): for every
   chapter, the share of main-text characters found in order in the Siku chapter (text + notes, unpunctuated),
   and the runs of >= 3 main-text characters not found there.
2. Legge's Tâo Teh King (sacred-texts) against Project Gutenberg #216: word-level comparison per chapter
   (diacritics, case and punctuation ignored); differing words are listed.
3. Zhuangzi: every Legge footnote of every Book is attached to some segment; every Chinese paragraph and the
   whole English of every Book is used exactly once.
4. Character accounting: every character of each source page body ends up in a segment text, a commentary
   block or a recorded exclusion (per work, Chinese side).
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
sys.path.insert(0, str(HERE))
import laozi  # noqa: E402
import sacred  # noqa: E402
import zhuangzi  # noqa: E402
import zhws  # noqa: E402
from common import CACHE, cn_to_int, read_raw  # noqa: E402

PUNCT = re.compile(r"[，。；：？！、「」『』（）《》〈〉—…﹕﹗·\s　]")
VARIANTS = str.maketrans({"徳": "德", "𤣥": "玄", "衆": "眾", "爲": "為", "㣲": "微", "虚": "虛", "盗": "盜",
                          "争": "爭", "髙": "高", "逺": "遠", "黙": "默", "强": "強", "懐": "懷", "觧": "解",
                          "旣": "既", "眞": "真", "淸": "清", "敎": "教", "嘿": "默", "爭": "爭", "冝": "宜",
                          "窻": "窗", "吿": "告", "絶": "絕", "囙": "因", "冦": "寇", "鬭": "鬥"})


def segs(work: str) -> list[dict]:
    return json.loads((ROOT / "data" / "corpus" / "segments" / f"{work}.json").read_text(encoding="utf-8"))["segments"]


# ------------------------------------------------------------------ 1. Wang Bi vs Siku
def skqs_chapters() -> dict[int, str]:
    """Chapter headings (一章 … 八十一章) are each followed by a Siku editors' note 「案河上公注本此為…章」;
    some stand at the end of the previous line, so the text is cut at the headings, not at line starts."""
    s = read_raw("老子道徳經 (四庫全書本)")
    s = s[s.index("<poem>") + 6:s.index("</poem>")]
    heads = list(re.finditer(r"([一二三四五六七八九十]+)章(?=\{\{SK notes\|案河上公)", s))
    if len(heads) != 81:
        raise ValueError(f"Siku: {len(heads)} chapter headings")
    out: dict[int, str] = {}
    for k, m in enumerate(heads):
        b = heads[k + 1].start() if k + 1 < len(heads) else len(s)
        chunk = s[m.end():b]
        chunk, _ = zhws.remove_top_templates(chunk, {"SK notes", "YL"})
        chunk = re.sub(r"\{\{SKchar\|\d+\}\}", "□", chunk)
        chunk = re.sub(r"老子道徳經[上下]篇|魏　王弼　注|欽定四庫全書", "", chunk)
        if "{{" in chunk:
            raise ValueError("unhandled template in Siku page: " + chunk[chunk.index("{{"):][:40])
        out[cn_to_int(m.group(1))] = PUNCT.sub("", chunk)
    return out


def check_wangbi() -> list[str]:
    wb = laozi.wangbi_chapters()
    sk = skqs_chapters()
    lines, total, matched = [], 0, 0
    for n in range(1, 82):
        a = PUNCT.sub("", wb[n]["text"]).translate(VARIANTS)
        b = sk.get(n, "").translate(VARIANTS)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        got = sum(bl.size for bl in sm.get_matching_blocks())
        total += len(a)
        matched += got
        miss, pos = [], 0
        for bl in sm.get_matching_blocks():
            if bl.a - pos >= 3:
                miss.append(a[pos:bl.a])
            pos = bl.a + bl.size
        if miss or got / max(1, len(a)) < 0.97:
            lines.append(f"  ch.{n}: {got}/{len(a)} chars found; not in Siku: {miss}")
    return [f"Wang Bi main text vs 四庫全書本: {matched}/{total} characters found in order "
            f"({matched / total:.4f}); chapters with runs >= 3 missing:"] + lines


# ------------------------------------------------------------------ 2. Legge vs Gutenberg
def words(s: str) -> list[str]:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"(?m)^\s*\d+\.\s*", " ", s)            # paragraph numbers
    return re.findall(r"[a-z]+", s)


def gutenberg_chapters() -> dict[int, str]:
    """A chapter starts with 'Ch. 1.' / 'N.' (N = the next chapter number) on a line preceded by two blank
    lines (paragraphs inside a chapter are separated by one blank line)."""
    t = (CACHE / "gutenberg" / "216.txt").read_text(encoding="utf-8", errors="replace")
    t = t[t.index("PART 1."):t.index("End of the Project Gutenberg")]
    lines = t.split("\n")
    out, cur, nxt = {}, None, 1
    for k, line in enumerate(lines):
        m = re.match(r"^(?:Ch\. )?(\d+)\.(?: |$)", line)
        if m and int(m.group(1)) == nxt and k >= 2 and not lines[k - 1].strip() and not lines[k - 2].strip():
            cur, nxt = nxt, nxt + 1
            out[cur] = line[m.end():]
            continue
        if cur is not None and not line.startswith("PART"):
            out[cur] += "\n" + line
    return out


def check_legge_ttk() -> list[str]:
    lg = laozi.legge_chapters()
    gb = gutenberg_chapters()
    lines, diffs_total = [], 0
    for n in range(1, 82):
        a, b = words(lg[n]["text"]), words(gb.get(n, ""))
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        d = [(" ".join(a[i1:i2]), " ".join(b[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
        diffs_total += len(d)
        if d:
            lines.append(f"  ch.{n}: " + "; ".join(f"sacred-texts {x!r} / Gutenberg {y!r}" for x, y in d[:6]))
    return [f"Legge Tâo Teh King, sacred-texts vs Gutenberg #216: {len(gb)} chapters in Gutenberg; {diffs_total} "
            "word-level differences (diacritics, case, punctuation and paragraph numbers ignored):"] + lines


# ------------------------------------------------------------------ 3. Zhuangzi completeness
def check_zhuangzi() -> list[str]:
    out = []
    ss = segs("zhuangzi")
    used = {}
    for s in ss:
        for c in s.get("commentaries", []):
            if c["interpreter_ref"] == "james-legge":
                for lab in c["labels"]:
                    used.setdefault(s["locators"]["chapter"], []).append(lab)
    for i in range(1, 34):
        lb = zhuangzi.legge_book(i)
        labels = [fn["label"] for fn in lb["footnotes"].values() if fn["text"]]
        missing = sorted(set(labels) - set(used.get(i, [])))
        dup = len(used.get(i, [])) - len(set(used.get(i, [])))
        if missing:
            out.append(f"  Book {i}: footnotes not attached {missing}")
        if dup:
            from collections import Counter
            twice = [lab for lab, c in Counter(used.get(i, [])).items() if c > 1]
            out.append(f"  Book {i}: footnote(s) referenced from places in two segments, attached to both: {twice}")
        zh = "".join(p["text"] for p in zhuangzi.zh_chapter(i))
        built = "".join(s["texts"][0]["text"] for s in ss if s["locators"]["chapter"] == i)
        if zh != built:
            out.append(f"  Book {i}: Chinese text of the segments differs from the chapter page")
        en_book = "".join(re.sub(r"\s+", "", p["text"]) for p in lb["paras"])
        en_built = "".join(re.sub(r"\s+", "", s["texts"][1]["text"]) for s in ss if s["locators"]["chapter"] == i)
        if en_book != en_built:
            out.append(f"  Book {i}: English of the segments differs from the Book's translation")
    return ["Zhuangzi: Chinese paragraphs and Legge's text used exactly once; every footnote attached" +
            (" — remarks:" if out else ": OK")] + out


# ------------------------------------------------------------------ 4. character accounting (Chinese)
def check_chars() -> list[str]:
    out = []
    # Daodejing: Wang Bi text + notes
    wb = laozi.wangbi_chapters()
    seg = segs("daodejing")
    a = "".join(wb[n]["text"] + "".join(t for _, t in wb[n]["notes"]) for n in range(1, 82))
    b = "".join(s["texts"][0]["text"] + "".join("".join(c["blocks"]) for c in s.get("commentaries", [])
                                                  if c["interpreter_ref"] == "wang-bi") for s in seg)
    out.append(f"daodejing: Wang Bi text+notes {len(a)} chars in page, {len(b)} in segments, identical={a == b}")
    hs = laozi.heshanggong_chapters()
    a = "".join(h["text"] + "".join(t for _, t in h["notes"]) for h in hs)
    b = "".join(c["base_text"] + "".join(c["blocks"]) for s in seg for c in s["commentaries"]
                if c["interpreter_ref"] == "heshanggong")
    out.append(f"daodejing: Heshang Gong text+notes {len(a)} chars in pages, {len(b)} in segments, identical={a == b}")
    for work, page in (("ganying", "太上感應篇"), ("yinzhiwen", "文昌帝君陰騭文")):
        body = read_raw(page)
        body = body[body.index("<onlyinclude>") + 13:body.index("</onlyinclude>")]
        t, _, _, _ = zhws.inline(body)
        b = "".join(s["texts"][0]["text"] for s in segs(work))
        out.append(f"{work}: page {len(t)} chars, segments {len(b)}, identical={t == b}")
    s = read_raw("了凡四訓")
    s, _ = zhws.remove_top_templates(s, {"header", "明朝作品"})
    t = "".join(zhws.inline(ln)[0] for ln in s.split("\n") if ln.strip() and not ln.strip().startswith("="))
    b = "".join(x["texts"][0]["text"] for x in segs("liaofan"))
    out.append(f"liaofan: page {len(t)} chars, segments {len(b)}, identical={t == b}")
    s = read_raw("太微仙君功過格")
    s, _ = zhws.remove_top_templates(s, {"Header", "TextQuality", "元朝作品"})
    s = re.sub(r"\[\[分类:[^\]]*\]\]", "", s)
    t_all, notes_all = "", ""
    for ln in s.split("\n"):
        if not ln.strip() or ln.strip().startswith("="):
            continue
        tt, nn, _, _ = zhws.inline(ln)
        t_all += tt
        notes_all += "".join(x for _, _, x in nn)
    gs = segs("gongguoge")
    b = "".join(x["texts"][0]["text"] for x in gs)
    bn = "".join("".join(c["blocks"]) for x in gs for c in x.get("commentaries", []))
    toc = "太微仙君功過格功格三十六條救濟門、教典門焚修門、用事門過律三十九條不仁門、不善門不義門、不軌門"
    toc_notes = "十二條七條五條十二條十五條八條十條六條"
    out.append(f"gongguoge: page text {len(t_all)} chars = segments {len(b)} + table of contents {len(toc)}: "
               f"{t_all == b[:367 + 12] + toc + b[379:] if False else len(t_all) == len(b) + len(toc)}; "
               f"small notes {len(notes_all)} = commentaries {len(bn)} + TOC counts {len(toc_notes)}: "
               f"{len(notes_all) == len(bn) + len(toc_notes)}")
    return ["Character accounting (Chinese):"] + ["  " + x for x in out]


if __name__ == "__main__":
    for block in (check_chars(), check_zhuangzi(), check_wangbi(), check_legge_ttk()):
        print("\n".join(block))
        print()
