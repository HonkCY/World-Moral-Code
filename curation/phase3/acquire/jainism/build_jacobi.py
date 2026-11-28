"""Segments, works and source records for Jacobi's translations (SBE 22 and 45, sacred-texts.com).

Works: acaranga, kalpa-samacari, uttaradhyayana, sutrakritanga (translation only; see the report
for why no Prakrit text is included).
"""

from __future__ import annotations

import collections
import re

import common
import jacobi
import sbe
from common import ACQUIRED, RETRIEVED, SYSTEM, TRADITION

SRC = {"22": "st-sbe22-jacobi", "45": "st-sbe45-jacobi"}
VOL_OF = {"acaranga": "22", "kalpa-samacari": "22", "uttaradhyayana": "45", "sutrakritanga": "45"}
INTERPRETER = "hermann-jacobi"

CLEANING = [
    "Text: Hermann Jacobi's English translation as transcribed by the Internet Sacred Text Archive "
    "(static archive https://archive.sacred-texts.com/jai/), one HTML page per lesson/lecture.",
    "Cleaning: HTML tags stripped; entities decoded; Unicode NFC; whitespace collapsed; printed page "
    "markers ('p. 12') removed (kept in locators.sbe); the site's '[paragraph continues]' marker removed; "
    "footnote reference markers removed from the text (the footnotes are kept verbatim in `commentaries`, "
    "prefixed with their printed page:note label); paragraphs consisting only of underscores (the "
    "transcription's rendering of a printed rule) dropped. Nothing else was changed: misprints and OCR "
    "slips of the transcription (e.g. 'H e wore', 'h ear') are kept as they are.",
    "Jacobi prints the number of each sūtra/verse ('§') in parentheses at its end, '(7)'. These numbers are "
    "removed from the text and become the last part of the line ref (e.g. line 1.1.1.7). Where the "
    "transcription misread a number ('(to)' = (10), '(4!)' = (41), '(is)' = (13)/(15), '08)' = (18)), skipped "
    "numbers (Jacobi summarises repeated verses) or printed two numbers together ('(1, 2)'), the decision is "
    "recorded in the segment's notes; ranges appear as refs like '9.35-50'. Text after the last number "
    "of a unit (e.g. 'Thus I say.') is the line '<prefix>.end'.",
    "Parenthesised numbers inside a sūtra that are not part of the running sequence (inline enumerations "
    "such as '(2) on behalf of many fellow-ascetics') are part of Jacobi's text and were left in place.",
    "SBE transliteration uses italic letters (italic g = j, italic k = c, italic s = ś, italic n = ṇ, "
    "italic m = ṃ, italic t/d = ṭ/ḍ); the italics are lost when the markup is stripped, the letters are "
    "kept as printed (e.g. 'Gambûsvâmin' for Jambūsvāmin).",
]


def ref_of(prefix: str, ref: str) -> str:
    return f"{prefix}.{ref}" if prefix else ref


def numeric_span(lines: list[dict]) -> tuple[str, str] | None:
    nums = []
    for ln in lines:
        r = re.sub(r"^[a-j](?=\d)", "", ln["ref"])
        m = re.match(r"(\d+)(?:-(\d+))?$", r)
        if m:
            nums.append((int(m.group(1)), int(m.group(2) or m.group(1))))
    if not nums:
        return None
    return str(nums[0][0]), str(nums[-1][1])


def unit_kind(work: str, u: dict) -> tuple[str, str]:
    """(English, Chinese) name of the numbered unit: verses or sections."""
    if work == "uttaradhyayana" and u.get("lecture") != 29:
        return "vv.", "頌"
    if work == "sutrakritanga" and u.get("book") == 1:
        return "vv.", "頌"
    return "§§", "節"


def segments_for(work: str) -> tuple[list[dict], dict]:
    vol = VOL_OF[work]
    src = SRC[vol]
    units = jacobi.units(work)
    fns = jacobi.FOOTNOTES[vol]
    segs: list[dict] = []
    used_fns: collections.Counter = collections.Counter()
    stats = collections.Counter()
    for u in units:
        lines = u["lines"]
        assert lines, u["key"]
        parts = common.partition([len(ln["text"]) + 1 for ln in lines])
        en_kind, zh_kind = unit_kind(work, u)
        for pi, (a, b) in enumerate(parts, 1):
            pl = lines[a:b]
            sid = u["key"] if len(parts) == 1 else f"{u['key']}.p{pi:02d}"
            fn_ids = (u["head_fns"] if pi == 1 else []) + [f for ln in pl for f in ln["fns"]]
            seen = []
            for f in fn_ids:
                if f not in seen:
                    seen.append(f)
            blocks = []
            for f in seen:
                if f not in fns:
                    raise SystemExit(f"{sid}: footnote {f} not found")
                label, text = fns[f]
                blocks.append(f"{label} {text}".strip())
                used_fns[f] += 1
            span = numeric_span(pl)
            label, label_zh = u["label"], u["label_zh"]
            conventional = u["conventional"]
            if len(parts) > 1 and span:
                label += f", {en_kind} {span[0]}–{span[1]}" if span[0] != span[1] else f", {en_kind[:-1]} {span[0]}"
                label_zh += f"（第 {span[0]}–{span[1]} {zh_kind}）" if span[0] != span[1] else f"（第 {span[0]} {zh_kind}）"
                sep = "." if work != "kalpa-samacari" else " "
                conventional += f"{sep}{span[0]}–{span[1]}" if span[0] != span[1] else f"{sep}{span[0]}"
            p0, p1 = pl[0]["pages"][0], pl[-1]["pages"][1]
            pages = f"SBE {vol}, p. {p0}" if p0 == p1 else f"SBE {vol}, pp. {p0}–{p1}"
            seg = {
                "id": sid, "work": work, "label": label, "label_zh": label_zh,
                "tradition": TRADITION, "system": SYSTEM,
                "locators": {"conventional": conventional, "sbe": pages,
                             "url": f"https://archive.sacred-texts.com/jai/sbe{vol}/{u['file']}"},
                "group": u["key"], "context": u["context"],
                "line_meta": {"en": {"role": "translation", "lang": "en", "source_id": src}},
                "lines": [{"ref": ref_of(u["ref_prefix"], ln["ref"]), "en": ln["text"]} for ln in pl],
            }
            if blocks:
                seg["commentaries"] = [{
                    "interpreter_ref": INTERPRETER, "source_id": src, "lang": "en", "blocks": blocks,
                    "layer": "translation",
                    "note": "Hermann Jacobi's footnotes to this passage (translator's notes; label = printed page:note)."}]
            notes = [f"line {ref_of(u['ref_prefix'], ln['ref'])}: {ln['note']}" for ln in pl if ln.get("note")]
            if pi == 1:
                notes += u.get("extra_notes", [])
            if notes:
                seg["notes"] = notes
            if len(parts) > 1:
                stats["split_parts"] += 1
            segs.append(seg)
            stats["lines"] += len(pl)
    # every footnote printed on the pages of this work must have been used exactly once
    pages_fns = set()
    for u in units:
        for ln in u["lines"]:
            pages_fns.update(ln["fns"])
        pages_fns.update(u["head_fns"])
    unused = sorted(set(pages_fns) - set(used_fns))
    multi = sorted(f for f, c in used_fns.items() if c > 1)
    stats["footnotes"] = len(used_fns)
    stats["footnotes_multi"] = len(multi)
    assert not unused, unused
    return segs, dict(stats)

