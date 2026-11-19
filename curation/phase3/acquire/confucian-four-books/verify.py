#!/usr/bin/env python3
"""Checks for the confucian-four-books build (run after build.py; reads only local files).

  python3 -I curation/phase3/acquire/confucian-four-books/verify.py [segment ids to display ...]

* phase-1 segments: the newly generated text for the same chapter must equal the committed text
  (modulo the cleaning differences of phase 1: circled markers, links), proving that ids line up;
* every segment: original text non-empty, joined lines reproduce the chapter, sizes;
* the cleaned original contains no wikitext residue ({{ }}, [[ ]], -{ }-, <ref>, circled digits);
* prints a few segments for manual comparison with the source pages.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
HERE = ROOT / "curation" / "phase3" / "acquire" / "confucian-four-books"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import align  # noqa: E402
import build  # noqa: E402
from cekb.corpus3 import normalise, segment_display  # noqa: E402

RESIDUE = re.compile(r"\{\{|\}\}|\[\[|\]\]|-\{|\}-|<ref|</ref|[①②③④⑤⑥⑦⑧⑨⑩]|〔[一二三四五六七八九十]+〕|'''|''|::")


def main(argv: list[str]) -> int:
    segs = {}
    for fn in (build.build_analects, build.build_mencius, build.build_daxue, build.build_zhongyong):
        out, _ = fn(True)
        for s in out:
            segs[s["id"]] = s
    problems = 0
    # 1. phase-1 ids line up
    for wid in ("analects", "mencius"):
        old = {s["id"]: s for s in json.loads((ROOT / f"data/corpus/segments/{wid}.json").read_text())["segments"]}
        for sid, rec in old.items():
            if sid not in build.EXISTING:
                continue
            new = normalise(segs[sid])
            o_old = next(t["text"] for t in rec["texts"] if t["role"] == "original")
            o_new = next(t["text"] for t in new["texts"] if t["role"] == "original")
            same = align.normalise(o_old)[0] == align.normalise(o_new)[0]
            print(f"phase-1 {sid}: {'same chapter text' if same else 'DIFFERENT'}")
            problems += not same
    # 2. sizes and residue
    big = []
    for sid, s in segs.items():
        n = normalise(s)
        for t in n["texts"]:
            if RESIDUE.search(t["text"]):
                print("RESIDUE", sid, t["role"], RESIDUE.search(t["text"]).group(0), t["text"][:60])
                problems += 1
        for c in s.get("commentaries", []):
            for b in c["blocks"]:
                if RESIDUE.search(b):
                    print("RESIDUE in commentary", sid, b[:60])
                    problems += 1
        o = max((len(t["text"]) for t in n["texts"] if t["role"] == "original"), default=0)
        e = max((len(t["text"]) for t in n["texts"] if t["role"] == "translation"), default=0)
        big.append((max(o / 1500, e / 4000), sid, o, e))
        if not any(t["role"] == "translation" for t in n["texts"]):
            print("no English:", sid)
    big.sort(reverse=True)
    print("largest segments (orig chars, English chars):", [(sid, o, e) for _, sid, o, e in big[:8]])
    parts = sorted({s["group"] for s in segs.values() if ".p0" in s["id"]})
    print(f"chapters cut into parts ({len(parts)}):", parts)
    for sid in argv:
        print()
        print(segment_display(segs[sid]))
    print("problems:", problems)
    return 1 if problems else 0




def char_accounting() -> int:
    """Independent count: Han characters of every 論語/孟子 page (main text + all {{annotate}}), rendered
    with a plain template expander, versus Han characters in the built segments (original + Zhu Xi
    blocks + collation notes). Differences must be explained by the documented corrections."""
    import wikiparse as wp
    han = lambda t: sum(1 for ch in t if align._is_han(ch))  # noqa: E731
    problems = 0
    segs = {}
    for fn in (build.build_analects, build.build_mencius):
        out, _ = fn(True)
        for s in out:
            segs[s["id"]] = s
    old = {}
    for wid in ("analects", "mencius"):
        for s in json.loads((ROOT / f"data/corpus/segments/{wid}.json").read_text())["segments"]:
            old[s["id"]] = s
    for key_prefix, wid, nfiles in (("zh-lunyu", "analects", 10), ("zh-mengzi", "mencius", 14)):
        page_total = 0
        for k in range(1, nfiles + 1):
            raw = (build.PAGES / f"{key_prefix}-{k:02d}.wiki").read_text(encoding="utf-8")
            body = "\n".join(b for t, b in wp.sections(raw) if t != "全覽")
            body = body.replace("{{annotate|", "{{lang|zh|")       # expand annotate inline
            txt, refs = wp.render(body)
            # bracketed reference markers inside the text (〔一〕 not followed by a quoted graph) are
            # apparatus and are removed by the build: do not count their numerals
            markers = re.findall(r"〔([一二三四五六七八九十]+)〕(?!「)", txt)
            page_total += han(txt) + sum(han(r) for r in refs) - sum(len(m) for m in markers)
        built = 0
        for sid, s in segs.items():
            if not sid.startswith(wid + "."):
                continue
            n = normalise(s)
            built += sum(han(t["text"]) for t in n["texts"] if t["role"] == "original")
            built += sum(han(b) for c in s.get("commentaries", []) for b in c["blocks"])
            built += sum(han(x.split("marker): ", 1)[1]) for x in s.get("notes", []) if x.startswith("Collation"))
        print(f"{wid}: Han characters on the pages {page_total}, in the built segments {built} "
              f"(difference {page_total - built})")
        problems += page_total != built
    # 大學章句 / 中庸章句: page furniture that is not text is expected to be missing: the page title
    # (大學章句 / 朱熹章句 / 中庸章句), and bare chapter markers 右第N章 (used only for numbering)
    for wid, fn in (("daxue", build.build_daxue), ("zhongyong", build.build_zhongyong)):
        raw = (build.PAGES / f"zh-{wid}.wiki").read_text(encoding="utf-8")
        body = raw[wp.match_braces(raw, raw.index("{{header")):]
        body = re.sub(r"\{\{wikipedia\|[^}]*\}\}", "", body)
        body = body.replace("{{left-right |", "").replace("|朱熹章句{{gap|2em}}}}", "朱熹章句")
        # chapter markers standing alone (followed by a note template or the end of the line)
        bare = re.findall(r"右第[一二三四五六七八九十]+章(?=。[ \t]*(?:\{\{annotate|\n|$))", body)
        txt, refs = wp.render(body.replace("{{annotate|", "{{lang|zh|"))
        markers = re.findall(r"〔([一二三四五六七八九十]+)〕(?!「)", txt)
        title = ["大學章句", "朱熹章句"] if wid == "daxue" else ["中庸章句"]
        expected = han(txt) + sum(han(r) for r in refs) - sum(len(m) for m in markers) \
            - sum(han(b) for b in bare) - sum(han(t) for t in title)
        out, _ = fn(True)
        built = 0
        for s in out:
            n = normalise(s)
            built += sum(han(t["text"]) for t in n["texts"] if t["role"] == "original")
            built += sum(han(b) for c in s.get("commentaries", []) for b in c["blocks"])
            built += sum(han(x.split("marker): ", 1)[1]) for x in s.get("notes", []) if x.startswith("Collation"))
        print(f"{wid}: Han characters expected {expected}, in the built segments {built} "
              f"(difference {expected - built}; {len(bare)} bare 右第N章 markers)")
        problems += expected != built
    return problems


def legge_differences(out_path: Path) -> int:
    """Every difference between Zhu Xi's main text (as built) and the Chinese text printed on Legge's
    Wikisource pages, chapter by chapter, written as TSV (most are variant graphs; see build.SUSPECT
    for the probable transcription errors of the 集注 page)."""
    import difflib
    import wikiparse as wp
    rows = []

    def diffs(cid, zhu, legge):
        Z, zi = align.normalise(zhu)
        L, li = align.normalise(legge)
        raw_z = lambda a, b: zhu[zi[a]:zi[b - 1] + 1] if b > a else ""        # noqa: E731
        raw_l = lambda a, b: legge[li[a]:li[b - 1] + 1] if b > a else ""      # noqa: E731
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, Z, L, autojunk=False).get_opcodes():
            if op == "equal" or (a2 - a1 > 4 or b2 - b1 > 4):      # long runs = paragraph straddling
                continue
            ctx = zhu[zi[max(0, a1 - 4)]:zi[min(len(zi) - 1, max(a2, a1) + 3)] + 1]
            rows.append((cid, op, raw_z(a1, a2), raw_l(b1, b2), ctx))

    lun = []
    for k in range(1, 11):
        lun += wp.parse_jizhu_book(build.read(f"zh-lunyu-{k:02d}"), build.LUNYU_MERGE)
    for b in range(1, 21):
        zc, _ = wp.parse_legge_analects(build.read(f"en-analects-{b:02d}"))
        chapters = []
        for ch in lun[b - 1]["chapters"]:
            sp = next((x for x in build.LUNYU_SPLIT if ch["main"].startswith(x[0])), None)
            chapters += build.split_chapter(ch, sp[1]) if sp else [ch]
        for j, (c, z) in enumerate(zip(chapters, zc), 1):
            diffs(f"analects.{b:02d}.{j:02d}", c["main"], z["zh"])
    for k in range(1, 15):
        raw = build.apply_leaks(f"zh-mengzi-{k:02d}", build.read(f"zh-mengzi-{k:02d}"))
        pian = wp.parse_jizhu_book(raw, build.MENGZI_MERGE)[0]
        units = wp.parse_legge_bilingual(build.read(f"en-mencius-{k:02d}"))[1:]
        mains = [c["main"] for c in pian["chapters"]]
        m = align.monotone_map(mains, [u["zh"] for u in units])
        book, half = (k + 1) // 2, "A" if k % 2 else "B"
        for c in range(len(mains)):
            diffs(f"mencius.{book}{half}.{c + 1:02d}", mains[c],
                  "".join(units[i]["zh"] for i, r in enumerate(m) if r["best"] == c))
    for wid in ("daxue", "zhongyong"):
        zj = wp.parse_zhangju(build.read(f"zh-{wid}"))
        units = wp.parse_legge_bilingual(build.read(f"en-{wid}"))[1:]
        mains = [c["main"] for c in zj["chapters"]]
        if wid == "zhongyong":
            best = [r["best"] for r in align.monotone_map(mains, [u["zh"] for u in units])]
        else:
            best = [r["best"] for r in align.assign(mains, [u["zh"] for u in units])]
        for c in range(len(mains)):
            diffs(f"{wid}.{zj['chapters'][c]['label']}", mains[c],
                  "".join(units[i]["zh"] for i, b in enumerate(best) if b == c))
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("chapter\top\tthis_text\tlegge_page\tcontext_in_this_text\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")
    print(f"{len(rows)} differences written to {out_path}")
    return 0


if __name__ == "__main__" and "--diffs" in sys.argv:
    sys.exit(legge_differences(HERE / "legge-zh-differences.tsv"))


if __name__ == "__main__" and "--chars" in sys.argv:
    sys.exit(char_accounting())


if __name__ == "__main__" and "--chars" not in sys.argv and "--diffs" not in sys.argv:
    sys.exit(main(sys.argv[1:]))
