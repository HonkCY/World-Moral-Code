"""Polite cached fetcher for acquisition group `greek-other` (World Moral Code, phase 3).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/greek-other/fetch.py            # fetch everything build.py needs
    python3 -I curation/phase3/acquire/greek-other/fetch.py URL REL    # fetch one URL into the cache

* Never re-downloads a file that is already cached (.cache/sources/greek-other/<REL>).
* Waits so that there are at least 1.5 s between requests to the same host.
* Records url / retrieval time / sha256 / bytes of every download in
  .cache/sources/greek-other/fetch-log.json (build.py reads it for the source records).
* Downloaded files are data only: nothing in the cache is ever imported or executed.
* en.wikisource.org: robots.txt (cached as wikisource-en/robots.txt) disallows /w/, /api/ and
  /wiki/Special:, so every page is read as /wiki/<title>?action=raw (plain wikitext).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "greek-other"
LOG = CACHE / "fetch-log.json"
STATE = CACHE / ".last-request.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
GAP = 1.5

# Perseus Digital Library, canonical-greekLit, pinned commit (master on 2026-11-19).
GREEK_SHA = "dacb04909e43dc47738828d33cc3d2b0635bc54c"
GREEK_RAW = f"https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/{GREEK_SHA}/"
PERSEUS_FILES = [
    "license.md", "README.md",
    "data/tlg0086/__cts__.xml", "data/tlg0086/tlg010/__cts__.xml",
    "data/tlg0086/tlg010/tlg0086.tlg010.perseus-grc2.xml",
    "data/tlg0086/tlg010/tlg0086.tlg010.perseus-eng2.xml",
    "data/tlg0004/__cts__.xml", "data/tlg0004/tlg001/__cts__.xml",
    "data/tlg0004/tlg001/tlg0004.tlg001.perseus-grc2.xml",
    "data/tlg0004/tlg001/tlg0004.tlg001.perseus-eng2.xml",
    "data/tlg0059/__cts__.xml",
    "data/tlg0059/tlg002/__cts__.xml",
    "data/tlg0059/tlg002/tlg0059.tlg002.perseus-grc2.xml",
    "data/tlg0059/tlg002/tlg0059.tlg002.perseus-eng2.xml",
    "data/tlg0059/tlg003/__cts__.xml",
    "data/tlg0059/tlg003/tlg0059.tlg003.perseus-grc2.xml",
    "data/tlg0059/tlg003/tlg0059.tlg003.perseus-eng2.xml",
    "data/tlg0059/tlg023/__cts__.xml",
    "data/tlg0059/tlg023/tlg0059.tlg023.perseus-grc2.xml",
    "data/tlg0059/tlg023/tlg0059.tlg023.perseus-eng2.xml",
]

WS = "https://en.wikisource.org/wiki/"
ROSS_INDEX = "Works of Aristotle v9 (ed. Ross).djvu"
ROSS_BOOKS = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]
PAGES_RE = re.compile(r"<pages\s+([^>]*?)/?>", re.S)
ATTR_RE = re.compile(r'(\w+)\s*=\s*("[^"]*"|\'[^\']*\'|[^\s/>]+)')


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return default


def fetch(url: str, rel: str) -> Path:
    """Download `url` to CACHE/rel unless it is cached already; return the path."""
    dest = CACHE / rel
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    host = urllib.parse.urlsplit(url).netloc
    state = _load(STATE, {})
    wait = state.get(host, 0) + GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    r = requests.get(url, headers={"User-Agent": UA}, timeout=300)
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


# ------------------------------------------------------------------------------ Wikisource
def ws_url(title: str) -> str:
    return WS + urllib.parse.quote(title.replace(" ", "_"), safe="/:,()'") + "?action=raw"


def ws_raw(title: str, rel: str) -> str:
    return fetch(ws_url(title), rel).read_text(encoding="utf-8")


def pages_tags(wikitext: str) -> list[dict]:
    out = []
    for m in PAGES_RE.finditer(wikitext):
        out.append({k: v.strip("\"'") for k, v in ATTR_RE.findall(m.group(1))})
    return out


def page_numbers(tag: dict) -> list[int]:
    nums: list[int] = []
    if "include" in tag:
        for part in tag["include"].split(","):
            if "-" in part:
                a, b = part.split("-")
                nums += list(range(int(a), int(b) + 1))
            elif part.strip():
                nums.append(int(part))
    if "from" in tag and "to" in tag:
        nums += list(range(int(tag["from"]), int(tag["to"]) + 1))
    return sorted(set(nums))


def page_rel(index: str, n: int) -> str:
    return "wikisource-en/pages/" + re.sub(r"[^A-Za-z0-9._-]+", "_", index) + f"/{n:04d}.wiki"


def fetch_pages_of(wikitext: str) -> list[str]:
    rels = []
    for tag in pages_tags(wikitext):
        for n in page_numbers(tag):
            rel = page_rel(tag["index"], n)
            ws_raw(f"Page:{tag['index']}/{n}", rel)
            rels.append(rel)
    return rels


def fetch_ross() -> None:
    fetch("https://en.wikisource.org/robots.txt", "wikisource-en/robots.txt")
    main = ws_raw("Nicomachean Ethics (Ross)", "wikisource-en/ross-ne/main.wiki")
    ws_raw(f"Index:{ROSS_INDEX}", "wikisource-en/ross-ne/index.wiki")
    fetch_pages_of(main)                        # title page, preface, contents
    for b in ROSS_BOOKS:
        txt = ws_raw(f"Nicomachean Ethics (Ross)/Book {b}", f"wikisource-en/ross-ne/book-{b}.wiki")
        fetch_pages_of(txt)
        print("Ross book", b, flush=True)


def fetch_perseus() -> None:
    for rel in PERSEUS_FILES:
        fetch(GREEK_RAW + rel, "perseus-greekLit/" + rel)


def main() -> None:
    fetch_perseus()
    fetch_ross()


if __name__ == "__main__":
    if len(sys.argv) == 3:
        p = fetch(sys.argv[1], sys.argv[2])
        print(p, p.stat().st_size)
    else:
        main()
