"""Cicero, De officiis: Miller's Latin (Perseus lat2) + Miller's English (Perseus eng1), aligned by section."""
from __future__ import annotations

import tei
from common import CACHE, LATIN_TREE, ROMAN, SYSTEM, TRADITION, ZH_NUM, segment

LAT = "perseus-latinLit/data/phi0474/phi055/phi0474.phi055.perseus-lat2.xml"
ENG = "perseus-latinLit/data/phi0474/phi055/phi0474.phi055.perseus-eng1.xml"
SRC_LAT = "perseus-lat-cicero-off-miller"
SRC_ENG = "perseus-en-miller-cicero-off"
WORK = "cicero-officiis"
STATS: dict[str, int] = {}
GAPS: list[str] = []
BOOK_HEAD = {1: "Liber Primus", 2: "Liber Secundus", 3: "Liber Tertius"}


def _add(st: dict, prefix: str) -> None:
    for k, v in st.items():
        STATS[prefix + k] = STATS.get(prefix + k, 0) + v


def latin():
    """{book: [(section, text, [(chapter, offset)])]}"""
    root = tei.parse(CACHE / LAT)
    ed = tei.children(tei.body(root), "div")[0]
    out = {}
    for bk in tei.children(ed, "div", "book"):
        b = int(bk.get("n"))
        secs = []
        for sec in tei.children(bk, "div", "section"):
            r = tei.Renderer(markers=True)
            raw = r.inner(sec)
            assert not r.notes
            _add(r.stats, "lat_")
            if r.stats.get("gap"):
                GAPS.append(f"{b}.{sec.get('n')}")
            txt, _, ms = tei.finish_piece(raw)
            chs = [(int(n), off) for unit, n, off in ms if unit == "chapter"]
            STATS["lat_alt_milestones"] = STATS.get("lat_alt_milestones", 0) + sum(1 for u, _, _ in ms if u != "chapter")
            secs.append((int(sec.get("n")), txt, chs))
        out[b] = secs
    return out


def english():
    """{book: {section: (text, [notes (type, text)], [(chapter, offset)])}}"""
    root = tei.parse(CACHE / ENG)
    tr = tei.children(tei.body(root), "div")[0]
    out = {}
    heads = {1: "Book I:", 2: "Book II:", 3: "Book III:"}
    for b, bk in enumerate(tei.children(tr, "div", "book"), 1):
        # the third English book div is labelled n="1" in the Perseus file: number by position, check the head
        head = "".join(bk.find(tei.TEI + "head").itertext())
        assert head.startswith(heads[b]), (b, head)
        if bk.get("n") != str(b):
            STATS["eng_book_n_mislabelled"] = STATS.get("eng_book_n_mislabelled", 0) + 1
        r = tei.Renderer(quotes="english", markers=True)
        raw = "".join(r.node(ch) + (ch.tail or "") for ch in bk if tei.local(ch.tag) != "head")
        _add(r.stats, "eng_")
        secs = {}
        for n, piece in tei.split_markers(raw, "section"):
            txt, note_ix, ms = tei.finish_piece(piece)
            if n is None:
                assert not txt.strip(), (b, txt[:80])
                continue
            secs[int(n)] = (txt, [r.notes[i] for i in note_ix],
                            [(int(x), off) for unit, x, off in ms if unit == "chapter"])
        out[b] = secs
    return out


