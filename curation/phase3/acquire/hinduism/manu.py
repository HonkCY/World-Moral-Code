"""Manusmṛti: GRETIL Sanskrit (Yano & Ikari, Kullūka text) + G. Bühler, SBE 25 (sacred-texts).

Line-aligned: one line per verse (ref = chapter.verse in the Kullūka/vulgate numbering used by
GRETIL), keys `o` (Sanskrit) and `en` (Bühler).  Segments are topical groups of <= 15 verses
(see grouping.py and the overrides below).
"""

from __future__ import annotations

import re

import common as C
import grouping

XID = "{http://www.w3.org/XML/1998/namespace}id"
TEI_FILE = "sa_manusmRti.xml"
EN_PAGES = [f"hin/manu/manu{i:02d}.htm" for i in range(1, 13)]

# Bühler's numbering differs from GRETIL's Kullūka numbering only here:
#  * XI: Bühler 11.52 ("The stealer of a lamp will become blind ...") has no counterpart in the
#    GRETIL text; from there on Bühler n = GRETIL n-1.
#  * VI: Bühler prints 6.76-77 as one paragraph.
BUHLER_EXTRA = {(11, 52)}          # Bühler verses without Sanskrit counterpart
BUHLER_RANGES = {(6, 76): 77}      # Bühler "76-77." covers GRETIL 6.76 and 6.77

# Two GRETIL xml:id typos (the verses are in their right place; only the id is wrong):
# (chapter, xml:id, preceding verse) -> verse number by position.
ID_FIXES = {(3, "Manu_3.168", 177): 178, (7, "Manu_7.255", 224): 225}

# Sanskrit / English formulas that open or close a topic (hard breaks).
SA_OPEN = re.compile(r"nibodhata|nibodha\b|śṛṇuta|śṛṇv|pravakṣyāmi|vakṣyāmy|vakṣyāmi|abhidhāsyāmi|"
                     r"kīrtayiṣyāmi|ataḥ paraṃ|ata ūrdhvaṃ|pravakṣyāmy")
SA_CLOSE = re.compile(r"abhihit|eṣa .*?(?:uktaḥ|proktaḥ|kīrtitaḥ)|eṣā .*?(?:uktā|proktā)|"
                      r"ity eṣa|ity eṣā|ity etad|etad .*?uktam|vaḥ kīrtit|vo 'bhihit")
EN_OPEN = re.compile(r"^(?:Learn|Hear|Listen|Now hear|Now learn|I will|I shall|Know now|"
                     r"Understand)\b")
EN_CLOSE = re.compile(r"\b(?:Thus|thus) (?:has|have|has now|have now) been\b|\bhave (?:thus )?been "
                      r"(?:declared|explained|proclaimed|promulgated|fully declared)|"
                      r"\bhas (?:thus )?been (?:declared|explained|proclaimed|promulgated)")

# Manual adjustments after review of the automatic grouping (chapter -> verse numbers).
EXTRA_BREAKS: dict[int, set[int]] = {}
NO_BREAKS: dict[int, set[int]] = {}

CH_ZH = {1: "一", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七", 8: "八", 9: "九", 10: "十",
         11: "十一", 12: "十二"}


def sanskrit() -> dict[int, list[tuple[str, str]]]:
    """chapter -> [(verse id suffix, text)], suffix e.g. '138' or '207m' (verse only in Medhātithi)."""
    root = C.tei_root(TEI_FILE)
    body = root.find(f".//{C.TEI}body")
    out: dict[int, list[tuple[str, str]]] = {}
    for div in body.findall(f"{C.TEI}div"):
        if not div.get("n"):
            continue
        ch = int(div.get("n"))
        rows = []
        prev = 0
        for lg in div.findall(f"{C.TEI}lg"):
            xid = lg.get(XID)
            m = re.fullmatch(rf"Manu_{ch}\.(\d+m?)", xid or "")
            if not m:
                raise ValueError(f"unexpected lg id {xid}")
            sfx = m.group(1)
            if not sfx.endswith("m"):
                if int(sfx) != prev + 1:
                    fix = ID_FIXES.get((ch, xid, prev))
                    if fix != prev + 1:
                        raise ValueError(f"GRETIL verse id {xid} after {ch}.{prev}")
                    C._count("manu_gretil_xml_id_typos_corrected")
                    sfx = str(fix)
                prev = int(sfx)
            text = C.nfc(C.ws(C.tei_text(lg)))
            rows.append((sfx, text))
        out[ch] = rows
    return out


