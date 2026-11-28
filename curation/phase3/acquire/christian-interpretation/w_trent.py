"""Catechism of the Council of Trent (Roman Catechism, 1566), English translation by J. A. McHugh and
C. J. Callan (New York: J. F. Wagner, 1923): Part III (the Decalogue) complete, and the chapters on
Penance and Matrimony of Part II.

Text: the archive.org OCR of a 1923 copy (base witness), corrected only where two other scans of the
same translation (1937 and 1962 printings from the same plates) agree on a different reading that is
OCR-like (similar letters, short insertions), and where a non-word can be replaced by an aligned real
word (reference word lists).  Footnotes (Scripture references and the translators' notes) are
removed; the translators' headings are kept as structure (`context`), not as text."""

from __future__ import annotations

import re
from difflib import SequenceMatcher

import ocrvote
import refwords
from common import ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, read_bytes, sha256_file, ws

WITNESSES = [
    ("ia/catechismofcounc0000jose_djvu.txt", "catechismofcounc0000jose", "1923 (Copyright, 1923, by Joseph F. Wagner)"),
    ("ia/catechismofcounc0000pope_djvu.txt", "catechismofcounc0000pope", "Second revised edition, sixth printing, September 1937"),
    ("ia/catechismofcounc0000cath_djvu.txt", "catechismofcounc0000cath", "Sixteenth printing, January 1962"),
]
SOURCE_ID = "ia-trent-mchugh-callan-1923"
LIMIT = 4000

# chapters: (key, start heading regex, regex that must follow it within a few lines, end regex)
CHAPTERS = [
    ("2.penance", r"THE SACRAMENT OF PENANCE", r"IMPORTANCE OF INSTRUCTION", r"THE SACRAMENT OF EXTREME UNCTION"),
    ("2.matrimony", r"THE SACRAMENT OF MATRIMONY", r"IMPORTANCE OF INSTRUCTION", r"PART III"),
    ("3", r"PART III", r"THE DECALOGUE", r"PART IV"),
]
COMMANDMENTS = [("01", "FIRST"), ("02", "SECOND"), ("03", "THIRD"), ("04", "FOURTH"), ("05", "FIFTH"), ("06", "SIXTH"),
                ("07", "SEVENTH"), ("08", "EIGHTH"), ("09-10", "NINTH AND TENTH")]

# --------------------------------------------------------------- page furniture and footnotes
PAGENO = re.compile(r"^\s*[\dIlSoOgi]{2,3}\s*\.?$")
RUNHEAD = re.compile(r"^\s*(?:\d{2,3}\s+[A-Z][A-Z ,'’.:;\-]{3,}|[A-Z][A-Z ,'’.:;\-]{3,}\s+[\dIlSoOgi:‘’.]{2,4})\s*$")
# the book's running heads: left page "THE COMMANDMENTS"/"THE SACRAMENTS", right page the chapter title;
# page numbers are often garbled ("MATRIMONY yg", "354 | THE SACRAMENTS")
KNOWN_HEADS = (r"THE\s+COMMANDMENTS|THE\s+SACRAMENTS|PENANCE|MATRIMONY|IN\s+GENERAL|THE\s+DECALOGUE|"
               r"(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH|NINTH\s+AND\s+TENTH)\s+COMMANDMENTS?")
RUNHEAD2 = re.compile(r"^\W{0,3}(?P<pre>(?:\S{1,4}\W{1,4}){1,2})?(?:" + KNOWN_HEADS + r")(?P<suf>\W{1,4}\S{1,4})?\W{0,3}$")
CHAPTER_HEAD = re.compile(r"^\s*(?:THE\s+(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH(?:\s+AND\s+TENTH)?)"
                          r"\s+COMMANDMENTS?|THE\s+SACRAMENT\s+OF\s+[A-Z]+(?:\s+[A-Z]+)?|PART\s+III|THE\s+DECALOGUE)\s*$")
