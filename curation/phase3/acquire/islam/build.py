"""Build the `islam` group corpus (World Moral Code, phase 3) from the cached downloads.

Deterministic: reads only .cache/sources/islam/ (run fetch.py first) and writes
  data/corpus/sources/<id>.json, data/corpus/works/<work>.json, data/corpus/segments/<work>.json
for the works quran, nawawi40, riyad-salihin.

Run from the repository root:
    python3 -I curation/phase3/acquire/islam/fetch.py
    python3 -I curation/phase3/acquire/islam/build.py
    python3 -I curation/phase3/acquire/islam/verify.py
"""

from __future__ import annotations

import collections
import difflib
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import write_source, write_work  # noqa: E402

import fetch as F  # noqa: E402
import hadeethenc as H  # noqa: E402
import openiti as O  # noqa: E402
import ws_riyad  # noqa: E402
from names_zh import SURA_ZH  # noqa: E402

RETRIEVED = "2026-11-19"
ACQUIRED = {"acquired_by": "agent:claude-opus-5-5", "acquired_at": "2026-11-19",
            "script": "curation/phase3/acquire/islam/build.py"}
TRADITION = SYSTEM = "islam"
BRANCH = "sunni-islam"
STATS_PATH = HERE / "build_stats.json"
stats: dict = {}

# Riyāḍ / Arbaʿūn: attach a HadeethEnc translation only when HadeethEnc's Arabic is at least
# MIN_HE contained in al-Nawawī's text for that ḥadīth and covers at least MIN_TXT of it.
# and when no run of more than MAX_GAP characters (comparison form) of HadeethEnc's Arabic is
# missing from al-Nawawī's text (for Riyāḍ: unless the run is attested in the Wikisource witness of
# the same ḥadīth, i.e. it is missing only from the OpenITI copy).
RIYAD_MIN_HE, RIYAD_MIN_TXT = 0.90, 0.40
NAWAWI_MIN_HE, NAWAWI_MIN_TXT = 0.85, 0.30
MAX_GAP = 30
# Riyāḍ: a passage of at least LACUNA characters (comparison form) found in the Wikisource witness
# of a ḥadīth and nowhere in the OpenITI text is reported as a probable lacuna of the OpenITI text.
LACUNA = 40
# Riyāḍ chapters longer than this (Arabic characters) are split into parts at ḥadīth boundaries
RIYAD_PART_MAX = 4000

S_TANZIL = "tanzil-quran-uthmani"
S_PICKTHALL = "tanzil-en-pickthall"
S_QDATA = "tanzil-quran-data"
S_RIYAD = "openiti-riyad-shamela12014"
S_ARBACUN = "openiti-arbacun-shamela12836"
S_HE_EN = "hadeethenc-en"
S_HE_ZH = "hadeethenc-zh"

OPENITI_COMMIT = F.OPENITI_COMMIT
RIYAD_FILE = F.OPENITI / "0676Nawawi.RiyadSalihin.Shamela0012014-ara1.mARkdown"
ARBACUN_FILE = F.OPENITI / "0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1.mARkdown"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


# =============================================================== Qur'an (Tanzil)
TANZIL_NOTICE = None   # verbatim copyright block of the downloaded text (read from the file)


def tanzil_notice(xml_text: str) -> str:
    m = re.search(r"<!--(.*?)-->", xml_text, flags=re.S)
    block = m.group(1).strip("\n")
    return "\n".join(line.rstrip() for line in block.strip().split("\n"))


def load_quran() -> tuple[dict, dict, dict, list, dict]:
    """(arabic {(s,a): text}, basmala {s: text}, english {(s,a): text}, rukus [(s,a)], suras meta)."""
    q = ET.parse(F.TANZIL / "quran-uthmani.xml").getroot()
    ar, basmala = {}, {}
    for s in q:
        si = int(s.get("index"))
        for a in s:
            ai = int(a.get("index"))
            ar[(si, ai)] = a.get("text")
            if a.get("bismillah") is not None:
                if ai != 1:
                    raise ValueError(f"bismillah attribute on {si}:{ai}")
                basmala[si] = a.get("bismillah")
    en = {}
    raw_lines = (F.TANZIL / "en.pickthall.txt").read_text(encoding="utf-8").split("\n")
    ws_fixed = 0
    for line in raw_lines:
        if not line.strip() or line.startswith("#"):
            continue
        s, a, t = line.split("|", 2)
        if t != ws(t):
            ws_fixed += 1
        en[(int(s), int(a))] = ws(t)
    stats["pickthall_whitespace_normalised_verses"] = ws_fixed
    md = ET.parse(F.TANZIL / "quran-data.xml").getroot()
    suras = {int(s.get("index")): dict(s.attrib) for s in md.find("suras")}
    rukus = [(int(r.get("sura")), int(r.get("aya"))) for r in md.find("rukus")]
    # ---- consistency checks
    assert len(suras) == 114 and len(ar) == 6236 and set(ar) == set(en), "Qur'an text / translation mismatch"
    for si, sm in suras.items():
        n = sum(1 for k in ar if k[0] == si)
        assert n == int(sm["ayas"]), f"sura {si}: {n} ayas, metadata says {sm['ayas']}"
    assert sorted(basmala) == [s for s in range(2, 115) if s != 9], "unexpected basmala set"
    stats["basmala_variants"] = {v: [k for k in sorted(basmala) if basmala[k] == v]
                                 for v in sorted(set(basmala.values()))}
    assert len(rukus) == 556 == sum(int(s["rukus"]) for s in suras.values())
    assert all((s, 1) in rukus for s in suras), "a sura does not start a rukūʿ"
    # the txt-2 export is the same text, with the basmala prefixed to verse 1 (cross-check)
    txt = {}
    for line in (F.TANZIL / "quran-uthmani.txt").read_text(encoding="utf-8").split("\n"):
        if line and not line.startswith("#"):
            s, a, t = line.split("|", 2)
            txt[(int(s), int(a))] = t
    for k, t in ar.items():
        exp = (basmala[k[0]] + " " + t) if (k[1] == 1 and k[0] in basmala) else t
        assert txt[k] == exp, f"xml/txt differ at {k}"
    stats["quran"] = {"ayat": len(ar), "rukus": len(rukus), "basmala_lines": len(basmala),
                      "xml_txt_crosscheck": "identical (txt prefixes the basmala to verse 1)"}
    return ar, basmala, en, rukus, suras


