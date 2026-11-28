"""Polite cached fetcher for acquisition group `modern-western` (World Moral Code, phase 3).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/modern-western/fetch.py          # fetch everything build.py needs
    python3 -I curation/phase3/acquire/modern-western/fetch.py URL REL  # fetch one URL into the cache

* Never re-downloads a file that is already cached (.cache/sources/modern-western/<REL>).
* Waits so that there are at least 1.5 s between requests to the same host; retries 429/5xx
  answers with a growing pause (www.gutenberg.org sometimes answers 503 to scripts).
* Records url / retrieval time / sha256 / bytes of every download in
  .cache/sources/modern-western/fetch-log.json (build.py reads it for the source records).
* Downloaded files are data only: nothing in the cache is ever imported or executed.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "modern-western"
LOG = CACHE / "fetch-log.json"
STATE = CACHE / ".last-request.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
GAP = 1.5


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return default


def _wait(host: str) -> None:
    state = _load(STATE, {})
    wait = state.get(host, 0) + GAP - time.time()
    if wait > 0:
        time.sleep(wait)


def _mark(host: str) -> None:
    state = _load(STATE, {})
    state[host] = time.time()
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state), encoding="utf-8")


def fetch(url: str, rel: str, tries: int = 4) -> Path:
    dest = CACHE / rel
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    host = urllib.parse.urlsplit(url).netloc
    r = None
    for attempt in range(tries):
        _wait(host)
        r = requests.get(url, headers={"User-Agent": UA}, timeout=180)
        _mark(host)
        if r.status_code in (429, 500, 502, 503, 504) and attempt + 1 < tries:
            time.sleep(10 * (attempt + 1))
            continue
        break
    r.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(r.content)
    log = _load(LOG, {})
    log[rel] = {"url": url, "final_url": r.url,
                "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content),
                "status": r.status_code, "content_type": r.headers.get("content-type")}
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return dest


if __name__ == "__main__":
    if len(sys.argv) == 3:
        p = fetch(sys.argv[1], sys.argv[2])
        print(p, p.stat().st_size)
    else:
        from sources_list import DOWNLOADS  # noqa: E402  (list of (url, rel) pairs; same directory)
        for url, rel in DOWNLOADS:
            p = fetch(url, rel)
            print(rel, p.stat().st_size, flush=True)
