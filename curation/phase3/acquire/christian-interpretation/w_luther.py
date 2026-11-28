"""Luther's Small Catechism: German text of the 3rd Wittenberg edition (1531) as printed in
P. Schaff, The Creeds of Christendom vol. III (CCEL ThML), aligned by section with the English
translation of the Triglot Concordia (Bente & Dau, 1921) as published on BookOfConcord.org."""

from __future__ import annotations

import html
import re

from boc_html import blocks
from common import (ACQUIRED_AT, ACQUIRED_BY, RETRIEVED_AT, SCRIPT, SYSTEM, TRADITION, balanced_chunks, read_bytes,
                    sha256_concat, sha256_file, ws)

CREEDS3 = "ccel/creeds3.xml"
SRC_DE = "ccel-schaff-creeds3-luther-sc-de"
SRC_EN = "boc-triglot-luther-sc-en"
BOC_PAGES = ["preface", "ten-commandments", "the-creed", "the-lords-prayer", "the-sacrament-of-holy-baptism",
             "how-christians-confess", "the-sacrament-of-the-altar", "daily-prayers", "table-of-duties"]


def _schaff_rows():
    s = read_bytes(CREEDS3).decode("utf-8")
    a = s.index("<div2 title=\"Luther's Small Catechism. A.D. 1529.\"")
    b = s.index("</div2>", a)
    d = s[a:b]
    rows = []
    # Schaff's parallel text is printed as one table per page; remember the table of each row so that
    # a sentence broken at a page break (last row of one table / first row of the next) can be re-joined
    for ti, table in enumerate(re.findall(r"<table\b[^>]*>(.*?)</table>", d, flags=re.S)):
        trs = re.findall(r"<tr\b[^>]*>(.*?)</tr>", table, flags=re.S)
        for ri, r in enumerate(trs):
            cells = re.findall(r"<(t[hd])\b[^>]*>(.*?)</t[hd]>", r, flags=re.S)
            left = cells[0][1]
            notes = [_clean(n) for n in re.findall(r"<note\b[^>]*>(.*?)</note>", left, flags=re.S)]
            rows.append((cells[0][0], _clean(re.sub(r"<note\b.*?</note>", "", left, flags=re.S)), notes,
                         ri == 0, ri == len(trs) - 1))
    return rows


def _clean(x: str) -> str:
    x = re.sub(r"<[^>]+>", "", x)
    return ws(html.unescape(x))


def _join_rows(sel) -> str:
    out = ""
    prev_last = False
    for _, t, _, first, last in sel:
        if not t:
            prev_last = last
            continue
        if not out:
            out = t
        elif prev_last and first and not re.search(r"[.!?:;][\])'\"’”]*$", out):
            out += " " + t          # sentence broken across a page (table) boundary
        else:
            out += "\n" + t
        prev_last = last
    return out


def _en_blocks(page: str) -> list[str]:
    out = []
    for tag, t in blocks(f"boc/sc-{page}.html"):
        if t.startswith("* "):      # the website's own footnote, not part of the Triglot text
            continue
        t = t.replace("*", "")      # markdown emphasis / footnote marks of the website
        t = re.sub(r"(?<![A-Za-z0-9])_([^_]+?)_(?![A-Za-z0-9])", r"\1", t)
        t = ws(re.sub(r"\s+([?.,;:!])", r"\1", t)) if "?*" in t else ws(t)
        out.append(t)
    return out


