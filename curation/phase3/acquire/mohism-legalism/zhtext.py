"""Strict reader for the zh.wikisource chapter pages of 墨子 and 韓非子 (group mohism-legalism).

Only the markup that actually occurs in the cached pages is handled; anything else raises
ValueError, so that a change on Wikisource cannot slip silently into the corpus.

Page body = the text between <onlyinclude> and </onlyinclude>.
Paragraph  = a block separated by blank lines (MediaWiki paragraph semantics).
Label line = a paragraph of the form  :'''…'''  (section titles printed after a section in
             韓非子 內儲說上/下, 外儲說右上/右下 and 八經); it is returned as the `label` of the
             preceding paragraph and also kept at the end of that paragraph's text, where the
             printed edition has it.
Inline markup handled:  -{X}- (language-converter guard) -> X ;  {{另|A|B}} (variant tooltip
             "一作B") -> A, the variant reported;  <ref>…</ref> (editor's note) -> removed and
             reported.  All whitespace is removed (classical Chinese has none).
"""
from __future__ import annotations

import re

LANGCONV = re.compile(r"-\{([^{}]*)\}-")
LABEL = re.compile(r"^:\s*'''(.+?)'''\s*$")


def template_end(s: str, i: int) -> int:
    """s[i:i+2] == '{{'; return the index just after the matching '}}'."""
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


def body(raw: str) -> str:
    m = re.findall(r"<onlyinclude>(.*?)</onlyinclude>", raw, flags=re.S)
    if len(m) != 1:
        raise ValueError(f"expected one <onlyinclude> block, found {len(m)}")
    return re.sub(r"<!--.*?-->", "", m[0], flags=re.S)


def inline(s: str) -> tuple[str, list[tuple[int, str, str]], list[str]]:
    """Render one paragraph: (text, [(offset, reading, variant)], [ref notes])."""
    refs: list[str] = []

    def _ref(m: re.Match) -> str:
        refs.append(m.group(1).strip())
        return ""
    s = re.sub(r"<ref(?:\s[^>]*)?>(.*?)</ref>", _ref, s, flags=re.S)
    s = LANGCONV.sub(r"\1", s)
    if "-{" in s or "}-" in s:
        raise ValueError("unhandled language-converter markup: " + s[:80])
    out: list[str] = []
    variants: list[tuple[int, str, str]] = []
    i = 0
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            parts = s[i + 2:e - 2].split("|")
            name = parts[0].strip()
            if name == "另" and len(parts) == 3:
                a, b = re.sub(r"\s+", "", parts[1]), re.sub(r"\s+", "", parts[2])
                variants.append((len("".join(out)), a, b))
                out.append(a)
            else:
                raise ValueError(f"unexpected template {name!r}: {s[i:e][:80]}")
            i = e
            continue
        if s.startswith("[[", i) or s.startswith("<", i) or s.startswith("''", i) or s[i] in "{}|":
            raise ValueError("unexpected markup in Chinese text: " + s[i:i + 60])
        if not s[i].isspace():
            out.append(s[i])
        i += 1
    return "".join(out), variants, refs


def paragraphs(raw: str) -> list[dict]:
    """[{'text', 'label', 'variants', 'refs'}] for one chapter page."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", body(raw)) if b.strip()]
    out: list[dict] = []
    for b in blocks:
        m = LABEL.match(b)
        if m:
            if not out or out[-1]["label"] is not None:
                raise ValueError("label line without a preceding paragraph: " + b)
            lab, var, refs = inline(m.group(1))
            if var or refs:
                raise ValueError("markup inside a label line: " + b)
            out[-1]["label"] = lab
            out[-1]["text"] += lab
            continue
        if "\n:" in b or b.startswith(":"):
            raise ValueError("unexpected indented line: " + b[:60])
        text, var, refs = inline(b)
        if not text:
            raise ValueError("empty paragraph: " + b[:60])
        out.append({"text": text, "label": None, "variants": var, "refs": refs})
    return out


def revid(html: str) -> str:
    m = re.search(r'"wgCurRevisionId":(\d+)', html)
    if not m:
        raise ValueError("no wgCurRevisionId in page html")
    return m.group(1)


def textquality(raw: str) -> str | None:
    m = re.search(r"\{\{\s*[Tt]extquality\s*\|\s*([0-9]+%)\s*\}\}", raw)
    return m.group(1) if m else None


def header_notes(raw: str) -> str | None:
    """Plain text of the |notes= field of the page header, if any (minus the textquality tag)."""
    m = re.search(r"\|\s*notes\s*=(.*?)\n(?:\||\}\})", raw, flags=re.S)
    if not m:
        return None
    s = re.sub(r"\{\{\s*[Tt]extquality\s*\|[^}]*\}\}", "", m.group(1))
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = s.replace("'''", "").replace("''", "").strip()
    return s or None