def quran_sources(xml_text: str) -> list[dict]:
    notice = tanzil_notice(xml_text)
    m_ver = re.search(r"Tanzil Quran Text \((.*?)\)", notice)
    files = ["quran-uthmani.xml", "quran-uthmani.txt"]
    s_text = {
        "id": S_TANZIL,
        "title": "Tanzil Quran Text, Uthmani script (Tanzil Project)",
        "urls": [F.QURAN_URL, "https://tanzil.net/download/", "https://tanzil.net/docs/Text_License"],
        "retrieved_at": RETRIEVED,
        "version": m_ver.group(1) if m_ver else None,
        "sha256": {f: sha256(F.TANZIL / f) for f in files},
        "edition": "Tanzil Quran text, type 'Uthmani' (Uthmani script as in the Medina Mushaf), Hafs ʿan ʿĀṣim, Kufan verse count",
        "translator": None,
        "language": "ar",
        "license": ("Creative Commons Attribution 3.0, with Tanzil's terms of use: verbatim copying and "
                    "distribution only (changing the text is not allowed); the source (Tanzil Project) must be "
                    "clearly indicated with a link to tanzil.net; the copyright notice must be included in verbatim "
                    "copies and reproduced appropriately in files containing a substantial portion of the text"),
        "license_url": "https://tanzil.net/docs/Text_License",
        "redistributable": "yes",
        "attribution": "Tanzil Quran Text (Uthmani) © Tanzil Project — https://tanzil.net",
        "notes": [
            "Text type 'Uthmani' downloaded with the download form's default options for that type: pause marks "
            "included, sajdah signs (۩) included, tatweel below superscript alef included; rub-el-hizb signs (۞) "
            "and 'sequential tanweens' (me_quran font only) not included. Output format XML; the plain-text "
            "export with aya numbers (txt-2) was downloaded as a cross-check and is identical except that it "
            "prefixes the basmala to verse 1 of suras 2–114 (not 9).",
            "The XML gives the basmala of suras 2–114 (except 9) as a separate attribute of verse 1, not as part "
            "of the verse; it is kept as an unnumbered first line of the sura (ref 'S:basmala').",
            "No character of the Arabic text was changed (Tanzil forbids changes): the verse texts are the XML "
            "attribute values exactly as downloaded.",
            "Download page terms (https://tanzil.net/download/): \"Permission is granted to copy and distribute "
            "verbatim copies of the Quran text provided here, but changing the text is not allowed. The text can "
            "be used in any website or application, provided that its source (Tanzil Project) is clearly "
            "indicated, and a link is made to tanzil.net to enable users to keep track of changes.\"",
            "Copyright block of the downloaded file, reproduced verbatim as required:\n" + notice,
            "sha256 = hash of each downloaded file as cached under .cache/sources/islam/tanzil/.",
        ],
    }
    s_pick = {
        "id": S_PICKTHALL,
        "title": "Mohammed Marmaduke William Pickthall, The Meaning of the Glorious Koran (1930) — Tanzil e-text en.pickthall",
        "urls": [F.PICKTHALL_TXT_URL, F.PICKTHALL_XML_URL, "https://tanzil.net/trans/",
                 "https://tanzil.net/trans/log/en.pickthall"],
        "retrieved_at": RETRIEVED,
        "version": "Tanzil en.pickthall, last update September 4, 2010",
        "sha256": {f: sha256(F.TANZIL / f) for f in ["en.pickthall.txt", "en.pickthall.xml"]},
        "edition": "M. M. Pickthall, The Meaning of the Glorious Koran: An Explanatory Translation (London/New York: A. A. Knopf, 1930), as distributed by Tanzil",
        "translator": "Mohammed Marmaduke William Pickthall (1875–1936)",
        "language": "en",
        "license": ("Public domain. Published 1930: in the United States the 95-year term of works published in "
                    "1930 ended on 31 December 2025, so the translation is public domain there from 1 January 2026 "
                    "(17 U.S.C. §304); the translator died in 1936, so it has been public domain since 1 January "
                    "2007 in life+70 countries (UK, EU). Tanzil's terms for its translation files: non-commercial "
                    "use; a link back to tanzil.net/trans is required when more than three translations are used."),
        "license_url": "https://tanzil.net/trans/",
        "redistributable": "yes",
        "attribution": "M. M. Pickthall (1930), e-text en.pickthall from Tanzil.net",
        "notes": [
            "File header: \"Name: Pickthall / Translator: Mohammed Marmaduke William Pickthall / Language: English / "
            "ID: en.pickthall / Last Update: September 4, 2010 / Source: Tanzil.net\". Tanzil's changelog "
            "(trans-log-en.pickthall.html) shows the first version (4 June 2010, 6,236 verses) and one fix "
            "('spot' → 'sport' in 6:32).",
            "Tanzil does not name the printed edition its e-text was taken from; the text matches Pickthall's 1930 "
            "translation as widely circulated in electronic form. If it derives from a later reprint, any changes "
            "made after Pickthall's death (1936) would be editorial; none are known.",
            "Tanzil translations page: \"The translations provided at this page are for non-commercial purposes only. "
            "If used otherwise, you need to obtain necessary permission from the translator or the publisher.\" "
            "This project is personal and non-commercial; for a public-domain text the condition is in any case a "
            "request of the distributor, not a copyright restriction.",
            "The XML export is not well-formed (its comment header contains '--'); the pipe-separated txt-2 export "
            "was parsed instead and checked to be identical to the XML attribute values for all 6,236 verses.",
            "Cleaning: leading/trailing whitespace stripped and inner runs of whitespace collapsed "
            f"({stats.get('pickthall_whitespace_normalised_verses', 0)} verses affected); nothing else changed.",
            "sha256 = hash of each downloaded file as cached under .cache/sources/islam/tanzil/.",
        ],
    }
    s_data = {
        "id": S_QDATA,
        "title": "Tanzil Quran Metadata 1.0 (quran-data.xml): sura data and rukūʿ divisions",
        "urls": [F.QURAN_DATA_WAYBACK, F.QURAN_DATA_OFFICIAL, "https://tanzil.net/docs/quran_metadata"],
        "retrieved_at": RETRIEVED,
        "version": "quran-data.xml version 1.0 (Internet Archive capture 2026-04-19 of the official URL)",
        "sha256": {"quran-data.xml": sha256(F.TANZIL / "quran-data.xml")},
        "edition": "Tanzil Quran Metadata, version 1.0",
        "translator": None,
        "language": "ar",
        "license": "Creative Commons Attribution 3.0 (file root element: copyright=\"(C) 2008-2009 Tanzil.info\" license=\"cc-by\")",
        "license_url": "https://tanzil.net/docs/quran_metadata",
        "redistributable": "yes",
        "attribution": "Tanzil Quran Metadata © Tanzil.info — https://tanzil.net",
        "notes": [
            "Used for the 556 rukūʿ boundaries (<rukus>) and for the sura names (name, tname, ename), type "
            "(Meccan/Medinan) and revelation order printed in labels and context; no text of the Qur'an comes from it.",
            "tanzil.net's robots.txt (fetched 2026-11-19) disallows /res/, where this file lives, so it was not "
            "fetched from tanzil.net but from the Internet Archive's capture of the official URL "
            "(web.archive.org, timestamp 20260419033345, raw 'id_' mode). The Wayback CDX index shows the same "
            "content digest for the captures of 2019-07-29, 2024-04-15 and 2026-04-19.",
        ],
    }
    return [s_text, s_pick, s_data]


