"""John Chrysostom, Homilies on Matthew (NPNF1 vol. 10, Prevost/Riddle, 1888).

Main text: CCEL ThML (npnf110.xml, proofread).  A comparison with independent OCRs of the 1888
printing (verify_chrysostom.py) shows that CCEL has lost four passages inside the homilies used
here, each spliced mid-sentence:
  * Hom. 18: after "...know thee to be a man in comparison." (iii.XVIII-p61) ~770 words;
  * Hom. 24: after "...and knowest His will:" (iii.XXIV-p6) ~700 words;
  * Hom. 58: heading and opening (with the end of Hom. 57, inside iii.LV-p85) ~870 words;
  * Hom. 79: heading and opening (with the end of Hom. 78, inside iii.LXXV-p56) ~530 words.
These passages are taken from three archive.org OCRs of the same printing, combined by
ocrvote.vote(); they form their own segments with their own source id."""

from __future__ import annotations

import html
import re

import ocrvote
from common import (ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, balanced_chunks, read_bytes,
                    roman_to_int, sha256_file, ws)

CCEL_FILE = "ccel/npnf110.xml"
SRC_CCEL = "ccel-npnf110"
SRC_OCR = "ia-npnf110-ocr-consensus"
OCR_WITNESSES = ["ia/selectlibraryofn10auguuoft_djvu.txt", "ia/aselectlibrary10unknuoft_djvu.txt",
                 "ia/saintchrysostomh0000john_djvu.txt"]
TARGET = list(range(15, 25)) + list(range(58, 65)) + [69, 70, 71, 79]
LIMIT = 5000

# Each patch: CCEL paragraphs of the homily from `drop` (prefix; None = the homily's heading is lost
# too) up to, not including, `resume` (prefix) are replaced by the OCR text that runs from `start`
# (regex, at a line start) up to, not including, `end` (regex).
def _fuzzy(phrase: str) -> str:
    """Regex for a phrase that tolerates OCR punctuation noise between words."""
    return r"\W{0,3}".join(re.escape(w) for w in phrase.split()[:1]) + "".join(
        r"\W{0,3}\s+\W{0,3}" + re.escape(w) for w in phrase.split()[1:])


PATCHES = {
    18: {"drop": "Seest thou not the women that are in travail", "resume": "9. What then can we deserve",
         "start": _fuzzy("Seest thou not the women that are in"), "end": _fuzzy("9. What then can we deserve"),
         "ccel_div": "iii.XVIII"},
    24: {"drop": "And here He seems to me to be censuring", "resume": "And why marvel if He hath bestowed",
         "start": _fuzzy("And here He seems to me to be censuring"),
         "end": _fuzzy("And why marvel if He hath bestowed"), "ccel_div": "iii.XXIV"},
    58: {"drop": None, "resume": "For after thus speaking, He saith",
         "start": r"\S{0,3}" + _fuzzy("And while they abode in Galilee, Jesus said"),
         "end": _fuzzy("For after thus speaking"), "ccel_div": "iii.LV"},
    79: {"drop": None, "resume": "But while the brutes have from nature",
         "start": r"\S{0,3}" + _fuzzy("When the Son of Man shall come in the glory of His Father"),
         "end": _fuzzy("But while the brutes have"), "ccel_div": "iii.LXXV"},
}


# ------------------------------------------------------------------ CCEL
def _ccel_paras(div: str) -> list[tuple[str, str, str]]:
    """(paragraph id, class, text) for the top-level paragraphs of a ThML division."""
    d = re.sub(r"<note\b.*?</note>", "\u0001", div, flags=re.S)
    out = []
    for m in re.finditer(r'<p class="([^"]*)" id="([^"]+)"[^>]*>(.*?)</p>', d, flags=re.S):
        out.append((m.group(2), m.group(1), _thml_text(m.group(3))))
    return [x for x in out if x[2]]


def _thml_text(frag: str) -> str:
    s = re.sub(r"<pb\b[^>]*/>", "", frag)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    # CCEL sometimes lost the space at a footnote anchor ("Some<note/>say"): restore the word boundary
    s = re.sub(r"(?<=[\w,.;:!?’”)\]])\u0001(?=[\w“‘(\[])", " ", s)
    s = re.sub(r"\s*\u0001", "", s)
    return ws(s)