def english() -> dict[int, dict[int, tuple[int | None, str]]]:
    """chapter -> {Bühler verse: (range end or None, text without the number)}."""
    out: dict[int, dict[int, tuple[int | None, str]]] = {}
    for ch, page in enumerate(EN_PAGES, 1):
        verses: dict[int, list] = {}
        last = 0
        for b in C.st_blocks(page):
            if b["tag"] != "P":
                continue
            t = b["text"]
            m = re.match(r"^(\d+)(?:-(\d+))?\.\s+(.*)$", t)
            if not m:
                # two paragraphs print the number without the full stop ("39 (Horse-faced) ...")
                m2 = re.match(r"^(\d+)\s+(\(.*)$", t)
                if m2 and int(m2.group(1)) == last + 1:
                    m = re.match(r"^(\d+)()\s+(.*)$", t)
                    C._count("manu_en_number_without_full_stop")
            if m:
                n = int(m.group(1))
                if n != last + 1:
                    raise ValueError(f"Bühler {ch}.{n} after {last}")
                end = int(m.group(2)) if m.group(2) else None
                verses[n] = [end, m.group(3)]
                last = end or n
            else:
                if not verses:
                    raise ValueError(f"continuation before first verse in ch {ch}: {t[:60]}")
                verses[max(verses)][1] += " " + t       # paragraph split by a page break
                C._count("manu_en_continuation_paragraphs_joined")
        out[ch] = {k: (v[0], C.ws(v[1])) for k, v in verses.items()}
    return out


def lines_for_chapter(ch: int, sa_rows: list[tuple[str, str]], en: dict[int, tuple[int | None, str]]) -> list[dict]:
    """Aligned lines of one chapter, in GRETIL order (Bühler-only verses inserted at their place)."""
    # map GRETIL plain verse number -> Bühler verse number
    b_of: dict[int, int] = {}
    shift = 0
    plain = [int(s) for s, _ in sa_rows if not s.endswith("m")]
    bn = 1
    for g in plain:
        while (ch, bn) in BUHLER_EXTRA:
            bn += 1
        b_of[g] = bn
        bn += 1
    lines: list[dict] = []
    used_b: set[int] = set()
    i = 0
    rows = list(sa_rows)
    while i < len(rows):
        sfx, text = rows[i]
        if sfx.endswith("m"):
            lines.append({"ref": f"{ch}.{sfx}", "o": text})
            i += 1
            continue
        g = int(sfx)
        b = b_of[g]
        # Bühler-only verse that precedes this one
        if (ch, b - 1) in BUHLER_EXTRA and (b - 1) not in used_b:
            lines.append({"ref": f"{ch}.B{b - 1}", "en": en[b - 1][1]})
            used_b.add(b - 1)
        if b not in en:
            raise ValueError(f"no Bühler verse {ch}.{b} for GRETIL {ch}.{g}")
        end, etext = en[b]
        used_b.add(b)
        if end is not None:
            # one Bühler paragraph for several GRETIL verses
            span = end - b
            texts = [text] + [rows[i + k][1] for k in range(1, span + 1)]
            if (ch, g) not in BUHLER_RANGES or BUHLER_RANGES[(ch, g)] != g + span:
                raise ValueError(f"unexpected Bühler range {ch}.{b}-{end}")
            lines.append({"ref": f"{ch}.{g}-{g + span}", "o": " ".join(texts), "en": etext})
            for k in range(1, span + 1):
                used_b.add(b + k)
            i += span + 1
            continue
        lines.append({"ref": f"{ch}.{g}", "o": text, "en": etext})
        i += 1
    missing = sorted(set(en) - used_b)
    if missing:
        raise ValueError(f"Bühler verses not aligned in ch {ch}: {missing[:10]}")
    return lines


def first_verse(ref: str) -> int:
    m = re.match(r"\d+\.(?:B)?(\d+)", ref)
    return int(m.group(1))


def last_verse(ref: str) -> int:
    m = re.match(r"\d+\.(?:B)?(\d+)(?:m)?(?:-(\d+))?$", ref)
    return int(m.group(2) or m.group(1))


def hard_breaks(lines: list[dict]) -> set[int]:
    hard: set[int] = set()
    for i, ln in enumerate(lines):
        o, en = ln.get("o", ""), ln.get("en", "")
        opens = bool(SA_OPEN.search(o) or EN_OPEN.search(en))
        closes = bool(SA_CLOSE.search(o) or EN_CLOSE.search(en))
        if opens:
            hard.add(i)                 # announcement: starts a new group
        elif closes:
            hard.add(i + 1)             # closing formula: ends the current group
    return hard