def build_quran() -> tuple[dict, list[dict]]:
    xml_text = (F.TANZIL / "quran-uthmani.xml").read_text(encoding="utf-8")
    ar, basmala, en, rukus, suras = load_quran()
    for src in quran_sources(xml_text):
        write_source(src)
    starts = sorted(rukus)
    assert starts == rukus, "rukūʿ list not in text order"
    last_aya = {s: int(m["ayas"]) for s, m in suras.items()}
    attribution = ("Arabic: Tanzil Quran Text (Uthmani) © Tanzil Project, CC BY 3.0, verbatim copy — https://tanzil.net. "
                   "English: M. M. Pickthall, The Meaning of the Glorious Koran (1930), e-text en.pickthall from Tanzil.net.")
    segs = []
    per_sura = collections.Counter()
    for g, (s, a1) in enumerate(rukus, 1):
        nxt = rukus[g] if g < len(rukus) else None
        a2 = (nxt[1] - 1) if (nxt and nxt[0] == s) else last_aya[s]
        per_sura[s] += 1
        k = per_sura[s]
        sm = suras[s]
        rng = f"{s}:{a1}" if a1 == a2 else f"{s}:{a1}–{a2}"
        lines = []
        if a1 == 1 and s in basmala:
            lines.append({"ref": f"{s}:basmala", "o": basmala[s]})
        for a in range(a1, a2 + 1):
            lines.append({"ref": f"{s}:{a}", "o": ar[(s, a)], "en": en[(s, a)]})
        n_rukus = int(sm["rukus"])
        label = f"Qurʾān {rng} (Sūrat {sm['tname']}" + (f", rukūʿ {k} of {n_rukus})" if n_rukus > 1 else ")")
        label_zh = f"《古蘭經》第 {s} 章〈{SURA_ZH[s]}〉" + (f"第 {k} 段" if n_rukus > 1 else "") + f"（{rng}）"
        segs.append({
            "id": f"quran.{s:03d}.r{k:02d}",
            "work": "quran",
            "label": label,
            "label_zh": label_zh,
            "tradition": TRADITION,
            "system": SYSTEM,
            "locators": {"conventional": f"Q {rng}", "sura_aya": f"{s}:{a1}-{a2}",
                         "ruku": f"sura {s}, rukūʿ {k}/{n_rukus} (rukūʿ {g} of 556)",
                         "tanzil": f"https://tanzil.net/#{s}:{a1}"},
            "group": f"quran.{s:03d}",
            "context": ["al-Qurʾān (القرآن)",
                        f"Sūra {s}: {sm['tname']} ({sm['name']}) — {sm['ename']}; {sm['type']}, {sm['ayas']} āyāt"],
            "line_meta": {"o": {"role": "original", "lang": "ar", "source_id": S_TANZIL},
                          "en": {"role": "translation", "lang": "en", "source_id": S_PICKTHALL}},
            "lines": lines,
            "notes": [attribution],
        })
    assert sum(len([ln for ln in s_["lines"] if not ln["ref"].endswith("basmala")]) for s_ in segs) == 6236
    meta = {
        "id": "quran",
        "title_zh": "《古蘭經》",
        "title_orig": "القرآن الكريم",
        "title_en": "The Qur'an",
        "collection": "quran",
        "tradition": TRADITION,
        "system": SYSTEM,
        "layer": "primary_text",
        "genre": "scripture",
        "authority_zh": "伊斯蘭教各派共同的最高經典；穆斯林視之為真主（安拉）經天使吉卜利勒逐步降示先知穆罕默德的話語，是教義、禮儀與律法（沙里亞）的第一淵源。",
        "date_zh": "依伊斯蘭傳統，降示於約西元 610–632 年；第三任哈里發奧斯曼（644–656 年在位）時期編定標準抄本。本文本為 Hafs 傳 ʿĀṣim 讀法、Kufa 計節（6,236 節）。",
        "languages": ["ar", "en"],
        "sources": [S_TANZIL, S_PICKTHALL, S_QDATA],
        "unitization_zh": ("依 Tanzil 古蘭經元資料（quran-data 1.0）的 556 個 rukūʿ（經文段落）切分，一段一個片段，"
                           "id 為 quran.<章三位數>.r<該章第幾段兩位數>；每節經文一行（ref 如 2:183）。"
                           "第 2–114 章（第 9 章除外）章首的「奉至仁至慈的真主之名」（basmala）不屬於經文編號，"
                           "列為該章第一段的第一行（ref 如 2:basmala），只有阿拉伯文。"),
        "coverage": {"complete": True, "scope_zh": "全部 114 章、6,236 節（Kufa 計節），556 段；另含 112 個章首 basmala",
                     "excluded_zh": None},
        "translation_note_zh": ("英譯為 Marmaduke Pickthall《The Meaning of the Glorious Koran》（1930），取自 Tanzil 的 "
                                "en.pickthall 電子本（公有領域）。沒有可自由使用的中文譯本；中文由整理者依阿拉伯文與英譯轉述。"),
        "notes": [
            "Arabic: Tanzil Quran Text, type 'Uthmani' (Medina Mushaf orthography), version " +
            (re.search(r"Tanzil Quran Text \((.*?)\)", xml_text).group(1)) +
            ", CC BY 3.0 with Tanzil's terms (verbatim copies only; credit Tanzil Project with a link to tanzil.net; "
            "keep the copyright notice — reproduced in full in data/corpus/sources/" + S_TANZIL + ".json). "
            "Displays of this text should show the attribution and the link https://tanzil.net.",
            "Arabic text not changed in any way (no normalisation): every verse is the XML attribute value as downloaded. "
            "Download options: pause marks, sajdah signs and tatweel below superscript alef included; rub-el-hizb signs not included.",
            "English: Pickthall 1930 (public domain in the US since 1 Jan 2026 and in life+70 countries since 2007), "
            "Tanzil e-text en.pickthall (last update 2010-09-04); only whitespace normalised.",
            "Rukūʿ boundaries: Tanzil quran-data.xml 1.0 (556 rukūʿ), retrieved from the Internet Archive capture of its "
            "official URL because tanzil.net's robots.txt disallows /res/.",
            "Every segment carries a short attribution note (Tanzil + Pickthall).",
            "label_zh sura names follow the customary Chinese sura titles (as in Ma Jian's translation); they are labels, not text.",
        ],
        **ACQUIRED,
    }
    return meta, segs