def _ccel_homilies():
    """homily number -> list of (paragraph id, class, text), by the printed headings; the CCEL part of a
    homily whose heading was lost starts at its patch's `resume` paragraph."""
    raw = read_bytes(CCEL_FILE).decode("utf-8")
    divs = [(m.group(1), m.start()) for m in re.finditer(r'<div2 [^>]*id="(iii\.[^"]+)"[^>]*>', raw)]
    resumes = {p["ccel_div"]: (h, p["resume"]) for h, p in PATCHES.items() if p["drop"] is None}
    homilies: dict[int, list[tuple[str, str, str]]] = {}
    for k, (did, start) in enumerate(divs):
        end = divs[k + 1][1] if k + 1 < len(divs) else raw.index("</div1>", start)
        cur = None
        for pid, cls, txt in _ccel_paras(raw[start:end]):
            m = re.match(r"^Homily ([IVXLC]+)\.$", txt)
            if cls == "c24" and m:
                cur = roman_to_int(m.group(1))
                homilies[cur] = []
            if did in resumes and txt.startswith(resumes[did][1]):
                cur = resumes[did][0]
                homilies[cur] = []
            if cur is not None:
                homilies[cur].append((pid, cls, txt))
    return homilies


# ------------------------------------------------------------------ OCR
RUNHEAD = [re.compile(p) for p in (r"^\[?\s*H\S{2,6}\s+[\w.:;,]{1,8}\s*\]?\s*$",
                                   r"^T\S{1,3}\s+(WORKS|GOSPEL)\s+OF\s+ST\S*\s+[\w.]+\s*\.?\s*$",
                                   r"^\d{1,4}\s*$", r"^[^\w\s]{0,3}$")]
# footnote lines start with a mark/number and then '[' or a Scripture reference like "Num. iii. 11"
FOOT = re.compile(r"^\s*(?:[•*'‘’\"“°]|\d{1,3}|[a-z])?\s*(?:\d{1,3}\s+)?"
                  r"(?:\[|(?:[1-3]\s*)?[A-Z][a-z]{1,9}\.?,?\s+[ivxlc]+\s*[.,]\s*\d)")
TERMINAL = re.compile(r"[.?!:;\"'”’)\]][\^*†‡§¶°®™\d'\"]*\s*$")
# lines that only occur in footnotes: Scripture references ("Matt. V. 46", "Heb. xii.4") and the
# American editor's note marks ("[R. V.", "R. V.,", "—R.]", OCR'd also as K. / J / l)
FOOTLINE = re.compile(r"\[R\.|\b[RK]\.\s*[Vv]\.,|[—-]\s*[RK]\.\s*[\]Jl]|"
                      r"\b(?:[1-3]\s*)?[A-Z][a-z]{1,5}\.?\s+[ivxlcIVXL]{1,7}\.\s*\d")


def _ocr_passage(path: str, homily: int):
    """(heading, lemma reference, paragraphs, stray words) of an OCR passage, structurally cleaned."""
    p = PATCHES[homily]
    t = read_bytes(path).decode("utf-8")
    hits = list(re.finditer(p["start"], t))
    # a table-of-contents entry has the lemma mid-line; in the homily the passage starts a line
    m = next((x for x in hits if not t[t.rfind("\n", 0, x.start()) + 1:x.start()].strip()), None)
    if m is None:
        raise SystemExit(f"Chrysostom OCR: start of patch for homily {homily} not found in {path}")
    start = t.rfind("\n", 0, m.start()) + 1
    e = re.search(p["end"], t[start:])
    if e is None or e.start() > 30000:
        raise SystemExit(f"Chrysostom OCR: end of patch for homily {homily} not found near start in {path}")
    block = t[start: start + e.start()]
    heading = lemma_ref = ""
    if p["drop"] is None:     # heading and lemma reference are the two lines before the lemma
        pre = [ln.strip() for ln in t[max(0, start - 400):start].split("\n") if ln.strip()]
        heading, lemma_ref = (ws(pre[-2]), ws(pre[-1])) if len(pre) >= 2 else ("", "")
    body: list[str] = []
    strays: list[str] = []
    for b in [b for b in re.split(r"\n\s*\n", block) if b.strip()]:
        lines = [ln for ln in b.split("\n") if ln.strip() and not any(r.match(ln.strip()) for r in RUNHEAD)]
        if not lines:
            continue
        if body and (FOOT.match(lines[0]) or (len(lines) <= 8 and any(FOOTLINE.search(ln) for ln in lines))):
            continue                                      # footnote block
        if body and len(lines) == 1 and re.fullmatch(r"[a-z]+(?: [a-z]+)?", lines[0].strip()):
            strays += lines[0].split()                    # word(s) displaced by the column layout
            continue
        txt = "\n".join(lines)
        if body and (not TERMINAL.search(body[-1]) or re.match(r"^\s*[a-z]", txt)):
            body[-1] = body[-1] + "\n" + txt              # paragraph continued after page furniture
        else:
            body.append(txt)
    body = [_norm_quotes(ws(ocrvote.dehyphenate(x))) for x in body]
    return heading, lemma_ref, body, strays


