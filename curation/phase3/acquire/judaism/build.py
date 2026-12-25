"""Build the `judaism` group corpus (World Moral Code, phase 3) from cached Sefaria downloads.

Deterministic: reads only .cache/sources/judaism/ (run fetch.py first) and writes
  data/corpus/sources/<id>.json, data/corpus/works/<work>.json, data/corpus/segments/<work>.json
for the works avot, mt-deot, mt-teshuvah, mt-matnot-aniyim, sefer-hamitzvot.

Run from the repository root:
    python3 -I curation/phase3/acquire/judaism/fetch.py
    python3 -I curation/phase3/acquire/judaism/build.py
"""

from __future__ import annotations

import collections
import hashlib
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import write_source, write_work  # noqa: E402

import fetch as F  # noqa: E402

RETRIEVED = "2026-11-19"
ACQUIRED = {"acquired_by": "agent:claude-opus-5-5", "acquired_at": "2026-11-19",
            "script": "curation/phase3/acquire/judaism/build.py"}
TRADITION = "judaism"
SYSTEM = "judaism"
BRANCH = "rabbinic-judaism"

# The only complete English translation of Sefer HaMitzvot on Sefaria (Nataf, 2021) carries
# licence "unknown" there.  It is included and flagged `redistributable: "unclear"`; set this to
# False to build Sefer HaMitzvot from the public-domain Hebrew alone.
INCLUDE_UNCLEAR_LICENCE = False

SEFARIA_LICENCE_DOC = "https://developers.sefaria.org/docs/usage-of-our-name-and-logo"
SEFARIA_LICENCE_QUOTE = ('Sefaria, "Copyright and Data Use": "Each version of a text has its own license." '
                         '"Texts with no noted license have not yet had their copyright status verified by Sefaria."')


# ------------------------------------------------------------------ cleaning
VOID = {"br", "img", "hr", "wbr"}


