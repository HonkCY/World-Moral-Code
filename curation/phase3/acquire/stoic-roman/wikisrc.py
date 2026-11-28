"""Wikisource (ProofreadPage) wikitext -> plain text, for group stoic-roman.

Only cached raw wikitext is read (.cache/sources/stoic-roman/wikisource-en/...).

Conversion policy (recorded in the works' notes):
* <noinclude>…</noinclude> (page headers/footers: running heads, page numbers, reference lists) dropped.
* A transcluding page's <pages index=… include=… fromsection=… tosection=…/> is resolved as ProofreadPage
  does: the first page contributes only the named section (from its begin tag to its end tag or the page
  end), the last page only up to the section's end tag, pages in between entirely.
* Pages are joined with a space; a page ending in {{nop}} or a blank line starts a new paragraph.
  {{hws|part|whole}} … {{hwe|part|whole}} (a word hyphenated across two pages) -> "whole".
* Section numbers {{verse||N}} become alignment markers (not text).
* Footnotes <ref>…</ref> are taken out of the text (with their position) and returned separately;
  <ref name=X/> re-uses are not duplicated; <ref follow=X>…</ref> continues footnote X.
  <ref group=…> notes are kept apart (for Oldfather: his textual notes, marked † in the Loeb).
* Formatting templates keep their visible text only ({{sc|…}}, {{c|…}}, {{larger|…}}, {{polytonic|…}} …);
  {{tooltip|target=X|texttip=Y}} -> X (the tooltip is a Wikisource addition, not in print);
  {{SIC|printed|correction}} -> printed; layout-only templates ({{gap}}, {{dhr}}, {{anchor}} …) dropped.
* ''italic'' / '''bold''' quotes, [[link|text]] markup and HTML tags are removed; HTML entities decoded;
  <br/> and verse layout become line breaks; whitespace collapsed.
Any template not listed below raises an error, so nothing is silently mistranslated.
"""
from __future__ import annotations

import html
import re

from common import CACHE

NL = " "
VERSE_OPEN, VERSE_CLOSE = "", ""
NOTE_OPEN, NOTE_CLOSE = "", ""
VERSE_RE = re.compile(VERSE_OPEN + r"([^" + VERSE_CLOSE + r"]*)" + VERSE_CLOSE)
NOTE_RE = re.compile(NOTE_OPEN + r"(\d+)" + NOTE_CLOSE)

# template name (lower-case) -> rendering rule
CONTENT_FIRST = {"c", "center", "larger", "smaller", "x-larger", "xx-larger", "xxx-larger", "xxxx-larger",
                 "x-smaller", "xx-smaller", "sc", "smallcaps", "polytonic", "center block", "block center",
                 "nowrap", "fine", "small-caps", "uc", "border", "italic", "bold", "x-small", "big", "small",
                 "greek", "grc", "lang-grc", "serif", "u", "underline", "blackletter", "fraktur", "sm", "hi",
                 "float center", "center/s", "outside l", "outside r", "small-caps-all", "asc", "csc"}
BLOCK = {"c", "center", "center block", "block center", "border", "float center"}
CONTENT_SECOND = {"letter-spacing", "lang", "left margin", "right margin", "font-size", "fs", "color",
                  "ls", "span", "fqm", "abbr", "xt"}
EMPTY = {"gap", "dhr", "nop", "nopt", "anchor", "anchor+", "rh", "right", "left", "smallrefs", "ts",
         "block center/s", "block center/e", "div end", "default layout", "rule", "reflist", "engine",
         "ppb", "page break", "pb", "nodent", "brace", "clear", "hr", "-", "d/s", "d/e", "dotted tc",
         "rule/s", "pdt", "fsp", "left margin/s", "left margin/e", "center/e", "c/e", "c/s", "float right",
         "float left", "sidenote", "dropinitial", "di", "x-larger/s", "x-larger/e", "larger/s", "larger/e",
         "smaller/s", "smaller/e", "fine block/s", "fine block/e", "hanging indent/s", "hanging indent/e",
         "hi/s", "hi/e", "nbsp", "ellipsis/s"}
