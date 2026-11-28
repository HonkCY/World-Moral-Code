"""Round-trip check for group confucian-xiaojing-xunzi (run after build.py).

For every Xunzi and Xiaojing segment, the classic text with its commentary blocks put back at
their anchors must reproduce the cached Wikisource wikitext of that paragraph / chapter
(after the documented cleaning: whitespace and -{ }- guards removed, {{另|A|B}} -> A).
Dubs's English must be a substring of the extracted OCR book text, and every Legge chapter's
words must occur in the cached page wikitext.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
import build  # noqa: E402
import dubs  # noqa: E402
from wikitext import LANGCONV, remove_template, template_end  # noqa: E402


def norm_wiki(s: str) -> str:
    s = LANGCONV.sub(r"\1", s)
    s = re.sub(r"\{\{另\|([^|}]*)\|[^}]*\}\}", r"\1", s)
    s = s.replace("{{*|", "\x01").replace("}}", "\x02")
    return re.sub(r"\s+", "", s)


def rebuild(text: str, blocks: list[str], anchors: list) -> str:
    out, last = [], 0
    pre = [b for b, a in zip(blocks, anchors) if a is None]
    for b, a in sorted(((b, a) for b, a in zip(blocks, anchors) if a is not None), key=lambda x: x[1]):
        out.append(text[last:a] + "\x01" + b + "\x02")
        last = a
    out.append(text[last:])
    return "".join(out), pre


def main() -> int:
    bad = 0
    segs = json.loads((ROOT / "data/corpus/segments/xunzi.json").read_text(encoding="utf-8"))["segments"]
    by_ch: dict[int, list[dict]] = {}
    for s in segs:
        by_ch.setdefault(int(s["id"].split(".")[1]), []).append(s)
    for no, ss in sorted(by_ch.items()):
        t = build.read(f"zhws/xunzi/{no:02d}-{build.XUNZI[no - 1]}.wiki")
        m = re.search(r"\{\{\s*Header2?\s*[|\n]", t)
        e = template_end(t, m.start())
        body, _ = remove_template(t[:m.start()] + t[e:], "footer|PD-old")
        raw = "".join(norm_wiki(b) for b in re.split(r"\n[ \t　]*\n", body) if b.strip())
        got = ""
        for s in ss:
            text = s["texts"][0]["text"]
            c = ([c for c in s.get("commentaries", []) if c["source_id"] == "ws-xunzi"]
                 or [{"blocks": [], "anchors": []}])[0]
            r, pre = rebuild(text, c["blocks"], c["anchors"])
            got += r
        if raw != got:
            bad += 1
            i = next(k for k in range(min(len(raw), len(got))) if raw[k] != got[k]) if raw[:len(got)] != got[:len(raw)] else min(len(raw), len(got))
            print(f"xunzi ch {no}: MISMATCH at {i}: raw {raw[i-20:i+20]!r} got {got[i-20:i+20]!r}")
    xs = json.loads((ROOT / "data/corpus/segments/xiaojing.json").read_text(encoding="utf-8"))["segments"]
    t = build.read("zhws/xiaojing/yuzhu-xiaojing.wiki")
    body = t.split("==御注孝經==", 1)[1].split("==孝經音略==", 1)[0]
    parts = re.split(r"^===\s*(.+?)\s*===\s*$", body, flags=re.M)
    for k, s in zip(range(1, len(parts), 2), xs):
        raw = norm_wiki(parts[k + 1])
        c = [c for c in s["commentaries"] if c["interpreter_ref"] == "tang-xuanzong"][0]
        got, _ = rebuild(s["texts"][0]["text"], c["blocks"], c["anchors"])
        if raw != got:
            bad += 1
            print(f"{s['id']}: MISMATCH")
    # Siku notes: the blocks attached to each target chapter are exactly that juan's notes
    import skqs
    for j in sorted(set(skqs.TARGETS.values())):
        _, notes, _ = skqs.parse_juan(j)
        want = sorted(n for _, n in notes if not n.startswith("\x00"))
        got = sorted(b for s in segs if int(s["id"].split(".")[1]) in [k for k, v in skqs.TARGETS.items() if v == j]
                     for c in s.get("commentaries", []) if c["source_id"] == "ws-xunzi-skqs" for b in c["blocks"])
        if want != got:
            bad += 1
            print(f"Siku juan {j}: {len(want)} notes in the page, {len(got)} attached")
    # Dubs: every English chunk is a substring of its Book text (modulo the \n\n -> \n collapse)
    books = {rom: "\n".join(p["text"] for p in ps) for rom, ps in dubs.books().items()}
    allbooks = "\n".join(books.values())
    for s in segs:
        en = [x for x in s["texts"] if x["role"] == "translation"]
        if en and en[0]["text"] not in allbooks:
            bad += 1
            print(f"{s['id']}: Dubs text not found verbatim in the extracted OCR")
    # Legge: every word of the English occurs in the page wikitext
    pages = " ".join(build.read(f"enws/sbe3-pages/{n:04d}.wiki") for n in build.SBE_PAGES)
    pages = re.sub(r"\{\{bl/il\|(.)\}\}", r"\1", pages).replace("''", "")   # markup inside words
    words = set(re.findall(r"[A-Za-zÀ-ÿăâêîôûĕ]+", pages))
    for s in xs:
        en = s["texts"][1]["text"]
        missing = [w for w in re.findall(r"[A-Za-zÀ-ÿăâêîôûĕ]+", en) if w not in words]
        if missing:
            bad += 1
            print(f"{s['id']}: Legge words not in source: {missing[:5]}")
    print("verify:", "OK" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
