#!/usr/bin/env python3
"""Character accounting for the confucian-neo build (run after build.py).

For every source page, the multiset of Han characters in the page body (markup removed, link
targets dropped, footnotes and small-type notes included) is compared with the Han characters
stored for it (segment texts + commentary blocks + segment notes that quote the page).  Every
difference is printed; the expected ones (e.g. 卷 headings and 「凡…條」 counts, which are kept
as metadata rather than text) are listed in EXPECTED.

Run:  python3 -I curation/phase3/acquire/confucian-neo/verify.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from wtext import strip_conv  # noqa: E402

RAW = ROOT / ".cache" / "sources" / "confucian-neo" / "ws" / "raw"
SEG = ROOT / "data" / "corpus" / "segments"
HAN = re.compile(r"[㐀-䶿一-鿿豈-﫿\U00020000-\U0003134f]")


def han(s: str) -> Counter:
    return Counter(HAN.findall(s))


def page_chars(raw: str, start_after: str | None = None, end_before: str | None = None) -> Counter:
    body = raw
    if "{{header" in body:
        body = body[body.index("}}", body.index("{{header")) + 2:]
    if start_after:
        body = body[body.index(start_after) + len(start_after):]
    if end_before and end_before in body:
        body = body[:body.index(end_before)]
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"<子部[^>]*>", "", body)
    body = re.sub(r"\[\[[Cc]ategory:[^\]]*\]\]", "", body)
    body = re.sub(r"\{\{另\|", "{{", body)
    body = re.sub(r"\[\[(?:[^\[\]|]*\|)?([^\[\]]*)\]\]", r"\1", body)       # keep link labels only
    body = re.sub(r"\{\{(SKQS header|SKQS footer|SK list|PD-old|header|清朝作品|明朝作品|南宋作品|reflist)[^{}]*\}\}", "", body)
    body = re.sub(r"\{\{SKchar\|\d+\}\}", "〓", body)
    return han(strip_conv(body))


def seg_chars(segs: list[dict], with_notes=True) -> Counter:
    c = Counter()
    for s in segs:
        for t in s["texts"]:
            if t["role"] == "original":
                c += han(t["text"])
        for cm in s.get("commentaries", []):
            for b in cm["blocks"]:
                c += han(b)
        if with_notes:
            for n in s.get("notes", []):
                # only notes that quote the page (footnotes / small-type edition notes / variants)
                m = re.match(r"(Wikisource footnote[^:]*|Edition note[^:]*|Editorial remark[^:]*): (.*)$", n, re.S)
                if m:
                    c += han(re.sub(r"……（以下從略.*$", "", m.group(2), flags=re.S))
                m = re.match(r"「(.+?)」一作「(.+?)」", n)
                if m:
                    c += han(re.sub(r"……（以下從略.*$", "", m.group(2), flags=re.S))
    return c


def report(name: str, src: Counter, out: Counter, expected: str = "") -> bool:
    exp = han(expected)
    missing = src - out - exp
    extra = out - src
    unexpected_exp = exp - (src - out)
    ok = not missing and not extra and not unexpected_exp
    print(f"{'OK  ' if ok else 'DIFF'} {name}: source {sum(src.values())} Han chars, stored {sum(out.values())}")
    if missing:
        print("     not stored:", "".join(sorted(missing.elements()))[:300])
    if extra:
        print("     not in source:", "".join(sorted(extra.elements()))[:300])
    if unexpected_exp:
        print("     expected-missing but stored:", "".join(sorted(unexpected_exp.elements())))
    return ok


def load(work: str) -> list[dict]:
    return json.loads((SEG / f"{work}.json").read_text(encoding="utf-8"))["segments"]


def main() -> int:
    ok = True
    js = load("jinsilu")
    zh = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二", "十三", "十四"]
    for j in range(1, 15):
        raw = (RAW / f"近思錄__卷{j:02d}.wiki").read_text(encoding="utf-8")
        segs = [s for s in js if s["id"].startswith(f"jinsilu.{j:02d}.")]
        out = Counter()
        for s in segs:
            out += han(s["texts"][0]["text"])
            for cm in s.get("commentaries", []):
                if cm["source_id"] == "ws-jinsilu":
                    for b in cm["blocks"]:
                        out += han(b)
            for n in s.get("notes", []):
                m = re.match(r"Wikisource footnote[^:]*: (.*)$", n, re.S)
                if m:
                    out += han(m.group(1))
        head = raw[raw.index("}}", raw.index("{{header")) + 2:].strip().split("\n")[0]
        ok &= report(f"近思錄 卷{zh[j - 1]} (punctuated)", page_chars(raw), out, expected=head)
        sraw = (RAW / f"近思錄_(四庫全書本)__卷{j:02d}.wiki").read_text(encoding="utf-8")
        sout = Counter()
        for s in segs:
            for t in s["texts"]:
                if t["source_id"] == "ws-jinsilu-skqs":
                    sout += han(t["text"])
            for cm in s.get("commentaries", []):
                if cm["source_id"] == "ws-jinsilu-skqs":
                    for b in cm["blocks"]:
                        sout += han(b)
        poem = sraw[sraw.index("<poem>") + 6:sraw.index("</poem>")]
        # header/trailer lines and the 卷 title/summary are metadata (the summary is stored from the
        # punctuated witness); list them as expected
        lines = [ln.strip("　 ") for ln in poem.split("\n") if ln.strip()]
        k = next(i for i, ln in enumerate(lines) if ln.startswith("此卷"))
        expected = re.sub(r"\{\{SK (notes|anchor)\|", "", "".join(lines[:k + 1]))
        trailer = "".join(ln for ln in lines[-2:] if re.search(r"近思[録錄]卷", ln))
        tail_in_last = re.search(r"近思[録錄]卷[一二三四五六七八九十]+$", lines[-1])
        if tail_in_last and len(lines[-1]) > 10:
            trailer = tail_in_last.group(0)
        ok &= report(f"近思錄 卷{zh[j - 1]} (Siku 葉采集解)", page_chars(poem), sout, expected=expected + trailer)
    # 前引 and 呂祖謙後引
    pre = [s for s in js if s["id"] == "jinsilu.00.preface"]
    ok &= report("近思錄 前引", page_chars((RAW / "近思錄__前引.wiki").read_text(encoding="utf-8")), seg_chars(pre))
    post = [s for s in js if s["id"] == "jinsilu.99.postface"]
    hy = (RAW / "近思錄__後序·提要.wiki").read_text(encoding="utf-8")
    ok &= report("近思錄 呂祖謙後引", page_chars(hy, "==呂祖謙後引==", "==葉平巖"), seg_chars(post, False))

    cx = load("chuanxilu")
    for zhj, n in (("上", 1), ("中", 2), ("下", 3)):
        raw = (RAW / f"傳習錄__卷{zhj}.wiki").read_text(encoding="utf-8")
        body = raw[:raw.index("==註釋==")]
        src = page_chars(body)
        # headings are kept as context, not text; long footnotes are abridged on purpose
        heads = "".join(re.sub(r"<ref>.*?</ref>", "", m.group(1), flags=re.S)
                        for m in re.finditer(r"^=+\s*(.*?)\s*=+\s*$", body, re.M))
        segs = [s for s in cx if s["id"].startswith(f"chuanxilu.{n}.")]
        out = seg_chars(segs)
        long_refs = "".join(m.group(1) for m in re.finditer(r"<ref>(.*?)</ref>", body, re.S) if len(m.group(1)) > 400)
        abridged = Counter()
        for s in segs:
            for note in s.get("notes", []):
                m = re.match(r"Wikisource footnote[^:]*: (.*)……（以下從略", note, re.S)
                if m:
                    abridged += han(m.group(1))
        exp = han(heads) + (han(long_refs) - abridged)
        ok &= report(f"傳習錄 卷{zhj}", src, out, expected="".join(exp.elements()))
    jx = load("zhuzi-jiaxun")
    raw = (RAW / "朱子家訓.wiki").read_text(encoding="utf-8")
    ok &= report("朱子家訓", page_chars(raw[raw.index("<poem>"):raw.index("</poem>")]), seg_chars(jx))
    dz = load("dizigui")
    raw = (RAW / "弟子規.wiki").read_text(encoding="utf-8")
    heads = "".join(m.group(1) for m in re.finditer(r"^==\s*(.*?)\s*==\s*$", raw, re.M))
    ok &= report("弟子規", page_chars(raw), seg_chars(dz), expected=re.sub(r"\{\{另\|([^|]*)\|([^}]*)\}\}", r"\1\2", heads))
    print("ALL OK" if ok else "DIFFERENCES FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
