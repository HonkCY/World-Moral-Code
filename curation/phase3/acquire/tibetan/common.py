"""Shared helpers for the `tibetan` acquisition group (World Moral Code, phase 3)."""

from __future__ import annotations

import hashlib
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

from fetch import CACHE, WEB, cache_path  # noqa: E402

RETRIEVED = "2026-11-19"
AGENT = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/tibetan/build.py"


def cached(url: str) -> Path:
    """Path of a cached download; build.py never downloads (run fetch.py --all first)."""
    p = cache_path(url)
    if not p.exists():
        raise SystemExit(f"not in cache: {url}\n  run: python3 -I curation/phase3/acquire/tibetan/fetch.py --all")
    return p


def read(url: str) -> str:
    return cached(url).read_text(encoding="utf-8")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_url(url: str) -> str:
    return sha256_bytes(cached(url).read_bytes())


def ws(s: str) -> str:
    """Whitespace normalisation: runs of whitespace (incl. NBSP) -> one space, trimmed."""
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


SENTENCE_END = re.compile(r"""[.!?](?:["'”’»)\]]*)\s*$""")


def ends_sentence(s: str) -> bool:
    return bool(SENTENCE_END.search(s.strip()))
