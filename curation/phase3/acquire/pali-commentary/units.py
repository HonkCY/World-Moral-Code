"""Cut CSCD commentary books into units (one per commented sutta / rule / story) and
units into parts of at most ~5,000 characters, cut at line (paragraph / stanza / heading)
boundaries."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field

from cscd import Line

LIMIT = 5000

SUTTA_HEAD = re.compile(r"^\d+(\s*[-–]\s*\d+)*(\s*…\s*[Pp]e\s*…\s*\d+)?\.\s")


@dataclass
class Unit:
    kind: str                      # intro | sutta | nigamana | other
    heading: str | None
    context: list
    lines: list = field(default_factory=list)
    vol: str | None = None         # CSCD volume key (book div id) for paragraph lookups
    head_by_sutta: bool = False    # started by an explicit sutta-level heading
    key: str | None = None         # group id suffix (set later)
    on: list = field(default_factory=list)   # SC uids (or rule ids) commented on

    def numbered(self):
        return [ln for ln in self.lines if ln.n]

    def size(self) -> int:
        return sum(len(ln.text) + 1 for ln in self.lines)


def assign_refs(lines: list[Line]) -> list[str]:
    """ref = CSCD paragraph number for a numbered line; following lines get '<n>.<k>';
    lines before the unit's first numbered line get '0.<k>'.  A paragraph number that
    repeats inside the unit is treated as a continuation (so refs stay unique)."""
    refs = []
    cur = "0"
    k = 0
    used = set()
    for ln in lines:
        if ln.n and ln.n not in used:
            cur, k = ln.n, 0
            used.add(ln.n)
            refs.append(ln.n)
        else:
            k += 1
            refs.append(f"{cur}.{k}")
    assert len(set(refs)) == len(refs), refs
    return refs


def split_parts(lines: list[Line], limit: int = LIMIT) -> list[list[int]]:
    """Return lists of line indices.  Minimise (number of parts, imbalance, cuts that are not
    before a heading line); a part may exceed `limit` only if it is a single line."""
    sizes = [len(ln.text) + 1 for ln in lines]
    total = sum(sizes)
    n = len(lines)
    if total <= limit or n == 1:
        return [list(range(n))]
    kmin = math.ceil(total / limit)
    target = total / kmin
    pref = [0]
    for s in sizes:
        pref.append(pref[-1] + s)
    INF = float("inf")
    best = [INF] * (n + 1)
    back = [0] * (n + 1)
    best[0] = 0.0
    for i in range(1, n + 1):            # part = lines[j:i]
        j = i - 1
        while j >= 0:
            size = pref[i] - pref[j]
            if size > limit and i - j > 1:
                break
            if best[j] < INF:
                cost = 100.0 + 60.0 * ((size - target) / target) ** 2
                if j > 0 and lines[j].kind != "heading":
                    cost += 8.0
                if j > 0 and lines[j - 1].kind == "heading":   # never end a part with a heading
                    cost += 200.0
                c = best[j] + cost
                if c < best[i]:
                    best[i] = c
                    back[i] = j
            j -= 1
    cuts = []
    i = n
    while i > 0:
        j = back[i]
        cuts.append(list(range(j, i)))
        i = j
    return cuts[::-1]


def conventional(uid: str) -> str:
    """SC uid → conventional reference ('mn41' → 'MN 41', 'an2.1-10' → 'AN 2.1–10')."""
    m = re.match(r"([a-z]+)(.*)$", uid)
    nik, rest = m.group(1), m.group(2).replace("-", "–")
    names = {"dn": "DN", "mn": "MN", "sn": "SN", "an": "AN", "kp": "Kp", "snp": "Snp", "dhp": "Dhp"}
    return f"{names.get(nik, nik)} {rest}"


ZH_NIKAYA = {"dn": "長部", "mn": "中部", "sn": "相應部", "an": "增支部", "kp": "小誦", "snp": "經集", "dhp": "法句"}


def conventional_zh(uid: str) -> str:
    m = re.match(r"([a-z]+)(.*)$", uid)
    return f"{ZH_NIKAYA.get(m.group(1), m.group(1))} {m.group(2).replace('-', '–')}"
