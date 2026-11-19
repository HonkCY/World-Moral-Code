"""Wikitext parsing for the confucian-four-books acquisition (zh.wikisource 四書章句集註, en.wikisource Legge).

Pure functions over the cached raw wikitext; no network access. Every transformation here is one of
the cleaning steps allowed by the acquisition guide (markup removal, apparatus-marker removal,
whitespace normalisation); nothing is added to the text.
"""
from __future__ import annotations

import re

CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩"
INLINE_KEEP = {"propernoun", "專名號", "pn", "lang", "sc", "smaller", "larger", "small", "big"}
DROP_SILENT = {"gap", "nop", "clear", "ppb", "translation license", "pd-old", "wikipedia", "textquality",
               "检索", "defaultsort", "header", "auxtoc", "migrate to", "ext scan link", "ia small link",
               "*!/i", "*!/s", "*!/e", "small scan link", "no scan"}


class ParseError(Exception):
    pass


# ----------------------------------------------------------------------------- low level
def match_braces(text: str, i: int, open_: str = "{{", close: str = "}}") -> int:
    """Index just after the template/link that starts at text[i] (nesting-aware)."""
    depth, j, n = 0, i, len(text)
    while j < n:
        if text.startswith(open_, j):
            depth += 1
            j += len(open_)
        elif text.startswith(close, j):
            depth -= 1
            j += len(close)
            if depth == 0:
                return j
        else:
            j += 1
    raise ParseError(f"unbalanced {open_} at {i}: {text[i:i + 60]!r}")


def split_top(inner: str, sep: str = "|") -> list[str]:
    """Split template parameters at top-level `sep` (ignores separators inside {{ }} and [[ ]])."""
    parts, cur, depth, i = [], [], 0, 0
    while i < len(inner):
        two = inner[i:i + 2]
        if two in ("{{", "[["):
            depth += 1
            cur.append(two)
            i += 2
            continue
        if two in ("}}", "]]"):
            depth -= 1
            cur.append(two)
            i += 2
            continue
        ch = inner[i]
        if ch == sep and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    parts.append("".join(cur))
    return parts


def top_paragraphs(body: str) -> list[str]:
    """Split at newlines that are not inside a template; drop blank paragraphs."""
    out, cur, depth, i = [], [], 0, 0
    while i < len(body):
        if body.startswith("{{", i):
            depth += 1
            cur.append("{{")
            i += 2
            continue
        if body.startswith("}}", i):
            depth -= 1
            cur.append("}}")
            i += 2
            continue
        ch = body[i]
        if ch == "\n" and depth == 0:
            out.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    out.append("".join(cur))
    return [p for p in out if p.strip(" 　\t")]


def annotate_tokens(par: str) -> list[tuple[str, str]]:
    """[('m', main-text wikitext) | ('a', annotate content wikitext)] in reading order."""
    res, buf, i = [], [], 0
    while i < len(par):
        if par.startswith("{{annotate|", i):
            if buf:
                res.append(("m", "".join(buf)))
                buf = []
            j = match_braces(par, i)
            res.append(("a", par[i + len("{{annotate|"):j - 2]))
            i = j
        else:
            buf.append(par[i])
            i += 1
    if buf:
        res.append(("m", "".join(buf)))
    return res


# ----------------------------------------------------------------------------- rendering
_REF = re.compile(r"<ref[^>/]*>(.*?)</ref>", re.S)
_REF_EMPTY = re.compile(r"<ref[^>]*/>")
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_TAG = re.compile(r"</?[a-zA-Z][^>]*>")
_CONV = re.compile(r"-\{(?:[^{}|]*\|)?([^{}]*)\}-")
_BRACKET_MARK = re.compile(r"〔[一二三四五六七八九十]+〕")
_BRACKET_NOTE = re.compile(r"〔[一二三四五六七八九十]+〕「")


def render(raw: str, stats: dict | None = None) -> tuple[str, list[str]]:
    """Wikitext fragment -> (plain text, [collation notes removed from it]).

    * <ref>…</ref> are modern collation notes of the transcription: removed and returned.
    * {{ProperNoun|X}}, {{lang|zh|X}}, {{sc|X}} … -> X; {{gap}} and page furniture -> ''.
    * [[target|label]] -> label, [[target]] -> target; -{X}- / -{A|X}- -> X.
    * circled footnote markers ①… are removed (the notes they point to are returned separately
      by the callers that find them); '' / ''' emphasis and HTML tags are removed.
    """
    refs = [r.strip() for r in _REF.findall(raw)]
    text = _REF.sub("", raw)
    text = _REF_EMPTY.sub("", text)
    text = _COMMENT.sub("", text)
    text = _render_templates(text, stats)
    text = _render_links(text)
    for _ in range(3):
        text = _CONV.sub(lambda m: m.group(1), text)
    text = _TAG.sub(" ", text)
    text = text.replace("'''", "").replace("''", "")
    for c in CIRCLED:
        text = text.replace(c, "")
    return text, refs


