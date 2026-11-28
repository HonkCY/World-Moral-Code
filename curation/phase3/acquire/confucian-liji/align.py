"""Monotone alignment of a chapter's Chinese segments with Legge's paragraphs.

Dynamic programming over groups (m consecutive segments ↔ n consecutive paragraphs), scored by
  * length: Gale–Church style, English characters ≈ c × Han characters (c estimated per chapter);
  * anchors: names, numbers and frequent terms that occur on both sides (anchors.py);
  * structure: a group may not cross a paragraph break of the 禮記 page or a Legge section/part
    break unless the two structures disagree there; coinciding breaks are rewarded.
The result is a *proposal*; build.py only uses alignments listed in the reviewed table
(alignment_review.py), where every group was checked by reading both texts.
"""
from __future__ import annotations

import math

from anchors import WEIGHTS, en_counts, zh_counts


def _phi(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _sum_feats(feats: list[dict[int, int]], a: int, b: int) -> dict[int, int]:
    out: dict[int, int] = {}
    for f in feats[a:b]:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return out


def align(zh_texts: list[str], zh_lens: list[int], en_texts: list[str],
          zh_breaks: set[int], en_breaks: set[int], max_m: int = 5, max_n: int = 24,
          lam: float = 0.6, k: float = 2.0, band: float = 0.35,
          forced: dict[int, int] | None = None, nostart: set[int] | None = None):
    """Return a list of groups ((i0, i1), (j0, j1)) covering both sequences in order.

    zh_breaks: segment indices i (>0) preceded by a paragraph break of the 禮記 page.
    en_breaks: paragraph indices j (>0) preceded by a Legge section/part break.
    forced: {segment index i: paragraph index j} — a group must start at (i, j).
    nostart: segment indices that may not start a group (they join the previous group)."""
    M, N = len(zh_texts), len(en_texts)
    en_lens = [len(t) for t in en_texts]
    c = sum(en_lens) / max(1, sum(zh_lens))
    var = (k * c) ** 2
    zf = [zh_counts(t) for t in zh_texts]
    ef = [en_counts(t) for t in en_texts]
    pz = [0]
    for x in zh_lens:
        pz.append(pz[-1] + x)
    pe = [0]
    for x in en_lens:
        pe.append(pe[-1] + x)
    forced = forced or {}
    forced_j = {j: i for i, j in forced.items()}
    nostart = nostart or set()
    INF = float("inf")
    D = [[INF] * (N + 1) for _ in range(M + 1)]
    B: list[list[tuple[int, int] | None]] = [[None] * (N + 1) for _ in range(M + 1)]
    D[0][0] = 0.0
    same_struct = len(zh_breaks) == len(en_breaks)

    def cost(i0, i1, j0, j1):
        m, n = i1 - i0, j1 - j0
        if m == 0 or n == 0:
            return 7.0 * (m + n)
        l1, l2 = pz[i1] - pz[i0], pe[j1] - pe[j0]
        d = (l2 - c * l1) / math.sqrt(var * max(l1, 1))
        lc = -math.log(max(2.0 * (1.0 - _phi(abs(d))), 1e-12))
        za, eb = _sum_feats(zf, i0, i1), _sum_feats(ef, j0, j1)
        lex = 0.0
        for key in set(za) | set(eb):
            a, b = za.get(key, 0), eb.get(key, 0)
            lex += WEIGHTS[key] * (min(a, b) - 0.25 * abs(a - b))
        prior = 3.0 * (m - 1) + 0.35 * (n - 1)
        struct = 0.0
        if any(i in zh_breaks for i in range(i0 + 1, i1)):
            struct += 2.0
        if any(j in en_breaks for j in range(j0 + 1, j1)):
            struct += 2.0
        if (i0 in zh_breaks) and (j0 in en_breaks):
            struct -= 1.0
        return lc + prior + struct - lam * lex

    for i in range(M + 1):
        for j in range(N + 1):
            if i == 0 and j == 0:
                continue
            if M and N and abs(i / M - j / N) > band:
                continue
            best, arg = INF, None
            for m in range(0, min(max_m, i) + 1):
                for n in range(0, min(max_n, j) + 1):
                    if m == 0 and n == 0:
                        continue
                    if (m == 0 and n > 1) or (n == 0 and m > 1):
                        continue
                    i0, j0 = i - m, j - n
                    prev = D[i0][j0]
                    if prev == INF:
                        continue
                    # forced anchors: a group must start exactly at (i, j) for forced pairs
                    if m and i0 in nostart:
                        continue
                    if (i0 in forced and forced[i0] != j0) or (j0 in forced_j and forced_j[j0] != i0):
                        continue
                    if any(i0 < fi < i for fi in forced) or any(j0 < fj < j for fj in forced_j):
                        continue
                    val = prev + cost(i0, i, j0, j)
                    if val < best:
                        best, arg = val, (m, n)
            D[i][j], B[i][j] = best, arg
    if D[M][N] == INF:
        if band < 1.0:      # the forced pairs may lie far off the diagonal: search everything
            return align(zh_texts, zh_lens, en_texts, zh_breaks, en_breaks, max_m, max_n, lam, k,
                         1.01, forced, nostart)
        raise RuntimeError("no alignment found (inconsistent corrections?)")
    groups = []
    i, j = M, N
    while i or j:
        m, n = B[i][j]
        groups.append(((i - m, i), (j - n, j)))
        i, j = i - m, j - n
    groups.reverse()
    return groups, c
