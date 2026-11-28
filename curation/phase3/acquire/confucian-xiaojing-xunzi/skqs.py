"""Yang Liang's notes from the zh.wikisource 荀子 (四庫全書本) transcription, anchored onto the
main-version text of the chapters whose main transcription has no notes.

The Siku pages (one per juan) are unpunctuated and mark the commentary with {{SK notes|…}}.
The Siku main text (notes removed) is aligned with our punctuated text (punctuation removed)
by difflib; a note printed after Siku character i is anchored after the corresponding character
of our text (and after any closing punctuation that follows it, as the main transcription does).
A note whose preceding Siku character lies in an unmatched stretch is anchored after the last
matched character before it and counted as approximate.
"""
from __future__ import annotations

import difflib
import re
from pathlib import Path

from wikitext import split_args, template_end

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CACHE = ROOT / ".cache" / "sources" / "confucian-xiaojing-xunzi"

# chapters without notes in the main transcription -> Siku juan; 君道 (juan 8) and 樂論 (juan 14)
# have no notes in the Siku transcription either
TARGETS = {9: 5, 10: 6, 11: 7, 15: 10, 16: 11, 17: 11, 18: 12, 19: 13, 21: 15, 22: 16, 27: 19}
MISSING_CHAR = "〓"          # rendering of {{SKchar|n}} (image of a character outside Unicode)
PUNCT = set("，。、；：？！「」『』“”‘’《》〈〉（）()︰:,.;!?·‧…—－-")
CLOSING = set("，。、；：？！」』”’）》〉…—")
HEADING = re.compile(r"(篇第[一二三四五六七八九十]+|^荀子卷.*|^大略)$")


_SKCHARS: dict[str, str] | None = None


def skchar(n: str) -> str:
    """What {{SKchar|n}} displays: the character from Module:SKchar's table when it exists in
    Unicode ('本字'), otherwise an image -- rendered here as 〓."""
    global _SKCHARS
    if _SKCHARS is None:
        lua = (CACHE / "zhws" / "templates" / "Module-SKchar.lua").read_text(encoding="utf-8")
        _SKCHARS = {}
        for m in re.finditer(r"\['(\d+)'\]=\{(nil|\"([^\"]*)\")", lua):
            _SKCHARS[m.group(1)] = m.group(3) or ""
    return _SKCHARS.get(n.strip()) or MISSING_CHAR


def _render_note(s: str) -> str:
    out, i = [], 0
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            args = split_args(s[i + 2:e - 2])
            name = args[0].strip()
            if name == "SKchar":
                out.append(skchar(args[1]))
            elif name == "YL":                          # Year Link: the year text itself
                out.append(_render_note("|".join(args[1:])))
            else:
                raise ValueError(f"unexpected template in Siku note: {s[i:e]}")
            i = e
            continue
        if not s[i].isspace():
            out.append(s[i])
        i += 1
    return "".join(out)


def parse_juan(j: int) -> tuple[str, list[tuple[int, str]], dict[str, int]]:
    """(main text, [(main chars before note, note)], {chapter heading: main position})."""
    t = (CACHE / "zhws" / "xunzi-skqs" / f"{j:02d}.wiki").read_text(encoding="utf-8")
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    body = t.split("<poem>", 1)[1].split("</poem>", 1)[0]
    main: list[str] = []
    notes: list[tuple[int, str]] = []
    heads: dict[str, int] = {}
    i = 0
    while i < len(body):
        if body.startswith("{{", i):
            e = template_end(body, i)
            args = split_args(body[i + 2:e - 2])
            name = args[0].strip()
            if name == "SK notes":
                notes.append((len(main), _render_note("|".join(args[1:]))))
            elif name == "SKchar":
                main.append(skchar(args[1]))
            elif name == "SK anchor":
                label = args[1].strip()
                if HEADING.search(label):
                    heads[label] = len(main)
                    notes.append((len(main), "\x00HEAD:" + label))
                else:                       # an anchor on the first words of a passage = text
                    main.extend(c for c in label if not c.isspace())
            elif name in ("YL",):
                main.extend(c for c in "|".join(args[1:]) if not c.isspace())
            else:
                raise ValueError(f"juan {j}: unexpected template {name!r}")
            i = e
            continue
        if body.startswith("<", i):
            e = body.index(">", i)
            i = e + 1
            continue
        c = body[i]
        if not c.isspace():
            main.append(c)
        i += 1
    return "".join(main), notes, heads


def anchor_notes(j: int, chapters: list[tuple[int, list[str]]]) -> dict[int, dict]:
    """Anchor the Siku notes of juan j onto our chapters [(chapter no, [paragraph texts])].

    Returns {chapter: {"title": [notes], "paras": {para index: [(offset, note, approximate)]},
    "approx": n}}."""
    sk_main, sk_notes, heads = parse_juan(j)
    # our text: chapters in order, punctuation removed, with a map back to (chapter, para, offset)
    plain, where = [], []
    for no, paras in chapters:
        for pi, txt in enumerate(paras):
            for k, c in enumerate(txt):
                if c not in PUNCT:
                    plain.append(c)
                    where.append((no, pi, k))
    plain_s = "".join(plain)
    sm = difflib.SequenceMatcher(None, sk_main, plain_s, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    starts = [b.a for b in blocks]

    def map_pos(p: int) -> tuple[int | None, bool]:
        """plain index of the Siku character p (or the last matched one before it)."""
        import bisect
        k = bisect.bisect_right(starts, p) - 1
        if k < 0:
            return None, True
        b = blocks[k]
        if p < b.a + b.size:
            return b.b + (p - b.a), False
        return b.b + b.size - 1, True

    out: dict[int, dict] = {no: {"title": [], "paras": {}, "approx": 0} for no, _ in chapters}
    texts = {no: paras for no, paras in chapters}
    pending_title, last_head_pos = None, -1
    for pos, note in sk_notes:
        if note.startswith("\x00HEAD:"):
            label = note[6:]
            m = re.search(r"篇第", label)
            pending_title = label if m or label == "大略" else None
            last_head_pos = pos
            continue
        if pending_title is not None and pos == last_head_pos:
            ch = _chapter_of(pending_title, chapters)
            if ch is not None:
                out[ch]["title"].append(note)
                continue
        pending_title = None
        if pos == 0:
            continue
        q, approx = map_pos(pos - 1)
        if q is None:
            continue
        no, pi, k = where[q]
        txt = texts[no][pi]
        k += 1
        while k < len(txt) and txt[k] in CLOSING:
            k += 1
        out[no]["paras"].setdefault(pi, []).append((k, note, approx))
        out[no]["approx"] += approx
    return out


def _chapter_of(label: str, chapters: list[tuple[int, list[str]]]) -> int | None:
    from build import XUNZI
    for no, _ in chapters:
        name = XUNZI[no - 1]                     # e.g. 王制篇
        if label.startswith(name) or (label == "大略" and name == "大略篇") or label.startswith(name[:-1]):
            return no
    return None