# ======================================================= HadeethEnc translations
class HadeethEnc:
    def __init__(self) -> None:
        self.block_en, self.en = H.load(F.he_csv_path("en"))
        self.block_zh, self.zh = H.load(F.he_csv_path("zh"))
        self.ver_en, self.ver_zh = H.version_of(self.block_en), H.version_of(self.block_zh)
        self.m_en = H.Matcher(self.en)
        self.m_zh = H.Matcher(self.zh)
        self.used = {"en": set(), "zh": set()}

    def match(self, text: str, min_he: float, min_txt: float, witness: str | None = None) -> dict:
        """{"en": (id, c_he, c_txt) | None, "zh": ...} for one Arabic ḥadīth text."""
        out = {"en": self.m_en.pick(text, min_he, min_txt, MAX_GAP, witness)}
        e = out["en"]
        if e and e[0] in self.zh and self.zh[e[0]]["hadith_text_ar"] == self.en[e[0]]["hadith_text_ar"]:
            out["zh"] = e                      # same Arabic base in both exports
        else:
            out["zh"] = self.m_zh.pick(text, min_he, min_txt, MAX_GAP, witness)
        return out

    def attach(self, line: dict, m: dict) -> None:
        info = {}
        for lang, rows in (("en", self.en), ("zh", self.zh)):
            hit = m.get(lang)
            if not hit:
                continue
            hid, c_he, c_txt = hit
            line[lang] = ws(rows[hid]["hadith_text"])
            info[lang] = {"id": hid, "coverage_of_hadeethenc_arabic": c_he, "coverage_of_line": c_txt}
            self.used[lang].add(hid)
        if info:
            line["hadeethenc"] = info

    def sources(self) -> list[dict]:
        out = []
        for lang, block, ver, rows, sid, name in (
                ("en", self.block_en, self.ver_en, self.en, S_HE_EN, "English"),
                ("zh", self.block_zh, self.ver_zh, self.zh, S_HE_ZH, "Chinese (simplified characters)")):
            p = F.he_csv_path(lang)
            meta = json.loads(p.with_name(p.name + ".meta.json").read_text(encoding="utf-8"))
            out.append({
                "id": sid,
                "title": f"HadeethEnc.com — Encyclopedia of Translated Prophetic Hadiths, {name} translation (CSV export)",
                "urls": [F.he_csv_url(lang), meta["final_url"], f"https://hadeethenc.com/{lang}/home"],
                "retrieved_at": RETRIEVED,
                "version": f"{ver} — version block: " + " / ".join(x.strip("# ").strip() for x in block.split("\n")
                                                                    if x.strip("#- ").strip()),
                "sha256": {p.name: sha256(p)},
                "edition": f"HadeethEnc.com bulk export, language '{lang}', {ver}",
                "translator": "HadeethEnc.com translation team (no individual translators named)",
                "language": "en" if lang == "en" else "zh-Hans",
                "license": ("HadeethEnc.com 'Terms and Policies': the translations may be downloaded and republished on "
                            "condition that (1) the content is not modified, added to or shortened; (2) the publisher and "
                            "source (HadeethEnc.com) are clearly credited; (3) the version number is mentioned when "
                            "republishing; (4) the version information is kept inside the document; (5) notes on the "
                            "translation are sent to the source; (6) translations are updated to the latest version; "
                            "(7) no inappropriate advertisements are shown with the content."),
                "license_url": "https://hadeethenc.com/en/home",
                "redistributable": "yes",
                "attribution": f"HadeethEnc.com (Encyclopedia of Translated Prophetic Hadiths), {name} translation, {ver}",
                "notes": [
                    "The terms are printed in the 'Terms and Policies' box of the download section of "
                    "https://hadeethenc.com/en/home (cached as .cache/sources/islam/hadeethenc/home-en.html); downloading "
                    "is stated to imply acceptance. They are permission terms of the publisher, not a standard licence.",
                    f"Only the field hadith_text (the translation of the ḥadīth itself) is used, verbatim apart from "
                    f"whitespace normalisation; explanation, benefits, grade, takhrij and titles are not used. Rows used: "
                    f"see the per-line 'hadeethenc' records in data/corpus/segments/nawawi40.json and riyad-salihin.json.",
                    "The translation renders HadeethEnc's own Arabic text of the ḥadīth (field hadith_text_ar), which may "
                    "differ in wording from al-Nawawī's text; it is attached to a line only when that Arabic is almost "
                    "entirely contained in al-Nawawī's text (coverage figures stored per line).",
                    "Version: the CSV starts with the version block quoted in 'version'; it asks that this information "
                    "is not removed. Updates: " + (re.search(r"Check for updates: (\S+)", block).group(1)
                                                    if re.search(r"Check for updates: (\S+)", block) else "?"),
                    f"Rows in the export: {len(rows)}.",
                ],
            })
        return out


# ===================================================================== OpenITI
def openiti_source(sid: str, path: Path, title: str, edition: str, extra_notes: list[str]) -> dict:
    yml = path.with_name(path.name.replace(".mARkdown", ".yml"))
    head, _ = O.read(path)
    m = O.meta(head)
    rel = path.name
    book = ".".join(rel.split(".")[:2])
    return {
        "id": sid,
        "title": title,
        "urls": [f"https://github.com/OpenITI/0700AH/blob/{OPENITI_COMMIT}/data/0676Nawawi/{book}/{rel}",
                 f"https://raw.githubusercontent.com/OpenITI/0700AH/{OPENITI_COMMIT}/data/0676Nawawi/{book}/{rel}",
                 "https://zenodo.org/records/17767721"]
                + ([m["031.LibURL"]] if m.get("031.LibURL", "").startswith("http") else []),
        "retrieved_at": RETRIEVED,
        "version": f"OpenITI/0700AH commit {OPENITI_COMMIT} (2025-11-27)",
        "sha256": {rel: sha256(path), yml.name: sha256(yml)},
        "edition": edition,
        "translator": None,
        "language": "ar",
        "license": "CC BY-NC-SA 4.0 (licence of the OpenITI corpus releases on Zenodo, e.g. v2025.1.9, records 17767721 / 18613982)",
        "license_url": "https://zenodo.org/records/17767721",
        "redistributable": "non_commercial",
        "attribution": "Open Islamicate Texts Initiative (OpenITI), " + rel.replace(".mARkdown", ""),
        "notes": [
            "The OpenITI GitHub repository 0700AH carries no licence file; the corpus is published on Zenodo as "
            "'OpenITI: a Machine-Readable Corpus of Islamicate Texts' under CC BY-NC-SA 4.0 (Zenodo API record, "
            "cached as .cache/sources/islam/openiti/zenodo-search.json). The underlying 13th-century text is in the "
            "public domain; the licence covers the digital edition. This project is personal and non-commercial.",
            "OpenITI metadata header of the file: " + "; ".join(f"{k} = {v}" for k, v in m.items() if v and v != "NODATA"),
            *extra_notes,
            "sha256 = hash of the mARkdown file and its OpenITI version-metadata (.yml) file as cached under "
            ".cache/sources/islam/openiti/.",
        ],
    }


AR_ORD = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر"]