def _norm_quotes(p: str) -> str:
    """OCRs render the printed curly quotes inconsistently ('' ‘‘ “ \" '); use straight quotes.
    A doubled mark (a quote plus a footnote mark read as a quote) is reduced to one."""
    p = re.sub(r"‘‘|’’|''|“|”|„|\*‘|\*\*", '"', p)
    p = p.replace("‘", "'").replace("’", "'")
    return re.sub(r'"{2,}', '"', p)


def _attach_quotes(p: str) -> str:
    """Re-attach straight double quotes that OCR spacing left detached: within a paragraph the n-th
    quote opens when n is even (no space after it) and closes when n is odd (no space before it).
    Paragraphs with an odd number of quotes are left unchanged."""
    if p.count('"') % 2:
        return p
    out: list[str] = []
    n = 0
    i = 0
    while i < len(p):
        c = p[i]
        if c != '"':
            out.append(c)
            i += 1
            continue
        if n % 2 == 0:                       # opening quote
            if out and out[-1] not in " ([":
                out.append(" ")
            out.append('"')
            i += 1
            while i < len(p) and p[i] == " ":
                i += 1
        else:                                # closing quote
            while out and out[-1] == " ":
                out.pop()
            out.append('"')
            i += 1
            if i < len(p) and p[i].isalnum():
                out.append(" ")
        n += 1
    return "".join(out)


MARK_TOKEN = re.compile(r"^[\"'“”‘’]?(?:[\^*†‡§¶°®™]+|\d{1,2})[\"'“”‘’]?$")
MARK_TAIL = re.compile(r"(?<=[.,;:!?\"'”’)\]])(?:[\^*†‡§¶°®™]+|\d{1,2})$|(?<=[\"'])-$")


def _strip_markers(toks: list[str]) -> list[str]:
    """Remove footnote reference marks (OCR'd as ^ * † ° digits...) from a token list."""
    out = []
    for i, t in enumerate(toks):
        if t != ocrvote.PARA and MARK_TOKEN.match(t) and not (i + 1 < len(toks) and toks[i + 1] == "."):
            q = re.match(r"^([\"'])(?:[\^*†‡§¶°®™]+|\d{1,2})$", t)
            if q and out and out[-1][-1:] in "?.!,;:":
                out[-1] += q.group(1)        # closing quote printed before the footnote mark
            continue
        t = MARK_TAIL.sub("", t)
        t = re.sub(r"[\^]+", "", t)
        if t:
            out.append(t)
    return out


def _tidy(p: str) -> str:
    """Whitespace normalisation of OCR spacing: no space before , ; : ? ! . and none inside quotes."""
    p = re.sub(r"(?<=[\w)\]'\"’”])\s+([,;:?!.])(?=\s|$)", r"\1", p)
    return p


_VOCAB: set[str] = set()


def _vocab() -> set[str]:
    """Every word of CCEL's text of this volume (same translation): used to recognise OCR misreadings."""
    if not _VOCAB:
        raw = read_bytes(CCEL_FILE).decode("utf-8")
        body = re.sub(r"<[^>]+>", " ", raw)
        _VOCAB.update(w.lower() for w in re.findall(r"[A-Za-z]+", html.unescape(body)))
    return _VOCAB


_FORMS: set[str] = set()


def _forms() -> set[str]:
    """Case-sensitive word forms of CCEL's text of this volume."""
    if not _FORMS:
        raw = read_bytes(CCEL_FILE).decode("utf-8")
        _FORMS.update(re.findall(r"[A-Za-z]+", html.unescape(re.sub(r"<[^>]+>", " ", raw))))
    return _FORMS