def build() -> tuple[dict, list[dict]]:
    lat = latin()
    eng = english()
    segs = []
    for b in (1, 2, 3):
        lsecs = lat[b]
        esecs = eng[b]
        assert [s for s, _, _ in lsecs] == sorted(esecs), (b, set(s for s, _, _ in lsecs) ^ set(esecs))
        # chapter in which each section begins (a chapter that starts mid-section begins with the next section)
        chapter_of = {}
        cur = 0
        mid = {}
        for s, _, chs in lsecs:
            begins = cur
            for c, off in chs:
                if off == 0:
                    begins = c
                else:
                    mid[c] = (s, off)
                cur = c
            chapter_of[s] = begins
        groups: dict[int, list[int]] = {}
        for s, _, _ in lsecs:
            groups.setdefault(chapter_of[s], []).append(s)
        lmap = {s: t for s, t, _ in lsecs}
        for c in sorted(groups):
            ss = groups[c]
            starts_inside = [x for x in sorted(mid) if mid[x][0] in ss]
            first, last = ss[0], ss[-1]
            sid = f"{WORK}.{b}.{first:03d}" + (f"-{last:03d}" if last != first else "")
            conv = f"{b}.{first}" + (f"–{last}" if last != first else "")
            lines, marg, foot = [], [], []
            for s in ss:
                etxt, notes, _ = esecs[s]
                lines.append({"ref": f"{b}.{s}", "o": lmap[s], "en": etxt})
                for typ, nt in notes:
                    (marg if typ == "marg" else foot).append(nt)
            com = []
            if marg:
                com.append({"interpreter_ref": "walter-miller", "source_id": SRC_ENG, "lang": "en", "blocks": marg,
                            "layer": "scholarly",
                            "note": "Walter Miller's marginal summaries (printed in the margin of the Loeb translation), in order."})
            if foot:
                com.append({"interpreter_ref": "walter-miller", "source_id": SRC_ENG, "lang": "en", "blocks": foot,
                            "layer": "scholarly", "note": "Walter Miller's footnotes to the translation, in order."})
            chap_list = [x for x in [c] + starts_inside if x]
            chap_str = ", ".join(tei_roman(x) for x in chap_list)
            segnotes = []
            if c in mid:
                segnotes.append(f"Chapter {tei_roman(c)} begins inside section {b}.{mid[c][0]} (kept whole in the previous segment); "
                                f"this segment starts with section {b}.{first}, the first section that begins in chapter {tei_roman(c)}.")
            for x in starts_inside:
                segnotes.append(f"Chapter {tei_roman(x)} begins inside section {b}.{mid[x][0]} "
                                f"(after {mid[x][1]} characters of the Latin); the section is kept whole in this segment.")
            segs.append(segment(
                id=sid, work=WORK,
                label=f"Cicero, De officiis {conv} (cap. {chap_str})" if chap_list else f"Cicero, De officiis {conv}",
                label_zh=f"西塞羅《論義務》卷{ZH_NUM[b]}第 {first}" + (f"–{last}" if last != first else "") + " 節",
                tradition=TRADITION, system=SYSTEM,
                locators={"conventional": f"Off. {conv}",
                          "chapter": f"{b}.{chap_str}" if chap_list else None,
                          "cts": f"urn:cts:latinLit:phi0474.phi055:{b}.{first}" + (f"-{b}.{last}" if last != first else "")},
                group=f"{WORK}.{b}",
                context=["De officiis", BOOK_HEAD[b]],
                line_meta={"o": {"role": "original", "lang": "la", "source_id": SRC_LAT},
                           "en": {"role": "translation", "lang": "en", "source_id": SRC_ENG}},
                lines=lines, commentaries=com, notes=segnotes,
            ))
            if segs[-1]["locators"].get("chapter") is None:
                segs[-1]["locators"].pop("chapter")
    meta = {
        "id": WORK,
        "title_zh": "論義務",
        "title_orig": "De officiis",
        "title_en": "On Duties",
        "collection": "cicero",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "西塞羅寫給兒子馬庫斯的倫理論著，自言第一、二卷主要依循斯多葛學者帕奈提烏斯（Panaetius）的《論義務》（Περὶ τοῦ καθήκοντος），第三卷則自行補足帕奈提烏斯未完成的「道德之善與利益的衝突」問題（參考 Posidonius、Hecaton 等）。西塞羅本人屬學園派（Academic）懷疑論，此書是羅馬式、折衷的斯多葛倫理（Panaetian Stoicism）；歸入 stoicism 以便比較，但不代表正統早期斯多葛學說。",
        "date_zh": "前 44 年秋冬（凱撒遇刺後、西塞羅被殺前一年）。拉丁文與英譯皆用 Walter Miller 1913 年 Loeb 版。",
        "languages": ["la", "en"],
        "sources": [SRC_LAT, SRC_ENG],
        "unitization_zh": "以傳統的章（caput）為單位、以節（section）為最小行：每段收一章所含的各節，id 為 cicero-officiis.卷.首節-末節（三位數）。有 24 處章界落在某節中間，該節整節歸入它開頭所屬的章，段落 notes 記明。拉丁文與英譯逐節對齊。",
        "coverage": {"complete": True, "scope_zh": "全部 3 卷 371 節（拉丁原文與 Miller 英譯皆全）", "excluded_zh": None},
        "translation_note_zh": "英譯為 Walter Miller（Loeb 1913，譯者 1949 年卒，已屬公有領域）。Miller 的頁邊摘要與腳注收入 commentaries（walter-miller）。中文由整理者依拉丁文與英譯轉述。",
        "notes": [
            "Eclectic text: Cicero (an Academic sceptic) states that Books I–II follow the Stoic Panaetius' Περὶ τοῦ καθήκοντος, with his own judgement and additions, and that Book III treats the conflict of the honestum and the utile which Panaetius left unfinished. Classified under `stoicism` (Panaetian / Roman Stoicism) for comparison; claims drawn from it should be read as Cicero's Roman adaptation.",
            f"Latin and English: Walter Miller, Cicero De officiis (Loeb 1913), Perseus canonical-latinLit {LATIN_TREE}phi0474/phi055 (perseus-lat2 and perseus-eng1).",
            "Alignment: each Latin <div subtype='section'> is paired with the English text between <milestone unit='section'> n and n+1; all 371 sections present on both sides. Chapter (caput) starts are taken from <milestone unit='chapter'> in the Latin; the 5 'alt_section' / 1 'alt_chpater' milestones and labels such as '(15)' (alternative numbering) are not used.",
            "Cleaning (Latin): TEI markup stripped; " + f"{STATS.get('lat_del', 0)} <del> rendered [..]; {STATS.get('lat_gap', 0)} <gap reason='omitted'/> without printed form dropped (" + ", ".join(GAPS) + "); verse lines kept as line breaks; no quotation marks added for <q> (the file encodes quotation marks as markup).",
            "Cleaning (English): TEI markup stripped; quotations encoded as <quote> rendered with “ ” (nested ‘ ’), as printed; "
            f"{STATS.get('eng_betacode', 0)} Greek words that the Perseus file stores in Beta Code (xml:lang='greek', e.g. kato/rqwma) transcoded mechanically to Unicode Greek (κατόρθωμα); "
            "marginal summaries (<note type='marg'>) and footnotes moved to commentaries (walter-miller); page breaks dropped. "
            "The Perseus English file labels its third book <div> n='1'; book divs were numbered by position and checked against their headings (Book I/II/III).",
        ],
    }
    return meta, segs


def tei_roman(n: int) -> str:
    from common import roman
    return roman(n)
