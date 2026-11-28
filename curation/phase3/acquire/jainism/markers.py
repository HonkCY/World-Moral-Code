"""Find Jacobi's sūtra/verse numbers "(n)" in a run of translated text and cut the text into lines.

Jacobi prints the number of a sūtra (his "§") or verse in parentheses at its END:
"... Thus I say. (7)".  The sacred-texts transcription is an OCR of the printed book and some
numbers were misread ("(to)" for (10), "(4!)" for (41), "(I 3)" for (13), "(is)" for (13)/(15),
"08)" for (18)).  The numbers are apparatus: they are removed from the text and kept as line refs.

Selection rules (deterministic; every non-trivial decision is returned as a note):
  * a candidate equal to the expected number (or a range "(a, b)", "(a-b)", "(a and b)" starting
    with it) is accepted;
  * an OCR-misread candidate is accepted only if it can be read as the expected number and stands
    at a sentence boundary (end of the run or a following character that is not lower-case);
  * a clean candidate that is not the expected number but is directly followed by a candidate
    for expected+1 is read as a misprint of the expected number;
  * a clean candidate larger than expected is accepted as a jump when no later candidate
    continues the expected sequence (Jacobi skipped or summarised verses, or a number was lost):
    the line then covers "a-b";
  * only where the caller allows it, a "(1)" followed by "(2)" after the sequence has advanced
    starts a new numbering run (refs "b1", "b2", ...);
  * everything else (inline enumerations such as "(2) on behalf of many ...", "(it)") stays in
    the text.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

_CHARS = "0-9IiltoOsS!"
CAND = re.compile(r"\(\s*([" + _CHARS + r"]{1,3}(?: [" + _CHARS + r"]{1,2})?)\s*"
                  r"(?:(?:-|–|,|and)\s*([" + _CHARS + r"]{1,3}))?\s*\)"
                  r"|(?<![\w(])(0[0-9])\)")
_CONF = {"I": "1", "i": "1", "l": "1", "t": "1", "!": "1", "o": "0", "O": "0", "s": "35", "S": "35"}
_PH = re.compile("[\u0000\u0001][^\u0000\u0001]*[\u0000\u0001]")


def readings(tok: str) -> set[int]:
    """All numbers a (possibly OCR-damaged) token can stand for."""
    tok = tok.replace(" ", "")
    outs = [""]
    for ch in tok:
        opts = ch if ch.isdigit() else _CONF.get(ch, "")
        if not opts:
            return set()
        outs = [o + d for o in outs for d in opts]
    return {int(o) for o in outs if o}


@dataclass
class Cand:
    start: int
    end: int
    raw: str
    a_tok: str
    b_tok: str | None
    zero_form: bool = False          # "08)" read as (18)

    @property
    def clean(self) -> bool:
        return (not self.zero_form and self.a_tok.isdigit()
                and (self.b_tok is None or self.b_tok.isdigit()))

    def values(self) -> set[int]:
        if self.zero_form:
            return {10 + int(self.a_tok[1])}
        return readings(self.a_tok)

    def b_value(self, a: int) -> int:
        if self.b_tok is None:
            return a
        bs = readings(self.b_tok)
        return min((b for b in bs if b > a), default=a)


@dataclass
class Line:
    ref: str            # e.g. "12", "35-50", "b3"
    text: str
    number: tuple[int, int]
    run: int
    note: str | None = None


@dataclass
class Result:
    lines: list[Line]
    tail: str                                  # text after the last accepted marker
    notes: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)


def _boundary_after(text: str, end: int) -> bool:
    rest = _PH.sub("", text[end:end + 80]).lstrip()
    return not rest or not rest[0].islower()


def candidates(text: str) -> list[Cand]:
    out = []
    for m in CAND.finditer(text):
        if m.group(3):
            out.append(Cand(m.start(), m.end(), m.group(0), m.group(3), None, zero_form=True))
        else:
            out.append(Cand(m.start(), m.end(), m.group(0), m.group(1), m.group(2)))
    return out


def find(text: str, first: int = 1, allow_restart: bool = False) -> Result:
    cands = candidates(text)
    accepted: list[tuple[Cand, int, int, str | None, int]] = []   # cand, a, b, note, run
    exp, run = first, 1
    skipped: list[str] = []

    def next_vals(i: int, k: int = 1) -> list[set[int]]:
        return [c.values() for c in cands[i + 1:i + 1 + k]]

    for i, c in enumerate(cands):
        vals = c.values()
        if not vals:
            continue
        nv = next_vals(i, 1)
        if exp in vals and (c.clean or _boundary_after(text, c.end)):
            a = exp
            b = c.b_value(a)
            note = None if c.clean else (f"number printed {c.raw!r} in the source transcription, "
                                         f"read as ({a}{'-' + str(b) if b != a else ''})")
            accepted.append((c, a, b, note, run))
            exp = b + 1
            continue
        if c.clean and nv and (exp + 1) in nv[0] and _boundary_after(text, c.end):
            accepted.append((c, exp, exp, f"number printed {c.raw!r} in the source transcription, read as "
                                          f"({exp}) because the next number is ({exp + 1})", run))
            exp += 1
            continue
        if allow_restart and c.clean and 1 in vals and exp > 2 and nv and 2 in nv[0]:
            run += 1
            b = c.b_value(1)
            accepted.append((c, 1, b, f"the numbering restarts at (1) in the source (numbering run {run})", run))
            exp = b + 1
            continue
        big = [v for v in vals if v > exp]
        if c.clean and big and _boundary_after(text, c.end):
            later = next_vals(i, 6)
            if not any(exp in s for s in later):
                v = min(big)
                b = c.b_value(v)
                gap = f"({exp})" if v - 1 == exp else f"({exp})–({v - 1})"
                accepted.append((c, exp, b, f"no number {gap} in the source; this line runs from ({exp}) to "
                                            f"({b})", run))
                exp = b + 1
                continue
        skipped.append(c.raw)

    lines: list[Line] = []
    pos = 0
    notes: list[str] = []
    for c, a, b, note, r in accepted:
        seg = text[pos:c.start].strip()
        num = f"{a}" if a == b else f"{a}-{b}"
        ref = num if r == 1 else f"{'abcdefghij'[r - 1]}{num}"
        lines.append(Line(ref, seg, (a, b), r, note))
        if note:
            notes.append(f"{ref}: {note}")
        pos = c.end
    tail = text[pos:].strip()
    return Result(lines, tail, notes, skipped)
