"""Map CSCD paragraph numbers to SuttaCentral sutta uids.

SuttaCentral's Mahāsaṅgīti reference tables (bilara-data reference/pli/ms/…) record, for each
segment where a paragraph starts, the Mahāsaṅgīti paragraph number `msdivN`.  The Mahāsaṅgīti
edition was made from the Chaṭṭha Saṅgāyana text and keeps its paragraph numbering, which
restarts in exactly the same places as the CSCD book files (checked in build.py: every
volume's msdiv sequence starts at 1 where a CSCD file starts).  A CSCD commentary paragraph
`n="439"` comments on mūla paragraph 439, so (volume, 439) → the SC uid whose paragraphs
contain 439.
"""

from __future__ import annotations

import bisect
import json
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path


def uid_key(uid: str) -> list:
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", uid)]


def volume_of(uid: str) -> str:
    m = re.match(r"(dn|mn|sn|an)(\d+)", uid)
    nik, num = m.group(1), int(m.group(2))
    if nik == "dn":
        return "dn1" if num <= 13 else "dn2" if num <= 23 else "dn3"
    if nik == "mn":
        return "mn1" if num <= 50 else "mn2" if num <= 100 else "mn3"
    if nik == "sn":
        for vol, last in (("sn1", 11), ("sn2", 21), ("sn3", 34), ("sn4", 44), ("sn5", 56)):
            if num <= last:
                return vol
    return f"an{num}"


class MsdivMap:
    def __init__(self, bilara: Path):
        self.starts: dict[str, list[tuple[int, str]]] = {}
        self.all_ms: dict[str, list[int]] = {}
        self.titles: dict[str, str] = {}
        ref = bilara / "reference" / "pli" / "ms" / "sutta"
        for nik in ("dn", "mn", "sn", "an"):
            for f in sorted((ref / nik).rglob("*_reference.json")):
                uid = f.name.split("_")[0]
                d = json.loads(f.read_text(encoding="utf-8"))
                ms = [int(m.group(1)) for v in d.values() for m in re.finditer(r"msdiv(\d+)", v)]
                self.all_ms[uid] = ms
                if ms:
                    self.starts.setdefault(volume_of(uid), []).append((min(ms), uid))
        for vol in self.starts:
            self.starts[vol].sort(key=lambda x: (x[0], uid_key(x[1])))
        root = bilara / "root" / "pli" / "ms" / "sutta"
        for nik in ("dn", "mn", "sn", "an"):
            for f in sorted((root / nik).rglob("*_root-pli-ms.json")):
                uid = f.name.split("_")[0]
                d = json.loads(f.read_text(encoding="utf-8"))
                heads = [v.strip() for k, v in d.items() if re.search(r":0\.\d+$", k) and v.strip()]
                self.titles[uid] = heads[-1] if heads else ""

    def uid_for(self, vol: str, para: int) -> str | None:
        lst = self.starts.get(vol)
        if not lst:
            return None
        i = bisect.bisect_right([s for s, _ in lst], para) - 1
        if i < 0:
            return lst[0][1]     # paragraph 0 / before the first sutta: the first sutta
        return lst[i][1]

    def uids_for(self, vol: str, n: str) -> list[str]:
        """All uids touched by a CSCD paragraph number or range ('607-661', '1166-71')."""
        nums = [int(x) for x in re.findall(r"\d+", n)]
        if not nums:
            return []
        a = nums[0]
        b = nums[-1] if len(nums) > 1 else a
        if b < a:                                 # '1166-71' → 1166–1171
            b = int(str(a)[: len(str(a)) - len(str(b))] + str(b))
        out = [self.uid_for(vol, a)]
        for s, uid in self.starts.get(vol, []):
            if a < s <= b and uid not in out:
                out.append(uid)
        return [u for u in out if u]


def fold(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"[^a-z]", "", s)
    for suf in ("vannana", "suttam", "sutta", "suttadi", "adi", "vaggo", "vagga"):
        s = s.replace(suf, "")
    return s


def title_similarity(a: str, b: str) -> float:
    fa, fb = fold(a), fold(b)
    if not fa or not fb:
        return 0.0
    if fa in fb or fb in fa:
        return 1.0
    return SequenceMatcher(None, fa, fb).ratio()
