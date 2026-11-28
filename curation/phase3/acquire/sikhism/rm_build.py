"""Build the segments of the Sikh Rehat Maryada from the extraction layer + alignment spec."""

from __future__ import annotations

import re
from dataclasses import dataclass

import rm_extract as X
from rm_spec import SEC, UNITS

WORK = "rehat-maryada"
SRC_PA = "sgpc-srm-pa-pdf-2026"
SRC_EN = "sgpc-srm-en-web"

CHAPTER_NO = {"I": 1, "II": 2, "III": 3, "IV": 3, "V": 4, "VI": 5, "VII": 6, "VIII": 7, "IX": 7, "X": 7, "XI": 7,
              "XII": 8, "XIII": 9, "XIV": 9, "XV": 9, "XVI": 10, "XVII": 11, "XVIII": 11, "XIX": 11, "XX": 11,
              "XXI": 12, "XXII": 13, "XXIII": 13, "XXIV": 13, "XXV": 13, "XXVI": 13, "XXVII": 13}
ART_NO = {r: i for i, r in enumerate(["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII",
                                      "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII",
                                      "XXIII", "XXIV", "XXV", "XXVI", "XXVII"], 1)}
GUR_DIGITS = "੦੧੨੩੪੫੬੭੮੯"

# size limits per segment part (characters of normalised text)
PA_LIMIT = 4000
EN_LIMIT = 7000


def norm(s: str) -> str:
    """Whitespace normalisation: line breaks and runs of spaces -> one space; trimmed."""
    return re.sub(r"\s+", " ", s).strip()


@dataclass
class Stream:
    text: str
    starts: list[int]          # start offset of each source block/line
    pages: list[int]           # page (EN: index into EN_PAGES; PA: PDF page) of each block/line

    def page_at(self, off: int) -> int:
        k = 0
        for i, s in enumerate(self.starts):
            if s <= off:
                k = i
            else:
                break
        return self.pages[k]


def english_stream() -> Stream:
    text = ""
    starts, pages = [], []
    for b in X.english_content_blocks():
        if text and b.text[0] in ".,;:!?":
            starts.append(len(text))           # a stray punctuation block closes the previous block
            text += b.text
        else:
            if text:
                text += "\n"
            starts.append(len(text))
            text += b.text
        pages.append(b.page)
    return Stream(text, starts, pages)


def punjabi_stream() -> tuple[Stream, list[tuple[int, int, str]], dict[tuple[int, str], str]]:
    """Body text stream, footnote markers (stream offset, page, number) and footnotes
    {(page, number): text}."""
    text = ""
    starts, pages = [], []
    markers: list[tuple[int, int, str]] = []
    notes: dict[tuple[int, str], list[str]] = {}
    cur_note = None
    for ln in X.punjabi_lines():
        if ln.kind == "running":
            continue
        if ln.kind == "fnote":
            m = re.match(rf"^([{GUR_DIGITS}]+)\.\s*(.*)$", ln.text)
            if m:
                cur_note = (ln.page, m.group(1))
                notes[cur_note] = [m.group(2)]
            else:
                if cur_note is None or cur_note[0] != ln.page:
                    raise ValueError(f"footnote continuation without a footnote: {ln}")
                notes[cur_note].append(ln.text)
            continue
        # a word hyphen at the end of a line (Gurmukhi letter + "-") continues the word on the
        # next line; ":-" (colon-dash) ends a sentence and is followed by a line break
        if text and not re.search("[\u0a00-\u0a7f]-$", text):
            text += "\n"
        starts.append(len(text))
        pages.append(ln.page)
        base = len(text)
        text += ln.text
        for off, num in ln.markers:
            markers.append((base + off, ln.page, num))
    return Stream(text, starts, pages), markers, {k: norm(" ".join(v)) for k, v in notes.items()}


def _find(hay: str, needle: str, start: int, end: int | None, what: str) -> int:
    i = hay.find(needle, start, end if end is not None else len(hay))
    if i < 0:
        raise ValueError(f"anchor not found ({what}): {needle!r}")
    return i


@dataclass
class UnitText:
    unit: dict
    en_span: tuple[int, int]
    pa_span: tuple[int, int]
    lines: list[dict]          # {"ref", "en", "o", "pa_span", "en_span", "fn": [(page, num, text)]}