FOOTSTART = re.compile(r"^\s*(?:[*°®?™‘’“”'\"•·\-—]+\s*\d{0,2}\s*\S|\d{1,2}\s*[A-Z*‘“(]|[ab]\s?[A-Z(]|\?\s*\S)")
REFPAT = re.compile(r"[A-Z][a-z]{1,9}\.?,?\s+[ivxlcdmIVXL]{1,7}[.,:;]|\bSumma\b|\bTheol\b|\bSess\.|\bcap\.|\bConc\.|"
                    r"\bCode of Canon\b|\bcanons?\b|\bibid\b|\bIbid\b|\bSuppl\.|\bQ\.\s*\d|\bart\.|\blib\.|\bHom\.|\bEp\.|"
                    r"\bDe [A-Z]|\bSt\. [A-Z][a-z]+, [A-Z]")


def _is_furniture(line: str) -> bool:
    if PAGENO.match(line) or RUNHEAD.match(line):
        return True
    m = RUNHEAD2.match(line)
    # a known head carries a (possibly garbled) page number before or after it; a chapter heading
    # ("THE FIRST COMMANDMENT") does not
    if not m or CHAPTER_HEAD.match(line):
        return False
    pre = (m.group("pre") or "").strip()
    if pre.upper() == "THE":
        pre = ""
    return bool(pre or m.group("suf"))


def _foot_start(lines: list[str]) -> bool:
    """First block of a page's footnote area: starts with a footnote mark (a symbol), a lettered
    translators' note ('a On ...', 'bOn ...'), or a footnote number/quote-like mark followed by a
    reference."""
    first = lines[0]
    if re.match(r"^\s*[^\w\s“‘\"(\[]", first):
        return True
    if re.match(r"^\s*[“‘\"]\s*\S", first) and REFPAT.search(" ".join(lines)) and re.search(r"\d", first):
        return True
    if re.match(r"^\s*[ab]\s?[A-Z(]", first):
        return True
    return bool(re.match(r"^\s*\d{1,2}\s*\S", first)) and bool(REFPAT.search(" ".join(lines)))


CUT_LOG: list[str] = []
_VOC: set[str] = set()


def _vocab_ratio(lines: list[str]) -> float:
    if not _VOC:
        _VOC.update(refwords.vocab())
    words = [w.lower() for w in re.findall(r"[A-Za-z]{2,}", " ".join(lines))]
    good = sum(1 for w in words if w in _VOC and not re.fullmatch(r"[ivxlcdm]+", w))
    return good / len(words) if words else 0.0


def _junk(lines: list[str]) -> bool:
    """Scanner noise: almost no letters, or mostly non-words."""
    blob = " ".join(lines)
    if len(re.sub(r"[^A-Za-z]", "", blob)) < 4:
        return True
    return _vocab_ratio(lines) < 0.6


def _foot_like(lines: list[str]) -> bool:
    blob = " ".join(lines)
    return (_foot_start(lines) or bool(REFPAT.search(blob))
            or (len(lines) <= 2 and all(len(x) <= 70 for x in lines) and bool(re.search(r"\d", blob))
                and _vocab_ratio(lines) < 0.6))


TRANSLATOR_CITE = re.compile(r"Summa\s+_?\s*Theol|Theol\.\s*Mor|Code\s+of\s+Canon\s+Law|\bcanons?\s+\d|St\.\s+Al-?\s*$|"
                             r"\bSuppl\.\s+[ivxlc]|\blib\.\s*[ivxlcIVXL0-9]+.{0,25}\b(?:c|cap)\.\s*\d|\bSess\.\s*[ivxlcIVXL]+|"
                             r"\bcaps?[.:]\s*\d|\bpp?\.\s*\d")
LINE_REF = re.compile(r"^\s*\W{0,3}(?:[1-3]\s*)?[A-Z][a-z]{1,8}\.?,?\s+[ivxlcdm]{1,7}[.,:]?\s*\d")


