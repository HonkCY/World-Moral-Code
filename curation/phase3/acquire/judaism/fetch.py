"""Polite, caching downloader for the `judaism` acquisition group (World Moral Code, phase 3).

Every response is stored under .cache/sources/judaism/ and never downloaded again.
Requests to the same host are spaced >= 1.5 s apart.  Only public API endpoints of
sefaria.org are used (robots.txt, fetched 2026-11-19, disallows only /activity/, /login, /register).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/judaism/fetch.py           # fetch everything build.py needs
    python3 -I curation/phase3/acquire/judaism/fetch.py URL NAME   # fetch one URL into the cache
"""

from __future__ import annotations

import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "judaism"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
API = "https://www.sefaria.org/api"
MIN_GAP = 1.5
_last: dict[str, float] = {}

# Sefaria index titles of the five works of this group.
INDEXES = {
    "avot": "Pirkei Avot",
    "mt-deot": "Mishneh Torah, Human Dispositions",
    "mt-teshuvah": "Mishneh Torah, Repentance",
    "mt-matnot-aniyim": "Mishneh Torah, Gifts to the Poor",
    "sefer-hamitzvot": "Sefer HaMitzvot",
}

SHM_POS = "Sefer HaMitzvot, Positive Commandments"
SHM_NEG = "Sefer HaMitzvot, Negative Commandments"

TOUGER = "Mishneh Torah, trans. by Eliyahu Touger. Jerusalem, Moznaim Pub. c1986-c2007"
HYAMSON = "The Mishneh Torah by Maimonides. trans. by Moses Hyamson, 1937-1949"
GLAZER = "Mishnah Torah, Yod ha-hazakah, trans. by Simon Glazer, 1927"
SOLOWEYCZIK = "Yad-Hachazakah, edited by Elias Soloweyczik; London, 1863"
MESZLER = "Gifts for the Poor, Trans. by Joseph B. Meszler, Williamsburg, Virginia, 2003"
COMMUNITY = "Sefaria Community Translation"
NATAF = "Sefaria Edition 2021, Translated by Rabbi Francis Nataf"

# (ref, language, versionTitle): every version that was downloaded and compared.  Which of them
# are used is decided in build.py (licence + completeness); the others stay in the cache as
# evidence for the comparison recorded in the report.
DOWNLOADS = [
    ("Pirkei Avot", "he", "Torat Emet 357"),
    ("Pirkei Avot", "he", "Mishnah, ed. Romm, Vilna 1913"),
    ("Pirkei Avot", "en", "Mishnah Yomit by Dr. Joshua Kulp"),
    ("Pirkei Avot", "en", "The Saying of the Jewish Fathers: Gorfinkle 1913"),
    ("Pirkei Avot", "en", COMMUNITY),
    ("Pirkei Avot", "en", "Open Mishnah"),
    ("Pirkei Avot", "en", "The Mishna with Obadiah Bartenura by Rabbi Shraga Silverstein"),
]
for _idx in ("Mishneh Torah, Human Dispositions", "Mishneh Torah, Repentance"):
    DOWNLOADS += [(_idx, "he", "Torat Emet 363"), (_idx, "en", HYAMSON), (_idx, "en", GLAZER),
                  (_idx, "en", SOLOWEYCZIK), (_idx, "en", TOUGER), (_idx, "en", COMMUNITY)]
DOWNLOADS += [
    ("Mishneh Torah, Gifts to the Poor", "he", "Torat Emet 363"),
    ("Mishneh Torah, Gifts to the Poor", "en", MESZLER),
    ("Mishneh Torah, Gifts to the Poor", "en", TOUGER),
    ("Mishneh Torah, Gifts to the Poor", "en", COMMUNITY),
]
for _node in (SHM_POS, SHM_NEG):
    DOWNLOADS += [(_node, "he", "Sefer HaMitzvot, Warsaw 1883"), (_node, "en", NATAF), (_node, "en", COMMUNITY)]

_API_LANG = {"he": "hebrew", "en": "english"}


def cache_name(*parts: str) -> str:
    raw = "__".join(parts)
    return urllib.parse.quote(raw.replace(" ", "_"), safe="._-,()")


def q(s: str) -> str:
    return urllib.parse.quote(s, safe="")


def versions_url(index: str) -> str:
    return f"{API}/texts/versions/{q(index)}"


def index_url(index: str) -> str:
    return f"{API}/v2/raw/index/{q(index)}"


def versions_path(index: str) -> Path:
    return CACHE / (cache_name("versions", index) + ".json")


def index_path(index: str) -> Path:
    return CACHE / (cache_name("index", index) + ".json")


def text_url(tref: str, lang: str, version_title: str) -> str:
    """Sefaria v3 texts API: one named version of a ref (whole book / node for a book-level ref).
    The default return format is kept (raw markup); build.py does the documented cleaning."""
    return f"{API}/v3/texts/{q(tref)}?version={q(_API_LANG[lang] + '|' + version_title)}"


def text_path(tref: str, lang: str, version_title: str) -> Path:
    return CACHE / (cache_name("text", tref, lang, version_title) + ".json")


def fetch(url: str, path: Path) -> Path:
    """Download url into path unless it is already cached; return the path."""
    if path.exists() and path.stat().st_size > 0:
        return path
    host = urllib.parse.urlsplit(url).netloc
    wait = MIN_GAP - (time.monotonic() - _last.get(host, 0.0))
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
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


def fetch_all() -> None:
    for index in INDEXES.values():
        fetch(versions_url(index), versions_path(index))
        fetch(index_url(index), index_path(index))
    for tref, lang, vt in DOWNLOADS:
        fetch(text_url(tref, lang, vt), text_path(tref, lang, vt))


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(fetch(sys.argv[1], CACHE / sys.argv[2]))
    else:
        fetch_all()