def build_nawawi40(he: HadeethEnc) -> tuple[dict, list[dict]]:
    O.stats.clear()
    head, blocks = O.read(ARBACUN_FILE)
    yml = (ARBACUN_FILE.with_name(ARBACUN_FILE.name.replace(".mARkdown", ".yml"))).read_text(encoding="utf-8")
    intro_lines: list[str] = []
    hadith_blocks = []
    for b in blocks:
        if b.level == 0:
            intro_lines += b.paragraphs
        elif b.heading.startswith("الحديث"):
            hadith_blocks.append(b)
        elif b.heading == "مقدمة المؤلف":
            intro_lines += b.paragraphs
        elif b.heading == "أما بعد:":
            assert b.paragraphs
            intro_lines += [b.heading + " " + b.paragraphs[0]] + b.paragraphs[1:]
        else:
            raise ValueError(f"unexpected heading in al-Arbaʿūn: {b.heading!r}")
    assert len(hadith_blocks) == 42, len(hadith_blocks)
    for i, b in enumerate(hadith_blocks, 1):
        if i <= 10:
            assert AR_ORD[i - 1] in b.heading, (i, b.heading)
    segs = [{
        "id": "nawawi40.00",
        "work": "nawawi40",
        "label": "al-Nawawī, al-Arbaʿūn: author's introduction (muqaddima)",
        "label_zh": "《瑙威四十段聖訓》作者序",
        "tradition": TRADITION, "system": SYSTEM,
        "locators": {"conventional": "al-Arbaʿūn al-Nawawiyya, muqaddima", "openiti": "ArbacunaNawawiyya.Shamela0012836-ara1, ms01"},
        "group": "nawawi40",
        "context": ["al-Arbaʿūn al-Nawawiyya (الأربعون النووية)", "مقدمة المؤلف"],
        "line_meta": {"o": {"role": "original", "lang": "ar", "source_id": S_ARBACUN}},
        "lines": [{"ref": f"intro.{k}", "o": t} for k, t in enumerate(intro_lines, 1)],
        "notes": ["The OpenITI text omits the first paragraph after the basmala (identification of the author) — "
                  "noted by the OpenITI annotator; the heading 'مقدمة المؤلف' is the edition's, not part of the text."],
    }]
    he_notes = (f"en/zh lines: HadeethEnc.com translations ({S_HE_EN} {he.ver_en}, {S_HE_ZH} {he.ver_zh}) of HadeethEnc's own "
                "Arabic version of this ḥadīth; entry ids and coverage are in the line's 'hadeethenc' record. "
                "al-Nawawī's source references (takhrīj) and remarks in the Arabic are not part of the translation.")
    matches = []
    for i, b in enumerate(hadith_blocks, 1):
        text = " ".join(b.paragraphs)
        line = {"ref": str(i), "o": text}
        m = he.match(text, NAWAWI_MIN_HE, NAWAWI_MIN_TXT)
        he.attach(line, m)
        matches.append({"hadith": i, "en": m["en"], "zh": m["zh"],
                        "title_en": he.en[m["en"][0]]["title"][:90] if m["en"] else None})
        lm = {"o": {"role": "original", "lang": "ar", "source_id": S_ARBACUN}}
        if "en" in line:
            lm["en"] = {"role": "translation", "lang": "en", "source_id": S_HE_EN}
        if "zh" in line:
            lm["zh"] = {"role": "translation", "lang": "zh-Hans", "source_id": S_HE_ZH}
        segs.append({
            "id": f"nawawi40.{i:02d}",
            "work": "nawawi40",
            "label": f"al-Nawawī, al-Arbaʿūn, ḥadīth {i} ({b.heading})",
            "label_zh": f"《瑙威四十段聖訓》第 {i} 段",
            "tradition": TRADITION, "system": SYSTEM,
            "locators": {"conventional": f"al-Arbaʿūn al-Nawawiyya {i}", "openiti": f"ArbacunaNawawiyya.Shamela0012836-ara1, line {b.line}"},
            "group": "nawawi40",
            "context": ["al-Arbaʿūn al-Nawawiyya (الأربعون النووية)", b.heading],
            "line_meta": lm,
            "lines": [line],
            "notes": [he_notes] if len(lm) > 1 else [],
        })
    stats["nawawi40"] = {"hadith": 42, "intro_lines": len(intro_lines), "matches": matches,
                         "openiti_reader": dict(O.stats)}
    missing = [x["hadith"] for x in matches if not x["en"]]
    edition_note = ("Edition (per OpenITI version metadata): based on three manuscripts (9th, 10th and 13th c. AH); scan "
                    "https://archive.org/details/thtnschool_gmail_20181003. Annotator (Gowaart Van Den Bossche): the first "
                    "paragraph after the basmala and the conclusion (pdf pp. 118–120) are omitted in the digital text; the "
                    "bracketed topic phrases of the print edition are not reproduced.")
    src = openiti_source(S_ARBACUN, ARBACUN_FILE,
                         "al-Nawawī, al-Arbaʿūn al-Nawawiyya — OpenITI text 0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1",
                         "Shamela book 12836 as prepared and reviewed by OpenITI (primary version, cleaned 2023)",
                         [edition_note, "OpenITI version metadata (.yml): " + ws(yml)])
    write_source(src)
    meta = {
        "id": "nawawi40",
        "title_zh": "《瑙威四十段聖訓》（努威威《四十聖訓》）",
        "title_orig": "الأربعون النووية (متن الأربعين النووية في الأحاديث الصحيحة النبوية)",
        "title_en": "al-Nawawī's Forty Ḥadīth (al-Arbaʿūn al-Nawawiyya)",
        "collection": "hadith",
        "tradition": TRADITION,
        "system": SYSTEM,
        "branch": BRANCH,
        "layer": "primary_text",
        "genre": "classic",
        "authority_zh": ("遜尼派沙斐儀學派學者瑙威（Yaḥyā ibn Sharaf al-Nawawī，1233–1277）選輯的 42 則聖訓（先知穆罕默德的言行記錄），"
                         "每則被視為「伊斯蘭的一條大原則」，多出自《布哈里聖訓實錄》與《穆斯林聖訓實錄》。"
                         "是遜尼派最廣為背誦與講解的聖訓選本之一；聖訓是僅次於《古蘭經》的教法淵源。"),
        "date_zh": "瑙威於 1270 年代初編成（卒於 1277 年）；所收聖訓為先知時代（7 世紀）的傳述，於 8–9 世紀的聖訓集中寫定。",
        "languages": ["ar", "en", "zh-Hans"],
        "sources": [S_ARBACUN, S_HE_EN, S_HE_ZH],
        "unitization_zh": ("一則聖訓一個片段（nawawi40.01–42），聖訓本文連同瑙威所附的出處說明（takhrīj）與按語作為一行（ref 為序號）；"
                           "作者序另成一段（nawawi40.00），每段文字一行。"),
        "coverage": {"complete": not missing,
                     "scope_zh": "全部 42 則聖訓及作者序（序的第一段與書末詞語解釋除外）",
                     "excluded_zh": ("數位底本（OpenITI）缺序文開頭介紹作者的一段，以及書末「難詞釋義」（pdf 第 118–120 頁），"
                                     "這兩部分不屬於 42 則聖訓。") + (f" 無對應譯文：第 {missing} 則。" if missing else "")},
        "translation_note_zh": ("英譯與中譯（簡體字）取自 HadeethEnc.com《聖訓譯解百科》（依其條款逐字轉載並註明版本），"
                                "譯的是該站自己的阿拉伯文本；只在其阿拉伯文本與瑙威原文幾乎一致時才附上，"
                                "瑙威附加的出處說明與按語沒有翻譯。中文段落說明由整理者依阿拉伯文與譯文轉述。"),
        "notes": [
            f"Branch: {BRANCH} (registry entity); comparison system: islam.",
            "Arabic: OpenITI 0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1 (primary version), CC BY-NC-SA 4.0. " + edition_note,
            "Cleaning: OpenITI page markers (PageV..P..) and milestones (ms..) removed; mARkdown paragraph marks removed and "
            "whitespace collapsed; paragraphs interrupted by a page marker joined. Within a ḥadīth all paragraphs form one line "
            "(joined with a space). The intro heading 'أما بعد:' (made a heading by OpenITI) is joined to the paragraph it begins. "
            "No letters, vowel signs or punctuation were changed.",
            f"Translations: HadeethEnc.com English ({he.ver_en}) and Chinese ({he.ver_zh}), field hadith_text only, attached when "
            f"HadeethEnc's Arabic is >= {NAWAWI_MIN_HE:.0%} contained in al-Nawawī's text (and covers >= {NAWAWI_MIN_TXT:.0%} of it), "
            f"with no passage of more than {MAX_GAP} letters missing from al-Nawawī's text; "
            "per-line 'hadeethenc' records give the entry id and both coverage figures. HadeethEnc's ids 66510–66541 are its own "
            "series for al-Arbaʿūn (with al-Nawawī's takhrīj wording); other ḥadīth are matched to its general entries.",
        ],
        **ACQUIRED,
    }
    return meta, segs


