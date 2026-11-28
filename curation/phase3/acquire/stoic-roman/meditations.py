"""Marcus Aurelius, Meditations: Leopold's Greek (Perseus grc2) + George Long's English (Project Gutenberg #15877)."""
from __future__ import annotations

import re

import tei
from common import CACHE, GREEK_TREE, ROMAN, SYSTEM, TRADITION, ZH_NUM, segment

GRC = "perseus-greekLit/data/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml"
PG = "gutenberg/15877-8.txt"
SRC_GRC = "perseus-grc-marcus-leopold"
SRC_ENG = "pg-en-long-marcus"
WORK = "meditations"
STATS: dict[str, int] = {}

# Leopold prints traditional 12.18 as part of 12.17 (the numeral ιη′ is bracketed as <del>);
# Long keeps 17 and 18 apart.  One segment covers both.
MERGED = {(12, 17): [17, 18]}


def greek() -> dict[tuple[int, int], list[tuple[str, str]]]:
    root = tei.parse(CACHE / GRC)
    ed = tei.children(tei.body(root), "div")[0]
    out = {}
    for bk in tei.children(ed, "div", "book"):
        b = int(bk.get("n"))
        for ch in tei.children(bk, "div", "chapter"):
            c = int(ch.get("n"))
            secs = []
            for sec in tei.children(ch, "div", "section"):
                txt, notes, st = tei.render(sec)
                assert not notes
                for k, v in st.items():
                    STATS["grc_" + k] = STATS.get("grc_" + k, 0) + v
                secs.append((sec.get("n"), txt))
            out[(b, c)] = secs
    return out


MARK = re.compile(r"\[[A-Z]\]")
FN_START = re.compile(r"^ {0,4}\[([A-Z])\] ")   # footnote paragraph (VII.42–45 notes are not indented)


def _join(lines: list[str]) -> str:
    """Join the physical lines of one paragraph: wrapped prose with spaces, indented (verse)
    lines on their own line."""
    out = ""
    prev_indented = False
    for raw in lines:
        indented = raw.startswith("   ")
        s = raw.strip()
        if not out:
            out = s
        elif indented or prev_indented:
            out += "\n" + s
        else:
            out += " " + s
        prev_indented = indented
    return out


def _dedent(lines: list[str], n: int = 4) -> list[str]:
    return [l[n:] if l.startswith(" " * n) else l for l in lines]


CONTINUATIONS: list[tuple[tuple[int, int], str]] = []   # for review: footnote paragraphs after the first


def _clean(s: str) -> str:
    s = re.sub(r"_([^_\n]+)_", r"\1", s)        # Project Gutenberg italics markers
    return s


def english() -> dict[tuple[int, int], dict]:
    raw = (CACHE / PG).read_bytes().decode("latin-1").replace("\r\n", "\n")
    lines = raw.split("\n")
    start = next(i for i, l in enumerate(lines) if l == "MARCUS AURELIUS ANTONIUS.")
    end = next(i for i, l in enumerate(lines) if l == "INDEX OF TERMS.")
    body = lines[start + 1:end]
    # paragraphs = runs of non-blank lines
    paras: list[list[str]] = []
    cur: list[str] = []
    for l in body:
        if l.strip():
            cur.append(l)
        elif cur:
            paras.append(cur)
            cur = []
    if cur:
        paras.append(cur)
    out: dict[tuple[int, int], dict] = {}
    book = 0
    sec = None
    pending: list[tuple[tuple[int, int], str]] = []     # footnote markers waiting for their notes
    in_note = None                                       # (key, label) of the footnote being read
    for p in paras:
        first = p[0]
        if len(p) == 1 and first.strip() in [r + "." for r in ROMAN[1:13]] and not first.startswith(" "):
            book = ROMAN.index(first.strip()[:-1])
            sec = (book, 1)
            out[sec] = {"paras": [], "notes": []}
            in_note = None
            continue
        m = FN_START.match(first)
        if m:
            label = m.group(1)
            assert pending and pending[0][1] == label, (book, sec, label, pending)
            key, _ = pending.pop(0)
            text = _clean(_join(_dedent([first[len(m.group(0)):]] + p[1:])).strip())
            out[key]["notes"].append(text)
            in_note = key
            continue
        if in_note is not None and first.startswith("    "):
            # a further paragraph (or quoted verse) of the footnote being read
            para = _clean(_join(_dedent(p)))
            CONTINUATIONS.append((in_note, para))
            out[in_note]["notes"][-1] += "\n" + para
            continue
        in_note = None
        nm = re.match(r"^(\d+)\. ", first)
        if nm and not first.startswith(" "):
            n = int(nm.group(1))
            assert n == sec[1] + 1, (book, sec, n)
            sec = (book, n)
            out[sec] = {"paras": [], "notes": []}
            p = [first[nm.end():]] + p[1:]
        text = _join(p)
        for mk in MARK.findall(text):
            pending.append((sec, mk[1]))
            STATS["eng_footnote_markers"] = STATS.get("eng_footnote_markers", 0) + 1
        text = _clean(MARK.sub("", text))
        out[sec]["paras"].append(text)
    assert not pending, pending
    return out


