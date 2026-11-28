#!/usr/bin/env python3
"""Independent check of the chinese-mahayana segments against the raw CBETA XML.

    python3 -I curation/phase3/acquire/chinese-mahayana/verify.py

Does not use cbetaxml.py: the <body> of each XML file is flattened with regular expressions
(inline notes → （…）, gaiji → the character inside <g>, CB00595 → 麨 as build.py documents, every
other tag removed, all whitespace removed).  Then
  1. every line of every segment must occur in the flattened body, in segment order, without
     overlap (a monotonic left-to-right search);
  2. whatever the segments do not cover must be structural text only: headings, juan titles,
     bylines, CBETA table-of-contents entries and the document number (and, for fanwang, the
     out-of-scope 卷上 before the 菩薩戒序).
Prints a short report; exits 1 on any failure.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
XMLP5 = ROOT / ".cache" / "sources" / "chinese-mahayana" / "cbeta-xml-p5"
WORKS = {"fanwang": "T/T24/T24n1484.xml", "sifen-bhiksu": "T/T22/T22n1429.xml",
         "sifen-bhiksuni": "T/T22/T22n1431.xml", "youposai": "T/T24/T24n1488.xml"}


def flatten(xml: str) -> tuple[str, list[str]]:
    body = xml[xml.index("<body>") + len("<body>"):xml.index("</body>")]
    body = re.sub(r'<note place="inline">', "（", body)
    body = re.sub(r"</note>", "）", body)
    if re.search(r"<note\b", body):
        raise SystemExit("unexpected non-inline note in body")
    structural = []
    for tag in ("head", "cb:jhead", "byline", "cb:mulu", "cb:docNumber"):
        for m in re.finditer(rf"<{tag}\b[^>]*>(.*?)</{tag}>", body, re.S):
            t = re.sub(r"<[^>]+>", "", m.group(1))
            t = re.sub(r"\s+", "", t)
            if t:
                structural.append(t)
    body = body.replace('<g ref="#CB00595">\U000f0253</g>', "麨")
    body = re.sub(r'<g ref="#CB\d+">([^<]*)</g>', r"\1", body)
    flat = re.sub(r"<[^>]+>", "", body)
    flat = re.sub(r"\s+", "", flat)
    return flat, structural


def main() -> int:
    ok = True
    for wid, rel in WORKS.items():
        flat, structural = flatten((XMLP5 / rel).read_text(encoding="utf-8"))
        segs = json.loads((ROOT / "data" / "corpus" / "segments" / f"{wid}.json").read_text(encoding="utf-8"))["segments"]
        pos = 0
        covered = []
        start = None
        for s in segs:
            for line in s["texts"][0]["text"].split("\n"):
                i = flat.find(line, pos)
                if i < 0:
                    print(f"FAIL {wid}: {s['id']}: line not found after offset {pos}: {line[:40]}")
                    ok = False
                    break
                if start is None:
                    start = i
                covered.append((i, i + len(line)))
                pos = i + len(line)
        # leftovers between covered spans (and after the last one)
        gaps = []
        # fanwang's scope is juan 2 only: text before the first segment is the out-of-scope 卷上;
        # for the other works the text before the first segment must be structural, like any gap
        prev = start if wid == "fanwang" else 0
        for a, b in covered:
            if a > prev:
                gaps.append(flat[prev:a])
            prev = b
        if prev < len(flat):
            gaps.append(flat[prev:])
        left = "".join(gaps)
        for t in sorted(structural, key=len, reverse=True):
            left = left.replace(t, "", 1)
        n_lines = len(covered)
        before = flat[:start]
        print(f"{wid:<16} {len(segs):4} segments, {n_lines:5} lines found in order; "
              f"uncovered non-structural characters inside scope: {len(left)}; text before scope: {len(before)}")
        if left:
            print("   leftover:", left[:200])
            ok = False
        if wid == "fanwang" and not before.endswith("梵網經卷上" + "菩薩戒序" + "梵網經菩薩戒序"):
            print("   fanwang: text before the 菩薩戒序 does not end with the 卷上 closing title")
            ok = False
    print("VERIFY OK" if ok else "VERIFY FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
