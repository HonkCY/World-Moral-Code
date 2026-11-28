"""Polite cached fetcher for acquisition group "mohism-legalism" (World Moral Code, phase 3).

Usage (from anywhere):
    python3 -I curation/phase3/acquire/mohism-legalism/fetch.py <url> <cache-relpath>
    python3 -I curation/phase3/acquire/mohism-legalism/fetch.py --ws <zh|en> <page title> [<cache-relpath>]

* Raw downloads live under .cache/sources/mohism-legalism/ ; a cached file is never re-downloaded.
* At least 2 s between two requests to the same host (state kept in .last-request.json).
* User-Agent as required by the acquisition guide; no other header carries information.
* Wikimedia pages are read only through article paths /wiki/<title>?action=raw (wikitext) and
  /wiki/<title> (rendered page: revision id + licence footer).  robots.txt of the Wikisource
  sites disallows /w/ and /api/ and Special: pages for generic bots, so those are never used.
* Every download is logged (url, UTC time, sha256, bytes, HTTP status, content type,
  Last-Modified) in .cache/sources/mohism-legalism/fetch-log.json; build.py reads the log for
  the source records.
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

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
CACHE = ROOT / ".cache" / "sources" / "mohism-legalism"
LOG = CACHE / "fetch-log.json"
STATE = CACHE / ".last-request.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
GAP = 2.0

WS_HOST = {"zh": "https://zh.wikisource.org/wiki/", "en": "https://en.wikisource.org/wiki/"}


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return default


def q(title: str) -> str:
    """URL-quote a wiki page title (spaces -> underscores, '/' kept)."""
    return urllib.parse.quote(title.replace(" ", "_"), safe="/:()'!,")


def ws_name(title: str) -> str:
    """Cache file name for a wiki page title."""
    return title.replace("/", "__").replace(" ", "_").replace(":", "_")


def fetch(url: str, rel: str, allow_missing: bool = False) -> Path | None:
    """Download url to CACHE/rel unless cached.  404 -> None when allow_missing (and a
    zero-byte marker <rel>.404 is written so the miss is not re-requested)."""
    dest = CACHE / rel
    miss = dest.with_name(dest.name + ".404")
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    if miss.exists():
        return None
    host = urllib.parse.urlsplit(url).netloc
    state = _load(STATE, {})
    wait = state.get(host, 0) + GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    r = requests.get(url, headers={"User-Agent": UA}, timeout=300)
    state = _load(STATE, {})
    state[host] = time.time()
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state), encoding="utf-8")
    if r.status_code == 404 and allow_missing:
        miss.parent.mkdir(parents=True, exist_ok=True)
        miss.write_bytes(b"")
        return None
    r.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(r.content)
    log = _load(LOG, {})
    log[rel] = {"url": url, "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content),
                "status": r.status_code, "content_type": r.headers.get("content-type"),
                "last_modified": r.headers.get("last-modified")}
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return dest


def ws_raw(lang: str, title: str, rel: str | None = None, allow_missing: bool = False) -> Path | None:
    rel = rel or f"{lang}ws/raw/{ws_name(title)}.wiki"
    return fetch(WS_HOST[lang] + q(title) + "?action=raw", rel, allow_missing=allow_missing)


def ws_html(lang: str, title: str, rel: str | None = None, allow_missing: bool = False) -> Path | None:
    rel = rel or f"{lang}ws/html/{ws_name(title)}.html"
    return fetch(WS_HOST[lang] + q(title), rel, allow_missing=allow_missing)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--ws":
        p = ws_raw(a[1], a[2], a[3] if len(a) > 3 else None, allow_missing=True)
    else:
        p = fetch(a[0], a[1], allow_missing=True)
    print(p, p.stat().st_size if p else "MISSING (404)")
