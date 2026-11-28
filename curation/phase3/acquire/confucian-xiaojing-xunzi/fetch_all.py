"""Download (or confirm in cache) every file the build of group confucian-xiaojing-xunzi uses.

Run from anywhere:  python3 -I curation/phase3/acquire/confucian-xiaojing-xunzi/fetch_all.py
Cached files are never re-downloaded (see fetch.py).  Wikimedia pages are read through
/wiki/<title>?action=raw (allowed by the sites' robots.txt, which disallows /w/ and /api/).
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch import fetch  # noqa: E402

ZH = "https://zh.wikisource.org/wiki/"
EN = "https://en.wikisource.org/wiki/"

XUNZI_CHAPTERS = ("勸學篇 修身篇 不苟篇 榮辱篇 非相篇 非十二子篇 仲尼篇 儒效篇 王制篇 富國篇 王霸篇 "
                  "君道篇 臣道篇 致士篇 議兵篇 彊國篇 天論篇 正論篇 禮論篇 樂論篇 解蔽篇 正名篇 性惡篇 "
                  "君子篇 成相篇 賦篇 大略篇 宥坐篇 子道篇 法行篇 哀公篇 堯問篇").split()
SBE3_PAGES = range(499, 523)          # djvu pages of SBE vol. 3 holding the Hsiao King text (pp. 465-488)
DUBS_ITEM = "in.ernet.dli.2015.103953"
DUBS_ITEM2 = "in.ernet.dli.2015.280269"


def q(title: str) -> str:
    return urllib.parse.quote(title.replace(" ", "_"))


def manifest() -> list[tuple[str, str]]:
    m: list[tuple[str, str]] = []
    # --- Xiaojing (zh.wikisource)
    m.append((ZH + q("御注孝經") + "?action=raw", "zhws/xiaojing/yuzhu-xiaojing.wiki"))
    m.append((ZH + q("御注孝經"), "zhws/html/yuzhu-xiaojing.html"))
    m.append((ZH + q("今文孝經") + "?action=raw", "zhws/xiaojing/jinwen-xiaojing.wiki"))
    m.append((ZH + q("今文孝經"), "zhws/html/jinwen-xiaojing.html"))
    # --- Legge, SBE 3 (en.wikisource Page: namespace)
    for n in SBE3_PAGES:
        title = f"Page:Sacred Books of the East - Volume 3.djvu/{n}"
        m.append((EN + q(title) + "?action=raw", f"enws/sbe3-pages/{n:04d}.wiki"))
        m.append((EN + q(title), f"enws/html/sbe3-page-{n:04d}.html"))
    m.append((EN + q("Index:Sacred Books of the East - Volume 3.djvu") + "?action=raw", "enws/index-sbe3.wiki"))
    # --- Xunzi (zh.wikisource, main version)
    m.append((ZH + q("荀子") + "?action=raw", "zhws/xunzi.wiki"))
    for i, t in enumerate(XUNZI_CHAPTERS, 1):
        m.append((ZH + q("荀子/" + t) + "?action=raw", f"zhws/xunzi/{i:02d}-{t}.wiki"))
        m.append((ZH + q("荀子/" + t), f"zhws/html/xunzi/{i:02d}-{t}.html"))
    # --- Xunzi, Siku quanshu transcription (completeness check; Yang Liang's notes for the
    #     chapters whose main transcription has none)
    m.append((ZH + q("荀子 (四庫全書本)") + "?action=raw", "zhws/xunzi-skqs.wiki"))
    for i in range(1, 21):
        m.append((ZH + q(f"荀子 (四庫全書本)/卷{i:02d}") + "?action=raw", f"zhws/xunzi-skqs/{i:02d}.wiki"))
        m.append((ZH + q(f"荀子 (四庫全書本)/卷{i:02d}"), f"zhws/html/xunzi-skqs/{i:02d}.html"))
    m.append((ZH + "Module:SKchar?action=raw", "zhws/templates/Module-SKchar.lua"))
    # --- Dubs 1928 (archive.org, Digital Library of India scan, ABBYY OCR)
    m.append((f"https://archive.org/metadata/{DUBS_ITEM}", f"archive/meta-{DUBS_ITEM}.json"))
    m.append((f"https://archive.org/download/{DUBS_ITEM}/2015.103953.Works-Of-Hsuntze_djvu.xml",
              "archive/dubs-dli-103953_djvu.xml"))
    m.append((f"https://archive.org/download/{DUBS_ITEM}/2015.103953.Works-Of-Hsuntze_djvu.txt",
              "archive/dubs-dli-103953_djvu.txt"))
    m.append((f"https://archive.org/download/{DUBS_ITEM}/2015.103953.Works-Of-Hsuntze_abbyy.gz",
              "archive/dubs-dli-103953_abbyy.gz"))
    # second, independent scan of the same printing (used page by page where its OCR is better)
    m.append((f"https://archive.org/metadata/{DUBS_ITEM2}", f"archive/meta-{DUBS_ITEM2}.json"))
    m.append((f"https://archive.org/download/{DUBS_ITEM2}/2015.280269.Hsuntze-Works_abbyy.gz",
              "archive/dubs-dli-280269_abbyy.gz"))
    return m


if __name__ == "__main__":
    for url, rel in manifest():
        p = fetch(url, rel)
        print(f"{p.stat().st_size:>9}  {rel}")
