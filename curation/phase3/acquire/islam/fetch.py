"""Polite, caching downloader for the `islam` acquisition group (World Moral Code, phase 3).

Everything is stored under .cache/sources/islam/ and never downloaded twice.  Requests to the
same host are spaced >= 1.5 s apart; User-Agent "cekb-corpus-fetcher/0.3 (personal
non-commercial research)"; bulk endpoints are preferred (one file per Qur'an text/translation,
one CSV per HadeethEnc language, 50 pages per MediaWiki API request).

Sources
  tanzil.net            Qur'an text (Uthmani, XML) + Pickthall translation (en.pickthall) + terms pages.
                        robots.txt (fetched 2026-11-19) disallows /res/ -> the metadata file
                        quran-data.xml (rukūʿ boundaries), which lives under /res/, is taken from
                        the Internet Archive's capture of its official URL instead of tanzil.net.
  github.com/OpenITI    al-Nawawī, Riyāḍ al-Ṣāliḥīn and al-Arbaʿūn al-Nawawiyya (OpenITI mARkdown, primary
                        versions), pinned to one commit of the OpenITI/0700AH repository; the corpus
                        licence is read from the OpenITI release record on Zenodo.
  ar.wikisource.org     al-Nawawī, Riyāḍ al-Ṣāliḥīn (one page per bāb) and al-Arbaʿūn al-Nawawiyya:
                        downloaded for comparison / cross-checking only (verify.py).
  hadeethenc.com        HadeethEnc bulk CSV exports (Arabic text + English / Chinese translations).

Usage (from the repository root):
    python3 -I curation/phase3/acquire/islam/fetch.py
"""

from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "islam"
UA = "cekb-corpus-fetcher/0.3 (personal non-commercial research)"
MIN_GAP = 1.5
_last: dict[str, float] = {}

# ------------------------------------------------------------------ Tanzil
TANZIL = CACHE / "tanzil"
# Download-form defaults for the Uthmani text (pause marks, sajdah signs, tatweel below
# superscript alef: checked; rub-el-hizb signs and "sequential tanweens": unchecked).
QURAN_PARAMS = [("marks", "true"), ("sajdah", "true"), ("tatweel", "true"),
                ("quranType", "uthmani"), ("outType", "xml"), ("agree", "true")]
QURAN_URL = "https://tanzil.net/pub/download/index.php?" + urllib.parse.urlencode(QURAN_PARAMS)
QURAN_TXT_URL = "https://tanzil.net/pub/download/index.php?" + urllib.parse.urlencode(
    [(k, "txt-2" if k == "outType" else v) for k, v in QURAN_PARAMS])
PICKTHALL_XML_URL = "https://tanzil.net/trans/?transID=en.pickthall&type=xml"
PICKTHALL_TXT_URL = "https://tanzil.net/trans/?transID=en.pickthall&type=txt-2"
QURAN_DATA_OFFICIAL = "https://tanzil.net/res/text/metadata/quran-data.xml"
QURAN_DATA_WAYBACK = "https://web.archive.org/web/20260419033345id_/https://tanzil.net/res/text/metadata/quran-data.xml"

TANZIL_FILES = {
    "robots.txt": "https://tanzil.net/robots.txt",
    "download.html": "https://tanzil.net/download/",
    "trans.html": "https://tanzil.net/trans/",
    "docs-Text_License.html": "https://tanzil.net/docs/Text_License",
    "docs-Text_License.raw.txt": "https://tanzil.net/docs/_export/raw/text_license",
    "docs-Quran_Text_Types.raw.txt": "https://tanzil.net/docs/_export/raw/quran_text_types",
    "docs-quran_metadata.raw.txt": "https://tanzil.net/docs/_export/raw/quran_metadata",
    "trans-log-en.pickthall.html": "https://tanzil.net/trans/log/en.pickthall",
    "quran-uthmani.xml": QURAN_URL,
    "quran-uthmani.txt": QURAN_TXT_URL,
    "en.pickthall.xml": PICKTHALL_XML_URL,
    "en.pickthall.txt": PICKTHALL_TXT_URL,
    "quran-data.xml": QURAN_DATA_WAYBACK,
}

# ------------------------------------------------------------- Wikisource
WS = CACHE / "wikisource"
WS_API = "https://ar.wikisource.org/w/api.php"
RIYAD = "رياض الصالحين"
NAWAWI40 = "الأربعون النووية"
RIYAD_INDEX_TEMPLATE = "قالب:رياض الصالحين/الفهرس"
# templates whose definitions are kept as evidence of how they render
WS_TEMPLATES = ["قالب:ص", "قالب:صل", "قالب:رياض الصالحين", RIYAD_INDEX_TEMPLATE]
# formatting templates that occur inside the Riyāḍ pages (kept as evidence that they carry no text)
WS_FORMAT_TEMPLATES = ["قالب:نثر", "قالب:فتح التشكيل", "قالب:فتح التشكيل 2", "قالب:غلق التشكيل",
                       "قالب:أبيات", "قالب:ترويسة1", "قالب:مركزية", "قالب:TextQuality"]

