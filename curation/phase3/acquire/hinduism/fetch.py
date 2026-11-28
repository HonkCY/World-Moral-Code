#!/usr/bin/env python3
"""Polite, caching downloader for the `hinduism` acquisition group (World Moral Code, phase 3).

Everything is stored under .cache/sources/hinduism/ and is never downloaded twice.
Requests to the same host are spaced >= 2 s apart; one User-Agent; no personal data is sent.

Hosts used (robots.txt checked 2026-11-19):
  * gretil.sub.uni-goettingen.de   GRETIL (no robots.txt: HTTP 404, i.e. no restriction)
  * archive.sacred-texts.com       static pages of the Internet Sacred Text Archive
                                   (robots.txt allows everything except tooling/dev paths)
  * archive.org                    scans/OCR of J. H. Woods, The Yoga-System of Patañjali (1914)

Usage (from the repository root):
    python3 -I curation/phase3/acquire/hinduism/fetch.py          # fetch everything build.py needs
    python3 -I curation/phase3/acquire/hinduism/fetch.py --list   # cache status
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
CACHE = ROOT / ".cache" / "sources" / "hinduism"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = 2.0
_last: dict[str, float] = {}

GRETIL = "https://gretil.sub.uni-goettingen.de/"
SACRED = "https://archive.sacred-texts.com/"
IA = "https://archive.org/"

# GRETIL files (path below GRETIL root).
GRETIL_FILES = [
    "gretil.html",                                                        # catalogue (input credits)
    "gretil/1_sanskr/2_epic/mbh/ext/bhgce__u.htm",                        # Bhagavadgītā (MBh CE extract)
    "gretil/1_sanskr/2_epic/mbh/mbh_05_u.htm",                            # MBh book 5 (Udyogaparvan)
    "gretil/1_sanskr/2_epic/mbh/mbh_06_u.htm",                            # MBh book 6 (BhG = 6.23-40)
    "gretil/corpustei/sa_manusmRti.xml",
    "gretil/corpustei/sa_ApastambadharmasUtra.xml",
    "gretil/corpustei/sa_gautama-dharmasUtra.xml",
    "gretil/corpustei/sa_pataJjali-yogasUtra-with-bhASya.xml",
    "gretil/corpustei/sa_pataJjali-yogasUtra.xml",
    "gretil/corpustei/sa_taittirIyopaniSad-zaMkarabhASya.xml",
    "gretil/corpustei/sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml",
    "gretil/corpustei/sa_bRhadAraNyakopaniSadkANva-recension-comm.xml",
]

# archive.sacred-texts.com pages (path below the site root).
SACRED_PAGES: list[str] = ["robots.txt"]
# K. T. Telang, The Bhagavadgîtâ (SBE 8, 1882): title, contents, introduction, chapters I-XVIII
SACRED_PAGES += ["hin/sbe08/index.htm"] + [f"hin/sbe08/sbe08{i:02d}.htm" for i in range(0, 21)]
# G. Bühler, The Laws of Manu (SBE 25, 1886): chapters I-XII
SACRED_PAGES += ["hin/manu.htm"] + [f"hin/manu/manu{i:02d}.htm" for i in range(1, 13)]
# G. Bühler, The Sacred Laws of the Âryas I: Âpastamba and Gautama (SBE 2, 1879)
SACRED_PAGES += ["hin/sbe02/index.htm", "hin/sbe02/errata.htm"] + [f"hin/sbe02/sbe02{i:02d}.htm" for i in range(0, 93)]
# F. Max Müller, The Upanishads I (SBE 1, 1879): title, contents, introduction to the Vâgasaneyi-samhitâ-up., Îsâ
SACRED_PAGES += ["hin/sbe01/index.htm", "hin/sbe01/sbe01000.htm", "hin/sbe01/sbe01001.htm",
                 "hin/sbe01/sbe01021.htm", "hin/sbe01/sbe01243.htm"]
# F. Max Müller, The Upanishads II (SBE 15, 1884): Taittirîyaka (I,1-III,10), Brihadâranyaka V,1-15
SACRED_PAGES += ["hin/sbe15/index.htm", "hin/sbe15/sbe15000.htm", "hin/sbe15/sbe15001.htm",
                 "hin/sbe15/sbe15005.htm", "hin/sbe15/sbe15006.htm"]
SACRED_PAGES += [f"hin/sbe15/sbe15{i:03d}.htm" for i in range(22, 53)]
SACRED_PAGES += [f"hin/sbe15/sbe15{i:03d}.htm" for i in range(78, 95)]
# K. M. Ganguli, The Mahabharata, Udyoga Parva: sections XXXII-XLI (Prajâgara Parva = XXXIII-XL)
SACRED_PAGES += ["hin/m05/index.htm", "hin/m05/m05000.htm"] + [f"hin/m05/m05{i:03d}.htm" for i in range(32, 42)]

# archive.org items (identifier, file name).
IA_FILES = [
    ("yogasystemofpata00wooduoft", "yogasystemofpata00wooduoft_djvu.txt"),
    ("yogasystemofpata00wooduoft", "yogasystemofpata00wooduoft_abbyy.gz"),
]

# Licence / provenance pages (evidence for the source records).
EXTRA = [
    "https://archive.sacred-texts.com/cnote.htm",
    "https://archive.sacred-texts.com/faq.htm",
    "https://archive.sacred-texts.com/tos.htm",
    "http://bombay.indology.info/mahabharata/statement.html",
    "http://bombay.indology.info/",
]


def cache_path(url: str) -> Path:
    u = urllib.parse.urlsplit(url)
    host = {"gretil.sub.uni-goettingen.de": "gretil", "archive.sacred-texts.com": "sacred-texts",
            "archive.org": "archive-org"}.get(u.netloc, u.netloc)
    path = u.path.lstrip("/") or "index.html"
    if u.netloc == "archive.org" and path.startswith("download/"):
        path = path[len("download/"):]
    if u.netloc == "archive.org" and path.startswith("metadata/"):
        path = path[len("metadata/"):] + "/_metadata.json"
    return CACHE / host / path


def fetch(url: str, path: Path | None = None, missing_ok: bool = False) -> Path | None:
    """Download url into its cache path unless cached; return the path (None for a 404 if missing_ok)."""
    path = path or cache_path(url)
    if path.exists() and path.stat().st_size > 0:
        return path
    miss = path.with_name(path.name + ".404")
    if miss.exists():
        return None
    host = urllib.parse.urlsplit(url).netloc
    for attempt in range(5):
        wait = MIN_GAP - (time.monotonic() - _last.get(host, 0.0))
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                data = resp.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404 and missing_ok:
                miss.parent.mkdir(parents=True, exist_ok=True)
                miss.write_text("404\n")
                return None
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
    print(f"  fetched {url} -> {path.relative_to(ROOT)} ({len(data)} bytes)", file=sys.stderr)
    return path


def all_urls() -> list[tuple[str, bool]]:
    out = [(GRETIL + p, False) for p in GRETIL_FILES]
    out += [(SACRED + p, True) for p in SACRED_PAGES]
    for ident, name in IA_FILES:
        out.append((f"{IA}metadata/{ident}", False))
        out.append((f"{IA}download/{ident}/{name}", False))
    out += [(u, False) for u in EXTRA]
    return out


def main(argv: list[str]) -> int:
    if "--list" in argv:
        for url, _ in all_urls():
            p = cache_path(url)
            state = "ok " if p.exists() else ("404" if p.with_name(p.name + ".404").exists() else "-- ")
            print(state, url)
        return 0
    for url, missing_ok in all_urls():
        fetch(url, missing_ok=missing_ok)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
