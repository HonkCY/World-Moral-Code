#!/usr/bin/env python3
"""Polite, caching downloader for the `ancient-near-east` acquisition group (World Moral Code, phase 3).

Everything is stored under .cache/sources/ancient-near-east/ and is never downloaded twice.
Requests to the same host are spaced >= 2 s apart; one User-Agent; no personal data is sent.
The job list (JOBS) is filled in by sources.py; `python3 -I fetch.py` fetches every job,
`--list` only reports the cache status, `--get URL` fetches one extra URL (discovery).

Run from the repository root:
    python3 -I curation/phase3/acquire/ancient-near-east/fetch.py
"""

from __future__ import annotations

import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "ancient-near-east"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = {"default": 2.0}
_last: dict[str, float] = {}

HOST_DIR = {
    "archive.sacred-texts.com": "sacred-texts",
    "sacred-texts.com": "sacred-texts",
    "www.sacred-texts.com": "sacred-texts",
    "archive.org": "archive-org",
    "avalon.law.yale.edu": "avalon",
    "gutenberg.pglaf.org": "gutenberg",
    "www.gutenberg.org": "gutenberg-www",
}


def cache_path(url: str) -> Path:
    u = urllib.parse.urlsplit(url)
    host = HOST_DIR.get(u.netloc, u.netloc)
    path = urllib.parse.unquote(u.path.lstrip("/")) or "index.html"
    if path.endswith("/"):
        path += "index.html"
    if u.netloc == "archive.org" and path.startswith("download/"):
        path = path[len("download/"):]
    if u.netloc == "archive.org" and path.startswith("metadata/"):
        path = path[len("metadata/"):] + "/_metadata.json"
    if u.query:
        safe = "".join(c if c.isalnum() or c in "-_.=" else "_" for c in u.query)[:150]
        path += "__" + safe
    return CACHE / host / path


def fetch(url: str, path: Path | None = None) -> Path:
    """Download url into its cache path unless cached; return the path."""
    path = path or cache_path(url)
    if path.exists() and path.stat().st_size > 0:
        return path
    host = urllib.parse.urlsplit(url).netloc
    gap = MIN_GAP.get(host, MIN_GAP["default"])
    data = b""
    for attempt in range(5):
        wait = gap - (time.monotonic() - _last.get(host, 0.0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                data = resp.read()
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or attempt == 4:
                raise
            ra = e.headers.get("Retry-After")
            pause = int(ra) if ra and ra.isdigit() else 20 * (2 ** attempt)
            print(f"  HTTP {e.code} from {host}; waiting {pause} s", file=sys.stderr)
            time.sleep(pause)
        finally:
            _last[host] = time.monotonic()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    tmp.write_bytes(data)
    tmp.rename(path)
    print(f"  fetched {url[:140]} -> {path.relative_to(ROOT)} ({len(data)} bytes)", file=sys.stderr)
    return path


def jobs() -> list[str]:
    sys.path.insert(0, str(HERE))
    import sources  # noqa: E402
    return list(sources.ALL_URLS)


def main(argv: list[str]) -> int:
    if argv[:1] == ["--get"]:
        for u in argv[1:]:
            try:
                print(fetch(u))
            except urllib.error.HTTPError as e:
                print(f"HTTP {e.code} {u}")
        return 0
    urls = jobs()
    if "--list" in argv:
        missing = [u for u in urls if not cache_path(u).exists()]
        print(f"{len(urls) - len(missing)}/{len(urls)} cached")
        for u in missing:
            print("missing", u)
        return 0
    for u in urls:
        fetch(u)
    print(f"all {len(urls)} items cached under {CACHE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
