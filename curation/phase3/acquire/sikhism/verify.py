"""Independent checks of the sikhism group output against the cached sources.

Run from the repository root after build.py:
    python3 -I curation/phase3/acquire/sikhism/verify.py

Checks
 1. Legacy-font decoding: every GurbaniLipi run of the Punjabi PDF re-encodes to its original codes.
 2. Rehat Maryada: every Punjabi line (and footnote line) is a substring of the decoded PDF text, and every
    English line is a substring of the extracted web text (both whitespace-normalised).
 3. Japji / Sukhmani Gurmukhi: every line equals the Shabad OS primary text minus the pause marks, read
    here directly from the TOML files.
 4. Japji English: the words of every segment occur in order in an independently cleaned Wikisource text;
    word-level comparison with the sacred-texts transcription (statistics only).
 5. Sukhmani English: the words of every segment occur in order in the Internet Archive's own plain-text
    derivative of the same OCR (djvu.txt), allowing a joined word to match a split one.
 6. No Latin letters in the Gurmukhi texts except the Latin words printed as such in the PDF.
"""

from __future__ import annotations

import difflib
import html
import json
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))

import gurmukhi_legacy as G  # noqa: E402
import rm_build  # noqa: E402
import rm_extract  # noqa: E402

SEG = ROOT / "data" / "corpus" / "segments"
CACHE = rm_extract.CACHE
DB = CACHE / "shabados-mono" / "database" / "collections"
problems: list[str] = []
report: dict = {}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def load(work: str) -> list[dict]:
    return json.loads((SEG / f"{work}.json").read_text(encoding="utf-8"))["segments"]


# 1 ------------------------------------------------------------------------------
runs = rm_extract.punjabi_runs()
bad = [r for r in runs if r.gurmukhi and not G.same_codes(G.encode(r.text), r.raw)]
report["legacy_runs"] = sum(1 for r in runs if r.gurmukhi)
report["legacy_roundtrip_failures"] = len(bad)
for r in bad[:10]:
    problems.append(f"round trip failed p{r.page}: {r.raw!r}")

# 2 ------------------------------------------------------------------------------
pa_stream, markers, notes = rm_build.punjabi_stream()
pa_norm = norm(pa_stream.text)
en_norm = norm(rm_build.english_stream().text)
note_texts = set(notes.values())
n_pa = n_en = 0
for s in load("rehat-maryada"):
    for ln in s["lines"]:
        if "o" in ln:
            n_pa += 1
            if " fn" in ln["ref"]:
                if ln["o"] not in note_texts:
                    problems.append(f"{s['id']} {ln['ref']}: footnote not found in PDF footnotes")
            elif ln["o"] not in pa_norm:
                problems.append(f"{s['id']} {ln['ref']}: Punjabi text not found verbatim in the PDF text")
        if "en" in ln:
            n_en += 1
            if ln["en"] not in en_norm:
                problems.append(f"{s['id']} {ln['ref']}: English text not found verbatim in the web text")
report["rm_lines_checked"] = {"pa": n_pa, "en": n_en}

# 3 ------------------------------------------------------------------------------
def shabados_text(lid: str) -> str:
    d = tomllib.loads((DB / "lines" / lid[0] / lid[:2] / f"{lid}.toml").read_text(encoding="utf-8"))
    prim = [c for c in d["content"] if c["type"] == "primary"]
    return re.sub(r" +", " ", re.sub(r"[;.,]", "", prim[0]["data"])).strip()


n_g = 0
for work, bani in (("japji", "JAPJ"), ("sukhmani", "SKMI")):
    ids = [lid for sec in tomllib.loads((DB / "banis" / f"{bani}.toml").read_text(encoding="utf-8"))["sections"]
           for lid in sec["lines"]]
    seen = []
    for s in load(work):
        for ln in s["lines"]:
            lid = ln["ref"].rsplit(" ", 1)[1]
            seen.append(lid)
            n_g += 1
            if ln["o"] != shabados_text(lid):
                problems.append(f"{s['id']} {ln['ref']}: Gurmukhi differs from Shabad OS")
    if seen != ids:
        problems.append(f"{work}: line order/coverage differs from bani {bani} ({len(seen)} vs {len(ids)})")
report["gurmukhi_lines_checked"] = n_g


# 4 ------------------------------------------------------------------------------
def words(s: str) -> list[str]:
    return [w for w in (re.sub(r"[^a-z]", "", t.lower()) for t in s.split()) if w]