def _render_templates(text: str, stats: dict | None) -> str:
    out, i = [], 0
    while i < len(text):
        if text.startswith("{{", i):
            j = match_braces(text, i)
            parts = split_top(text[i + 2:j - 2])
            name = parts[0].strip()
            key = name.lower()
            if stats is not None:
                stats.setdefault("templates", {}).setdefault(name, 0)
                stats["templates"][name] += 1
            if key in INLINE_KEEP and len(parts) > 1:
                out.append(_render_templates(parts[-1], stats))
            elif key in ("lang block", "lang-block"):
                out.append(_render_templates(parts[-1], stats))
            elif key in DROP_SILENT or key.startswith("defaultsort"):
                pass
            elif key == "annotate":
                raise ParseError("annotate must be handled by the caller: " + text[i:i + 40])
            else:
                raise ParseError(f"unknown template {name!r}: {text[i:i + 80]!r}")
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _render_links(text: str) -> str:
    out, i = [], 0
    while i < len(text):
        if text.startswith("[[", i):
            j = match_braces(text, i, "[[", "]]")
            inner = text[i + 2:j - 2]
            parts = split_top(inner)
            target = parts[0].strip()
            if target.lower().startswith(("category:", "分類:", "分类:")):
                pass
            elif len(parts) > 1:
                out.append(_render_links(parts[-1]))
            else:
                out.append(target)
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def tidy_cjk(text: str) -> str:
    """Whitespace normalisation for Classical Chinese: strip paragraph indentation and line breaks;
    keep single interior spaces (they occur after the ◯ separator in the source)."""
    text = text.replace("\n", "")
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip(" 　\t:")