# filled in after inspecting the template sources on Wikisource (see wikisrc_templates in the report)
SPECIAL = {}


class UnknownTemplate(Exception):
    pass


def _split_args(inner: str) -> tuple[str, list[str], dict[str, str]]:
    parts = inner.split("|")
    name = parts[0].strip()
    pos, named = [], {}
    for p in parts[1:]:
        m = re.match(r"^\s*([A-Za-z_][\w -]*?)\s*=(.*)$", p, re.S)
        if m and not m.group(1).strip().isdigit():
            named[m.group(1).strip()] = m.group(2)
        else:
            pos.append(p)
    return name, pos, named


def render_template(inner: str, verse_cb) -> str:
    name, pos, named = _split_args(inner)
    key = name.lower().replace("_", " ")
    if key == "verse":
        num = (named.get("verse") or (pos[1] if len(pos) > 1 else (pos[0] if pos else ""))).strip()
        num = re.sub(r"'''?|''", "", num).strip().rstrip(".")
        return verse_cb(num)
    if key == "hws":
        return pos[1] if len(pos) > 1 else pos[0]
    if key == "hwe":
        return ""
    if key == "tooltip":
        return named.get("target", pos[0] if pos else "")
    if key == "sic":
        return pos[0] if pos else ""
    if key in SPECIAL:
        return SPECIAL[key](pos, named)
    if key in EMPTY:
        return ""
    if key in CONTENT_FIRST:
        txt = pos[0] if pos else ""
        return (NL + txt + NL) if key in BLOCK else txt
    if key in CONTENT_SECOND:
        return pos[1] if len(pos) > 1 else ""
    raise UnknownTemplate(name + " :: " + inner[:120])


TEMPLATE_RE = re.compile(r"\{\{((?:(?!\{\{|\}\}).)*)\}\}", re.S)


def expand_templates(text: str, verse_cb) -> str:
    prev = None
    while prev != text:
        prev = text
        text = TEMPLATE_RE.sub(lambda m: render_template(m.group(1), verse_cb), text)
    return text


def strip_noinclude(t: str) -> str:
    return re.sub(r"<noinclude>.*?</noinclude>", "", t, flags=re.S)


def page_quality(t: str) -> str | None:
    m = re.search(r'<pagequality level="(\d)"', t)
    return m.group(1) if m else None


def section_slice(body: str, name: str, first: bool, last: bool) -> str:
    """Content of section `name` per ProofreadPage rules (see module docstring)."""
    b = re.search(r'<section\s+begin="%s"\s*/>' % re.escape(name), body)
    e = re.search(r'<section\s+end="%s"\s*/>' % re.escape(name), body)
    start = b.end() if (b and first) else 0
    if first and not b:
        raise ValueError(f"section {name} has no begin tag on its first page")
    end = e.start() if (e and last) else len(body)
    if last and not e and not first:
        raise ValueError(f"section {name} has no end tag on its last page")
    return body[start:end]


def join_pages(chunks: list[str]) -> str:
    out = ""
    for ch in chunks:
        if not out:
            out = ch
            continue
        tail = out.rstrip(" \t")
        if tail.endswith("\n\n") or re.search(r"\{\{nop\}\}\s*$", tail):
            out = tail + "\n\n" + ch.lstrip()
        else:
            out = tail.rstrip("\n") + " " + ch.lstrip()
    return out


REF_RE = re.compile(r"<ref(\s[^>]*?)?(/>|>(.*?)</ref>)", re.S)