# ------------------------------------------------------------------ Riyāḍ
INLINE_HADITH = re.compile(r"^(\d+)\s*/\s*(\d+)\s*-?\s*")


def parse_riyad() -> tuple[list[str], list[dict], dict]:
    """(muqaddima paragraphs, bābs, info).  bāb = {n, title, kitab, pre: [para], hadith: [{n, printed, text}]}"""
    O.stats.clear()
    head, blocks = O.read(RIYAD_FILE)
    info = {"dropped": [], "inline_hadith_numbers": [], "printed_number_mismatches": []}
    muqaddima: list[str] = []
    babs: list[dict] = []
    kitab = None
    for b in blocks:
        if b.level == 0:
            assert not b.paragraphs
        elif b.level == 1:
            if b.heading == "[مقدمة المؤلف]":
                muqaddima += b.paragraphs
            else:
                assert not b.paragraphs, b.heading
                kitab = b.heading
        elif b.level == 2:
            m = re.match(r"^(\d+)\s*[-–]?\s*(.*)$", b.heading)
            n = int(m.group(1))
            assert n == len(babs) + 1, (n, len(babs))
            babs.append({"n": n, "title": m.group(2).strip(), "kitab": kitab, "pre": [], "hadith": [],
                         "line": b.line})
            for p in b.paragraphs:
                assert not INLINE_HADITH.match(p), p[:40]
                babs[-1]["pre"].append(p)
        else:
            h = b.heading
            if "/" not in h and b.paragraphs and b.paragraphs[0].startswith("باب") and len(b.paragraphs) == 1 \
                    and h.strip("- ") == str(babs[-1]["n"]):
                # "### ||| 228-" + "باب استحباب صوم ستة من أيام من شوال": a second copy of the bāb heading
                info["dropped"].append({"line": b.line, "heading": h, "text": b.paragraphs[0],
                                        "why": "duplicate of the bāb heading '" + babs[-1]["title"] + "' tagged as a ḥadīth"})
                continue
            cur = {"printed": h, "paras": [], "line": b.line}
            babs[-1]["hadith"].append(cur)
            for p in b.paragraphs:
                mi = INLINE_HADITH.match(p)
                if mi:
                    info["inline_hadith_numbers"].append(mi.group(0).strip())
                    cur = {"printed": mi.group(0).strip(), "paras": [p[mi.end():]], "line": None}
                    babs[-1]["hadith"].append(cur)
                else:
                    cur["paras"].append(p)
    n = 0
    for bab in babs:
        for h in bab["hadith"]:
            n += 1
            h["n"] = n
            nums = re.findall(r"\d+", h["printed"])
            printed = int(nums[1]) if len(nums) >= 2 else (int(nums[0]) if nums else None)
            if printed != n:
                info["printed_number_mismatches"].append({"hadith": n, "printed": h["printed"]})
            h["text"] = " ".join(h["paras"])
            assert h["text"], n
    assert n == 1896, n
    assert len(babs) == 372
    info["openiti_reader"] = dict(O.stats)
    return muqaddima, babs, info


def partition(sizes: list[tuple[int, ...]], limit: int) -> list[int]:
    """Start indexes of the parts when the items (in order) are cut into the fewest contiguous
    parts in which every component sum (Arabic, English, Chinese characters) is <= limit (an
    item over the limit is a part of its own), with the largest part as small as possible."""
    def greedy(cap: int) -> list[int]:
        starts, acc = [0], None
        for i, sz in enumerate(sizes):
            if acc is not None and max(a + b for a, b in zip(acc, sz)) > cap:
                starts.append(i)
                acc = None
            acc = list(sz) if acc is None else [a + b for a, b in zip(acc, sz)]
        return starts
    if max(sum(c) for c in zip(*sizes)) <= limit:
        return [0]
    k = len(greedy(limit))
    lo, hi = 1, limit
    while lo < hi:
        mid = (lo + hi) // 2
        if len(greedy(mid)) <= k:
            hi = mid
        else:
            lo = mid + 1
    return greedy(lo)


def unit_size(lines: list[dict]) -> tuple[int, int, int]:
    """Characters per text layer of a group of lines, as derived texts count them."""
    return (sum(len(ln["o"]) + 1 for ln in lines),
            sum(len(ln["en"]) + 1 for ln in lines if "en" in ln),
            sum(len(ln["zh"]) for ln in lines if "zh" in ln))


RIYAD_ZH = "《義人之園》"


def lacunae(babs: list[dict], ws: dict[int, str]) -> dict[int, list[str]]:
    """{ḥadīth: [Wikisource passage, …]} for passages of the Wikisource witness that the OpenITI
    text lacks.  Runs containing Wikisource's own cross-references ('انظر الحديث رقم …', not in the
    print) or starting with a bāb heading (a following bāb printed on the same page) are not lacunae."""
    oi_all = H.norm_ar(" ".join([" ".join(b["pre"]) + " " + " ".join(h["text"] for h in b["hadith"]) for b in babs]))
    out: dict[int, list[str]] = {}
    for bab in babs:
        for h in bab["hadith"]:
            w = ws.get(h["n"])
            if not w or h["n"] in ws_riyad.UNRELIABLE:
                continue
            a, b = H.norm_ar(h["text"]), H.norm_ar(w)
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            pos = 0
            for m in sm.get_matching_blocks():
                run = b[pos:m.b].strip()
                pos = m.b + m.size
                if len(run) < LACUNA or run in oi_all or "انظر" in run or run.startswith("باب "):
                    continue
                q = H.quote_witness(run, w)
                out.setdefault(h["n"], []).append(q or run)
    return out


