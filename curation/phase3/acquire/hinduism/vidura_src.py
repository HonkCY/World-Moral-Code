"""Vidura-nīti sources: GRETIL Mahābhārata book 5 (BORI critical edition, Tokunaga/Smith e-text)
adhyāyas 33-40, and K. M. Ganguli's translation, Udyoga Parva sections XXXIII-XL (sacred-texts).

The e-text interleaves with the constituted text the passages of the critical apparatus:
star passages ('05,033.007d*0166_01': lines of passage *166, inserted after 33.7d in some
manuscripts) and appendix passages ('05,039.031d@001_0001': Appendix I no. 1, after 39.31d).
"""

from __future__ import annotations

import re

import common as C

MBH5 = C.GRETIL_DIR / "1_sanskr" / "2_epic" / "mbh" / "mbh_05_u.htm"
EN_PAGES = [f"hin/m05/m05{i:03d}.htm" for i in range(33, 41)]
_LINE = re.compile(r"^05,(\d\d\d)\.(\d\d\d)([a-f]?)(?:([*@])(\d+)_(\d+))?\t(.*)$")


def sanskrit() -> dict[int, list[dict]]:
    """adhyāya -> ordered units:
    {'kind': 'verse', 'v': n, 'speaker': str|None, 'text': str}
    {'kind': 'star'|'app', 'after': 'v+pāda', 'no': passage number, 'text': str}"""
    raw = MBH5.read_text(encoding="utf-8")
    out: dict[int, list[dict]] = {}
    for line in raw.split("<BR>"):
        line = C.nfc(line.strip())
        m = _LINE.match(line)
        if not m:
            continue
        a, v, pada, kind, no, _sub, text = m.groups()
        a, v = int(a), int(v)
        if not 33 <= a <= 40:
            continue
        text = C.ws(text)
        units = out.setdefault(a, [])
        if kind:
            k = "star" if kind == "*" else "app"
            key = (k, v, pada, int(no))
            if units and units[-1].get("key") == key:
                if text:
                    units[-1]["parts"].append(text)
            else:
                units.append({"kind": k, "key": key, "after": f"{v}{pada}", "no": int(no),
                              "parts": [text] if text else []})
            continue
        if units and units[-1]["kind"] == "verse" and units[-1]["v"] == v:
            u = units[-1]
        else:
            u = {"kind": "verse", "v": v, "speaker": None, "parts": [], "padas": []}
            units.append(u)
        if pada == "":
            u["speaker"] = text
        else:
            u["parts"].append(text)
            u["padas"].append(pada)
    for a, units in out.items():
        for u in units:
            u["text"] = " ".join(u.pop("parts"))
            u.pop("key", None)
    return out


def ganguli(a: int) -> str:
    """Ganguli's section `a` as one string (paragraphs joined; page-break splits rejoined)."""
    parts = []
    for b in C.st_blocks(EN_PAGES[a - 33]):
        if b["tag"] != "P":
            continue
        t = b["text"]
        if t.startswith("[paragraph continues]"):
            t = t[len("[paragraph continues]"):].strip()
        parts.append(t)
    return C.ws(" ".join(parts))


def ganguli_heads(a: int) -> list[str]:
    return [b["text"] for b in C.st_blocks(EN_PAGES[a - 33]) if b["tag"].startswith("H")]
