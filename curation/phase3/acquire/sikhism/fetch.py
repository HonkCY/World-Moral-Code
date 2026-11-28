"""Polite, caching downloader for the `sikhism` acquisition group (World Moral Code, phase 3).

Every response is stored under .cache/sources/sikhism/ and never downloaded again.  Requests to
the same host are spaced >= 1.5 s apart; the User-Agent identifies the project generically and
no personal information is sent.  robots.txt of every host was fetched first (cached as
robots__<host>.txt); none disallows the paths used.

Usage (from the repository root):
    python3 -I curation/phase3/acquire/sikhism/fetch.py            # fetch everything build.py needs
    python3 -I curation/phase3/acquire/sikhism/fetch.py URL NAME    # fetch one URL into the cache

The Shabad OS database is not downloaded file by file: `shabados_checkout()` makes a blobless,
depth-1 git clone of the pinned commit and checks out (sparse) only the files used.
"""

from __future__ import annotations

import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "sikhism"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = 1.5
_last: dict[str, float] = {}

WB = "https://web.archive.org/web/"
SGPC_EN = [("section_one.html", "20150101165035"), ("section_three_chap_four.htm", "20150105075545"),
           ("section_three_chap_five.html", "20150101174620"), ("section_three_chap_eight.html", "20150105075530"),
           ("section_four.html", "20150101191344"), ("section_four_chap_eleven.html", "20150101191354"),
           ("section_five.html", "20150105075535"), ("section_six.html", "20150105075219")]

WS_TITLES = "|".join(f"Page:The Sikh Religion, its gurus, sacred writings and authors Vol 1.djvu/{i}"
                     for i in range(289, 316))
WS_URL = ("https://en.wikisource.org/w/api.php?" + urllib.parse.urlencode(
    {"action": "query", "prop": "revisions|proofread", "rvprop": "content|ids|timestamp", "rvslots": "main",
     "titles": WS_TITLES, "format": "json", "formatversion": "2"}))

# name in cache -> URL.  Text sources first, then sources used only for comparison/verification.
DOWNLOADS: dict[str, str] = {
    # --- Sikh Rehat Maryada: SGPC Punjabi PDF (current official) and English web edition
    "sgpc__Sikh_Rehat_Maryada_Punjabi__2026-06.pdf":
        "https://sgpc.net/storage/2026/06/%E0%A8%B8%E0%A8%96_%E0%A8%B0%E0%A8%B9%E0%A8%A4_"
        "%E0%A8%AE%E0%A8%B0%E0%A8%AF%E0%A8%A6_%E0%A8%AA%E0%A8%9C%E0%A8%AC.pdf",
    "sgpc__Sikh_Rehat_Maryada_English__2026-06.pdf":
        "https://sgpc.net/storage/2026/06/Sikh_Rehat_Maryada_English.pdf",
    "wayback__sgpc__sikhism__code_of_conduct.html__20150101191359":
        WB + "20150101191359id_/http://www.sgpc.net/sikhism/code_of_conduct.html",
    "wayback__sgpc__sikhism__introduction.html__20150101191426":
        WB + "20150101191426id_/http://www.sgpc.net/sikhism/introduction.html",
    **{f"wayback__sgpc__rehat_maryada__{p}__{ts}": f"{WB}{ts}id_/http://www.sgpc.net/rehat_maryada/{p}"
       for p, ts in SGPC_EN},
    "wayback__sgpc__disclamier.html__20150121004712":
        WB + "20150121004712id_/http://www.sgpc.net:80/disclamier.html",
    "wayback__sgpc__sikh-rehat-maryada-in-english__20261030230827.html":
        WB + "20261030230827id_/https://sgpc.net/sikh-rehat-maryada-in-english/",
    "wayback__sgpc__sikh-rehat-maryada-in-punjabi__20251025060431.html":
        WB + "20251025060431id_/https://sgpc.net/sikh-rehat-maryada-in-punjabi/",
    # comparison mirrors of the English version
    **{f"mirror__sikhmissionarysociety__chapter{i}.html":
       f"https://www.sikhmissionarysociety.org/sms/smspublications/rehatmaryada/chapter{i}.html" for i in range(1, 7)},
    **{f"mirror__sikhs.org__reht{i}.htm": f"https://www.sikhs.org/reht{i}.htm" for i in range(1, 7)},
    # --- Macauliffe, The Sikh Religion
    "enwikisource__macauliffe_vol1_pages_289-315.json": WS_URL,
    "ia__thesikhreligion01macauoft__metadata.json": "https://archive.org/metadata/thesikhreligion01macauoft",
    "ia__thesikhreligion01macauoft_djvu.txt":
        "https://archive.org/download/thesikhreligion01macauoft/thesikhreligion01macauoft_djvu.txt",
    "ia__thesikhreligio203macauoft__metadata.json": "https://archive.org/metadata/thesikhreligio203macauoft",
    "ia__thesikhreligio203macauoft_abbyy.gz":
        "https://archive.org/download/thesikhreligio203macauoft/thesikhreligio203macauoft_abbyy.gz",
    "ia__thesikhreligio203macauoft_djvu.txt":
        "https://archive.org/download/thesikhreligio203macauoft/thesikhreligio203macauoft_djvu.txt",
    "ia__sikhreligionitsg015799mbp__metadata.json": "https://archive.org/metadata/sikhreligionitsg015799mbp",
    "ia__sikhreligionitsg015799mbp_djvu.txt":
        "https://archive.org/download/sikhreligionitsg015799mbp/sikhreligionitsg015799mbp_djvu.txt",
    "ia__sikhreligionitsg03unse__metadata.json": "https://archive.org/metadata/sikhreligionitsg03unse",
    "ia__sikhreligionitsg03unse_djvu.txt":
        "https://archive.org/download/sikhreligionitsg03unse/sikhreligionitsg03unse_djvu.txt",
    "ia__thesikhreligio203macauoft__page_n221_w900.jpg":
        "https://archive.org/download/thesikhreligio203macauoft/page/n221_w900.jpg",
    "ia__thesikhreligio203macauoft__page_n237_w900.jpg":
        "https://archive.org/download/thesikhreligio203macauoft/page/n237_w900.jpg",
    "ia__thesikhreligion01macauoft__page_n305_w900.jpg":
        "https://archive.org/download/thesikhreligion01macauoft/page/n305_w900.jpg",
    # sacred-texts transcription of the Japji (comparison only; pp. 210-211 are missing there)
    "sacredtexts-archive__skh__tsr1__tsr100.htm": "https://archive.sacred-texts.com/skh/tsr1/tsr100.htm",
    "sacredtexts-archive__skh__tsr1__tsr121.htm": "https://archive.sacred-texts.com/skh/tsr1/tsr121.htm",
    # Shabad OS licence statements (the data itself comes from the git checkout below)
    "shabados-mono@d0f2ef368aed__database_README.md":
        "https://raw.githubusercontent.com/shabados/shabados/d0f2ef368aed7337adb7eecd116cb87733aeb2c5/database/README.md",
    "shabados-mono@d0f2ef368aed__database_LICENSE.md":
        "https://raw.githubusercontent.com/shabados/shabados/d0f2ef368aed7337adb7eecd116cb87733aeb2c5/database/LICENSE.md",
}

