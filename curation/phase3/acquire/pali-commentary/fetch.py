#!/usr/bin/env python3
"""Download (once) every raw source used by the pali-commentary group into
.cache/sources/pali-commentary/.  Idempotent: anything already cached is never
fetched again.  Run from the repository root:

    python3 -I curation/phase3/acquire/pali-commentary/fetch.py

Sources
  1. VRI Chaṭṭha Saṅgāyana Tipiṭaka, romanised XML (GitHub mirror
     VipassanaTech/tipitaka-xml), blobless sparse clone of the book files used.
  2. SuttaCentral bilara-data (branch `published`), blobless sparse clone of the
     Mahāsaṅgīti reference tables and a few root files.  Used ONLY to map CSCD
     paragraph numbers to SuttaCentral uids and to check Milindapañha structure;
     no bilara text goes into a segment.
  3. T. W. Rhys Davids, The Questions of King Milinda (SBE 35, 36), static pages
     of the Internet Sacred Text Archive (archive.sacred-texts.com).
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "pali-commentary"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"

TIPITAKA_REPO = "https://github.com/VipassanaTech/tipitaka-xml.git"
TIPITAKA_COMMIT = "69228f330f92af92fa3995609d73ac952c1a1586"
# commentary books, the Visuddhimagga, Dvemātikā/Kaṅkhāvitaraṇī, Milindapañha,
# plus the mūla books whose paragraph numbers the commentaries refer to
TIPITAKA_FILES = """
s0101a.att s0102a.att s0103a.att s0201a.att s0202a.att s0203a.att
s0301a.att s0302a.att s0303a.att s0304a.att s0305a.att
s0401a.att s0402a.att s0403a.att s0404a.att s0501a.att s0502a.att s0505a.att
vin04t.nrf e0101n.mul s0518m.nrf
s0101m.mul s0102m.mul s0103m.mul s0201m.mul s0202m.mul s0203m.mul
s0301m.mul s0302m.mul s0303m.mul s0304m.mul s0305m.mul
s0401m.mul s0402m1.mul s0402m2.mul s0402m3.mul s0403m1.mul s0403m2.mul s0403m3.mul
s0404m1.mul s0404m2.mul s0404m3.mul s0404m4.mul s0501m.mul s0502m.mul s0505m.mul
vin01m.mul vin02m1.mul
""".split()
TIPITAKA_EXTRA = ["/README.md", "/README.txt", "/tipitaka.org/romn/tree.json",
                  "/tipitaka.org/*.html", "/tipitaka.org/footer.ssi", "/documentation/Readme.md"]

BILARA_REPO = "https://github.com/suttacentral/bilara-data.git"
BILARA_COMMIT = "b8defc2a2297f07c69afd71f38226c4b6e4de461"
BILARA_PATHS = ["/LICENSE.md", "/README.md", "/reference/pli/ms/sutta/", "/reference/pli/ms/vinaya/",
                "/root/pli/ms/sutta/dn/", "/root/pli/ms/sutta/mn/",
                "/root/pli/ms/sutta/sn/", "/root/pli/ms/sutta/an/", "/root/pli/ms/sutta/kn/kp/",
                "/root/pli/ms/sutta/kn/snp/", "/root/pli/ms/sutta/kn/dhp/", "/root/pli/ms/sutta/kn/mil/",
                "/root/pli/ms/vinaya/pli-tv-bu-pm_root-pli-ms.json",
                "/root/pli/ms/vinaya/pli-tv-bi-pm_root-pli-ms.json"]

SACRED = "https://archive.sacred-texts.com/bud/"
SACRED_PAGES = ([f"sbe35/sbe35{i:02d}.htm" for i in range(0, 18)] + ["sbe35/index.htm"] +
                [f"sbe36/sbe36{i:02d}.htm" for i in range(0, 17)] + ["sbe36/index.htm"])


def git(*args: str, cwd: Path | None = None) -> None:
    subprocess.run(["git", "-c", f"http.userAgent={UA}", *args], cwd=cwd, check=True,
                   env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})


def sparse_clone(repo: str, dest: Path, branch: str, commit: str, patterns: list[str]) -> None:
    if not dest.exists():
        git("clone", "--depth", "1", "--filter=blob:none", "--sparse", "--branch", branch, repo, str(dest))
    head = subprocess.run(["git", "-C", str(dest), "rev-parse", "HEAD"], capture_output=True,
                          text=True, check=True).stdout.strip()
    if head != commit:
        print(f"WARNING {dest.name}: HEAD {head} != pinned {commit}; build.py records the cached HEAD",
              file=sys.stderr)
    git("sparse-checkout", "set", "--no-cone", *patterns, cwd=dest)


def fetch(url: str, path: Path) -> None:
    if path.exists() and path.stat().st_size > 0:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:  # noqa: S310 (fixed https URLs)
        data = resp.read()
    path.write_bytes(data)
    print("fetched", url, len(data))
    time.sleep(1.5)


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    sparse_clone(TIPITAKA_REPO, CACHE / "tipitaka-xml", "main", TIPITAKA_COMMIT,
                 TIPITAKA_EXTRA + [f"/romn/{f}.xml" for f in TIPITAKA_FILES])
    sparse_clone(BILARA_REPO, CACHE / "bilara-data", "published", BILARA_COMMIT, BILARA_PATHS)
    for page in SACRED_PAGES:
        fetch(SACRED + page, CACHE / "sacred-texts" / page)


if __name__ == "__main__":
    main()
