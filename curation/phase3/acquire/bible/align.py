"""Verse alignment for the Deuterocanon: WEB (English) lines -> Brenton Greek verses.

The WEB Deuterocanon is a modernisation of Brenton's English Septuagint translation, and
eBible.org's Brenton English and Brenton Greek editions share one verse numbering.  The two
WEB/Brenton numberings differ in places (lettered verses, merged verses, Tobit's longer
chapters, the transposed chapters 30–36 of Sirach).  So the Greek is placed on WEB lines in two
steps:
  1. WEB verse  <->  Brenton English verse(s): monotone dynamic-programming alignment scored by
     word overlap (IDF-weighted), run per chapter (Sirach 30–36 as one block, aligned in
     repeated passes so that transposed blocks are found);
  2. Brenton English verse  ->  Brenton Greek verse with the same reference.
Nothing here changes any text; it only decides which Greek verses go on which WEB line.
"""
from __future__ import annotations

import math
import re
from collections import Counter

STOP = set("""the and that with for his her hers they them their theirs thy thee thou thine your yours you him
he she shall will not are was were which from unto upon have hath has had all but who whom whose what
when this these those then there its our ours out into been being also did doth does done let may
might would should could can any one even yet nor than such very said say saith says come came
because therefore wherefore lest how why where now upon over under before after again more most much
every each own other some itself himself herself themselves ourselves yourselves myself thyself
make made let like according against among through toward towards about above both same well""".split())
WORD = re.compile(r"[a-z]+")


def toks(text: str) -> set[str]:
    out = set()
    for w in WORD.findall(text.lower().replace("’", "'")):
        if len(w) < 3 or w in STOP:
            continue
        if len(w) > 4 and w.endswith("our"):       # British spelling in Brenton: favour, honour, labour
            w = w[:-3] + "or"
        out.add(w[:5])
    return out


class Scorer:
    def __init__(self, texts_a: list[str], texts_b: list[str], labels_a=None, labels_b=None):
        self.la = labels_a or [None] * len(texts_a)
        self.lb = labels_b or [None] * len(texts_b)
        df = Counter()
        self.ta = [toks(t) for t in texts_a]
        self.tb = [toks(t) for t in texts_b]
        for s in self.ta + self.tb:
            df.update(s)
        n = len(self.ta) + len(self.tb)
        self.idf = {w: math.log((n + 1) / (c + 0.5)) for w, c in df.items()}

    def sim(self, A: set, B: set) -> float:
        if not A or not B:
            return 0.0
        inter = sum(self.idf[w] for w in A & B)
        na = sum(self.idf[w] for w in A)
        nb = sum(self.idf[w] for w in B)
        return inter / math.sqrt(na * nb)


BEADS = [(1, 1, 0.0), (1, 2, 0.04), (2, 1, 0.04), (1, 3, 0.08), (3, 1, 0.08), (2, 2, 0.08)]
THRESH = 0.12          # a match must beat this similarity to be worth more than two gaps
GAP = 0.0
SAME_LABEL = 0.08      # small prior for 1-1 pairs that carry the same chapter:verse label


def monotone(sc: Scorer, ia: list[int], ib: list[int]):
    """Align a[ia] with b[ib] monotonically.  Returns (beads, score) with beads as
    (list of a indices, list of b indices, similarity); unmatched items are omitted."""
    n, m = len(ia), len(ib)
    NEG = -1e9
    best = [[NEG] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            cur = best[i][j]
            if cur == NEG:
                continue
            if i < n and cur - GAP > best[i + 1][j]:
                best[i + 1][j] = cur - GAP
                back[i + 1][j] = (i, j, None)
            if j < m and cur - GAP > best[i][j + 1]:
                best[i][j + 1] = cur - GAP
                back[i][j + 1] = (i, j, None)
            for da, db, pen in BEADS:
                ii, jj = i + da, j + db
                if ii > n or jj > m:
                    continue
                A = set().union(*(sc.ta[ia[k]] for k in range(i, ii)))
                B = set().union(*(sc.tb[ib[k]] for k in range(j, jj)))
                s = sc.sim(A, B)
                if da == 1 and db == 1 and sc.la[ia[i]] is not None and sc.la[ia[i]] == sc.lb[ib[j]]:
                    s += SAME_LABEL
                v = cur + s - THRESH - pen
                if v > best[ii][jj]:
                    best[ii][jj] = v
                    back[ii][jj] = (i, j, s)
    beads = []
    i, j = n, m
    while (i, j) != (0, 0):
        pi, pj, s = back[i][j]
        if s is not None:
            beads.append(([ia[k] for k in range(pi, i)], [ib[k] for k in range(pj, j)], s))
        i, j = pi, pj
    beads.reverse()
    return beads


def align_block(texts_a: list[str], texts_b: list[str], passes: int = 1, labels_a=None, labels_b=None):
    """Align two verse lists; with passes > 1, re-align what is left over (finds transposed blocks)."""
    sc = Scorer(texts_a, texts_b, labels_a, labels_b)
    left_a = list(range(len(texts_a)))
    left_b = list(range(len(texts_b)))
    out = []
    for _ in range(passes):
        beads = monotone(sc, left_a, left_b)
        good = [b for b in beads if b[2] >= THRESH]
        if not good:
            break
        out += good
        used_a = {k for b in good for k in b[0]}
        used_b = {k for b in good for k in b[1]}
        left_a = [k for k in left_a if k not in used_a]
        left_b = [k for k in left_b if k not in used_b]
        if not left_a or not left_b:
            break
    out.sort(key=lambda b: b[0][0])
    return out, left_a, left_b
