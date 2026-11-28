#!/usr/bin/env python3
"""Build the 禮記 (work `liji`) from the cached downloads of group confucian-liji.

    python3 curation/phase3/acquire/confucian-liji/fetch.py     # once: downloads into .cache/
    python3 curation/phase3/acquire/confucian-liji/build.py     # deterministic, cache only

Inputs (all under .cache/sources/confucian-liji/):
  ws-liji/NN.json        zh.wikisource 禮記/<篇> (text of the 47 chapters)
  ws-zhengyi/*.json      zh.wikisource 禮記正義 / 禮記注疏 / 禮記註疏/王制 / 四庫全書本 卷14
                         (division into 節; 鄭玄注 for chapters 1-4)
  legge/*.htm            sacred-texts.com (archive mirror): Legge, The Lî Kî, SBE 27-28
and the reviewed alignment table alignment.json (+ corrections.py for the notes).

Outputs: data/corpus/sources/{ws-liji, ws-liji-zhengyi, ws-liji-zhushu, ws-liji-skqs,
st-legge-liki}.json, data/corpus/works/liji.json, data/corpus/segments/liji.json.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

from cekb.corpus3 import segment_display, write_source, write_work  # noqa: E402
from chapters import CHAPTERS, EXCLUDED, EXTRA_PAGES, ZHENGYI_PAGES, LEGGE_PAGES  # noqa: E402
from corrections import CORRECTIONS, OMITTED, STRADDLE  # noqa: E402
from legge import parse_book  # noqa: E402
from segment import chapter_segments  # noqa: E402
from wikitext import norm_index  # noqa: E402
from zhengyi import PAGES  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "confucian-liji"
RETRIEVED = "2026-11-19"
WORK = "liji"
SRC_TEXT, SRC_ZY, SRC_ZS, SRC_SK, SRC_EN = ("ws-liji", "ws-liji-zhengyi", "ws-liji-zhushu",
                                            "ws-liji-skqs", "st-legge-liki")
ROW = {r[0]: r for r in CHAPTERS}
STATS = {"units": 0, "located": 0, "unlocated": []}
ST_URL = "https://archive.sacred-texts.com/cfu/"
COLLATION_NOTE = ("Words in full-width brackets （…） are collation marks of the zh.wikisource "
                  "transcription (a displaced passage or a variant word shown at its alternative "
                  "position); they are kept as transcribed.")


def sha(data: bytes | str) -> str:
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def ws_record(sub: str, key: str) -> dict:
    return json.loads((CACHE / sub / f"{key}.json").read_text(encoding="utf-8"))


# ------------------------------------------------------------------ Legge
_BOOK_CACHE: dict[str, list] = {}
SCAN_ISSUES: dict[str, list[str]] = {}


def legge_for(n: int):
    _, name, book, sec, page, *_ = ROW[n]
    if book not in _BOOK_CACHE:
        html = (CACHE / "legge" / page.replace("/", "__")).read_text(encoding="utf-8")
        paras, issues = parse_book(html, book)
        _BOOK_CACHE[book] = paras
        SCAN_ISSUES[book] = issues
    paras = _BOOK_CACHE[book]
    return [p for p in paras if p.section == sec] if sec else list(paras)


def ref_label(p) -> str:
    s = f"Book {p.book}"
    if p.section:
        s += ", Supplementary section" if p.section == "Suppl" else f", Section {p.section}"
    if p.part:
        s += f", Part {p.part}"
    return s


def range_label(ps) -> str:
    if not ps:
        return ""
    first, last = ps[0], ps[-1]
    if ref_label(first) == ref_label(last):
        nums = f"¶{first.num}" if first is last else f"¶{first.num}–{last.num}"
        return f"{ref_label(first)}, {nums}"
    return f"{ref_label(first)}, ¶{first.num} – {ref_label(last).split(', ', 1)[-1]}, ¶{last.num}"


def gap_notes(lp) -> dict[str, str]:
    """Legge paragraphs whose following number is missing in the scan (key -> note)."""
    out = {}
    for a, b in zip(lp, lp[1:]):
        if (a.section, a.part) == (b.section, b.part) and b.num > a.num + 1:
            miss = ", ".join(f"¶{k}" for k in range(a.num + 1, b.num))
            out[a.key] = (f"In the sacred-texts scan Legge's {miss} carries no number, so its text is "
                          f"included in ¶{a.num} here ({ref_label(a)}).")
    return out


# ------------------------------------------------------------------ sources
def write_sources() -> None:
    bare_titles, bare_rev, bare_sha = [], {}, {}
    for n, name, *_ in CHAPTERS:
        rec = ws_record("ws-liji", f"{n:02d}")
        bare_titles.append(rec["title"])
        bare_rev[rec["title"]] = rec["revid"]
        bare_sha[rec["title"]] = sha(rec["content"])
    write_source({
        "id": SRC_TEXT,
        "title": "禮記 — zh.wikisource pages 禮記/<篇> (47 chapters)",
        "urls": ["https://zh.wikisource.org/wiki/%E7%A6%AE%E8%A8%98",
                 "https://zh.wikisource.org/w/api.php"],
        "retrieved_at": RETRIEVED,
        "version": "zh.wikisource page revisions listed in `revisions` (fetched with the MediaWiki API)",
        "sha256": bare_sha,
        "revisions": bare_rev,
        "edition": ("Wikisource transcription of the received 49-chapter 禮記 (小戴禮記), one page per "
                    "chapter; the pages do not name their base edition (Textquality 75%). 禮記/緇衣 is an "
                    "emended text: five readings were changed after the Guodian, Shanghai Museum and "
                    "Tsinghua manuscripts, each documented in a note of the page (reproduced in the "
                    "segment notes). Collation marks （…） mark displaced or variant words."),
        "translator": None, "language": "lzh",
        "license": ("Classical text: public domain (pages tagged PD-old). Wikisource transcription: "
                    "CC BY-SA 4.0 (Wikimedia Terms of Use)."),
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Pages used: " + "、".join(bare_titles) + ".",
                  "Licence statement: {{PD-old}} on every page; site licence CC BY-SA 4.0 "
                  "(https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use).",
                  "sha256 = hash of each page's wikitext as returned by the API (UTF-8)."],
    })

    zy_rev, zy_sha, zy_titles = {}, {}, []
    for key, title in ZHENGYI_PAGES:
        rec = ws_record("ws-zhengyi", key)
        zy_rev[rec["title"]] = rec["revid"]
        zy_sha[rec["title"]] = sha(rec["content"])
        zy_titles.append(rec["title"] + (f" (via {title})" if rec.get("redirected") else ""))
    write_source({
        "id": SRC_ZY,
        "title": "禮記正義 (鄭玄注, 孔穎達疏) — zh.wikisource subpages 禮記正義/01–63",
        "urls": ["https://zh.wikisource.org/wiki/%E7%A6%AE%E8%A8%98%E6%AD%A3%E7%BE%A9"],
        "retrieved_at": RETRIEVED,
        "version": "zh.wikisource page revisions listed in `revisions`",
        "sha256": zy_sha, "revisions": zy_rev,
        "edition": ("Wikisource transcription of 禮記注疏/禮記正義 in the 63-卷 arrangement. 卷1–14 (曲禮上 "
                    "to 檀弓下) are punctuated and mark the 經 ({{yw}}) and the 鄭玄注 ({{*}} before 【疏】); "
                    "the other pages run 經 and 注 together and only mark each 孔穎達疏 with [疏]. "
                    "Several subpages redirect to 禮記注疏/NN.x. 王制 and the 孟春 part of 月令 are not "
                    "in this set."),
        "translator": None, "language": "lzh",
        "license": ("Classical text and commentary: public domain (PD-old). Wikisource transcription: "
                    "CC BY-SA 4.0."),
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Used for (1) the division of every chapter (except 王制 and 月令 孟春) into the units "
                  "(節) of the commentary, and (2) the 鄭玄注 of 曲禮上, 曲禮下, 檀弓上 and 檀弓下 (卷1–14), "
                  "the only pages where 注 is separated from 經 by the transcription itself.",
                  "Pages: " + "; ".join(zy_titles) + "."],
    })
    rec = ws_record("ws-zhengyi", "zhushu-wangzhi")
    write_source({
        "id": SRC_ZS,
        "title": "禮記註疏/王制 — zh.wikisource",
        "urls": ["https://zh.wikisource.org/wiki/%E7%A6%AE%E8%A8%98%E8%A8%BB%E7%96%8F/%E7%8E%8B%E5%88%B6"],
        "retrieved_at": RETRIEVED, "version": f"revision {rec['revid']} ({rec['timestamp']})",
        "sha256": {rec["title"]: sha(rec["content"])},
        "edition": "Wikisource transcription of 禮記註疏 (經, ○注, ○音義, 疏), chapter 王制",
        "translator": None, "language": "lzh",
        "license": "Public domain text; Wikisource transcription CC BY-SA 4.0.",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes", "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Used only for the division of 王制 into units (one 經+注 line per unit, each followed "
                  "by its 疏); no text from it is stored."],
    })
    rec = ws_record("ws-zhengyi", "skqs-14")
    write_source({
        "id": SRC_SK,
        "title": "禮記注疏 (四庫全書本)/卷14 — zh.wikisource",
        "urls": ["https://zh.wikisource.org/wiki/%E7%A6%AE%E8%A8%98%E6%B3%A8%E7%96%8F_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B714"],
        "retrieved_at": RETRIEVED, "version": f"revision {rec['revid']} ({rec['timestamp']})",
        "sha256": {rec["title"]: sha(rec["content"])},
        "edition": "Unpunctuated transcription of the 四庫全書 edition of 禮記注疏, 卷14 (月令, 孟春)",
        "translator": None, "language": "lzh",
        "license": "Public domain text; Wikisource transcription CC BY-SA 4.0.",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "redistributable": "yes", "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": ["Used only for the division of the 孟春 part of 月令 (each unit closed by 疏{{SK notes}}); "
                  "no text from it is stored."],
    })
    files = sorted(LEGGE_PAGES)
    write_source({
        "id": SRC_EN,
        "title": "James Legge (tr.), The Lî Kî, Sacred Books of the East 27–28 — sacred-texts.com transcription",
        "urls": [ST_URL + "liki/index.htm", ST_URL + "liki2/index.htm",
                 "https://sacred-texts.com/cfu/liki/index.htm"],
        "retrieved_at": RETRIEVED,
        "version": "SBE vol. 27 (Books I–X) and vol. 28 (Books XI–XLVI), Oxford: Clarendon Press, 1885; "
                   "sacred-texts.com etext by J. B. Hare (2000), static archive mirror",
        "sha256": {f: sha((CACHE / "legge" / f.replace("/", "__")).read_bytes()) for f in files},
        "edition": "The Sacred Books of the East, ed. F. Max Müller, vols. 27–28 (1885)",
        "translator": "James Legge (1815–1897)", "language": "en",
        "license": ("Public domain (published 1885; translator died 1897). sacred-texts.com: public-domain "
                    "files 'can be used for any purposes'; files prepared at sacred-texts may also be "
                    "licensed for commercial use, so use here is treated as non-commercial."),
        "license_url": "https://archive.sacred-texts.com/cnote.htm",
        "redistributable": "non_commercial",
        "attribution": "James Legge (tr.), The Lî Kî (SBE 27–28, 1885); etext: Internet Sacred Text Archive (J. B. Hare)",
        "notes": ["Pages: " + ", ".join(files) + " (Books XXVIII Kung Yung and XXXIX Tâ Hsio, i.e. 中庸 and "
                  "大學, belong to other works and were not used).",
                  "sha256 = hash of each downloaded HTML file (the files carry a per-request Cloudflare "
                  "script id, so a new download hashes differently although the text is the same)."],
    })


# ------------------------------------------------------------------ segments
def straddle_clause_ok(text: str, clause: str, where: str) -> bool:
    a, b = norm_index(text)[0], norm_index(clause)[0]
    return a.startswith(b) if where == "start" else a.endswith(b)


# Long units divided further at a sentence where one of Legge's paragraphs begins (checked by
# reading both texts): segment id -> [(opening words of the new part, Legge paragraph key)].
SPLITS: dict[str, list[tuple[str, str]]] = {
    "liji.01.031": [("共食不飽", "I.SI.PIII.53"), ("侍飲於長者", "I.SI.PIII.60")],
    "liji.01.048": [("客車不入大門", "I.SI.PV.36"), ("國君不乘奇車", "I.SI.PV.43")],
    "liji.04.013": [("辟踊，哀之至也", "II.SII.PI.28"), ("既封，主人贈", "II.SII.PI.35")],
    "liji.05.042": [("命鄉論秀士", "III.SIV.3"), ("將出學", "III.SIV.5")],
    "liji.05.044": [("成獄辭", "III.SIV.14"), ("析言破律", "III.SIV.16")],
    "liji.11.041": [("詔祝於室", "IX.SIII.18"), ("明水涚齊", "IX.SIII.22")],
    "liji.24.036": [("曾子曰：「身也者", "XXI.SII.11"), ("曾子曰：「夫孝", "XXI.SII.12"),
                    ("曾子曰：「樹木以時伐焉", "XXI.SII.13")],
    "liji.28.004": [("子貢退，言游進曰", "XXV.6"), ("子曰：「明乎郊社之義", "XXV.7"),
                    ("子曰：「禮者何也", "XXV.8")],
    "liji.36.001": [("傳曰：母出", "XXXIII.5"), ("麻之有本者", "XXXIII.9"), ("君爲天子三年", "XXXIII.13")],
    "liji.37.001": [("父母之喪，既虞、卒哭，疏食水飲", "XXXIV.5"), ("斬衰三升。齊衰四升", "XXXIV.8")],
}


def build_chapter(n: int, table: list[dict]) -> list[dict]:
    _, name, book, sec, page, rom, en_title = ROW[n]
    segs, units, locs = chapter_segments(CACHE, n)
    STATS["units"] += len(units)
    STATS["located"] += sum(1 for pos, _ in locs if pos is not None)
    STATS["unlocated"] += [f"{name}: {units[i].jing[:8]}…" for i, (pos, _) in enumerate(locs) if pos is None]
    lp = legge_for(n)
    by_key = {p.key: p for p in lp}
    by_short = {_short(p): p for p in lp}
    gaps = gap_notes(lp)
    base = [f"liji.{n:02d}.{k:03d}" for k in range(1, len(segs) + 1)]
    # ---- validate the reviewed table against the current segments / paragraphs
    expect_seg, used = 1, []
    for row in table:
        a, b = row["segs"]
        if a != expect_seg or b < a:
            raise SystemExit(f"chapter {n}: alignment rows not contiguous at segment {a}")
        if segs[a - 1].text[:8] != row["zh_start"]:
            raise SystemExit(f"chapter {n}: segment {a} no longer starts with {row['zh_start']!r}")
        used += row["legge"]
        expect_seg = b + 1
    if expect_seg != len(segs) + 1:
        raise SystemExit(f"chapter {n}: alignment covers {expect_seg - 1} of {len(segs)} segments")
    if used != [p.key for p in lp]:
        raise SystemExit(f"chapter {n}: alignment does not use Legge's paragraphs exactly once, in order")
    holder, group_of = {}, {}
    for row in table:
        a, b = row["segs"]
        group_of[a] = row
        for k in range(a, b + 1):
            holder[k] = a

    # ---- divide the long units listed in SPLITS into parts
    parts: dict[int, list[dict]] = {}
    for k, seg in enumerate(segs, 1):
        sp = SPLITS.get(base[k - 1])
        if not sp:
            parts[k] = [{"id": base[k - 1], "text": seg.text, "legge": None}]
            continue
        row = group_of.get(k)
        if row is None or row["segs"] != [k, k]:
            raise SystemExit(f"{base[k - 1]}: only a segment that is a group of its own can be divided")
        cuts, keys = [0], [row["legge"][0]]
        for opening, key in sp:
            if seg.text.count(opening) != 1:
                raise SystemExit(f"{base[k - 1]}: opening {opening!r} must occur exactly once")
            cuts.append(seg.text.index(opening))
            keys.append(key)
        if cuts != sorted(cuts) or [row["legge"].index(x) for x in keys] != sorted(row["legge"].index(x) for x in keys):
            raise SystemExit(f"{base[k - 1]}: split points out of order")
        cuts.append(len(seg.text))
        idx = [row["legge"].index(x) for x in keys] + [len(row["legge"])]
        parts[k] = [{"id": f"{base[k - 1]}.p{i + 1:02d}", "text": seg.text[cuts[i]:cuts[i + 1]].strip(),
                     "legge": row["legge"][idx[i]:idx[i + 1]]} for i in range(len(keys))]
    first = {k: v[0]["id"] for k, v in parts.items()}
    last = {k: v[-1]["id"] for k, v in parts.items()}

    out = []
    for k, seg in enumerate(segs, 1):
        h = holder[k]
        row = group_of[h]
        a, b = row["segs"]
        paras = [by_key[key] for key in row["legge"]]
        # notes that concern the whole segment (on its first or last part)
        head_notes, tail_notes = [], []
        if k == h and paras and b > a:
            head_notes.append(f"Legge's {range_label(paras)} translates {first[a]}–{last[b]} together "
                              f"(his paragraphs run across the boundaries of these units); the English is "
                              f"given here, on the first of them.")
        elif k != h and paras:
            head_notes.append(f"English: Legge's {range_label(paras)}, given with {first[h]}, translates "
                              f"{first[a]}–{last[b]} together, this segment included.")
        elif not paras:
            head_notes.append(f"No English: the sacred-texts transcription of Legge's Book {book} ends before "
                              f"this passage ({range_label(lp[-1:])} is the last paragraph it contains).")
        st = STRADDLE.get((n, k))
        if st:
            ref, clause, direction = st
            p = by_short[ref]
            label = f"{ref_label(p)}, ¶{p.num}"
            if direction == "next":
                if not straddle_clause_ok(segs[k].text, clause, "start"):
                    raise SystemExit(f"chapter {n}: straddle clause not at the start of segment {k + 1}")
                tail_notes.append(f"The last part of Legge's {label} (given with {first[h]}) renders the "
                                  f"opening words of {first[k + 1]}: 「{clause}」.")
            else:
                if not straddle_clause_ok(segs[k - 2].text, clause, "end"):
                    raise SystemExit(f"chapter {n}: straddle clause not at the end of segment {k - 1}")
                head_notes.append(f"Legge's {label} (given with {first[h]}) begins with the closing words "
                                  f"of {last[k - 1]}: 「{clause}」.")
        for (cn, ck), (ref, clause, direction) in STRADDLE.items():
            if cn != n:
                continue
            p = by_short[ref]
            label = f"{ref_label(p)}, ¶{p.num}"
            if direction == "next" and ck + 1 == k:
                head_notes.append(f"Its opening words 「{clause}」 are rendered at the end of Legge's {label}, "
                                  f"given with {first[holder[ck]]}.")
            if direction == "prev" and ck - 1 == k:
                tail_notes.append(f"Its closing words 「{clause}」 are rendered at the start of Legge's {label}, "
                                  f"given with {first[holder[ck]]}.")
        if (n, k) in OMITTED:
            head_notes.append(f"Legge's translation does not render 「{OMITTED[(n, k)]}」.")
        # 鄭玄注 blocks: to the part that holds the 經 phrase each block follows
        zhu_by_part = [[] for _ in parts[k]]
        if seg.zhu:
            norms = [norm_index(pt["text"])[0] for pt in parts[k]]
            cur = 0
            for block, after in zip(seg.zhu, seg.zhu_after):
                key_ = norm_index(after)[0][-6:]
                for j in range(cur, len(parts[k])):
                    if key_ and key_ in norms[j]:
                        cur = j
                        break
                zhu_by_part[cur].append(block)
        nparts = len(parts[k])
        for j, pt in enumerate(parts[k]):
            sid = pt["id"]
            context = ["禮記", name] + ([seg.heading] if seg.heading else [])
            label_suffix = f" ({j + 1}/{nparts})" if nparts > 1 else ""
            rec = {
                "id": sid, "work": WORK,
                "label": f"禮記・{name} {k}{label_suffix}",
                "label_zh": f"《禮記・{name}》第 {k} 段" + (f"之{'一二三四五六七八九'[j]}" if nparts > 1 else ""),
                "tradition": "confucianism", "system": "confucianism",
                "locators": {"conventional": f"{name} {k}" + (f".{j + 1}" if nparts > 1 else ""),
                             "zh_wikisource": f"禮記/{name}, paragraph {seg.para + 1}"},
                "group": f"liji.{n:02d}",
                "context": context,
                "texts": [{"role": "original", "lang": "lzh", "source_id": SRC_TEXT, "text": pt["text"]}],
            }
            notes = list(head_notes) if j == 0 else []
            my_paras = [by_key[x] for x in pt["legge"]] if pt["legge"] is not None else (paras if k == h else [])
            if paras:
                rec["locators"]["legge"] = range_label(my_paras if my_paras else paras)
            if my_paras:
                rec["texts"].append({"role": "translation", "lang": "en", "source_id": SRC_EN,
                                     "text": "\n".join(p.text for p in my_paras),
                                     "legge_paragraphs": [p.key for p in my_paras]})
                for p in my_paras:
                    if p.key in gaps:
                        notes.append(gaps[p.key])
            if nparts > 1:
                rec["locators"]["unit"] = base[k - 1]
                starts = [by_key[x["legge"][0]].num for x in parts[k][1:]]
                notes.append(f"Part {j + 1} of {nparts} of {base[k - 1]} (one 注疏 unit, divided where Legge's "
                             + ", ".join(f"¶{x}" for x in starts) + " begin).")
            if zhu_by_part[j]:
                rec["commentaries"] = [{
                    "interpreter_ref": "zheng-xuan", "source_id": SRC_ZY, "lang": "lzh",
                    "blocks": zhu_by_part[j], "layer": "tradition_commentary",
                    "note": (f"鄭玄注 as transcribed in 禮記正義/{units[seg.units[0]].page} (zh.wikisource): the "
                             "notes the transcription prints after the 經 of this passage, without the 孔穎達疏 "
                             "that follows them after 【疏】.")}]
            if j == 0:
                for note in seg.notes:
                    notes.append("Note of the zh.wikisource editor on this passage: " + note)
            if "（" in pt["text"]:
                notes.append(COLLATION_NOTE)
            if j == nparts - 1:
                notes += tail_notes
            if notes:
                rec["notes"] = notes
            out.append(rec)
    return out


def _short(p) -> str:
    s = ""
    if p.section:
        s += f"S{p.section}"
    if p.part:
        s += f"P{p.part}"
    return f"{s}¶{p.num}" if s else f"¶{p.num}"


# ------------------------------------------------------------------ work
def work_meta(n_segments: int) -> dict:
    return {
        "id": WORK, "title_zh": "禮記", "title_orig": "禮記",
        "title_en": "The Book of Rites (Lî Kî)",
        "collection": "wujing", "tradition": "confucianism", "system": "confucianism",
        "layer": "primary_text", "genre": "classic",
        "authority_zh": ("儒家五經之一（唐代列入九經，後為十三經）；漢儒傳習的四十九篇本（小戴《禮記》），"
                         "鄭玄作注、孔穎達作《正義》，歷代科舉及禮學的基本經典。"),
        "date_zh": ("各篇大抵成於戰國至西漢（約前4—前1世紀），作者多不可考；西漢戴聖編為四十九篇，"
                    "東漢鄭玄（127–200）作注。"),
        "languages": ["lzh", "en"],
        "sources": [SRC_TEXT, SRC_ZY, SRC_ZS, SRC_SK, SRC_EN],
        "unitization_zh": ("以中文維基文庫《禮記》各篇為底本，依《禮記正義》（鄭玄注、孔穎達疏）轉錄本所分之經文段落"
                           "（節）切分，《王制》依《禮記註疏》、《月令》孟春依四庫本《禮記注疏》卷十四；凡維基文庫原頁"
                           "分段處亦斷開。《坊記》《表記》各「子云／子曰／子言之」章、《哀公問》各「公曰」、《問喪》各"
                           "「或問曰」、《儒行》各「儒有」再依原文起首語細分；另有十個特長的節在 Legge 譯文分段處再分為 .p01、.p02…"
                           "等部分。段號依篇內次序編為 liji.篇號.段號（篇號依傳統四十九篇次序）。"),
        "coverage": {"complete": True,
                     "scope_zh": "《禮記》四十九篇中除《中庸》《大學》外的全部四十七篇，經文完整收錄。",
                     "excluded_zh": ("第31篇《中庸》、第42篇《大學》依分工另立作品（zhongyong、daxue），"
                                     "不在本作品內。")},
        "translation_note_zh": ("英譯為 James Legge《The Lî Kî》（1885，《東方聖書》第27–28卷，公有領域），"
                                "取自 sacred-texts.com 轉錄本；以 Legge 的段落為單位與中文段落對齊，"
                                "凡其段落跨越本書分段者，譯文置於該組第一段並於各段 notes 說明。"
                                "《喪服四制》末段（比終兹三節者…）在 sacred-texts 本中無譯文。"
                                "鄭玄注僅收《曲禮》上下、《檀弓》上下四篇：只有這四篇的維基文庫《禮記正義》"
                                "轉錄本明確區分經與注；其餘各篇的轉錄本經注連寫，未予析出。"),
        "notes": [
            "Chinese text: zh.wikisource pages 禮記/<篇> (revisions in source ws-liji). Cleaning: wiki "
            "markup removed (header/footer/licence templates, links, bold, <onlyinclude>); variant-reading "
            "templates {{另|A|B}} kept as A (the reading shown; B is an alternative in a tooltip); "
            "{{!|A|B}} kept as A; -{…}- conversion markup resolved to its zh-hant form; the editor's "
            "<ref> notes of 禮記/緇衣 removed from the text and reproduced in the segment notes; a "
            "paragraph consisting only of a bracketed collation insertion joined to the next segment.",
            "Collation marks （…） of the transcription are kept verbatim (see segment notes). The page "
            "禮記/緇衣 is an emended text (宋人 for 南人, 尹誥 for 尹吉 and three more readings after the "
            "excavated manuscripts); 禮記/玉藻 follows a rearranged order of passages.",
            f"Division: the 注疏 units were located in the 禮記 text by their opening words (variant "
            f"characters folded only for matching); {STATS['located']:,} of {STATS['units']:,} units were "
            f"found. Not found: {'; '.join(STATS['unlocated'])} (they stand elsewhere in the rearranged "
            f"玉藻 page, so their text is part of neighbouring segments).",
            "English: Legge's text as on sacred-texts.com (archive mirror). Cleaning: footnotes and "
            "footnote markers removed; page breaks joined; verse lines (<BR>) and paragraphs inside one "
            "numbered paragraph joined with spaces; Legge's editorial appendix to Book II not used; "
            "paragraph numbers moved into data (legge_paragraphs). Explicit corrections of scan defects "
            "(legge.py FIXES): footnotes printed without their markup dropped (Books III, IV, XLIV); a "
            "spurious '[1. ' before main text removed (Book XXI); two footnote numbers printed without "
            "brackets removed (Books I, III); four mis-scanned paragraph numbers read as the only number "
            "that fits the sequence (Book II '20.'->30 and '2S.'->23, Book XIX '2.'->12, Book XXIV "
            "'113.'->13). Five paragraph numbers are missing in the scan (III ¶18, XVIII i ¶3, XIX ¶35, "
            "XXX ¶22, XL ¶3); their text stays with the preceding paragraph (noted on the segments). "
            "Other OCR errors (e.g. 'Lift' for Lû, 't6' for 'to', '{???}') are kept as transcribed.",
            f"Alignment: proposed by a length/anchor dynamic programme and then checked group by group by "
            f"reading both texts; {sum(len(v) for v in CORRECTIONS.values())} reviewed corrections and "
            f"{len(STRADDLE)} notes on Legge paragraphs that straddle a unit boundary are in "
            f"curation/phase3/acquire/confucian-liji/corrections.py; the final table is alignment.json.",
            "鄭玄注: chapters 1–4 only, from 禮記正義 卷1–14 on zh.wikisource ({{*|…}} before 【疏】).",
        ],
        "acquired_by": "agent:claude-opus-5-5", "acquired_at": RETRIEVED,
        "script": "curation/phase3/acquire/confucian-liji/build.py",
    }


def _fresh_output() -> None:
    """Remove this script's own previous output unless it is committed (committed segment records
    are immutable and write_work() carries them over unchanged)."""
    import subprocess
    seg_file = ROOT / "data" / "corpus" / "segments" / f"{WORK}.json"
    if not seg_file.exists():
        return
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch",
                              str(seg_file.relative_to(ROOT))], capture_output=True).returncode == 0
    if not tracked:
        seg_file.unlink()


def main() -> None:
    table = json.loads((HERE / "alignment.json").read_text(encoding="utf-8"))["chapters"]
    _fresh_output()
    write_sources()
    segments: list[dict] = []
    for n, *_ in CHAPTERS:
        segments += build_chapter(n, table[str(n)])
    path = write_work(work_meta(len(segments)), segments)
    print(f"wrote {len(segments)} segments to {path.relative_to(ROOT)}")
    if "--show" in sys.argv:
        for sid in ("liji.01.003", "liji.06.005", "liji.30.002", "liji.33.024"):
            seg = next(s for s in segments if s["id"] == sid)
            print(segment_display(seg)[:1500])
            print()


if __name__ == "__main__":
    main()
