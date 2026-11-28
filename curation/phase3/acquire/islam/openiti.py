"""Reader for OpenITI mARkdown files (the two al-Nawawī texts used by the `islam` group).

mARkdown conventions handled (see https://maximromanov.github.io/mARkdown/):
  ######OpenITI#  … #META#Header#End#      metadata header (kept apart, never part of the text)
  ### | title / ### || title / ### ||| n   structural headings, level = number of bars
  # text                                    start of a paragraph
  ~~text                                    continuation line of the paragraph above
  PageV01P028                               page marker (own line or inline)        -> dropped
  ms012                                     milestone marker (inline)                 -> dropped
  %~%                                       hemistich separator in verse              -> one space
Everything else is text and is kept verbatim (only whitespace is normalised).
"""

from __future__ import annotations

import collections
import re
from dataclasses import dataclass, field

PAGE = re.compile(r"PageV\d+P\d+")
MILESTONE = re.compile(r"\bms\d+\b")
HEMISTICH = "%~%"

stats: collections.Counter = collections.Counter()


@dataclass
class Block:
    level: int                      # 1, 2, 3 for ### |, ||, |||; 0 for text before any heading
    heading: str                    # heading text as printed after the bars (stripped)
    line: int                       # 1-based line number of the heading in the file
    paragraphs: list[str] = field(default_factory=list)
    para_lines: list[int] = field(default_factory=list)   # file line where each paragraph starts


def clean_inline(s: str) -> str:
    n_page = len(PAGE.findall(s))
    n_ms = len(MILESTONE.findall(s))
    stats["page_markers"] += n_page
    stats["milestones"] += n_ms
    s = PAGE.sub(" ", s)
    s = MILESTONE.sub(" ", s)
    if HEMISTICH in s:
        stats["hemistich_separators"] += s.count(HEMISTICH)
        s = s.replace(HEMISTICH, " ")
    return s


def norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def read(path, join_across_pages: bool = True) -> tuple[str, list[Block]]:
    """(metadata header, blocks).  Each block = one heading and the paragraphs under it.

    With join_across_pages, a paragraph mark that directly follows a page marker is treated as
    the continuation of the paragraph interrupted by the page break (the digital text opens a
    new "# " paragraph after every page marker, often in mid-sentence)."""
    raw = path.read_text(encoding="utf-8")
    head, sep, body = raw.partition("#META#Header#End#")
    if not sep:
        raise ValueError(f"{path}: no OpenITI metadata header")
    offset = head.count("\n")
    blocks = [Block(0, "", 0)]
    cur_para: list[str] | None = None
    after_page = False

    def flush():
        nonlocal cur_para
        if cur_para is not None:
            text = norm_ws(" ".join(cur_para))
            if text:
                blocks[-1].paragraphs.append(text)
            else:
                stats["empty_paragraphs"] += 1
                blocks[-1].para_lines.pop()
        cur_para = None

    for i, line in enumerate(body.split("\n"), start=offset + 1):
        m = re.match(r"^### (\|+) ?(.*)$", line)
        if m:
            flush()
            after_page = False
            blocks.append(Block(len(m.group(1)), norm_ws(clean_inline(m.group(2))), i))
            continue
        if line.startswith("# "):
            content = line[2:]
            if PAGE.fullmatch(content.strip()):          # "# PageV01P035": a page marker only
                stats["page_markers"] += 1
                after_page = True
                continue
            if (after_page and join_across_pages and cur_para is not None
                    and not re.match(r"\s*\d+\s*/\s*\d+", content)):     # never swallow a numbered ḥadīth
                stats["paragraphs_joined_across_page_break"] += 1
                cur_para.append(clean_inline(content))
                after_page = False
                continue
            flush()
            after_page = False
            cur_para = [clean_inline(content)]
            blocks[-1].para_lines.append(i)
            continue
        if line.startswith("~~"):
            if cur_para is None:
                raise ValueError(f"{path}:{i}: continuation line without paragraph")
            cur_para.append(clean_inline(line[2:]))
            continue
        if PAGE.fullmatch(line.strip()):
            stats["page_markers"] += 1
            after_page = True
            continue
        if not line.strip():
            continue
        if line.startswith("#"):
            raise ValueError(f"{path}:{i}: unhandled mARkdown line {line[:60]!r}")
        # a bare text line (not used in these files)
        raise ValueError(f"{path}:{i}: text line without paragraph mark {line[:60]!r}")
    flush()
    return head, blocks


def meta(head: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r"^#META# (\S+)\s*::\s*(.*)$", head, flags=re.M):
        out[m.group(1)] = m.group(2).strip()
    return out
