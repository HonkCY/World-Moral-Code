"""Cut a chapter of the 禮記 page into segments: at the start of every 鄭注/孔疏 unit (節) located
in the text, and at every paragraph break of the 禮記 page."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from bare import BareIndex, bare_paragraphs, locate_units
from zhengyi import chapter_units

OPENERS = "「『（《〈【“‘〔［ 　"


COLLATION_ONLY = re.compile(r"^（[^（）]*）[。，；]?$")

# Chapters made of sayings or of question-and-answer exchanges: a 注疏 unit that holds several
# of them is further divided where the text itself opens a new one (only at a sentence start).
MARKERS: dict[int, list[str]] = {
    27: ["公曰："],                          # 哀公問: the duke's successive questions
    30: ["子云：", "子言之：", "子曰："],      # 坊記: sayings of the Master
    32: ["子曰：", "子言之："],               # 表記
    35: ["或問曰："],                         # 問喪: the questions of "someone"
    41: ["儒有"],                             # 儒行: the descriptions of the scholar
}
SENTENCE_END = "。！？；」』"


@dataclass
class ZhSeg:
    chapter: int
    para: int                      # index of the 禮記-page paragraph (0-based)
    heading: str | None
    text: str
    start: int                     # character offsets in the paragraph
    end: int
    norm_start: int                # offsets in the chapter's normalised text
    norm_end: int
    units: list[int] = field(default_factory=list)       # 注疏 units that begin in this segment
    zhu: list[str] = field(default_factory=list)          # 鄭玄注 blocks (chapters 1-4)
    zhu_after: list[str] = field(default_factory=list)    # 經 phrase each 注 block follows
    notes: list[str] = field(default_factory=list)        # editor's notes of the 禮記 page
    continues_unit: int | None = None                     # unit that began in an earlier segment
    joined: list[int] = field(default_factory=list)       # paragraphs of bracket-only pieces joined in
    split_from_unit: bool = False                         # cut inside a 注疏 unit at a marker


def chapter_segments(cache: Path, n: int):
    paras = bare_paragraphs(cache, n)
    idx = BareIndex(paras)
    units = chapter_units(cache, n)
    locs = locate_units(idx, units, chapter=n)
    starts: dict[int, list[int]] = {}
    for ui, (pos, _) in enumerate(locs):
        if pos is not None:
            starts.setdefault(pos, []).append(ui)
    cuts = set(starts)
    for k in range(1, len(idx.pos)):
        if idx.pos[k][0] != idx.pos[k - 1][0]:
            cuts.add(k)                              # paragraph break
    cuts.add(0)
    cuts = sorted(cuts)
    segs: list[ZhSeg] = []
    open_unit = None
    for a, b in zip(cuts, cuts[1:] + [len(idx.norm)]):
        pi, ca = idx.pos[a]
        text = paras[pi].text
        # cut in the original text: before the first Han character of the segment, keeping
        # any opening quotation marks / brackets with it
        while ca > 0 and text[ca - 1] in OPENERS:
            ca -= 1
        if b < len(idx.norm) and idx.pos[b][0] == pi:
            cb = idx.pos[b][1]
            while cb > 0 and text[cb - 1] in OPENERS:
                cb -= 1
        else:
            cb = len(text)
        if a > 0 and idx.pos[a - 1][0] == pi:
            pass
        else:
            ca = 0                                   # paragraph start
        seg = ZhSeg(n, pi, paras[pi].heading, text[ca:cb].strip(), ca, cb, a, b,
                    units=starts.get(a, []))
        if seg.units:
            open_unit = seg.units[-1]
            for ui in seg.units:
                seg.zhu += units[ui].zhu
                seg.zhu_after += units[ui].zhu_after
        else:
            seg.continues_unit = open_unit
        seg.notes = [note for off, note in (paras[pi].notes or []) if ca <= off < cb or (off == cb == len(text))]
        segs.append(seg)
    if n in MARKERS:
        segs = _split_at_markers(segs, MARKERS[n])
    # A segment that is nothing but a parenthesised collation insertion of the 禮記 page (the page
    # repeats a displaced phrase in brackets at its alternative position, sometimes as a paragraph
    # of its own) is joined to the following segment (or to the previous one at the chapter end).
    out: list[ZhSeg] = []
    pending: list[ZhSeg] = []
    for seg in segs:
        if COLLATION_ONLY.match(seg.text):
            pending.append(seg)
            continue
        if pending:
            seg.text = "".join(x.text for x in pending) + seg.text
            seg.norm_start = pending[0].norm_start
            seg.joined = [x.para for x in pending]
            pending = []
        out.append(seg)
    if pending:
        out[-1].text += "".join(x.text for x in pending)
        out[-1].norm_end = pending[-1].norm_end
        out[-1].joined = [x.para for x in pending]
    return out, units, locs


def _split_at_markers(segs: list[ZhSeg], markers: list[str]) -> list[ZhSeg]:
    out: list[ZhSeg] = []
    for seg in segs:
        cuts = []
        for mk in markers:
            for m in re.finditer(re.escape(mk), seg.text):
                i = m.start()
                while i > 0 and seg.text[i - 1] in OPENERS:
                    i -= 1
                j = i
                while j > 0 and seg.text[j - 1] in " \u3000":
                    j -= 1
                if i > 0 and seg.text[j - 1] in SENTENCE_END:
                    cuts.append(i)
        if not cuts:
            out.append(seg)
            continue
        bounds = [0] + sorted(set(cuts)) + [len(seg.text)]
        for k, (a, b) in enumerate(zip(bounds, bounds[1:])):
            piece = ZhSeg(seg.chapter, seg.para, seg.heading, seg.text[a:b].strip(),
                          seg.start + a, seg.start + b, seg.norm_start, seg.norm_end)
            if k == 0:
                piece.units, piece.zhu, piece.notes = seg.units, seg.zhu, seg.notes
                piece.continues_unit = seg.continues_unit
            else:
                piece.continues_unit = seg.units[-1] if seg.units else seg.continues_unit
                piece.split_from_unit = True
            out.append(piece)
    return out
