"""Westminster Larger (1648) and Shorter (1647) Catechisms from EEBO-TCP A80320 (London, [1649]).

The TCP transcription is a diplomatic, double-keyed transcription released under CC0.
Cleaning (recorded in the work notes):
  * TEI markup removed; italics/decorated initials flattened (a decorated initial keeps the
    printed letters, e.g. "WHat").
  * Marginal Scripture-proof notes (<note place="margin">) removed from the Q/A text and kept
    separately in the segment field `scripture_proofs` (mark letter + reference as printed).
  * End-of-line hyphenation (<g ref="char:EOLhyphen"/>, "char:EOLunhyphen") joined.
  * Long s (ſ) rendered as s.  Nothing else is modernised.
  * Characters the TCP keyers could not read (<gap>) are kept as the TCP's own placeholder
    ("•" per illegible letter, "〈…〉" for a longer span).  "▪" is TCP's sign for an
    unidentifiable punctuation mark and is kept.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

from common import (ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, read_bytes,
                    sha256_file, ws)

NS = "{http://www.tei-c.org/ns/1.0}"
TCP_FILE = "tcp/A80320.xml"
SOURCE_ID = "tcp-a80320"


def _flatten(el, notes: list | None) -> str:
    out: list[str] = []

    def emit(s):
        if s:
            out.append(s)

    def rec(e):
        tag = e.tag.replace(NS, "")
        if tag == "note":
            if notes is not None:
                notes.append({"mark": (e.get("n") or "").replace("ſ", "s"), "ref": _flatten(e, None)})
            emit("\u0001")
        elif tag in ("pb", "milestone"):
            pass
        elif tag == "lb":
            emit(" ")
        elif tag == "g":
            ref = e.get("ref", "")
            if ref in ("char:EOLhyphen", "char:EOLunhyphen"):
                emit("\u0000")
            else:
                emit(e.text or "")
        elif tag == "gap":
            d = e.find(NS + "desc")
            emit(d.text if d is not None and d.text else "〈…〉")
        else:
            emit(e.text)
            for c in e:
                rec(c)
        emit(e.tail)

    emit(el.text)
    for c in el:
        rec(c)
    s = "".join(out)
    s = re.sub(r"\s*\u0000\s*", "", s)
    s = re.sub(r"\s*\u0001", "", s)
    s = s.replace("ſ", "s")
    return ws(s)


def _blocks(textdiv):
    """(kind, text, notes, page) for head/p/list/item children of question divs, in order."""
    page = None
    out = []
    for el in textdiv.iter():
        tag = el.tag.replace(NS, "")
        if tag == "pb" and el.get("n"):
            page = el.get("n")
        if tag == "div" and el.get("type") == "question":
            for c in el:
                ctag = c.tag.replace(NS, "")
                if ctag == "pb" and c.get("n"):
                    page = c.get("n")
                    continue
                if ctag in ("head", "p", "list", "q", "lg"):
                    notes: list = []
                    txt = _flatten(c, notes)
                    # a pb inside the block: the block starts on the current page
                    out.append((ctag, txt, notes, page))
                    for pb in c.iter(NS + "pb"):
                        if pb.get("n"):
                            page = pb.get("n")
    return out


Q_RE = re.compile(r"^Q\s*[.▪,:]?\s")
A_RE = re.compile(r"^A\s*[.▪,:]?\s")


def _parse_qa(blocks):
    items = []
    cur = None
    expect_q = False
    for kind, txt, notes, page in blocks:
        if not txt:
            continue
        if kind == "head" and txt.rstrip(".").upper() == "QUESTION":
            expect_q = True
            cur = {"q": [txt], "a": [], "proofs": [], "page": page, "state": "q"}
            items.append(cur)
            continue
        if Q_RE.match(txt) or (expect_q and not A_RE.match(txt)):
            if expect_q and cur and cur["state"] == "q" and not cur["a"] and len(cur["q"]) == 1:
                cur["q"].append(txt)          # "QUESTION." + first question
            else:
                cur = {"q": [txt], "a": [], "proofs": [], "page": page, "state": "q"}
                items.append(cur)
            cur["proofs"] += notes
            expect_q = False
            continue
        if A_RE.match(txt):
            cur["a"].append(txt)
            cur["state"] = "a"
            cur["proofs"] += notes
            continue
        # continuation of the current question or answer
        cur[cur["state"]].append(txt)
        cur["proofs"] += notes
    return items


def _load():
    root = ET.fromstring(read_bytes(TCP_FILE))
    texts = [d for d in root.iter(NS + "div") if d.get("type") == "text"]
    heads = [_flatten(d.find(NS + "head"), None) if d.find(NS + "head") is not None else "" for d in texts]
    lc = [d for d, h in zip(texts, heads) if h.startswith("The LARGER CATECHISM") or h.startswith("Having seen")]
    sc = [d for d, h in zip(texts, heads) if h.startswith("THE SHORTER CATECHISM")]
    lc_heads = [h for h in heads if h.startswith("The LARGER CATECHISM") or h.startswith("Having seen")]
    sc_heads = [h for h in heads if h.startswith("THE SHORTER CATECHISM")]
    return lc, lc_heads, sc, sc_heads


def _segments(prefix, work, items, label_en, label_zh, contexts, groups, conv):
    segs = []
    for i, it in enumerate(items, 1):
        q = " ".join(it["q"])
        a = "\n".join(it["a"])
        text = q + ("\n" + a if a else "")
        seg = {
            "id": f"{prefix}.Q{i:03d}",
            "work": work,
            "label": f"{label_en} Q. {i}",
            "label_zh": f"{label_zh}第 {i} 問",
            "tradition": TRADITION,
            "system": SYSTEM,
            "locators": {"conventional": f"{conv} {i}", "question": str(i),
                         "tcp_a80320_page": it["page"] or ""},
            "group": groups[i - 1],
            "context": contexts[i - 1],
            "texts": [{"role": "original", "lang": "en", "source_id": SOURCE_ID, "text": text}],
        }
        if it["proofs"]:
            seg["scripture_proofs"] = it["proofs"]
        segs.append(seg)
    return segs


def build():
    lc_divs, lc_heads, sc_divs, sc_heads = _load()
    lc_items = []
    lc_ctx = []
    lc_grp = []
    for part, (d, h) in enumerate(zip(lc_divs, lc_heads), 1):
        its = _parse_qa(_blocks(d))
        lc_items += its
        ctx = ["The Larger Catechism"] if part == 1 else ["The Larger Catechism", h]
        lc_ctx += [ctx] * len(its)
        lc_grp += [f"westminster-lc.part{part}"] * len(its)
    sc_items = []
    for d in sc_divs:
        sc_items += _parse_qa(_blocks(d))
    if len(lc_items) != 196 or len(sc_items) != 107:
        raise SystemExit(f"Westminster: expected 196/107 Q&A, got {len(lc_items)}/{len(sc_items)}")
    for it in lc_items + sc_items:
        if not it["a"]:
            raise SystemExit(f"Westminster: question without answer: {it['q']}")
    lc = _segments("westminster-lc", "westminster-lc", lc_items, "Westminster Larger Catechism",
                   "《西敏大要理問答》", lc_ctx, lc_grp, "WLC")
    sc = _segments("westminster-sc", "westminster-sc", sc_items, "Westminster Shorter Catechism",
                   "《西敏小要理問答》", [["The Shorter Catechism"]] * len(sc_items),
                   ["westminster-sc"] * len(sc_items), "WSC")
    n_gap_lc = sum(s["texts"][0]["text"].count("•") for s in lc)
    n_gap_sc = sum(s["texts"][0]["text"].count("•") for s in sc)

    source = {
        "id": SOURCE_ID,
        "title": "The confession of faith and catechisms, agreed upon by the assembly of divines at "
                 "Westminster (London: Robert Bostock, [1649]) — EEBO-TCP transcription A80320",
        "urls": ["https://github.com/textcreationpartnership/A80320",
                 "https://raw.githubusercontent.com/textcreationpartnership/A80320/master/A80320.xml"],
        "retrieved_at": RETRIEVED_AT,
        "version": "EEBO-TCP Phase 2 (2013); GitHub textcreationpartnership/A80320 master",
        "sha256": {"A80320.xml": sha256_file(TCP_FILE)},
        "edition": "London: Printed for Robert Bostock, [1649] (Wing C5760; Thomason E1419_1); "
                   "contains the Larger and Shorter Catechisms as approved by the General Assembly "
                   "of the Kirk of Scotland",
        "translator": None,
        "language": "en",
        "license": "CC0 1.0 Public Domain Dedication (TCP keyboarded and encoded edition); the "
                   "17th-century text itself is public domain",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "redistributable": "yes",
        "attribution": "Text Creation Partnership (EEBO-TCP), University of Michigan / University of Oxford",
        "notes": [
            "Licence stated in the TEI header <availability> of A80320.xml: 'the Text Creation "
            "Partnership has waived all copyright and related or neighboring rights to this "
            "keyboarded and encoded edition ... CC0 1.0'.",
            "Diplomatic transcription from EEBO page images (image set 170670, British Library copy). "
            "Illegible characters are marked by the keyers (<gap>).",
        ],
    }

    common_notes = [
        "Text: EEBO-TCP A80320 (London, [1649]), the earliest complete printing of both catechisms "
        "available as a CC0 transcription; questions are unnumbered in this printing and were "
        "numbered here in order (numbering agrees with the standard numbering).",
        "Cleaning: TEI markup stripped; marginal Scripture-proof notes removed from the Q/A text and "
        "stored per segment in `scripture_proofs` (mark letter + reference exactly as printed, same "
        "cleaning); end-of-line hyphenation joined; long s (ſ) rendered as s; whitespace normalised; "
        "spaces left before punctuation by removed note anchors deleted. Original spelling, "
        "capitalisation and punctuation are otherwise unchanged (e.g. 'glorifie', 'Commandement').",
        "TCP placeholders kept verbatim: '•' = one illegible letter, '〈…〉' = longer illegible span, "
        "'▪' = unidentifiable punctuation mark.",
        "Paragraph breaks inside an answer (e.g. the rules of WLC 99) are kept as newlines; "
        "question and answer are separated by a newline and keep the printed labels 'Q.'/'A.' "
        "(the first question is headed 'QUESTION.' in the print).",
    ]
    meta_lc = {
        "id": "westminster-lc",
        "title_zh": "西敏大要理問答",
        "title_orig": "The Larger Catechism (Westminster Assembly)",
        "title_en": "Westminster Larger Catechism",
        "collection": "westminster-standards",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "catechism",
        "commentary_on": None,
        "interpreter": "westminster-assembly",
        "authority_zh": "西敏會議（1643–1652）擬定，1648 年經蘇格蘭教會總會核准；與《西敏信條》、《小要理問答》同為改革宗／長老會的信仰準則（附屬標準），在長老會傳統中具有教義規範地位，但位階在聖經之下。",
        "date_zh": "1647 年完成、呈交英國國會；1648 年蘇格蘭教會總會核准。此處文本為 1649 年倫敦印本（Robert Bostock 出版）。",
        "languages": ["en"],
        "sources": [SOURCE_ID],
        "unitization_zh": "一問一答為一個單位，依印本次序編號（Q001–Q196）；長答（如第 99 問的八條規則、十誡各問）不再切分。印本頁邊的經文證據不放入正文，另存於 scripture_proofs 欄位。",
        "coverage": {"complete": True, "scope_zh": "全部 196 問答", "excluded_zh": None},
        "translation_note_zh": "原文即英文（17 世紀拼寫，未現代化）；中文由整理者依原文轉述。",
        "notes": common_notes + [
            f"Illegible letters ('•') remaining in the Q/A text: {n_gap_lc}.",
            "Q91–196 follow the printed heading 'Having seen, what the Scriptures principally teach us "
            "to beleeve concerning God; it followes to consider, what they require as the duty of man.' "
            "(kept in `context`).",
            "WLC 109 in this printing still contains the phrase 'tolerating a false religion' (removed "
            "in the later American revision); this corpus follows the 17th-century text.",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    meta_sc = dict(meta_lc)
    meta_sc.update({
        "id": "westminster-sc",
        "title_zh": "西敏小要理問答",
        "title_orig": "The Shorter Catechism (Westminster Assembly)",
        "title_en": "Westminster Shorter Catechism",
        "authority_zh": "西敏會議擬定的簡明教理問答（供兒童與初學者），1648 年經蘇格蘭教會總會核准；改革宗／長老會的附屬信仰標準。",
        "date_zh": "1647 年完成；1648 年蘇格蘭教會總會核准。此處文本為 1649 年倫敦印本（與大要理問答同冊）。",
        "unitization_zh": "一問一答為一個單位，依印本次序編號（Q001–Q107）。印本頁邊的經文證據另存於 scripture_proofs 欄位。",
        "coverage": {"complete": True, "scope_zh": "全部 107 問答", "excluded_zh": None},
        "notes": common_notes + [f"Illegible letters ('•') remaining in the Q/A text: {n_gap_sc}."],
    })
    return [source], [(meta_lc, lc), (meta_sc, sc)]