def build() -> tuple[dict, list[dict]]:
    grc = greek()
    eng = english()
    gkeys = sorted(grc)
    ekeys = sorted(eng)
    merged_away = {(b, x) for (b, c), xs in MERGED.items() for x in xs[1:]}
    assert [k for k in ekeys if k not in merged_away] == gkeys, set(ekeys) ^ set(gkeys)
    segs = []
    n_notes = 0
    for (b, c) in gkeys:
        secs = grc[(b, c)]
        parts = MERGED.get((b, c), [c])
        etexts, notes = [], []
        for i, x in enumerate(parts):
            e = eng[(b, x)]
            paras = list(e["paras"])
            if i > 0:
                paras[0] = f"{x}. " + paras[0]     # keep Long's own number where two sections share a segment
            etexts += paras
            notes += e["notes"]
        n_notes += len(notes)
        sid = f"meditations.{b:02d}.{c:02d}" + (f"-{parts[-1]:02d}" if len(parts) > 1 else "")
        conv = f"{b}.{c}" + (f"–{parts[-1]}" if len(parts) > 1 else "")
        lines = [{"ref": (f"{b}.{c}.{n}" if len(secs) > 1 else f"{b}.{c}"), "o": t} for n, t in secs]
        com = []
        if notes:
            com.append({"interpreter_ref": "george-long", "source_id": SRC_ENG, "lang": "en", "blocks": notes,
                        "layer": "scholarly",
                        "note": "George Long's footnotes to his translation, in the order of their markers in this section."})
        segnotes = []
        if len(parts) > 1:
            segnotes.append("Leopold (Teubner 1908) joins the traditional 12.18 to 12.17 and brackets the numeral ιη′ as an "
                            "interpolation; Long translates 17 and 18 separately (his number '18.' is kept in the English). "
                            "Traditional 12.18 begins at εἰς τὸ πᾶν ἀεὶ ὁρᾶν.")
        segs.append(segment(
            id=sid, work=WORK,
            label=f"Marcus Aurelius, Meditations {conv}",
            label_zh=f"馬可・奧理略《沉思錄》卷{ZH_NUM[b]}第 {c} 則" + (f"至第 {parts[-1]} 則" if len(parts) > 1 else ""),
            tradition=TRADITION, system=SYSTEM,
            locators={"conventional": f"Med. {conv}", "cts": f"urn:cts:greekLit:tlg0562.tlg001:{b}.{c}"},
            group=f"meditations.{b:02d}",
            context=["Meditations (Τὰ εἰς ἑαυτόν)", f"Book {ROMAN[b]}"],
            line_meta={"o": {"role": "original", "lang": "grc", "source_id": SRC_GRC}},
            lines=lines,
            texts=[{"role": "translation", "lang": "en", "source_id": SRC_ENG, "text": "\n".join(etexts)}],
            commentaries=com,
            notes=segnotes,
        ))
    meta = {
        "id": WORK,
        "title_zh": "沉思錄",
        "title_orig": "Τὰ εἰς ἑαυτόν",
        "title_en": "Meditations (The Thoughts of the Emperor Marcus Aurelius Antoninus)",
        "collection": "marcus-aurelius",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "羅馬皇帝馬可・奧理略寫給自己的私人札記，原非為出版而作；是羅馬帝國時期斯多葛倫理實踐最重要的第一手文獻之一。學派內沒有「正典」地位，但為後世閱讀最廣的斯多葛著作。",
        "date_zh": "約 170–180 年（馬可・奧理略在位期間，部分寫於多瑙河前線）。希臘文用 Leopold 1908 年 Teubner 校勘本。",
        "languages": ["grc", "en"],
        "sources": [SRC_GRC, SRC_ENG],
        "unitization_zh": "依 Leopold 校本的卷與則（chapter），一則一段，id 為 meditations.卷.則；較長的則若校本再分小節，希臘文按小節分行（行號「卷.則.節」）。英譯不分小節，整則作為一筆譯文。卷十二第 17、18 則因 Leopold 合併，併為一段（meditations.12.17-18）。",
        "coverage": {"complete": True, "scope_zh": "全部 12 卷 486 則（Leopold 編號；傳統編號 487 則，因 12.17–18 合併），希臘原文與英譯皆全", "excluded_zh": None},
        "translation_note_zh": "英譯為 George Long（1862 年初版；Project Gutenberg #15877，所據印本未載明）。Long 的分則編號與 Leopold 校本逐卷一致（唯 12.18 見上）。Long 用方括號標示他補出的字（如 [I learned]），這是譯文原有的，保留。中文由整理者依希臘文與英譯轉述。",
        "notes": [
            f"Greek: J. H. Leopold, M. Antoninus Imperator Ad se ipsum (Teubner 1908), Perseus canonical-greekLit {GREEK_TREE}tlg0562/tlg001 (tlg0562.tlg001.perseus-grc2.xml).",
            "English: George Long's translation as transcribed by Project Gutenberg (eBook #15877, ISO-8859-1 text from the PGLAF mirror). Only 'The Thoughts' (Books I–XII) is used; Long's Biographical Sketch, his essay on the Philosophy of Marcus Aurelius and the Index of Terms are not segmented.",
            "Cleaning (Greek): TEI markup stripped; " + f"{STATS.get('grc_add', 0)} <add> rendered ⟨..⟩, {STATS.get('grc_del', 0)} <del> rendered [..]; <lb/> in verse quotations kept as line breaks.",
            "Cleaning (English): Project Gutenberg header/footer and front matter dropped; section numbers ('2. ', '3. ' …) removed from the start of paragraphs (they are the locators; Book I.1 etc. are unnumbered in the eBook); "
            f"{STATS.get('eng_footnote_markers', 0)} footnote markers [A]–[E] removed from the text and the footnotes moved to commentaries (george-long); "
            "Project Gutenberg italics underscores (_…_) removed; wrapped prose lines joined with spaces, indented (verse) lines and paragraph breaks kept as line breaks; '--' (the eBook's dash) kept as it is.",
        ],
    }
    return meta, segs
