"""Polite cached fetcher for group confucian-xiaojing-xunzi.

Usage (from the repository root):
    python3 -I curation/phase3/acquire/confucian-xiaojing-xunzi/fetch.py <url> <cache-relpath>

* Never re-downloads a file that is already cached.
* Sleeps so that there is at least 1.5 s between requests to the same host.
* Records url / retrieval time / sha256 / bytes of every download in
  .cache/sources/confucian-xiaojing-xunzi/fetch-log.json (used by build.py for source records).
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
CACHE = ROOT / ".cache" / "sources" / "confucian-xiaojing-xunzi"
LOG = CACHE / "fetch-log.json"
STATE = CACHE / ".last-request.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
GAP = 1.5


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return default


def fetch(url: str, rel: str, binary: bool = False) -> Path:
    dest = CACHE / rel
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    host = urllib.parse.urlsplit(url).netloc
    state = _load(STATE, {})
    wait = state.get(host, 0) + GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    r = requests.get(url, headers={"User-Agent": UA}, timeout=120)
    state[host] = time.time()
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state), encoding="utf-8")
    r.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(r.content)
    log = _load(LOG, {})
    log[rel] = {"url": url, "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content),
                "status": r.status_code, "content_type": r.headers.get("content-type")}
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return dest


if __name__ == "__main__":
    p = fetch(sys.argv[1], sys.argv[2])
    print(p, p.stat().st_size)
