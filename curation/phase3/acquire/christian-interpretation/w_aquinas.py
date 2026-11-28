"""Thomas Aquinas, Summa Theologiae II-II (selected questions, all articles), English translation
of the Fathers of the English Dominican Province (Benziger, 2nd rev. ed. 1920), Project Gutenberg
eBook #18755."""

from __future__ import annotations

import re

from common import (ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, read_bytes,
                    sha256_file, ws)

GUT_ZIP = "gutenberg/18755-8.zip"
GUT_TXT = "gutenberg/18755/18755-8.txt"
SOURCE_ID = "gutenberg-18755-summa-2-2"

QUESTIONS = (list(range(23, 28)) + list(range(30, 34)) + [40] + list(range(57, 67)) + list(range(68, 80))
             + [101, 104, 105, 109, 110, 122, 141, 142] + list(range(146, 151)) + [153, 154, 157, 158, 161, 162])

ORD = {w: i for i, w in enumerate(["FIRST", "SECOND", "THIRD", "FOURTH", "FIFTH", "SIXTH", "SEVENTH", "EIGHTH",
                                   "NINTH", "TENTH", "ELEVENTH", "TWELFTH", "THIRTEENTH", "FOURTEENTH",
                                   "FIFTEENTH", "SIXTEENTH"], 1)}
SPLIT_LIMIT = 9000

# treatise headings of the printed translation (for `context`)
TREATISES = [
    (1, 46, "Treatise on the Theological Virtues"),
    (47, 170, "Treatise on the Cardinal Virtues"),
]
SUBJECTS = [  # (first q, last q, virtue/topic heading)
    (23, 46, "Charity"), (47, 56, "Prudence"), (57, 122, "Justice"), (123, 140, "Fortitude"),
    (141, 170, "Temperance"),
]


def _text() -> str:
    raw = read_bytes(GUT_TXT).decode("latin-1")
    return raw.replace("\r\n", "\n").replace("\r", "\n")


def _paras(chunk: str) -> list[str]:
    return [ws(p) for p in re.split(r"\n\s*\n", chunk) if p.strip()]


