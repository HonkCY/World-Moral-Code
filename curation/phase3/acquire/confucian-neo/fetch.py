"""Polite downloader for the confucian-neo acquisition group (World Moral Code, phase 3).

Fetches zh.wikisource article pages in two forms and caches them under
.cache/sources/confucian-neo/ (never re-downloads a cached file):

  ws/raw/<name>.wiki   wikitext via  https://zh.wikisource.org/wiki/<title>?action=raw
  ws/html/<name>.html  rendered article page https://zh.wikisource.org/wiki/<title>
                       (used for the revision id, the licence footer and cross-checks)

Only /wiki/ article paths are requested (robots.txt disallows /w/ and /api/ for generic
bots but welcomes "friendly, low-speed bots ... viewing article pages").  At least
1.5 s between requests; User-Agent per the acquisition guide.  Every download is logged
(url, time, HTTP Last-Modified, sha256, bytes) in .cache/sources/confucian-neo/fetch_log.json.

Usage:  python3 -I fetch.py [--all | TITLE ...]   (also: --url URL NAME for one other file)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
CACHE = ROOT / ".cache" / "sources" / "confucian-neo"
LOG = CACHE / "fetch_log.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
DELAY = 1.6
WS = "https://zh.wikisource.org/wiki/"

# Final list of pages used by build.py (filled in after exploration).
JINSILU = ["近思錄"] + [f"近思錄/{p}" for p in ["原序", "尹序", "前引"]] + \
          [f"近思錄/卷{i:02d}" for i in range(1, 15)] + ["近思錄/後序·提要"]
JINSILU_SKQS = ["近思錄 (四庫全書本)"] + [f"近思錄 (四庫全書本)/卷{i:02d}" for i in range(1, 15)]
CHUANXILU = ["傳習錄", "傳習錄/卷上", "傳習錄/卷中", "傳習錄/卷下"]
OTHERS = ["朱子治家格言", "弟子規"]
ALL = JINSILU + JINSILU_SKQS + CHUANXILU + OTHERS

_last = [0.0]


def name_of(title: str) -> str:
    return title.replace("/", "__").replace(" ", "_")


def _get(url: str) -> tuple[bytes, dict]:
    wait = DELAY - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
            hdr = {k.lower(): v for k, v in r.headers.items()}
            status = r.status
    finally:
        _last[0] = time.time()
    if status != 200:
        raise RuntimeError(f"{url}: HTTP {status}")
    return body, hdr


def _log(entry: dict) -> None:
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    log = [e for e in log if e["file"] != entry["file"]] + [entry]
    log.sort(key=lambda e: e["file"])
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fetch_to(url: str, dest: Path) -> bool:
    if dest.exists():
        return False
    body, hdr = _get(url)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    _log({"file": str(dest.relative_to(CACHE)), "url": url,
          "retrieved_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
          "last_modified": hdr.get("last-modified"), "content_type": hdr.get("content-type"),
          "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"fetched {url} -> {dest.relative_to(CACHE)} ({len(body)} bytes)")
    return True


def fetch_ws(title: str) -> None:
    q = urllib.parse.quote(title.replace(" ", "_"), safe="/")
    n = name_of(title)
    fetch_to(f"{WS}{q}?action=raw", CACHE / "ws" / "raw" / f"{n}.wiki")
    fetch_to(f"{WS}{q}", CACHE / "ws" / "html" / f"{n}.html")


def main(argv: list[str]) -> None:
    if argv[:1] == ["--url"]:
        fetch_to(argv[1], CACHE / argv[2])
        return
    titles = ALL if argv[:1] == ["--all"] else argv
    for t in titles:
        fetch_ws(t)


if __name__ == "__main__":
    main(sys.argv[1:])
