"""Tiny Markdown → HTML for the project's own docs (no third-party dependency).

Supports what docs/*.md use: headings, paragraphs, nested bullet / numbered
lists, pipe tables, fenced code, blockquotes, horizontal rules, **bold**,
`code`. Input is trusted project text, but everything is HTML-escaped anyway.
"""

from __future__ import annotations

import html
import re

_LIST = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


def _inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t


def _slug(t: str) -> str:
    return re.sub(r"[^\w一-鿿]+", "-", t).strip("-").lower()


def _table(rows: list[str]) -> str:
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head, body = cells[0], cells[2:]
    out = ["<table><thead><tr>", *(f"<th>{_inline(c)}</th>" for c in head), "</tr></thead><tbody>"]
    for r in body:
        out += ["<tr>", *(f"<td>{_inline(c)}</td>" for c in r), "</tr>"]
    return "".join(out + ["</tbody></table>"])


def _lists(lines: list[str]) -> str:
    """Nested lists by indentation; continuation lines join the previous item."""
    out, stack = [], []  # stack of (indent, tag)
    for ln in lines:
        m = _LIST.match(ln)
        if not m:
            out.append(" " + _inline(ln.strip()))
            continue
        ind, mark, text = len(m.group(1)), m.group(2), m.group(3)
        tag = "ol" if mark[0].isdigit() else "ul"
        while stack and stack[-1][0] > ind:
            out.append(f"</li></{stack.pop()[1]}>")
        if stack and stack[-1][0] == ind:
            if stack[-1][1] != tag:
                out.append(f"</li></{stack.pop()[1]}>")
                start = f' start="{mark[:-1]}"' if tag == "ol" else ""
                out.append(f"<{tag}{start}>")
                stack.append((ind, tag))
            else:
                out.append("</li>")
        else:
            start = f' start="{mark[:-1]}"' if tag == "ol" and mark != "1." else ""
            out.append(f"<{tag}{start}>")
            stack.append((ind, tag))
        out.append("<li>" + _inline(text))
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out)


def render(md: str) -> str:
    lines = md.splitlines()
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            n, t = len(m.group(1)), m.group(2)
            out.append(f'<h{n} id="{_slug(t)}">{_inline(t)}</h{n}>')
            i += 1
            continue
        if re.match(r"^-{3,}\s*$", ln):
            out.append("<hr>")
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            out.append(_table(lines[i:j]))
            i = j
            continue
        if ln.startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            out.append("<blockquote>" + render("\n".join(l[1:].lstrip() for l in lines[i:j])) + "</blockquote>")
            i = j
            continue
        if _LIST.match(ln):
            j = i
            while j < len(lines) and lines[j].strip() and (
                    _LIST.match(lines[j]) or lines[j].startswith((" ", "\t"))):
                j += 1
            out.append(_lists(lines[i:j]))
            i = j
            continue
        j = i + 1          # a paragraph always consumes at least its first line (e.g. "#tag", "#####x")
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#{1,4}\s|\||```|>|-{3,}\s*$)", lines[j]) \
                and not _LIST.match(lines[j]):
            j += 1
        out.append("<p>" + _inline(" ".join(l.strip() for l in lines[i:j])) + "</p>")
        i = j
    return "\n".join(out)
