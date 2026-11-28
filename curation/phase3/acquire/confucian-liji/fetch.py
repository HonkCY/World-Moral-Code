#!/usr/bin/env python3
"""Download the raw sources of group `confucian-liji` into .cache/sources/confucian-liji/.

Polite and cached: one User-Agent, >= 1.5 s between requests to the same host, nothing that is
already cached is downloaded again.  Wikisource pages are fetched through the MediaWiki API in
batches (several titles per request) and stored one JSON file per page, with page id, revision id
and timestamp, so the build is reproducible from the cache alone.

    python3 curation/phase3/acquire/confucian-liji/fetch.py            # everything
    python3 curation/phase3/acquire/confucian-liji/fetch.py --list     # show cache status
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "confucian-liji"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
WS_API = "https://zh.wikisource.org/w/api.php"
ST_BASE = "https://archive.sacred-texts.com/cfu/"

sys.path.insert(0, str(HERE))
from chapters import CHAPTERS, ZHENGYI_PAGES, EXTRA_PAGES, LEGGE_PAGES, LEGGE_EXTRA  # noqa: E402

_last: dict[str, float] = {}


def polite_get(url: str, delay: float = 3.0, tries: int = 6) -> bytes:
    """GET with a per-host minimum delay; on 429/503 wait (Retry-After or exponential) and retry."""
    host = urllib.parse.urlsplit(url).netloc
    for attempt in range(tries):
        wait = delay - (time.time() - _last.get(host, 0.0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == tries - 1:
                raise
            ra = e.headers.get("Retry-After")
            pause = int(ra) if ra and ra.isdigit() else 30 * (2 ** attempt)
            print(f"  HTTP {e.code} from {host}; waiting {pause} s")
            time.sleep(pause)
        finally:
            _last[host] = time.time()
    raise RuntimeError("unreachable")


def ws_file(subdir: str, key: str) -> Path:
    return CACHE / subdir / f"{key}.json"


def fetch_ws(pages: list[tuple[str, str]], subdir: str, batch: int) -> None:
    """pages: [(cache key, wiki title)].  Stores {requested_title, title, pageid, revid, ...}."""
    todo = [(k, t) for k, t in pages if not ws_file(subdir, k).exists()]
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        params = {"action": "query", "prop": "revisions", "rvprop": "content|ids|timestamp",
                  "rvslots": "main", "format": "json", "formatversion": "2", "redirects": "1",
                  "titles": "|".join(t for _, t in chunk)}
        url = WS_API + "?" + urllib.parse.urlencode(params)
        data = json.loads(polite_get(url))
        q = data["query"]
        alias = {}
        for kind in ("normalized", "redirects"):
            for r in q.get(kind, []):
                alias[r["from"]] = r["to"]
        by_title = {p["title"]: p for p in q["pages"]}
        for key, title in chunk:
            final = title
            seen = set()
            while final in alias and final not in seen:
                seen.add(final)
                final = alias[final]
            p = by_title.get(final)
            if p is None or p.get("missing") or not p.get("revisions"):
                print(f"  MISSING {title!r} (resolved {final!r})")
                continue
            rev = p["revisions"][0]
            rec = {"requested_title": title, "title": p["title"], "pageid": p["pageid"],
                   "revid": rev["revid"], "parentid": rev.get("parentid"),
                   "timestamp": rev["timestamp"],
                   "redirected": final != title,
                   "api_url": WS_API, "page_url": "https://zh.wikisource.org/wiki/"
                   + urllib.parse.quote(p["title"].replace(" ", "_")),
                   "content": rev["slots"]["main"]["content"]}
            out = ws_file(subdir, key)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"  {subdir}/{key}  {p['title']}  rev {rev['revid']}  {len(rec['content'])} chars")


def fetch_plain(rel_urls: list[str], subdir: str) -> None:
    for rel in rel_urls:
        out = CACHE / subdir / rel.replace("/", "__")
        if out.exists():
            continue
        data = polite_get(ST_BASE + rel)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        print(f"  {subdir}/{out.name}  {len(data)} bytes")


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    bare = [(f"{n:02d}", f"禮記/{name}") for n, name, *_ in CHAPTERS]
    if "--list" in sys.argv:
        for sub, keys in (("ws-liji", [k for k, _ in bare]),
                          ("ws-zhengyi", [k for k, _ in ZHENGYI_PAGES + EXTRA_PAGES])):
            have = sum(ws_file(sub, k).exists() for k in keys)
            print(f"{sub}: {have}/{len(keys)} cached")
        have = sum((CACHE / "legge" / r.replace("/", "__")).exists() for r in LEGGE_PAGES + LEGGE_EXTRA)
        print(f"legge: {have}/{len(LEGGE_PAGES) + len(LEGGE_EXTRA)} cached")
        return
    print("zh.wikisource 禮記 (bare text, 47 chapters)")
    fetch_ws(bare, "ws-liji", batch=25)
    print("zh.wikisource 禮記正義 / 禮記注疏 (for 節 divisions and 鄭玄注)")
    fetch_ws(ZHENGYI_PAGES, "ws-zhengyi", batch=6)
    fetch_ws(EXTRA_PAGES, "ws-zhengyi", batch=2)
    print("sacred-texts archive: Legge, The Li Ki (SBE 27-28)")
    fetch_plain(LEGGE_PAGES + LEGGE_EXTRA, "legge")


if __name__ == "__main__":
    main()