# ---------------------------------------------------------------- OpenITI
OPENITI = CACHE / "openiti"
OPENITI_COMMIT = "6dca5e250b9e4405b93c4a5e73cfffdef5d7fef7"   # latest commit touching both files (2025-11-27)
_OI_RAW = f"https://raw.githubusercontent.com/OpenITI/0700AH/{OPENITI_COMMIT}/data/0676Nawawi"
_OI_API = "https://api.github.com/repos/OpenITI/0700AH/commits?per_page=5&path=data/0676Nawawi"
OPENITI_FILES = {
    "0676Nawawi.RiyadSalihin.Shamela0012014-ara1.mARkdown":
        f"{_OI_RAW}/0676Nawawi.RiyadSalihin/0676Nawawi.RiyadSalihin.Shamela0012014-ara1.mARkdown",
    "0676Nawawi.RiyadSalihin.Shamela0012014-ara1.yml":
        f"{_OI_RAW}/0676Nawawi.RiyadSalihin/0676Nawawi.RiyadSalihin.Shamela0012014-ara1.yml",
    "0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.mARkdown":
        f"{_OI_RAW}/0676Nawawi.ArbacunaNawawiyya/0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.mARkdown",
    "0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.yml":
        f"{_OI_RAW}/0676Nawawi.ArbacunaNawawiyya/0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.yml",
    # evidence: commit history of the two text files and the corpus licence (Zenodo record search)
    "commits-riyad.json": f"{_OI_API}/0676Nawawi.RiyadSalihin/0676Nawawi.RiyadSalihin.Shamela0012014-ara1.mARkdown",
    "commits-arbacun.json": f"{_OI_API}/0676Nawawi.ArbacunaNawawiyya/0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.mARkdown",
    "zenodo-search.json": "https://zenodo.org/api/records?" + urllib.parse.urlencode(
        {"q": 'title:"OpenITI" AND title:"corpus"', "size": "10", "sort": "mostrecent"}),
    "zenodo-17767721.json": "https://zenodo.org/api/records/17767721",
}

# ------------------------------------------------------------- HadeethEnc
HE = CACHE / "hadeethenc"
HE_VERSION = "v1.25.0"
HE_LANGS = ["en", "zh"]


def he_csv_url(lang: str) -> str:
    return f"https://hadeethenc.com/en/browse/download/{lang}/csv"


def he_csv_path(lang: str) -> Path:
    return HE / f"HadeethEnc.com_{lang}.csv"


# ---------------------------------------------------------------- helpers
def _wait(host: str) -> None:
    wait = MIN_GAP - (time.monotonic() - _last.get(host, 0.0))
    if wait > 0:
        time.sleep(wait)


def fetch(url: str, path: Path, log: bool = True, post: dict | None = None) -> Path:
    """Download url (POSTing `post` as a form if given) into path unless already cached;
    record the request and the final URL next to it."""
    if path.exists() and path.stat().st_size > 0:
        return path
    host = urllib.parse.urlsplit(url).netloc
    _wait(host)
    body = urllib.parse.urlencode(post).encode("utf-8") if post is not None else None
    req = urllib.request.Request(url, data=body, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = resp.read()
            final = resp.geturl()
            headers = dict(resp.headers.items())
    finally:
        _last[host] = time.monotonic()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    tmp.write_bytes(data)
    tmp.rename(path)
    meta = {"url": url, "post": post, "final_url": final, "retrieved": time.strftime("%Y-%m-%d"),
            "bytes": len(data), "headers": {k: v for k, v in headers.items()
                                            if k.lower() in ("content-type", "last-modified", "etag",
                                                             "content-disposition", "content-length")}}
    path.with_name(path.name + ".meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1),
                                                         encoding="utf-8")
    if log:
        print(f"fetched {url} -> {path.relative_to(ROOT)} ({len(data)} bytes)", file=sys.stderr)
    return path


def ws_api(params: dict, path: Path) -> dict:
    """MediaWiki API query, sent as POST (50 Arabic titles do not fit in a GET URL)."""
    fetch(WS_API, path, post={**params, "format": "json", "formatversion": "2"})
    return json.loads(path.read_text(encoding="utf-8"))


def ws_safe(title: str) -> str:
    return urllib.parse.quote(title.replace(" ", "_"), safe="")


# ------------------------------------------------------------------ tasks
def fetch_tanzil() -> None:
    for name, url in TANZIL_FILES.items():
        fetch(url, TANZIL / name)


def riyad_titles() -> list[str]:
    d = ws_api({"action": "query", "list": "allpages", "apprefix": RIYAD + "/", "apnamespace": "0",
                "aplimit": "max"}, WS / "allpages-riyad.json")
    assert "continue" not in d, "allpages listing is paginated; extend fetch.py"
    return [RIYAD] + [p["title"] for p in d["query"]["allpages"]]


def fetch_wikisource() -> None:
    titles = riyad_titles() + [NAWAWI40] + WS_TEMPLATES
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        ws_api({"action": "query", "prop": "revisions", "rvprop": "content|ids|timestamp",
                "rvslots": "main", "titles": "|".join(batch)}, WS / f"content-{i // 50:02d}.json")
    ws_api({"action": "query", "prop": "revisions", "rvprop": "content|ids|timestamp",
            "rvslots": "main", "titles": "|".join(WS_FORMAT_TEMPLATES)}, WS / "templates-format.json")
    # one rendered page, to keep the licence statement printed in the page footer
    fetch("https://ar.wikisource.org/wiki/" + ws_safe(RIYAD), WS / "rendered-riyad-main.html")
    fetch("https://ar.wikisource.org/wiki/" + ws_safe(NAWAWI40) + "?action=info", WS / "info-nawawi40.html")
    fetch("https://ar.wikisource.org/wiki/" + ws_safe(RIYAD) + "?action=info", WS / "info-riyad.html")


def fetch_openiti() -> None:
    for name, url in OPENITI_FILES.items():
        fetch(url, OPENITI / name)


def fetch_hadeethenc() -> None:
    for lang in HE_LANGS:
        fetch(he_csv_url(lang), he_csv_path(lang))
    fetch("https://hadeethenc.com/robots.txt", HE / "robots.txt")
    fetch("https://hadeethenc.com/en/home", HE / "home-en.html")   # contains the Terms and Policies


if __name__ == "__main__":
    fetch_tanzil()
    fetch_openiti()
    fetch_wikisource()
    fetch_hadeethenc()
