"""Deterministic topical grouping of verse sequences (used for the Manusmṛti).

A chapter is first cut at *hard* breaks (announcement / closing formulas found in the Sanskrit
or in the translation).  Every resulting run that is longer than `max_size` verses is then split
recursively at the point of lowest lexical cohesion (TextTiling-style: cosine similarity of the
content words of the translation in a window of `win` verses on each side), restricted to the
middle half of the run so that parts stay balanced.  Manual overrides (extra cuts, removed cuts)
are applied before the size-based splitting.
"""

from __future__ import annotations

import math
import re
from collections import Counter

STOP = set("""a an the and or but nor of to in on at by for with from as is are was were be been being
this that these those he him his she her it its they them their who whom whose which what when where
why how all any each every some such no not only own same so than too very can will just shall should
may might must let one ones also even then there here into upon about after before again further once
both few more most other into over under out up down off own if because until while do does did done
having have has had i me my we us our you your ye thy thou thee (|) ' s""".split())

_WORD = re.compile(r"[A-Za-z]+")


def bag(text: str) -> Counter:
    words = [w.lower() for w in _WORD.findall(text)]
    return Counter(w for w in words if len(w) > 2 and w not in STOP)


def cosine(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb)


def cohesion(texts: list[str], win: int = 2) -> list[float]:
    """cohesion[i] = similarity across the gap between unit i-1 and unit i (cohesion[0] = 1)."""
    bags = [bag(t) for t in texts]
    out = [1.0]
    for i in range(1, len(texts)):
        left = sum((bags[j] for j in range(max(0, i - win), i)), Counter())
        right = sum((bags[j] for j in range(i, min(len(texts), i + win))), Counter())
        out.append(cosine(left, right))
    return out


def split_run(lo: int, hi: int, coh: list[float], max_size: int) -> list[tuple[int, int]]:
    """Split units [lo, hi) into parts of <= max_size at cohesion minima."""
    n = hi - lo
    if n <= max_size:
        return [(lo, hi)]
    margin = max(3, n // 4)
    cands = [p for p in range(lo + margin, hi - margin + 1)]
    if not cands:
        cands = list(range(lo + 1, hi))
    best = min(cands, key=lambda p: (coh[p], abs((p - lo) - n / 2), p))
    return split_run(lo, best, coh, max_size) + split_run(best, hi, coh, max_size)


def group(texts: list[str], hard: set[int], max_size: int = 15, win: int = 2) -> list[tuple[int, int]]:
    """Return [(start, end)] index ranges.  `hard` holds indices i with a break before unit i."""
    coh = cohesion(texts, win)
    cuts = sorted({0, len(texts)} | {i for i in hard if 0 < i < len(texts)})
    out: list[tuple[int, int]] = []
    for a, b in zip(cuts, cuts[1:]):
        out += split_run(a, b, coh, max_size)
    return out