def extract_units() -> tuple[list[UnitText], Stream, Stream, dict]:
    en, (pa, markers, notes) = english_stream(), punjabi_stream()
    out: list[UnitText] = []
    en_cur = pa_cur = 0
    used_notes = set()
    for u in UNITS:
        lines = u["lines"]
        en_first = next(a for _, a, _ in lines if a)
        pa_first = next(a for _, _, a in lines if a)
        e0 = _find(en.text, en_first, en_cur, None, u["id"] + " en start")
        p0 = _find(pa.text, pa_first, pa_cur, None, u["id"] + " pa start")
        e1 = _find(en.text, u["en_to"], e0 + 1, None, u["id"] + " en stop")
        p1 = _find(pa.text, u["pa_to"], p0 + 1, None, u["id"] + " pa stop")
        # anchor positions in order
        epos, ppos = [], []
        ec, pc = e0, p0
        for ref, ea, pa_a in lines:
            if ea:
                ec = _find(en.text, ea, ec, e1, f"{u['id']} {ref} en")
                epos.append(ec)
                ec += 1
            else:
                epos.append(None)
            if pa_a:
                pc = _find(pa.text, pa_a, pc, p1, f"{u['id']} {ref} pa")
                ppos.append(pc)
                pc += 1
            else:
                ppos.append(None)
        if epos[0] not in (None, e0) or ppos[0] not in (None, p0):
            raise ValueError(f"{u['id']}: first anchor is not the unit start")
        # uniqueness of each anchor inside the unit (guards against wrong splits)
        for (ref, ea, pa_a) in lines:
            if ea and en.text.count(ea, e0, e1) != 1:
                raise ValueError(f"{u['id']} {ref}: English anchor not unique in unit: {ea!r}")
            if pa_a and pa.text.count(pa_a, p0, p1) != 1:
                raise ValueError(f"{u['id']} {ref}: Punjabi anchor not unique in unit: {pa_a!r}")
        out_lines = []
        for k, (ref, _, _) in enumerate(lines):
            def nxt(pos_list, end):
                for j in range(k + 1, len(pos_list)):
                    if pos_list[j] is not None:
                        return pos_list[j]
                return end
            rec = {"ref": ref, "fn": []}
            if epos[k] is not None:
                s, t = epos[k], nxt(epos, e1)
                rec["en"] = norm(en.text[s:t])
                rec["en_span"] = (s, t)
            if ppos[k] is not None:
                s, t = ppos[k], nxt(ppos, p1)
                rec["o"] = norm(pa.text[s:t])
                rec["pa_span"] = (s, t)
                for (moff, page, num) in markers:
                    if s <= moff < t:
                        key = (page, num)
                        if key not in notes:
                            raise ValueError(f"no footnote {key} for marker in {u['id']} {ref}")
                        rec["fn"].append((page, num, notes[key]))
                        used_notes.add(key)
            out_lines.append(rec)
        out.append(UnitText(u, (e0, e1), (p0, p1), out_lines))
        en_cur, pa_cur = e1, p1
    unused = set(notes) - used_notes
    if unused:
        raise ValueError(f"footnotes never referenced: {sorted(unused)}")
    gaps = {"en": [], "pa": []}
    prev_e = prev_p = 0
    for ut in out:
        gaps["en"].append(norm(en.text[prev_e:ut.en_span[0]]))
        gaps["pa"].append(norm(pa.text[prev_p:ut.pa_span[0]]))
        prev_e, prev_p = ut.en_span[1], ut.pa_span[1]
    gaps["en"].append(norm(en.text[prev_e:]))
    gaps["pa"].append(norm(pa.text[prev_p:]))
    return out, en, pa, gaps


def _pages_label(pages: list[int]) -> str:
    a, b = min(pages), max(pages)
    return f"p. {a}" if a == b else f"pp. {a}–{b}"