def _foot_line(line: str) -> bool:
    """A footnote line that OCR glued into the body text."""
    if not line.strip():
        return False
    if TRANSLATOR_CITE.search(line):
        return True                      # the translators' references never occur in the body text
    if not re.search(r"[A-Za-z]{3,}", line) and re.search(r"\d", line):
        return True                      # a line of numbers only ("1081-1093.")
    if LINE_REF.match(line):
        return True                      # a line that begins with a Scripture reference ("Mark vi. 28.")
    if re.match(r"^\s*[\"'*°®]\s*[A-Z][a-z]{0,6}\.", line):
        return True                      # a footnote starting with a mark read as a straight quote ('"Ad. Pop. ...')
    if len(line.split()) <= 7 and re.search(r"\d", line) and _vocab_ratio([line]) < 0.4:
        return True                      # a short reference/junk line ("ty Onn: 1.10;", "ANTS ce, .caps:2-A.")
    if re.match(r"^\s*[^\w\s“‘\"(\[]", line) and REFPAT.search(line):
        return True
    if REFPAT.search(line) and _vocab_ratio([line]) < 0.5:
        return True
    return bool(re.match(r"^\s*\W{0,2}[a-c@_]?\d{0,2}\s?[A-Z]?On the [a-z]", line) and " see " in line)


def _pages(region: str) -> list[list[str]]:
    pages, cur = [], []
    for ln in region.split("\n"):
        if _is_furniture(ln):
            pages.append(cur)
            cur = []
        else:
            cur.append(ln)
    pages.append(cur)
    return pages


def _strip_page_footnotes(lines: list[str]) -> tuple[list[str], int]:
    """Cut the page at the first block that starts a footnote and is followed only by footnote-like
    blocks; a footnote line glued to the end of the last body block is cut too."""
    blocks = [[x for x in b.split("\n") if x.strip()] for b in re.split(r"\n\s*\n", "\n".join(lines))]
    blocks = [b for b in blocks if b]
    kept, i = [], 0
    while i < len(blocks):
        b = blocks[i]
        if kept and _foot_start(b):
            j = i + 1                       # the footnote area: following footnote-like or junk blocks
            while j < len(blocks) and (_foot_like(blocks[j]) or _junk(blocks[j])):
                j += 1
            CUT_LOG.append("\n".join("\n".join(x) for x in blocks[i:j]))
            i = j
            continue
        if len(b) <= 3 and REFPAT.search(" ".join(b)) and _vocab_ratio(b) < 0.75:
            CUT_LOG.append("\n".join(b))   # a stray footnote continuation
            i += 1
            continue
        if _junk(b):
            CUT_LOG.append("\n".join(b))   # scanner noise
            i += 1
            continue
        kept.append(b)
        i += 1
    blocks = []
    for b in kept:
        bl = []
        for ln in b:
            if _foot_line(ln):
                CUT_LOG.append(ln)
            else:
                bl.append(ln)
        if bl:
            blocks.append(bl)
    if blocks:
        last = blocks[-1]
        for j in range(1, len(last)):
            if FOOTSTART.match(last[j]) and REFPAT.search(" ".join(last[j:])) and re.match(r"^\s*[^\w\s“‘\"(]", last[j]):
                blocks[-1] = last[:j]
                break
    return ["\n".join(b) + "\n" for b in blocks], 0


def _items(region: str):
    """[(kind, text)] with kind 'H' (heading) or 'P' (paragraph), page furniture/footnotes removed."""
    blocks: list[tuple[list[str], bool]] = []          # (lines, starts_after_page_break)
    for pi, page in enumerate(_pages(region)):
        page_blocks, _ = _strip_page_footnotes(page)
        first = True
        for b in page_blocks:
            ls = [x for x in b.split("\n") if x.strip()]
            if ls:
                blocks.append((ls, first and pi > 0))
                first = False
    items: list[list] = []
    for ls, after_break in blocks:
        if CHAPTER_HEAD.match(ls[0]) and len(ls) > 1 and not _is_heading(ls):
            items.append(["H", ws(ls[0])])      # chapter heading printed above the commandment text
            ls = ls[1:]
        txt = "\n".join(ls)
        if _is_heading(ls):
            for h in _join_heading_lines(ls):
                items.append(["H", h])
            continue
        if items and items[-1][0] == "P" and (after_break or True) and _continues(items[-1][1], txt):
            items[-1][1] = items[-1][1] + "\n" + txt
        else:
            items.append(["P", txt])
    out = []
    for kind, txt in items:
        if kind == "P":
            txt = ws(ocrvote.dehyphenate(txt))
        out.append((kind, txt))
    return out


