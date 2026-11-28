"""Bodhicaryāvatāra, Sanskrit: GRETIL TEI file sa_zAntideva-bodhicaryAvatAra-alt.xml
(Digital Sanskrit Buddhist Canon input of P. L. Vaidya's edition, Darbhanga 1960).

The body is read in document order as text (tags removed, entities decoded); every verse ends with
the marker '// SBca_<chapter>.<verse> //'.  A verse is the text between two markers, so the three
verses whose first half the file puts in a <p> (4.37, 6.126, 8.124) are read correctly.  The
double daṇḍa '//' that ends the verse is kept; the reference 'SBca_x.y //' is apparatus and is
dropped.  Verses are numbered by position inside each chapter (the file's marker after 6.82 reads
'SBca_6.86'; by position, and in Mahoney's GRETIL input, it is 6.83).

Non-verse paragraphs:
  * chapter headings ('1 Bodhicittānuśaṃso nāma prathamaḥ paricchedaḥ /') -> segment context;
  * the opening title 'Śāntidevaviracitaḥ bodhicaryāvatāraḥ /' -> work metadata only;
  * the invocation '|| om namo buddhāya ||' -> kept as line 1.0;
  * chapter colophons that name Prajñākaramati's Pañjikā ('iti prajñākaramativiracitāyāṃ
    bodhicaryāvatārapañjikāyāṃ …') belong to the commentary from which the verses were
    extracted, not to the root text -> excluded (7 colophons, chapters 1–7 and 9);
  * root-text colophons (chapter 8, chapter 10, and the final '|| samāpto 'yaṃ …') -> kept as the
    chapter's last line ('8.colophon', '10.colophon', '10.end').
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read, ws  # noqa: E402

GRETIL = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/"
URL = GRETIL + "sa_zAntideva-bodhicaryAvatAra-alt.xml"
URL_MAHONEY = GRETIL + "sa_zAntideva-bodhicaryAvatAra.xml"

MARK = re.compile(r"//\s*SBca_(\d+)\.(\d+)\s*//")


def _paragraph_texts(body: str) -> list[tuple[str, str]]:
    """[(kind, text)] in document order; kind 'p' for <p> blocks, 'v' for verse material."""
    out = []
    for m in re.finditer(r"<(p|lg|l)>(.*?)</\1>", body, flags=re.S):
        kind = m.group(1)
        inner = m.group(2)
        if kind == "p" and "<l>" in inner:     # malformed verse: first half in <p>, second in <l>
            out.append(("v", inner))
            continue
        out.append(("p" if kind == "p" else "v", inner))
    return out


def parse() -> dict:
    xml = read(URL)
    body = xml[xml.index("<body>"):xml.index("</body>")]
    # flatten to a token stream: verse text and paragraph markers
    chapters: dict[int, dict] = {}
    current_ch = 0
    pending = ""            # verse text accumulated since the last marker
    excluded: list[str] = []
    order_issues: list[str] = []
    invocation = None
    title = None
    for kind, inner in _paragraph_texts(body):
        txt = ws(html.unescape(re.sub(r"<[^>]+>", " ", inner)))
        if kind == "p" and not MARK.search(txt):
            if pending.strip():
                # half verse in a <p> without marker (8.124): keep accumulating
                pass
            m = re.match(r"^(\d+)\s+(.*paricched.*)$", txt)
            if m:
                current_ch = int(m.group(1))
                chapters[current_ch] = {"heading": m.group(2).rstrip(" /").strip(), "verses": [],
                                        "colophons": []}
                continue
            if txt.startswith("iti prajñākaramativiracitāyāṃ"):
                excluded.append(txt)
                continue
            if "om namo buddhāya" in txt:
                invocation = txt
                continue
            if txt.startswith("Śāntidevaviracitaḥ"):
                title = txt
                continue
            if "bodhicaryāvatāre" in txt or "samāpto" in txt:
                chapters[current_ch]["colophons"].append(txt)
                continue
            # anything else is the first half of a verse
            pending += " " + txt
            continue
        # verse material: may contain one marker at the end
        pos = 0
        for m in MARK.finditer(txt):
            piece = (pending + " " + txt[pos:m.start()]).strip()
            ch, n = int(m.group(1)), int(m.group(2))
            verses = chapters[current_ch]["verses"]
            expect = len(verses) + 1
            if ch != current_ch or n != expect:
                order_issues.append(f"marker SBca_{ch}.{n} at position {current_ch}.{expect}")
            verses.append(ws(piece) + " //")
            pending = ""
            pos = m.end()
        rest = txt[pos:].strip()
        if rest:
            pending += " " + rest
    if pending.strip():
        raise ValueError("unterminated verse text at end: " + pending[:80])
    return {"chapters": chapters, "excluded_colophons": excluded, "order_issues": order_issues,
            "invocation": invocation, "title": title}


if __name__ == "__main__":
    d = parse()
    for c, v in d["chapters"].items():
        print(c, len(v["verses"]), v["heading"], v["colophons"])
    print(d["order_issues"])
    print(len(d["excluded_colophons"]), d["invocation"], d["title"])
