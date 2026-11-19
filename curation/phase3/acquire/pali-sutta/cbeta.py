"""Chinese titles for the pali-sutta labels, read from CBETA's XML of 元亨寺《漢譯南傳大藏經》 (N series).

Only the table-of-contents entries (<cb:mulu>) are read; no text of the translation is used.
Every mapping onto SuttaCentral uids is validated by counts (per book and per vagga); where the
two numberings differ, no title is mapped and the label falls back to the Pali title.

CBETA work numbers used (github.com/cbeta-org/xml-p5, N/<vol>/<vol>n<work>.xml):
  N0004 長部經典 (N06–N08)   N0005 中部經典 (N09–N12)   N0006 相應部經典 (N13–N18)
  N0008 小誦經  N0009 法句經 (N26)   N0012 經集  N0013 天宮事經 (N27)   N0014 餓鬼事經 (N28)
"""

from __future__ import annotations

import re
from pathlib import Path

DIGITS = {"〇": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
MULU_RE = re.compile(r"<cb:mulu([^>]*)>(.*?)</cb:mulu>", re.S)
GAIJI_RE = re.compile(r"<g\b[^>]*>(.*?)</g>", re.S)
TAG_RE = re.compile(r"<[^>]+>")

VOLUMES = {
    "N0004": ["N06", "N07", "N08"], "N0005": ["N09", "N10", "N11", "N12"],
    "N0006": ["N13", "N14", "N15", "N16", "N17", "N18"],
    "N0008": ["N26"], "N0009": ["N26"], "N0012": ["N27"], "N0013": ["N27"], "N0014": ["N28"],
}


class CbetaError(Exception):
    pass


def files(base: Path, work: str) -> list[Path]:
    return [base / "N" / v / f"{v}n{work[1:]}.xml" for v in VOLUMES[work]]


def all_files(base: Path) -> list[Path]:
    return [p for w in VOLUMES for p in files(base, w)]


def mulu(base: Path, work: str) -> list[tuple[int, str]]:
    """(level, title) of every <cb:mulu> entry of a work, in document order.
    Gaiji elements are replaced by the character they contain; other tags are dropped."""
    out = []
    for p in files(base, work):
        s = p.read_text(encoding="utf-8")
        for m in MULU_RE.finditer(s):
            lv = re.search(r'level="(\d+)"', m.group(1))
            if not lv:
                raise CbetaError(f"{p}: mulu without level")
            t = TAG_RE.sub("", GAIJI_RE.sub(r"\1", m.group(2))).strip()
            out.append((int(lv.group(1)), t))
    return out


def number(s: str) -> int:
    if not s or any(ch not in DIGITS for ch in s):
        raise CbetaError(f"not a digit-style Chinese numeral: {s!r}")
    return int("".join(str(DIGITS[ch]) for ch in s))


def split_numbered(t: str, prefix: str = "") -> tuple[int, str]:
    m = re.fullmatch(rf"{prefix}([〇一二三四五六七八九]+)　(.+)", t)
    if not m:
        raise CbetaError(f"unexpected entry {t!r}")
    return number(m.group(1)), m.group(2)


def strip_ordinal(t: str) -> str:
    """'第十一　帝釋相應' / '一　雙品' -> the name after the ideographic space."""
    m = re.fullmatch(r"第?[〇一二三四五六七八九十廿]+　(.+)", t)
    if not m:
        raise CbetaError(f"unexpected entry {t!r}")
    return m.group(1)


def grouped(entries: list[tuple[int, str]], parent: int, child: int) -> list[tuple[str, list[str]]]:
    """[(parent title, [child titles…])] — children grouped under the preceding parent entry."""
    out: list[tuple[str, list[str]]] = []
    for lv, t in entries:
        if lv == parent:
            out.append((t, []))
        elif lv == child:
            if not out:
                raise CbetaError(f"child entry before any parent: {t!r}")
            out[-1][1].append(t)
    return out


def titles(base: Path, sc_vaggas: dict[str, list[list[str]]]) -> tuple[dict[str, str], dict[int, str], list[str]]:
    """Return ({uid: Chinese title}, {saṁyutta number: Chinese name}, [notes]).

    sc_vaggas: for 'snp', 'vv', 'pv' the SuttaCentral uids grouped by vagga, in tree order; for 'dhp'
    and 'kp' a single group with all uids in order."""
    out: dict[str, str] = {}
    notes: list[str] = []
    # DN: level-1 entries 'N　title' (level 2 = 誦品 sections)
    dn = {}
    for lv, t in mulu(base, "N0004"):
        if lv == 1:
            n, title = split_numbered(t)
            dn[n] = title
    if sorted(dn) != list(range(1, 35)):
        raise CbetaError(f"DN: expected 34 suttas, got {sorted(dn)}")
    out.update({f"dn{n}": t for n, t in dn.items()})
    # MN: level-3 entries '第N　title'
    mn = {}
    for lv, t in mulu(base, "N0005"):
        if lv == 3:
            n, title = split_numbered(t, prefix="第")
            mn[n] = title
    if sorted(mn) != list(range(1, 153)):
        raise CbetaError(f"MN: expected 152 suttas, got {len(mn)}")
    out.update({f"mn{n}": t for n, t in mn.items()})
    # SN: level-2 entries are the 56 saṁyuttas, numbered afresh in each 篇 -> use document order
    sam = [strip_ordinal(t) for lv, t in mulu(base, "N0006") if lv == 2]
    if len(sam) != 56 or not all(s.endswith("相應") for s in sam):
        raise CbetaError(f"SN: expected 56 saṁyutta names, got {len(sam)}")
    samyutta = {i: s for i, s in enumerate(sam, 1)}
    # Kp and Dhp: level-1 entries in order
    for work, book in (("N0008", "kp"), ("N0009", "dhp")):
        names = [strip_ordinal(t) for lv, t in mulu(base, work) if lv == 1]
        uids = sc_vaggas[book][0]
        if len(names) != len(uids):
            raise CbetaError(f"{book}: {len(names)} CBETA entries for {len(uids)} uids")
        out.update(dict(zip(uids, names)))
    # Snp, Vv, Pv: level-2 entries grouped under level-1 vaggas, mapped vagga by vagga
    for work, book in (("N0012", "snp"), ("N0013", "vv"), ("N0014", "pv")):
        groups = grouped(mulu(base, work), 1, 2)
        sc = sc_vaggas[book]
        if len(groups) != len(sc):
            raise CbetaError(f"{book}: {len(groups)} CBETA vaggas for {len(sc)} SuttaCentral vaggas")
        for (vname, children), uids in zip(groups, sc):
            names = [strip_ordinal(t) for t in children]
            if len(names) == len(uids):
                out.update(dict(zip(uids, names)))
            elif book == "snp" and len(uids) == len(names) + 1 and uids[-2:] == ["snp5.18", "snp5.19"]:
                # 元亨寺 combines SuttaCentral's Pārāyanatthutigāthā (5.18) and Pārāyanānugītigāthā
                # (5.19) into one closing entry; map the first 17 only.
                out.update(dict(zip(uids[:-2], names[:-1])))
                notes.append(f"snp5.18 and snp5.19 have no Chinese title: 元亨寺 has one entry for both "
                             f"({names[-1]}).")
            else:
                raise CbetaError(f"{book} vagga {vname}: {len(names)} CBETA entries for {len(uids)} uids")
    return out, samyutta, notes