def _caps(s: str) -> bool:
    letters = [c for c in s if c.isalpha()]
    return bool(letters) and sum(c.isupper() for c in letters) / len(letters) > 0.85


def _join_heading_lines(ls: list[str]) -> list[str]:
    """Join a heading wrapped over two lines ('... NOT FOR-' + 'BIDDEN BY ...'); chapter headings stand alone."""
    out: list[str] = []
    for ln in (ws(x) for x in ls):
        if out and not CHAPTER_HEAD.match(out[-1]) and not CHAPTER_HEAD.match(ln) and (
                out[-1].endswith("-") or (len(out[-1]) >= 40 and _caps(out[-1]) == _caps(ln))):
            out[-1] = out[-1][:-1] + ln if out[-1].endswith("-") else out[-1] + " " + ln
        else:
            out.append(ln)
    return out


def _continues(prev: str, nxt: str) -> bool:
    """A paragraph broken by a page break: the previous text lacks final punctuation or the next
    block starts in lower case."""
    return bool(re.match(r"^\s*[a-z(]", nxt)) or not re.search(r"[.!?:;”\"’)\]][^\w]{0,4}$", prev.rstrip())


def _is_heading(lines: list[str]) -> bool:
    if len(lines) > 3:
        return False
    for ln in lines:
        s = ln.strip()
        if len(s) > 110 or re.search(r"[.;:,]$", s) and not s.endswith("”"):
            return False
        letters = [c for c in s if c.isalpha()]
        if not letters:
            return False
        upper = sum(c.isupper() for c in letters) / len(letters)
        words = [w for w in re.findall(r"[A-Za-z][A-Za-z’']*", s)]
        small = {"a", "an", "the", "of", "and", "or", "in", "on", "to", "for", "by", "with", "from", "as", "at", "is",
                 "be", "his", "her", "its", "their", "thy", "thee", "not", "but", "nor", "into", "upon", "which",
                 "who", "that", "this", "these", "are", "it", "me", "my", "before", "after", "against", "among",
                 "concerning", "under", "without", "between", "about", "through", "during", "within", "over",
                 "than", "so", "such", "how", "what", "why", "when", "where", "if", "all", "any", "our", "your",
                 "we", "you", "he", "she", "they", "them", "him", "one", "no", "do", "does", "has", "have", "had",
                 "was", "were", "will", "shall", "can", "may", "must", "also", "only", "even", "own", "other"}
        title = sum(1 for w in words if w[0].isupper() or w.lower() in small) / max(1, len(words))
        if not (upper > 0.85 or (title > 0.9 and sum(1 for w in words if w[0].isupper()) >= 1)):
            return False
    return True


def _region(text: str, start: str, follow: str, end: str) -> str:
    for m in re.finditer(r"(?m)^\s*" + start + r"\s*$", text):
        nxt = text[m.end(): m.end() + 300]
        if re.search(follow, nxt):
            e = re.search(r"(?m)^\s*" + end + r"\s*$", text[m.end():])
            if e:
                return text[m.start(): m.end() + e.start()]
    raise SystemExit(f"Trent: chapter {start!r} not found")


# --------------------------------------------------------------- footnote marks inside the text
MARK_CHARS = "*°®™†‡§¶^"


MARKSET = set("*°®™†‡§¶^#%&@©>+<«»\"'“‘0123456789?!")
STRONG = MARKSET - set("?!")


