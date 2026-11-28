"""Shared constants and helpers for the stoic-roman build (World Moral Code, phase 3)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "stoic-roman"
LOG = CACHE / "fetch-log.json"

TRADITION = "greco-roman-philosophy"
SYSTEM = "stoicism"
ACQUIRED_BY = "agent:claude-opus-5-5"
ACQUIRED_AT = "2026-11-19"
SCRIPT = "curation/phase3/acquire/stoic-roman/build.py"

GREEK_SHA = "dacb04909e43dc47738828d33cc3d2b0635bc54c"
LATIN_SHA = "8cef51623130f2412da410858e32c322eb796c0a"
GREEK_TREE = f"https://github.com/PerseusDL/canonical-greekLit/tree/{GREEK_SHA}/data/"
LATIN_TREE = f"https://github.com/PerseusDL/canonical-latinLit/tree/{LATIN_SHA}/data/"

PERSEUS_LICENCE = "CC BY-SA 4.0 (Perseus Digital Library digital edition); underlying printed text public domain"
PERSEUS_LICENCE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
WIKISOURCE_LICENCE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"

ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV",
         "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]
ZH_NUM = ["〇", "一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二", "十三", "十四",
          "十五", "十六", "十七", "十八", "十九", "二十"]


def roman(n: int) -> str:
    vals = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"),
            (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def log() -> dict:
    return json.loads(LOG.read_text(encoding="utf-8"))


def cache_path(rel: str) -> Path:
    return CACHE / rel


def sha256_file(rel: str) -> str:
    return hashlib.sha256(cache_path(rel).read_bytes()).hexdigest()


def sha256_concat(rels: list[str]) -> str:
    """sha256 of the concatenation of the given cached files (in the given order)."""
    h = hashlib.sha256()
    for rel in rels:
        h.update(cache_path(rel).read_bytes())
    return h.hexdigest()


def retrieved(rels: list[str]) -> str:
    """Retrieval date range (UTC, from the fetch log) of the given cached files."""
    lg = log()
    days = sorted({lg[r]["retrieved_at"][:10] for r in rels if r in lg})
    if not days:
        return ACQUIRED_AT
    return days[0] if len(days) == 1 else f"{days[0]}/{days[-1]}"


def segment(**kw) -> dict:
    """Assemble a segment dict with a stable key order."""
    order = ["id", "work", "label", "label_zh", "tradition", "system", "locators", "group", "context",
             "line_meta", "lines", "texts", "commentaries", "notes"]
    out = {k: kw[k] for k in order if k in kw and kw[k] not in (None, [], {})}
    for k, v in kw.items():
        if k not in out and v not in (None, [], {}):
            out[k] = v
    return out
