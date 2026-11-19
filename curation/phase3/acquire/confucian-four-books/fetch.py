"""Fetch (or seed from phase-1 snapshots) the raw wikitext pages used by group confucian-four-books.

Run from anywhere:  python3 -I curation/phase3/acquire/confucian-four-books/fetch.py [--html] [--only KEY ...]

* Pages are fetched as raw wikitext through the article path  https://<host>/wiki/<title>?action=raw
  (robots.txt of both Wikisource hosts disallows /w/ — index.php and api.php — for generic bots,
  while article paths are open to "friendly, low-speed bots"; action=raw is the cheapest, cached
  representation of an article page).
* At least 1.5 s between requests to the same host; nothing that is already cached is downloaded again.
* Pages that phase 1 already snapshotted (data/corpus/snapshots/*.wiki, fetched 2026-11-17 through
  /w/index.php?title=…&action=raw) are copied into the cache instead of being downloaded again.
* Every file is recorded in .cache/sources/confucian-four-books/fetch-log.json
  (url, origin, retrieved_at, sha256, bytes, Last-Modified header).
* --html additionally fetches each rendered article page (html/<key>.html) once, only to record the
  page's revision id, the date of its last edit and the licence statement in the source records.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import shutil
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
CACHE = ROOT / ".cache" / "sources" / "confucian-four-books"
LOG = CACHE / "fetch-log.json"
SNAP = ROOT / "data" / "corpus" / "snapshots"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
DELAY = 1.5

ZH = "zh.wikisource.org"
EN = "en.wikisource.org"
CN_NUM = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
          "十一", "十二", "十三", "十四"]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]


def pages() -> list[tuple[str, str, str]]:
    """(key, host, title) for every page the build uses."""
    out = [("zh-index", ZH, "四書章句集註")]
    for i in range(10):
        out.append((f"zh-lunyu-{i + 1:02d}", ZH, f"四書章句集註/論語集注卷{CN_NUM[i]}"))
    for i in range(14):
        out.append((f"zh-mengzi-{i + 1:02d}", ZH, f"四書章句集註/孟子集注卷{CN_NUM[i]}"))
    out += [("zh-daxue", ZH, "四書章句集註/大學章句"),
            ("zh-zhongyong", ZH, "四書章句集註/中庸章句"),
            ("zh-daxue-xu", ZH, "四書章句集註/大學章句序"),
            ("zh-zhongyong-xu", ZH, "四書章句集註/中庸章句序"),
            ("zh-lunyu-xushuo", ZH, "四書章句集註/論語序說"),
            ("zh-du-lunmeng-fa", ZH, "四書章句集註/讀論語孟子法"),
            ("zh-mengzi-xushuo", ZH, "四書章句集註/孟子序說")]
    out += [("en-vol1", EN, "The Chinese Classics/Volume 1"),
            ("en-analects-index", EN, "The Chinese Classics/Volume 1/Confucian Analects"),
            ("en-mencius-index", EN, "The Chinese Classics/Volume 2/The Works of Mencius")]
    for i in range(20):
        out.append((f"en-analects-{i + 1:02d}", EN, f"The Chinese Classics/Volume 1/Confucian Analects/{ROMAN[i]}"))
    for i in range(14):
        out.append((f"en-mencius-{i + 1:02d}", EN, f"The Chinese Classics/Volume 2/The Works of Mencius/chapter{i + 1:02d}"))
    out += [("en-daxue", EN, "The Chinese Classics/Volume 1/The Great Learning"),
            ("en-zhongyong", EN, "The Chinese Classics/Volume 1/The Doctrine of the Mean"),
            ("en-classics-index", EN, "The Chinese Classics")]
    return out


# pages fetched on 2026-11-19 by the exploratory probe (same URL scheme, same User-Agent) before
# this script knew about them; they are adopted instead of being downloaded a second time
PROBE = {"en-daxue": "probe-2.wiki", "en-zhongyong": "probe-3.wiki", "en-classics-index": "probe-0.wiki"}


# phase-1 snapshots that are byte-identical stand-ins for some of these pages
SEED = {
    "zh-lunyu-01": "ws-lunyu-jizhu-1.wiki", "zh-lunyu-07": "ws-lunyu-jizhu-7.wiki",
    "zh-lunyu-08": "ws-lunyu-jizhu-8.wiki", "zh-mengzi-03": "ws-mengzi-jizhu-3.wiki",
    "zh-mengzi-07": "ws-mengzi-jizhu-7.wiki", "zh-mengzi-11": "ws-mengzi-jizhu-11.wiki",
    "en-analects-02": "ws-legge-analects-2.wiki", "en-analects-14": "ws-legge-analects-14.wiki",
    "en-analects-15": "ws-legge-analects-15.wiki", "en-mencius-03": "ws-legge-mencius-03.wiki",
    "en-mencius-07": "ws-legge-mencius-07.wiki", "en-mencius-11": "ws-legge-mencius-11.wiki",
}


def url_for(host: str, title: str) -> str:
    return f"https://{host}/wiki/{urllib.parse.quote(title.replace(' ', '_'), safe='/')}?action=raw"


def path_for(key: str) -> Path:
    return CACHE / "pages" / f"{key}.wiki"


def load_log() -> dict:
    return json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}


def save_log(log: dict) -> None:
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def html_url_for(host: str, title: str) -> str:
    return f"https://{host}/wiki/{urllib.parse.quote(title.replace(' ', '_'), safe='/')}"


def fetch_html(only: set[str] | None) -> int:
    """Rendered article pages: only used for the revision id ("wgRevisionId"), the date of the last
    edit and the licence footer. Stored under html/<key>.html, logged as html:<key>."""
    (CACHE / "html").mkdir(parents=True, exist_ok=True)
    log = load_log()
    last: dict[str, float] = {}
    for key, host, title in pages():
        if only and key not in only:
            continue
        lk = f"html:{key}"
        p = CACHE / "html" / f"{key}.html"
        if lk in log and (p.exists() or "error" in log[lk]):
            continue
        url = html_url_for(host, title)
        wait = DELAY - (time.monotonic() - last.get(host, 0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
        except urllib.error.HTTPError as e:
            last[host] = time.monotonic()
            log[lk] = {"host": host, "title": title, "url": url, "error": f"HTTP {e.code}",
                       "retrieved_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()}
            save_log(log)
            print(f"MISSING html {key}  HTTP {e.code}")
            continue
        last[host] = time.monotonic()
        p.write_bytes(data)
        log[lk] = {"host": host, "title": title, "url": url,
                   "retrieved_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
                   "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
        save_log(log)
        print(f"html    {key:<22} {len(data):>7} B")
    return 0


def main(argv: list[str]) -> int:
    only = set(argv[argv.index("--only") + 1:]) if "--only" in argv else None
    if "--html" in argv:
        return fetch_html(only)
    (CACHE / "pages").mkdir(parents=True, exist_ok=True)
    log = load_log()
    manifest = {m["id"]: m for m in json.loads((ROOT / "data/corpus/manifest.json").read_text())["sources"]}
    last: dict[str, float] = {}
    for key, host, title in pages():
        if only and key not in only:
            continue
        p = path_for(key)
        if key in log and (p.exists() or "error" in log[key]):
            continue          # cached (or known to be missing): never request twice
        if key in PROBE:
            src = CACHE / "probe" / PROBE[key]
            shutil.copyfile(src, p)
            data = p.read_bytes()
            log[key] = {"host": host, "title": title, "url": url_for(host, title),
                        "origin": f"fetch (exploratory probe, file probe/{PROBE[key]})",
                        "retrieved_at": dt.datetime.fromtimestamp(src.stat().st_mtime, dt.timezone.utc).replace(microsecond=0).isoformat(),
                        "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "last_modified": None}
            save_log(log)
            print(f"adopted {key:<22} {len(data):>7} B  from probe/{PROBE[key]}")
            continue
        if key in SEED:
            snap = SNAP / SEED[key]
            shutil.copyfile(snap, p)
            data = p.read_bytes()
            m = manifest[SEED[key][:-5]]
            log[key] = {"host": host, "title": title, "url": m["url"], "origin": f"copied from data/corpus/snapshots/{SEED[key]} (phase-1 fetch)",
                        "retrieved_at": m["retrieved_at"], "sha256": hashlib.sha256(data).hexdigest(),
                        "bytes": len(data), "last_modified": None}
            assert log[key]["sha256"] == m["sha256"], key
            save_log(log)
            print(f"seeded  {key:<22} {len(data):>7} B  from {SEED[key]}")
            continue
        url = url_for(host, title)
        wait = DELAY - (time.monotonic() - last.get(host, 0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
                lm = resp.headers.get("Last-Modified")
        except urllib.error.HTTPError as e:
            last[host] = time.monotonic()
            print(f"MISSING {key:<22} HTTP {e.code}  {title}")
            log[key] = {"host": host, "title": title, "url": url, "origin": "fetch", "error": f"HTTP {e.code}",
                        "retrieved_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()}
            save_log(log)
            continue
        last[host] = time.monotonic()
        p.write_bytes(data)
        log[key] = {"host": host, "title": title, "url": url, "origin": "fetch",
                    "retrieved_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
                    "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "last_modified": lm}
        save_log(log)
        print(f"fetched {key:<22} {len(data):>7} B  {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