def _strip_tail(t: str) -> str:
    """Remove a footnote mark glued to the end of a word ('sins;*\"', 'Denis.?°#', 'soul.8', 'clay?*®').
    Real quotes in this OCR are curly (” ’); a trailing straight quote, symbol or digit run after a
    word or punctuation is a mark.  A genuine ? or ! before the mark is kept."""
    if not re.search(r"[A-Za-z]", t):
        return t
    j = len(t)
    while j > 0 and t[j - 1] in MARKSET:
        j -= 1
    tail = t[j:]
    if not tail or j == 0:
        return t
    if not any(c in STRONG for c in tail):
        return t                                  # only ? or ! : genuine punctuation
    keep = ""
    for c in tail:
        if c in STRONG:
            break
        keep += c
    out = t[:j] + keep
    out = re.sub(r"(?<=[.,;:])[?!]+$", "", out)   # '?' read for a superscript right after punctuation
    return out


def _strip_marks(p: str) -> str:
    toks = p.split()
    out = []
    open_d = 0                                   # open “ quotes
    for t in toks:
        if not re.search(r"[A-Za-z0-9]", t) and any(c in STRONG for c in t):
            continue                                 # a stand-alone footnote mark ('*', '®°', '"^')
        if re.fullmatch(r"\d{1,3}", t) and out and re.search(r"[.,;:!?”’\"]$", out[-1]):
            continue                                 # a footnote number after punctuation
        if re.fullmatch(r"[abc]", t) and out and re.search(r"[.;:!?”’]$", out[-1]):
            continue                                 # a lettered note mark (translators' notes a, b, c)
        if re.fullmatch(r"[*°®™#^]+\d{1,3}|\d{1,3}[*°®™#^]+", t):
            continue                                 # mark + footnote number ('*2', '1*', '#8')
        t = _strip_tail(t)
        # a mark run between the word's punctuation and stray OCR punctuation ('glory.2,', 'all.®*:')
        t = re.sub(r"(?<=[.,;:!?”’])[\d*°®™†‡§¶^#%&@©>+<«»\"']+[.,;:_]?[a-z]?$", "", t)
        t = re.sub(r"(?<=[A-Za-z])\"(?=[.,;:]?$)", "", t)   # a straight quote is a mark in this OCR
        t = re.sub(r"(?<=[A-Za-z][.,;:])\?$", "", t)          # '?' after a comma/period is a superscript
        t = re.sub(r"[»«%]+$", "", t)
        if t.count("“"):
            open_d += t.count("“")
        if t.endswith("”") and t.count("“") == 0:
            if open_d > 0:
                open_d -= 1
            else:
                t = t[:-1]                           # a closing quote with nothing open: a footnote mark
                t = _strip_tail(t)                   # the mark may have stood before that quote
        if t:
            out.append(t)
    return " ".join(out)


# --------------------------------------------------------------- voting
def _ocr_like(a: tuple, b: tuple) -> bool:
    """Accept a change only if it looks like the correction of an OCR error in the base and not like a
    textual revision of the later printings or a defect they share (worn plates):
      * punctuation/spacing-only changes must only remove characters (never add marks);
      * a base word that is already a real word is never replaced by a different word;
      * insertions: at most two short words; deletions: no real words."""
    ka, kb = "".join(ocrvote.key(x) for x in a), "".join(ocrvote.key(x) for x in b)
    if ka == kb:
        return not (set("".join(b)) - set("".join(a)) - {" "})
    if not a:
        return (all(len(ocrvote.key(x)) <= 3 for x in b) and len(b) <= 2
                and bool(re.search(r"[A-Za-z]", "".join(b))))
    if not b:
        return all(not re.search(r"[A-Za-z]{3,}", x) for x in a)
    voc = _VOC or set(refwords.vocab())
    words = [w.lower() for x in a for w in re.findall(r"[A-Za-z]+", x)]
    if words and all(w in voc for w in words):
        return False                      # the base already reads real words
    new_words = [w.lower() for x in b for w in re.findall(r"[A-Za-z]+", x)]
    if not new_words or not all(w in voc for w in new_words):
        return False                      # the correction must produce real words
    return SequenceMatcher(None, ka, kb).ratio() >= 0.6


