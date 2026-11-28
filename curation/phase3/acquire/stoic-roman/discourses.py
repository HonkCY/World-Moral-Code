"""Epictetus, Discourses: Schenkl's Greek (Perseus grc2) + W. A. Oldfather's English (Loeb, Wikisource).

Alignment: Oldfather's English carries the Loeb's section numbers every fifth section ({{verse||5}},
{{verse||10}} …).  Each chapter is cut into blocks starting at section 1, 5, 10, 15 …; a block is one
aligned line (Greek sections k…k+4 / English text between the markers).  Chapters longer than
~5,000 Greek characters are split into parts (.p01, .p02 …) at block boundaries.
"""
from __future__ import annotations

import re

import tei
import wikisrc
from common import CACHE, GREEK_TREE, SYSTEM, TRADITION, ZH_NUM, roman, segment

GRC = "perseus-greekLit/data/tlg0557/tlg001/tlg0557.tlg001.perseus-grc2.xml"
SRC_GRC = "perseus-grc-epictetus-schenkl"
SRC_ENG = "ws-en-oldfather-epictetus"
WORK = "epictetus-discourses"
CHAPTERS = {1: 30, 2: 26, 3: 26, 4: 13}
LIMIT = 5000          # target maximum of Greek characters per segment
STATS: dict[str, int] = {}
ISSUES: list[str] = []
QUALITY: dict[str, int] = {}


def greek():
    root = tei.parse(CACHE / GRC)
    ed = tei.children(tei.body(root), "div")[0]
    out = {}
    for bk in tei.children(ed, "div", "book"):
        b = int(bk.get("n"))
        for ch in tei.children(bk, "div", "chapter"):
            c = int(ch.get("n"))
            heads = tei.children(ch, "head")
            title = tei.render(heads[0])[0] if heads else None
            secs = []
            for sec in tei.children(ch, "div", "section"):
                txt, notes, st = tei.render(sec)
                assert not notes
                for k, v in st.items():
                    STATS["grc_" + k] = STATS.get("grc_" + k, 0) + v
                secs.append((int(sec.get("n")), txt))
            nums = [n for n, _ in secs]
            assert nums == list(range(1, len(nums) + 1)), (b, c, nums)
            out[(b, c)] = (title, secs)
    return out


def _pieces(text: str):
    """Split converted text at VERSE markers -> [(start section, raw piece)]."""
    out = []
    pos, cur = 0, 1
    for m in wikisrc.VERSE_RE.finditer(text):
        out.append((cur, text[pos:m.start()]))
        cur = int(m.group(1))
        pos = m.end()
    out.append((cur, text[pos:]))
    return out


def _finish(piece: str, notes: list[dict]):
    idx = [int(x) for x in wikisrc.NOTE_RE.findall(piece)]
    txt = wikisrc.finish(wikisrc.NOTE_RE.sub("", piece))
    return txt, [notes[i] for i in idx]


def english_chapter(rel: str, prologue: bool = False):
    page = (CACHE / rel).read_text(encoding="utf-8")
    tags = wikisrc.pages_tags(page)
    if prologue:
        tags = [t for t in tags if t.get("fromsection") == "prologue"]
    assert len(tags) == 1, (rel, tags)
    raw, used = wikisrc.transclude(tags[0])
    for _, q in used:
        QUALITY[q] = QUALITY.get(q, 0) + 1
    text, notes = wikisrc.convert(raw)
    pieces = _pieces(text)
    blocks = []
    for start, piece in pieces:
        txt, nts = _finish(piece, notes)
        blocks.append([start, txt, nts])
    # heading: 'CHAPTER N' + title (chapters) / salutation (prologue)
    lines = blocks[0][1].split("\n")
    if prologue:
        title, body = lines[0], lines[1:]
    else:
        assert re.fullmatch(r"CHAPTER [IVXL]+\.?", lines[0]), (rel, lines[:2])
        title, body = lines[1], lines[2:]
    blocks[0][1] = "\n".join(body)
    return title, blocks


def partition(sizes: list[int], limit: int) -> list[int]:
    """Cut points (indices where a new part starts, excluding 0) splitting `sizes` into the fewest
    contiguous parts with sum <= limit (a single oversize block is allowed alone), and among
    those the partition with the smallest maximum part."""
    n = len(sizes)
    pre = [0]
    for s in sizes:
        pre.append(pre[-1] + s)
    INF = float("inf")
    # best[i] = (parts, maxpart) for prefix of length i
    best = [(0, 0)] + [(INF, INF)] * n
    prev = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i):
            tot = pre[i] - pre[j]
            if tot > limit and i - j > 1:
                continue
            cand = (best[j][0] + 1, max(best[j][1], tot))
            if cand < best[i]:
                best[i] = cand
                prev[i] = j
    cuts = []
    i = n
    while i > 0:
        j = prev[i]
        if j > 0:
            cuts.append(j)
        i = j
    return sorted(cuts)


