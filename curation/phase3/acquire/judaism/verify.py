"""Independent checks of the `judaism` group output against the cached Sefaria downloads.

1. Offline (always): for every source unit, the words of the raw HTML (tags removed by a plain regex,
   entities decoded, NFC) must equal, in order, the words of the stored text followed by the stored
   footnotes once footnotes are cut out of the raw unit — i.e. nothing was added, dropped or reordered
   except moving footnotes into `commentaries`.
2. --online: re-fetches a few refs through Sefaria's older v1 texts API (a different endpoint from the
   v3 API used by build.py) and checks that the stored segment text equals the cleaned v1 text.

Run from the repository root:  python3 -I curation/phase3/acquire/judaism/verify.py [--online]
"""

from __future__ import annotations

import html
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build as B  # noqa: E402
import fetch as F  # noqa: E402

SEG_DIR = ROOT / "data/corpus/segments"
FOOT = re.compile(r'<sup class="footnote-marker">.*?</sup>', re.S)


def words(s: str) -> list[str]:
    """Inline tags add no whitespace in HTML; only <br> separates words."""
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return unicodedata.normalize("NFC", s).split()


def first_diff(a: list[str], b: list[str]) -> str:
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return f"word {i}: raw {' '.join(a[max(0, i - 3):i + 4])!r} vs stored {' '.join(b[max(0, i - 3):i + 4])!r}"
    return f"length raw {len(a)} vs stored {len(b)}"


def cut_footnotes(raw: str) -> tuple[str, list[str]]:
    """Footnote extraction by counting <i ...> / </i> depth (independent of build.py's HTMLParser).
    Footnotes are inline elements, so cutting them inserts no whitespace (checked separately: no
    footnote in these texts sits between two letters, so no words are glued together)."""
    out, notes, i = [], [], 0
    raw = FOOT.sub("", raw)
    while True:
        j = raw.find('<i class="footnote">', i)
        if j < 0:
            out.append(raw[i:])
            break
        out.append(raw[i:j])
        k, depth = j + len('<i class="footnote">'), 1
        while depth:
            a, b = raw.find("<i", k), raw.find("</i>", k)
            if a != -1 and a < b and raw[a + 2] in " >":
                depth, k = depth + 1, a + 2
            else:
                depth, k = depth - 1, b + 4
        notes.append(raw[j + len('<i class="footnote">'):k - 4])
        i = k
    return "".join(out), notes


def load_segments(wid: str) -> dict[str, dict]:
    return {s["id"]: s for s in json.loads((SEG_DIR / f"{wid}.json").read_text(encoding="utf-8"))["segments"]}


def check_unit(raw: str, text: str, notes: list[str], where: str, errs: list[str]) -> None:
    main, raw_notes = cut_footnotes(raw)
    if words(main) != text.split():
        errs.append(f"{where}: running text differs from raw — {first_diff(words(main), text.split())}")
    rn = [w for n in raw_notes for w in words(n)]
    sn = [w for n in notes for w in n.split()]
    if rn != sn:
        errs.append(f"{where}: footnotes differ from raw — {first_diff(rn, sn)}")


