"""Independent checks of the `islam` group output (run after build.py).

1. Fidelity: the characters of every segment line (whitespace ignored) are, in order, exactly the
   characters of the source file with only the documented markup removed — Tanzil XML / txt,
   OpenITI mARkdown — and every en/zh line equals the HadeethEnc CSV field of the recorded id.
2. Riyāḍ numbering: each OpenITI ḥadīth n is compared with Wikisource's ḥadīth n (a second
   digital witness numbered independently); low similarity would reveal a numbering slip.
3. Lacunae: passages of >= LACUNA characters (comparison form) found in Wikisource's ḥadīth but
   nowhere in the OpenITI text, and the reverse.

Writes curation/phase3/acquire/islam/verify_report.json and prints a summary.
"""

from __future__ import annotations

import difflib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))

import fetch as F  # noqa: E402
import hadeethenc as H  # noqa: E402
import ws_riyad  # noqa: E402

SEG = ROOT / "data/corpus/segments"
LACUNA = 40


def segs(work: str) -> list[dict]:
    return json.loads((SEG / f"{work}.json").read_text(encoding="utf-8"))["segments"]


def nows(s: str) -> str:
    return re.sub(r"\s+", "", s)


def mark_free(path: Path) -> str:
    """OpenITI file -> its text with the mARkdown markup removed (whitespace dropped)."""
    body = path.read_text(encoding="utf-8").split("#META#Header#End#", 1)[1]
    out = []
    for line in body.split("\n"):
        if line.startswith("### "):
            continue                                     # headings: checked separately
        line = re.sub(r"^(# |~~)", "", line)
        line = re.sub(r"PageV\d+P\d+", "", line)
        line = re.sub(r"\bms\d+\b", "", line)
        line = line.replace("%~%", "")
        out.append(line)
    return nows("".join(out))


def check_quran(rep: dict) -> None:
    q = ET.parse(F.TANZIL / "quran-uthmani.xml").getroot()
    ar = {(int(s.get("index")), int(a.get("index"))): a.get("text") for s in q for a in s}
    bas = {int(s.get("index")): s[0].get("bismillah") for s in q if s[0].get("bismillah")}
    en = {}
    for line in (F.TANZIL / "en.pickthall.txt").read_text(encoding="utf-8").split("\n"):
        if line and not line.startswith("#"):
            s, a, t = line.split("|", 2)
            en[(int(s), int(a))] = t
    seen, bad = set(), []
    for sg in segs("quran"):
        for ln in sg["lines"]:
            s, a = ln["ref"].split(":")
            s = int(s)
            if a == "basmala":
                if ln["o"] != bas[s] or "en" in ln:
                    bad.append(ln["ref"])
                continue
            k = (s, int(a))
            seen.add(k)
            if ln["o"] != ar[k] or ln["en"] != re.sub(r"\s+", " ", en[k]).strip():
                bad.append(ln["ref"])
    rep["quran"] = {"verses_checked": len(seen), "all_verses_present": seen == set(ar),
                    "mismatches": bad}


def check_openiti(work: str, path: Path, rep: dict) -> None:
    lines = [ln["o"] for sg in segs(work) for ln in sg["lines"]]
    got = nows("".join(lines))
    src = mark_free(path)
    # the build drops the inline ḥadīth numbers "11/501-" and "13/1892" and one duplicate bāb heading
    if work == "riyad-salihin":
        src = src.replace("11/501-", "", 1).replace("13/1892", "", 1)
        src = src.replace(nows("باب استحباب صوم ستة من أيام من شوال"), "", 1)
    if work == "nawawi40":
        got = got.replace(nows("أما بعد:"), "", 1)       # heading text joined to its paragraph
    diffs = []
    if got != src:                       # report where the two first diverge (whole-text diff is too slow)
        i = next((k for k, (x, y) in enumerate(zip(got, src)) if x != y), min(len(got), len(src)))
        diffs.append({"at": i, "segments": got[max(0, i - 40):i + 60], "source": src[max(0, i - 40):i + 60]})
    rep[work] = {"chars_in_segments": len(got), "chars_in_source": len(src), "identical": got == src,
                 "differences": diffs}


def check_he(rep: dict) -> None:
    _, en = H.load(F.he_csv_path("en"))
    _, zh = H.load(F.he_csv_path("zh"))
    bad, n = [], 0
    for work in ("nawawi40", "riyad-salihin"):
        for sg in segs(work):
            for ln in sg["lines"]:
                for lang, rows in (("en", en), ("zh", zh)):
                    if lang in ln:
                        n += 1
                        hid = ln["hadeethenc"][lang]["id"]
                        if ln[lang] != re.sub(r"\s+", " ", rows[hid]["hadith_text"]).strip():
                            bad.append((sg["id"], ln["ref"], lang))
    rep["hadeethenc"] = {"lines_checked": n, "mismatches": bad}