def chapter_segments(b: int, c: int, gtitle: str | None, gsecs, etitle: str, eblocks, context, conv_head: str):
    N = len(gsecs)
    starts = [s for s, _, _ in eblocks]
    expected = [1] + list(range(5, N + 1, 5))
    if starts != expected:
        ISSUES.append(f"{b}.{c}: English section markers {starts[1:]} (expected {expected[1:]})")
    assert starts[0] == 1 and all(x < y for x, y in zip(starts, starts[1:])) and starts[-1] <= N, (b, c, starts, N)
    gmap = dict(gsecs)
    blocks = []
    for i, (s, etxt, enotes) in enumerate(eblocks):
        e = (starts[i + 1] - 1) if i + 1 < len(starts) else N
        gtxt = " ".join(gmap[k] for k in range(s, e + 1))
        if not etxt.strip():
            ISSUES.append(f"{b}.{c}.{s}: empty English block")
        blocks.append({"s": s, "e": e, "o": gtxt, "en": etxt, "notes": enotes})
    total = sum(len(x["o"]) for x in blocks) + len(gtitle or "")
    cuts = partition([len(x["o"]) for x in blocks], LIMIT) if total > LIMIT else []
    groups = []
    last = 0
    for cpt in cuts + [len(blocks)]:
        groups.append(blocks[last:cpt])
        last = cpt
    segs = []
    base = f"{WORK}.{b}.{c:02d}"
    for pi, grp in enumerate(groups, 1):
        s1, s2 = grp[0]["s"], grp[-1]["e"]
        lines = []
        if pi == 1:
            lines.append({"ref": f"{b}.{c}.title", "o": gtitle, "en": etitle} if gtitle else
                         {"ref": f"{b}.{c}.title", "en": etitle})
        for x in grp:
            ref = f"{b}.{c}.{x['s']}" + (f"-{x['e']}" if x["e"] != x["s"] else "")
            lines.append({"ref": ref, "o": x["o"], "en": x["en"]})
        foot = [n["text"] for x in grp for n in x["notes"] if not n["group"]]
        crit = [n["text"] for x in grp for n in x["notes"] if n["group"]]
        com = []
        if foot:
            com.append({"interpreter_ref": "w-a-oldfather", "source_id": SRC_ENG, "lang": "en", "blocks": foot,
                        "layer": "scholarly", "note": "W. A. Oldfather's footnotes to his translation (Loeb), in order."})
        if crit:
            com.append({"interpreter_ref": "w-a-oldfather", "source_id": SRC_ENG, "lang": "en", "blocks": crit,
                        "layer": "scholarly",
                        "note": "Oldfather's textual notes (marked † in the Loeb), on readings of the Greek text he translates."})
        split = len(groups) > 1
        sid = base + (f".p{pi:02d}" if split else "")
        sec_range = f"{s1}–{s2}"
        conv = f"{conv_head}.{sec_range}" if split else conv_head
        segs.append(segment(
            id=sid, work=WORK,
            label=(f"Epictetus, Discourses {conv} — {etitle}" + (f" (part {pi} of {len(groups)})" if split else "")),
            label_zh=(f"愛比克泰德《語錄》卷{ZH_NUM[b]}第 {c} 章" if b else "阿里安致魯基烏斯・蓋利烏斯書（《語錄》序）")
                     + (f"第 {s1}–{s2} 節" if split else ""),
            tradition=TRADITION, system=SYSTEM,
            locators={"conventional": f"Diss. {conv}" if b else "Diss. praef." + (f" {sec_range}" if split else ""),
                      "sections": f"{s1}–{s2}",
                      "cts": f"urn:cts:greekLit:tlg0557.tlg001:{b}.{c}" + (f".{s1}-{b}.{c}.{s2}" if split else "")},
            group=base, context=context,
            line_meta={"o": {"role": "original", "lang": "grc", "source_id": SRC_GRC},
                       "en": {"role": "translation", "lang": "en", "source_id": SRC_ENG}},
            lines=lines, commentaries=com,
        ))
    return segs


