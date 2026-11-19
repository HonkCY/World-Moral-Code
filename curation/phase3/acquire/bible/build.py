#!/usr/bin/env python3
"""Build the Bible corpus of World Moral Code (phase 3, acquisition group "bible").

    python3 -I curation/phase3/acquire/bible/build.py          (run from the repository root)

Inputs (cached, see fetch.sh): .cache/sources/bible/
  ebible/engwebu        World English Bible Updated, USFM            -> en
  ebible/cmn-cu89t      Chinese Union Version (traditional), USFM    -> zh
  ebible/grcbrent       Brenton's Greek Septuagint + Apocrypha, USFM -> o (Deuterocanon)
  ebible/eng-Brenton    Brenton's English Septuagint (alignment aid only, no text used)
  git/morphhb           Open Scriptures Hebrew Bible (WLC)          -> o (Old Testament)
  git/SBLGNT            SBL Greek New Testament                      -> o (New Testament)
Outputs: data/corpus/sources/<id>.json, data/corpus/works/<work>.json,
         data/corpus/segments/<work>.json, curation/phase3/acquire/bible/dc_alignment.tsv

Deterministic: identical cache -> identical output.  Committed segments (git HEAD) are carried
over unchanged by cekb.corpus3.write_work (the five phase-1 Matthew segments).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import SEGMENTS, write_source, write_work  # noqa: E402
import align  # noqa: E402
import books  # noqa: E402
import sblgnt  # noqa: E402
import usfm  # noqa: E402
import wlc  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "bible"
EB = CACHE / "ebible"
GIT = CACHE / "git"
RETRIEVED = "2026-11-19"
AGENT = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/bible/build.py"

SRC_HE, SRC_NT, SRC_EN, SRC_ZH, SRC_LXX, SRC_LXXE = (
    "oshb-wlc", "sblgnt", "ebible-engwebu", "ebible-cmn-cu89t", "ebible-grcbrent", "ebible-eng-brenton")
PHASE1_MATTHEW_SOURCES = ["sblgnt-matthew", "web-matthew-5", "web-matthew-6", "web-matthew-7"]
FIXED = {"matthew": [(5, 10, 12), (5, 38, 42), (5, 43, 48), (6, 1, 4), (7, 12, 12)]}

LOG: list[str] = []

# Known places where the layers divide or order the text differently (attached as line notes).
KNOWN = {
    ("philippians", 1, 16): "WEB follows the Majority-text order of vv. 16–17; SBLGNT and CUV have the other order, so the "
                            "English of 1:16 corresponds to the Greek/Chinese of 1:17 and vice versa.",
    ("john", 7, 53): "This CUV edition prints 7:53 ('於是各人都回家去了') at the start of 8:1.",
    ("revelation", 12, 18): "SBLGNT/CUV 12:18 ('he stood on the sand of the sea'); the WEB has 'I stood on the sand of the sea' "
                            "at the start of 13:1.",
    ("isaiah", 63, 19): "Hebrew 63:19 includes 63:19b, which the English and Chinese number 64:1.",
    ("isaiah", 64, 1): "The Hebrew of this verse is the second half of Hebrew 63:19 (segment of chapter 63).",
    ("romans", 14, 24): "WEB places the doxology here (14:24–26, Majority-text position); the CUV has it at 16:25–27; SBLGNT omits it.",
    ("romans", 16, 25): "No doxology in the WEB here (see 14:24–26) or in SBLGNT; the CUV text is 16:25–27.",
    ("3-john", 1, 14): "WEB 1:14 also contains the text that SBLGNT and CUV number 1:15.",
    ("acts", 19, 40): "SBLGNT 19:40 also contains the text that the WEB and CUV number 19:41.",
    ("2-corinthians", 13, 12): "SBLGNT 13:12 contains WEB/CUV 13:12–13; SBLGNT 13:13 is on line 13:14.",
    ("1-kings", 18, 33): "Hebrew 18:34 begins inside English 18:33 and is stored on this line (VerseMap 'partial').",
    ("1-kings", 20, 2): "Hebrew 20:3 begins inside English 20:2 and is stored on this line (VerseMap 'partial').",
    ("1-kings", 22, 43): "Hebrew 22:44 is the second half of English 22:43 and is stored on this line.",
    ("psalms", 13, 5): "Hebrew 13:6 contains English 13:5–6 and is stored on this line.",
    ("nehemiah", 7, 68): "This verse is not in the Leningrad Codex (WLC); English and Chinese only.",
}


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s)


# ============================================================================ sources
def sha_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def sha_concat(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.read_bytes())
    return h.hexdigest()


def git_head(repo: Path) -> str:
    head = (repo / ".git" / "HEAD").read_text().strip()
    if head.startswith("ref: "):
        ref = head[5:]
        p = repo / ".git" / ref
        if p.exists():
            return p.read_text().strip()
        packed = (repo / ".git" / "packed-refs").read_text()
        for line in packed.splitlines():
            if line.endswith(" " + ref):
                return line.split()[0]
        raise RuntimeError(f"cannot resolve {ref} in {repo}")
    return head


def git_branch(repo: Path) -> str:
    head = (repo / ".git" / "HEAD").read_text().strip()
    return head.rsplit("/", 1)[-1] if head.startswith("ref: ") else "detached"


def build_sources() -> None:
    mh = GIT / "morphhb"
    wlc_files = sorted((mh / "wlc").glob("*.xml"))
    write_source({
        "id": SRC_HE,
        "title": "Open Scriptures Hebrew Bible (OSHB): Westminster Leningrad Codex",
        "urls": ["https://github.com/openscriptures/morphhb",
                 "https://github.com/openscriptures/morphhb/blob/master/LICENSE.md"],
        "retrieved_at": RETRIEVED,
        "version": f"openscriptures/morphhb {git_branch(mh)}@{git_head(mh)} (WLC 4.20)",
        "sha256": {"wlc/*.xml (39 books + VerseMap.xml, sorted by file name, concatenated)": sha_concat(wlc_files)},
        "edition": "Westminster Leningrad Codex 4.20 (J. Alan Groves Center), OSIS XML with lemma/morphology by the OSHB project",
        "translator": None,
        "language": "hbo",
        "license": "WLC text: public domain. OSHB lemma/morphology markup: CC BY 4.0 (markup is not used here).",
        "license_url": "https://github.com/openscriptures/morphhb/blob/master/LICENSE.md",
        "redistributable": "yes",
        "attribution": "Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb "
                       "(Westminster Leningrad Codex, public domain)",
        "notes": [
            "Licence stated in LICENSE.md and README.md of the repository: 'The text of the WLC remains in the Public Domain'; "
            "lemma and morphology data CC BY 4.0. The OSIS header of each book also records <rights>Public Domain</rights> for the WLC work.",
            "Versification: the files use the Hebrew (Masoretic) verse numbering; wlc/VerseMap.xml from the same repository maps it to "
            "the KJV numbering used by the WEB and the CUV.",
            "Text only: morpheme separators '/', notes (WLC textual notes, Qere readings, alternative accents) and markup were removed; "
            "Ketiv is kept where Ketiv and Qere differ; petuchah/setumah paragraph marks are used as structure, not text.",
        ],
    })
    sb = GIT / "SBLGNT"
    sb_files = sorted((sb / "data" / "sblgnt" / "text").glob("*.txt")) + sorted((sb / "data" / "sblgnt" / "xml").glob("*.xml"))
    write_source({
        "id": SRC_NT,
        "title": "SBL Greek New Testament (SBLGNT), LogosBible/SBLGNT on GitHub",
        "urls": ["https://github.com/LogosBible/SBLGNT", "https://sblgnt.com"],
        "retrieved_at": RETRIEVED,
        "version": f"LogosBible/SBLGNT {git_branch(sb)}@{git_head(sb)} (text version v1.2, 2023-07-10)",
        "sha256": {"data/sblgnt/text/*.txt + data/sblgnt/xml/*.xml (sorted, concatenated)": sha_concat(sb_files)},
        "edition": "SBL Greek New Testament, ed. Michael W. Holmes (2010); v1.2 adds John 7:53–8:11 in double brackets",
        "translator": None,
        "language": "grc",
        "license": "CC BY 4.0",
        "license_url": "https://github.com/LogosBible/SBLGNT/blob/master/LICENSE",
        "redistributable": "yes",
        "attribution": "SBL Greek New Testament. Copyright 2010 Society of Biblical Literature and Logos Bible Software. CC BY 4.0.",
        "notes": [
            "Licence stated in the repository README ('The SBLGNT is licensed under a Creative Commons Attribution 4.0 International License') "
            "and LICENSE file; README version history: v1.1 (2022-12-19) 'Update public version and license on github'. Earlier copies "
            "(e.g. MorphGNT, used for the phase-1 Matthew segments) still mention the older SBLGNT EULA.",
            "Verse text from data/sblgnt/text; paragraph structure from data/sblgnt/xml. Variation-unit sigla ⸀⸁⸂⸃⸄⸅ (and the digit of "
            "'⸀1', '⸀2') removed; editorial [ ] and ⟦ ⟧ kept. Elision is written with U+02BC (καθʼ) as in the source.",
            "This edition omits the verses that the critical text treats as later additions (e.g. Matt 17:21; 18:11; Acts 8:37) and has "
            "no doxology at Rom 16:25–27 (it reads 16:24); the WEB and CUV lines for those verses have no Greek.",
        ],
    })
    common_eb = "eBible.org distributes it as USFM; each zip contains copr.htm with the same statement."
    write_source({
        "id": SRC_EN,
        "title": "World English Bible Updated (WEBU), eBible.org USFM edition with Deuterocanon",
        "urls": ["https://ebible.org/Scriptures/engwebu_usfm.zip", "https://ebible.org/find/details.php?id=engwebu",
                 "https://worldenglish.bible"],
        "retrieved_at": RETRIEVED,
        "version": "eBible.org engwebu; copr.htm: 'HTML generated … 19 Nov 2026 from source files dated 19 Nov 2026'; catalog UpdateDate 2026-11-17",
        "sha256": {"engwebu_usfm.zip": sha_file(EB / "engwebu" / "engwebu_usfm.zip")},
        "edition": "World English Bible Updated: identical to the WEB 'Classic' except that it renders the divine name as LORD/GOD; "
                   "includes the Deuterocanon/Apocrypha (15 books).",
        "translator": "World English Bible project (Michael Paul Johnson and volunteers)",
        "language": "en",
        "license": "Public domain (dedicated to the public domain by its translators). 'World English Bible' is a trademark of eBible.org: "
                   "a changed text may not be called the World English Bible.",
        "license_url": "https://ebible.org/find/details.php?id=engwebu",
        "redistributable": "yes",
        "attribution": "World English Bible Updated (public domain), eBible.org",
        "notes": [
            "Licence stated on the eBible.org details page and in copr.htm inside the zip: 'The World English Bible is in the Public Domain.' "
            + common_eb,
            "Chosen instead of the Classic WEB ('Yahweh') because the Hebrew Bible is presented here primarily as Jewish scripture, "
            "where the divine name is not pronounced; the New Testament and Deuterocanon wording is the same in both editions.",
            "Cleaning: footnotes, cross references, Strong's-number word attributes and character markup removed; section headings, "
            "speaker labels and book introductions are not verse text; whitespace collapsed. No words were changed.",
        ],
    })
    write_source({
        "id": SRC_ZH,
        "title": "Chinese Union Version (traditional script), eBible.org cmn-cu89t ('新標點和合本')",
        "urls": ["https://ebible.org/Scriptures/cmn-cu89t_usfm.zip", "https://ebible.org/find/details.php?id=cmn-cu89t"],
        "retrieved_at": RETRIEVED,
        "version": "eBible.org cmn-cu89t (CHNCUV); copr.htm: 'HTML generated … 9 Nov 2026 from source files dated 9 Nov 2026'",
        "sha256": {"cmn-cu89t_usfm.zip": sha_file(EB / "cmn-cu89t" / "cmn-cu89t_usfm.zip")},
        "edition": "和合本（官話和合譯本，1919；用『上帝』的版本），eBible.org 標題為『新標點和合本』：新式標點（，。「」）並有『不致』等新標點版用字；"
                   "原版的專名號與譯者增字以 USFM \\pn、\\add 標示。",
        "translator": "Union Version translation committee (1890–1919)",
        "language": "zh-Hant",
        "license": "eBible.org: 'public domain'. The 1919 Union Version is in the public domain; the edition's title (新標點和合本) "
                   "indicates the 1988 New Punctuation revision, for which eBible.org gives no separate rights statement.",
        "license_url": "https://ebible.org/find/details.php?id=cmn-cu89t",
        "redistributable": "unclear",
        "attribution": "Chinese Union Version (1919), traditional script, eBible.org cmn-cu89t",
        "notes": [
            "Licence statement: eBible.org details page and copr.htm say 'Public Domain' and nothing else.",
            "Which text: the 1919 和合本 translation with modern punctuation. The New Punctuation edition (新標點和合本, 1988/1989) was "
            "published by the Hong Kong Bible Society; whether its punctuation/orthography revisions carry a separate copyright is not "
            "addressed by eBible.org — hence 'unclear' (personal, non-commercial use here).",
            "Cleaning: footnotes (marginal readings), parallel-passage references (\\r), \\pn and \\add markup removed (content kept); "
            "all whitespace removed (it only came from line breaks and markup). Verses merged in this edition (e.g. Gen 24:29–30) are "
            "stored once on the first verse's line with ref_zh giving the range. No Deuterocanon.",
        ],
    })
    write_source({
        "id": SRC_LXX,
        "title": "The Greek Septuagint with Apocrypha, compiled by Sir Lancelot C. L. Brenton (eBible.org grcbrent)",
        "urls": ["https://ebible.org/Scriptures/grcbrent_usfm.zip", "https://ebible.org/find/details.php?id=grcbrent"],
        "retrieved_at": RETRIEVED,
        "version": "eBible.org grcbrent (GRCBRE); copr.htm: 'HTML generated … 6 Nov 2026 from source files dated 4 Nov 2026'",
        "sha256": {"grcbrent_usfm.zip": sha_file(EB / "grcbrent" / "grcbrent_usfm.zip")},
        "edition": "Greek text of L. C. L. Brenton, The Septuagint Version of the Old Testament and Apocrypha (London: Bagster, 1844/1851), "
                   "based on Codex Vaticanus; used here only for the Deuterocanon.",
        "translator": None,
        "language": "grc",
        "license": "Public domain",
        "license_url": "https://ebible.org/find/details.php?id=grcbrent",
        "redistributable": "yes",
        "attribution": "Brenton, The Septuagint with Apocrypha (1851), Greek text; eBible.org grcbrent (public domain)",
        "notes": [
            "Licence statement: eBible.org details page and copr.htm: 'Public Domain'. Brenton died in 1862; the edition is from 1851.",
            "Verse numbering differs from the WEB Deuterocanon in places (lettered verses, Tobit 4/10/13, Sirach 30–36 transposition); "
            "Greek verses were placed on WEB lines through Brenton's English translation (same numbering as this Greek text) — see "
            "curation/phase3/acquire/bible/dc_alignment.tsv.",
            "Cleaning: USFM markup removed, whitespace collapsed.",
        ],
    })
    write_source({
        "id": SRC_LXXE,
        "title": "Brenton's English Septuagint translation (eBible.org eng-Brenton) — alignment aid only",
        "urls": ["https://ebible.org/Scriptures/eng-Brenton_usfm.zip", "https://ebible.org/find/details.php?id=eng-Brenton"],
        "retrieved_at": RETRIEVED,
        "version": "eBible.org eng-Brenton",
        "sha256": {"eng-Brenton_usfm.zip": sha_file(EB / "eng-Brenton" / "eng-Brenton_usfm.zip")},
        "edition": "L. C. L. Brenton, The Septuagint Version … with an English Translation (1851)",
        "translator": "Lancelot Charles Lee Brenton",
        "language": "en",
        "license": "Public domain (eBible.org catalog: 'public domain')",
        "license_url": "https://ebible.org/find/details.php?id=eng-Brenton",
        "redistributable": "yes",
        "attribution": "Brenton, The Septuagint with Apocrypha: English translation (1851), eBible.org",
        "notes": ["No text of this edition is stored in any segment. It was used only to find which Brenton Greek verse corresponds "
                  "to which WEB verse (the WEB Deuterocanon is a modernisation of Brenton's English, and this English edition shares "
                  "the Greek edition's verse numbering)."],
    })


# ============================================================================ helpers
def nkey(num: str) -> tuple:
    m = re.match(r"(\d+)([a-z]?)", num)
    return int(m.group(1)), m.group(2)


def vrange(num: str) -> tuple[int, int]:
    a, _, b = num.partition("-")
    return int(re.match(r"\d+", a).group()), int(re.match(r"\d+", b).group()) if b else int(re.match(r"\d+", a).group())


def fmt_refs(refs: list[tuple[int, str]]) -> str:
    """[(chapter, verse-label)] -> '32:1' / '51:1–2' / '25:19, 26:1' / '4:7a'."""
    if not refs:
        return ""
    if len(refs) == 1:
        return f"{refs[0][0]}:{refs[0][1]}"
    if len({c for c, _ in refs}) == 1 and all(v.isdigit() for _, v in refs):
        nums = [int(v) for _, v in refs]
        if nums == list(range(nums[0], nums[-1] + 1)):
            return f"{refs[0][0]}:{nums[0]}–{nums[-1]}"
    return ", ".join(f"{c}:{v}" for c, v in refs)


class Line:
    __slots__ = ("c", "v", "t", "r", "ev", "tie", "notes", "arc", "para_after", "heads")

    def __init__(self, c: int, v: int):
        self.c, self.v = c, v
        self.t: dict[str, str] = {}
        self.r: dict[str, str] = {}
        self.ev = 0.0          # evidence for a break BEFORE this line
        self.tie = False       # no break allowed before this line
        self.notes: list[str] = []
        self.arc = False
        self.para_after = 0.0  # evidence for a break AFTER this line (Masoretic paragraph marks)
        self.heads: list[str] = []


class Book:
    def __init__(self):
        self.lines: dict[tuple[int, int], Line] = {}
        self.empty: list[str] = []      # "key c:v" of verse numbers present in a source without text

    def line(self, c: int, v: int) -> Line:
        ln = self.lines.get((c, v))
        if ln is None:
            ln = self.lines[(c, v)] = Line(c, v)
        return ln

    def put(self, c: int, v: int, key: str, text: str, ref: str | None = None) -> Line:
        ln = self.line(c, v)
        if key in ln.t:
            ln.t[key] += ("" if key == "zh" else " ") + text
        else:
            ln.t[key] = text
        if ref:
            ln.r[key] = ref
        return ln

    def chapters(self) -> dict[int, list[Line]]:
        out: dict[int, list[Line]] = defaultdict(list)
        for (c, v) in sorted(self.lines):
            out[c].append(self.lines[(c, v)])
        return dict(out)


# break-evidence weights (a break BEFORE a line)
W_WEB = {"s": 4.0, "ms": 4.0, "mr": 4.0, "qa": 4.0, "d": 4.0, "p": 1.5, "pi": 1.5, "pc": 1.5, "mi": 1.0, "b": 1.5,
         "m": 0.5, "li": 0.5, "sp": 1.0}
W_CUV = {"s": 2.0, "ms": 4.0, "p": 1.0, "b": 1.0, "r": 1.5}
W_WLC = {"p": 3.0, "s": 2.5}
W_SBL = 2.5
W_LXX = {"p": 1.0}


def evidence(breaks: set, weights: dict) -> float:
    if "nb" in breaks:
        return 0.0
    return sum(w for k, w in weights.items() if k in breaks)


def add_usfm(book: Book, ub: usfm.Book, key: str, weights: dict, chapter_map=None, select=None, title_key=True):
    """Put the verses of a parsed USFM book on lines.  chapter_map: {source chapter: target chapter}."""
    for c, ch in sorted(ub.chapters.items()):
        tc = chapter_map.get(c, c) if chapter_map else c
        if select is not None and tc not in select:
            continue
        if ch.title and title_key:
            ln = book.put(tc, 0, key, ch.title)
            if ch.title_from_text:
                ln.notes.append(f"{key}: line {tc}:0 is the unnumbered heading line of the chapter in the source")
        for v in ch.verses:
            a, b = vrange(v.num)
            if select is not None and select[tc] is not None and not (select[tc][0] <= a <= select[tc][1]):
                continue
            if not v.text:
                book.empty.append(f"{tc}:{v.num}")
                continue
            ln = book.put(tc, a, key, v.text, v.num if b != a else None)
            ln.ev += evidence(v.breaks, weights)
            if v.headings and key == "en":
                ln.heads += v.headings
            for x in range(a + 1, b + 1):
                book.line(tc, x).tie = True


# ============================================================================ originals
def add_wlc(book: Book, osis: str, vmap: dict, is_psalms: bool) -> dict:
    verses = wlc.parse_book(GIT / "morphhb" / "wlc" / f"{osis}.xml")
    full: dict[tuple, tuple] = {}

    def p(ref):
        _, c, v = ref.split(".")
        return int(c), int(v)
    for w, k, t in vmap.get(osis, []):
        wb, _, wpart = w.partition("!")
        kb, _, _ = k.partition("!")
        if t == "full" or wpart in ("", "a"):
            full[p(wb)] = p(kb)
    targets = defaultdict(list)
    for wref, kref in full.items():
        targets[kref].append(wref)
    place: dict[tuple, tuple] = {}
    for v in verses:
        ref = (v.chapter, v.verse)
        if ref in full:
            place[ref] = full[ref]
        elif ref in targets and targets[ref] != [ref]:
            place[ref] = (v.chapter, 0) if is_psalms else ref      # psalm superscription / merged verse
        else:
            place[ref] = ref
    if is_psalms:     # several Hebrew verses on English verse 1: all but the last are superscription
        by_target = defaultdict(list)
        for ref, tgt in place.items():
            by_target[tgt].append(ref)
        for tgt, refs in by_target.items():
            if tgt[1] == 1 and len(refs) > 1:
                for r in sorted(refs)[:-1]:
                    place[r] = (tgt[0], 0)
    groups = defaultdict(list)
    for v in verses:
        groups[place[(v.chapter, v.verse)]].append(v)
    stats = {"verses": len(verses), "moved": 0}
    for tgt, vs in groups.items():
        vs.sort(key=lambda x: (x.chapter, x.verse))
        refs = [(x.chapter, str(x.verse)) for x in vs]
        same = len(vs) == 1 and (vs[0].chapter, vs[0].verse) == tgt
        ln = book.put(tgt[0], tgt[1], "o", " ".join(x.text for x in vs), None if same else fmt_refs(refs))
        if not same:
            stats["moved"] += 1
        if sum(x.aramaic_share for x in vs) / len(vs) > 0.5:
            ln.arc = True
        last = vs[-1]
        if last.para_after:
            ln.para_after = max(ln.para_after, W_WLC[last.para_after])
    return stats


def add_sblgnt(book: Book, name: str, code: str):
    text = sblgnt.parse_text(GIT / "SBLGNT" / "data" / "sblgnt" / "text" / f"{name}.txt")
    starts = sblgnt.paragraph_starts(GIT / "SBLGNT" / "data" / "sblgnt" / "xml" / f"{name}.xml")
    remap = {("2CO", 13, 13): (13, 14)}     # NA/SBL 2 Cor 13:12–13 = KJV/WEB/CUV 13:12–14
    for (c, v), t in sorted(text.items()):
        tc, tv = remap.get((code, c, v), (c, v))
        ln = book.put(tc, tv, "o", t, None if (tc, tv) == (c, v) else f"{c}:{v}")
        if (c, v) in starts:
            ln.ev += W_SBL
    return len(text)


def dc_alignment(web_ch: list, bre_ch: list, grc_ch: list, passes: int = 1, label: str = "") -> tuple[dict, list]:
    """Map WEB verses to Brenton Greek verses via Brenton English.  Returns ({web index: [greek verses]}, rows)."""
    wv = [v for v in web_ch if v.text]
    ev = list(bre_ch)
    gk = {(v.chapter, v.num): v for v in grc_ch}
    beads, left_w, left_e = align.align_block([v.text for v in wv], [v.text for v in ev], passes,
                                              [f"{v.chapter}:{v.num}" for v in wv], [f"{v.chapter}:{v.num}" for v in ev])
    assign: dict[int, list[int]] = defaultdict(list)       # web index -> english indices
    sims: dict[int, float] = {}
    for a, b, s in beads:
        assign[a[0]] += b
        for k in a:
            sims[k] = s
        for k in a[1:]:
            assign.setdefault(k, [])
    # fill gaps between consecutive beads (monotone stretches only)
    sc = align.Scorer([v.text for v in wv], [v.text for v in ev])
    bead_pos = sorted((a[0], a[-1], b[0], b[-1]) for a, b, s in beads)
    bounds = [(-1, -1, -1, -1)] + bead_pos + [(len(wv), len(wv), len(ev), len(ev))]
    for (wa0, wa1, ea0, ea1), (wb0, wb1, eb0, eb1) in zip(bounds, bounds[1:]):
        if eb0 <= ea1:
            continue                                          # transposition boundary
        gw = [i for i in range(wa1 + 1, wb0) if i in left_w]
        ge = [j for j in range(ea1 + 1, eb0) if j in left_e]
        if not ge:
            continue
        if gw and len(gw) == len(ge):                       # same number of unmatched verses: pair them in order
            for i, j in zip(gw, ge):
                assign[i].append(j)
                left_e.remove(j)
                left_w.remove(i)
            continue
        items = ([wa1] if wa1 >= 0 else []) + gw + ([wb0] if wb0 < len(wv) else [])
        if not items:
            continue
        # monotone partition of ge into runs, one (possibly empty) run per item, maximising similarity
        n, m = len(ge), len(items)
        best = [[-1e9] * (m + 1) for _ in range(n + 1)]
        back = [[None] * (m + 1) for _ in range(n + 1)]
        best[0][0] = 0.0
        for k in range(m):
            for i in range(n + 1):
                if best[i][k] <= -1e9:
                    continue
                for j in range(i, n + 1):
                    run = set().union(*(sc.tb[ge[x]] for x in range(i, j))) if j > i else set()
                    s = sc.sim(sc.ta[items[k]], run) if run else 0.0
                    if best[i][k] + s > best[j][k + 1]:
                        best[j][k + 1] = best[i][k] + s
                        back[j][k + 1] = i
        j = n
        for k in range(m, 0, -1):
            i = back[j][k]
            if i is None:
                i = j
            for x in range(i, j):
                assign[items[k - 1]].append(ge[x])
                left_e.remove(ge[x])
            j = i
        for i in gw:
            if assign.get(i):
                left_w.remove(i)
    rows = []
    out: dict[int, list] = {}
    used_e = set()
    for i, v in enumerate(wv):
        es = sorted(set(assign.get(i, [])))
        used_e.update(es)
        gs = []
        for j in es:
            e = ev[j]
            g = gk.get((e.chapter, e.num))
            if g is not None:
                gs.append(g)
        out[id(v)] = gs
        rows.append((label, f"{v.chapter}:{v.num}", ",".join(f"{ev[j].chapter}:{ev[j].num}" for j in es),
                     f"{sims.get(i, 0.0):.2f}" if i in sims else ("gap" if es else "none")))
    # Greek verses whose English counterpart was never assigned / that have no English counterpart
    orphan = [g for g in grc_ch if not any(g is x for gs in out.values() for x in gs)]
    return out, rows, orphan


# ============================================================================ unitization
K_UNIT = 3.0


def size_pen(n: int) -> float:
    # short units are allowed when several sources agree on both boundaries (a 2-verse unit needs
    # break evidence > K_UNIT + 1.5, i.e. roughly WEB + CUV + original-language paragraph marks)
    p = {0: 3.5, 1: 3.5, 2: 1.5, 3: 1.0, 4: 0.5}.get(n, 0.0)
    if n > 12:
        p += 0.2 * (n - 12)
    if n > 15:
        p += 0.8 * (n - 15)
    if n > 25:
        p += 1.0 * (n - 25)
    return p


def unitize(lines: list[Line], char_limit: int, forced: set[int]) -> list[tuple[int, int]]:
    """Cut one chapter (list of lines) into units; returns [(start, end_exclusive)] indices.
    forced: indices before which a break is required."""
    N = len(lines)
    keys = sorted({k for ln in lines for k in ln.t})
    pref = {k: [0] for k in keys}
    for ln in lines:
        for k in keys:
            pref[k].append(pref[k][-1] + (len(ln.t[k]) + 1 if k in ln.t else 0))
    cnt = [0]
    for ln in lines:
        cnt.append(cnt[-1] + (1 if ln.v > 0 else 0))
    ev = [0.0] * (N + 1)
    for i, ln in enumerate(lines):
        if i > 0:
            ev[i] = ln.ev + lines[i - 1].para_after
    allowed = [i == 0 or not lines[i].tie for i in range(N)]
    for i in forced:
        if 0 < i < N:
            allowed[i] = True
    forced_sorted = sorted(i for i in forced if 0 < i < N)
    INF = float("inf")
    best = [INF] * (N + 1)
    back = [0] * (N + 1)
    best[0] = 0.0
    for j in range(1, N + 1):
        if j < N and not allowed[j]:
            continue
        for i in range(j - 1, -1, -1):
            if not allowed[i]:
                continue
            if any(i < f < j for f in forced_sorted):
                break
            if best[i] == INF:
                continue
            n = cnt[j] - cnt[i]
            C = max(pref[k][j] - pref[k][i] for k in keys) if keys else 0
            cost = best[i] + K_UNIT + size_pen(n) - (ev[i] if i > 0 else 0.0)
            if C > char_limit:
                cost += 0.02 * (C - char_limit)
            if cost < best[j] - 1e-9:
                best[j] = cost
                back[j] = i
    units = []
    j = N
    while j > 0:
        i = back[j]
        units.append((i, j))
        j = i
    units.reverse()
    return units


# ============================================================================ segments
def mark_orphans(chs: dict[int, list[Line]]):
    """Tie short holes of a text layer to the previous line (merged / omitted verses)."""
    for c, lines in chs.items():
        for key in {k for ln in lines for k in ln.t}:
            has = [key in ln.t for ln in lines]
            i = 0
            while i < len(lines):
                if has[i] or lines[i].v == 0:
                    i += 1
                    continue
                j = i
                while j < len(lines) and not has[j]:
                    j += 1
                if j - i <= 2 and i > 0 and (j < len(lines) or j - i == 1):
                    for x in range(i, j):
                        lines[x].tie = True
                i = j
        if lines and lines[0].v == 0 and len(lines) > 1:
            lines[1].tie = True


def make_segments(spec: dict, chs: dict[int, list[Line]], char_limit: int) -> list[dict]:
    wid = spec["wid"]
    cw = max(2, len(str(max(chs))))
    segs = []
    fixed = FIXED.get(wid, [])
    for c, lines in sorted(chs.items()):
        lines = [ln for ln in lines if ln.t]
        if not lines:
            continue
        idx = {ln.v: i for i, ln in enumerate(lines)}
        forced = set()
        for fc, a, b in fixed:
            if fc == c:
                forced.add(idx[a])
                if b + 1 in idx:
                    forced.add(idx[b + 1])
                for v in range(a + 1, b + 1):
                    lines[idx[v]].tie = True
        # selection blocks (non-contiguous verse ranges in one chapter, e.g. Esther additions)
        blocks = spec.get("blocks", {}).get(c)
        if blocks:
            for a, _b in blocks:
                forced.add(idx[a])
        units = unitize(lines, char_limit, forced)
        vmax = max(ln.v for ln in lines)
        vw = max(2, len(str(vmax)))
        for i, j in units:
            us = lines[i:j]
            nums = [ln.v for ln in us if ln.v > 0]
            v1, v2 = (nums[0], nums[-1]) if nums else (0, 0)
            sid = f"{wid}.{c:0{cw}d}.{v1:0{vw}d}" + ("" if v1 == v2 else f"-{v2:0{vw}d}")
            segs.append(build_segment(spec, c, us, sid, v1, v2))
    return segs


def build_segment(spec: dict, c: int, us: list[Line], sid: str, v1: int, v2: int) -> dict:
    wid = spec["wid"]
    has_title = any(ln.v == 0 for ln in us)
    disp_c = spec.get("display_chapter", {}).get(c, c)
    rng = f"{v1}" if v1 == v2 else f"{v1}–{v2}"
    label = f"{spec['cite']} {disp_c}:{rng}"
    label_zh = f"{spec['cite_zh']} {disp_c}:{rng}"
    if spec.get("label_suffix"):
        label += f" ({spec['label_suffix']})"
        label_zh += f"（{spec['label_suffix_zh']}）"
    if has_title:
        label += " (with superscription)" if spec["code"] in ("PSA", "PS2") else " (with heading)"
        label_zh += "（含標題）"
    loc = {"conventional": f"{spec.get('loc_abbr', spec['abbr'])} {disp_c}:{rng}"}
    if spec.get("osis"):
        loc["osis"] = f"{spec['osis']}.{c}.{v1}" + ("" if v1 == v2 else f"-{spec['osis']}.{c}.{v2}")
    keys = [k for k in ("o", "en", "zh") if any(k in ln.t for ln in us)]
    lines_out = []
    notes = []
    orefs = []
    for ln in us:
        d = {"ref": f"{disp_c}:{ln.v}"}
        for k in keys:
            if k in ln.t:
                d[k] = ln.t[k]
        for k in keys:
            if k in ln.r:
                d[f"ref_{k}"] = ln.r[k]
        if "o" in ln.t:
            orefs.append(ln.r.get("o") or f"{c}:{ln.v}")
        lines_out.append(d)
        for n in ln.notes:
            notes.append(f"{c}:{ln.v} {n}")
    meta = {}
    if "o" in keys:
        o_lines = [ln for ln in us if "o" in ln.t]
        if spec["testament"] == "ot":
            arc = [ln for ln in o_lines if ln.arc]
            lang = "arc" if len(arc) == len(o_lines) else "hbo"
            if arc and lang == "hbo":
                notes.append("Hebrew text includes Aramaic verses: " + ", ".join(f"{c}:{ln.v}" for ln in arc))
            if lang == "arc":
                notes.append("Original text of this segment is Biblical Aramaic (language code arc).")
            meta["o"] = {"role": "original", "lang": lang, "source_id": SRC_HE}
        elif spec["testament"] == "nt":
            meta["o"] = {"role": "original", "lang": "grc", "source_id": SRC_NT}
        else:
            meta["o"] = {"role": "original", "lang": "grc", "source_id": SRC_LXX}
        first, last = orefs[0], orefs[-1]
        if any(ln.r.get("o") for ln in o_lines):
            key = "hebrew" if spec["testament"] == "ot" else ("greek" if spec["testament"] == "nt" else "lxx_brenton")
            a = first.split(",")[0].split("–")[0].strip()
            b = last.split(",")[-1].strip()
            if "–" in b:
                cc = b.split(":")[0]
                b = f"{cc}:{b.split('–')[1]}"
            if a != b and a.split(":")[0] == b.split(":")[0]:
                b = b.split(":", 1)[1]
            loc[key] = f"{spec.get('loc_abbr', spec['abbr'])} {a}" + ("" if a == b else f"–{b}")
    if "en" in keys:
        meta["en"] = {"role": "translation", "lang": "en", "source_id": SRC_EN}
    if "zh" in keys:
        meta["zh"] = {"role": "translation", "lang": "zh-Hant", "source_id": SRC_ZH}
    missing = [f"{ln.c}:{ln.v}" for ln in us if ln.v > 0 and "o" in keys and "o" not in ln.t]
    if missing and spec["testament"] in ("ot", "nt"):
        notes.append("No original-language text on line(s) " + ", ".join(missing) +
                     " (verse absent from the original edition or contained in a neighbouring line; see ref_o).")
    if missing and spec["testament"] == "dc":
        notes.append("No Greek on line(s) " + ", ".join(missing) + " (no matching verse found in Brenton's Greek).")
    for ln in us:
        k = KNOWN.get((wid, ln.c, ln.v))
        if k:
            notes.append(f"{ln.c}:{ln.v} {k}")
    seg = {"id": sid, "work": wid, "label": label, "label_zh": label_zh,
           "tradition": spec["tradition"], "system": spec["system"],
           "locators": loc, "group": f"{wid}.{sid.split('.')[1]}",
           "context": spec["context"] + ([f"Book {psalm_book(c)}"] if spec["code"] == "PSA" else []),
           "line_meta": meta, "lines": lines_out}
    heads = [h for ln in us for h in ln.heads]
    if heads:
        seg["headings_en"] = heads
    if notes:
        seg["notes"] = notes
    return seg


def psalm_book(c: int) -> str:
    return "I" if c <= 41 else "II" if c <= 72 else "III" if c <= 89 else "IV" if c <= 106 else "V"


# ============================================================================ works
def reset_to_head(wid: str) -> None:
    """Start from the committed state of the segments file (so re-runs never keep stale records)."""
    import subprocess
    path = SEGMENTS / f"{wid}.json"
    rel = path.relative_to(ROOT).as_posix()
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"], capture_output=True)
    if r.returncode == 0:
        path.write_bytes(r.stdout)
    elif path.exists():
        path.unlink()


def coverage_check(spec, chs, expected: dict[str, set], segs) -> list[str]:
    """Every source verse expected for this work must appear on exactly one line of one segment."""
    probs = []
    seen = defaultdict(int)
    for s in segs:
        for ln in s.get("lines", []):
            for k in ("o", "en", "zh"):
                if k in ln:
                    seen[(k, ln["ref"])] += 1
    for k, refs in expected.items():
        for r in refs:
            if seen.get((k, r), 0) != 1:
                probs.append(f"{k} {r} appears {seen.get((k, r), 0)} times")
    return probs


def write(spec: dict, segs: list[dict], meta_extra: dict):
    wid = spec["wid"]
    reset_to_head(wid)
    meta = {
        "id": wid, "title_zh": spec["title_zh"], "title_orig": spec["title_orig"], "title_en": spec["en"],
        "collection": "bible", "tradition": spec["tradition"], "system": spec["system"],
        "layer": "primary_text", "genre": "scripture",
    }
    meta.update(meta_extra)
    meta.update({"acquired_by": AGENT, "acquired_at": RETRIEVED, "script": SCRIPT})
    write_work(meta, segs)


UNIT_ZH = ("以經文段落（pericope）為單位，不跨章：依 {base}的分段（\\p、詩行空行 \\b、標題）"
           "{extra}找出段落界線，再以動態規劃把每章切成約 3–15 節、討論同一主題的段落（短段落與相鄰段落合併，長段落在最明顯的段落界線處再分）；"
           "名單、詩篇與箴言等缺乏分段的長章依篇幅切分。編號為 <書卷>.章.起節-迄節。")


def unit_rule(spec) -> str:
    base = "WEB 與和合本"
    if spec["testament"] == "ot":
        extra = "以及希伯來文馬所拉抄本的開段（פ）／閉段（ס）標記"
    elif spec["testament"] == "nt":
        extra = "以及 SBLGNT 的分段"
    else:
        base = "WEB "
        extra = "以及 Brenton 希臘文本的分段" if spec["wid"] != "2-esdras" else ""
    s = UNIT_ZH.format(base=base, extra=extra)
    if spec["code"] == "PSA":
        s += "詩篇每篇為一章，短篇整篇為一單位；標題（superscription）以 N:0 行放在該篇第一個單位；第 119 篇依 22 個希伯來字母小節切分。"
    if spec["wid"] == "matthew":
        s += "第一階段已存在的 5 個段落（5:10–12、5:38–42、5:43–48、6:1–4、7:12）原樣保留，鄰近段落在其邊界切開。"
    return s


# ============================================================================ main
def main():
    build_sources()
    vmap = wlc.parse_versemap(GIT / "morphhb" / "wlc" / "VerseMap.xml")

    def U(src, code, cjk=False):
        f = sorted((EB / src / "usfm").glob(f"*-{code}{src}.usfm"))
        if not f:
            return None
        return usfm.parse(f[0], code, {119} if code == "PSA" else None, cjk)

    align_rows: list[tuple] = []
    summary = []
    problems: list[str] = []

    # ---------------------------------------------------------------- Old Testament
    ot = {b[0]: b for b in books.OT}
    order = 0
    for code in books.OT_ORDER:
        _, wid, en, abbr, osis, div, heb, date = ot[code]
        order += 1
        cuv = U("cmn-cu89t", code, cjk=True)
        web = U("engwebu", code)
        bk = Book()
        add_usfm(bk, web, "en", W_WEB)
        add_usfm(bk, cuv, "zh", W_CUV)
        st = add_wlc(bk, osis, vmap, code == "PSA")
        chs = bk.chapters()
        mark_orphans(chs)
        zh_title = cuv_title(EB / "cmn-cu89t" / "usfm", code)
        spec = dict(code=code, wid=wid, en=en, abbr=abbr, osis=osis, testament="ot",
                    tradition="judaism", system="judaism",
                    cite="Psalm" if code == "PSA" else en, cite_zh=zh_title,
                    title_zh=zh_title, title_orig=heb,
                    context=["Tanakh / Old Testament", books.OT_DIV[div][0], en])
        segs = make_segments(spec, chs, 3800)
        exp = expected_refs(web, cuv, chs)
        probs = coverage_check(spec, chs, exp, segs)
        n_he = sum(1 for ln in bk.lines.values() if "o" in ln.t)
        aram = sum(1 for s in segs if s["line_meta"].get("o", {}).get("lang") == "arc")
        notes = [
            "Hebrew: OSHB/WLC 4.20, text only (morpheme slashes, notes, Qere readings and markup removed; Ketiv kept; "
            "petuchah/setumah marks used as paragraph structure, not text; points and accents as in the source, no Unicode normalisation).",
            f"Versification: lines follow the English (KJV-type) numbering of the WEB and CUV. {st['moved']} line(s) carry Hebrew verses "
            "whose Hebrew number differs; the Hebrew reference is given in ref_o (mapping from OSHB wlc/VerseMap.xml; where a Hebrew "
            "verse straddles two English verses it is placed on the line where it begins).",
            "English: WEB Updated (eBible.org engwebu); footnotes, cross references, Strong's numbers and markup removed.",
            "Chinese: 和合本 (eBible.org cmn-cu89t, '新標點和合本', 上帝版); footnotes, \\r parallel references, \\pn/\\add markup and all "
            "whitespace removed; merged verses kept on the first verse's line (ref_zh).",
        ]
        if bk.empty:
            notes.append("Verse numbers present in a source without text (not stored as lines): " + ", ".join(bk.empty))
        if code == "PSA":
            notes.append("Psalm superscriptions: WEB/CUV print them unnumbered (\\d); they are stored as line N:0. Where the Hebrew numbers "
                         "the superscription as verse 1 (or 1–2) that Hebrew text is on line N:0 too; where the Hebrew includes it in verse 1, "
                         "line N:0 has only the translations. WEB's Psalm 119 letter headings (ALEPH …) are headings, not text.")
        if aram:
            notes.append(f"{aram} segment(s) are wholly Biblical Aramaic: their line_meta.o.lang is 'arc'.")
        if probs:
            problems += [f"{wid}: {p}" for p in probs]
        meta_extra = {
            "also_scripture_of": ["christianity"],
            "authority_zh": "猶太教正典《塔納赫》（妥拉、先知書、聖卷）的一卷；基督宗教各宗派亦奉為舊約正典。",
            "date_zh": date,
            "languages": ["hbo"] + (["arc"] if any(ln.arc for ln in bk.lines.values()) else []) + ["en", "zh-Hant"],
            "sources": [SRC_HE, SRC_EN, SRC_ZH],
            "unitization_zh": unit_rule(spec),
            "coverage": {"complete": not probs, "scope_zh": f"全書 {len(chs)} 章；英、中譯全部經節，以及 WLC 全部 {st['verses']} 節希伯來文"
                         + (f"（{n_he} 行）" if n_he != st['verses'] else ""),
                         "excluded_zh": None if not probs else "；".join(probs[:10])},
            "translation_note_zh": "原文為希伯來文（WLC 4.20，經 OSHB 發布）；英譯為 World English Bible Updated（公有領域，以 LORD 表示神名）；"
                                   "中譯為和合本（eBible.org cmn-cu89t，標為『新標點和合本』，上帝版）。",
            "notes": notes,
            "book_order": order,
        }
        write(spec, segs, meta_extra)
        summary.append((wid, len(segs), not probs, f"{len(chs)} ch"))
        log(f"{wid:<16} {len(segs):>4} segments  hebrew-lines {n_he:>5}  moved {st['moved']:>3}  coverage-problems {len(probs)}")

    # ---------------------------------------------------------------- New Testament
    for code, wid, en, abbr, osis, div, date in books.NT:
        order += 1
        cuv = U("cmn-cu89t", code, cjk=True)
        web = U("engwebu", code)
        bk = Book()
        add_usfm(bk, web, "en", W_WEB)
        add_usfm(bk, cuv, "zh", W_CUV)
        n_gr = add_sblgnt(bk, osis, code)
        chs = bk.chapters()
        mark_orphans(chs)
        zh_title = cuv_title(EB / "cmn-cu89t" / "usfm", code)
        title_orig = sblgnt_title(osis)
        spec = dict(code=code, wid=wid, en=en, abbr=abbr, osis=osis, testament="nt",
                    tradition="christianity", system="christianity", cite=en, cite_zh=zh_title,
                    title_zh=zh_title, title_orig=title_orig,
                    context=["New Testament", books.NT_DIV[div][0], en])
        segs = make_segments(spec, chs, 3800)
        exp = expected_refs(web, cuv, chs, sbl=True)
        if wid == "matthew":    # verses inside the phase-1 segments are carried by those (older) records
            inside = {f"{c}:{v}" for c, a, b in FIXED["matthew"] for v in range(a, b + 1)}
            exp = {k: {r for r in refs if r not in inside} for k, refs in exp.items()}
        probs = coverage_check(spec, chs, exp, segs)
        notes = [
            "Greek: SBLGNT (LogosBible/SBLGNT, CC BY 4.0); variation-unit sigla removed; editorial [ ] and ⟦ ⟧ kept.",
            "Lines follow the WEB/CUV numbering; verses the SBLGNT omits (later additions in the critical text) have no Greek. "
            "2 Cor 13:13 (SBL) is placed on line 13:14 (KJV numbering); elsewhere numbering is shared.",
            "English: WEB Updated (eBible.org engwebu); Chinese: 和合本 (eBible.org cmn-cu89t). Cleaning as for the Old Testament books.",
        ]
        sources = [SRC_NT, SRC_EN, SRC_ZH]
        if wid == "matthew":
            notes.append("Five phase-1 segments (matthew.05.10-12, 05.38-42, 05.43-48, 06.01-04, 07.12) are kept unchanged: they use "
                         "the phase-1 sources (SBLGNT via MorphGNT, WEB via bible-api.com) in the phase-1 'texts' format and have no Chinese.")
            sources += PHASE1_MATTHEW_SOURCES
        if probs:
            problems += [f"{wid}: {p}" for p in probs]
        meta_extra = {
            "authority_zh": "基督宗教各宗派（天主教、東正教、新教）共同承認的新約正典。",
            "date_zh": date,
            "languages": ["grc", "en", "zh-Hant"],
            "sources": sources,
            "unitization_zh": unit_rule(spec),
            "coverage": {"complete": not probs, "scope_zh": f"全書 {len(chs)} 章；英、中譯全部經節與 SBLGNT 全部 {n_gr} 節"
                         + ("（第一階段保留的 5 段共 19 節沿用舊紀錄，無中譯）" if wid == "matthew" else ""),
                         "excluded_zh": None if not probs else "；".join(probs[:10])},
            "translation_note_zh": "原文為希臘文（SBL Greek New Testament，CC BY 4.0）；英譯為 World English Bible Updated（公有領域）；"
                                   "中譯為和合本（eBible.org cmn-cu89t，標為『新標點和合本』，上帝版）。",
            "notes": notes,
            "book_order": order,
        }
        write(spec, segs, meta_extra)
        summary.append((wid, len(segs), not probs, f"{len(chs)} ch"))
        log(f"{wid:<16} {len(segs):>4} segments  greek-verses {n_gr:>5}  coverage-problems {len(probs)}")

    # ---------------------------------------------------------------- Deuterocanon
    for d in books.DC:
        order += 1
        segs, info = build_dc(d, U, align_rows)
        write(info["spec"], segs, dict(info["meta"], book_order=order))
        summary.append((d["wid"], len(segs), info["complete"], info["scope"]))
        problems += info["problems"]
        log(f"{d['wid']:<16} {len(segs):>4} segments  greek-lines {info['greek_lines']:>5}/{info['lines']:<5} {info['log']}")

    with open(HERE / "dc_alignment.tsv", "w", encoding="utf-8") as fh:
        fh.write("# WEB verse -> Brenton verse(s) used for the Greek line; method: similarity score of the WEB/Brenton-English bead, "
                 "'gap' = assigned while filling a gap between aligned verses, 'none' = no Greek\n")
        fh.write("book\tweb_ref\tbrenton_refs\tmethod\n")
        for r in align_rows:
            fh.write("\t".join(r) + "\n")
    log("problems:", len(problems))
    for p in problems:
        log("  ", p)
    (HERE / "build_summary.json").write_text(json.dumps(
        {"works": [{"id": w, "segments": n, "complete": c, "note": note} for w, n, c, note in summary],
         "problems": problems}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def cuv_title(dirp: Path, code: str) -> str:
    f = sorted(dirp.glob(f"*-{code}cmn-cu89t.usfm"))[0]
    for line in f.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("\\h "):
            return line[3:].strip()
    raise RuntimeError(code)


def sblgnt_title(name: str) -> str:
    with open(GIT / "SBLGNT" / "data" / "sblgnt" / "text" / f"{name}.txt", encoding="utf-8-sig") as fh:
        return fh.readline().strip()


def expected_refs(web, cuv, chs, sbl=False) -> dict[str, set]:
    exp = {"en": set(), "zh": set(), "o": set()}
    for key, ub in (("en", web), ("zh", cuv)):
        if ub is None:
            continue
        for c, ch in ub.chapters.items():
            if ch.title:
                exp[key].add(f"{c}:0")
            for v in ch.verses:
                if v.text:
                    exp[key].add(f"{c}:{vrange(v.num)[0]}")
    for c, lines in chs.items():
        for ln in lines:
            if "o" in ln.t:
                exp["o"].add(f"{c}:{ln.v}")
    return exp


# ---------------------------------------------------------------- Deuterocanon builder
def build_dc(d: dict, U, align_rows: list) -> tuple[list, dict]:
    wid, code = d["wid"], d["web"]
    web = U("engwebu", code)
    sel = d.get("chapters")                     # {chapter: (from, to) or None}
    bk = Book()
    blocks = {}
    if wid == "esther-greek":
        sel = {1: (1, 1), 3: (13, 13), 4: (18, 47), 5: (1, 2), 8: (13, 13), 10: (4, 14)}
        blocks = {c: [rng] for c, rng in sel.items()}
    add_usfm(bk, web, "en", W_WEB, select=sel)
    probs: list[str] = []
    greek_lines = 0
    log_parts = []
    prologue = None
    orphans_total = []
    if d["grc"]:
        G = lambda c: U("grcbrent", c)       # noqa: E731
        E = lambda c: U("eng-Brenton", c)    # noqa: E731
        pairs = []                            # (web chapter verses, brenton-english verses, greek verses, passes, label)
        if code in ("TOB", "JDT", "WIS", "1MA", "2MA", "1ES", "MAN", "3MA", "4MA", "ESG"):
            g, e = G(code), E(code)
            for c in sorted(web.chapters):
                pairs.append((web.chapters[c].verses, e.chapters[c].verses, g.chapters[c].verses, 1, f"{wid} {c}"))
        elif code == "SIR":
            g, e = G("SIR"), E("SIR")
            pro_g = [v for v in g.chapters[1].verses if v.num in ("1", "1a", "1b", "1c", "1d", "1e", "1f", "1g")]
            pro_e = [v for v in e.chapters[1].verses if v.num in ("1", "1a", "1b", "1c", "1d", "1e", "1f", "1g")]
            for c in sorted(web.chapters):
                if 30 <= c <= 36:
                    continue
                ev = e.chapters[c].verses if c != 1 else [v for v in e.chapters[1].verses if v not in pro_e]
                gv = g.chapters[c].verses if c != 1 else [v for v in g.chapters[1].verses if v not in pro_g]
                pairs.append((web.chapters[c].verses, ev, gv, 1, f"{wid} {c}"))
            pairs.append(([v for c in range(30, 37) for v in web.chapters[c].verses],
                          [v for c in range(30, 37) for v in e.chapters[c].verses],
                          [v for c in range(30, 37) for v in g.chapters[c].verses], 4, f"{wid} 30-36"))
            prologue = (pro_g, sirach_prologue_en())
        elif code == "BAR":
            g, e = G("BAR"), E("BAR")
            for c in range(1, 6):
                pairs.append((web.chapters[c].verses, e.chapters[c].verses, g.chapters[c].verses, 1, f"{wid} {c}"))
            pairs.append((web.chapters[6].verses, E("LJE").chapters[1].verses, G("LJE").chapters[1].verses, 1, f"{wid} 6 (LJE)"))
        elif code == "DAG":
            c = next(iter(sel))
            src = d["grc"][0]
            if src == "DAG":
                pairs.append((web.chapters[3].verses, E("DAG").chapters[3].verses, G("DAG").chapters[3].verses, 1, f"{wid} 3"))
            else:
                pairs.append((web.chapters[c].verses, E(src).chapters[1].verses, G(src).chapters[1].verses, 1, f"{wid} {c} ({src})"))
        elif code == "PS2":
            pairs.append((web.chapters[1].verses, E("PSA").chapters[151].verses, G("PSA").chapters[151].verses, 1, f"{wid} 1 (Ps 151)"))
        for wv, ev, gv, passes, label in pairs:
            mapping, rows, orphan = dc_alignment(wv, ev, gv, passes, label)
            align_rows.extend(rows)
            gindex = {id(x): k for k, x in enumerate(gv)}
            owner = {}
            for v in wv:
                if not v.text:
                    continue
                a, _ = vrange(v.num)
                if sel is not None and (v.chapter not in sel or (sel[v.chapter] and not sel[v.chapter][0] <= a <= sel[v.chapter][1])):
                    continue
                gs = mapping.get(id(v), [])
                if gs:
                    gs = sorted(gs, key=lambda x: gindex[id(x)])
                    ln = bk.put(v.chapter, a, "o", " ".join(x.text for x in gs),
                                None if (len(gs) == 1 and gs[0].chapter == v.chapter and gs[0].num == str(a))
                                else fmt_refs([(x.chapter, x.num) for x in gs]))
                    for x in gs:
                        owner[gindex[id(x)]] = ln
                    if any("p" in x.breaks for x in gs[:1]):
                        ln.ev += W_LXX["p"]
            # Greek verses with no English counterpart: attach to the line of the preceding Greek verse
            mapped_any = {gindex[id(x)] for gs in mapping.values() for x in gs}
            pending_front = []
            for x in orphan:
                k = gindex[id(x)]
                ln = owner.get(k - 1)
                if ln is not None:
                    ln.t["o"] += " " + x.text
                    ln.r["o"] = (ln.r.get("o") or f"{ln.c}:{ln.v}") + f", {x.chapter}:{x.num}"
                    owner[k] = ln
                    ln.notes.append(f"Greek {x.chapter}:{x.num} has no counterpart in Brenton's English; attached to the line of the preceding Greek verse")
                elif (k - 1) in mapped_any:
                    continue        # preceding Greek verse belongs to a WEB verse outside this work's selection
                else:
                    pending_front.append((k, x))
            for k, x in reversed(pending_front):      # leading orphans: attach to the following Greek verse's line
                nxt = [owner[j] for j in range(k + 1, len(gv)) if j in owner]
                if nxt and nxt[0].c == x.chapter:
                    ln = nxt[0]
                    ln.t["o"] = x.text + " " + ln.t["o"]
                    ln.r["o"] = f"{x.chapter}:{x.num}, " + (ln.r.get("o") or f"{ln.c}:{ln.v}")
                    owner[k] = ln
                    ln.notes.append(f"Greek {x.chapter}:{x.num} has no counterpart in Brenton's English; attached to the line of the following Greek verse")
                elif sel is None:
                    orphans_total.append(f"{x.chapter}:{x.num}")
        if orphans_total and sel is None:
            probs.append(f"{wid}: Greek verses not placed: {', '.join(orphans_total[:20])}")
    chs = bk.chapters()
    mark_orphans(chs)
    title_orig = DC_TITLE_ORIG.get(wid) or dc_greek_title(d["grc"][0])
    spec = dict(code=code, wid=wid, en=d["en"], abbr=d["abbr"], osis=DC_OSIS.get(wid), testament="dc",
                loc_abbr=DC_LOC_ABBR.get(wid, d["abbr"]),
                tradition="christianity", system="christianity", cite=DC_CITE[wid][0], cite_zh=DC_CITE[wid][1],
                title_zh=d["zh"], title_orig=title_orig, blocks=blocks,
                context=["Deuterocanon / Apocrypha", books.DC_DIV[d["canon"]][0], d["en"]])
    if code == "PS2":
        spec["display_chapter"] = {1: 151}
    if code == "DAG":
        spec["label_suffix"] = d["en"]
        spec["label_suffix_zh"] = d["zh"].split("：")[-1].split("（")[0]
    segs = make_segments(spec, chs, 5000)
    if prologue:
        pro_g, pro_en = prologue
        segs.insert(0, {
            "id": "sirach.prologue", "work": wid, "label": "Sirach, Prologue (the translator's foreword)",
            "label_zh": "德訓篇・序言（譯者前言）", "tradition": "christianity", "system": "christianity",
            "locators": {"conventional": "Sir Prologue", "lxx_brenton": "Sir 1:1–1:1g (Brenton numbers the prologue as 1:1–1g)"},
            "group": "sirach.00", "context": spec["context"],
            "texts": [{"role": "original", "lang": "grc", "source_id": SRC_LXX, "text": " ".join(v.text for v in pro_g)},
                      {"role": "translation", "lang": "en", "source_id": SRC_EN, "text": pro_en}],
            "notes": ["Not line-aligned: the WEB prints the prologue as one introductory paragraph (\\ip); Brenton's Greek splits it into 1:1–1:1g."],
        })
    greek_lines = sum(1 for ln in bk.lines.values() if "o" in ln.t)
    nlines = sum(1 for ln in bk.lines.values() if ln.t)
    # coverage: every selected WEB verse with text on exactly one line
    exp = {"en": set()}
    for c, ch in web.chapters.items():
        if sel is not None and c not in sel:
            continue
        if ch.title and (sel is None or sel[c] is None):
            exp["en"].add(f"{spec.get('display_chapter', {}).get(c, c)}:0")
        for v in ch.verses:
            a, _ = vrange(v.num)
            if v.text and (sel is None or sel[c] is None or sel[c][0] <= a <= sel[c][1]):
                exp["en"].add(f"{spec.get('display_chapter', {}).get(c, c)}:{a}")
    probs += [f"{wid}: {p}" for p in coverage_check(spec, chs, exp, segs)]
    no_greek = [f"{ln.c}:{ln.v}" for ln in bk.lines.values() if ln.v > 0 and "en" in ln.t and "o" not in ln.t]
    if d["grc"] and no_greek:
        log_parts.append(f"no-greek {len(no_greek)}: {', '.join(no_greek[:12])}{' …' if len(no_greek) > 12 else ''}")
    authority = books.DC_AUTH["co"] if d["canon"] == "co" else books.DC_AUTH[wid]
    if bk.empty:
        log_parts.append(f"WEB verse numbers without text: {len(bk.empty)}")
    notes = [
        "English: WEB Updated Deuterocanon (eBible.org engwebu), footnotes and markup removed; WEB's editorial introduction (\\ip) is not included.",
    ]
    if d["grc"]:
        notes.append("Greek: Brenton's Septuagint Greek text (1851; eBible.org grcbrent, public domain). Brenton numbers some verses "
                     "differently from the WEB; each WEB line carries the Greek verse(s) found by aligning the WEB with Brenton's own "
                     "English translation (same numbering as the Greek); ref_o gives Brenton's reference when it differs. "
                     "Alignment table: curation/phase3/acquire/bible/dc_alignment.tsv.")
        if no_greek:
            notes.append(f"{len(no_greek)} WEB line(s) have no Greek because no corresponding Brenton verse was found: "
                         + ", ".join(no_greek[:40]) + (" …" if len(no_greek) > 40 else ""))
    else:
        notes.append("No original-language text: 2 Esdras survives mainly in Latin (and other versions); no public-domain digital "
                     "Latin text was used in this acquisition. Segments are translation only (WEB).")
    if bk.empty:
        notes.append("WEB verse numbers without text (the WEB footnotes them as omitted by the best authorities; not stored as lines): "
                     + ", ".join(bk.empty))
    if wid == "esther-greek":
        notes.append("Only the Greek additions are included (A: 1:1; B: 3:13; C: 4:18–47; D: 5:1–2; E: 8:13; F: 10:4–14 in the WEB's "
                     "numbering, which merges additions A, B and E into one verse each). These WEB verses also contain the few words of "
                     "the surrounding Greek Esther text they were merged with. The rest of Esther is the work 'esther' (Hebrew).")
    if wid == "sirach":
        notes.append("The Prologue (the grandson-translator's foreword) is segment sirach.prologue. Chapters 30–36: the WEB follows "
                     "the restored (Latin/English) order, Brenton's Greek follows the transposed order of the Greek manuscripts "
                     "(30:25–33:13a and 33:13b–36:16a exchanged); the Greek was matched verse by verse across this block.")
    if wid == "baruch":
        notes.append("Chapter 6 is the Letter of Jeremiah (a separate book, ΕΠΙΣΤΟΛΗ ΙΕΡΕΜΙΟΥ, in Brenton and in Orthodox Bibles); "
                     "its Greek comes from Brenton's LJE 1:1–73.")
    if code == "DAG":
        notes.append(f"Taken from the WEB 'Daniel (Greek)' book, chapter(s) {', '.join(str(c) for c in sel)} "
                     f"(Catholic numbering); the Hebrew/Aramaic Daniel is the work 'daniel'.")
    complete = not [p for p in probs if "appears" in p]
    meta = {
        "authority_zh": authority + "（本書在此依基督宗教傳統列入，雖然原為第二聖殿時期猶太文獻。）",
        "canonical_in": ["catholicism", "orthodoxy"] if d["canon"] == "co" else (["orthodoxy"] if d["canon"] == "o" else []),
        "date_zh": d["date"],
        "languages": (["grc"] if d["grc"] else []) + ["en"],
        "sources": ([SRC_LXX] if d["grc"] else []) + [SRC_EN],
        "unitization_zh": unit_rule(spec) + ("此卷只收希臘文增補六段（A–F），各段獨立切分。" if wid == "esther-greek" else "")
                          + ("序言另成一段 sirach.prologue。" if wid == "sirach" else ""),
        "coverage": {"complete": complete,
                     "scope_zh": DC_SCOPE.get(wid, "全書（WEB 全部經節）") + ("；希臘文依 Brenton" if d["grc"] else "；僅英譯"),
                     "excluded_zh": None if complete else "；".join(probs[:10])},
        "translation_note_zh": ("原文為希臘文（Brenton 1851 年七十士譯本希臘文本，公有領域）；" if d["grc"] else "原文已佚，拉丁文等譯本傳世；此處無原文；")
                               + "英譯為 World English Bible Updated（公有領域）；和合本不含此卷，故無中文。",
        "notes": notes,
    }
    if d["canon"] == "co":
        meta["notes"].append("Canonical for the Catholic and Orthodox churches only (deuterocanonical); not in the Protestant canon "
                             "or the Jewish Tanakh.")
    info = {"spec": spec, "meta": meta, "complete": complete, "problems": probs, "greek_lines": greek_lines, "lines": nlines,
            "log": " | ".join(log_parts), "scope": DC_SCOPE.get(wid, "whole book")}
    return segs, info


DC_CITE = {
    "tobit": ("Tobit", "多俾亞傳"), "judith": ("Judith", "友弟德傳"), "esther-greek": ("Greek Esther", "艾斯德爾傳（希臘文）"),
    "wisdom": ("Wisdom", "智慧篇"), "sirach": ("Sirach", "德訓篇"), "baruch": ("Baruch", "巴路克"),
    "1-maccabees": ("1 Maccabees", "瑪加伯上"), "2-maccabees": ("2 Maccabees", "瑪加伯下"),
    "prayer-of-azariah": ("Daniel (Greek)", "達尼爾書（希臘文）"), "susanna": ("Daniel (Greek)", "達尼爾書（希臘文）"),
    "bel-and-the-dragon": ("Daniel (Greek)", "達尼爾書（希臘文）"), "1-esdras": ("1 Esdras", "以斯拉續編上"),
    "prayer-of-manasseh": ("Prayer of Manasseh", "瑪拿西禱詞"), "psalm-151": ("Psalm", "詩篇"),
    "3-maccabees": ("3 Maccabees", "馬加比三書"), "2-esdras": ("2 Esdras", "以斯拉續編下"), "4-maccabees": ("4 Maccabees", "馬加比四書"),
}
DC_OSIS = {"tobit": "Tob", "judith": "Jdt", "wisdom": "Wis", "sirach": "Sir", "baruch": "Bar", "1-maccabees": "1Macc",
           "2-maccabees": "2Macc", "1-esdras": "1Esd", "prayer-of-manasseh": "PrMan", "3-maccabees": "3Macc",
           "2-esdras": "2Esd", "4-maccabees": "4Macc"}
DC_LOC_ABBR = {"esther-greek": "Esth (Gk)", "prayer-of-azariah": "Dan (Gk)", "susanna": "Dan (Gk)",
               "bel-and-the-dragon": "Dan (Gk)", "psalm-151": "Ps"}
DC_TITLE_ORIG = {"esther-greek": "ΕΣΘΗΡ — Greek additions A–F", "prayer-of-azariah": "ΔΑΝΙΗΛ (Greek) 3:24–90",
                 "2-esdras": "Liber Ezrae quartus (Latin; the Hebrew/Aramaic original is lost)"}
DC_SCOPE = {
    "esther-greek": "希臘文以斯帖記的六段增補（A–F）",
    "prayer-of-azariah": "希臘文但以理書 3:24–90",
    "susanna": "希臘文但以理書第 13 章（全）",
    "bel-and-the-dragon": "希臘文但以理書第 14 章（全）",
    "baruch": "全書 6 章（含第 6 章耶利米書信）",
    "sirach": "全書 51 章及序言",
}


def dc_greek_title(src: str) -> str:
    code = "PSA" if src == "PSA151" else src
    f = sorted((EB / "grcbrent" / "usfm").glob(f"*-{code}grcbrent.usfm"))[0]
    for line in f.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("\\mt1 "):
            t = line[5:].strip()
            return "ΨΑΛΜΟΣ ΡΝΑʹ (Psalm 151)" if src == "PSA151" else t
    raise RuntimeError(src)


def sirach_prologue_en() -> str:
    f = sorted((EB / "engwebu" / "usfm").glob("*-SIRengwebu.usfm"))[0]
    raw = f.read_text(encoding="utf-8-sig")
    raw = usfm.NOTE_RE.sub("", raw)
    raw = usfm.ATTR_RE.sub("", raw)
    out, on = [], False
    for line in raw.splitlines():
        s = line.strip()
        if s.startswith("\\is1") and "Prologue" in s:
            on = True
            continue
        if s.startswith("\\c "):
            break
        if on and s.startswith("\\ip"):
            out.append(usfm._clean_inline(s[3:]))
    if not out:
        raise RuntimeError("Sirach prologue not found")
    return " ".join(out)


if __name__ == "__main__":
    main()