def _ocr_consensus(homily: int):
    wit = [_ocr_passage(p, homily) for p in OCR_WITNESSES]
    heading, lemma_ref = wit[0][0], wit[0][1]
    # footnote marks are stripped from every witness before voting, and again afterwards
    toks = [_strip_markers(ocrvote.tokens([ocrvote.tidy_spacing(x) for x in w[2]])) for w in wit]
    import refwords
    voted, changes = ocrvote.vote(toks[0], toks[1:], strays=wit[0][3], vocab=refwords.vocab())
    out = [_attach_quotes(_tidy(p)) for p in ocrvote.untokens(_strip_markers(voted))]
    return heading, lemma_ref, out, changes


# ------------------------------------------------------------------ build
def _sections(paras: list[str]) -> list[list[str]]:
    secs: list[list[str]] = []
    for p in paras:
        if not secs or re.match(r"^\d{1,2}\.\s", p):
            secs.append([p])
        else:
            secs[-1].append(p)
    return secs


def _chunks(paras: list[str]) -> list[list[str]]:
    """Pack whole numbered sections into chunks <= LIMIT; split an oversized section by paragraphs."""
    out = []
    cur, size = [], 0
    for ps in _sections(paras):
        ssize = sum(len(p) + 1 for p in ps)
        if ssize > LIMIT:
            if cur:
                out.append(cur)
                cur, size = [], 0
            out += balanced_chunks(ps, LIMIT)
            continue
        if cur and size + ssize > LIMIT:
            out.append(cur)
            cur, size = [], 0
        cur += ps
        size += ssize
    if cur:
        out.append(cur)
    return out


def _homily_runs(h: int, ccel: list[tuple[str, str, str]], ocr_changes: dict):
    """[(source id, paragraphs)] for one homily, with any OCR patch spliced in."""
    texts = [t for _, _, t in ccel]
    if h not in PATCHES:
        return [(SRC_CCEL, texts)]
    p = PATCHES[h]
    heading, lemma_ref, ocr_paras, changes = _ocr_consensus(h)
    ocr_changes[h] = changes
    if p["drop"] is None:
        if not texts or not texts[0].startswith(p["resume"]):
            raise SystemExit(f"Chrysostom: CCEL part of homily {h} does not start at the resume point")
        return [(SRC_OCR, [heading, lemma_ref] + ocr_paras), (SRC_CCEL, texts)]
    i_drop = next((k for k, t in enumerate(texts) if t.startswith(p["drop"])), None)
    i_res = next((k for k, t in enumerate(texts) if t.startswith(p["resume"])), None)
    if i_drop is None or i_res is None or i_res <= i_drop:
        raise SystemExit(f"Chrysostom: patch anchors for homily {h} not found in CCEL")
    return [(SRC_CCEL, texts[:i_drop]), (SRC_OCR, ocr_paras), (SRC_CCEL, texts[i_res:])]


