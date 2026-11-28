#!/usr/bin/env python3
"""Polite, caching downloader for the `jainism` acquisition group (World Moral Code, phase 3).

Everything is stored under .cache/sources/jainism/ and is never downloaded twice.
Requests to the same host are spaced >= 2 s apart (Wikimedia: 4 s); one User-Agent; no
personal data is sent.  robots.txt of every host was checked on 2026-11-19:

  * archive.sacred-texts.com  Internet Sacred Text Archive (robots.txt allows /jai/; only tooling
                              paths and *.zip/*.json/... are disallowed)
  * archive.org               metadata API + OCR text (djvu.txt) of public-domain scans
  * sa.wikisource.org         MediaWiki API (Sanskrit Wikisource)
  * gretil.sub.uni-goettingen.de  only fetched as licence evidence for the Prakrit texts that
                              were NOT used (see the report); no robots.txt (HTTP 404)
  * web.archive.org           one archived page (licence evidence for the GRETIL Prakrit files)

Usage (from the repository root):
    python3 -I curation/phase3/acquire/jainism/fetch.py          # fetch everything build.py needs
    python3 -I curation/phase3/acquire/jainism/fetch.py --list   # cache status only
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
CACHE = ROOT / ".cache" / "sources" / "jainism"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = {"default": 2.0, "sa.wikisource.org": 4.0}
_last: dict[str, float] = {}

SACRED = "https://archive.sacred-texts.com/"
IA = "https://archive.org/"
WS_API = "https://sa.wikisource.org/w/api.php"
GRETIL = "https://gretil.sub.uni-goettingen.de/"

# ---------------------------------------------------------------- sacred-texts (Jacobi, SBE 22/45)
SBE22_ACARANGA = [f"jai/sbe22/sbe22{i:02d}.htm" for i in range(3, 81)]      # Book I 1.1 .. Book II 16
SBE22_SAMACARI = ["jai/sbe22/sbe2291.htm"]                                     # Kalpa Sutra: Rules for Yatis
SBE45_UTTARA = [f"jai/sbe45/sbe45{i:02d}.htm" for i in range(3, 39)]          # Lectures 1..36
SBE45_SUTRA = [f"jai/sbe45/sbe45{i:02d}.htm" for i in range(39, 72)]          # Book 1 L1 .. Book 2 L7
SACRED_PAGES = (["robots.txt", "cnote.htm", "jai/index.htm",
                 "jai/sbe22/index.htm", "jai/sbe22/sbe2200.htm", "jai/sbe22/sbe2201.htm",
                 "jai/sbe45/index.htm", "jai/sbe45/sbe4500.htm", "jai/sbe45/sbe4501.htm"]
                + SBE22_ACARANGA + SBE22_SAMACARI + SBE45_UTTARA + SBE45_SUTRA)

# ---------------------------------------------------------------- archive.org OCR witnesses
# J. L. Jaini, Tattvarthadhigama Sutra (Sacred Books of the Jainas II, Arrah 1920): two
# Digital Library of India scans of the same printed edition.
IA_TS = [("in.ernet.dli.2015.287470", "2015.287470.The-Sacred_djvu.txt"),
         ("in.ernet.dli.2015.484769", "2015.484769.The-sacred_djvu.txt")]
# C. R. Jain, The Ratna Karanda Sravakachara or The Householder's Dharma (Arrah 1917):
# five scans of the 1917 printing.
IA_RKS = [("in.ernet.dli.2015.536053", "2015.536053.ratna-karanda-sravakachara_djvu.txt"),
          ("in.ernet.dli.2015.283669", "2015.283669.The-Ratna_djvu.txt"),
          ("in.ernet.dli.2015.49811", "2015.49811.The-Ratna-Karanda-Sravakachara_djvu.txt"),
          ("in.ernet.dli.2015.36754", "2015.36754.The-Ratna-Karanda-Sravakachara_djvu.txt"),
          ("TheRatnaKarandaSravakachara", "The Ratna-Karanda-Sravakachara_djvu.txt")]

# Vijay K. Jain (ed.), Vikalp Printers, Dehradun: born-digital PDFs uploaded to archive.org by the
# publisher (uploader vikalp_printers@rediffmail.com); each book carries a "Non-Copyright" notice.
IA_VKJ = [("Tattvartha18CompleteWeb", "Tattvartha-18-complete-web.pdf"),
          ("www.vikalpprinters.com", "Ratnakarandaka-F-with cover.pdf")]

# ---------------------------------------------------------------- Sanskrit Wikisource
WS_TS_TITLES = ["तत्त्वार्थसूत्रम्"] + [f"तत्त्वार्थसूत्रम्/{c}" for c in (
    "प्रथमोऽध्यायः", "द्वितीयोऽध्यायः", "तृतीयोऽध्यायः", "चतुर्थोऽध्यायः", "पञ्चमोऽध्यायः",
    "षष्ठोऽध्यायः", "सप्तमोऽध्यायः", "अष्टमोऽध्यायः", "नवमोऽध्यायः", "दशमोऽध्यायः")]

# ---------------------------------------------------------------- licence evidence (not used as text)
EVIDENCE = [
    (GRETIL + "gretil/2_prakrt/ayarangu.htm", "gretil/2_prakrt/ayarangu.htm"),
    (GRETIL + "gretil/2_prakrt/suyagadu.htm", "gretil/2_prakrt/suyagadu.htm"),
    (GRETIL + "gretil/2_prakrt/uttaraju.htm", "gretil/2_prakrt/uttaraju.htm"),
    (GRETIL + "gretil/2_prakrt/dasaveyu.htm", "gretil/2_prakrt/dasaveyu.htm"),
    ("http://web.archive.org/web/20090921215103/http://www.sendai-ct.ac.jp:80/~ousaka/",
     "web.archive.org/ousaka-20090921.htm"),
]


def cache_path(url: str) -> Path:
    u = urllib.parse.urlsplit(url)
    host = {"archive.sacred-texts.com": "sacred-texts", "archive.org": "archive-org"}.get(u.netloc, u.netloc)
    path = urllib.parse.unquote(u.path.lstrip("/")) or "index.html"
    if u.netloc == "archive.org" and path.startswith("download/"):
        path = path[len("download/"):]
    if u.netloc == "archive.org" and path.startswith("metadata/"):
        path = path[len("metadata/"):] + "/_metadata.json"
    return CACHE / host / path


def fetch(url: str, path: Path | None = None, params: dict | None = None) -> Path:
    """Download url (GET, optional query params) into its cache path unless cached; return the path."""
    path = path or cache_path(url)
    if path.exists() and path.stat().st_size > 0:
        return path
    full = url + ("?" + urllib.parse.urlencode(params) if params else "")
    host = urllib.parse.urlsplit(url).netloc
    gap = MIN_GAP.get(host, MIN_GAP["default"])
    data = b""
    for attempt in range(5):
        wait = gap - (time.monotonic() - _last.get(host, 0.0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(full, headers={"User-Agent": UA})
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
    print(f"  fetched {full[:120]} -> {path.relative_to(ROOT)} ({len(data)} bytes)", file=sys.stderr)
    return path


def ws_path() -> Path:
    return CACHE / "sa-wikisource" / "tattvarthasutram.json"


def ws_params() -> dict:
    return {"action": "query", "prop": "revisions|info", "rvprop": "content|ids|timestamp",
            "rvslots": "main", "titles": "|".join(WS_TS_TITLES), "format": "json",
            "formatversion": "2", "inprop": "url"}


def all_jobs() -> list[tuple[str, Path, dict | None]]:
    jobs: list[tuple[str, Path, dict | None]] = []
    for p in SACRED_PAGES:
        jobs.append((SACRED + p, cache_path(SACRED + p), None))
    for ident, name in IA_TS + IA_RKS + IA_VKJ:
        for u in (f"{IA}metadata/{ident}", f"{IA}download/{ident}/{urllib.parse.quote(name)}"):
            jobs.append((u, cache_path(u), None))
    jobs.append((WS_API, ws_path(), ws_params()))
    for url, rel in EVIDENCE:
        jobs.append((url, CACHE / rel, None))
    return jobs


def main(argv: list[str]) -> int:
    jobs = all_jobs()
    if "--list" in argv:
        missing = [u for u, p, _ in jobs if not p.exists()]
        print(f"{len(jobs) - len(missing)}/{len(jobs)} cached")
        for u in missing:
            print("missing", u)
        return 0
    for url, path, params in jobs:
        fetch(url, path, params)
    # sanity: the Wikisource answer must contain every requested page
    ws = json.loads(ws_path().read_text(encoding="utf-8"))
    got = {p["title"] for p in ws["query"]["pages"] if "revisions" in p}
    missing = [t for t in WS_TS_TITLES if t not in got]
    if missing:
        print("Wikisource pages missing:", missing, file=sys.stderr)
        return 1
    print(f"all {len(jobs)} items cached under {CACHE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