class _Cleaner(HTMLParser):
    """Strip Sefaria markup.  Footnotes (<sup class="footnote-marker"> + <i class="footnote">,
    which may contain nested <i>) are removed from the running text and returned separately."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[list] = []
        self.main: list[str] = []
        self.notes: list[list[str]] = []
        self.markers: list[list[str]] = []
        self.tags: collections.Counter = collections.Counter()

    def _emit(self, s: str) -> None:
        kinds = {k for _, k in self.stack if k}
        if "marker" in kinds:
            self.markers[-1].append(s)
        elif "note" in kinds:
            self.notes[-1].append(s)
        else:
            self.main.append(s)

    def handle_starttag(self, tag, attrs):
        cls = (dict(attrs).get("class") or "").split()
        self.tags[tag + ("." + ".".join(cls) if cls else "")] += 1
        if tag in VOID:
            self._emit(" ")
            return
        kind = None
        if tag == "sup" and "footnote-marker" in cls:
            kind = "marker"
            self.markers.append([])
        elif tag == "i" and "footnote" in cls:
            kind = "note"
            self.notes.append([])
        self.stack.append([tag, kind])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return
        self.tags["stray-end:" + tag] += 1

    def handle_data(self, data):
        self._emit(data)


_WS = re.compile(r"\s+")


def tidy(s: str) -> str:
    """Unicode NFC (canonical reordering of Hebrew points only) + whitespace collapse."""
    return _WS.sub(" ", unicodedata.normalize("NFC", s)).strip()


STATS: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)


def clean(raw: str, stat_key: str) -> tuple[str, list[str]]:
    p = _Cleaner()
    p.feed(raw)
    p.close()
    if p.stack:
        STATS[stat_key]["unclosed-tags"] += 1
    text = tidy("".join(p.main))
    notes = [tidy("".join(n)) for n in p.notes]
    notes = [n for n in notes if n]
    st = STATS[stat_key]
    for k, v in p.tags.items():
        st["tag:" + k] += v
    st["footnotes"] += len(notes)
    st["footnote-markers"] += len(p.markers)
    if len(p.markers) != len(p.notes):
        st["marker-note-mismatch"] += 1
    return text, notes


# ------------------------------------------------------------------ loading
def load_version(tref: str, lang: str, vt: str) -> tuple[list, dict, Path]:
    path = F.text_path(tref, lang, vt)
    if not path.exists():
        raise SystemExit(f"missing cache file {path}; run fetch.py first")
    d = json.loads(path.read_text(encoding="utf-8"))
    vs = d["versions"]
    assert len(vs) == 1 and vs[0]["versionTitle"] == vt, (path, [v["versionTitle"] for v in vs])
    return vs[0]["text"], vs[0], path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def listed_licence(index: str, vt: str, lang: str) -> dict:
    """The version record as listed by /api/texts/versions/<index> (licence as stated by Sefaria)."""
    for v in json.loads(F.versions_path(index).read_text(encoding="utf-8")):
        if v["versionTitle"] == vt and v["language"] == lang:
            return v
    raise SystemExit(f"version {vt!r} not listed for {index}")


# ------------------------------------------------------------------ sources
REDIST = {"Public Domain": "yes", "CC0": "yes", "CC-BY": "yes", "CC-BY-SA": "yes",
          "CC-BY-NC": "non_commercial", "unknown": "unclear"}
LICENCE_TEXT = {"Public Domain": "Public domain (as stated by Sefaria)",
                "CC0": "CC0 (as stated by Sefaria)",
                "CC-BY": "CC BY (as stated by Sefaria; licence version not given)",
                "CC-BY-NC": "CC BY-NC (as stated by Sefaria; licence version not given)",
                "unknown": "unknown — Sefaria lists no licence (copyright status not verified by Sefaria)"}


class SourceBook:
    """Collects, per source id, the files used and the licence actually stated in them."""

    def __init__(self) -> None:
        self.files: dict[str, dict[str, str]] = collections.defaultdict(dict)
        self.urls: dict[str, list[str]] = collections.defaultdict(list)
        self.licence: dict[str, set] = collections.defaultdict(set)
        self.version_source: dict[str, set] = collections.defaultdict(set)

    def use(self, sid: str, index: str, tref: str, lang: str, vt: str):
        text, vrec, path = load_version(tref, lang, vt)
        listed = listed_licence(index, vt, lang)
        assert listed["license"] == vrec["license"], (sid, listed["license"], vrec["license"])
        self.files[sid][path.name] = sha(path)
        for u in (F.text_url(tref, lang, vt), F.versions_url(index)):
            if u not in self.urls[sid]:
                self.urls[sid].append(u)
        self.licence[sid].add(vrec["license"])
        if vrec.get("versionSource", "").startswith("http"):
            self.version_source[sid].add(vrec["versionSource"])
        return text

    def record(self, sid: str, **kw) -> dict:
        (lic,) = self.licence[sid]
        urls = list(self.urls[sid]) + sorted(self.version_source[sid] - set(self.urls[sid]))
        rec = {"id": sid, "title": kw.pop("title"), "urls": urls, "retrieved_at": RETRIEVED,
               "version": kw.pop("version"),
               "sha256": dict(sorted(self.files[sid].items())),
               "edition": kw.pop("edition"), "translator": kw.pop("translator", None),
               "language": kw.pop("language"),
               "license": LICENCE_TEXT[lic] if lic in LICENCE_TEXT else lic,
               "license_url": self.urls[sid][1],
               "redistributable": REDIST[lic], "attribution": kw.pop("attribution"),
               "notes": [f"Licence field of this Sefaria version: {lic!r} (from {self.urls[sid][1]}).",
                         SEFARIA_LICENCE_QUOTE + f" ({SEFARIA_LICENCE_DOC})",
                         "sha256 = hash of each cached Sefaria API v3 response file (default return format, "
                         "raw markup) as stored under .cache/sources/judaism/.",
                         "Sefaria does not expose a revision id for text versions; the retrieval date and the "
                         "file hashes identify the state used."] + kw.pop("notes", [])}
        assert not kw, kw
        return rec


# ------------------------------------------------------------------ helpers
def seg_base(sid: str, work: str, label: str, label_zh: str, locators: dict, group: str,
             context: list[str]) -> dict:
    return {"id": sid, "work": work, "label": label, "label_zh": label_zh, "tradition": TRADITION,
            "system": SYSTEM, "locators": locators, "group": group, "context": context}


def footnote_block(interp: str, sid: str, notes: list[str]) -> dict:
    return {"interpreter_ref": interp, "source_id": sid, "lang": "en", "blocks": notes,
            "layer": "translation",
            "note": "Translator's footnotes printed with this English translation on Sefaria; removed from "
                    "the running translation text and kept here verbatim (markup stripped)."}


def same_shape(a: list, b: list) -> bool:
    return len(a) == len(b) and all(len(x) == len(y) for x, y in zip(a, b))


COMMON_CLEANING = [
    "Cleaning (all texts): HTML markup stripped with tag contents kept (<i>, <b>, <span>, <small>, <sup> "
    "without footnote class); <br> replaced by a space; HTML character references decoded; Unicode NFC "
    "applied (for vocalised Hebrew this only reorders vowel points into canonical order — no character is "
    "added or removed); runs of whitespace collapsed to one space and trimmed. Nothing else was changed: no "
    "spelling, punctuation or bracket was corrected or removed.",
    "Footnotes (<sup class=\"footnote-marker\"> + <i class=\"footnote\">, which can contain nested tags) were "
    "parsed with a nesting-aware HTML parser: the marker is dropped and the note text is moved out of the "
    "running text into the segment's `commentaries` (layer `translation`).",
]


# ------------------------------------------------------------------ avot
def build_avot(book: SourceBook) -> tuple[dict, list[dict]]:
    idx = "Pirkei Avot"
    he = book.use("sef-he-avot-torat-emet", idx, idx, "he", "Torat Emet 357")
    en = book.use("sef-en-avot-kulp", idx, idx, "en", "Mishnah Yomit by Dr. Joshua Kulp")
    assert same_shape(he, en) and [len(c) for c in he] == [18, 16, 18, 22, 23, 11], [len(c) for c in he]
    segs = []
    for c, (hc, ec) in enumerate(zip(he, en), 1):
        for m, (hu, eu) in enumerate(zip(hc, ec), 1):
            ht, hn = clean(hu, "avot.he")
            et, en_notes = clean(eu, "avot.en")
            assert ht and et and not hn and not en_notes, (c, m)
            kt = c == 6
            s = seg_base(f"avot.{c}.{m:02d}", "avot",
                         f"Pirkei Avot {c}:{m}" + (" (Kinyan Torah, baraita)" if kt else ""),
                         f"《先賢篇》{c}:{m}" + ("（第六章〈獲得妥拉〉，後加的 baraita）" if kt else ""),
                         {"conventional": f"Avot {c}:{m}", "sefaria": f"Pirkei Avot {c}:{m}"},
                         f"avot.{c}",
                         ["Mishnah", "Seder Nezikin", "Pirkei Avot (Avot)",
                          "Chapter 6 — Kinyan Torah (later baraita appended to the tractate)" if kt
                          else f"Chapter {c}"])
            s["line_meta"] = {"o": {"role": "original", "lang": "he", "source_id": "sef-he-avot-torat-emet"},
                              "en": {"role": "translation", "lang": "en", "source_id": "sef-en-avot-kulp"}}
            s["lines"] = [{"ref": f"Pirkei Avot {c}:{m}", "o": ht, "en": et}]
            if kt:
                s["notes"] = ["Chapter 6 (Kinyan Torah, 'Acquisition of Torah') is a baraita added to the tractate "
                              "later; it is not part of the Mishnah proper. It opens with 'The sages taught in the "
                              "language of the Mishnah' (6:1)."]
            if (c, m) == (6, 11):
                s.setdefault("notes", []).append(
                    "6:11 ends with the saying of R. Hananiah ben Akashya ('It pleased the Holy Blessed One to "
                    "grant merit to Israel…'), printed after a line break in both versions; it is customarily "
                    "recited at the end of each chapter of Avot.")
            segs.append(s)
    meta = {
        "id": "avot", "title_zh": "《先賢篇》（《密西拿・阿伯特》，Pirkei Avot）",
        "title_orig": "מסכת אבות (פרקי אבות)", "title_en": "Pirkei Avot (Ethics of the Fathers)",
        "collection": "mishnah", "tradition": TRADITION, "system": SYSTEM, "branch": BRANCH,
        "layer": "primary_text", "genre": "wisdom",
        "authority_zh": "《密西拿》〈損害部〉（Seder Nezikin）中的一篇；拉比猶太教視《密西拿》為口傳妥拉的權威文本。"
                        "全篇幾乎不含律法，而是歷代賢哲的倫理與處世格言。第 6 章〈獲得妥拉〉（Kinyan Torah）是後來附入的 "
                        "baraita，不屬於《密西拿》本文，但傳統上與前五章一同研讀誦讀。",
        "date_zh": "《密西拿》約於西元 200 年前後於以色列地編定（Sefaria 標示 190–230 年）；第 6 章成文較晚。",
        "languages": ["he", "en"], "sources": ["sef-he-avot-torat-emet", "sef-en-avot-kulp"],
        "unitization_zh": "一則 mishnah（條目）一個單位，章與則的編號依 Sefaria 所用的通行編號（第 1–6 章，共 108 則；"
                          "各版本分則略有出入，如祈禱書本）。"
                          "第 6 章（〈獲得妥拉〉，後加的 baraita）照收，並在 label、context 與 notes 中標明。",
        "coverage": {"complete": True, "scope_zh": "全部 6 章 108 則（第 1–5 章 97 則＋第 6 章 baraita 11 則）",
                     "excluded_zh": None},
        "translation_note_zh": "希伯來原文為 Sefaria 的 Torat Emet 357 版（公有領域）；英譯為 Joshua Kulp《Mishnah Yomit》"
                               "（Sefaria 標示 CC BY）。中文由整理者依希伯來文與英譯轉述。",
        "notes": [
            "Branch: rabbinic-judaism (registry entity); comparison system: judaism.",
            "Hebrew: Sefaria version 'Torat Emet 357' (language he; licence 'Public Domain'; versionSource "
            "http://www.toratemetfreeware.com/index.html?downloads). Vocalised (nikkud).",
            "English: Sefaria version 'Mishnah Yomit by Dr. Joshua Kulp' (licence 'CC-BY'; versionSource "
            "http://learn.conservativeyeshiva.org/mishnah/). Kulp's bracketed insertions and verse references are "
            "part of the published translation and kept.",
            "The Hebrew prints biblical references in parentheses, e.g. (זכריה ח) or (שם) 'ibid.' — insertions of "
            "the edition, not part of the Mishnah text; kept as printed (70 occurrences). One further parenthesis, "
            "(בֶּן נְבָט) inside the verse quoted in 5:18, is the edition's own bracketing and is also kept.",
            "Other English versions compared and not used: Gorfinkle 1913 (public domain, but on Sefaria only 4 "
            "mishnayot of ch. 4), Sefaria Community Translation (CC0, lacks most of ch. 1–2), Open Mishnah "
            "(CC BY-SA, incomplete), Shraga Silverstein (CC BY, interleaved with Bartenura's commentary in "
            "brackets).",
        ] + COMMON_CLEANING,
        **ACQUIRED,
    }
    return meta, segs


# ------------------------------------------------------------------ Mishneh Torah
MT = {
    "mt-deot": dict(index="Mishneh Torah, Human Dispositions", short="Hilchot De'ot", zh="品性律",
                    book="Sefer HaMadda (Book of Knowledge)", shape=[7, 7, 3, 23, 13, 10, 8], pad=1,
                    en="hyamson"),
    "mt-teshuvah": dict(index="Mishneh Torah, Repentance", short="Hilchot Teshuvah", zh="悔改律",
                        book="Sefer HaMadda (Book of Knowledge)", shape=[4, 11, 14, 6, 5, 5, 8, 8, 2, 6], pad=2,
                        en="hyamson"),
    "mt-matnot-aniyim": dict(index="Mishneh Torah, Gifts to the Poor", short="Hilchot Matnot Aniyim", zh="濟貧律",
                             book="Sefer Zeraim (Book of Agriculture)",
                             shape=[15, 20, 23, 27, 27, 17, 15, 18, 19, 19], pad=2, en="meszler"),
}
EN_MT = {
    "hyamson": dict(sid="sef-en-mt-hyamson", vt=F.HYAMSON, interp="moses-hyamson"),
    "meszler": dict(sid="sef-en-mt-meszler", vt=F.MESZLER, interp="joseph-meszler"),
}


def build_mt(book: SourceBook, wid: str) -> tuple[dict, list[dict]]:
    cfg = MT[wid]
    enc = EN_MT[cfg["en"]]
    idx = cfg["index"]
    he = book.use("sef-he-mt-torat-emet", idx, idx, "he", "Torat Emet 363")
    en = book.use(enc["sid"], idx, idx, "en", enc["vt"])
    assert [len(c) for c in he] == cfg["shape"], (wid, [len(c) for c in he])
    extra_en = []
    if wid == "mt-teshuvah":
        # Hyamson prints the colophon of Sefer HaMadda as 10:7; the Hebrew edition has no 10:7.
        assert [len(c) for c in en] == cfg["shape"][:-1] + [7]
        assert en[9][6].startswith("<small>The first book is completed"), en[9][6][:60]
        extra_en = [(10, 7, en[9][6])]
        en = en[:9] + [en[9][:6]]
    assert same_shape(he, en), wid
    segs = []
    nfoot = 0
    ch_fmt = "{:0%dd}" % cfg["pad"]
    for c, (hc, ec) in enumerate(zip(he, en), 1):
        for h, (hu, eu) in enumerate(zip(hc, ec), 1):
            ht, hn = clean(hu, f"{wid}.he")
            et, notes = clean(eu, f"{wid}.en")
            assert ht and et and not hn, (wid, c, h)
            s = seg_base(f"{wid}.{ch_fmt.format(c)}.{h:02d}", wid,
                         f"Mishneh Torah, {cfg['short']} {c}:{h}",
                         f"《密西拿妥拉》〈{cfg['zh']}〉{c}:{h}",
                         {"conventional": f"{cfg['short']} {c}:{h}", "sefaria": f"{idx} {c}:{h}"},
                         f"{wid}.{ch_fmt.format(c)}",
                         ["Mishneh Torah", cfg["book"], cfg["short"], f"Chapter {c}"])
            s["line_meta"] = {"o": {"role": "original", "lang": "he", "source_id": "sef-he-mt-torat-emet"},
                              "en": {"role": "translation", "lang": "en", "source_id": enc["sid"]}}
            s["lines"] = [{"ref": f"{idx} {c}:{h}", "o": ht, "en": et}]
            if notes:
                nfoot += len(notes)
                s["commentaries"] = [footnote_block(enc["interp"], enc["sid"], notes)]
            segs.append(s)
    for c, h, eu in extra_en:
        et, notes = clean(eu, f"{wid}.en")
        assert et and not notes
        s = seg_base(f"{wid}.{ch_fmt.format(c)}.{h:02d}", wid,
                     f"Mishneh Torah, {cfg['short']} {c}:{h} (colophon of Sefer HaMadda; translation only)",
                     f"《密西拿妥拉》〈{cfg['zh']}〉{c}:{h}（《知識之書》卷末題記，僅英譯）",
                     {"conventional": f"{cfg['short']} {c}:{h} (colophon)", "sefaria": f"{idx} {c}:{h}"},
                     f"{wid}.{ch_fmt.format(c)}",
                     ["Mishneh Torah", cfg["book"], cfg["short"], f"Chapter {c}", "Colophon"])
        s["line_meta"] = {"en": {"role": "translation", "lang": "en", "source_id": enc["sid"]}}
        s["lines"] = [{"ref": f"{idx} {c}:{h}", "en": et}]
        s["notes"] = ["Colophon closing Sefer HaMadda (the first book of the Mishneh Torah), present only in "
                      "Hyamson's translation (edited from the Bodleian manuscript); the Torat Emet Hebrew has no "
                      "10:7. Not a halakhah."]
        segs.append(s)
    total = sum(cfg["shape"])
    if wid == "mt-matnot-aniyim":
        en_note = ("English: Sefaria version 'Gifts for the Poor, Trans. by Joseph B. Meszler, Williamsburg, "
                   "Virginia, 2003' (licence 'CC-BY'; versionSource rabbimeszler.com PDF). Meszler's italics mark "
                   "biblical quotations; bracketed words are his insertions. His footnotes "
                   f"({nfoot}) are kept as commentaries (interpreter 'joseph-meszler').")
        others = ("Other English versions compared and not used: Touger (Moznaim; CC BY-NC, complete — lower "
                  "licence preference), Sefaria Community Translation (CC0, covers only parts of ch. 1, 7–10), "
                  "Birnbaum 1967 (licence 'unknown').")
        tnote = ("希伯來原文為 Sefaria 的 Torat Emet 363 版（公有領域）；英譯為 Joseph B. Meszler《Gifts for the Poor》"
                 "（2003，Sefaria 標示 CC BY），譯者腳註另存於 commentaries。中文由整理者依希伯來文與英譯轉述。")
    else:
        en_note = ("English: Sefaria version 'The Mishneh Torah by Maimonides. trans. by Moses Hyamson, 1937-1949' "
                   "(licence 'Public Domain'; versionSource NLI record NNL_ALEPH002108865). Hyamson's edition follows "
                   "a Bodleian (Oxford) manuscript (his notes refer to 'the manuscript'); Sefaria aligns his text "
                   "to the printed halakhah numbering. His "
                   f"footnotes ({nfoot}) are kept as commentaries (interpreter 'moses-hyamson').")
        others = ("Other English versions compared and not used: Glazer 1927 and Soloweyczik 1863 (public domain; "
                  "Soloweyczik incomplete for De'ot), Touger (CC BY-NC), Sefaria Community Translation (CC0, "
                  "anonymous), Birnbaum 1967 (licence 'unknown'). Hyamson was preferred as a complete, "
                  "public-domain scholarly translation.")
        tnote = ("希伯來原文為 Sefaria 的 Torat Emet 363 版（公有領域）；英譯為 Moses Hyamson（1937–1949，Sefaria 標示"
                 "公有領域），譯者腳註另存於 commentaries。中文由整理者依希伯來文與英譯轉述。")
    titles = {"mt-deot": ("《密西拿妥拉・品性律》（Hilchot De'ot）", "משנה תורה, הלכות דעות",
                          "Mishneh Torah, Laws of Human Dispositions (Hilchot De'ot)"),
              "mt-teshuvah": ("《密西拿妥拉・悔改律》（Hilchot Teshuvah）", "משנה תורה, הלכות תשובה",
                              "Mishneh Torah, Laws of Repentance (Hilchot Teshuvah)"),
              "mt-matnot-aniyim": ("《密西拿妥拉・濟貧律》（Hilchot Matnot Aniyim，給窮人的饋贈）",
                                   "משנה תורה, הלכות מתנות עניים",
                                   "Mishneh Torah, Laws of Gifts to the Poor (Hilchot Matnot Aniyim)")}
    tz, to, te = titles[wid]
    scope = f"全部 {len(cfg['shape'])} 章 {total} 條（希伯來文本的條目編號）"
    if wid == "mt-teshuvah":
        scope += "，另收 Hyamson 英譯所附《知識之書》卷末題記（10:7，僅英譯）"
    meta = {
        "id": wid, "title_zh": tz, "title_orig": to, "title_en": te,
        "collection": "mishneh-torah", "tradition": TRADITION, "system": SYSTEM, "branch": BRANCH,
        "layer": "primary_text", "genre": "law_code",
        "authority_zh": "邁蒙尼德（Rambam，約 1138–1204）的猶太律法總彙《密西拿妥拉》的一部分；此書為拉比猶太教最具權威的"
                        "律法法典之一，至今仍是律法研讀與裁決的基礎。",
        "date_zh": "約 1176–1178 年於埃及完成（Sefaria 標示），原文為希伯來文。",
        "languages": ["he", "en"], "sources": ["sef-he-mt-torat-emet", enc["sid"]],
        "unitization_zh": "一條 halakhah（律條）一個單位，章與條的編號依 Sefaria 所用的通行印本編號"
                          + ("；章號補零為兩位以便排序（如 01.01）。" if cfg["pad"] == 2 else "。"),
        "coverage": {"complete": True, "scope_zh": scope, "excluded_zh": None},
        "translation_note_zh": tnote,
        "notes": [
            "Branch: rabbinic-judaism (registry entity); comparison system: judaism.",
            "Hebrew: Sefaria version 'Torat Emet 363' (language he; licence 'Public Domain'; versionSource "
            "http://www.toratemetfreeware.com/index.html?downloads). Vocalised (nikkud).",
            "The Hebrew edition marks biblical references with <small>, e.g. <small>(קהלת ה ט)</small>; these are "
            "insertions of the edition, not Maimonides' words. The tag was stripped and the parenthesised reference "
            "kept as printed.",
            "The Hebrew edition also prints inline text-critical brackets: readings in round and/or square "
            "brackets, often as a pair, e.g. (בֵּינוֹנִית) [בֵּינוֹנִיּוֹת]; kept exactly as printed (no reading "
            "chosen).",
            en_note, others,
        ] + COMMON_CLEANING,
        **ACQUIRED,
    }
    return meta, segs


# ------------------------------------------------------------------ Sefer HaMitzvot
def build_shm(book: SourceBook) -> tuple[dict, list[dict]]:
    idx = "Sefer HaMitzvot"
    parts = [("pos", F.SHM_POS, 248, "Positive Commandment", "積極誡命", "Positive Commandments (Mitzvot Aseh)"),
             ("neg", F.SHM_NEG, 365, "Negative Commandment", "消極誡命", "Negative Commandments (Mitzvot Lo Ta'aseh)")]
    segs = []
    line_meta = {"he": {"role": "translation", "lang": "he", "source_id": "sef-he-shm-warsaw1883"}}
    if INCLUDE_UNCLEAR_LICENCE:
        line_meta["en"] = {"role": "translation", "lang": "en", "source_id": "sef-en-shm-nataf"}
    multi = []
    for key, tref, n, lab, labzh, ctx in parts:
        he = book.use("sef-he-shm-warsaw1883", idx, tref, "he", "Sefer HaMitzvot, Warsaw 1883")
        en = book.use("sef-en-shm-nataf", idx, tref, "en", F.NATAF) if INCLUDE_UNCLEAR_LICENCE else None
        assert len(he) == n, (key, len(he))
        if en is not None:
            assert same_shape(he, en), key
        for i in range(1, n + 1):
            hes = he[i - 1]
            ens = en[i - 1] if en is not None else [None] * len(hes)
            lines = []
            for s_no, (hu, eu) in enumerate(zip(hes, ens), 1):
                ht, hn = clean(hu, f"shm.{key}.he")
                assert ht and not hn, (key, i, s_no)
                ref = f"{tref} {i}" + (f":{s_no}" if len(hes) > 1 else "")
                line = {"ref": ref, "he": ht}
                if eu is not None:
                    et, en_notes = clean(eu, f"shm.{key}.en")
                    assert et and not en_notes, (key, i, s_no)
                    line["en"] = et
                lines.append(line)
            if len(hes) > 1:
                multi.append(f"{key}{i:03d}")
            s = seg_base(f"sefer-hamitzvot.{key}{i:03d}", "sefer-hamitzvot",
                         f"Sefer HaMitzvot, {lab} {i}", f"《誡命書》{labzh}第 {i} 條",
                         {"conventional": f"{lab} {i}", "sefaria": f"{tref} {i}"},
                         f"sefer-hamitzvot.{key}", ["Sefer HaMitzvot", ctx])
            s["line_meta"] = line_meta
            s["lines"] = lines
            segs.append(s)
    en_src = ["sef-en-shm-nataf"] if INCLUDE_UNCLEAR_LICENCE else []
    meta = {
        "id": "sefer-hamitzvot", "title_zh": "《誡命書》（Sefer HaMitzvot）", "title_orig": "ספר המצוות",
        "title_en": "Sefer HaMitzvot (Book of the Commandments)",
        "collection": "maimonides", "tradition": TRADITION, "system": SYSTEM, "branch": BRANCH,
        "layer": "primary_text", "genre": "law_code",
        "authority_zh": "邁蒙尼德列舉並界定妥拉 613 條誡命（248 條積極誡命、365 條消極誡命）的著作，原為《密西拿妥拉》的"
                        "導論；其誡命計數為後世許多著作（如《誡命教育書》Sefer HaChinukh）所依據，在拉比猶太教中具高度權威。",
        "date_zh": "約 1167–1179 年於埃及福斯塔特以猶太－阿拉伯文寫成（Sefaria 標示）；本庫所收希伯來文是中世紀的希伯來文"
                   "譯本，據 1883 年華沙印本。",
        "languages": ["he", "en"] if INCLUDE_UNCLEAR_LICENCE else ["he"],
        "sources": ["sef-he-shm-warsaw1883"] + en_src,
        "unitization_zh": "一條誡命一個單位：積極誡命 248 條（pos001–pos248）、消極誡命 365 條（neg001–neg365），"
                          "編號依 Sefaria 所用的邁蒙尼德計數。條目內依 Sefaria 的段落（seif）分行；"
                          "全部條目均完整收錄，未作刪節。",
        "coverage": {"complete": True,
                     "scope_zh": "全部 613 條誡命（248 條積極誡命＋365 條消極誡命），每條全文。",
                     "excluded_zh": "依指派範圍，未收書中的非誡命部分：譯者序、邁蒙尼德序、十四條計數原則（Shorashim）、"
                                    "誡命計數導言與積極誡命結語。猶太－阿拉伯文原文未收：Sefaria 沒有此文本，"
                                    "2026-11-19 的網路搜尋也未找到可機讀的公有領域文本（取得須對印本作 OCR，不在本次範圍）。"},
        "translation_note_zh": ("書原以猶太－阿拉伯文寫成；所收希伯來文是中世紀譯本（華沙 1883 年印本，Sefaria 標示公有領域），"
                                "因此角色標為 translation 而非 original。"
                                + ("英譯為 Francis Nataf（Sefaria Edition 2021），Sefaria 未標示授權（unknown），"
                                   "本庫標為 redistributable: unclear，待協調者決定是否保留。" if INCLUDE_UNCLEAR_LICENCE
                                   else "未收英譯（唯一完整英譯授權不明）。")
                                + "中文由整理者依希伯來文與英譯轉述。"),
        "notes": [
            "Branch: rabbinic-judaism (registry entity); comparison system: judaism.",
            "Original title: Kitāb al-Farāʾiḍ (Judeo-Arabic). The Judeo-Arabic original is not in the corpus.",
            "Hebrew: Sefaria version 'Sefer HaMitzvot, Warsaw 1883' (licence 'Public Domain'; versionSource NLI "
            "record NNL_ALEPH001769510; digitised by Sefaria). It is a medieval Hebrew translation: its "
            "translator's introduction (also cached) says the work was composed 'בלשון הגרי' (in Arabic). The "
            "standard printed translation is generally identified as that of Moses ibn Tibbon; the Sefaria page "
            "does not name the translator. Therefore role = translation (no original-language text available).",
            "Each Hebrew entry ends with the edition's parenthesised cross-reference to the Torah portion and the "
            "Mishneh Torah location, e.g. (קדושים תהיו, מדע הלכות דעות פ\"ז); kept as printed. Square brackets "
            "inside entries are the edition's own and kept.",
            ("English: Sefaria version 'Sefaria Edition 2021, Translated by Rabbi Francis Nataf' (licence field "
             "'unknown', no version notes; versionSource 'Nataf translation'). Per Sefaria's documentation, no noted "
             "licence means the copyright status has not been verified. Included as redistributable 'unclear' "
             "because no other complete English translation with a clear licence exists on Sefaria (the CC0 "
             "Sefaria Community Translation has text for only 94 of the 613 entries; the four other English versions "
             "listed carry licence 'unknown' and name chabad.org, a newspaper site, or '(partial)' as their "
             "source)."
             if INCLUDE_UNCLEAR_LICENCE else
             "English: not included (the only complete translation, Nataf 2021, has licence 'unknown')."),
            "Nataf's bracketed insertions and verse references are part of the translation and kept.",
            f"Entries with more than one paragraph (seif) on Sefaria: {', '.join(multi)} — one line per seif.",
            "Nothing was abridged: the longest entry (neg179, two seifs) has 4,777 characters of Hebrew.",
        ] + COMMON_CLEANING[:1],
        **ACQUIRED,
    }
    return meta, segs


# ------------------------------------------------------------------ main
WORK_IDS = ["avot", "mt-deot", "mt-teshuvah", "mt-matnot-aniyim", "sefer-hamitzvot"]


def remove_uncommitted_segments() -> None:
    """--fresh: write_work() carries existing records over unchanged, so a rebuild after a change in this
    script needs the old (uncommitted) segment files of this group removed first.  Refuses for files
    that git tracks (committed segments are immutable)."""
    import subprocess
    for wid in WORK_IDS:
        p = ROOT / "data/corpus/segments" / f"{wid}.json"
        if not p.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", str(p.relative_to(ROOT))],
                                 capture_output=True, text=True).stdout.strip()
        if tracked:
            raise SystemExit(f"{p} is tracked by git; committed segments are immutable — not removing it")
        p.unlink()


def main() -> None:
    if "--fresh" in sys.argv[1:]:
        remove_uncommitted_segments()
    book = SourceBook()
    built = [build_avot(book)] + [build_mt(book, w) for w in MT] + [build_shm(book)]
    hy_note = ("Hyamson's edition of Sefer HaMadda follows a Bodleian (Oxford) manuscript (his footnotes refer to "
               "'the manuscript'); Sefaria aligned his paragraphs to the printed halakhah numbering. Used for "
               "Hilchot De'ot and Hilchot Teshuvah.")
    srcs = [
        book.record("sef-he-avot-torat-emet", title="Pirkei Avot, Hebrew text 'Torat Emet 357' (Sefaria)",
                    version="Sefaria version 'Torat Emet 357' (API v3, retrieved 2026-11-19)",
                    edition="Torat Emet (vocalised Mishnah text) as published by Sefaria", language="he",
                    attribution="Torat Emet via Sefaria (sefaria.org)"),
        book.record("sef-en-avot-kulp", title="Pirkei Avot, English translation 'Mishnah Yomit' by Joshua Kulp (Sefaria)",
                    version="Sefaria version 'Mishnah Yomit by Dr. Joshua Kulp' (API v3, retrieved 2026-11-19)",
                    edition="Mishnah Yomit (Conservative Yeshiva) as published by Sefaria", language="en",
                    translator="Joshua Kulp",
                    attribution="Joshua Kulp, Mishnah Yomit (Conservative Yeshiva), via Sefaria; CC BY"),
        book.record("sef-he-mt-torat-emet", title="Mishneh Torah, Hebrew text 'Torat Emet 363' (Sefaria)",
                    version="Sefaria version 'Torat Emet 363' (API v3, retrieved 2026-11-19)",
                    edition="Torat Emet (vocalised Mishneh Torah text) as published by Sefaria", language="he",
                    attribution="Torat Emet via Sefaria (sefaria.org)",
                    notes=["Used for Hilchot De'ot, Hilchot Teshuvah and Hilchot Matnot Aniyim (one file each)."]),
        book.record("sef-en-mt-hyamson", title="Mishneh Torah, English translation by Moses Hyamson, 1937–1949 (Sefaria)",
                    version="Sefaria version 'The Mishneh Torah by Maimonides. trans. by Moses Hyamson, 1937-1949' "
                            "(API v3, retrieved 2026-11-19)",
                    edition="Moses Hyamson, Mishneh Torah: The Book of Knowledge (1937) as digitised by Sefaria",
                    language="en", translator="Moses Hyamson",
                    attribution="Moses Hyamson (trans.), via Sefaria; public domain", notes=[hy_note]),
        book.record("sef-en-mt-meszler", title="Mishneh Torah, Laws of Gifts for the Poor, English translation by "
                                               "Joseph B. Meszler, 2003 (Sefaria)",
                    version="Sefaria version 'Gifts for the Poor, Trans. by Joseph B. Meszler, Williamsburg, Virginia, "
                            "2003' (API v3, retrieved 2026-11-19)",
                    edition="Joseph B. Meszler, Gifts for the Poor (2003) as published by Sefaria", language="en",
                    translator="Joseph B. Meszler",
                    attribution="Joseph B. Meszler (trans.), Gifts for the Poor (2003), via Sefaria; CC BY"),
        book.record("sef-he-shm-warsaw1883", title="Sefer HaMitzvot, Hebrew translation, Warsaw 1883 edition (Sefaria)",
                    version="Sefaria version 'Sefer HaMitzvot, Warsaw 1883' (API v3, retrieved 2026-11-19)",
                    edition="Sefer HaMitzvot, Warsaw 1883 (medieval Hebrew translation from the Judeo-Arabic), "
                            "digitised by Sefaria", language="he",
                    translator="medieval Hebrew translator (generally identified as Moses ibn Tibbon; not named by Sefaria)",
                    attribution="Sefer HaMitzvot, Warsaw 1883, digitised by Sefaria; public domain",
                    notes=["The translator's introduction of this edition was also downloaded (evidence that the text "
                           "is a translation from Arabic) but is not part of the corpus."]),
    ]
    if INCLUDE_UNCLEAR_LICENCE:
        srcs.append(book.record(
            "sef-en-shm-nataf", title="Sefer HaMitzvot, English translation by Francis Nataf (Sefaria Edition 2021)",
            version="Sefaria version 'Sefaria Edition 2021, Translated by Rabbi Francis Nataf' (API v3, retrieved "
                    "2026-11-19)",
            edition="Sefaria Edition 2021", language="en", translator="Francis Nataf",
            attribution="Francis Nataf (trans.), Sefaria Edition 2021, via Sefaria; licence not stated",
            notes=["LICENCE UNCLEAR: Sefaria's licence field is 'unknown' and the version has no notes. Kept for "
                   "personal, non-commercial research use only; do not redistribute until the licence is clarified. "
                   "Set INCLUDE_UNCLEAR_LICENCE = False in build.py to drop it."]))
    for s in srcs:
        write_source(s)
    for meta, segs in built:
        write_work(meta, segs)
        print(f"{meta['id']:<20} {len(segs):>4} segments")
    stats = {k: dict(sorted(v.items())) for k, v in sorted(STATS.items())}
    (ROOT / "curation/phase3/acquire/judaism/cleaning_stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    bad = {k: v for k, v in stats.items() if v.get("marker-note-mismatch") or v.get("unclosed-tags")
           or any(t.startswith("tag:stray-end") for t in v)}
    if bad:
        print("WARNING markup anomalies:", json.dumps(bad, ensure_ascii=False))


if __name__ == "__main__":
    main()
