"""Download (once) every file that build.py reads, into .cache/sources/christian-interpretation/.
Polite: User-Agent cekb-corpus-fetcher/0.3, >= 1.2 s between requests to a host (10.5 s for ccel.org,
per its robots.txt crawl delay); nothing is re-downloaded once cached."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fetch import CACHE, get  # noqa: E402

IA = "https://archive.org/download/{0}/{0}_djvu.txt"
BOC = "https://bookofconcord.org/small-catechism/{0}/"
BOC_PAGES = ["preface", "ten-commandments", "the-creed", "the-lords-prayer", "the-sacrament-of-holy-baptism",
             "how-christians-confess", "the-sacrament-of-the-altar", "daily-prayers", "table-of-duties"]
IA_ITEMS = ["selectlibraryofn10auguuoft", "aselectlibrary10unknuoft", "saintchrysostomh0000john",
            "worksofrevjohnwe05wesluoft", "worksofreverendj05wesl", "worksofreverendj0005wesl",
            "worksofrevjohnwe0005john", "theworksofwesley05wesluoft",
            "catechismofcounc0000jose", "catechismofcounc0000pope", "catechismofcounc0000cath"]

FILES = [
    ("https://raw.githubusercontent.com/textcreationpartnership/A80320/master/A80320.xml", "tcp/A80320.xml"),
    ("https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/master/data/tlg1311/tlg001/"
     "tlg1311.tlg001.1st1K-grc1.xml", "first1k/tlg1311.tlg001.1st1K-grc1.xml"),
    ("https://ccel.org/ccel/s/schaff/anf07.xml", "ccel/anf07.xml"),
    ("https://ccel.org/ccel/s/schaff/creeds3.xml", "ccel/creeds3.xml"),
    ("https://ccel.org/ccel/s/schaff/npnf110.xml", "ccel/npnf110.xml"),
    ("https://gutenberg.pglaf.org/1/8/7/5/18755/18755-8.zip", "gutenberg/18755-8.zip"),
] + [(BOC.format(p), f"boc/sc-{p}.html") for p in BOC_PAGES] + [(IA.format(i), f"ia/{i}_djvu.txt") for i in IA_ITEMS]


def main() -> None:
    for url, name in FILES:
        data = get(url, name)
        print(f"{len(data):>10}  {name}")
    # the Gutenberg text is distributed as a zip archive
    z = CACHE / "gutenberg" / "18755-8.zip"
    out = CACHE / "gutenberg" / "18755" / "18755-8.txt"
    if not out.exists():
        with zipfile.ZipFile(z) as zf:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(zf.read("18755-8.txt"))
    print("ok")


if __name__ == "__main__":
    main()