def runs(a: str, b: str, side: str, min_len: int) -> list[str]:
    """Runs of >= min_len chars in `a` (side='a') or `b` (side='b') not matched by the other."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out, pa, pb = [], 0, 0
    for m in sm.get_matching_blocks():
        if side == "a" and m.a - pa >= min_len:
            out.append(a[pa:m.a])
        if side == "b" and m.b - pb >= min_len:
            out.append(b[pb:m.b])
        pa, pb = m.a + m.size, m.b + m.size
    return out


def check_riyad_witness(rep: dict) -> None:
    ws, info = ws_riyad.hadith()
    oi = {}
    for sg in segs("riyad-salihin"):
        for ln in sg["lines"]:
            if ln["ref"].isdigit():
                oi[int(ln["ref"])] = ln["o"]
    oi_all = H.norm_ar(" ".join(ln["o"] for sg in segs("riyad-salihin") for ln in sg["lines"]))
    ws_all = H.norm_ar(" ".join(ws.values()))
    sims, low, lac_oi, lac_ws = {}, [], [], []
    for n in range(1, 1897):
        if n not in ws:
            continue
        a, b = H.norm_ar(oi[n]), H.norm_ar(ws[n])
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        same = sum(m.size for m in sm.get_matching_blocks())
        c_oi, c_ws = same / max(1, len(a)), same / max(1, len(b))
        sims[n] = round(max(c_oi, c_ws), 3)
        if max(c_oi, c_ws) < 0.6 and n not in ws_riyad.UNRELIABLE:
            low.append({"hadith": n, "coverage_openiti": round(c_oi, 3), "coverage_wikisource": round(c_ws, 3)})
        for r in runs(a, b, "b", LACUNA):                  # in Wikisource, not in this OpenITI ḥadīth
            if r.strip() and r.strip() not in oi_all:
                lac_oi.append({"hadith": n, "wikisource_only": r.strip()})
        for r in runs(a, b, "a", LACUNA):                  # in OpenITI, not in this Wikisource ḥadīth
            if r.strip() and r.strip() not in ws_all:
                lac_ws.append({"hadith": n, "openiti_only": r.strip()})
    hist = {}
    for v in sims.values():
        k = "≥0.9" if v >= 0.9 else "0.8–0.9" if v >= 0.8 else "0.6–0.8" if v >= 0.6 else "<0.6"
        hist[k] = hist.get(k, 0) + 1
    rep["riyad_vs_wikisource"] = {
        "wikisource_pages": info["pages"], "wikisource_hadith": len(ws),
        "wikisource_fixes": info["fixes"], "wikisource_duplicates_dropped": info["duplicates_dropped"],
        "wikisource_unreliable": ws_riyad.UNRELIABLE,
        "similarity_histogram": hist, "low_similarity": low,
        "openiti_lacuna_candidates": lac_oi, "wikisource_lacuna_candidates": lac_ws,
    }


def main() -> None:
    rep: dict = {}
    check_quran(rep)
    check_openiti("riyad-salihin", F.OPENITI / "0676Nawawi.RiyadSalihin.Shamela0012014-ara1.mARkdown", rep)
    check_openiti("nawawi40", F.OPENITI / "0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.mARkdown", rep)
    check_he(rep)
    check_riyad_witness(rep)
    (HERE / "verify_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    q = rep["quran"]
    print(f"quran: {q['verses_checked']} verses, all present={q['all_verses_present']}, mismatches={len(q['mismatches'])}")
    for w in ("riyad-salihin", "nawawi40"):
        r = rep[w]
        print(f"{w}: identical to source (markup removed)={r['identical']} "
              f"({r['chars_in_segments']} / {r['chars_in_source']} chars); differences: {r['differences'][:3]}")
    h = rep["hadeethenc"]
    print(f"hadeethenc: {h['lines_checked']} translation lines, mismatches={len(h['mismatches'])}")
    w = rep["riyad_vs_wikisource"]
    print(f"riyad vs wikisource: {w['wikisource_hadith']} ḥadīth compared; similarity {w['similarity_histogram']}; "
          f"low={len(w['low_similarity'])}; openiti lacuna candidates={len(w['openiti_lacuna_candidates'])}; "
          f"wikisource lacuna candidates={len(w['wikisource_lacuna_candidates'])}")


if __name__ == "__main__":
    main()
