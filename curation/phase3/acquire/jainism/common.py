"""Shared constants and helpers for the jainism acquisition scripts."""

from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "jainism"
sys.path.insert(0, str(ROOT))

RETRIEVED = "2026-11-19"
ACQUIRED = {"acquired_by": "agent:claude-opus-5-5", "acquired_at": "2026-11-19",
            "script": "curation/phase3/acquire/jainism/build.py"}
TRADITION = "jainism"
SYSTEM = "jainism"
TARGET = 5000        # characters of (translated) text per segment, see the acquisition guide


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def partition(sizes: list[int], target: int = TARGET, slack: float = 1.12) -> list[tuple[int, int]]:
    """Cut a sequence of item sizes into contiguous groups [(start, end)) of roughly equal size.

    One group if the total is at most target*slack; otherwise k = ceil(total/target) groups,
    chosen to minimise the largest group (linear partition, exact DP)."""
    n = len(sizes)
    total = sum(sizes)
    if n == 0:
        return []
    if total <= target * slack or n == 1:
        return [(0, n)]
    k = min(n, math.ceil(total / target))
    pre = [0]
    for s in sizes:
        pre.append(pre[-1] + s)
    INF = float("inf")
    # best[j][i]: minimal max-group-size splitting the first i items into j groups
    best = [[INF] * (n + 1) for _ in range(k + 1)]
    cut = [[0] * (n + 1) for _ in range(k + 1)]
    best[0][0] = 0
    for j in range(1, k + 1):
        for i in range(j, n + 1):
            for m in range(j - 1, i):
                v = max(best[j - 1][m], pre[i] - pre[m])
                if v < best[j][i]:
                    best[j][i] = v
                    cut[j][i] = m
    out = []
    i = n
    for j in range(k, 0, -1):
        m = cut[j][i]
        out.append((m, i))
        i = m
    return list(reversed(out))
