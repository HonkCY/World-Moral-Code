#!/usr/bin/env python3
"""Polite, caching downloader for the `tibetan` acquisition group (World Moral Code, phase 3).

Every response body is stored under .cache/sources/tibetan/web/<host>/<path> and is never
downloaded again.  Requests to the same host are spaced >= 1.5 s apart; one User-Agent; no
personal data is sent.  Each first download is appended to .cache/sources/tibetan/fetch-log.json
(url, HTTP status, bytes, sha256, date).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/tibetan/fetch.py URL [URL ...]   # fetch into the cache
    python3 -I curation/phase3/acquire/tibetan/fetch.py --all           # everything build.py needs
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "tibetan"
WEB = CACHE / "web"
LOG = CACHE / "fetch-log.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = 1.5
_last: dict[str, float] = {}


def cache_path(url: str) -> Path:
    """Deterministic cache file for a URL (query string folded into the file name).

    `/a/` -> a/index.html; `/a/b` (no extension) -> a/b.html, so that a page and a
    directory with the same path prefix (`/about` and `/about/terms`) never collide."""
    u = urllib.parse.urlsplit(url)
    path = u.path or "/"
    if path.endswith("/"):
        path += "index.html"
    name = path.lstrip("/")
    parts = [urllib.parse.unquote(p).replace("\0", "") or "_" for p in name.split("/")]
    last = parts[-1]
    if u.query:
        last += "__" + urllib.parse.quote(u.query, safe="=&")
    stem, dot, ext = last.rpartition(".")
    if not dot or not (1 <= len(ext) <= 5) or not ext.isalnum() or u.query:
        last += ".html"
    parts[-1] = last
    return WEB / u.netloc / Path(*parts)


def _log(entry: dict) -> None:
    try:
        log = json.loads(LOG.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        log = []
    log.append(entry)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")


def get(url: str, *, allow_missing: bool = False) -> Path | None:
    """Return the cached file for `url`, downloading it once if necessary."""
    p = cache_path(url)
    if p.exists():
        return p
    miss = p.with_name(p.name + ".404")
    if miss.exists():
        return None
    host = urllib.parse.urlsplit(url).netloc
    wait = MIN_GAP - (time.monotonic() - _last.get(host, 0.0))
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    status, body = None, b""
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status = e.code
    finally:
        _last[host] = time.monotonic()
    entry = {"url": url, "status": status, "bytes": len(body),
             "sha256": hashlib.sha256(body).hexdigest() if body else None,
             "date": _dt.date.today().isoformat()}
    _log(entry)
    if status != 200:
        if status == 404:
            miss.parent.mkdir(parents=True, exist_ok=True)
            miss.write_text("404\n", encoding="utf-8")
        if allow_missing:
            return None
        raise RuntimeError(f"HTTP {status} for {url}")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body)
    return p


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--all":
        sys.path.insert(0, str(HERE))
        import sources_list  # noqa: E402  (list of every URL build.py reads)
        urls = sources_list.all_urls()
    else:
        urls = argv
    for u in urls:
        p = get(u, allow_missing=True)
        print(("OK   " if p else "MISS ") + u + ("" if not p else f"  -> {p.relative_to(ROOT)}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