def build() -> tuple[dict, list[dict]]:
    grc = greek()
    segs = []
    # Arrian's letter to Lucius Gellius (Greek book 0, chapter 0)
    gtitle, gsecs = grc[(0, 0)]
    etitle, eblocks = english_chapter("wikisource-en/oldfather/book1.wiki", prologue=True)
    segs += chapter_segments(0, 0, gtitle, gsecs, etitle, eblocks,
                             ["Discourses of Epictetus (Ἀρριανοῦ τῶν Ἐπικτήτου διατριβῶν)"], "praef.")
    for b, n in CHAPTERS.items():
        for c in range(1, n + 1):
            gtitle, gsecs = grc[(b, c)]
            etitle, eblocks = english_chapter(f"wikisource-en/oldfather/{b}.{c:02d}.wiki")
            segs += chapter_segments(b, c, gtitle, gsecs, etitle, eblocks,
                                     ["Discourses of Epictetus (Ἀρριανοῦ τῶν Ἐπικτήτου διατριβῶν)", f"Book {roman(b)}"],
                                     f"{b}.{c}")
    assert sorted(k for k in grc if k[0]) == sorted((b, c) for b, n in CHAPTERS.items() for c in range(1, n + 1))
    meta = {
        "id": WORK,
        "title_zh": "語錄（愛比克泰德）",
        "title_orig": "Ἀρριανοῦ τῶν Ἐπικτήτου διατριβῶν",
        "title_en": "Discourses of Epictetus (as reported by Arrian)",
        "collection": "epictetus",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "阿里安（Arrian）記錄其師愛比克泰德在尼科波利斯授課的講論，原有八卷，傳世四卷。是羅馬帝國時期斯多葛倫理最完整的第一手講學紀錄，也是《手冊》的來源。",
        "date_zh": "講論約在 108 年前後（尼科波利斯）；阿里安成書約 2 世紀前半。希臘文用 Schenkl 1916 年 Teubner 校勘本。",
        "languages": ["grc", "en"],
        "sources": [SRC_GRC, SRC_ENG],
        "unitization_zh": "一章一單位（含阿里安致蓋利烏斯的序信）；行以 Oldfather 英譯每 5 節一個的節號為界（第 1–4、5–9、10–14…節），希臘文同界對齊；行號「卷.章.首節-末節」，章題另成一行（.title）。希臘文超過約 5,000 字元的長章，在這些 5 節界上切成若干部分（.p01、.p02…），各部分大小盡量平均。",
        "coverage": {"complete": True, "scope_zh": "阿里安序信與四卷全部 95 章（希臘原文與 Oldfather 英譯皆全）；殘篇（Fragments）不在本作品範圍。", "excluded_zh": None},
        "translation_note_zh": "英譯採 W. A. Oldfather（Loeb 1925–1928），不用 Long（1877）：Oldfather 譯文依 Schenkl 校本、較準確，且每 5 節標有節號，能和希臘文逐段對齊（Long 本無節號）；譯者 1945 年卒，譯文在美國與「卒後 70 年」地區皆屬公有領域。Oldfather 的腳注與 † 校勘注收入 commentaries（w-a-oldfather）。中文由整理者依希臘文與英譯轉述。",
        "notes": [
            f"Greek: H. Schenkl, Epicteti dissertationes ab Arriano digestae, editio maior (Teubner 1916), Perseus canonical-greekLit {GREEK_TREE}tlg0557/tlg001 (tlg0557.tlg001.perseus-grc2.xml).",
            "English: W. A. Oldfather, Epictetus, The Discourses as reported by Arrian (Loeb 131, 218), English Wikisource transcription of the scanned volumes; the chapter pages and the Page: pages they transclude were read as raw wikitext.",
            "Cleaning (Greek): TEI markup stripped; " + f"{STATS.get('grc_del', 0)} <del> rendered [..], {STATS.get('grc_add', 0)} <add> rendered ⟨..⟩, "
            f"{STATS.get('grc_gap', 0)} lacunae (<gap reason='lost'>) rendered with the dots given in their @rend, {STATS.get('grc_sic', 0)} <sic> markers dropped (text kept), "
            "the section label '(25, 26)' at 2.13.25 dropped; chapter headings (<head>) kept as a separate title line; no quotation marks added for <q> (quotation marks='none' in the file).",
            "Cleaning (English): ProofreadPage transclusion resolved from the cached pages (see wikisrc.py); running heads/page numbers (noinclude) dropped; words hyphenated across pages ({{hws}}/{{hwe}}) joined; "
            "section numbers ({{verse||N}}) used for alignment and not kept in the text; footnotes (<ref>) and Oldfather's textual notes (<ref group='†'>) moved to commentaries; "
            "formatting templates reduced to their visible text; {{tooltip}} hover texts (added by Wikisource editors) dropped; wiki italics/bold quotes removed. The heading 'CHAPTER N' is dropped and the chapter title kept as the .title line.",
        ],
    }
    if ISSUES:
        meta["notes"].append("Alignment exceptions: " + "; ".join(ISSUES))
    return meta, segs