def _vote_items(wit_items: list[list[tuple[str, str]]]):
    base = wit_items[0]
    btoks = ocrvote.tokens([ocrvote.tidy_spacing(t) for _, t in base])
    others = [ocrvote.tokens([ocrvote.tidy_spacing(t) for _, t in w]) for w in wit_items[1:]]
    voted, changes = ocrvote.vote(btoks, others, vocab=refwords.vocab(), guard=_ocr_like, vocab_min=2)
    texts = ocrvote.untokens(voted)
    if len(texts) != len(base):
        raise SystemExit(f"Trent: vote changed the number of items ({len(base)} -> {len(texts)})")
    return [(k, t) for (k, _), t in zip(base, texts)], changes


# --------------------------------------------------------------- segmentation
def _level(h: str) -> int:
    if re.fullmatch(r"(?:THE SACRAMENT OF [A-Z ]+|PART III|THE DECALOGUE|THE [A-Z ]+ COMMANDMENTS?)", h):
        return 0
    letters = [c for c in h if c.isalpha()]
    return 1 if letters and sum(c.isupper() for c in letters) / len(letters) > 0.85 else 2


def _chapters_of(items):
    """Split Part III items into the introduction and the commandments."""
    out = [("00", "Introduction", [])]
    for kind, t in items:
        m = re.fullmatch(r"THE ([A-Z ]+?) COMMANDMENTS?", t) if kind == "H" else None
        if m and any(m.group(1) == name for _, name in COMMANDMENTS):
            code = next(c for c, name in COMMANDMENTS if name == m.group(1))
            out.append((code, t, [(kind, t)]))
            continue
        out[-1][2].append((kind, t))
    return out


def _segments(prefix, part_ctx, chapter_title, items):
    """Pack heading sections into chunks <= LIMIT; headings go to context, paragraphs to the text."""
    sections = []                     # (heading path, [paragraphs])
    path: list[str] = []
    for kind, t in items:
        if kind == "H":
            lv = _level(t)
            if lv == 0:
                continue
            path = [p for p in path if _level(p) < lv] + [t]
            sections.append((list(path), []))
        else:
            if not sections:
                sections.append(([], []))
            sections[-1][1].append(t)
    sections = [s for s in sections if s[1]]
    chunks: list[list[tuple[list[str], list[str]]]] = []
    size = 0
    for sec in sections:
        ssize = sum(len(p) + 1 for p in sec[1])
        major = bool(sec[0]) and _level(sec[0][-1]) == 1
        if chunks and (size + ssize > LIMIT or (major and size > 2000)):
            chunks.append([])
            size = 0
        if not chunks:
            chunks.append([])
        chunks[-1].append(sec)
        size += ssize
    segs = []
    for k, ch in enumerate(chunks, 1):
        paras = [p for _, ps in ch for p in ps]
        heads = []
        for hp, _ in ch:
            if hp and hp[-1] not in heads:
                heads.append(hp[-1])
        first_path = ch[0][0]
        segs.append({
            "id": f"{prefix}.p{k:02d}",
            "heads": heads,
            "context": ["Catechism of the Council of Trent", part_ctx, chapter_title] + first_path,
            "text": "\n".join(paras),
        })
    return segs


