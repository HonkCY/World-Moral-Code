"""Wikitext helpers for the confucian-neo build (zh.wikisource pages).

Only markup is removed; no character of the running text is added or changed.
"""
from __future__ import annotations

import html
import re


def tokenize(s: str) -> list[tuple]:
    """Split wikitext into ('text', str) and ('tpl', name, [args]) tokens (nested {{...}} aware)."""
    out: list[tuple] = []
    buf: list[str] = []
    i, n = 0, len(s)
    while i < n:
        if s.startswith("{{", i):
            depth, j = 0, i
            while j < n:
                if s.startswith("{{", j):
                    depth += 1
                    j += 2
                    continue
                if s.startswith("}}", j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                    continue
                j += 1
            if depth != 0:
                raise ValueError(f"unbalanced template at {i}: {s[i:i + 60]!r}")
            inner = s[i + 2:j - 2]
            parts, cur, d, k = [], [], 0, 0
            while k < len(inner):
                two = inner[k:k + 2]
                if two in ("{{", "[["):
                    d += 1
                    cur.append(two)
                    k += 2
                    continue
                if two in ("}}", "]]"):
                    d -= 1
                    cur.append(two)
                    k += 2
                    continue
                if inner[k] == "|" and d == 0:
                    parts.append("".join(cur))
                    cur = []
                    k += 1
                    continue
                cur.append(inner[k])
                k += 1
            parts.append("".join(cur))
            if buf:
                out.append(("text", "".join(buf)))
                buf = []
            out.append(("tpl", parts[0].strip(), parts[1:]))
            i = j
        else:
            buf.append(s[i])
            i += 1
    if buf:
        out.append(("text", "".join(buf)))
    return out


_LINK2 = re.compile(r"\[\[([^\[\]|]*)\|([^\[\]]*)\]\]")
_LINK1 = re.compile(r"\[\[([^\[\]|]*)\]\]")
_CONV_A = re.compile(r"-\{A\|([^{}]*)\}-")
_CONV = re.compile(r"-\{([^{}|]*)\}-")


def strip_links(s: str) -> str:
    """[[target|label]] -> label, [[target]] -> target."""
    s = _LINK2.sub(r"\2", s)
    return _LINK1.sub(r"\1", s)


def strip_conv(s: str) -> str:
    """Language-conversion markup -{X}- / -{A|X}- -> X."""
    return _CONV.sub(r"\1", _CONV_A.sub(r"\1", s))


_REF = re.compile(r"<ref(?:\s[^>]*)?>(.*?)</ref>", re.S)
_REF_EMPTY = re.compile(r"<ref(?:\s[^>]*)?/>")


def pull_refs(s: str) -> tuple[str, list[tuple[str, str]]]:
    """Remove <ref>…</ref> footnotes. Returns (text, [(preceding_text_tail, note)])."""
    notes = []
    out = []
    pos = 0
    for m in _REF.finditer(s):
        out.append(s[pos:m.start()])
        tail = "".join(out)[-12:]
        notes.append((tail, m.group(1).strip()))
        pos = m.end()
    out.append(s[pos:])
    return _REF_EMPTY.sub("", "".join(out)), notes


def strip_tags(s: str, tags=("u", "b", "i", "span", "big", "small", "sup", "sub", "s")) -> str:
    for t in tags:
        s = re.sub(rf"</?{t}(?:\s[^>]*)?>", "", s)
    return s


def plain(s: str) -> str:
    """Links, conversion markup, simple inline tags and HTML entities removed."""
    return html.unescape(strip_tags(strip_conv(strip_links(s))))


def has_markup(s: str) -> bool:
    return bool(re.search(r"[\[\]{}<>|]|''|-\{|\}-", s))
