"""Minimal, brace-aware wikitext handling for the Wikisource pages we use.

Only the templates that occur in our sources are interpreted:
  {{ProperNoun|X}}, {{lang|zh|X}}, {{sc|X}}  -> X (inline text)
  {{annotate|...}}                           -> commentary (Zhu Xi's notes)
Every other template is dropped from the main text.
"""

from __future__ import annotations

import re

INLINE_TEMPLATES = {"propernoun", "lang", "sc", "pn", "專名號"}


def _parse_templates(text: str):
    """Yield ('text', str) and ('tpl', name, params[list[str]]) pieces."""
    i, n = 0, len(text)
    buf = []
    while i < n:
        if text.startswith("{{", i):
            if buf:
                yield ("text", "".join(buf))
                buf = []
            depth, j = 0, i
            while j < n:
                if text.startswith("{{", j):
                    depth += 1
                    j += 2
                elif text.startswith("}}", j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                else:
                    j += 1
            inner = text[i + 2 : j - 2]
            parts = _split_top_level(inner)
            yield ("tpl", parts[0].strip(), parts[1:])
            i = j
        else:
            buf.append(text[i])
            i += 1
    if buf:
        yield ("text", "".join(buf))


def _split_top_level(inner: str) -> list[str]:
    parts, depth, cur = [], 0, []
    i = 0
    while i < len(inner):
        if inner.startswith("{{", i):
            depth += 1
            cur.append("{{")
            i += 2
            continue
        if inner.startswith("}}", i):
            depth -= 1
            cur.append("}}")
            i += 2
            continue
        ch = inner[i]
        if ch == "|" and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    parts.append("".join(cur))
    return parts


def clean(text: str) -> str:
    """Render inline templates to plain text, drop all other templates."""
    out = []
    for piece in _parse_templates(text):
        if piece[0] == "text":
            out.append(piece[1])
        else:
            _, name, params = piece
            if name.lower() in INLINE_TEMPLATES and params:
                out.append(clean(params[-1]))
            # annotate and unknown templates are dropped
    rendered = "".join(out)
    rendered = re.sub(r"<[^>]+>", "", rendered)  # stray HTML tags
    rendered = rendered.replace("'''", "").replace("''", "")
    return rendered


def split_annotated(line: str) -> tuple[str, list[str]]:
    """Split a Zhu Xi 集注 line into (main text, [commentary blocks])."""
    main, notes = [], []
    for piece in _parse_templates(line):
        if piece[0] == "text":
            main.append(piece[1])
        else:
            _, name, params = piece
            if name.lower() == "annotate":
                notes.append(clean("|".join(params)).strip())
            elif name.lower() in INLINE_TEMPLATES and params:
                main.append(clean(params[-1]))
    return "".join(main).strip(), notes
