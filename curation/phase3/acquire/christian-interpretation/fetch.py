"""Polite, caching downloader for the christian-interpretation acquisition group.

Every download is stored under .cache/sources/christian-interpretation/ and is never
re-downloaded once cached.  Requests to the same host are spaced at least 1.2 s apart.
Usage (module):  from fetch import get;  data = get(url, name)  -> bytes
Usage (CLI):     python3 fetch.py <url> <cache-name>
"""

from __future__ import annotations

import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "christian-interpretation"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
# robots.txt crawl delays (seconds); everything else gets DEFAULT_DELAY
HOST_DELAY = {"ccel.org": 10.5, "www.ccel.org": 10.5}
DEFAULT_DELAY = 1.2
_STATE = CACHE / ".last-request.json"


def _load_last() -> dict[str, float]:
    try:
        import json
        return json.loads(_STATE.read_text())
    except Exception:  # noqa: BLE001
        return {}


def _save_last(last: dict[str, float]) -> None:
    import json
    _STATE.parent.mkdir(parents=True, exist_ok=True)
    _STATE.write_text(json.dumps(last))


def cache_path(name: str) -> Path:
    return CACHE / name


def get(url: str, name: str, *, retries: int = 3) -> bytes:
    """Return the bytes of `url`, cached at CACHE/name."""
    p = cache_path(name)
    if p.exists() and p.stat().st_size > 0:
        return p.read_bytes()
    host = urllib.parse.urlsplit(url).netloc
    # all ccel hosts share one delay budget
    key = "ccel.org" if host.endswith("ccel.org") else host
    delay = HOST_DELAY.get(host, DEFAULT_DELAY)
    err = None
    for attempt in range(retries):
        last = _load_last()
        wait = delay - (time.time() - last.get(key, 0))
        if wait > 0:
            time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as resp:  # noqa: S310
                data = resp.read()
            last[key] = time.time()
            _save_last(last)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            return data
        except Exception as e:  # noqa: BLE001
            last[key] = time.time()
            _save_last(last)
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"failed to fetch {url}: {err}")


def wiki_raw(site: str, title: str, name: str) -> str:
    """Raw wikitext of a page (action=raw)."""
    url = f"https://{site}/w/index.php?title={urllib.parse.quote(title.replace(' ', '_'))}&action=raw"
    return get(url, name).decode("utf-8")


def wiki_api(site: str, params: dict, name: str) -> bytes:
    q = urllib.parse.urlencode({**params, "format": "json", "formatversion": "2"})
    return get(f"https://{site}/w/api.php?{q}", name)


if __name__ == "__main__":
    data = get(sys.argv[1], sys.argv[2])
    print(len(data), "bytes ->", cache_path(sys.argv[2]))
