"""Epictetus, Encheiridion: Schenkl's Greek (Perseus grc2) + George Long's English (Perseus eng3)."""
from __future__ import annotations

import tei
from common import (CACHE, GREEK_TREE, SYSTEM, TRADITION, segment)

GRC = "perseus-greekLit/data/tlg0557/tlg002/tlg0557.tlg002.perseus-grc2.xml"
ENG = "perseus-greekLit/data/tlg0557/tlg002/tlg0557.tlg002.perseus-eng3.xml"
SRC_GRC = "perseus-grc-epictetus-schenkl"
SRC_ENG = "perseus-en-long-epictetus"
WORK = "enchiridion"


def chapters_grc() -> dict[int, list[tuple[str, str]]]:
    root = tei.parse(CACHE / GRC)
    ed = tei.children(tei.body(root), "div")[0]
    out: dict[int, list[tuple[str, str]]] = {}
    stats: dict[str, int] = {}
    for ch in tei.children(ed, "div", "chapter"):
        c = int(ch.get("n"))
        secs = []
        for sec in tei.children(ch, "div", "section"):
            txt, notes, st = tei.render(sec)
            assert not notes, (c, notes)
            for k, v in st.items():
                stats[k] = stats.get(k, 0) + v
            secs.append((sec.get("n"), txt))
        out[c] = secs
    chapters_grc.stats = stats
    return out


def chapters_eng() -> dict[int, tuple[str, list[str]]]:
    root = tei.parse(CACHE / ENG)
    tr = tei.children(tei.body(root), "div")[0]
    out = {}
    stats: dict[str, int] = {}
    for ch in tei.children(tr, "div", "chapter"):
        txt, notes, st = tei.render(ch, quotes="english")
        for k, v in st.items():
            stats[k] = stats.get(k, 0) + v
        out[int(ch.get("n"))] = (txt, [n for _, n in notes])
    chapters_eng.stats = stats
    return out


def build() -> tuple[dict, list[dict]]:
    grc = chapters_grc()
    eng = chapters_eng()
    assert sorted(grc) == list(range(1, 54)) == sorted(eng), (sorted(grc), sorted(eng))
    segs = []
    n_notes = 0
    for c in range(1, 54):
        secs = grc[c]
        etxt, enotes = eng[c]
        n_notes += len(enotes)
        refs = f"{c}.{secs[0][0]}–{c}.{secs[-1][0]}" if len(secs) > 1 else f"{c}.{secs[0][0]}"
        com = []
        if enotes:
            com.append({"interpreter_ref": "george-long", "source_id": SRC_ENG, "lang": "en",
                        "blocks": enotes, "layer": "scholarly",
                        "note": "George Long's footnotes to his translation (1877; Bell 1890 printing), in order of their anchors in this chapter."})
        segs.append(segment(
            id=f"enchiridion.{c:02d}", work=WORK,
            label=f"Epictetus, Encheiridion {c}",
            label_zh=f"愛比克泰德《手冊》第 {c} 章",
            tradition=TRADITION, system=SYSTEM,
            locators={"conventional": f"Ench. {c}", "sections": refs,
                      "cts": f"urn:cts:greekLit:tlg0557.tlg002:{c}"},
            group=WORK,
            context=["Encheiridion (Ἐγχειρίδιον)"],
            line_meta={"o": {"role": "original", "lang": "grc", "source_id": SRC_GRC}},
            lines=[{"ref": f"{c}.{n}", "o": t} for n, t in secs],
            texts=[{"role": "translation", "lang": "en", "source_id": SRC_ENG, "text": etxt}],
            commentaries=com,
        ))
    gs, es = chapters_grc.stats, chapters_eng.stats
    meta = {
        "id": WORK,
        "title_zh": "手冊（愛比克泰德）",
        "title_orig": "Ἐγχειρίδιον",
        "title_en": "The Encheiridion (Manual) of Epictetus",
        "collection": "epictetus",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "斯多葛學派晚期的入門要綱；阿里安（Arrian）從其師愛比克泰德的講論中摘編，為後世最通行的斯多葛實踐手冊（新柏拉圖派 Simplicius 曾為之作注）。不是經典意義上的「聖典」，而是學派內的權威教材。",
        "date_zh": "愛比克泰德約 50–135 年在世；《手冊》由阿里安約於 2 世紀前半編成。希臘文用 Schenkl 1916 年 Teubner 校勘本。",
        "languages": ["grc", "en"],
        "sources": [SRC_GRC, SRC_ENG],
        "unitization_zh": "依 Schenkl 校本的 53 章，一章一段；希臘文按校本的節（section）分行，行號為「章.節」。英譯不分節，整章作為一筆譯文。",
        "coverage": {"complete": True, "scope_zh": "全部 53 章（希臘原文與英譯皆全）", "excluded_zh": None},
        "translation_note_zh": "英譯採 George Long（1877 年初版；Perseus 所據為 1890 年 Bell 版）。選它而不選 Carter（1758）或 Higginson（1865）：Long 最貼近希臘原文，並在括號內附上 ὑπόληψις、ὁρμή、ἔκκλισις 等斯多葛術語原文，便於對照；章次與 Schenkl 校本一致；Perseus 提供逐章對齊的 TEI 檔與明確授權。Higginson 本是 Carter 譯本的修訂，Carter 文字典雅但較意譯。中文由整理者依希臘文與英譯轉述。",
        "notes": [
            f"Greek: H. Schenkl, Epicteti dissertationes ab Arriano digestae, editio maior (Teubner 1916), as encoded by the Perseus Digital Library (canonical-greekLit {GREEK_TREE}tlg0557/tlg002, file tlg0557.tlg002.perseus-grc2.xml).",
            f"English: George Long, The Discourses of Epictetus with the Encheiridion and Fragments (Perseus file tlg0557.tlg002.perseus-eng3.xml, from the London: George Bell and Sons 1890 printing; Perseus header: 'Perseus OCR', corrections status medium).",
            "Cleaning (Greek): TEI markup stripped; <lb/> inside verse quotations kept as line breaks; " + f"{gs.get('del', 0)} <del> rendered as [..] (ch. 23), {gs.get('choice', 0)} <choice> rendered with its <corr> (ὑδρεύσασθαι for the transcription error ὑθρεύσασθαι in ch. 7); no quotation marks added for <q> (the Perseus file declares quotation marks='none').",
            f"Cleaning (English): TEI markup stripped; quotations encoded as <q>/<quote> rendered with “ ” (nested ‘ ’), as printed; {es.get('note', 0)} anchored footnotes moved out of the running text into commentaries (george-long), keeping their order; one word hyphenated across a page break (philo-/sopher, ch. 32) rejoined; page breaks dropped. Long's own round brackets (glosses and Greek terms) are part of his text and kept. The note attached to the title (on Schweighaeuser's edition) is not attached to any chapter.",
        ],
    }
    return meta, segs
