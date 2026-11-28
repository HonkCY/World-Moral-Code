"""Download (or confirm in cache) every file the mohism-legalism build uses.

Run:  python3 -I curation/phase3/acquire/mohism-legalism/fetch_all.py
Cached files are never re-downloaded (see fetch.py).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch import fetch, ws_html, ws_raw  # noqa: E402
from chapters import HANFEI_CHAPTERS, MOZI_CHAPTERS  # noqa: E402

MEI_ITEM = "in.ernet.dli.2015.283868"
MEI_FILES = {
    "2015.283868.The-Works_djvu.txt": "archive/mei-dli-283868_djvu.txt",
    "2015.283868.The-Works_abbyy.gz": "archive/mei-dli-283868_abbyy.gz",
}


def zh_pages() -> list[str]:
    pages = ["墨子", "韓非子"]
    pages += [f"墨子/{t}" for (_n, t, _status) in MOZI_CHAPTERS]
    pages += [f"韓非子/{t}" for (_n, t, _status) in HANFEI_CHAPTERS]
    return pages


# Siku quanshu transcriptions, used only for the completeness check (verify.py)
SKQS_MOZI_JUAN = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13]
SKQS_HANFEI_JUAN = list(range(1, 21))


def skqs_pages() -> list[str]:
    pages = ["墨子 (四庫全書本)", "韓非子 (四庫全書本)"]
    pages += [f"墨子 (四庫全書本)/卷{j:02d}" for j in SKQS_MOZI_JUAN]
    pages += [f"韓非子 (四庫全書本)/卷{j:02d}" for j in SKQS_HANFEI_JUAN]
    return pages


def main() -> None:
    for t in zh_pages():
        for f in (ws_raw, ws_html):
            p = f("zh", t)
            print(f"{p.stat().st_size:>9}  zh {f.__name__} {t}")
    for t in skqs_pages():
        for f in (ws_raw, ws_html):
            p = f("zh", t)
            print(f"{p.stat().st_size:>9}  zh {f.__name__} {t}")
    p = fetch(f"https://archive.org/metadata/{MEI_ITEM}", f"archive/meta-{MEI_ITEM}.json")
    print(f"{p.stat().st_size:>9}  {p.name}")
    for name, rel in MEI_FILES.items():
        p = fetch(f"https://archive.org/download/{MEI_ITEM}/{name}", rel)
        print(f"{p.stat().st_size:>9}  {rel}")


if __name__ == "__main__":
    main()