# (segment id suffix, label, label_zh, (german row range) or None, (page, english block range), group)
PLAN = [
    ("1.01", "I. The First Commandment", "第一部分 十誡・第一誡", (0, 8), ("ten-commandments", 0, 5), "1"),
    ("1.02", "I. The Second Commandment", "十誡・第二誡", (9, 12), ("ten-commandments", 6, 9), "1"),
    ("1.03", "I. The Third Commandment", "十誡・第三誡", (13, 17), ("ten-commandments", 10, 13), "1"),
    ("1.04", "I. The Fourth Commandment", "十誡・第四誡", (18, 21), ("ten-commandments", 14, 17), "1"),
    ("1.05", "I. The Fifth Commandment", "十誡・第五誡", (22, 25), ("ten-commandments", 18, 21), "1"),
    ("1.06", "I. The Sixth Commandment", "十誡・第六誡", (26, 29), ("ten-commandments", 22, 25), "1"),
    ("1.07", "I. The Seventh Commandment", "十誡・第七誡", (30, 34), ("ten-commandments", 26, 29), "1"),
    ("1.08", "I. The Eighth Commandment", "十誡・第八誡", (35, 38), ("ten-commandments", 30, 33), "1"),
    ("1.09", "I. The Ninth Commandment", "十誡・第九誡", (39, 42), ("ten-commandments", 34, 37), "1"),
    ("1.10", "I. The Tenth Commandment", "十誡・第十誡", (43, 47), ("ten-commandments", 38, 41), "1"),
    ("1.11", "I. Conclusion of the Commandments", "十誡・結語（神對這些誡命說什麼）", (48, 52), ("ten-commandments", 42, 45), "1"),
    ("2.1", "II. The Creed, First Article (Creation)", "第二部分 信經・第一條（創造）", (53, 60), ("the-creed", 0, 6), "2"),
    ("2.2", "II. The Creed, Second Article (Redemption)", "信經・第二條（救贖）", (61, 66), ("the-creed", 7, 11), "2"),
    ("2.3", "II. The Creed, Third Article (Sanctification)", "信經・第三條（成聖）", (67, 71), ("the-creed", 12, 16), "2"),
    ("3.0", "III. The Lord's Prayer, Introduction", "第三部分 主禱文・引言", (72, 78), ("the-lords-prayer", 0, 5), "3"),
    ("3.1", "III. The Lord's Prayer, First Petition", "主禱文・第一祈求", (79, 84), ("the-lords-prayer", 6, 11), "3"),
    ("3.2", "III. The Lord's Prayer, Second Petition", "主禱文・第二祈求", (85, 90), ("the-lords-prayer", 12, 17), "3"),
    ("3.3", "III. The Lord's Prayer, Third Petition", "主禱文・第三祈求", (91, 96), ("the-lords-prayer", 18, 23), "3"),
    ("3.4", "III. The Lord's Prayer, Fourth Petition", "主禱文・第四祈求", (97, 103), ("the-lords-prayer", 24, 29), "3"),
    ("3.5", "III. The Lord's Prayer, Fifth Petition", "主禱文・第五祈求", (104, 107), ("the-lords-prayer", 30, 33), "3"),
    ("3.6", "III. The Lord's Prayer, Sixth Petition", "主禱文・第六祈求", (108, 112), ("the-lords-prayer", 34, 37), "3"),
    ("3.7", "III. The Lord's Prayer, Seventh Petition", "主禱文・第七祈求", (113, 116), ("the-lords-prayer", 38, 41), "3"),
    ("3.8", "III. The Lord's Prayer, Conclusion (Amen)", "主禱文・結語（阿們）", (117, 119), ("the-lords-prayer", 42, 45), "3"),
    ("4.1", "IV. Baptism, First (What is Baptism?)", "第四部分 聖洗禮・第一", (120, 128), ("the-sacrament-of-holy-baptism", 0, 6), "4"),
    ("4.2", "IV. Baptism, Second (What does Baptism give?)", "聖洗禮・第二", (129, 135), ("the-sacrament-of-holy-baptism", 7, 11), "4"),
    ("4.3", "IV. Baptism, Third (How can water do such things?)", "聖洗禮・第三", (136, 139), ("the-sacrament-of-holy-baptism", 12, 14), "4"),
    ("4.4", "IV. Baptism, Fourth (What does baptizing signify?)", "聖洗禮・第四", (140, 146), ("the-sacrament-of-holy-baptism", 15, 19), "4"),
    ("conf", "How the unlearned should be taught to confess", "如何教導單純的人認罪（告解）", (147, 173), ("how-christians-confess", 0, 23), "conf"),
    ("5.1", "V. The Sacrament of the Altar, First (What is it? Where written?)", "第五部分 聖壇聖禮・第一", (174, 182), ("the-sacrament-of-the-altar", 0, 5), "5"),
    ("5.2", "V. The Sacrament of the Altar, Second (Benefit)", "聖壇聖禮・第二（益處）", (183, 184), ("the-sacrament-of-the-altar", 6, 7), "5"),
    ("5.3", "V. The Sacrament of the Altar, Third (How can eating do such things?)", "聖壇聖禮・第三", (185, 187), ("the-sacrament-of-the-altar", 8, 9), "5"),
    ("5.4", "V. The Sacrament of the Altar, Fourth (Who receives it worthily?)", "聖壇聖禮・第四（誰配領受）", (188, 189), ("the-sacrament-of-the-altar", 10, 11), "5"),
    ("prayers.1", "Morning Prayer", "每日祈禱・晨禱", None, ("daily-prayers", 0, 7), "prayers"),
    ("prayers.2", "Evening Prayer", "每日祈禱・晚禱", None, ("daily-prayers", 8, 13), "prayers"),
    ("prayers.3", "Asking a Blessing (before meals)", "飯前謝恩祈禱", None, ("daily-prayers", 14, 20), "prayers"),
    ("prayers.4", "Returning Thanks (after meals)", "飯後感恩祈禱", None, ("daily-prayers", 21, 25), "prayers"),
    ("duties.01", "Table of Duties: Bishops, Pastors, and Preachers", "職分表・監督、牧師與傳道人", None, ("table-of-duties", 0, 3), "duties"),
    ("duties.02", "Table of Duties: What the Hearers Owe to Their Pastors", "職分表・聽眾對牧者的本分", None, ("table-of-duties", 4, 5), "duties"),
    ("duties.03", "Table of Duties: Civil Government", "職分表・論政府", None, ("table-of-duties", 6, 7), "duties"),
    ("duties.04", "Table of Duties: What Subjects Owe to the Magistrates", "職分表・百姓對官長的本分", None, ("table-of-duties", 8, 9), "duties"),
    ("duties.05", "Table of Duties: Husbands", "職分表・丈夫", None, ("table-of-duties", 10, 11), "duties"),
    ("duties.06", "Table of Duties: Wives", "職分表・妻子", None, ("table-of-duties", 12, 13), "duties"),
    ("duties.07", "Table of Duties: Parents", "職分表・父母", None, ("table-of-duties", 14, 15), "duties"),
    ("duties.08", "Table of Duties: Children", "職分表・兒女", None, ("table-of-duties", 16, 17), "duties"),
    ("duties.09", "Table of Duties: Servants, Hired Men, and Laborers", "職分表・僕婢、僱工與勞動者", None, ("table-of-duties", 18, 19), "duties"),
    ("duties.10", "Table of Duties: Masters and Mistresses", "職分表・主人與主母", None, ("table-of-duties", 20, 21), "duties"),
    ("duties.11", "Table of Duties: Young Persons in General", "職分表・一般年輕人", None, ("table-of-duties", 22, 23), "duties"),
    ("duties.12", "Table of Duties: Widows", "職分表・寡婦", None, ("table-of-duties", 24, 25), "duties"),
    ("duties.13", "Table of Duties: For All in Common", "職分表・眾人共同的本分", None, ("table-of-duties", 26, 29), "duties"),
]

