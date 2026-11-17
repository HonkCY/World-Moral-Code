"""Small shared helpers: paths, JSON I/O, hashing, text normalisation, fetching."""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import re
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CORPUS = DATA / "corpus"
SNAPSHOTS = CORPUS / "snapshots"
SEGMENTS = CORPUS / "segments"
RUNS = ROOT / "runs"
PROMPTS = ROOT / "prompts"
REVIEW_OUT = ROOT / "review"
CACHE = ROOT / ".cache"

USER_AGENT = "cekb/0.1 (comparative-ethics research prototype; non-commercial)"


def load_json(path: Path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def dump_json(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


_WS = re.compile(r"\s+")


def norm(text: str) -> str:
    """Normalisation used for quote matching: NFC + collapsed whitespace.

    Deliberately conservative: it does NOT fold variant characters,
    punctuation or case, so a quote only matches if it is really verbatim.
    """
    return _WS.sub(" ", unicodedata.normalize("NFC", text)).strip()


def contains_verbatim(haystack: str, needle: str) -> bool:
    if not needle or not needle.strip():
        return False
    return norm(needle) in norm(haystack)


def fetch_bytes(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed https URLs)
        return resp.read()
