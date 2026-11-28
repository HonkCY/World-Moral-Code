"""Arabic Wikisource text of Riyāḍ al-Ṣāliḥīn, parsed into numbered ḥadīth.

Used only as a second witness: to confirm the ḥadīth numbering of the OpenITI base text, to find
passages the OpenITI text lacks (lacunae), and to check that a HadeethEnc translation does not
contain material absent from al-Nawawī's text.  Nothing from Wikisource is written into a segment
except, in segment notes, the wording of an OpenITI lacuna (attributed to Wikisource).

Known defects of the Wikisource text (handled here): ḥadīth 90 is missing (an editor's note on
the page asks for it to be added) and its ḥadīth 89 fuses the beginning of 89 with the end of 90;
443 is printed twice (identical paragraph); 521, 1638 and 1654 are misprinted as 520, 1635 and
1651.
"""

from __future__ import annotations

import glob
import json
import re
from pathlib import Path

import fetch as F
import wikitext as W

HADITH = re.compile(r"^\s*([0-9٠-٩]+)\s*[-ـ–—]\s*")
EDITOR_NOTE = "الرجاء اضافة الحديث رقم 90 فقد تم تجاوزه"
UNRELIABLE = {89: "fuses the beginning of ḥadīth 89 with the end of ḥadīth 90", 90: "missing"}


def load_pages() -> dict[str, dict]:
    pages = {}
    for f in sorted(glob.glob(str(F.WS / "content-??.json"))):
        for p in json.loads(Path(f).read_text(encoding="utf-8"))["query"]["pages"]:
            if "revisions" in p:
                r = p["revisions"][0]
                pages[p["title"]] = {"revid": r["revid"], "timestamp": r["timestamp"],
                                     "text": r["slots"]["main"]["content"]}
    return pages


def page_order(pages: dict[str, dict]) -> list[str]:
    idx = pages[F.RIYAD_INDEX_TEMPLATE]["text"]
    order = []
    for t, _ in re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", idx):
        t = t.strip()
        if t.startswith(F.RIYAD + "/") and t != F.RIYAD + "/الفهرس" and t not in order:
            order.append(t)
    return order


def hadith() -> tuple[dict[int, str], dict]:
    """({number: text}, info).  Text = the ḥadīth paragraph and the paragraphs after it up to the
    next ḥadīth or the end of the page (so it may include the heading/verses of a following bāb
    printed on the same page)."""
    pages = load_pages()
    out: dict[int, str] = {}
    info = {"pages": 0, "revisions": {}, "fixes": [], "duplicates_dropped": []}
    prev = 0
    for title in page_order(pages):
        info["pages"] += 1
        info["revisions"][title] = pages[title]["revid"]
        body = W.strip_markup(W.expand_templates(pages[title]["text"]))
        cur = None
        for para in (W.norm_ws(x) for x in body.split("\n")):
            if not para or para == EDITOR_NOTE:
                continue
            m = HADITH.match(para)
            if m:
                printed = int(m.group(1).translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")))
                text = para[m.end():]
                n = printed
                if printed == prev and out.get(prev) == text:
                    info["duplicates_dropped"].append(printed)
                    cur = None
                    continue
                if printed <= prev:
                    n = prev + 1
                    info["fixes"].append({"printed": printed, "assigned": n})
                out[n] = text
                cur = n
                prev = n
            elif cur is not None:
                out[cur] += " " + para
    return out, info
