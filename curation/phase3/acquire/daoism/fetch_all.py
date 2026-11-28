"""Download (or confirm in cache) every file the daoism build uses.

Run:  python3 -I curation/phase3/acquire/daoism/fetch_all.py
Cached files are never re-downloaded (see fetch.py).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch import fetch, ws_html, ws_raw  # noqa: E402

ST = "https://archive.sacred-texts.com/"

ZHUANGZI_CHAPTERS = ("逍遙遊 齊物論 養生主 人間世 德充符 大宗師 應帝王 駢拇 馬蹄 胠篋 在宥 天地 天道 天運 刻意 "
                     "繕性 秋水 至樂 達生 山木 田子方 知北遊 庚桑楚 徐無鬼 則陽 外物 寓言 讓王 盜跖 說劍 漁父 "
                     "列禦寇 天下").split()
assert len(ZHUANGZI_CHAPTERS) == 33

CN_NUM = "一 二 三 四 五 六 七 八 九 十".split()


def cn(n: int) -> str:
    """1..99 -> 一 .. 九十九 (as used in Wikisource subpage titles 卷一 … 卷三十五)."""
    if n <= 10:
        return CN_NUM[n - 1]
    t, u = divmod(n, 10)
    return ("" if t == 1 else CN_NUM[t - 1]) + "十" + (CN_NUM[u - 1] if u else "")


ZHUSHU_JUAN = [f"卷{cn(i)}" for i in range(1, 36)]

ZH_PAGES = (["道德經", "道德經 (王弼本)", "老子道徳經 (四庫全書本)",
             "老子河上公章句", "老子河上公章句/上", "老子河上公章句/德經",
             "莊子"] + [f"莊子/{c}" for c in ZHUANGZI_CHAPTERS] +
            ["南華真經註疏"] + [f"南華真經註疏/{j}" for j in ZHUSHU_JUAN] +
            ["太上感應篇", "文昌帝君陰騭文", "太微仙君功過格", "了凡四訓"])

SBE39 = [f"tao/sbe39/sbe39{n:03d}.htm" for n in [0, 1, 2] + list(range(8, 89)) + list(range(122, 139))]
SBE40 = [f"tao/sbe40/sbe40{n:02d}.htm" for n in [0, 1] + list(range(2, 19))]
YCW = [f"tao/ycw/ycw{n:02d}.htm" for n in (0, 1, 3)]
ST_PAGES = ["tao/index.htm", "tao/sbe39/index.htm", "tao/sbe40/index.htm", "tao/ycw/index.htm",
            "cnote.htm", "tos.htm"] + SBE39 + SBE40 + YCW


def main() -> None:
    for t in ZH_PAGES:
        for f in (ws_raw, ws_html):
            p = f("zh", t)
            print(f"{p.stat().st_size:>9}  zh {f.__name__} {t}")
    for rel in ST_PAGES:
        p = fetch(ST + rel, "sacred-texts/" + rel)
        print(f"{p.stat().st_size:>9}  {rel}")
    p = fetch("https://gutenberg.pglaf.org/2/1/216/216.txt", "gutenberg/216.txt")
    print(f"{p.stat().st_size:>9}  gutenberg/216.txt")


if __name__ == "__main__":
    main()