SHABADOS_REPO = "https://github.com/shabados/shabados.git"
SHABADOS_COMMIT = "d0f2ef368aed7337adb7eecd116cb87733aeb2c5"
SHABADOS_DIR = CACHE / "shabados-mono"
BANIS = ["JAPJ", "SKMI"]


def fetch(url: str, name: str, *, accept: str = "*/*") -> Path:
    """Download url into CACHE/name unless it is already cached; return the path."""
    path = CACHE / name
    if path.exists() and path.stat().st_size > 0:
        return path
    host = urllib.parse.urlsplit(url).netloc
    wait = MIN_GAP - (time.monotonic() - _last.get(host, 0.0))
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = resp.read()
    finally:
        _last[host] = time.monotonic()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    tmp.write_bytes(data)
    tmp.rename(path)
    print(f"fetched {url} -> {path.relative_to(ROOT)} ({len(data)} bytes)", file=sys.stderr)
    return path


def _git(*args: str) -> None:
    subprocess.run(["git", "-c", f"http.userAgent={UA}", "-C", str(SHABADOS_DIR), *args], check=True)


def shabados_checkout() -> None:
    """Blobless depth-1 clone of the pinned commit; sparse checkout of the bani lists, the line
    files they reference and the licence/README files (git fetches the blobs in one batch)."""
    if (SHABADOS_DIR / "database" / "collections" / "banis" / "SKMI.toml").exists():
        return
    SHABADOS_DIR.mkdir(parents=True, exist_ok=True)
    if not (SHABADOS_DIR / ".git").exists():
        subprocess.run(["git", "init", "-q", str(SHABADOS_DIR)], check=True)
        _git("remote", "add", "origin", SHABADOS_REPO)
        _git("config", "core.sparseCheckout", "true")
        _git("config", "extensions.partialClone", "origin")
    _git("fetch", "--depth=1", "--filter=blob:none", "origin", SHABADOS_COMMIT)
    base = ["/database/LICENSE.md", "/database/README.md", "/database/docs/collections.md",
            "/database/retired-ids.toml", "/database/collections/sources/SGGS.toml",
            "/database/collections/assets/SSA2.toml", "/database/collections/$schemas/lines.json"]
    base += [f"/database/collections/banis/{b}.toml" for b in BANIS]
    (SHABADOS_DIR / ".git" / "info").mkdir(parents=True, exist_ok=True)
    (SHABADOS_DIR / ".git" / "info" / "sparse-checkout").write_text("\n".join(base) + "\n")
    _git("-c", "core.sparseCheckoutCone=false", "checkout", "-q", "FETCH_HEAD")
    ids = []
    for b in BANIS:
        d = tomllib.loads((SHABADOS_DIR / "database" / "collections" / "banis" / f"{b}.toml").read_text())
        ids += [lid for sec in d["sections"] for lid in sec["lines"]]
    paths = base + [f"/database/collections/lines/{i[0]}/{i[:2]}/{i}.toml" for i in ids]
    (SHABADOS_DIR / ".git" / "info" / "sparse-checkout").write_text("\n".join(paths) + "\n")
    _git("-c", "core.sparseCheckoutCone=false", "checkout", "-q", "FETCH_HEAD")


def fetch_all() -> None:
    failed = []
    for name, url in DOWNLOADS.items():
        try:
            fetch(url, name)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:  # keep going, report at the end
            failed.append((name, url, repr(exc)))
    shabados_checkout()
    for name, url, err in failed:
        print(f"FAILED {name} {url}: {err}", file=sys.stderr)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(fetch(sys.argv[1], sys.argv[2]))
    else:
        fetch_all()