def offline() -> list[str]:
    errs: list[str] = []
    n = 0
    segs = load_segments("avot")
    he, _, _ = B.load_version("Pirkei Avot", "he", "Torat Emet 357")
    en, _, _ = B.load_version("Pirkei Avot", "en", "Mishnah Yomit by Dr. Joshua Kulp")
    for c, ch in enumerate(he, 1):
        for m, raw in enumerate(ch, 1):
            line = segs[f"avot.{c}.{m:02d}"]["lines"][0]
            check_unit(raw, line["o"], [], f"avot {c}:{m} he", errs)
            check_unit(en[c - 1][m - 1], line["en"], [], f"avot {c}:{m} en", errs)
            n += 2
    for wid, cfg in B.MT.items():
        segs = load_segments(wid)
        enc = B.EN_MT[cfg["en"]]
        he, _, _ = B.load_version(cfg["index"], "he", "Torat Emet 363")
        en, _, _ = B.load_version(cfg["index"], "en", enc["vt"])
        fmt = "{:0%dd}" % cfg["pad"]
        for c, ch in enumerate(en, 1):
            for h, raw in enumerate(ch, 1):
                s = segs[f"{wid}.{fmt.format(c)}.{h:02d}"]
                notes = [b for cm in s.get("commentaries", []) for b in cm["blocks"]]
                check_unit(raw, s["lines"][0]["en"], notes, f"{wid} {c}:{h} en", errs)
                n += 1
                if c <= len(he) and h <= len(he[c - 1]):
                    check_unit(he[c - 1][h - 1], s["lines"][0]["o"], [], f"{wid} {c}:{h} he", errs)
                    n += 1
    segs = load_segments("sefer-hamitzvot")
    for key, tref in (("pos", F.SHM_POS), ("neg", F.SHM_NEG)):
        he, _, _ = B.load_version(tref, "he", "Sefer HaMitzvot, Warsaw 1883")
        en, _, _ = B.load_version(tref, "en", F.NATAF)
        for i, (hs, es) in enumerate(zip(he, en), 1):
            lines = segs[f"sefer-hamitzvot.{key}{i:03d}"]["lines"]
            assert len(lines) == len(hs)
            for ln, hu, eu in zip(lines, hs, es):
                check_unit(hu, ln["he"], [], f"shm {key}{i} he", errs)
                if "en" in ln:
                    check_unit(eu, ln["en"], [], f"shm {key}{i} en", errs)
                n += 2
    print(f"offline: {n} units compared, {len(errs)} problem(s)")
    return errs


SPOT = [  # (v1 ref, Hebrew version, English version, segment work, segment id)
    ("Pirkei Avot 6:11", "Torat Emet 357", "Mishnah Yomit by Dr. Joshua Kulp", "avot", "avot.6.11"),
    ("Mishneh Torah, Human Dispositions 1:4", "Torat Emet 363", F.HYAMSON, "mt-deot", "mt-deot.1.04"),
    ("Mishneh Torah, Repentance 1:1", "Torat Emet 363", F.HYAMSON, "mt-teshuvah", "mt-teshuvah.01.01"),
    ("Mishneh Torah, Gifts to the Poor 10:7", "Torat Emet 363", F.MESZLER, "mt-matnot-aniyim",
     "mt-matnot-aniyim.10.07"),
    ("Sefer HaMitzvot, Positive Commandments 206", "Sefer HaMitzvot, Warsaw 1883", F.NATAF, "sefer-hamitzvot",
     "sefer-hamitzvot.pos206"),
    ("Sefer HaMitzvot, Negative Commandments 179", "Sefer HaMitzvot, Warsaw 1883", F.NATAF, "sefer-hamitzvot",
     "sefer-hamitzvot.neg179"),
]


def online() -> list[str]:
    errs: list[str] = []
    for ref, vhe, ven, wid, sid in SPOT:
        url = (f"{F.API}/texts/{F.q(ref)}?context=0&commentary=0&pad=0"
               f"&vhe={F.q(vhe)}&ven={F.q(ven)}")
        p = F.fetch(url, F.CACHE / (F.cache_name("spotcheck-v1", ref) + ".json"))
        d = json.loads(p.read_text(encoding="utf-8"))
        seg = load_segments(wid)[sid]
        he_key, en_key = ("he", "en") if "he" in seg["line_meta"] else ("o", "en")
        v1_he = d["he"] if isinstance(d["he"], list) else [d["he"]]
        v1_en = d["text"] if isinstance(d["text"], list) else [d["text"]]
        got_he = [B.clean(u, "spot")[0] for u in v1_he]
        got_en = [B.clean(u, "spot")[0] for u in v1_en]
        want_he = [ln[he_key] for ln in seg["lines"] if he_key in ln]
        want_en = [ln[en_key] for ln in seg["lines"] if en_key in ln]
        ok = got_he == want_he and got_en == want_en
        print(f"online {ref}: {'same' if ok else 'DIFFERENT'} "
              f"(v1 versions: he={d.get('heVersionTitle')!r}, en={d.get('versionTitle')!r})")
        if not ok:
            errs.append(f"{sid}: differs from v1 API text of {ref}")
    return errs


if __name__ == "__main__":
    problems = offline()
    if "--online" in sys.argv[1:]:
        problems += online()
    for e in problems[:50]:
        print("PROBLEM", e)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