def tidy_en(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def split_inline_collation(text: str) -> tuple[str, list[str]]:
    """Modern collation apparatus written with bracketed numbers, e.g. 〔一〕「修」原作「仁」，據清仿宋大字本改。

    A bracketed number followed by a quoted graph (「…」) starts a collation note, which runs to the end
    of the note block and is returned separately; any other bracketed number is a reference marker
    inside the text and is removed."""
    notes = []
    m = _BRACKET_NOTE.search(text)
    if m:
        notes.append(text[m.start():].strip())
        text = text[:m.start()]
    return _BRACKET_MARK.sub("", text), notes


# ----------------------------------------------------------------------------- 集注 pages
def sections(text: str) -> list[tuple[str, str]]:
    """[(heading, body)] for == heading == sections (text before the first heading is dropped)."""
    parts = re.split(r"^==([^=].*?)==[ \t]*$", text, flags=re.M)
    return [(parts[k].strip(), parts[k + 1]) for k in range(1, len(parts), 2)]


def render_paragraph(par: str, stats: dict | None = None) -> dict:
    """One 集注 paragraph -> {'main': str, 'blocks': [str], 'notes': [str], 'pieces': [(kind, text)]}.

    Main text pieces are concatenated (no separator); every {{annotate}} becomes one commentary
    block. Collation notes (<ref>, 〔一〕…) are taken out of the blocks and returned in 'notes'."""
    pieces, notes = [], []
    for kind, raw in annotate_tokens(par):
        txt, refs = render(raw, stats)
        notes += refs
        txt = tidy_cjk(txt)
        txt, inline = split_inline_collation(txt)
        notes += inline
        txt = txt.strip()
        if txt:
            pieces.append((kind, txt))
    main = "".join(t for k, t in pieces if k == "m")
    blocks = [t for k, t in pieces if k == "a"]
    return {"main": main, "blocks": blocks, "notes": notes, "pieces": pieces}


def parse_jizhu_book(text: str, merge_starts: tuple[str, ...] = (), stats: dict | None = None) -> list[dict]:
    """論語集注 / 孟子集注 page -> [{'title', 'intro', 'intro_notes', 'chapters': [...]}].

    A chapter is one top-level paragraph with main text. Annotate-only paragraphs are the 篇題注
    (before the first chapter) or modern collation notes (content starting with a circled number;
    attached to the preceding chapter, or to the intro). Paragraphs whose main text starts with
    one of `merge_starts` continue the previous chapter (transcription line breaks)."""
    out = []
    for title, body in sections(text):
        if title == "全覽":
            continue
        pian = {"title": title, "intro": [], "intro_notes": [], "chapters": []}
        for par in top_paragraphs(body):
            raw_annots = [a for k, a in annotate_tokens(par.strip(" 　")) if k == "a"]
            r = render_paragraph(par.strip(" 　"), stats)
            if not r["main"]:
                if len(raw_annots) == 1 and raw_annots[0].strip()[:1] in CIRCLED:
                    note = raw_annots[0].strip()[0] + tidy_cjk(render(raw_annots[0], stats)[0])
                    target = pian["chapters"][-1]["notes"] if pian["chapters"] else pian["intro_notes"]
                    target.append(note)
                    continue
                if pian["chapters"]:
                    raise ParseError(f"{title}: annotate-only paragraph after chapters: {par[:80]!r}")
                pian["intro"] += r["blocks"]
                pian["intro_notes"] += r["notes"]
                continue
            if pian["chapters"] and r["main"].startswith(merge_starts):
                prev = pian["chapters"][-1]
                prev["main"] += r["main"]
                prev["blocks"] += r["blocks"]
                prev["notes"] += r["notes"]
                prev["pieces"] += r["pieces"]
                prev["merged"] = prev.get("merged", 0) + 1
                continue
            pian["chapters"].append(r)
        out.append(pian)
    return out


# ----------------------------------------------------------------------------- Legge pages
_LANG_ZH = re.compile(r"\{\{lang(?: block)?\|zh\|")


def legge_streams(text: str, stats: dict | None = None) -> tuple[list[str], str]:
    """Split a Legge page body into ([Chinese template contents], English remainder wikitext)."""
    body = text
    if body.lstrip().startswith("{{header"):
        k = body.index("{{header")
        body = body[match_braces(body, k):]
    zh, en, i = [], [], 0
    while i < len(body):
        m = _LANG_ZH.search(body, i)
        if not m:
            en.append(body[i:])
            break
        en.append(body[i:m.start()])
        j = match_braces(body, m.start())
        inner = body[m.start() + 2:j - 2]
        zh.append(split_top(inner)[-1])
        en.append("\n\n")
        i = j
    return zh, "".join(en)


_ZH_CH = re.compile(r"【(第?[一二三四五六七八九十廿卅卌百]+章)】")
_ZH_JIE = re.compile(r"【[一二三四五六七八九十廿]+節】")
_EN_CH = re.compile(r"\{\{sc\|Chapter\}\}\s*([IVXLC]+)\.?\s*")


def cn_label_number(label: str) -> int:
    s = label.lstrip("第").rstrip("章")
    digits = dict(zip("一二三四五六七八九", range(1, 10)))
    tens = {"十": 10, "廿": 20, "卅": 30, "卌": 40}
    total, i = 0, 0
    if len(s) == 2 and s[0] in digits and s[1] in digits:      # 【四一章】 = 41
        return digits[s[0]] * 10 + digits[s[1]]
    if s[0] in tens:
        total = tens[s[0]]
        i = 1
    elif len(s) > 1 and s[1] == "十":
        total = digits[s[0]] * 10
        i = 2
    for ch in s[i:]:
        total += digits[ch]
    return total


def roman_to_int(r: str) -> int:
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    total = 0
    for a, b in zip(r, r[1:] + " "):
        v = vals[a]
        total += -v if b != " " and vals.get(b, 0) > v else v
    return total


def parse_legge_analects(text: str, stats: dict | None = None) -> tuple[list[dict], list[dict]]:
    """Legge Analects page -> (Chinese chapters [{'n', 'label', 'zh'}], English chapters [{'n', 'roman', 'en'}])."""
    zh_parts, en_raw = legge_streams(text, stats)
    zh_all = "".join(zh_parts)
    zh_chapters = []
    marks = list(_ZH_CH.finditer(zh_all))
    for k, m in enumerate(marks):
        end = marks[k + 1].start() if k + 1 < len(marks) else len(zh_all)
        seg = _ZH_JIE.sub("", zh_all[m.end():end])
        zh_chapters.append({"n": cn_label_number(m.group(1)), "label": m.group(1),
                            "zh": re.sub(r"\s+", "", seg)})
    # English: cut page furniture after the last chapter
    stop = re.search(r"^\{\{(translation license|DEFAULTSORT)|^\[\[Category:", en_raw, flags=re.M)
    if stop:
        en_raw = en_raw[:stop.start()]
    en_chapters = []
    marks = list(_EN_CH.finditer(en_raw))
    for k, m in enumerate(marks):
        end = marks[k + 1].start() if k + 1 < len(marks) else len(en_raw)
        body, _ = render(en_raw[m.end():end], stats)
        en_chapters.append({"n": roman_to_int(m.group(1)), "roman": m.group(1), "en": tidy_en(body)})
    return zh_chapters, en_chapters


def parse_legge_bilingual(text: str, stats: dict | None = None) -> list[dict]:
    """Bilingual Legge page (Mencius, Great Learning, Doctrine of the Mean) ->
    [{'zh': Chinese paragraph, 'en': [English paragraphs that follow it]}] (title pair included)."""
    body = text
    if body.lstrip().startswith("{{header"):
        k = body.index("{{header")
        body = body[match_braces(body, k):]
    stop = re.search(r"^\{\{(translation license|DEFAULTSORT)|^\[\[Category:", body, flags=re.M)
    if stop:
        body = body[:stop.start()]
    out = []
    for par in re.split(r"\n[ \t]*\n", body):
        p = par.strip()
        if not p:
            continue
        if _LANG_ZH.match(p):
            j = match_braces(p, 0)
            inner = split_top(p[2:j - 2])[-1]
            zh, _ = render(inner, stats)
            rest = p[j:].strip()
            out.append({"zh": re.sub(r"\s+", "", zh), "en": []})
            if rest:
                out[-1]["en"].append(tidy_en(render(rest, stats)[0]))
            continue
        if not out:
            raise ParseError(f"English paragraph before any Chinese paragraph: {p[:60]!r}")
        out[-1]["en"].append(tidy_en(render(p, stats)[0]))
    return out


# ----------------------------------------------------------------------------- 章句 pages (大學, 中庸)
_YOU = re.compile(r"^右(經一章|傳之(首|[一二三四五六七八九十]+)章|第([一二三四五六七八九十]+)章)")
_CN_DIGITS = dict(zip("一二三四五六七八九", range(1, 10)))


def cn_number(s: str) -> int:
    """一 … 九十九 -> int."""
    if s == "首":
        return 1
    if "十" in s:
        a, _, b = s.partition("十")
        return (_CN_DIGITS[a] if a else 1) * 10 + (_CN_DIGITS[b] if b else 0)
    return _CN_DIGITS[s]


def parse_zhangju(text: str, stats: dict | None = None) -> dict:
    """大學章句 / 中庸章句 page -> {'title_blocks', 'preamble_blocks', 'chapters': [...]}.

    Chapter text paragraphs are collected until Zhu Xi's chapter-end note (右經一章 / 右傳之N章 /
    右第N章) closes the chapter; that note and any further note lines (written with a '::' indent)
    are Zhu Xi's and become `after_blocks` of the chapter. A marker that stands alone as a piece
    (exactly 右第N章。, followed by a note or by nothing) is used only to number the chapter."""
    body = text
    if body.lstrip().startswith("{{header"):
        k = body.index("{{header")
        body = body[match_braces(body, k):]
    out = {"title_blocks": [], "preamble_blocks": [], "chapters": []}
    current = None
    for par in top_paragraphs(body):
        p = par.strip()
        if p.startswith(("{{PD-old", "{{wikipedia", "[[category", "[[Category")):
            continue
        if p.startswith("{{left-right"):
            j = match_braces(p, 0)
            for kind, raw in annotate_tokens(p[2:j - 2]):
                if kind == "a":
                    out["title_blocks"].append(tidy_cjk(render(raw, stats)[0]))
            continue
        note_line = p.startswith("::")
        p = p.lstrip(":").strip(" 　")
        p = re.sub(r"^\{\{gap(\|[^{}]*)?\}\}", "", p).strip(" 　")
        r = render_paragraph(p, stats)
        main = r["main"]
        if main.startswith("子程子曰"):
            out["preamble_blocks"] += [t for _, t in r["pieces"]]
            out.setdefault("preamble_notes", []).extend(r["notes"])
            continue
        if main == "中庸章句":
            out["title_blocks"] += r["blocks"]
            continue
        m = _YOU.match(main)
        if note_line or m:
            if m:
                if current is None or current.get("label"):
                    raise ParseError(f"chapter-end note without open chapter: {main[:30]}")
                if m.group(1) == "經一章":
                    current["label"] = "jing"
                elif m.group(2):
                    current["label"] = f"zhuan{cn_number(m.group(2)):02d}"
                else:
                    current["label"] = f"{cn_number(m.group(3)):02d}"
                current["marker"] = m.group(0)
            elif current is None or not current.get("label"):
                raise ParseError(f"note line outside a closed chapter: {main[:30]}")
            blocks = [t for _, t in r["pieces"]]
            if m and blocks and blocks[0] == m.group(0) + "。":
                blocks = blocks[1:]          # bare 右第N章。 marker
            current["after_blocks"] += blocks
            current["notes"] += r["notes"]
            continue
        if current is None or current.get("label"):
            current = {"label": None, "main": "", "blocks": [], "notes": [], "pieces": [], "after_blocks": [],
                       "paragraphs": 0}
            out["chapters"].append(current)
        current["main"] += main
        current["blocks"] += r["blocks"]
        current["notes"] += r["notes"]
        current["pieces"] += r["pieces"]
        current["paragraphs"] += 1
    if current is not None and not current.get("label"):
        raise ParseError("last chapter has no chapter-end note")
    return out