def build_riyad(he: HadeethEnc) -> tuple[dict, list[dict]]:
    muqaddima, babs, info = parse_riyad()
    wit, ws_info = ws_riyad.hadith()
    lac = lacunae(babs, wit)
    he_note = (f"en/zh lines: HadeethEnc.com translations ({S_HE_EN} {he.ver_en}, {S_HE_ZH} {he.ver_zh}) of HadeethEnc's own "
               "Arabic version of the ḥadīth, attached only where that Arabic is >= 90% contained in al-Nawawī's text; "
               "entry ids and coverage are in each line's 'hadeethenc' record. Lines without en/zh have no matching "
               "HadeethEnc entry. al-Nawawī's source references, glosses and extra variants are not translated.")
    segs = [{
        "id": "riyad.000",
        "work": "riyad-salihin",
        "label": "Riyāḍ al-Ṣāliḥīn: author's introduction (muqaddima)",
        "label_zh": f"{RIYAD_ZH}作者序",
        "tradition": TRADITION, "system": SYSTEM,
        "locators": {"conventional": "Riyāḍ al-Ṣāliḥīn, muqaddima"},
        "group": "riyad.000",
        "context": ["Riyāḍ al-Ṣāliḥīn (رياض الصالحين)", "[مقدمة المؤلف]"],
        "line_meta": {"o": {"role": "original", "lang": "ar", "source_id": S_RIYAD}},
        "lines": [{"ref": f"intro.{k}", "o": t} for k, t in enumerate(muqaddima, 1)],
    }]
    n_en = n_zh = 0
    split_babs = []
    long_single = []
    for bab in babs:
        lines = []
        if len(bab["pre"]) == 1:
            lines.append({"ref": "pre", "o": bab["pre"][0]})
        else:
            lines += [{"ref": f"pre.{k}", "o": t} for k, t in enumerate(bab["pre"], 1)]
        n_pre = len(lines)
        for h in bab["hadith"]:
            line = {"ref": str(h["n"]), "o": h["text"]}
            m = he.match(h["text"], RIYAD_MIN_HE, RIYAD_MIN_TXT, witness=wit.get(h["n"]))
            he.attach(line, m)
            n_en += "en" in line
            n_zh += "zh" in line
            lines.append(line)
        # partition at ḥadīth boundaries; the preamble stays with the first ḥadīth
        units = [lines[:n_pre + 1]] + [[ln] for ln in lines[n_pre + 1:]] if bab["hadith"] else [lines]
        sizes = [unit_size(u) for u in units]
        starts = partition(sizes, RIYAD_PART_MAX)
        parts = [sum(units[a:b], []) for a, b in zip(starts, starts[1:] + [len(units)])]
        if len(parts) > 1:
            split_babs.append({"bab": bab["n"], "parts": len(parts),
                               "chars_ar_en_zh": [sum(c) for c in zip(*sizes)]})
        for u, sz in zip(units, sizes):
            if max(sz) > RIYAD_PART_MAX:
                long_single.append({"bab": bab["n"], "refs": [ln["ref"] for ln in u], "chars_ar_en_zh": list(sz)})
        nums = [h["n"] for h in bab["hadith"]]
        for pi, plines in enumerate(parts, 1):
            hn = [int(ln["ref"]) for ln in plines if ln["ref"].isdigit()]
            hr = (f"{hn[0]}" if len(hn) == 1 else f"{hn[0]}–{hn[-1]}") if hn else None
            sid = f"riyad.{bab['n']:03d}" + (f".p{pi:02d}" if len(parts) > 1 else "")
            title_short = bab["title"] if len(bab["title"]) <= 70 else bab["title"][:68].rstrip() + "…"
            label = (f"Riyāḍ al-Ṣāliḥīn {bab['n']}: {title_short}"
                     + (f" (ḥadīth {hr})" if hr else " (no ḥadīth)")
                     + (f", part {pi}/{len(parts)}" if len(parts) > 1 else ""))
            label_zh = (f"{RIYAD_ZH}第 {bab['n']} 章" + (f"（聖訓 {hr}" if hr else "（本章無聖訓")
                        + (f"，第 {pi}/{len(parts)} 部分）" if len(parts) > 1 else "）"))
            lm = {"o": {"role": "original", "lang": "ar", "source_id": S_RIYAD}}
            if any("en" in ln for ln in plines):
                lm["en"] = {"role": "translation", "lang": "en", "source_id": S_HE_EN}
            if any("zh" in ln for ln in plines):
                lm["zh"] = {"role": "translation", "lang": "zh-Hans", "source_id": S_HE_ZH}
            ctx = ["Riyāḍ al-Ṣāliḥīn (رياض الصالحين)"]
            if bab["kitab"]:
                ctx.append(bab["kitab"])
            ctx.append(f"{bab['n']}- {bab['title']}")
            seg = {
                "id": sid,
                "work": "riyad-salihin",
                "label": label,
                "label_zh": label_zh,
                "tradition": TRADITION, "system": SYSTEM,
                "locators": {"conventional": f"Riyāḍ al-Ṣāliḥīn, bāb {bab['n']}" + (f", ḥadīth {hr}" if hr else ""),
                             "bab": str(bab["n"]),
                             "openiti": f"RiyadSalihin.Shamela0012014-ara1, line {bab['line']}"},
                "group": f"riyad.{bab['n']:03d}",
                "context": ctx,
                "line_meta": lm,
                "lines": plines,
            }
            if hr:
                seg["locators"]["hadith"] = hr
            notes = []
            if len(lm) > 1:
                notes.append(he_note)
            if not nums:
                notes.append("This bāb quotes Qur'anic verses (and remarks) only; al-Nawawī cites no ḥadīth under it.")
            for x in info["printed_number_mismatches"]:
                if x["hadith"] in hn:
                    notes.append(f"Ḥadīth {x['hadith']}: the digital text prints the number as '{x['printed']}' "
                                 "(misprint; number assigned by sequence, confirmed against Wikisource's text).")
            for n_ in hn:
                for passage in lac.get(n_, []):
                    notes.append(f"Ḥadīth {n_}: the OpenITI text appears to lack a passage that the Arabic Wikisource text "
                                 f"of Riyāḍ al-Ṣāliḥīn (CC BY-SA) gives at this point: «{passage}». The Arabic line is "
                                 "left as the OpenITI text has it.")
            for x in info["dropped"]:
                if x["heading"].strip("- ") == str(bab["n"]) and pi == 1:
                    notes.append(f"Dropped a duplicate of this bāb's heading tagged as a ḥadīth in the digital text: "
                                 f"'{x['text']}'.")
            if notes:
                seg["notes"] = notes
            segs.append(seg)
    stats["riyad"] = {"babs": len(babs), "hadith": sum(len(b["hadith"]) for b in babs),
                      "segments": len(segs), "split_babs": split_babs, "long_single_units": long_single,
                      "lines_with_en": n_en, "lines_with_zh": n_zh, "openiti_lacunae": lac,
                      "wikisource_witness": {k: v for k, v in ws_info.items() if k != "revisions"}, **info}
    stats["wikisource_revisions"] = ws_info["revisions"]
    yml = RIYAD_FILE.with_name(RIYAD_FILE.name.replace(".mARkdown", ".yml")).read_text(encoding="utf-8")
    edition_note = ("Edition: Riyāḍ al-Ṣāliḥīn, ed. Shuʿayb al-Arnaʾūṭ, Beirut: Muʾassasat al-Risāla, 3rd ed. 1419/1998 "
                    "(Shamela book 12014; OCLC 962919075; scan https://archive.org/details/FP154724). OpenITI annotator "
                    "(Gowaart Van Den Bossche) reordered misplaced chapters 49–63 and two swapped pages to match the print; "
                    "the reviewer (HRH) typed in the missing ḥadīth 1384–1385 and 1749; paratext (footnotes, indexes) removed "
                    "in the OpenITI 'clean' operation (2023).")
    src = openiti_source(S_RIYAD, RIYAD_FILE,
                         "al-Nawawī, Riyāḍ al-Ṣāliḥīn — OpenITI text 0676Nawawi.RiyadSalihin.Shamela0012014-ara1",
                         "ed. Shuʿayb al-Arnaʾūṭ (Muʾassasat al-Risāla, 3rd ed. 1998) via Shamela 12014, prepared and reviewed by OpenITI (primary version)",
                         [edition_note, "OpenITI version metadata (.yml): " + ws(yml)])
    write_source(src)
    meta = {
        "id": "riyad-salihin",
        "title_zh": "《義人之園》（利雅德‧薩利欣）",
        "title_orig": "رياض الصالحين من كلام سيد المرسلين",
        "title_en": "Riyāḍ al-Ṣāliḥīn (Gardens of the Righteous)",
        "collection": "hadith",
        "tradition": TRADITION,
        "system": SYSTEM,
        "branch": BRANCH,
        "layer": "primary_text",
        "genre": "classic",
        "authority_zh": ("遜尼派沙斐儀學派學者瑙威（al-Nawawī，1233–1277）依主題編排的聖訓選集，共 372 章（bāb）約 1,900 則，"
                         "每章先引《古蘭經》經文，再列聖訓（多出自布哈里、穆斯林兩部《聖訓實錄》），內容以品德、修身、"
                         "禮儀與宗教生活為主。是遜尼派世界最通行的倫理與修養讀本之一。"),
        "date_zh": "瑙威於 670/1271 年編成；所收聖訓為先知時代（7 世紀）的傳述，於 8–9 世紀的聖訓集中寫定。",
        "languages": ["ar", "en", "zh-Hans"],
        "sources": [S_RIYAD, S_HE_EN, S_HE_ZH],
        "unitization_zh": (f"一章（bāb）一個片段（riyad.<章三位數>）；章首引用的經文與按語為 pre 行，其後一則聖訓一行（ref 為全書聖訓編號 1–1896）。"
                           f"阿拉伯文、英譯或中譯任一超過約 {RIYAD_PART_MAX:,} 字元的章，在聖訓之間切成篇幅相近的數部分"
                           "（.p01、.p02…，group 為該章）；單一聖訓不切開。作者序為 riyad.000。"),
        "coverage": {"complete": True,
                     "scope_zh": "作者序、全部 19 卷（kitāb）372 章、1,896 則聖訓（Arnaʾūṭ 校本的編號）",
                     "excluded_zh": None},
        "translation_note_zh": (f"沒有可自由轉載的完整英譯。約 {n_en} 則聖訓附有 HadeethEnc.com 的英譯、約 {n_zh} 則附有中譯（簡體），"
                                "譯的是該站自己的阿拉伯文本，只在其阿拉伯文本幾乎完整包含於瑙威原文時才附上；"
                                "瑙威的出處說明、詞語解釋與另一傳述沒有翻譯。中文段落說明由整理者依阿拉伯文與譯文轉述。"),
        "notes": [
            f"Branch: {BRANCH} (registry entity); comparison system: islam.",
            "Arabic: OpenITI 0676Nawawi.RiyadSalihin.Shamela0012014-ara1 (primary version), CC BY-NC-SA 4.0. " + edition_note,
            "Ḥadīth numbers: the digital text tags every ḥadīth as 'n/N' (number within the bāb / in the book); N runs 1–1896 "
            "and agrees with the numbering of the Wikisource text and of the common Darussalam/sunnah.com numbering. Numbers "
            f"were assigned by sequence; {len(info['printed_number_mismatches'])} printed numbers are misprints (listed in "
            "curation/phase3/acquire/islam/build_stats.json and in the notes of the affected segments); two ḥadīth (501, 1892) "
            "are numbered inline without the heading tag and were split off at that number.",
            "Cleaning: OpenITI page markers (PageV..P..), milestones (ms..), mARkdown structure marks and the heading tags with "
            "the ḥadīth numbers removed (the number is the line's ref); the hemistich separator %~% replaced by a space; "
            "whitespace collapsed; paragraphs interrupted by a page marker joined; within a ḥadīth all paragraphs form one line "
            "(joined with a space). One duplicate copy of the heading of bāb 228, tagged as a ḥadīth, was dropped. No letters, "
            "vowel signs or punctuation were changed. Qur'an references in square brackets ([البينة: 5]) are the edition's and kept.",
            "Kitāb headings (كتاب الأدب …) are kept in `context`; the bābs before كتاب الأدب have no kitāb heading in this "
            "edition (other editions call this part كتاب المقدمات).",
            f"Translations: HadeethEnc.com English ({he.ver_en}) and Chinese ({he.ver_zh}), field hadith_text only, attached to "
            f"{n_en} (en) / {n_zh} (zh) of 1,896 ḥadīth lines where HadeethEnc's Arabic is >= {RIYAD_MIN_HE:.0%} contained in "
            f"al-Nawawī's text, covers >= {RIYAD_MIN_TXT:.0%} of it, and has no passage of more than {MAX_GAP} letters that is "
            "missing from al-Nawawī's text (as attested by the OpenITI text or by the Wikisource text of the same ḥadīth).",
            f"Lacunae: comparing every ḥadīth with the Wikisource text found {len(lac)} ḥadīth where the OpenITI text lacks a "
            "passage of the witness (" + ", ".join(str(k) for k in sorted(lac)) + "); the passage is quoted in the segment notes; "
            "the Arabic line itself is not changed.",
            "Cross-check: the Arabic Wikisource text of Riyāḍ al-Ṣāliḥīn (CC BY-SA; one page per bāb, numbered 1–1896) was "
            "downloaded and compared ḥadīth by ḥadīth (verify.py); it was not used as the base text because it lacks ḥadīth 90 "
            "(its ḥadīth 89 fuses the beginning of 89 with the end of 90), duplicates 443, and is marked 50% proofread.",
        ],
        **ACQUIRED,
    }
    return meta, segs


