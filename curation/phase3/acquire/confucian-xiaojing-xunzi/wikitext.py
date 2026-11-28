"""Small, strict wikitext helpers for group confucian-xiaojing-xunzi.

Only the markup that actually occurs in the cached pages is handled; anything else raises
ValueError so that a change on Wikisource cannot slip silently into the corpus.
"""
from __future__ import annotations

import html
import re

LANGCONV = re.compile(r"-\{([^{}]*)\}-")          # zh language-converter guard: -{X}- -> X


def template_end(s: str, i: int) -> int:
    """s[i:i+2] == '{{'; return the index just after the matching '}}'."""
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
    """Split 'name|a|b' at top-level pipes (not inside {{ }} or [[ ]])."""
    out, cur, depth_t, depth_l, j = [], [], 0, 0, 0
    while j < len(inner):
        if inner.startswith("{{", j):
            depth_t += 1; cur.append("{{"); j += 2; continue
        if inner.startswith("}}", j):
            depth_t -= 1; cur.append("}}"); j += 2; continue
        if inner.startswith("[[", j):
            depth_l += 1; cur.append("[["); j += 2; continue
        if inner.startswith("]]", j):
            depth_l -= 1; cur.append("]]"); j += 2; continue
        c = inner[j]
        if c == "|" and depth_t == 0 and depth_l == 0:
            out.append("".join(cur)); cur = []
        else:
            cur.append(c)
        j += 1
    out.append("".join(cur))
    return out


def remove_template(s: str, name_re: str) -> tuple[str, list[str]]:
    """Remove every top-level template whose name matches name_re; return (text, removed raws)."""
    out, removed, i = [], [], 0
    pat = re.compile(r"\{\{\s*(?:" + name_re + r")\s*(?:\||\}\})")
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        e = template_end(s, m.start())
        removed.append(s[m.start():e])
        i = e
    return "".join(out), removed


# ------------------------------------------------------------------ Chinese pages
ZH_WS = re.compile(r"\s+")


def zh_notes(s: str) -> tuple[str, list[tuple[int, str]], list[tuple[int, str, str]]]:
    """Split Chinese wikitext with small-type notes {{*|...}} into
    (main text, [(offset, note)], [(offset, reading, variant)]).

    * offset = number of characters of main text printed before the note / variant.
    * {{另|A|B}} (Wikisource variant tooltip "一作「B」") keeps A in the text and is reported.
    * whitespace is removed from both text and notes (classical Chinese has none).
    """
    s = LANGCONV.sub(r"\1", s)
    if "-{" in s or "}-" in s:
        raise ValueError("unhandled language-converter markup: " + s[:80])
    main: list[str] = []
    notes: list[tuple[int, str]] = []
    variants: list[tuple[int, str, str]] = []
    n = 0
    i = 0
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            args = split_args(s[i + 2:e - 2])
            name = args[0].strip()
            if name == "*":
                note_text, note_notes, note_vars = zh_notes("|".join(args[1:]))
                if note_notes:
                    raise ValueError("nested note inside note: " + s[i:e][:80])
                # a variant inside a note: keep the reading, nothing else to record
                if note_text:
                    notes.append((n, note_text))
            elif name == "另":
                if len(args) != 3:
                    raise ValueError("bad 另 template: " + s[i:e])
                a = ZH_WS.sub("", args[1]); b = ZH_WS.sub("", args[2])
                variants.append((n, a, b))
                main.append(a); n += len(a)
            else:
                raise ValueError(f"unexpected template {name!r}: {s[i:e][:80]}")
            i = e
            continue
        if s.startswith("[[", i) or s.startswith("<", i) or s.startswith("'''", i):
            raise ValueError("unexpected markup in Chinese text: " + s[i:i + 60])
        c = s[i]
        if not c.isspace():
            main.append(c); n += 1
        i += 1
    return "".join(main), notes, variants


# ------------------------------------------------------------------ English pages
def strip_comments(s: str) -> str:
    return re.sub(r"<!--.*?-->", "", s, flags=re.S)


def strip_noinclude(s: str) -> str:
    return re.sub(r"<noinclude>.*?</noinclude>", "", s, flags=re.S)


def render_links(s: str) -> str:
    """[[target|display]] -> display ; [[target]] -> target."""
    def rep(m: re.Match) -> str:
        inner = m.group(1)
        if "|" in inner:
            return inner.split("|", 1)[1]
        return inner
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\[\[([^\[\]]*)\]\]", rep, s)
    return s


EN_SIMPLE_KEEP1 = {"tooltip", "sc", "c", "center", "larger", "smaller", "xx-smaller", "asc", "bl/il", "bl",
                   "SIC", "center block", "nowrap"}
EN_DROP = {"dhr", "rule", "nop", "smallrefs", "running header", "rh", "smaller block/s", "smaller block/e",
           "hwe", "DJVU page link"}


def render_en_templates(s: str) -> str:
    """Render the en.wikisource templates used in SBE vol. 3 to plain text (innermost first)."""
    out, i = [], 0
    while i < len(s):
        if s.startswith("{{", i):
            e = template_end(s, i)
            args = split_args(s[i + 2:e - 2])
            name = args[0].strip()
            rargs = [render_en_templates(a) for a in args[1:]]
            if name in EN_DROP:
                rep = ""
            elif name in EN_SIMPLE_KEEP1:
                rep = rargs[0] if rargs else ""
            elif name == "sp":                       # spaced letters; last letter kept apart
                rep = "".join(rargs)
            elif name == "lang":
                rep = rargs[1]
            elif name == "fqm":                      # floating quotation mark, default "
                rep = rargs[0] if rargs and rargs[0] else '"'
            elif name == "hws":                      # hyphenated word start: show the whole word
                rep = rargs[1]
            elif name == "anchor+":
                rep = rargs[1]
            elif name == "ditto":                    # arg 1 is an invisible sizer, arg 2 the printed text
                rep = rargs[1] if len(rargs) > 1 else "\u201e"
            elif name in ("gap", "nbsp"):
                rep = " "
            elif name == "parabr":
                rep = "\n"
            elif name == "AD":
                rep = "A.D."
            elif name == "BC":
                rep = "B.C."
            else:
                raise ValueError(f"unhandled template {name!r}: {s[i:e][:80]}")
            out.append(rep)
            i = e
            continue
        out.append(s[i])
        i += 1
    return "".join(out)


def render_en(s: str) -> str:
    """Wikitext fragment (no refs) -> plain text with '\n' line breaks."""
    s = strip_comments(s)
    s = render_en_templates(s)
    s = render_links(s)
    s = re.sub(r"</?poem>", "\n", s)
    s = re.sub(r"<br\s*/?>", "\n", s)
    if re.search(r"<(?!/?section)[a-zA-Z]", s):
        raise ValueError("unexpected HTML in English text: " + re.search(r"<[^>]*>", s).group(0))
    s = s.replace("'''", "").replace("''", "")
    s = html.unescape(s)
    return s


def normalise_en(s: str) -> str:
    """Whitespace normalisation: single spaces inside lines, one '\n' between non-empty lines."""
    lines = [re.sub(r"[ \t ]+", " ", ln).strip() for ln in s.split("\n")]
    return "\n".join(ln for ln in lines if ln)