def build():
    hom = _ccel_homilies()
    segs = []
    ocr_changes: dict = {}
    for h in TARGET:
        if h not in hom:
            raise SystemExit(f"Chrysostom: homily {h} not found in CCEL")
        lemma_ref = next((t for _, c, t in hom[h] if c == "c47"), None)
        runs = _homily_runs(h, hom[h], ocr_changes)
        if h in PATCHES and PATCHES[h]["drop"] is None:
            lemma_ref = runs[0][1][1]
        k = 0
        for src, paras in runs:
            for chunk in _chunks(paras):
                k += 1
                seg = {
                    "id": f"chrys-mt.h{h:03d}.p{k:02d}",
                    "work": "chrysostom-matthew",
                    "label": "", "label_zh": "",          # filled by _renumber_sections
                    "tradition": TRADITION, "system": SYSTEM,
                    "locators": {"conventional": "", "homily": str(h), "sections": "", "lemma": lemma_ref or ""},
                    "group": f"chrys-mt.h{h:03d}",
                    "context": ["Homilies on the Gospel of St. Matthew",
                                f"Homily {h}" + (f" ({lemma_ref})" if lemma_ref else "")],
                    "texts": [{"role": "translation", "lang": "en", "source_id": src, "text": "\n".join(chunk)}],
                }
                if src == SRC_OCR:
                    seg["notes"] = ["CCEL's text has lost this passage; it is reconstructed from three archive.org "
                                    "OCRs of the 1888 printing (see source " + SRC_OCR + "). OCR errors that the "
                                    "vote could not resolve may remain."]
                segs.append(seg)
    _renumber_sections(segs)
    n_by_h: dict[str, int] = {}
    for s in segs:
        n_by_h[s["group"]] = n_by_h.get(s["group"], 0) + 1
    ocr_words = sum(len(s["texts"][0]["text"].split()) for s in segs if s["texts"][0]["source_id"] == SRC_OCR)

    sources = [
        {
            "id": SRC_CCEL,
            "title": "NPNF1-10. St. Chrysostom: Homilies on the Gospel of Saint Matthew (ed. Philip Schaff) — "
                     "CCEL ThML edition npnf110",
            "urls": ["https://ccel.org/ccel/schaff/npnf110", "https://ccel.org/ccel/s/schaff/npnf110.xml"],
            "retrieved_at": RETRIEVED_AT,
            "version": "CCEL ThML npnf110.xml (version 3.0, status 'carefully proofread and corrected')",
            "sha256": {"npnf110.xml": sha256_file(CCEL_FILE)},
            "edition": "A Select Library of the Nicene and Post-Nicene Fathers, First Series, vol. 10 (New York: "
                       "Christian Literature Co., 1888); Oxford translation by George Prevost, revised with notes "
                       "by M. B. Riddle",
            "translator": "George Prevost; revised by M. B. Riddle",
            "language": "en",
"license": "Underlying text public domain in the US (published 1888); CCEL edition: 'These books may be used for "
                       "personal, educational, or non-profit purposes. Contact us for permission to republish CCEL works or "
                       "to use them commercially.' (CCEL Copyright Policy); book page DC.Rights: 'Public Domain'",
            "license_url": "https://ccel.org/about/copyright.html",
            "redistributable": "non_commercial",
            "attribution": "Christian Classics Ethereal Library (CCEL)",
            "notes": ["CCEL's division numbering (div n) is offset from the homily numbers; the homily number is "
                      "taken from the printed heading inside each division ('Homily LIX.').",
                      "Known defects found by comparison with OCRs of the printed volume (verify_chrysostom.py): "
                      "passages lost and spliced mid-sentence in iii.XVIII-p61 (Hom. 18), iii.XXIV-p6 (Hom. 24), "
                      "iii.LV-p85 (end of Hom. 57 + opening of Hom. 58) and iii.LXXV-p56 (end of Hom. 78 + "
                      "opening of Hom. 79). The same defects are present in the Wikisource and sacred-texts.com "
                      "copies, which derive from CCEL."],
        },
        {
            "id": SRC_OCR,
            "title": "NPNF1-10 (1888), OCR texts of three archive.org scans, combined by agreement (used only "
                     "for the four passages that CCEL lost)",
            "urls": ["https://archive.org/details/selectlibraryofn10auguuoft",
                     "https://archive.org/details/aselectlibrary10unknuoft",
                     "https://archive.org/details/saintchrysostomh0000john"],
            "retrieved_at": RETRIEVED_AT,
            "version": "archive.org *_djvu.txt OCR files as retrieved 2026-11-19",
            "sha256": {x.split("/")[-1]: sha256_file(x) for x in OCR_WITNESSES},
            "edition": "NPNF First Series vol. 10 (New York: Christian Literature Co., 1888): two University of "
                       "Toronto copies and one Claremont School of Theology copy",
            "translator": "George Prevost; revised by M. B. Riddle",
            "language": "en",
            "license": "Public domain (1888 publication; archive.org possible-copyright-status NOT_IN_COPYRIGHT)",
            "license_url": "https://archive.org/details/selectlibraryofn10auguuoft",
            "redistributable": "yes",
            "attribution": "Internet Archive (scans: University of Toronto; Claremont School of Theology)",
            "notes": ["Base witness: selectlibraryofn10auguuoft. A base token span was replaced only where both other "
                      "witnesses gave the identical reading for the identical span; additionally a base word that "
                      "is not an English word of the reference word lists (CCEL's text of this volume and "
                      "Gutenberg's Summa II-II) was replaced by an aligned witness word that is; one word displaced by the two-column layout ('setting', Hom. 79) was put back "
                      "where the other witnesses place it.",
                      "Cleaning: running heads, page numbers and footnote blocks removed; paragraphs broken by "
                      "page furniture re-joined; line-end hyphenation joined; footnote reference marks (OCR'd as "
                      "^ * ' ° digits) removed; quotation marks normalised to straight quotes (the OCRs render "
                      "them inconsistently); spaces before punctuation removed."],
        },
    ]
    meta = {
        "id": "chrysostom-matthew",
        "title_zh": "金口若望《馬太福音講道集》（選篇）",
        "title_orig": "Homiliae in Matthaeum (Ὁμιλίαι εἰς τὸν Ματθαῖον)",
        "title_en": "John Chrysostom, Homilies on the Gospel of Saint Matthew (selected homilies)",
        "collection": "church-fathers",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": "matthew",
        "interpreter": "chrysostom",
        "authority_zh": "金口若望（約 347–407）在安提阿講道所成的馬太福音逐段講解，東西方教會皆奉為教父經典；東正教與天主教尊為教會聖師。",
        "date_zh": "約 390 年於安提阿宣講；英譯為牛津本（Prevost，1843–1851），經 Riddle 修訂收入 NPNF 第一系列第 10 卷（1888）。",
        "languages": ["en"],
        "sources": [SRC_CCEL, SRC_OCR],
        "unitization_zh": "以講道為組（group），每篇依其原有的段落編號（§1、§2…）合併成約 5,000 字元以內的單位（.p01、.p02…）；單一節過長時再依自然段切分；來自 OCR 的補文自成單位。每篇第一個單位含標題、經文出處與經文引文。",
        "coverage": {"complete": True,
                     "scope_zh": "第 15–24 篇（太 5–7 登山寶訓）、第 58–64 篇（太 17:22–20:16，含太 18–19 全部）、第 69–71 篇（太 22）、第 79 篇（太 25:31–46）全文，共 21 篇",
                     "excluded_zh": "未收希臘原文（無可用的公有領域數位本）；其他講道不在指派範圍內。"},
        "translation_note_zh": "只有英譯（NPNF 1888）；主張抽取以英譯為準。中文由整理者依英譯轉述。",
        "notes": [
            "CCEL ThML: footnotes (<note>, incl. Riddle's notes and Greek words), page breaks and markup removed; "
            "where CCEL's markup had swallowed the space at a footnote anchor, the word boundary was restored; "
            "section numbers ('2.', '3.') are kept as printed at the start of paragraphs.",
            "CCEL has lost four passages of these homilies (see source " + SRC_CCEL + "); they are supplied from "
            "source " + SRC_OCR + f" ({ocr_words} words in total) and form their own segments; CCEL's spliced "
            "paragraphs (iii.XVIII-p61, iii.XXIV-p6, iii.LV-p85, iii.LXXV-p56) are not used.",
            "OCR vote changes applied: " + "; ".join(f"Hom. {h}: {len(c)}" for h, c in sorted(ocr_changes.items())) + ".",
            "Segments per homily: " + ", ".join(f"{g.split('.h')[-1].lstrip('0')}: {n}" for g, n in n_by_h.items()) + ".",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return sources, [(meta, segs)], ocr_changes


def _renumber_sections(segs):
    """Label each segment with the printed section numbers (§) it covers."""
    from itertools import groupby
    for g, items in groupby(segs, key=lambda s: s["group"]):
        cur = 1
        h = int(g.split(".h")[-1])
        for s in items:
            text = s["texts"][0]["text"]
            m = re.match(r"^(\d{1,2})\.\s", text)
            first = int(m.group(1)) if m else cur
            nums = [int(x.group(1)) for x in re.finditer(r"(?:^|\n)(\d{1,2})\.\s", text)]
            last = max([first] + [n for n in nums if first <= n <= first + 30])
            sec = f"{first}" if first == last else f"{first}–{last}"
            s["label"] = f"Chrysostom, Homilies on Matthew {h}, §{sec}"
            s["label_zh"] = f"金口若望《馬太福音講道集》第 {h} 篇 §{sec}"
            s["locators"]["conventional"] = f"Hom. in Mt. {h}.{sec}"
            s["locators"]["sections"] = sec
            cur = last
