"""Strict wikitext helpers for the zh.wikisource pages used by the daoism group.

Only the markup that occurs in the cached pages is handled; any other template or tag raises
ValueError, so a change on Wikisource cannot slip silently into the corpus.

inline(s) turns one stretch of wikitext into
    text      the running text (all whitespace removed, incl. U+3000; classical Chinese has none)
    notes     [(offset, kind, note_text)]   kind '*' = {{*|…}} small-type note,
                                            'annotation' = {{annotation|…}} (成玄英疏 in 南華真經註疏)
    variants  [(offset, kind, reading, other)]  kind '另' = {{另|A|B}} (A printed, B = variant reading),
                                            '參' = {{參|A|B}} (A printed, B = editor's gloss)
    refs      [editor's <ref> notes]
offset = number of characters of running text printed before the note / variant.
"""
from __future__ import annotations

import re

WS = re.compile(r"[\s　]+")
LANGCONV = re.compile(r"-\{([^{}]*)\}-")


def template_end(s: str, i: int) -> int:
    assert s.startswith("{{", i), s[i:i + 20]
    depth, j = 0, i
    while j < len(s):
        if s.startswith("{{", j):
            depth += 1
            j += 2
        elif s.startswith("}}", j):
            depth -= 1
            j += 2
            if depth == 0:
                return j
        else:
            j += 1
    raise ValueError(f"unbalanced template at {i}: {s[i:i + 60]!r}")


def split_args(inner: str) -> list[str]:
    out, cur, dt, dl, j = [], [], 0, 0, 0
    while j < len(inner):
        two = inner[j:j + 2]
        if two == "{{":
            dt += 1; cur.append(two); j += 2; continue
        if two == "}}":
            dt -= 1; cur.append(two); j += 2; continue
        if two == "[[":
            dl += 1; cur.append(two); j += 2; continue
        if two == "]]":
            dl -= 1; cur.append(two); j += 2; continue
        c = inner[j]
        if c == "|" and dt == 0 and dl == 0:
            out.append("".join(cur)); cur = []
        else:
            cur.append(c)
        j += 1
    out.append("".join(cur))
    return out


def strip_refs(s: str) -> tuple[str, list[str]]:
    refs = [re.sub(r"\s+", " ", m.group(1)).strip() for m in re.finditer(r"<ref[^>/]*>(.*?)</ref>", s, re.S)]
    s = re.sub(r"<ref[^>/]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"<ref[^>]*/>", "", s)
    return s, refs


def links(s: str) -> str:
    def rep(m: re.Match) -> str:
        inner = m.group(1)
        return inner.split("|", 1)[1] if "|" in inner else inner
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\[\[([^\[\]]*)\]\]", rep, s)
    return s


def inline(s: str, allow_unknown_char: bool = False) -> tuple[str, list, list, list]:
    s, refs = strip_refs(s)
    s = LANGCONV.sub(r"\1", s)
    if "-{" in s or "}-" in s:
        raise ValueError("unhandled language-converter markup: " + s[:80])
    text: list[str] = []
    notes: list[tuple] = []
    variants: list[tuple] = []
    n = 0
    i = 0
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            args = split_args(s[i + 2:e - 2])
            name = args[0].strip()
            if name in ("*", "annotation"):
                body = "|".join(args[1:])
                t, sub_notes, sub_vars, sub_refs = inline(body)
                if sub_notes:
                    raise ValueError("nested note: " + s[i:e][:80])
                refs += sub_refs
                if t:
                    notes.append((n, "*" if name == "*" else "annotation", t))
            elif name in ("另", "參"):
                if len(args) != 3:
                    raise ValueError(f"bad {name} template: " + s[i:e])
                a = WS.sub("", links(args[1]))
                b = WS.sub("", links(args[2]))
                variants.append((n, name, a, b))
                text.append(a)
                n += len(a)
            elif name == "?" and allow_unknown_char:
                text.append("{{?}}")
                n += 5
            else:
                raise ValueError(f"unexpected template {name!r}: {s[i:e][:80]}")
            i = e
            continue
        if s.startswith("[[", i):
            e = s.index("]]", i) + 2
            t = links(s[i:e])
            t = WS.sub("", t)
            text.append(t)
            n += len(t)
            i = e
            continue
        if s.startswith("<", i):
            m = re.match(r"</?(big|onlyinclude|poem)\s*/?>", s[i:])
            if m:
                i += m.end()
                continue
            raise ValueError("unexpected markup in Chinese text: " + s[i:i + 60])
        if s.startswith("'''", i) or s.startswith("''", i):
            raise ValueError("unexpected bold/italic markup: " + s[i:i + 60])
        c = s[i]
        if not WS.match(c):
            text.append(c)
            n += 1
        i += 1
    return "".join(text), notes, variants, refs


def remove_top_templates(s: str, names: set[str]) -> tuple[str, list[str]]:
    """Remove every top-level template whose (case-insensitive) name is in names."""
    out, removed, i = [], [], 0
    low = {x.lower() for x in names}
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            name = split_args(s[i + 2:e - 2])[0].strip().lower()
            if name in low:
                removed.append(s[i:e])
                i = e
                continue
            out.append(s[i:e])
            i = e
            continue
        out.append(s[i])
        i += 1
    return "".join(out), removed


def strip_categories(s: str) -> str:
    s = re.sub(r"\[\[(?:Category|分类|分類|[a-z]{2,3}):[^\]]*\]\]", "", s)
    return s


def paragraphs(s: str) -> list[str]:
    """MediaWiki paragraphs: blocks separated by blank lines."""
    return [p.strip("\n") for p in re.split(r"\n[ \t]*\n", s) if p.strip()]