def _build_segments():
    raw = [read_bytes(p).decode("utf-8", "replace") for p, _, _ in WITNESSES]
    all_changes = []
    segs = []
    order = []
    for key, start, follow, end in CHAPTERS:
        wit_items = [_items(_region(t, start, follow, end)) for t in raw]
        voted, changes = _vote_items(wit_items)
        all_changes += [(key,) + c for c in changes]
        voted = [(k, _strip_marks(t) if k == "P" else t) for k, t in voted]
        if key == "3":
            for code, title, its in _chapters_of(voted):
                order.append((f"trent-cat.3.{code}", "Part III: The Decalogue",
                              "The Decalogue (introduction)" if code == "00" else title.title(), its))
        else:
            title = "The Sacrament of Penance" if key == "2.penance" else "The Sacrament of Matrimony"
            order.append((f"trent-cat.{key}", "Part II: The Sacraments", title, voted))
    for prefix, part_ctx, title, its in order:
        for sg in _segments(prefix, part_ctx, title, its):
            label_head = sg["heads"][0] if sg["heads"] else title
            more = f" (+{len(sg['heads']) - 1} more headings)" if len(sg["heads"]) > 1 else ""
            seg = {
                "id": sg["id"], "work": "roman-catechism",
                "label": f"Roman Catechism, {title}: {label_head}{more}",
                "label_zh": _label_zh(prefix, sg["id"]),
                "tradition": TRADITION, "system": SYSTEM,
                "locators": {"conventional": f"Cat. Rom. {_conv(prefix)}", "part": sg["id"].split(".")[-1]},
                "group": prefix,
                "context": sg["context"],
                "texts": [{"role": "translation", "lang": "en", "source_id": SOURCE_ID, "text": sg["text"]}],
            }
            if sg["heads"]:
                seg["notes"] = ["Translators' headings in this segment: " + " | ".join(sg["heads"])]
            segs.append(seg)
    return segs, all_changes


def _conv(prefix: str) -> str:
    if prefix.startswith("trent-cat.3."):
        code = prefix.split(".")[-1]
        return "III, Decalogue (introduction)" if code == "00" else f"III, Commandment {code.lstrip('0').replace('-1', '–1')}"
    return "II, Penance" if prefix.endswith("penance") else "II, Matrimony"


def _label_zh(prefix: str, sid: str) -> str:
    n = sid.split(".p")[-1].lstrip("0")
    names = {"01": "第一誡", "02": "第二誡", "03": "第三誡", "04": "第四誡", "05": "第五誡", "06": "第六誡",
             "07": "第七誡", "08": "第八誡", "09-10": "第九、十誡"}
    if prefix.startswith("trent-cat.3."):
        code = prefix.split(".")[-1]
        part = "第三部 十誡・導論" if code == "00" else f"第三部 十誡・{names[code]}"
    else:
        part = "第二部 聖事・懺悔聖事" if prefix.endswith("penance") else "第二部 聖事・婚姻聖事"
    return f"《羅馬教理》（特利騰大公會議教理）{part}（第 {n} 段）"


