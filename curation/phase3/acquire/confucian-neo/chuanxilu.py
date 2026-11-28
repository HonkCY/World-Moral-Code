"""《傳習錄》: parse the three zh.wikisource pages (卷上/卷中/卷下) into numbered 條 and the
unnumbered prefaces/postfaces.  Pure functions over cached files."""
from __future__ import annotations

import re

from wtext import has_markup, plain, tokenize

JUAN = [("上", 1), ("中", 2), ("下", 3)]
UNNUMBERED = {"徐愛引言": "xu-ai-preface", "徐愛跋": "xu-ai-postface",
              "錢德洪序": "qian-dehong-preface", "錢德洪跋": "qian-dehong-postface"}
UNNUMBERED_EN = {"徐愛引言": "Xu Ai's preface", "徐愛跋": "Xu Ai's postface",
                 "錢德洪序": "Qian Dehong's preface (to the letters)", "錢德洪跋": "Qian Dehong's postface"}
RECORDER = {"以下門人徐愛錄": "徐愛", "以下門人陸澄錄": "陸澄", "以下門人薛侃錄": "薛侃",
            "門人陳九川錄": "陳九川", "以下門人黃修易錄": "黃修易", "以下門人黃省曾錄": "黃省曾",
            "此後黃以方錄": "黃以方"}
SPLIT_OVER = 1600       # characters of original text; longer 條 are split at paragraph boundaries


_PH = re.compile("\ue000(\\d+)\ue001")
# Markup typos in the transcription (exact strings), repaired before parsing; listed in the work notes.
MARKUP_FIXES = [("；<<u>有苗</u>", "；<u>有苗</u>")]


def _note_text(raw: str) -> str:
    t = plain(raw.replace("</br>", "\n").replace("<br>", "\n").replace("<br />", "\n"))
    return re.sub(r"\s*\n\s*", " / ", t).strip()


def _pull(line: str, store: list[str]) -> tuple[str, list[tuple[str, str]]]:
    """Remove ref placeholders; returns (text, [(preceding text tail, note)])."""
    out, notes, pos = [], [], 0
    for m in _PH.finditer(line):
        out.append(line[pos:m.start()])
        notes.append((plain("".join(out))[-12:], _note_text(store[int(m.group(1))])))
        pos = m.end()
    out.append(line[pos:])
    return "".join(out), notes


def _heading(line: str, store: list[str]):
    m = re.match(r"^(=+)\s*(.*?)\s*\1\s*$", line)
    if not m:
        return None
    text, refs = _pull(m.group(2), store)
    return len(m.group(1)), plain(text).strip(), [r for _, r in refs]


def _clean_para(line: str, store: list[str]) -> tuple[str, list[tuple[str, str]]]:
    for tok in tokenize(line):
        if tok[0] == "tpl":
            raise ValueError(f"unexpected template {tok[1]!r} in {line[:60]!r}")
    text, refs = _pull(line, store)
    text = plain(text).strip()
    if has_markup(text):
        raise ValueError(f"markup left: {text[:80]!r}")
    return text, refs


def parse_juan(raw: str, juan_zh: str) -> list[dict]:
    """Units in page order: {'kind': 'tiao'|'front', 'n'|'key', 'section', 'parent', 'paras', 'refs', 'head_notes'}."""
    body = raw[raw.index("}}", raw.index("{{header")) + 2:]
    for a, b in MARKUP_FIXES:
        body = body.replace(a, b)
    store: list[str] = []

    def _stash(m):
        store.append(m.group(1))
        return f"\ue000{len(store) - 1}\ue001"
    body = re.sub(r"<ref(?:\s[^>]*)?>(.*?)</ref>", _stash, body, flags=re.S)
    units: list[dict] = []
    section, parent, head_notes = None, None, []
    cur = None
    for line in body.split("\n"):
        if not line.strip():
            continue
        h = _heading(line, store)
        if h:
            level, text, notes = h
            if level == 2:
                cur = None
                if text == "註釋":
                    break
                if text in UNNUMBERED:
                    cur = {"kind": "front", "key": UNNUMBERED[text], "title": text, "section": text,
                           "parent": None, "paras": [], "refs": [], "head_notes": notes}
                    units.append(cur)
                    continue
                if text in ("又", "二"):          # second letter to the same correspondent
                    if section not in ("答陸原靜書", "答聶文蔚"):
                        raise ValueError(f"heading {text!r} after {section!r}")
                    parent = section
                else:
                    parent = None
                section, head_notes = text, notes
                continue
            if level == 3 and text.isdigit():
                cur = {"kind": "tiao", "n": int(text), "section": section, "parent": parent,
                       "paras": [], "refs": [], "head_notes": head_notes}
                head_notes = []
                units.append(cur)
                continue
            raise ValueError(f"unexpected heading {line!r}")
        if line.strip().startswith("{{reflist"):
            continue
        if cur is None:
            raise ValueError(f"text outside a unit: {line[:60]!r}")
        text, refs = _clean_para(line, store)
        if re.fullmatch(r"（此條.*）", text):
            # a modern editor's remark printed after the text (e.g. on 條 143, 拔本塞源論); not original
            cur.setdefault("editorial", []).append(text)
        elif text:
            cur["paras"].append(text)
        cur["refs"] += refs
    return units


def split_parts(paras: list[str], limit: int = SPLIT_OVER) -> list[list[str]]:
    """Split a long 條 into the fewest paragraph-aligned parts of roughly equal size."""
    total = sum(len(p) for p in paras)
    if total <= limit or len(paras) == 1:
        return [paras]
    n = -(-total // 1500)
    target = total / n
    parts, cur, acc = [], [], 0
    for p in paras:
        if cur and acc + len(p) / 2 > target * (len(parts) + 1) and len(parts) < n - 1:
            parts.append(cur)
            cur = []
        cur.append(p)
        acc += len(p)
    parts.append(cur)
    return parts
