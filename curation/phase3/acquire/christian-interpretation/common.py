"""Shared helpers for the christian-interpretation build (deterministic, cache-only)."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "christian-interpretation"
GROUP = "christian-interpretation"
SCRIPT = "curation/phase3/acquire/christian-interpretation/build.py"
ACQUIRED_BY = "agent:claude-opus-5-5"
ACQUIRED_AT = "2026-11-19"
RETRIEVED_AT = "2026-11-19"
TRADITION = "christianity"
SYSTEM = "christianity"


def cpath(name: str) -> Path:
    p = CACHE / name
    if not p.exists():
        raise FileNotFoundError(f"missing cached download {p}; run fetch_all.py first")
    return p


def read_bytes(name: str) -> bytes:
    return cpath(name).read_bytes()


def read_text(name: str, enc: str = "utf-8") -> str:
    return cpath(name).read_bytes().decode(enc)


def sha256_file(name: str) -> str:
    return hashlib.sha256(read_bytes(name)).hexdigest()


def sha256_concat(names: list[str]) -> str:
    h = hashlib.sha256()
    for n in names:
        h.update(read_bytes(n))
    return h.hexdigest()


_WS = re.compile(r"\s+")


def ws(text: str) -> str:
    """NFC + collapse whitespace (allowed cleaning)."""
    return _WS.sub(" ", unicodedata.normalize("NFC", text)).strip()


def tidy_punct_space(text: str) -> str:
    """Remove whitespace that only separated a word from following punctuation after
    markers/notes were stripped (whitespace normalisation)."""
    text = re.sub(r"\s+([,.;:!?\)\]])", r"\1", text)
    text = re.sub(r"([\(\[])\s+", r"\1", text)
    return text


def roman_to_int(s: str) -> int:
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    s = s.upper()
    total = 0
    for i, ch in enumerate(s):
        v = vals[ch]
        if i + 1 < len(s) and vals[s[i + 1]] > v:
            total -= v
        else:
            total += v
    return total


def int_to_roman(n: int) -> str:
    out = []
    for v, r in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                 (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out.append(r)
            n -= v
    return "".join(out)


def split_paragraphs(paras: list[str], limit: int = 5000) -> list[list[str]]:
    """Group consecutive paragraphs into chunks of at most `limit` characters
    (a single over-long paragraph becomes its own chunk)."""
    chunks: list[list[str]] = []
    cur: list[str] = []
    size = 0
    for p in paras:
        add = len(p) + (1 if cur else 0)
        if cur and size + add > limit:
            chunks.append(cur)
            cur, size = [], 0
            add = len(p)
        cur.append(p)
        size += add
    if cur:
        chunks.append(cur)
    return chunks


def balanced_chunks(paras: list[str], limit: int = 5000) -> list[list[str]]:
    """Like split_paragraphs but balances chunk sizes: choose the smallest number of
    chunks k such that a greedy split with target total/k fits under `limit`."""
    total = sum(len(p) for p in paras) + max(0, len(paras) - 1)
    if total <= limit:
        return [list(paras)]
    k = max(2, -(-total // limit))
    while True:
        target = -(-total // k)
        chunks: list[list[str]] = []
        cur: list[str] = []
        size = 0
        for p in paras:
            add = len(p) + (1 if cur else 0)
            if cur and size + add > target and len(chunks) < k - 1:
                chunks.append(cur)
                cur, size = [], 0
                add = len(p)
            cur.append(p)
            size += add
        if cur:
            chunks.append(cur)
        if all(sum(len(x) for x in c) + len(c) - 1 <= limit or len(c) == 1 for c in chunks):
            return chunks
        k += 1
        if k > len(paras):
            return [[p] for p in paras]