# ======================================================================= main
WORK_IDS = ["quran", "nawawi40", "riyad-salihin"]


def remove_uncommitted_segments() -> None:
    """write_work() carries existing records with the same id over unchanged (so that committed
    segments stay immutable).  For a deterministic rebuild, segment files of this group that git
    does not track are removed first; tracked (committed) files are left alone, and their records
    are then carried over by write_work() as the contract requires."""
    import subprocess
    for wid in WORK_IDS:
        p = ROOT / "data/corpus/segments" / f"{wid}.json"
        if not p.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", str(p.relative_to(ROOT))],
                                 capture_output=True, text=True).stdout.strip()
        if tracked:
            print(f"note: {p.relative_to(ROOT)} is tracked by git; its committed records are kept as they are",
                  file=sys.stderr)
            continue
        p.unlink()


def main() -> None:
    remove_uncommitted_segments()
    q_meta, q_segs = build_quran()
    write_work(q_meta, q_segs)
    he = HadeethEnc()
    for src in he.sources():
        write_source(src)
    n_meta, n_segs = build_nawawi40(he)
    write_work(n_meta, n_segs)
    r_meta, r_segs = build_riyad(he)
    write_work(r_meta, r_segs)
    stats["hadeethenc_rows_used"] = {k: sorted(v, key=int) for k, v in he.used.items()}
    STATS_PATH.write_text(json.dumps(stats, ensure_ascii=False, indent=1, default=list) + "\n", encoding="utf-8")
    print(f"quran: {len(q_segs)} segments; nawawi40: {len(n_segs)}; riyad-salihin: {len(r_segs)}")


if __name__ == "__main__":
    main()
