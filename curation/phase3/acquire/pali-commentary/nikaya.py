"""Units for the four nikāya commentaries (Sv, Ps, Spk, Mp).

Every CSCD line goes into exactly one unit, so the concatenated units reproduce the whole
book.  Unit boundaries:
  * 'Ganthārambhakathā' opens the introduction unit, 'Nigamanakathā' the closing unit;
  * a sutta-level heading opens a unit ('1. Brahmajālasuttavaṇṇanā' in a DN sutta <div>,
    '41. …suttavaṇṇanā'-style numbered subheads in MN/SN/AN, ranges such as
    '5-7. …ādivaṇṇanā' included);
  * a vagga / saṃyutta / paṇṇāsaka heading closes the current unit;
  * inside a stretch without sutta-level headings (e.g. AN vagga commentaries) a new unit
    starts at the first paragraph whose number maps to a different SuttaCentral uid.
Headings that only introduce a following unit move into that unit.
"""

from __future__ import annotations

import re
from pathlib import Path

import cscd
from units import SUTTA_HEAD, Unit

HEADING_RENDS = {"subhead", "subsubhead", "chapter", "title", "book", "nikaya"}


def level_of(line, nik: str) -> int | None:
    """Context level of a structural heading (0 = book …); None for unit / inner headings."""
    b = line.first
    t = line.text
    if line.kind != "heading":
        return None
    if b.rend == "nikaya":
        return -1
    if b.rend == "book":
        return 0 if b.kind == "head" else None            # p[book]: print-volume restart line
    if b.kind == "head" and b.rend == "title":          # AN paṇṇāsaka
        return 1
    if b.rend == "chapter":
        if nik == "dn":
            return None                                   # DN: chapter head = sutta heading
        return 2                                          # MN/AN vagga, SN saṃyutta
    if b.kind == "p" and b.rend == "title" and t not in ("Saṃkhepakathā",):
        return 3                                          # SN vagga, AN1 sub-vagga
    if b.kind == "p" and b.rend == "subhead" and re.match(r"^\(\d+\)", t):
        return 4                                          # AN1 '(14) 1. Paṭhamaetadaggavaggo'
    return None


def is_unit_head(line, nik: str) -> str | None:
    if line.kind != "heading":
        return None
    t = line.text
    if t.startswith("Ganthārambhakathā"):
        return "intro"
    if t.startswith("Nigamanakathā"):
        return "nigamana"
    b = line.first
    if nik == "dn" and b.kind == "head" and b.rend == "chapter":
        return "sutta"
    if nik != "dn" and b.kind == "p" and b.rend == "subhead" and SUTTA_HEAD.match(t):
        return "sutta"
    return None


def vol_of(line) -> str | None:
    for b in line.blocks:
        if b.divs:
            return b.divs[0][0]
    return None


def nikaya_units(paths: list[Path], nik: str, msmap) -> list[Unit]:
    lines = []
    for p in paths:
        lines += cscd.to_lines(cscd.parse_book(p), HEADING_RENDS)

    # paragraph numbers used for mapping must not run backwards inside a CSCD book; a number
    # smaller than one already seen (e.g. a stray n="01" inside MN 12's commentary) is kept as
    # the line's ref but not used to find the commented sutta
    anomalies = []
    seen: dict[str, int] = {}
    for ln in lines:
        ln.map_n = None
        v = vol_of(ln)
        if ln.n and v:
            start = int(re.findall(r"\d+", ln.n)[0])
            if start < seen.get(v, 0):
                anomalies.append(f"{ln.first.file} ¶{ln.n} after ¶{seen[v]} (not used for mapping)")
            else:
                ln.map_n = ln.n
                seen[v] = start
    nikaya_units.anomalies = anomalies

    units: list[Unit] = []
    stack: list[tuple[int, str]] = []
    cur: Unit | None = None

    def ctx() -> list[str]:
        return [t for _lv, t in stack]

    def new_unit(kind: str, heading: str | None, by_sutta: bool) -> Unit:
        nonlocal cur
        u = Unit(kind=kind, heading=heading, context=ctx(), head_by_sutta=by_sutta)
        units.append(u)
        cur = u
        return u

    def first_uid(line) -> str | None:
        v = vol_of(line)
        uids = msmap.uids_for(v, line.map_n) if (v and line.map_n) else []
        return uids[0] if uids else None

    def carried_headings(u: Unit) -> list:
        """Trailing heading lines of u (they introduce what follows)."""
        out = []
        while u.lines and u.lines[-1].kind == "heading":
            out.insert(0, u.lines.pop())
        return out

    for ln in lines:
        v = vol_of(ln)
        if cur is not None and v is not None:
            cv = next((vol_of(x) for x in reversed(cur.lines) if vol_of(x)), None)
            if cv is not None and cv != v:          # a new CSCD book (nipāta / vagga file) starts
                new_unit("pending", None, False)
        lv = level_of(ln, nik)
        uh = is_unit_head(ln, nik)
        if lv is not None:
            stack[:] = [(l, t) for l, t in stack if l < lv] + [(lv, ln.text)]
            if cur is None or cur.lines and any(x.kind != "heading" for x in cur.lines):
                # close the current unit; the heading starts a pending unit
                if cur is None or cur.kind != "pending" or any(x.map_n for x in cur.lines):
                    new_unit("pending", None, False)
            cur.lines.append(ln)
            cur.context = ctx()
            continue
        if uh:
            moved = carried_headings(cur) if cur else []
            if cur is not None and cur.kind == "pending" and not any(x.map_n for x in cur.lines):
                # a pending unit with no numbered paragraph yet merges into the new unit
                moved = cur.lines + moved
                units.remove(cur)
            u = new_unit(uh, ln.text, uh == "sutta")
            u.lines = moved + [ln]
            continue
        if cur is None:
            new_unit("pending", None, False)
        if (ln.map_n and not cur.head_by_sutta and cur.kind not in ("intro", "nigamana")):
            fu = first_uid(ln)
            prev = [first_uid(x) for x in cur.lines if x.map_n]
            prev = [p for p in prev if p]
            if prev and fu and fu != prev[-1]:
                moved = carried_headings(cur)
                u = new_unit("pending", None, False)
                u.lines = moved
        cur.lines.append(ln)

    # resolve on-targets
    for u in units:
        uids: list[str] = []
        for ln in u.lines:
            if ln.map_n:
                v = vol_of(ln)
                for uid in msmap.uids_for(v, ln.map_n) if v else []:
                    if uid not in uids:
                        uids.append(uid)
        u.on = uids
        if u.kind == "pending":
            u.kind = "sutta" if uids else "other"
        u.vol = next((vol_of(x) for x in u.lines if vol_of(x)), None)
    return units