def build() -> tuple[list[dict], dict]:
    sa = sanskrit()
    en = english()
    segments: list[dict] = []
    stats = {"verses_sa": 0, "verses_en": 0, "lines": 0, "m_only": 0, "buhler_only": 0, "groups": 0}
    for ch in range(1, 13):
        lines = lines_for_chapter(ch, sa[ch], en[ch])
        stats["lines"] += len(lines)
        stats["verses_sa"] += sum(1 for s, _ in sa[ch])
        stats["verses_en"] += len(en[ch])
        stats["m_only"] += sum(1 for ln in lines if ln["ref"].endswith("m"))
        stats["buhler_only"] += sum(1 for ln in lines if ".B" in ln["ref"])
        hard = hard_breaks(lines)
        vnum = [first_verse(ln["ref"]) for ln in lines]
        for v in EXTRA_BREAKS.get(ch, set()):
            hard.add(vnum.index(v))
        for v in NO_BREAKS.get(ch, set()):
            hard.discard(vnum.index(v))
        texts = [ln.get("en") or "" for ln in lines]
        ranges = merge_singletons(grouping.group(texts, hard, max_size=15), lines)
        for a, b in ranges:
            part = lines[a:b]
            v0, v1 = first_verse(part[0]["ref"]), last_verse(part[-1]["ref"])
            rng = f"{v0:03d}" if v0 == v1 else f"{v0:03d}-{v1:03d}"
            human = f"{v0}" if v0 == v1 else f"{v0}–{v1}"
            seg = {
                "id": f"manu.{ch:02d}.{rng}",
                "work": "manu",
                "label": f"Manusmṛti {ch}.{human}",
                "label_zh": f"《摩奴法論》第{CH_ZH[ch]}章 {human} 頌",
                "tradition": "hinduism",
                "system": "hinduism",
                "locators": {"conventional": f"Manu {ch}.{human}",
                             "gretil": f"Manu_{ch}.{v0}" + ("" if v0 == v1 else f"–Manu_{ch}.{v1}"),
                             "buhler_sbe25": buhler_locator(ch, part)},
                "group": f"manu.{ch:02d}",
                "context": ["Manusmṛti (Mānava-dharmaśāstra)", f"Adhyāya {ch}"],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-manusmrti"},
                              "en": {"role": "translation", "lang": "en", "source_id": "st-buhler-manu-sbe25"}},
                "lines": part,
            }
            notes = []
            if any(ln["ref"].endswith("m") for ln in part):
                notes.append("Lines with ref ending in 'm' are verses found only in Medhātithi's text "
                             "(GRETIL marks them 'not in K'); Bühler does not translate them.")
            if any(".B" in ln["ref"] for ln in part):
                notes.append("Line ref 11.B52 is Bühler's verse XI.52, which has no counterpart in the "
                             "GRETIL (Kullūka) text; from GRETIL 11.52 on, Bühler's numbers are one higher.")
            if notes:
                seg["notes"] = notes
            segments.append(seg)
            stats["groups"] += 1
    return segments, stats


def merge_singletons(ranges: list[tuple[int, int]], lines: list[dict], cap: int = 15) -> list[tuple[int, int]]:
    """A one-verse group produced by a formula break is merged into a neighbour (within the cap):
    into the previous group if it closes a topic (closing formula, or last verse of the chapter),
    otherwise into the following group."""
    out = list(ranges)
    i = 0
    while i < len(out):
        a, b = out[i]
        if b - a == 1 and len(out) > 1:
            ln = lines[a]
            closes = bool(SA_CLOSE.search(ln.get("o", "")) or EN_CLOSE.search(ln.get("en", "")))
            opens = bool(SA_OPEN.search(ln.get("o", "")) or EN_OPEN.search(ln.get("en", "")))
            prev_ok = i > 0 and (out[i - 1][1] - out[i - 1][0]) + 1 <= cap
            next_ok = i + 1 < len(out) and (out[i + 1][1] - out[i + 1][0]) + 1 <= cap
            if prev_ok and ((closes and not opens) or i + 1 == len(out) or not next_ok):
                out[i - 1] = (out[i - 1][0], b)
                del out[i]
                continue
            if next_ok:
                out[i + 1] = (a, out[i + 1][1])
                del out[i]
                continue
        i += 1
    return out


def buhler_locator(ch: int, part: list[dict]) -> str:
    """Bühler (SBE 25) verse numbers covered by the lines of a segment."""
    roman = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"][ch]
    nums = []
    for ln in part:
        if "en" not in ln:
            continue
        r = ln["ref"]
        if ".B" in r:
            nums.append(int(r.split(".B")[1]))
            continue
        v0, v1 = first_verse(r), last_verse(r)
        if ch == 11 and v0 >= 52:
            v0, v1 = v0 + 1, v1 + 1
        nums += [v0, v1]
    if not nums:
        return f"{roman} (no translation)"
    a, b = min(nums), max(nums)
    return f"{roman}, {a}" if a == b else f"{roman}, {a}–{b}"
