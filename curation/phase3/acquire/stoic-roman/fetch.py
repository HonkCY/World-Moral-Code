"""Polite cached fetcher for acquisition group `stoic-roman` (World Moral Code, phase 3).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/stoic-roman/fetch.py          # fetch everything build.py needs
    python3 -I curation/phase3/acquire/stoic-roman/fetch.py URL REL  # fetch one URL into the cache

* Never re-downloads a file that is already cached (.cache/sources/stoic-roman/<REL>).
* Waits so that there are at least 1.5 s between requests to the same host.
* Records url / retrieval time / sha256 / bytes of every download in
  .cache/sources/stoic-roman/fetch-log.json (build.py reads it for the source records).
* Downloaded files are data only: nothing in the cache is ever imported or executed.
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

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "stoic-roman"
LOG = CACHE / "fetch-log.json"
STATE = CACHE / ".last-request.json"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
GAP = 1.5

# Pinned commits of the Perseus Digital Library canonical repositories (master on 2026-11-19).
GREEK_SHA = "dacb04909e43dc47738828d33cc3d2b0635bc54c"
LATIN_SHA = "8cef51623130f2412da410858e32c322eb796c0a"
GREEK_RAW = f"https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/{GREEK_SHA}/"
LATIN_RAW = f"https://raw.githubusercontent.com/PerseusDL/canonical-latinLit/{LATIN_SHA}/"

PERSEUS_GREEK = [
    "license.md", "README.md",
    "data/tlg0557/__cts__.xml",
    "data/tlg0557/tlg001/__cts__.xml",
    "data/tlg0557/tlg001/tlg0557.tlg001.perseus-grc2.xml",
    "data/tlg0557/tlg001/tlg0557.tlg001.perseus-eng3.xml",
    "data/tlg0557/tlg001/tlg0557.tlg001.perseus-eng4.xml",
    "data/tlg0557/tlg002/__cts__.xml",
    "data/tlg0557/tlg002/tlg0557.tlg002.perseus-grc2.xml",
    "data/tlg0557/tlg002/tlg0557.tlg002.perseus-eng3.xml",
    "data/tlg0557/tlg002/tlg0557.tlg002.perseus-eng4.xml",
    "data/tlg0562/__cts__.xml",
    "data/tlg0562/tlg001/__cts__.xml",
    "data/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml",
]
PERSEUS_LATIN = [
    "license.md", "README.md",
    "data/phi0474/__cts__.xml",
    "data/phi0474/phi055/__cts__.xml",
    "data/phi0474/phi055/phi0474.phi055.perseus-lat2.xml",
    "data/phi0474/phi055/phi0474.phi055.perseus-eng1.xml",
    "data/phi0474/phi055/phi0474.phi055.perseus-eng1.tracking.json",
    "data/phi1017/__cts__.xml",
    "data/phi1017/phi015/__cts__.xml",
    "data/phi1017/phi015/phi1017.phi015.perseus-lat2.xml",
]


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return default


def fetch(url: str, rel: str) -> Path:
    dest = CACHE / rel
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    host = urllib.parse.urlsplit(url).netloc
    state = _load(STATE, {})
    wait = state.get(host, 0) + GAP - time.time()
    if wait > 0:
        time.sleep(wait)
    r = requests.get(url, headers={"User-Agent": UA}, timeout=180)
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


def fetch_perseus() -> None:
    for rel in PERSEUS_GREEK:
        fetch(GREEK_RAW + rel, "perseus-greekLit/" + rel)
    for rel in PERSEUS_LATIN:
        fetch(LATIN_RAW + rel, "perseus-latinLit/" + rel)


# ----------------------------------------------------------------------------- Wikisource
# robots.txt of en.wikisource.org (cached as wikisource-en/robots.txt) disallows /w/, /api/ and
# /wiki/Special:, so every page is read as /wiki/<title>?action=raw (plain wikitext).
WS = "https://en.wikisource.org/wiki/"
OLDFATHER = "Epictetus, the Discourses as reported by Arrian, the Manual, and Fragments"
OLDFATHER_CHAPTERS = {1: 30, 2: 26, 3: 26, 4: 13}
GUMMERE = "Moral letters to Lucilius"
PAGES_RE = re.compile(r"<pages\s+([^>]*?)/?>", re.S)
ATTR_RE = re.compile(r'(\w+)\s*=\s*("[^"]*"|\'[^\']*\'|[^\s/>]+)')


def ws_url(title: str) -> str:
    return WS + urllib.parse.quote(title.replace(" ", "_"), safe="/:,()'") + "?action=raw"


def ws_raw(title: str, rel: str) -> str:
    return fetch(ws_url(title), rel).read_text(encoding="utf-8")


def pages_tags(wikitext: str) -> list[dict]:
    """Every <pages .../> tag of a transcluding page as {attr: value}."""
    out = []
    for m in PAGES_RE.finditer(wikitext):
        attrs = {k: v.strip("\"'") for k, v in ATTR_RE.findall(m.group(1))}
        out.append(attrs)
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


def fetch_pages_of(wikitext: str) -> None:
    for tag in pages_tags(wikitext):
        for n in page_numbers(tag):
            ws_raw(f"Page:{tag['index']}/{n}", page_rel(tag["index"], n))


def oldfather_titles() -> list[tuple[str, str]]:
    out = [(OLDFATHER, "wikisource-en/oldfather/main.wiki")]
    for b, nch in OLDFATHER_CHAPTERS.items():
        out.append((f"{OLDFATHER}/Book {b}", f"wikisource-en/oldfather/book{b}.wiki"))
        for c in range(1, nch + 1):
            out.append((f"{OLDFATHER}/Book {b}/Chapter {c}", f"wikisource-en/oldfather/{b}.{c:02d}.wiki"))
    return out


def gummere_titles() -> list[tuple[str, str]]:
    out = [(GUMMERE, "wikisource-en/gummere/main.wiki")]
    for n in range(1, 125):
        out.append((f"{GUMMERE}/Letter {n}", f"wikisource-en/gummere/letter{n:03d}.wiki"))
    return out


def fetch_wikisource() -> None:
    fetch("https://en.wikisource.org/robots.txt", "wikisource-en/robots.txt")
    missing = []
    for title, rel in oldfather_titles() + gummere_titles():
        try:
            text = ws_raw(title, rel)
        except requests.HTTPError as exc:
            missing.append(f"{title}: {exc}")
            continue
        print(rel, flush=True)
        if rel.endswith("main.wiki"):
            continue                      # title pages / front matter only
        if "/book" in rel and "oldfather" in rel:
            # the Book pages transclude contents + Arrian's prologue (book 1)
            for tag in pages_tags(text):
                if tag.get("fromsection") == "prologue":
                    for n in page_numbers(tag):
                        ws_raw(f"Page:{tag['index']}/{n}", page_rel(tag["index"], n))
            continue
        fetch_pages_of(text)
    for m in missing:
        print("MISSING", m)


# ----------------------------------------------------------------------------- Gutenberg
# Project Gutenberg asks automated clients to use a mirror; gutenberg.pglaf.org is the PGLAF mirror.
GUTENBERG = [("https://gutenberg.pglaf.org/1/5/8/7/15877/15877-8.txt", "gutenberg/15877-8.txt")]


def main() -> None:
    fetch_perseus()
    for url, rel in GUTENBERG:
        fetch(url, rel)
    fetch_wikisource()


if __name__ == "__main__":
    if len(sys.argv) == 3:
        p = fetch(sys.argv[1], sys.argv[2])
        print(p, p.stat().st_size)
    else:
        main()