def build_segments() -> tuple[list[dict], dict]:
    units, en, pa, gaps = extract_units()
    segs: list[dict] = []
    stats = {"units": len(units), "lines": 0, "footnote_lines": 0, "en_chars": 0, "pa_chars": 0,
             "excluded_between_units": gaps}
    for ut in units:
        u = ut.unit
        # line records in corpus format (footnotes follow the clause that cites them)
        recs: list[tuple[dict, int, int]] = []   # (line, pa_len, en_len)
        for ln in ut.lines:
            rec = {"ref": f"SRM {ln['ref']}" if u.get("art") else f"SRM {ln['ref']}"}
            if "o" in ln:
                rec["o"] = ln["o"]
            if "en" in ln:
                rec["en"] = ln["en"]
            group = [(rec, len(rec.get("o", "")), len(rec.get("en", "")))]
            for i, (page, num, text) in enumerate(ln["fn"], 1):
                fr = {"ref": f"SRM {ln['ref']} fn{i}", "o": text}
                group.append((fr, len(text), 0))
                stats["footnote_lines"] += 1
            recs.append(group)
        # split into parts at clause boundaries
        parts: list[list] = [[]]
        pa_n = en_n = 0
        for group in recs:
            g_pa = sum(x[1] for x in group)
            g_en = sum(x[2] for x in group)
            if parts[-1] and (pa_n + g_pa > PA_LIMIT or en_n + g_en > EN_LIMIT):
                parts.append([])
                pa_n = en_n = 0
            parts[-1].append(group)
            pa_n += g_pa
            en_n += g_en
        n_parts = len(parts)
        for pi, part in enumerate(parts, 1):
            lines = [x[0] for group in part for x in group]
            sid = u["id"] if n_parts == 1 else f"{u['id']}.p{pi:02d}"
            # pages
            src_lines = [ln for ln in ut.lines if any(f"SRM {ln['ref']}" == r["ref"] for r in lines)]
            pa_pages = sorted({pa.page_at(ln["pa_span"][0]) for ln in src_lines if "pa_span" in ln} |
                              {pa.page_at(ln["pa_span"][1] - 1) for ln in src_lines if "pa_span" in ln})
            for ln in src_lines:
                for (page, _, _) in ln["fn"]:
                    pa_pages.append(page)
            en_pages = sorted({en.page_at(ln["en_span"][0]) for ln in src_lines if "en_span" in ln})
            en_urls = [X.EN_PAGES[i][0] for i in en_pages]
            first_ref = lines[0]["ref"].replace("SRM ", "")
            last_ref = lines[-1]["ref"].replace("SRM ", "")
            if u.get("art"):
                art = u["art"]
                n = ART_NO[art]
                part_en = "" if n_parts == 1 else f" (part {pi} of {n_parts}: {first_ref}–{last_ref})"
                part_zh = "" if n_parts == 1 else f"（第 {pi}/{n_parts} 部分）"
                label = f"Sikh Rehat Maryada, Article {art}: {u['title_en']}{part_en}"
                label_zh = f"《錫克教行為準則》第 {n} 條：{u['title_zh']}{part_zh}"
                context = ["Sikh Rehat Maryada / ਸਿੱਖ ਰਹਿਤ ਮਰਯਾਦਾ", SEC[u["sec"]], u["chapter"],
                           f"Article {art}: {u['title_en']}", u["title_pa"]]
                group_id = u["id"] if n_parts > 1 else f"srm.ch{CHAPTER_NO[art]:02d}"
                conventional = f"SRM Art. {art}" if n_parts == 1 else f"SRM Art. {art} ({first_ref}–{last_ref})"
            else:
                label = f"Sikh Rehat Maryada, {u['title_en']}"
                label_zh = f"《錫克教行為準則》{u['title_zh']}"
                context = list(u["context"]) + [u["title_pa"]]
                group_id = "srm.00"
                conventional = f"SRM {u['title_en']}"
            notes = []
            if any("fn" in r["ref"] for r in lines):
                notes.append("Lines whose ref ends in 'fnN' are footnotes of the Punjabi original (SGPC's own "
                             "notes, printed at the foot of the PDF page); the footnote reference numerals were "
                             "removed from the running text. The English web edition prints these notes (and "
                             "some notes of its translator) inline, in parentheses, inside the clause.")
            if u.get("art") == "XVIII":
                notes.append("The Punjabi PDF labels clause o '(ਙ)' — the same letter as clause j — where the "
                             "sequence calls for '(ਞ)'; the label is kept as printed.")
            if u.get("art") == "VII":
                notes.append("Line 'VII.note' is the English translator's explanatory note on the word Hukam "
                             "(attached to the article title by an asterisk); it has no Punjabi counterpart.")
            seg = {
                "id": sid, "work": WORK, "label": label, "label_zh": label_zh,
                "tradition": "sikhism", "system": "sikhism",
                "locators": {"conventional": conventional,
                             "pa_pdf": f"SGPC Punjabi PDF {_pages_label(pa_pages)}",
                             "en_web": " ; ".join(en_urls)},
                "group": group_id, "context": context,
                "line_meta": {"o": {"role": "original", "lang": "pa", "source_id": SRC_PA},
                              "en": {"role": "translation", "lang": "en", "source_id": SRC_EN}},
                "lines": lines,
            }
            if notes:
                seg["notes"] = notes
            segs.append(seg)
            stats["lines"] += len(lines)
            stats["pa_chars"] += sum(len(r.get("o", "")) for r in lines)
            stats["en_chars"] += sum(len(r.get("en", "")) for r in lines)
    stats["segments"] = len(segs)
    return segs, stats