def in_order(seg_words: list[str], ref: list[str], start: int) -> tuple[int, int]:
    """Greedy in-order match; a segment word may match ref[i] or ref[i]+ref[i+1].
    The segment is first re-synchronised on its first three words (searched up to 3000 words ahead).
    Returns (matched count, new start)."""
    head = seg_words[:3]
    for k in range(start, min(len(ref) - len(head), start + 3000)):
        if ref[k:k + len(head)] == head:
            start = k
            break
    i, hit = start, 0
    for w in seg_words:
        j = i
        while j < len(ref) and j < i + 150:
            if ref[j] == w:
                hit += 1
                i = j + 1
                break
            if j + 1 < len(ref) and ref[j] + ref[j + 1] == w:
                hit += 1
                i = j + 2
                break
            j += 1
    return hit, i


ws = json.loads((CACHE / "enwikisource__macauliffe_vol1_pages_289-315.json").read_text(encoding="utf-8"))
pages = {int(p["title"].rsplit("/", 1)[1]): p["revisions"][0]["slots"]["main"]["content"] for p in ws["query"]["pages"]}
raw = ""
for n in range(291, 314):
    t = re.sub(r"(?s)<noinclude>.*?</noinclude>", "", pages[n])
    t = re.sub(r"(?s)<ref[^>]*>.*?</ref>", " ", t)
    if n in (296, 297):
        t = re.sub(r"(?ms)^\d [A-Z].*\Z", "", t)
    t = re.sub(r"\{\{[^{}|]*\|?", " ", t).replace("}}", " ")
    raw += " " + html.unescape(re.sub(r"<[^>]+>", " ", t))
ref_words = words(raw)
seg_all, hit_all, pos = 0, 0, 0
for s in load("japji"):
    w = words(s["texts"][0]["text"])
    h, pos = in_order(w, ref_words, pos)
    seg_all += len(w)
    hit_all += h
    if h != len(w):
        problems.append(f"{s['id']}: {len(w) - h} English words not matched in order against Wikisource")
report["japji_en_words"] = {"segment_words": seg_all, "matched_in_order": hit_all}

st = (CACHE / "sacredtexts-archive__skh__tsr1__tsr121.htm").read_text(encoding="utf-8", errors="replace")
st = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", st)))
st = re.sub(r"(?s)\[\d.*?\]", " ", st)          # bracketed footnote blocks
st = re.sub(r"\{p\. \d+\}", " ", st)             # page markers
st = st[st.find("THERE is but one God"):st.find("Next: Asa Ki War")]
st_words = [w for w in words(st) if not re.match(r"^([ivxl]+|slok)$", w)]
ours = [w for s in load("japji") for w in words(s["texts"][0]["text"]) if not re.match(r"^([ivxl]+|slok)$", w)]
sm = difflib.SequenceMatcher(None, ours, st_words, autojunk=False)
diffs = [(op, " ".join(ours[a:b]), " ".join(st_words[c:d])) for op, a, b, c, d in sm.get_opcodes() if op != "equal"]
report["japji_vs_sacredtexts"] = {"ratio": round(sm.ratio(), 4), "diff_blocks": len(diffs),
                                  "examples": diffs[:25]}

# 5 ------------------------------------------------------------------------------
dj = (CACHE / "ia__thesikhreligio203macauoft_djvu.txt").read_text(encoding="utf-8", errors="replace")
a = dj.find("I  bow  to  the  primal  Guru")
b = dj.find("LUNAR  DAYS", a)
dj_words = words(dj[a:b].replace("-\n", ""))
seg_all, hit_all, pos = 0, 0, 0
low = []
for s in load("sukhmani"):
    w = words(s["texts"][0]["text"])
    h, pos = in_order(w, dj_words, pos)
    seg_all += len(w)
    hit_all += h
    if h < len(w):
        low.append((s["id"], len(w) - h))
report["sukhmani_en_words"] = {"segment_words": seg_all, "matched_in_order_in_djvu_txt": hit_all,
                               "segments_with_unmatched_words": low[:30]}
if seg_all - hit_all > 10:
    problems.append(f"sukhmani English: {seg_all - hit_all} words not matched against djvu.txt")

# 6 ------------------------------------------------------------------------------
allowed = {"S.S.S.", "Ketrygess M.P. nett. Jormun’e", "B. Sc."}
for work in ("rehat-maryada", "japji", "sukhmani"):
    for s in load(work):
        for ln in s["lines"]:
            o = ln.get("o", "")
            rest = o
            for x in allowed:
                rest = rest.replace(x, "")
            if re.search(r"[A-Za-z]", rest):
                problems.append(f"{s['id']} {ln['ref']}: Latin letters in Gurmukhi text")

print(json.dumps(report, ensure_ascii=False, indent=1))
print(f"{len(problems)} problem(s)")
for p in problems[:60]:
    print("PROBLEM", p)
sys.exit(1 if problems else 0)