def extract_refs(text: str):
    """Replace <ref>s by NOTE markers. Returns (text, notes) with notes = list of dicts
    {name, group, text}; a <ref follow=X> is appended to note X; a re-used named ref gets no marker."""
    notes: list[dict] = []
    by_name: dict[str, int] = {}

    def sub(m):
        attrs = m.group(1) or ""
        body = m.group(3)
        a = dict(re.findall(r'(\w+)\s*=\s*"([^"]*)"', attrs))
        a.update({k: v for k, v in re.findall(r"(\w+)\s*=\s*([^\s\"'/>]+)", attrs) if k not in a})
        if "follow" in a:
            i = by_name[a["follow"]]
            notes[i]["text"] += " " + (body or "")
            return ""
        if body is None:                       # <ref name=X/> re-use
            return ""
        notes.append({"name": a.get("name"), "group": a.get("group"), "text": body})
        if a.get("name"):
            by_name[a["name"]] = len(notes) - 1
        return f"{NOTE_OPEN}{len(notes) - 1}{NOTE_CLOSE}"

    return REF_RE.sub(sub, text), notes


def markup_to_text(text: str) -> str:
    text = re.sub(r"<br\s*/?>", NL, text)
    text = re.sub(r"</?(?:i|b|p|span|div|sup|sub|small|big|u|s|poem|center|em|strong)\b[^>]*>", "", text)
    text = re.sub(r"<section\s+(begin|end)=\"[^\"]*\"\s*/>", "", text)
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"'''''|'''|''", "", text)
    return html.unescape(text)


def finish(text: str) -> str:
    """Collapse whitespace; blank lines (paragraphs) and NL (verse) -> single '\\n'."""
    text = text.replace("\r", "")
    text = re.sub(r"\n[ \t]*\n+", NL, text)          # paragraph breaks
    text = re.sub(r"[ \t\n ]+", " ", text)
    parts = [p.strip() for p in text.split(NL)]
    return "\n".join(p for p in parts if p)


def read_page(index: str, n: int) -> str:
    rel = "wikisource-en/pages/" + re.sub(r"[^A-Za-z0-9._-]+", "_", index) + f"/{n:04d}.wiki"
    return (CACHE / rel).read_text(encoding="utf-8")


PAGES_RE = re.compile(r"<pages\s+([^>]*?)/?>", re.S)
ATTR_RE = re.compile(r'(\w+)\s*=\s*("[^"]*"|\'[^\']*\'|[^\s/>]+)')


def pages_tags(wikitext: str) -> list[dict]:
    out = []
    for m in PAGES_RE.finditer(wikitext):
        out.append({k: v.strip("\"'") for k, v in ATTR_RE.findall(m.group(1))})
    return out


def page_numbers(tag: dict) -> list[int]:
    nums: list[int] = []
    if "include" in tag:
        for part in tag["include"].split(","):
            if "-" in part:
                a, b = part.split("-")
                nums += list(range(int(a), int(b) + 1))
            elif part.strip():
                nums.append(int(part))
    if "from" in tag and "to" in tag:
        nums += list(range(int(tag["from"]), int(tag["to"]) + 1))
    return sorted(set(nums))


def transclude(tag: dict) -> tuple[str, list[tuple[int, str | None]]]:
    """Raw wikitext of one <pages/> tag, plus [(page, quality)] of the pages used."""
    nums = page_numbers(tag)
    chunks, used = [], []
    for i, n in enumerate(nums):
        raw = read_page(tag["index"], n)
        used.append((n, page_quality(raw)))
        body = strip_noinclude(raw)
        first, last = i == 0, i == len(nums) - 1
        fs, ts = tag.get("fromsection"), tag.get("tosection")
        if first and fs:
            body = section_slice(body, fs, True, last and ts == fs)
        if last and ts and not (first and fs == ts):
            body = section_slice(body, ts, False, True)
        chunks.append(body)
    return join_pages(chunks), used


def convert(raw: str):
    """wikitext -> (text with VERSE and NOTE markers, notes[]) — notes' texts converted too."""
    raw, notes = extract_refs(raw)
    verse = lambda n: f"{VERSE_OPEN}{n}{VERSE_CLOSE}"   # noqa: E731
    text = markup_to_text(expand_templates(raw, verse))
    for nt in notes:
        nt["text"] = finish(markup_to_text(expand_templates(nt["text"], lambda n: "")))
    return text, notes