def _extract_footnotes(p: str) -> tuple[str, list[str]]:
    """Remove '[*...]' footnotes (balanced brackets) from a paragraph; return text and notes."""
    notes = []
    out = []
    i = 0
    while i < len(p):
        if p.startswith("[*", i):
            depth = 0
            j = i
            while j < len(p):
                if p[j] == "[":
                    depth += 1
                elif p[j] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            notes.append(p[i + 2:j].strip())
            i = j + 1
            continue
        out.append(p[i])
        i += 1
    s = "".join(out)
    s = re.sub(r"(?<=[A-Za-z])\*(?=[\s,.;:?!)]|$)", "", s)   # the footnote anchor glued to a word ('MERCY*')
    s = re.sub(r"\s+([,.;:!?\)])", r"\1", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return s, notes


def _strip_italics(p: str) -> str:
    # Gutenberg marks italics as _..._ ; remove the markers only
    return re.sub(r"(?<![A-Za-z0-9])_([^_]+?)_(?![A-Za-z0-9])", r"\1", p)


def _parse():
    txt = _text()
    start = txt.index("*** START OF THIS PROJECT GUTENBERG EBOOK")
    end = txt.index("*** END OF THIS PROJECT GUTENBERG EBOOK")
    body = txt[start:end]
    chunks = re.split(r"\n_{10,}\n", body)
    questions: dict[int, dict] = {}
    cur = None
    for ch in chunks:
        ch = ch.strip("\n")
        m = re.match(r"QUESTION (\d+)\n\n(.+?)(?:\n\n|\Z)", ch, flags=re.S)
        if m:
            qn = int(m.group(1))
            head = m.group(2)
            cm = re.search(r"\s*\(((?:In )?[A-Za-z]+ Articles?)\)", head, flags=re.I)
            count = ws(cm.group(1)) if cm else ""
            title = ws(head[:cm.start()] + head[cm.end():]) if cm else ws(head)
            cur = {"n": qn, "title": title, "count": count, "head": f"QUESTION {qn} " + ws(head),
                   "prologue": _paras(ch[m.end():]), "articles": []}
            questions[qn] = cur
            continue
        m = re.match(r"([A-Z]+) ARTICLE\b([^\n]*)\n\n(.+?)\n\n", ch, flags=re.S)
        if m and m.group(1) in ORD:
            lab = re.search(r"Q\W*(\d+)\W+Art\W*(\d+)", m.group(2))
            qn, an = (int(lab.group(1)), int(lab.group(2))) if lab else (None, None)
            if cur is None:
                raise SystemExit(f"Aquinas: article heading before any question: {m.group(0)[:50]}")
            an_ord = ORD.get(m.group(1))
            seq = len(cur["articles"]) + 1
            if qn != cur["n"] or an != seq or an_ord != seq:
                LABEL_ERRORS.append(f"q{cur['n']} article #{seq}: e-text heading reads "
                                    f"'{m.group(1)} ARTICLE{m.group(2)}'")
            cur["articles"].append({"n": seq, "title": ws(m.group(3)), "paras": _paras(ch[m.end():])})
    return questions


LABEL_ERRORS: list[str] = []


def _context(qn: int) -> list[str]:
    tr = next(t for a, b, t in TREATISES if a <= qn <= b)
    sub = next(t for a, b, t in SUBJECTS if a <= qn <= b)
    return ["Summa Theologiae", "Second Part of the Second Part", tr, sub]


def build():
    qs = _parse()
    segs = []
    split_articles = []
    n_notes = 0
    expected_counts = {}
    for qn in QUESTIONS:
        q = qs.get(qn)
        if q is None:
            raise SystemExit(f"Aquinas: question {qn} missing")
        m = re.match(r"(?:In )?(\w+) Articles?", q["count"], flags=re.I)
        words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
                 "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
                 "fifteen": 15, "sixteen": 16, "seventeen": 17}
        exp = words.get(m.group(1).lower()) if m else None
        expected_counts[qn] = exp
        if exp is not None and exp != len(q["articles"]):
            raise SystemExit(f"Aquinas: q{qn} announces {exp} articles, found {len(q['articles'])}")
        qid = f"aquinas-st.2-2.q{qn:03d}"
        ctx = _context(qn) + [f"Question {qn}. {q['title']}"]
        # question prologue (the header line may carry a footnote too)
        head, head_notes = _extract_footnotes(_strip_italics(q["head"]))
        n_notes += len(head_notes)
        pro_paras = []
        for p in q["prologue"]:
            t, notes = _extract_footnotes(_strip_italics(p))
            n_notes += len(notes)
            pro_paras.append(t)
        segs.append({
            "id": f"{qid}.pr", "work": "aquinas-st",
            "label": f"Summa Theologiae II-II q. {qn} prologue ({_extract_footnotes(_strip_italics(q['title']))[0].title()})",
            "label_zh": f"《神學大全》第二集第二部 第 {qn} 題 引言",
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": f"ST II-II q. {qn} pr.", "question": str(qn)},
            "group": qid, "context": ctx,
            "texts": [{"role": "translation", "lang": "en", "source_id": SOURCE_ID,
                       "text": head + "\n" + "\n".join(pro_paras)}],
        })
        if head_notes:
            segs[-1]["notes"] = [f"Translator's footnote (removed from the text): {x}" for x in head_notes]
        for a in q["articles"]:
            paras = []
            seg_notes: list[str] = []
            for p in a["paras"]:
                t, notes = _extract_footnotes(_strip_italics(p))
                n_notes += len(notes)
                seg_notes += notes
                paras.append(t)
            title, title_notes = _extract_footnotes(_strip_italics(a["title"]))
            n_notes += len(title_notes)
            seg_notes = title_notes + seg_notes
            aid = f"{qid}.a{a['n']:02d}"
            full = "\n".join([title] + paras)
            base = {
                "work": "aquinas-st", "tradition": TRADITION, "system": SYSTEM,
                "group": qid, "context": ctx,
            }
            label = f"Summa Theologiae II-II q. {qn} a. {a['n']}"
            label_zh = f"《神學大全》第二集第二部 第 {qn} 題 第 {a['n']} 節"
            conv = f"ST II-II q. {qn} a. {a['n']}"
            if len(full) <= SPLIT_LIMIT:
                seg = dict(base, id=aid, label=f"{label}: {title}", label_zh=label_zh,
                           locators={"conventional": conv, "question": str(qn), "article": str(a["n"])},
                           texts=[{"role": "translation", "lang": "en", "source_id": SOURCE_ID, "text": full}])
                if seg_notes:
                    seg["notes"] = [f"Translator's footnote (removed from the text): {x}" for x in seg_notes]
                segs.append(seg)
            else:
                # split at the article's own divisions: objections+sed contra | respondeo | replies
                parts = _split_article(title, paras)
                split_articles.append(f"{qn}.{a['n']} ({len(full)} chars -> {len(parts)} parts)")
                for k, part in enumerate(parts, 1):
                    seg = dict(base, id=f"{aid}.p{k:02d}", label=f"{label} (part {k}): {title}",
                               label_zh=f"{label_zh}（第 {k} 部分）",
                               locators={"conventional": conv, "question": str(qn), "article": str(a["n"]),
                                         "part": f"{k}/{len(parts)}"},
                               texts=[{"role": "translation", "lang": "en", "source_id": SOURCE_ID,
                                       "text": "\n".join(part)}])
                    seg["group"] = aid
                    if k == 1 and seg_notes:
                        seg["notes"] = [f"Translator's footnote (removed from the text): {x}" for x in seg_notes]
                    segs.append(seg)
    n_articles = sum(len(qs[q]["articles"]) for q in QUESTIONS)

    source = {
        "id": SOURCE_ID,
        "title": "Summa Theologica, Part II-II (Secunda Secundae), translated by Fathers of the English "
                 "Dominican Province — Project Gutenberg eBook #18755",
        "urls": ["https://www.gutenberg.org/ebooks/18755",
                 "https://gutenberg.pglaf.org/1/8/7/5/18755/18755-8.zip"],
        "retrieved_at": RETRIEVED_AT,
        "version": "Project Gutenberg EBook #18755, release date July 4, 2006 (ISO-8859-1 text, 18755-8.txt)",
        "sha256": {"18755-8.zip": sha256_file(GUT_ZIP), "18755-8.txt": sha256_file(GUT_TXT)},
        "edition": "Summa Theologica, Second and revised edition (London: Burns Oates & Washbourne; New York: "
                   "Benziger Brothers, 1920-1925); e-text produced by Sandra K. Perry, corrected and supplemented "
                   "by David McClamrock",
        "translator": "Fathers of the English Dominican Province",
        "language": "en",
        "license": "Public domain in the USA (Project Gutenberg); Project Gutenberg License for the e-book file",
        "license_url": "https://www.gutenberg.org/policy/license.html",
        "redistributable": "yes",
        "attribution": "Project Gutenberg; translation by the Fathers of the English Dominican Province",
        "notes": [
            "Licence/rights as stated on the Gutenberg catalogue page and in the e-book header ('This eBook is "
            "for the use of anyone anywhere at no cost and with almost no restrictions whatsoever').",
            "Downloaded from the PGLAF mirror (gutenberg.pglaf.org), as Project Gutenberg asks automated "
            "clients not to use www.gutenberg.org.",
            "Edition conventions stated in the e-book's 'Note to this electronic edition': italics as _..._, "
            "footnotes in brackets '[*...]' at the point of the footnote mark, Bible citations in arabic "
            "numerals (Dan. 7:10), Greek in Roman transliteration, '[...]' (without asterisk) marks the "
            "e-text editor's corrections made against the Latin.",
        ],
    }
    meta = {
        "id": "aquinas-st",
        "title_zh": "神學大全（第二集第二部選題）",
        "title_orig": "Summa Theologiae, Secunda Secundae",
        "title_en": "Summa Theologiae, Second Part of the Second Part (selected questions)",
        "collection": "aquinas",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "philosophy",
        "commentary_on": None,
        "interpreter": "aquinas",
        "authority_zh": "多瑪斯・阿奎那的系統神學與倫理學鉅著；天主教神學中具極高權威（1879 年教宗良十三世通諭推崇多瑪斯學說），但並非教會訓導文件本身。",
        "date_zh": "第二集第二部約撰於 1271–1272 年；英譯為英格蘭道明會神父所譯第二修訂版（1920 年起出版）。",
        "languages": ["en"],
        "sources": [SOURCE_ID],
        "unitization_zh": "一節（article）為一個單位（如 aquinas-st.2-2.q064.a02），內容依序為標題、反論（Objections）、反之（On the contrary）、正解（I answer that）與釋疑（Replies）；每題另有一個「引言」單位（.pr）。超過 9,000 字元的節依其自身結構（反論／正解／釋疑）切為數部分（.p01、.p02）。",
        "coverage": {"complete": True,
                     "scope_zh": f"第二集第二部第 23–27、30–33、40、57–66、68–79、101、104–105、109–110、122、141–142、146–150、153–154、157–158、161–162 題，共 {len(QUESTIONS)} 題、{n_articles} 節全文（含各題引言）",
                     "excluded_zh": "未收拉丁原文：可取得的拉丁數位文本（Corpus Thomisticum 及其轉載）授權不明或保留所有權利。其他未列入指派範圍的題目不在本作品範圍內。"},
        "translation_note_zh": "英譯為英格蘭道明會神父譯本（Benziger 第二修訂版，美國公有領域），經 Project Gutenberg 數位化；本作品無原文（拉丁文）層，主張抽取將以英譯為準。中文由整理者依英譯轉述。",
        "notes": [
            "Text: Project Gutenberg #18755 (ISO-8859-1), decoded as Latin-1; CRLF normalised.",
            "Cleaning: italic markers (_..._) removed; translator's footnotes '[*...]' removed from the running "
            f"text and stored in the segment's `notes` ({n_notes} footnotes); the e-text editor's bracketed "
            "corrections without asterisk are kept; whitespace normalised; paragraphs joined with newlines.",
            "Each article segment starts with the article title ('Whether ...?'); article numbering checked "
            "against the printed headings ('FIRST ARTICLE [II-II, Q. 64, Art. 1]') and against each question's "
            "announced article count.",
            "Articles longer than 9,000 characters were split at their own internal divisions: "
            + (", ".join(split_articles) if split_articles else "none") + ".",
            "Latin original not included (licence of available digital Latin texts unclear; see coverage).",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return [source], [(meta, segs)]


def _split_article(title: str, paras: list[str]) -> list[list[str]]:
    """objections + 'On the contrary' | 'I answer that' (+ continuation) | replies (further split if needed)."""
    i_answer = next((i for i, p in enumerate(paras) if p.startswith("I answer that")), None)
    i_reply = next((i for i, p in enumerate(paras) if p.startswith("Reply Obj")), None)
    if i_answer is None:
        groups = [paras]
    else:
        groups = [paras[:i_answer], paras[i_answer:i_reply] if i_reply else paras[i_answer:]]
        if i_reply is not None:
            groups.append(paras[i_reply:])
    groups[0] = [title] + groups[0]
    out = []
    from common import balanced_chunks
    for g in groups:
        if not g:
            continue
        if sum(len(p) for p in g) + len(g) > SPLIT_LIMIT:
            out += balanced_chunks(g, 6000)
        else:
            out.append(g)
    # merge very small neighbouring parts
    merged = []
    for g in out:
        if merged and sum(len(p) for p in merged[-1]) + sum(len(p) for p in g) < 6000:
            merged[-1] = merged[-1] + g
        else:
            merged.append(g)
    return merged
