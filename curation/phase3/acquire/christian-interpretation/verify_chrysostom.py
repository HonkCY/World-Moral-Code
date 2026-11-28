"""Check CCEL's text of the target homilies against an independent OCR of the 1888 printing:
report runs of >= MIN consecutive OCR words missing from CCEL (possible lost passages) and runs of
CCEL words missing from the OCR.  Diagnostic only (not used by build.py)."""

from __future__ import annotations

import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import w_chrysostom as w  # noqa: E402
from common import int_to_roman, read_bytes  # noqa: E402

MIN = 25


def ocr_homily(text: str, h: int) -> str:
    rn = int_to_roman(h)
    starts = [m.start() for m in re.finditer(r"\n\s*HOMILY\s+" + rn + r"\.\S*\s*\n", text)]
    if not starts:
        return ""
    s = starts[-1]
    nxt = re.search(r"\n\s*HOMILY\s+" + int_to_roman(h + 1) + r"\.\s*\n", text[s + 10:])
    e = s + 10 + nxt.start() if nxt else s + 60000
    chunk = text[s:e]
    blocks = [b for b in re.split(r"\n\s*\n", chunk) if b.strip()]
    keep = []
    for b in blocks:
        lines = [ln for ln in b.split("\n") if ln.strip() and not any(r.match(ln.strip()) for r in w.RUNHEAD)]
        if not lines or (w.FOOT.match(lines[0]) and keep):
            continue
        keep.append("\n".join(lines))
    return w.ocrvote.dehyphenate("\n".join(keep))


def keys(s: str) -> list[str]:
    return [k for k in (re.sub(r"[^a-z]", "", t.lower()) for t in s.split()) if k]


def shingles(ks: list[str], n: int = 5) -> set[tuple[str, ...]]:
    return {tuple(ks[i:i + n]) for i in range(len(ks) - n + 1)}


def main():
    hom = w._ccel_homilies()
    raw = read_bytes(w.CCEL_FILE).decode("utf-8")
    all_ccel = shingles(keys(re.sub(r"<[^>]+>", " ", raw)))      # body + footnotes
    ocr = read_bytes(w.OCR_WITNESSES[0]).decode("utf-8")
    for h in w.TARGET:
        c = keys(" ".join(t for _, _, t in hom[h]))
        o = keys(ocr_homily(ocr, h))
        sm = SequenceMatcher(None, c, o, autojunk=False)
        print(f"Hom. {h}: ccel {len(c)} words, ocr {len(o)} words, ratio {sm.ratio():.3f}")
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("insert", "replace") and j2 - j1 >= MIN:
                run = o[j1:j2]
                sh = shingles(run)
                found = sum(1 for s in sh if s in all_ccel)
                share = found / max(1, len(sh))
                flag = "LOST?" if share < 0.3 else "in CCEL (notes)"
                print(f"   OCR-only run of {j2 - j1} words, {share:.0%} of 5-grams found elsewhere in CCEL -> {flag}: "
                      f"{' '.join(run[:14])} ...")


if __name__ == "__main__":
    main()