def build():
    segs, changes = _build_segments()
    groups: dict[str, int] = {}
    for sg in segs:
        groups[sg["group"]] = groups.get(sg["group"], 0) + 1
    n_vocab = sum(1 for c in changes if "(vocabulary)" in c[2])
    source = {
        "id": SOURCE_ID,
        "title": "Catechism of the Council of Trent for Parish Priests, translated into English with notes by John A. "
                 "McHugh, O.P., and Charles J. Callan, O.P. (New York: Joseph F. Wagner, 1923) — archive.org scans "
                 "(OCR), 1923 copy as base",
        "urls": [f"https://archive.org/details/{ident}" for _, ident, _ in WITNESSES]
                + [f"https://archive.org/download/{ident}/{ident}_djvu.txt" for _, ident, _ in WITNESSES],
        "retrieved_at": RETRIEVED_AT,
        "version": "archive.org *_djvu.txt OCR files as retrieved 2026-11-19",
        "sha256": {p.split("/")[-1]: sha256_file(p) for p, _, _ in WITNESSES},
        "edition": "McHugh & Callan translation, first edition 1923 (base: archive.org catechismofcounc0000jose, title "
                   "verso 'Copyright, 1923, by Joseph F. Wagner'; imprimatur 3 January 1923). Collation witnesses: "
                   + "; ".join(f"{ident} ({d})" for _, ident, d in WITNESSES[1:]),
        "translator": "John A. McHugh and Charles J. Callan",
        "language": "en",
        "license": "Public domain in the USA (published 1923; US copyright term expired). The 1934 revised "
                   "edition used only as an OCR collation witness for the same body text.",
        "license_url": "https://archive.org/details/catechismofcounc0000jose",
        "redistributable": "yes",
        "attribution": "Internet Archive (scans); translation by J. A. McHugh and C. J. Callan",
        "notes": [
            "Only the 1923 printing is the source of record. The 1937 and 1962 printings (second revised edition, "
            "1934) are printed from the same plates for the body text (word-level comparison of the First "
            "Commandment chapter: 98% identical, differences only in OCR noise of footnotes); they are used to "
            "correct OCR misreadings of the 1923 scan, never to introduce revisions (see work notes).",
            "Other digital texts of this translation (e.g. the Internet Modern History Sourcebook e-text, 'Source: "
            "Unknown etext', spell-checked with British spellings) were inspected but not used.",
        ],
    }
    meta = {
        "id": "roman-catechism",
        "title_zh": "羅馬教理（特利騰大公會議教理）",
        "title_orig": "Catechismus ex decreto Concilii Tridentini ad parochos (Catechismus Romanus)",
        "title_en": "Catechism of the Council of Trent (Roman Catechism)",
        "collection": "catholic-catechisms",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "catechism",
        "commentary_on": None,
        "interpreter": "trent-catechism",
        "authority_zh": "特利騰大公會議（1545–1563）決議編寫、教宗庇護五世於 1566 年頒行的牧者用教理書，四百年間為天主教會講授教理的正式範本。",
        "date_zh": "拉丁文本 1566 年出版；英譯為 McHugh 與 Callan 譯本（1923 年紐約 Wagner 出版）。",
        "languages": ["en"],
        "sources": [SOURCE_ID],
        "unitization_zh": "依譯者所加的標題分節，將同一章（各誡、懺悔聖事、婚姻聖事、十誡導論）內相鄰的小節合併為約 4,000 字元以內的單位（.p01、.p02…）；標題本身不屬於《羅馬教理》原文，只放在 context 與 notes 中。",
        "coverage": {"complete": True,
                     "scope_zh": "第三部（十誡）全文：導論與第一至第十誡；第二部中「懺悔聖事」與「婚姻聖事」兩章全文",
                     "excluded_zh": "未收拉丁原文（未找到授權明確的數位本）；譯者的腳注（經文出處與譯注）依原則不列入正文；第一、二、四部其他各章不在指派範圍內。"},
        "translation_note_zh": "只有英譯（1923 年版，美國公有領域）；主張抽取以英譯為準。中文由整理者依英譯轉述。",
        "notes": [
            "Text: OCR of the 1923 printing (archive.org catechismofcounc0000jose). Structure: page furniture (page "
            "numbers, running heads, also when garbled), footnote areas at page bottoms (Scripture references and the "
            "translators' lettered notes a, b, c) and footnote lines glued into the text were removed by explicit "
            "rules (curation script w_trent.py); scanner noise removed; paragraphs broken by page breaks re-joined; "
            "line-end hyphenation joined.",
            "OCR correction: a token span of the 1923 OCR was replaced only where both other printings' OCRs agree on "
            "the identical reading and the change looks like an OCR correction: punctuation-only changes may only "
            "remove characters; a word may be replaced only if the 1923 reading is not a real word and the "
            "replacement is (reference word lists from CCEL NPNF vol. 10 and the Gutenberg Summa II-II); insertions "
            f"of at most two short words. Changes applied: {len(changes)} (of which {n_vocab} by the word-list rule).",
            "Footnote reference marks fused to words (OCR'd as * ° ® ? digits, stray straight quotes or unmatched "
            "closing quotes) removed; genuine ? and ! kept.",
            "Residual OCR errors are possible (e.g. 'Jt' for 'It' where the witnesses do not agree).",
            "The translators' headings (e.g. 'WHAT THEY COMMAND') are kept in `context` and listed in each "
            "segment's notes; they are not part of the 1566 text.",
            "Segments per chapter: " + ", ".join(f"{g}: {n}" for g, n in groups.items()) + ".",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return [source], [(meta, segs)], changes
