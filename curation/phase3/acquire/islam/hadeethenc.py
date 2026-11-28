"""HadeethEnc.com bulk CSV exports: loading and (deterministic) matching against Arabic ḥadīth texts.

HadeethEnc publishes, per language, one CSV whose first cell is a version block
("# Language: English … (v1.25.0)") followed by a header row and one row per ḥadīth:
id, title_ar, title, hadith_text_ar, hadith_text, explanation_ar, explanation, benefits_ar,
benefits, grade_ar, takhrij_ar, grade, takhrij, lang, link.

Only `hadith_text` (the translation of the ḥadīth itself) is used; it translates the CSV's own
`hadith_text_ar`, which is HadeethEnc's Arabic version of the ḥadīth (not necessarily al-Nawawī's
wording).  A translation is therefore attached to an al-Nawawī ḥadīth only when HadeethEnc's
Arabic is (almost) entirely contained in al-Nawawī's text; the coverage figures are kept with
every attached line.
"""

from __future__ import annotations

import csv
import difflib
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

csv.field_size_limit(10 ** 9)

MIN_BLOCK = 6     # matching runs shorter than this (e.g. a lone "الله") are ignored when measuring gaps
_DIAC = re.compile(r"[ؐ-ًؚ-ٰٟۖ-ۭـ]")


def norm_ar(s: str) -> str:
    """Comparison form of Arabic text (never stored): no vowel signs or tatweel, unified
    alif/yāʾ/tāʾ marbūṭa/hamza seats, ﷺ spelled out, punctuation and digits removed."""
    s = unicodedata.normalize("NFC", s)
    s = s.replace("ﷺ", " صلى الله عليه وسلم ")
    s = _DIAC.sub("", s)
    s = re.sub("[إأآٱا]", "ا", s)
    s = s.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    s = re.sub(r"[^ء-ي\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _grams(s: str, n: int = 4) -> set[str]:
    s = s.replace(" ", "")
    return {s[i:i + n] for i in range(len(s) - n + 1)}


def load(path: Path) -> tuple[str, dict[str, dict]]:
    """(version block, {id: row}) for one HadeethEnc CSV export."""
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))
    block = rows[0][0]
    if "Translated Prophetic Hadiths" not in block:
        raise ValueError(f"{path}: unexpected version block {block[:80]!r}")
    hdr = rows[1]
    out = {}
    for r in rows[2:]:
        if not r:
            continue
        if len(r) != len(hdr):
            raise ValueError(f"{path}: row with {len(r)} fields")
        d = dict(zip(hdr, r))
        out[d["id"]] = d
    return block, out


def version_of(block: str) -> str:
    m = re.search(r"\((v[\d.]+)\)", block)
    return m.group(1) if m else "?"


class Matcher:
    """Find the HadeethEnc entry whose Arabic text is best contained in a given Arabic text."""

    def __init__(self, rows: dict[str, dict], max_df: int = 300, k: int = 6):
        self.ids = sorted(rows, key=int)
        self.norm = {i: norm_ar(rows[i]["hadith_text_ar"]) for i in self.ids}
        self.inv: dict[str, list[str]] = defaultdict(list)
        for i in self.ids:
            for g in sorted(_grams(self.norm[i])):
                self.inv[g].append(i)
        self.max_df = max_df
        self.k = k

    def candidates(self, text_norm: str) -> list[str]:
        cnt: dict[str, int] = defaultdict(int)
        for g in sorted(_grams(text_norm)):
            post = self.inv.get(g)
            if post and len(post) <= self.max_df:
                for i in post:
                    cnt[i] += 1
        return [i for i, _ in sorted(cnt.items(), key=lambda x: (-x[1], int(x[0])))[: self.k]]

    def score(self, text_norm: str, hid: str) -> tuple[float, float, list[str]]:
        """(share of HadeethEnc's Arabic found in the text, share of the text found in it,
        the runs of HadeethEnc's Arabic not found in the text)."""
        he = self.norm[hid]
        sm = difflib.SequenceMatcher(None, text_norm, he, autojunk=False)
        same, gaps, pos = 0, [], 0
        for b in sm.get_matching_blocks():
            same += b.size
            if b.size < MIN_BLOCK and b.b + b.size < len(he):
                continue          # a chance match of a short word does not close a gap
            if b.b > pos:
                gaps.append(he[pos:b.b])
            pos = b.b + b.size
        return same / max(1, len(he)), same / max(1, len(text_norm)), gaps

    def pick(self, text: str, min_he: float, min_txt: float, max_gap: int,
             witness: str | None = None) -> tuple[str, float, float] | None:
        """The candidate entry whose Arabic is >= min_he contained in `text`, covers >= min_txt of
        it, and has no unmatched run longer than max_gap characters (comparison form) unless that
        run is attested in `witness` (a second digital witness of the same ḥadīth); among those,
        the one with the highest sum of the two coverages (ties: higher containment, lower id)."""
        tn = norm_ar(text)
        wn = norm_ar(witness) if witness else None
        ok = []
        for hid in self.candidates(tn):
            c_he, c_txt, gaps = self.score(tn, hid)
            if c_he < min_he or c_txt < min_txt:
                continue
            long_gaps = [g.strip() for g in gaps if len(g.strip()) > max_gap]
            if any(not (wn and _attested(g, wn)) for g in long_gaps):
                continue
            ok.append((hid, round(c_he, 3), round(c_txt, 3)))
        if not ok:
            return None
        ok.sort(key=lambda x: (-(x[1] + x[2]), -x[1], int(x[0])))
        return ok[0]


def _attested(run: str, witness_norm: str) -> bool:
    """True if `run` (comparison form) occurs, allowing small spelling differences, in the witness."""
    if run in witness_norm:
        return True
    sm = difflib.SequenceMatcher(None, run, witness_norm, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) >= 0.9 * len(run)


def norm_with_map(raw: str) -> tuple[str, list[int]]:
    """norm_ar(raw) together with, for every character of the result, its index in `raw`
    (used to quote a passage of a witness found by comparison in its original spelling)."""
    chars: list[str] = []
    idx: list[int] = []
    for i, ch in enumerate(raw):
        if ch == "ﷺ":
            rep = " صلي الله عليه وسلم "       # = norm_ar of the spelled-out formula
        elif _DIAC.match(ch):
            continue
        elif ch in "إأآٱا":
            rep = "ا"
        elif ch in "ىةؤئ":
            rep = {"ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"}[ch]
        elif not ("ء" <= ch <= "ي" or ch.isspace()):
            rep = " "
        else:
            rep = ch
        for c in rep:
            c = " " if c.isspace() else c
            if c == " " and (not chars or chars[-1] == " "):
                continue
            chars.append(c)
            idx.append(i)
    while chars and chars[-1] == " ":
        chars.pop()
        idx.pop()
    return "".join(chars), idx


def quote_witness(run: str, witness_raw: str) -> str | None:
    """The passage of `witness_raw` whose comparison form is `run`, widened to whole words."""
    norm, idx = norm_with_map(witness_raw)
    k = norm.find(run)
    if k < 0:
        return None
    a, b = idx[k], idx[k + len(run) - 1] + 1
    while a > 0 and not witness_raw[a - 1].isspace():
        a -= 1
    while b < len(witness_raw) and not witness_raw[b].isspace():
        b += 1
    return witness_raw[a:b].strip()
