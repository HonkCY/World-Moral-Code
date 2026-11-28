"""Minimal, explicit wikitext cleaner for the Arabic Wikisource pages used by the `islam` group.

Only the constructs that actually occur in the Riyāḍ al-Ṣāliḥīn / al-Arbaʿūn pages are handled;
anything else raises, so that no markup can silently leak into (or text silently vanish from)
a segment.  Every transformation is markup removal or the rendering of a template whose
rendered output is a fixed character (see TEMPLATE_TEXT).
"""

from __future__ import annotations

import collections
import html
import re

# Templates that render as a fixed character in the page text.  {{صل}} redirects to {{ص}},
# whose definition (cached: wikisource/content-07.json) is the single character U+FDFA
# ARABIC LIGATURE SALLALLAHOU ALAYHE WASALLAM wrapped in a font <span>.
TEMPLATE_TEXT = {"صل": "ﷺ", "ص": "ﷺ"}

# Templates that carry no text of the work: page header boxes, navigation boxes, quality
# markers and pure formatting wrappers (definitions cached in wikisource/templates-format.json).
HEADER_TEMPLATES = {"ترويسة", "ترويسة1", "مركزية", "رأسية"}
DROP_TEMPLATES = {"TextQuality", "نثر", "فتح التشكيل", "فتح التشكيل 2", "غلق التشكيل",
                  "SUBPAGENAME", "ويكيبيديا", "مطبوعة", "اسم_الصفحة"}
NAV_PREFIX = "رياض الصالحين"          # {{رياض الصالحين}}, {{رياض الصالحين/كتاب ...}}

stats: collections.Counter = collections.Counter()


def _template_spans(text: str) -> list[tuple[int, int]]:
    """(start, end) of every outermost {{...}} in text (nesting-aware)."""
    spans, depth, start, i = [], 0, None, 0
    while i < len(text):
        if text.startswith("{{", i):
            if depth == 0:
                start = i
            depth += 1
            i += 2
        elif text.startswith("}}", i) and depth:
            depth -= 1
            i += 2
            if depth == 0:
                spans.append((start, i))
        else:
            i += 1
    if depth:
        raise ValueError("unbalanced {{ }}")
    return spans


def template_name(tpl: str) -> str:
    inner = tpl[2:-2]
    return re.split(r"[|\n]", inner, maxsplit=1)[0].strip()


def header_params(text: str) -> dict[str, str]:
    """Parameters of the page header template (عنوان، باب، سابق، تالي/لاحق …)."""
    for s, e in _template_spans(text):
        tpl = text[s:e]
        if template_name(tpl) in HEADER_TEMPLATES:
            out = {}
            for m in re.finditer(r"\|\s*([^=|\n]+?)\s*=\s*(.*?)(?=\n\s*\||\n?\}\}$)", tpl, flags=re.S):
                out[m.group(1).strip()] = m.group(2).strip()
            return out
    return {}


def _abyat(tpl: str) -> str:
    """{{أبيات|hemistich\\\\hemistich\\nverse ...}}: keep the verse text, drop the layout."""
    body = tpl[2:-2].split("|", 1)[1]
    parts = [p.strip() for line in body.split("\n") for p in line.split("\\\\")]
    stats["abyat_templates"] += 1
    return " ".join(p for p in parts if p)


def expand_templates(text: str) -> str:
    out, last = [], 0
    for s, e in _template_spans(text):
        out.append(text[last:s])
        tpl = text[s:e]
        name = template_name(tpl)
        if name in TEMPLATE_TEXT and tpl[2:-2].strip() == name:
            out.append(TEMPLATE_TEXT[name])
            stats["salla_template"] += 1
        elif name in HEADER_TEMPLATES or name in DROP_TEMPLATES or name.startswith(NAV_PREFIX):
            stats["dropped_template:" + name.split("/")[0]] += 1
        elif name == "أبيات":
            out.append(_abyat(tpl))
        else:
            raise ValueError(f"unhandled template {name!r}: {tpl[:120]!r}")
        last = e
    out.append(text[last:])
    return "".join(out)


_LINK = re.compile(r"\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]")


def strip_markup(text: str) -> str:
    """Wikitext -> plain text (templates must already be expanded)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"__[^_\s]+__", "", text)                      # magic words (__لافهرس__)

    def link(m: re.Match) -> str:
        target, label = m.group(1).strip(), m.group(2)
        if target.startswith(("تصنيف:", "Category:")):
            stats["category_links"] += 1
            return ""
        stats["wikilinks"] += 1
        return label if label is not None else target
    text = _LINK.sub(link, text)
    if "[[" in text or "]]" in text:
        raise ValueError(f"unhandled link markup near {text[text.find('[['):][:80]!r}")
    text = re.sub(r"'''''|'''|''", "", text)                     # bold / italics
    text = re.sub(r"</?(?:div|span|center|big|small|b|i|font|poem|p)\b[^>]*>", " ", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    if re.search(r"</?[a-zA-Z][^>]*>", text):
        raise ValueError(f"unhandled HTML tag: {re.search(r'</?[a-zA-Z][^>]*>', text).group(0)!r}")
    text = html.unescape(text)
    return text


def norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()
