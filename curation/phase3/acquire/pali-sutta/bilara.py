"""Generic reader for SuttaCentral bilara-data texts, used by the pali-sutta acquisition.

A bilara text (one SuttaCentral text uid, e.g. ``mn41``, ``an1.1-10``, ``dhp1-20``) is stored as
cognate JSON files that share segment ids:

    root/pli/ms/sutta/<book>/…/<uid>_root-pli-ms.json            Pali (Mahāsaṅgīti edition)
    translation/en/<translator>/sutta/<book>/…/<uid>_translation-en-<translator>.json
    html/pli/ms/sutta/<book>/…/<uid>_html.json                    markup templates ("<h2>{}</h2>")

``load_text`` merges them into ``Line`` records in root-file order.  The html is only used to
find headings (preferred split points); it is never stored.  ``plan_parts`` cuts a long text
into parts at paragraph boundaries (paragraph = all segment ids that share everything but the
last locator component, e.g. mn41:7.1 … mn41:7.6), preferring cuts right before a heading.

Everything here is deterministic and works on the cached files only.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

TAG_RE = re.compile(r"<[^<>]*>")
WS_RE = re.compile(r"\s+")
HEADING_RE = re.compile(r"<h([1-6])\b")
BLOCK_RE = re.compile(r"<(article|section)\b")
KNOWN_TAGS = re.compile(r"</?(j|b|em|i|a)\b[^<>]*>")


class BilaraError(Exception):
    pass


def _load_json_strict(path: Path) -> dict[str, str]:
    """Load a bilara JSON file, refusing duplicate keys and non-string values."""
    def hook(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise BilaraError(f"{path}: duplicate key {k}")
            out[k] = v
        return out
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh, object_pairs_hook=hook)
    if not isinstance(data, dict) or not all(isinstance(v, str) for v in data.values()):
        raise BilaraError(f"{path}: not a flat {{segment id: string}} object")
    return data


# ------------------------------------------------------------------ cleaning
class CleanStats:
    def __init__(self) -> None:
        self.tags_removed = 0          # inline tags dropped from translations (<b>, <em>, <i>, <a>)
        self.verse_joins = 0           # <j> verse-line join markers replaced by a space
        self.ws_changed = 0            # values whose whitespace was trimmed/collapsed
        self.not_nfc = 0               # values that were not in Unicode NFC (left unchanged)

    def as_dict(self) -> dict[str, int]:
        return dict(vars(self))


def clean(value: str, stats: CleanStats, allow_tags: bool) -> str:
    """Strip inline markup and normalise whitespace.  Letters and punctuation are never changed."""
    if unicodedata.normalize("NFC", value) != value:
        stats.not_nfc += 1
    v = value
    if "<" in v or ">" in v:
        if not allow_tags:
            raise BilaraError(f"unexpected markup in root text: {value!r}")
        for m in KNOWN_TAGS.finditer(v):
            if m.group(1) == "j":
                stats.verse_joins += 1
            else:
                stats.tags_removed += 1
        v = v.replace("<j>", " ")
        v = KNOWN_TAGS.sub("", v)
        if "<" in v or ">" in v:
            raise BilaraError(f"unknown markup left after cleaning: {value!r}")
    w = WS_RE.sub(" ", v).strip()
    if w != v:
        stats.ws_changed += 1
    return w


# --------------------------------------------------------------------- lines
@dataclass
class Line:
    ref: str            # bilara segment id, e.g. "mn41:7.1"
    o: str              # Pali after cleaning ("" if the root value is empty)
    en: str             # English after cleaning ("" if no translation for this id)
    html: str           # markup template (only used to detect headings)

    @property
    def prefix(self) -> str:
        return self.ref.split(":", 1)[0]

    @property
    def loc(self) -> str:
        return self.ref.split(":", 1)[1]

    @property
    def para(self) -> tuple[str, tuple[str, ...]]:
        parts = self.loc.split(".")
        return self.prefix, tuple(parts[:-1])

    @property
    def is_title(self) -> bool:
        return self.loc.split(".")[0] == "0"

    @property
    def heading_level(self) -> int:
        m = HEADING_RE.search(self.html)
        return int(m.group(1)) if m else 0

    @property
    def is_heading(self) -> bool:
        return self.is_title or self.heading_level > 0

    @property
    def opens_block(self) -> bool:
        """True where an inner sutta (<article>) or range (<section>) starts."""
        return bool(BLOCK_RE.search(self.html))


@dataclass
class TextFiles:
    uid: str
    root: Path
    translation: Path | None
    html: Path | None


def load_text(files: TextFiles, stats: CleanStats) -> tuple[list[Line], dict[str, int]]:
    root = _load_json_strict(files.root)
    tr = _load_json_strict(files.translation) if files.translation else {}
    html = _load_json_strict(files.html) if files.html else {}
    extra = [k for k in tr if k not in root]
    if extra:
        raise BilaraError(f"{files.uid}: translation ids missing from root: {extra[:5]}")
    if html and set(html) != set(root):
        raise BilaraError(f"{files.uid}: html ids differ from root ids")
    counts = {"bilara_ids": len(root), "root_empty": 0, "en_empty_or_missing": 0, "dropped_both_empty": 0}
    lines: list[Line] = []
    for ref, raw in root.items():
        o = clean(raw, stats, allow_tags=False)
        en = clean(tr[ref], stats, allow_tags=True) if ref in tr else ""
        if not o:
            counts["root_empty"] += 1
        if not en:
            counts["en_empty_or_missing"] += 1
        if not o and not en:
            counts["dropped_both_empty"] += 1
            continue
        lines.append(Line(ref=ref, o=o, en=en, html=html.get(ref, "")))
    return lines, counts


def text_len(lines: list[Line], key: str) -> int:
    """Length of the text corpus3.derive_texts() builds: non-empty values joined by one space."""
    vals = [getattr(ln, key) for ln in lines if getattr(ln, key)]
    return sum(len(v) for v in vals) + max(0, len(vals) - 1)


# ------------------------------------------------------------------ splitting
BLOCK_OPEN_RE = re.compile(r"<(p|blockquote|h[1-6]|ol|ul|li|article|section)\b")


@dataclass
class Unit:
    start: int          # index of first line
    end: int            # index after last line
    kind: str           # boundary before this unit: "first", "para" (bilara paragraph changes)
                        # or "html" (an html block opens inside one bilara paragraph)
    heading_only: bool  # every line is a title/heading line
    starts_block: bool  # first line is a heading or opens an <article>/<section>


def opens_html_block(line: Line) -> bool:
    return bool(BLOCK_OPEN_RE.search(line.html.split("{}")[0]))


def units(lines: list[Line]) -> list[Unit]:
    """Cut points: every bilara-paragraph change, plus every html block start inside one."""
    out: list[Unit] = []
    i = 0
    while i < len(lines):
        kind = "first" if i == 0 else ("para" if lines[i].para != lines[i - 1].para else "html")
        j = i + 1
        while j < len(lines) and lines[j].para == lines[i].para and not opens_html_block(lines[j]):
            j += 1
        chunk = lines[i:j]
        out.append(Unit(start=i, end=j, kind=kind,
                        heading_only=all(ln.is_heading for ln in chunk),
                        starts_block=chunk[0].is_heading or chunk[0].opens_block))
        i = j
    return out


MAX_CHARS = 5000
MIN_CHARS = 2000


def plan_parts(lines: list[Line], max_chars: int = MAX_CHARS, min_chars: int = MIN_CHARS
               ) -> list[tuple[int, int]]:
    """Line ranges [(start, end), …] for the parts of one text.

    A text whose English and Pali are both ≤ max_chars stays whole.  Otherwise a dynamic
    programme chooses cuts that minimise:
      * parts longer than max_chars (very expensive) or shorter than min_chars (expensive),
      * the number of parts (fixed cost per part), and distance from ~3,500 characters,
      * the kind of cut: right before a heading / inner sutta (free), between bilara paragraphs
        (small cost), between html paragraphs inside one bilara paragraph (higher cost: used
        only where a bilara paragraph is itself too long, e.g. the lists of DN 33/34);
    a cut right after a heading-only unit (which would orphan the heading) is forbidden.
    Size of a part = max(English length, Pali length) of the text it would contain.
    """
    n = len(lines)
    if max(text_len(lines, "en"), text_len(lines, "o")) <= max_chars:
        return [(0, n)]
    paras = units(lines)
    P = len(paras)
    # prefix sums over lines: (sum of lengths of non-empty values, count of non-empty values)
    pre = {k: [(0, 0)] for k in ("o", "en")}
    for ln in lines:
        for k in ("o", "en"):
            s, c = pre[k][-1]
            v = getattr(ln, k)
            pre[k].append((s + len(v), c + (1 if v else 0)) if v else (s, c))

    def size(a: int, b: int) -> int:     # paragraphs a … b-1
        lo, hi = paras[a].start, paras[b - 1].end
        best = 0
        for k in ("o", "en"):
            s = pre[k][hi][0] - pre[k][lo][0]
            c = pre[k][hi][1] - pre[k][lo][1]
            best = max(best, s + max(0, c - 1))
        return best

    def part_cost(m: int) -> float:
        c = 400.0 + 30.0 * ((m - 3500) / 1000.0) ** 2
        if m > max_chars:
            c += 5000.0 + 3.0 * (m - max_chars)
        if m < min_chars:
            c += 2.0 * (min_chars - m)
        return c

    def cut_cost(a: int) -> float:       # cut right before unit a
        if paras[a - 1].heading_only:
            return 1e9
        if paras[a].starts_block:
            return 0.0
        return 150.0 if paras[a].kind == "para" else 600.0

    INF = float("inf")
    best = [INF] * (P + 1)
    prev = [-1] * (P + 1)
    best[0] = 0.0
    for b in range(1, P + 1):
        for a in range(b - 1, -1, -1):
            s = size(a, b)
            if s > 3 * max_chars and a < b - 1:
                break
            if best[a] == INF:
                continue
            c = best[a] + part_cost(s) + (cut_cost(a) if a > 0 else 0.0)
            if c < best[b]:
                best[b] = c
                prev[b] = a
    cuts = []
    b = P
    while b > 0:
        a = prev[b]
        if a < 0:
            raise BilaraError("no partition found")
        cuts.append((paras[a].start, paras[b - 1].end))
        b = a
    cuts.reverse()
    return cuts


def cut_kinds(lines: list[Line], plan: list[tuple[int, int]]) -> list[str]:
    """For each cut of a plan: 'heading' (before a heading / inner sutta), 'para' or 'html'."""
    by_start = {u.start: u for u in units(lines)}
    out = []
    for a, _ in plan[1:]:
        u = by_start[a]
        out.append("heading" if u.starts_block else u.kind)
    return out


# ------------------------------------------------------------------- hashing
def hash_files(paths: list[Path], base: Path) -> str:
    """sha256 over the sorted files: for each, relative path, NUL, bytes, NUL."""
    h = hashlib.sha256()
    for p in sorted(paths, key=lambda q: q.relative_to(base).as_posix()):
        h.update(p.relative_to(base).as_posix().encode("utf-8") + b"\0")
        h.update(p.read_bytes() + b"\0")
    return h.hexdigest()