# first German row / English block of each planned segment must start with these strings
CHECK_DE = {"1.01": "Dr. Martin Luther", "1.11": "Was saget nun Gott", "2.1": "(Das Zweite Hauptstück.)",
            "3.0": "(Das Dritte Hauptstück.)", "3.8": "Amen.", "4.1": "(Das vierte Hauptstück.)",
            "conf": "Wie man die Einfältigen", "5.1": "(Das Fünfte Hauptstück.)", "5.4": "Wer empfähet"}
CHECK_EN = {"1.01": "The Ten Commandments", "1.11": "What Does God Say", "2.1": "II. The Creed",
            "3.8": "Conclusion", "conf": "How Christians should be taught", "5.4": "Who, then, receives",
            "prayers.3": "How the Head of the Family", "duties.13": "For All in Common."}

GROUP_CTX = {"1": "I. The Ten Commandments", "2": "II. The Creed", "3": "III. The Lord's Prayer",
             "4": "IV. The Sacrament of Holy Baptism", "conf": "Confession", "5": "V. The Sacrament of the Altar",
             "prayers": "Daily Prayers", "duties": "Table of Duties", "pref": "Preface"}


def build():
    rows = _schaff_rows()
    if len(rows) != 190:
        raise SystemExit(f"Luther: expected 190 German table rows, got {len(rows)}")
    en = {p: _en_blocks(p) for p in BOC_PAGES}
    segs = []
    # preface (English only)
    pre = en["preface"]
    for k, chunk in enumerate(balanced_chunks(pre, 5000), 1):
        segs.append(_seg(f"pref.p{k:02d}", f"Luther's Preface to the Small Catechism (part {k})",
                         f"《小教理問答》路德序言（第 {k} 部分）", None, "\n".join(chunk), "pref", []))
    for sid, label, label_zh, de_rng, (page, e0, e1), grp in PLAN:
        de_txt, de_notes = None, []
        if de_rng:
            sel = rows[de_rng[0]:de_rng[1] + 1]
            if sid in CHECK_DE and not sel[0][1].startswith(CHECK_DE[sid]):
                raise SystemExit(f"Luther: German rows for {sid} start with {sel[0][1][:40]!r}")
            de_txt = _join_rows(sel)
            for _, _, ns, _, _ in sel:
                de_notes += ns
        eb = en[page][e0:e1 + 1]
        if sid in CHECK_EN and not eb[0].startswith(CHECK_EN[sid]):
            raise SystemExit(f"Luther: English blocks for {sid} start with {eb[0][:40]!r}")
        segs.append(_seg(sid, label, label_zh, de_txt, "\n".join(eb), grp,
                         [f"Schaff's note on the German text: {n}" for n in de_notes]))
    # every English block used exactly once
    used = {p: set() for p in BOC_PAGES}
    for _, _, _, _, (page, e0, e1), _ in PLAN:
        used[page] |= set(range(e0, e1 + 1))
    for p in BOC_PAGES:
        if p == "preface":
            continue
        missing = sorted(set(range(len(en[p]))) - used[p])
        if missing:
            raise SystemExit(f"Luther: English blocks not assigned on {p}: {missing}")
    de_used = set()
    for _, _, _, de_rng, _, _ in PLAN:
        if de_rng:
            de_used |= set(range(de_rng[0], de_rng[1] + 1))
    if de_used != set(range(len(rows))):
        raise SystemExit(f"Luther: German rows not assigned: {sorted(set(range(len(rows))) - de_used)}")

    boc_files = [f"boc/sc-{p}.html" for p in BOC_PAGES]
    sources = [
        {
            "id": SRC_DE,
            "title": "Luther's Small Catechism, German text (Wittenberg 1531, ed. Schneider 1853), in Philip "
                     "Schaff, The Creeds of Christendom, vol. III — CCEL ThML edition creeds3",
            "urls": ["https://ccel.org/ccel/schaff/creeds3", "https://ccel.org/ccel/s/schaff/creeds3.xml",
                     "https://ccel.org/ccel/schaff/creeds3.iii.iii.html"],
            "retrieved_at": RETRIEVED_AT,
            "version": "CCEL ThML creeds3.xml",
            "sha256": {"creeds3.xml": sha256_file(CREEDS3)},
            "edition": "Philip Schaff, The Creeds of Christendom, vol. III (New York: Harper, 1877; CCEL from the "
                       "1889 printing/Baker reprint), pp. 74–92: 'The German text is taken from the third edition, "
                       "which appeared in Wittenberg, 1531, and was accurately republished by Dr. Schneider, "
                       "Berlin, 1853. The orthography is modernized, and some words ... are inserted in "
                       "parentheses from the later edition.'",
            "translator": None, "language": "de",
"license": "Underlying text public domain in the US (published 1877); CCEL edition: 'These books may be used for "
                       "personal, educational, or non-profit purposes. Contact us for permission to republish CCEL works or "
                       "to use them commercially.' (CCEL Copyright Policy); book page DC.Rights: 'Public Domain'",
            "license_url": "https://ccel.org/about/copyright.html",
            "redistributable": "non_commercial",
            "attribution": "Christian Classics Ethereal Library (CCEL); Philip Schaff (ed.)",
            "notes": ["Only the German (left) column of Schaff's parallel German–English table is used; Schaff's "
                      "own English (right column) is not used.",
                      "Schaff prints Parts I–V and the form of confession only (no preface, daily prayers or "
                      "table of duties)."],
        },
        {
            "id": SRC_EN,
            "title": "The Small Catechism, English translation of the Triglot Concordia (F. Bente and W. H. T. Dau, "
                     "1921) — BookOfConcord.org",
            "urls": [f"https://bookofconcord.org/small-catechism/{p}/" for p in BOC_PAGES]
                    + ["https://bookofconcord.org/about-the-translation/", "https://bookofconcord.org/copyright/"],
            "retrieved_at": RETRIEVED_AT,
            "version": "bookofconcord.org pages as retrieved 2026-11-19",
            "sha256": {"concatenation of the 9 HTML pages in the order of `urls`": sha256_concat(boc_files)},
            "edition": "Triglot Concordia: The Symbolical Books of the Ev. Lutheran Church, German-Latin-English "
                       "(St. Louis: Concordia Publishing House, 1921), pp. 533–559",
            "translator": "F. Bente and W. H. T. Dau",
            "language": "en",
            "license": "Public domain ('These texts are in the public domain and may be freely copied.' — "
                       "BookOfConcord.org, About the Translation / Copyright notices)",
            "license_url": "https://bookofconcord.org/copyright/",
            "redistributable": "yes",
            "attribution": "BookOfConcord.org; Triglot Concordia (Concordia Publishing House, 1921)",
            "notes": ["The site states that its texts are from the Triglot Concordia (1921). The site's 'Christian "
                      "Questions and their Answers' page is a different, modern-English text (the questions "
                      "first appeared in 1551) and is not used.",
                      "Square brackets are the Triglot's own ('Whatever in the texts of the Triglot is included "
                      "in brackets does not belong to the text proper' — Bente's preface) and are kept."],
        },
    ]
    meta = {
        "id": "luther-small-catechism",
        "title_zh": "路德小教理問答",
        "title_orig": "Enchiridion. Der Kleine Katechismus",
        "title_en": "Luther's Small Catechism",
        "collection": "book-of-concord",
        "tradition": TRADITION, "system": SYSTEM,
        "layer": "tradition_commentary", "genre": "catechism",
        "commentary_on": None,
        "interpreter": "luther-sc",
        "authority_zh": "馬丁・路德為家長與牧者編寫的基礎教理手冊；收入 1580 年《協同書》，為路德宗正式信條之一，至今仍是路德宗堅信禮教導的核心文本。",
        "date_zh": "1529 年初版（先為掛圖，後成書）；德文據 1531 年威登堡第三版（Schneider 1853 年重印、Schaff 現代化拼寫）；英譯為 1921 年《三語協同書》（Triglot Concordia）。",
        "languages": ["de", "en"],
        "sources": [SRC_DE, SRC_EN],
        "unitization_zh": "依原書結構切分：十誡每一誡一個單位（含「這是什麼意思？」的解釋）與十誡結語；信經每一條、主禱文引言、每一祈求與結語、洗禮四問、認罪、聖餐四問各一個單位；另含路德序言（分為數段）、晨禱、晚禱、飯前與飯後祈禱，以及「職分表」每一身分一個單位。",
        "coverage": {"complete": True,
                     "scope_zh": "全書：序言、五個主要部分（十誡、信經、主禱文、洗禮、聖餐）、認罪、每日祈禱與職分表",
                     "excluded_zh": "德文原文只涵蓋 Schaff 所收的五個主要部分與認罪；序言、每日祈禱與職分表沒有可用的公有領域德文數位本（亂碼 OCR 不可用），這些單位只有英譯。「基督徒問答」（Christian Questions，1551 年後才附入）不屬於 1529 年本，未收。"},
        "translation_note_zh": "德文為 1531 年本（Schaff 現代化拼寫），英譯（Triglot 1921）譯自 1580 年《協同書》德文本，兩者間有少數版本差異（如第四誡的應許句、認罪部分「什麼是認罪？」一問僅見於英譯）。中文由整理者依原文與英譯轉述。",
        "notes": [
            "German: left column of Schaff's parallel table (CCEL ThML); markup removed; Schaff's footnotes removed "
            "from the text and kept in the segment `notes`; table rows joined with newlines, except that a "
            "sentence split across two rows at a page break is re-joined with a space. The CCEL transcription "
            "contains some OCR-type misreadings that are kept verbatim (e.g. 'fondern' for 'sondern', 'unfers', "
            "'fie', 'daß mir' for 'daß wir', 'Gobot').",
            "English: BookOfConcord.org HTML; markup removed; the Triglot's marginal paragraph numbers (rendered "
            "as anchor spans) removed; website emphasis marks ('*', '**', '_..._') and the website's own footnote "
            "on the confession questions removed; whitespace normalised; blocks joined with newlines.",
            "Alignment is by section; German (1531) and English (Triglot, from the 1580 German) are different "
            "recensions, so wording differs in places.",
        ],
        "acquired_by": ACQUIRED_BY, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return sources, [(meta, segs)]


def _seg(sid, label, label_zh, de_txt, en_txt, grp, notes):
    texts = []
    if de_txt:
        texts.append({"role": "original", "lang": "de", "source_id": SRC_DE, "text": de_txt})
    texts.append({"role": "translation", "lang": "en", "source_id": SRC_EN, "text": en_txt})
    seg = {
        "id": f"luther-sc.{sid}", "work": "luther-small-catechism",
        "label": f"Luther's Small Catechism, {label}",
        "label_zh": f"《路德小教理問答》{label_zh}",
        "tradition": TRADITION, "system": SYSTEM,
        "locators": {"conventional": f"SC {label}"},
        "group": f"luther-sc.{grp}",
        "context": ["Luther's Small Catechism", GROUP_CTX[grp]],
        "texts": texts,
    }
    if notes:
        seg["notes"] = notes
    return seg
