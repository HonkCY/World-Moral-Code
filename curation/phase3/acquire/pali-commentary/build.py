#!/usr/bin/env python3
"""Build the pali-commentary group of World Moral Code (phase 3) from the cached downloads.

    python3 -I curation/phase3/acquire/pali-commentary/fetch.py   # once (network)
    python3 -I curation/phase3/acquire/pali-commentary/build.py   # deterministic, offline

Works: pli-att-dn, pli-att-mn, pli-att-sn, pli-att-an (Sv, Ps, Spk, Mp), pli-att-kp and
pli-att-snp (Paramatthajotikā I–II), pli-att-dhp (Dhammapada-aṭṭhakathā), pli-att-pm
(Kaṅkhāvitaraṇī), pli-vism (Visuddhimagga 1–2), pli-mil (Milindapañha, Pali + Rhys Davids).
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import write_source, write_work  # noqa: E402

import milinda  # noqa: E402
import minor  # noqa: E402
import nikaya  # noqa: E402
import scmap  # noqa: E402
from units import Unit, assign_refs, conventional, conventional_zh, split_parts  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "pali-commentary"
ROMN = CACHE / "tipitaka-xml" / "romn"
BILARA = CACHE / "bilara-data"
SACRED = CACHE / "sacred-texts"
DATE = "2026-11-19"
AGENT = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/pali-commentary/build.py"

SRC_VRI = "vri-cscd-romn-pali-commentary"
SRC_SC = "sc-bilara-ms-reference-pali-commentary"
SRC_RD = "rhysdavids-milinda-sbe35-36"

LINE_META = {"o": {"role": "original", "lang": "pli", "source_id": SRC_VRI}}


# ---------------------------------------------------------------- utilities
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_head(repo: Path) -> str:
    return subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True,
                          text=True, check=True).stdout.strip()


OWN_WORKS = ["pli-att-dn", "pli-att-mn", "pli-att-sn", "pli-att-an", "pli-att-kp", "pli-att-snp",
             "pli-att-dhp", "pli-att-pm", "pli-vism", "pli-mil"]


def clear_previous_build() -> None:
    """write_work() carries over existing records with the same id (committed segments are
    immutable).  This group's own segment files from an earlier, uncommitted run must not be
    carried over, so they are removed first — but never a file that is tracked by git."""
    for wid in OWN_WORKS:
        path = ROOT / "data" / "corpus" / "segments" / f"{wid}.json"
        if not path.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch",
                                  str(path.relative_to(ROOT))], capture_output=True).returncode == 0
        if tracked:
            print(f"NOTE {path.name} is committed: its records are carried over unchanged by write_work()")
        else:
            path.unlink()


def page_span(lines, ed: str) -> tuple[str | None, str | None]:
    return lines[0].first.page_at_start(ed), lines[-1].last.page_at_end(ed)


def fmt_pages(start: str | None, end: str | None, siglum: str) -> str | None:
    if not start:
        return None
    romans = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

    def split(p):
        v, pg = p.split(".")
        return int(v), int(pg)

    v1, p1 = split(start)
    v2, p2 = split(end or start)
    vol = lambda v: romans[v] if 0 < v < len(romans) else ""  # noqa: E731
    head = f"{siglum} {vol(v1)} ".replace("  ", " ") if v1 else f"{siglum} "
    if (v1, p1) == (v2, p2):
        return f"{head}{p1}"
    if v1 == v2:
        return f"{head}{p1}–{p2}"
    return f"{head}{p1}–{vol(v2)} {p2}"


def para_range(lines) -> str | None:
    ns = [ln.n for ln in lines if ln.n]
    if not ns:
        return None
    return ns[0] if len(ns) == 1 else f"{ns[0]}–{ns[-1]}"


def uid_range(uids: list[str], fmt) -> str:
    """['sn1.55', 'sn1.56', 'sn1.57'] → 'SN 1.55–57'; ['an5.272', …, 'an5.294-302'] → 'AN 5.272–302';
    ['sn2.30', 'sn3.1'] → 'SN 2.30–3.1'."""
    if len(uids) == 1:
        return fmt(uids[0])
    first, last = uids[0], uids[-1]
    fnum = re.sub(r"^[a-z]+", "", first)
    lnum = re.sub(r"^[a-z]+", "", last)
    lend = re.findall(r"\d+", lnum)[-1]
    if "." in fnum and "." in lnum and fnum.split(".")[0] != lnum.split(".")[0]:
        return f"{fmt(first)}–{lnum.split('.')[0]}.{lend}"
    return f"{fmt(first)}–{lend}"


# -------------------------------------------------------------- work specs
COMMON_NOTES = [
    "Pali text: VRI Chaṭṭha Saṅgāyana Tipiṭaka (CSCD), romanised XML from the GitHub mirror "
    "VipassanaTech/tipitaka-xml (romn/), commit recorded in the source record.",
    "Cleaning: <note> variant readings (with edition sigla) removed together with the space before "
    "them; <pb> page breaks (P = PTS, M = Myanmar, V = VRI, T = Thai) removed from the text and kept "
    "only as locators; the paragraph number printed at the start of a paragraph (paranum + dot) removed "
    "from the text (it is the line ref); bold lemma markup and all other tags stripped; whitespace "
    "collapsed.  No other character was changed.",
    "Lines: one line per paragraph, heading, or stanza (gatha1…gathalast joined with one space); "
    "ref = CSCD paragraph number (n); unnumbered lines get '<n>.<k>' after numbered paragraph n of the "
    "same unit, '0.<k>' before the unit's first numbered paragraph; a number repeated inside a unit is "
    "treated as a continuation.  Every line of the CSCD book (or of the part used; headings, colophons, "
    "end-of-section lines included) is in exactly one segment.",
    "locators.on = segment-group id of the commented text in the sutta works' scheme "
    "('pli.<SuttaCentral uid>'); locators.on_all lists every group touched when a unit comments on "
    "several suttas.  pts = page range of the PTS edition (CSCD <pb ed='P'>), vri = VRI print pages.",
]

NIKAYAS = {
    "dn": dict(work="pli-att-dn", files=["s0101a", "s0102a", "s0103a"], siglum="Sv",
               title_orig="Sumaṅgalavilāsinī (Dīghanikāya-aṭṭhakathā)", title_en="Commentary on the Long Discourses (Sumaṅgalavilāsinī)",
               title_zh="長部注（Sumaṅgalavilāsinī）", zh="長部注", on="pli-dn",
               book="Sumaṅgalavilāsinī", scope="全書：Ganthārambhakathā 與 Nidānakathā（第一結集）、34 經之注、Nigamanakathā。"),
    "mn": dict(work="pli-att-mn", files=["s0201a", "s0202a", "s0203a"], siglum="Ps",
               title_orig="Papañcasūdanī (Majjhimanikāya-aṭṭhakathā)", title_en="Commentary on the Middle-Length Discourses (Papañcasūdanī)",
               title_zh="中部注（Papañcasūdanī）", zh="中部注", on="pli-mn",
               book="Papañcasūdanī", scope="全書：Ganthārambhakathā、Nidānakathā、152 經之注、Nigamanakathā。"),
    "sn": dict(work="pli-att-sn", files=["s0301a", "s0302a", "s0303a", "s0304a", "s0305a"], siglum="Spk",
               title_orig="Sāratthappakāsinī (Saṃyuttanikāya-aṭṭhakathā)", title_en="Commentary on the Connected Discourses (Sāratthappakāsinī)",
               title_zh="相應部注（Sāratthappakāsinī）", zh="相應部注", on="pli-sn",
               book="Sāratthappakāsinī", scope="全書五品（Sagāthā、Nidāna、Khandha、Saḷāyatana、Mahā）全部經注，含 Ganthārambhakathā 與 Nigamanakathā。"),
    "an": dict(work="pli-att-an", files=["s0401a", "s0402a", "s0403a", "s0404a"], siglum="Mp",
               title_orig="Manorathapūraṇī (Aṅguttaranikāya-aṭṭhakathā)", title_en="Commentary on the Numerical Discourses (Manorathapūraṇī)",
               title_zh="增支部注（Manorathapūraṇī）", zh="增支部注", on="pli-an",
               book="Manorathapūraṇī", scope="全書一集至十一集全部注釋，含 Ganthārambhakathā、Etadagga 諸長老傳與 Nigamanakathā。"),
}

KKH_CLASS = {"pj": ("Pārājika", "波羅夷"), "ss": ("Saṅghādisesa", "僧殘"), "ay": ("Aniyata", "不定"),
             "np": ("Nissaggiya pācittiya", "捨墮"), "pc": ("Pācittiya", "單墮"),
             "pd": ("Pāṭidesanīya", "悔過"), "sk": ("Sekhiya", "眾學"), "as": ("Adhikaraṇasamatha", "滅諍")}


# ------------------------------------------------------------ segment maker
def make_segments(units: list[Unit], *, work: str, prefix: str, siglum: str, zh: str, src_note_ed="P",
                  target_fmt=None, target_zh=None, extra_loc=None) -> list[dict]:
    """Cut units into ≤5,000-character parts and build line-aligned segments; units with the same
    key share one group (pli-att.<key>) and their parts are numbered .p01, .p02 … in text order."""
    plan = []                      # (unit, part line indices, part number, parts in unit)
    for u in units:
        u.refs = assign_refs(u.lines)
        parts = split_parts(u.lines)
        for pi, idx in enumerate(parts, 1):
            plan.append((u, idx, pi, len(parts)))
    count = {}
    for u, *_ in plan:
        count[u.key] = count.get(u.key, 0) + 1
    seen = {}
    segs = []
    for u, idx, upos, utotal in plan:
        seen[u.key] = seen.get(u.key, 0) + 1
        k, n = seen[u.key], count[u.key]
        lines = [u.lines[i] for i in idx]
        sid = f"{prefix}{u.key}" + (f".p{k:02d}" if n > 1 else "")
        ptxt = f" ({upos}/{utotal})" if utotal > 1 else ""
        heading = u.heading or (u.context[-1] if u.context else u.key)
        # the inner sub-heading in force at the start of this part (long units only)
        hidx = next((i for i, ln in enumerate(u.lines) if ln.kind == "heading" and ln.text == heading), -1)
        sub = None
        if utotal > 1:
            for i in range(hidx + 1, idx[0] + 1):
                if u.lines[i].kind == "heading":
                    sub = u.lines[i].text
        if sub:
            ptxt = f"{ptxt} · {sub}"
        tgt = target_fmt(u) if target_fmt else None
        tgt_zh = target_zh(u) if target_zh else None
        label = f"{siglum} {tgt} – {heading}{ptxt}" if tgt else f"{siglum} – {heading}{ptxt}"
        ptxt_zh = ptxt.replace(" (", "（").replace(")", "）").replace(" · ", "・")
        label_zh = f"{zh}・{tgt_zh}・{heading}{ptxt_zh}" if tgt_zh else f"{zh}・{heading}{ptxt_zh}"
        pts = fmt_pages(*page_span(lines, "P"), siglum) if src_note_ed == "P" else None
        vri = fmt_pages(*page_span(lines, "V"), "VRI")
        mya = fmt_pages(*page_span(lines, "M"), "Mya")
        files = sorted({b.file for ln in lines for b in ln.blocks})
        pr = para_range(lines)
        loc = {"conventional": pts or vri or f"{files[0]} ¶{pr}"}
        if pts:
            loc["pts"] = pts
        if vri:
            loc["vri"] = vri
        if mya:
            loc["myanmar"] = mya
        loc["cscd"] = f"{'+'.join(files)}" + (f" ¶{pr}" if pr else "")
        if u.on:
            loc["on"] = "pli." + u.on[0]
            if len(u.on) > 1:
                loc["on_all"] = ["pli." + x for x in u.on]
        if extra_loc:
            loc.update(extra_loc(u))
        seg = {"id": sid, "work": work, "label": label, "label_zh": label_zh,
               "tradition": "buddhism", "system": "theravada", "locators": loc,
               "group": f"{prefix}{u.key}",
               "context": [c for c in u.context if c] + ([heading] if heading not in u.context else []) + ([sub] if sub else []),
               "line_meta": LINE_META,
               "lines": [{"ref": u.refs[i], "o": u.lines[i].text} for i in idx]}
        segs.append(seg)
    ids = [s["id"] for s in segs]
    assert len(ids) == len(set(ids)), "duplicate segment ids"
    return segs


# ------------------------------------------------------------------ sources
def write_sources() -> dict:
    files = sorted(ROMN.glob("*.xml"))
    vri = {
        "id": SRC_VRI,
        "title": "Chaṭṭha Saṅgāyana Tipiṭaka (CSCD) — Aṭṭhakathā, Visuddhimagga, Dvemātikā/Kaṅkhāvitaraṇī, "
                 "Milindapañha and the mūla books they comment on, romanised XML (Vipassana Research Institute)",
        "urls": ["https://github.com/VipassanaTech/tipitaka-xml/tree/main/romn", "https://tipitaka.org/romn/"],
        "retrieved_at": DATE,
        "version": f"VipassanaTech/tipitaka-xml main@{git_head(CACHE / 'tipitaka-xml')}",
        "sha256": {f"romn/{p.name}": sha256(p) for p in files},
        "edition": "Chaṭṭha Saṅgāyana Tipiṭaka 4.0 (VRI), Roman-script XML (UTF-16, TEI-like); "
                   "paragraph numbers and page milestones of the PTS, Myanmar, VRI and Thai editions",
        "translator": None, "language": "pli",
        "license": "Free for non-commercial use with attribution: 'These files are made freely available for "
                   "non-commericial [sic] use. Please attribute Vipassana Research Institute when incorporating "
                   "these files into your projects.' (README.md of the VipassanaTech/tipitaka-xml repository); "
                   "tipitaka.org footer: 'Copyright Vipassana Research Institute'.  The Pali texts themselves are "
                   "public domain; the terms apply to VRI's digital edition.",
        "license_url": "https://github.com/VipassanaTech/tipitaka-xml/blob/main/README.md",
        "redistributable": "non_commercial",
        "attribution": "Vipassana Research Institute (VRI), Chaṭṭha Saṅgāyana Tipiṭaka, tipitaka.org",
        "notes": ["Fetched with a blobless sparse git clone of only the files listed in sha256 (fetch.py).",
                  "Mūla books (*.mul.xml) and tree.json were used only to check structure and paragraph "
                  "numbering; vin04t.nrf.xml also contains the Dvemātikāpāḷi (both Pātimokkhas), which is not "
                  "used — only its Kaṅkhāvitaraṇī part is.",
                  "Same edition as any other group's VRI/CSCD record; this id is group-specific only to avoid "
                  "parallel writes to one file."],
    }
    write_source(vri)
    ref_files = sorted((BILARA / "reference" / "pli" / "ms").rglob("*.json")) + \
        sorted((BILARA / "root" / "pli" / "ms").rglob("*.json"))
    h = hashlib.sha256()
    for p in ref_files:
        h.update(str(p.relative_to(BILARA)).encode() + b"\0" + p.read_bytes() + b"\0")
    sc = {
        "id": SRC_SC,
        "title": "SuttaCentral bilara-data: Mahāsaṅgīti reference tables (msdiv paragraph numbers, PTS pages) "
                 "and root-text headings — used only to map CSCD paragraph numbers to SuttaCentral uids",
        "urls": ["https://github.com/suttacentral/bilara-data/tree/published/reference/pli/ms"],
        "retrieved_at": DATE,
        "version": f"suttacentral/bilara-data published@{git_head(BILARA)}",
        "sha256": {"reference/pli/ms + root/pli/ms (sorted path\\0content\\0 concatenation)": h.hexdigest()},
        "edition": "Mahāsaṅgīti Tipiṭaka (SuttaCentral)", "translator": None, "language": "pli",
        "license": "SuttaCentral releases its Bilara data under CC0 1.0 (bilara-data LICENSE.md, "
                   "https://suttacentral.net/licensing).  Only factual reference data (paragraph numbers, page "
                   "references, text ids and titles) is used here; no text of this source is reproduced.",
        "license_url": "https://github.com/suttacentral/bilara-data/blob/published/LICENSE.md",
        "redistributable": "yes",
        "attribution": "SuttaCentral",
        "notes": ["No text from this source appears in any segment; it provides locators only "
                  "(locators.on / on_all, Milindapañha uids mil1…mil8).",
                  f"{len(ref_files)} JSON files hashed."],
    }
    write_source(sc)
    pages = sorted(SACRED.rglob("*.htm"))
    rd = {
        "id": SRC_RD,
        "title": "T. W. Rhys Davids (tr.), The Questions of King Milinda, Parts I–II (Sacred Books of the East "
                 "35, 36), Internet Sacred Text Archive transcription",
        "urls": ["https://archive.sacred-texts.com/bud/sbe35/index.htm",
                 "https://archive.sacred-texts.com/bud/sbe36/index.htm",
                 "https://sacred-texts.com/bud/milinda.htm"],
        "retrieved_at": DATE,
        "version": "Oxford: Clarendon Press 1890 (SBE 35) and 1894 (SBE 36); sacred-texts.com scan May 2003, "
                   "John B. Hare, redactor",
        "sha256": {f"{p.parent.name}/{p.name}": sha256(p) for p in pages},
        "edition": "Sacred Books of the East vols. 35–36, translated from Trenckner's PTS edition (1880); "
                   "Trenckner page numbers in brackets",
        "translator": "T. W. Rhys Davids", "language": "en",
        "license": "Translation public domain (published 1890 and 1894).  Transcription: 'This text is in the "
                   "public domain. These files may be used for any non-commercial purpose, provided this notice "
                   "of attribution is left intact.' (title pages sbe3500.htm / sbe3600.htm, 'Scanned at "
                   "sacred-texts.com, May 2003. John B. Hare, Redactor.')",
        "license_url": "https://archive.sacred-texts.com/bud/sbe35/sbe3500.htm",
        "redistributable": "non_commercial",
        "attribution": "T. W. Rhys Davids (tr.); Internet Sacred Text Archive (sacred-texts.com), John B. Hare",
        "notes": ["Static pages of the archived site (archive.sacred-texts.com) were used; the redesigned "
                  "sacred-texts.com serves the same text in a JavaScript application.",
                  "Pages sbe3503–3515 and sbe3603–3615 (Books I–VII) are used; the translator's introductions, "
                  "footnotes, the appendix 'Devadatta in the Gâtakas' and addenda are not."],
    }
    write_source(rd)
    return {"vri_files": len(files), "bilara_files": len(ref_files), "sacred_pages": len(pages)}


# ------------------------------------------------------------- the nikāyas
def build_nikayas(msmap) -> dict:
    out = {}
    for nik, spec in NIKAYAS.items():
        units = nikaya.nikaya_units([ROMN / f"{f}.att.xml" for f in spec["files"]], nik, msmap)
        anomalies = list(nikaya.nikaya_units.anomalies)
        for u in units:
            if u.kind in ("intro", "nigamana"):
                u.key = f"{nik}.{u.kind}"
            elif u.kind == "other":
                raise ValueError(f"{nik}: unit without target: {u.heading} {u.lines[0].text[:60]}")
            else:
                u.key = u.on[0]
            u.context = [spec["book"]] + [c for c in u.context if c not in ("Dīghanikāye", "Majjhimanikāye",
                                                                             "Saṃyuttanikāye", "Aṅguttaranikāye")]

        def tgt(u, f=conventional):
            return uid_range(u.on, f) if u.on and u.kind == "sutta" else None

        segs = make_segments(units, work=spec["work"], prefix="pli-att.", siglum=spec["siglum"], zh=spec["zh"],
                             target_fmt=tgt, target_zh=lambda u: tgt(u, conventional_zh))
        meta = {
            "id": spec["work"], "title_zh": spec["title_zh"], "title_orig": spec["title_orig"],
            "title_en": spec["title_en"], "collection": "pali-atthakatha", "tradition": "buddhism",
            "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
            "commentary_on": spec["on"], "interpreter": "buddhaghosa",
            "authority_zh": "上座部大寺派的正統義疏（aṭṭhakathā），地位次於三藏聖典；傳統上歸於覺音（Buddhaghosa）依古僧伽羅文注釋以巴利文編成。"
                            "作者歸屬依傳統記載；現代學界大致接受四部尼柯耶注為覺音或其學圈所編，惟各書歸屬程度不一。",
            "date_zh": "約西元 5 世紀上半，斯里蘭卡阿努拉德普拉大寺（Mahāvihāra）；所據古僧伽羅文注釋更早。",
            "languages": ["pli"], "sources": [SRC_VRI, SRC_SC],
            "unitization_zh": "一部被注之經（或 SuttaCentral 的一個經號範圍）為一組（group = pli-att.<SuttaCentral uid>），"
                              "依 CSCD 的經注標題切分；無經注標題的品（如增支部各品注）依段號所對應的 SuttaCentral 經號切分。"
                              "超過約 5,000 字元者在段落（含標題、偈頌）邊界切成 .p01、.p02…，優先在小標題前切。",
            "coverage": {"complete": True, "scope_zh": spec["scope"], "excluded_zh": None},
            "translation_note_zh": "只有巴利原文；目前沒有可自由授權的完整英譯或中譯，中文轉述須由整理者依巴利原文撰寫。",
            "notes": COMMON_NOTES + [
                "SuttaCentral uid mapping: CSCD commentary paragraph n refers to mūla paragraph n; mūla "
                "paragraph → uid via SuttaCentral's msdiv tables (checked: 3,269 of 3,284 CSCD mūla sutta "
                "headings match the SC title; the rest are SC range uids and peyyāla titles)."]
                + [f"Paragraph-number anomaly: {a}" for a in anomalies]
                + (["Each Nipāta book opens with <p rend='centre' n='0'>. Namo tassa …</p>: the paragraph "
                    "number 0 was lost in the source and only its dot remains; that dot is removed and the line "
                    "is treated as unnumbered (the only change beyond the cleaning listed above)."]
                   if nik == "an" else []),
            "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
        }
        write_work(meta, segs)
        out[spec["work"]] = {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units),
                             "anomalies": anomalies}
    return out


# ------------------------------------------------------- Khp-a and Snp-a
def build_pj() -> dict:
    out = {}
    units = minor.khp_units(ROMN / "s0501a.att.xml")
    segs = make_segments(units, work="pli-att-kp", prefix="pli-att.", siglum="Pj I", zh="小誦注",
                         target_fmt=lambda u: conventional(u.on[0]) if u.on else None,
                         target_zh=lambda u: conventional_zh(u.on[0]) if u.on else None)
    meta = {
        "id": "pli-att-kp", "title_zh": "小誦注（Paramatthajotikā I）",
        "title_orig": "Paramatthajotikā I (Khuddakapāṭha-aṭṭhakathā)",
        "title_en": "Commentary on the Minor Readings (Paramatthajotikā I)", "collection": "pali-atthakatha",
        "tradition": "buddhism", "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": "pli-kp", "interpreter": "buddhaghosa",
        "authority_zh": "上座部大寺派注釋書。傳統歸於覺音；現代學者（如 von Hinüber）多認為 Paramatthajotikā 並非覺音所作，作者歸屬存疑。",
        "date_zh": "約西元 5–6 世紀，斯里蘭卡。",
        "languages": ["pli"], "sources": [SRC_VRI],
        "unitization_zh": "小誦九篇各為一組（pli-att.kp1…kp9），另有 Ganthārambhakathā 與 Nigamanakathā；超過約 5,000 字元者在段落邊界切成數節。",
        "coverage": {"complete": True, "scope_zh": "全書：序、九篇之注、結語。", "excluded_zh": None},
        "translation_note_zh": "只有巴利原文（Ñāṇamoli 英譯仍受版權保護，未採用）。",
        "notes": COMMON_NOTES + ["Khp paragraph numbers restart in every text; the commented text is taken from the "
                                 "chapter heading ('5. Maṅgalasuttavaṇṇanā' → kp5)."],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    out["pli-att-kp"] = {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units)}

    units = minor.snp_units(ROMN / "s0505a.att.xml")
    segs = make_segments(units, work="pli-att-snp", prefix="pli-att.", siglum="Pj II", zh="經集注",
                         target_fmt=lambda u: conventional(u.on[0]) if u.on else None,
                         target_zh=lambda u: conventional_zh(u.on[0]) if u.on else None)
    meta = {
        "id": "pli-att-snp", "title_zh": "經集注（Paramatthajotikā II）",
        "title_orig": "Paramatthajotikā II (Suttanipāta-aṭṭhakathā)",
        "title_en": "Commentary on the Sutta Nipāta (Paramatthajotikā II)", "collection": "pali-atthakatha",
        "tradition": "buddhism", "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": "pli-snp", "interpreter": "buddhaghosa",
        "authority_zh": "上座部大寺派注釋書。傳統歸於覺音；現代學者多認為 Paramatthajotikā 非覺音所作，作者歸屬存疑。",
        "date_zh": "約西元 5–6 世紀，斯里蘭卡。",
        "languages": ["pli"], "sources": [SRC_VRI],
        "unitization_zh": "一經之注為一組（pli-att.snp1.1…snp5.19；彼岸道品的 Vatthugāthā、讚偈、隨誦偈各為一組），"
                          "超過約 5,000 字元者在段落邊界切成數節。",
        "coverage": {"complete": True, "scope_zh": "全書：序、五品 73 單元之注、結語。", "excluded_zh": None},
        "translation_note_zh": "只有巴利原文（Bodhi 英譯受版權保護，未採用）。",
        "notes": COMMON_NOTES + [
            "Sutta from the CSCD heading and its position in the vagga; Pārāyanavagga: Vatthugāthā = snp5.1, "
            "the sixteen questions = snp5.2–5.17, Pārāyanatthutigāthā = snp5.18, Pārāyanānugītigāthā = snp5.19 "
            "(checked against the verse numbers of the mūla book s0505m.mul.xml: the first numbered paragraph "
            "of every unit falls in the right sutta).",
            "In the CSCD commentary the last paragraph number of a sutta's commentary often repeats the first "
            "verse number of the next sutta; locators.on is taken from the heading, not from those numbers."],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    out["pli-att-snp"] = {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units)}
    return out


# ------------------------------------------------------------ Dhammapada-a
def build_dhp() -> dict:
    units = minor.dhp_units(ROMN / "s0502a.att.xml")

    def verses(u):
        if getattr(u, "verses", None):
            a, b = u.verses
            return f"{a}" if a == b else f"{a}–{b}"
        return None

    def extra(u):
        out = {}
        if getattr(u, "verses", None):
            out["dhp_verses"] = verses(u)
            v = minor.head_numbers(u.context[-1])[0]
            s = minor.head_numbers(u.heading)[0]
            out["story"] = f"{v}.{s}"
        return out

    segs = make_segments(units, work="pli-att-dhp", prefix="pli-att.", siglum="Dhp-a", zh="法句經注",
                         target_fmt=lambda u: f"Dhp {verses(u)}" if verses(u) else None,
                         target_zh=lambda u: f"法句 {verses(u)}" if verses(u) else None, extra_loc=extra)
    meta = {
        "id": "pli-att-dhp", "title_zh": "法句經注（Dhammapada-aṭṭhakathā）", "title_orig": "Dhammapada-aṭṭhakathā",
        "title_en": "Commentary on the Dhammapada (Dhammapada-aṭṭhakathā)", "collection": "pali-atthakatha",
        "tradition": "buddhism", "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": "pli-dhp", "interpreter": "atthakatha-anon",
        "authority_zh": "上座部注釋書，以因緣故事（vatthu）說明每首偈的說法場合與義理，在南傳地區講經教化中影響極大。"
                        "傳統常歸於覺音，現代學界多認為作者不詳（約 5 世紀以後編成）。",
        "date_zh": "約西元 5–6 世紀編成，斯里蘭卡；故事材料更早。",
        "languages": ["pli"], "sources": [SRC_VRI],
        "unitization_zh": "一則故事（vatthu）為一組，編號為「品.故事」（pli-att.dhp.01.01 = 第 1 品第 1 則，與 Burlingame 英譯編號相同），"
                          "locators.dhp_verses 記錄所釋偈號，locators.on 指向該品在 SuttaCentral 的範圍（pli.dhp1-20 等）；"
                          "超過約 5,000 字元者在段落邊界切成數節。",
        "coverage": {"complete": True, "scope_zh": "全書：序、26 品 305 則故事（涵蓋 423 偈）、結語。", "excluded_zh": None},
        "translation_note_zh": "只有巴利原文（Burlingame 1921 英譯在美國以外的版權狀態未逐一確認，本次未採用）。",
        "notes": COMMON_NOTES + [
            "In the Dhp-a the paragraph numbers of the stories are Dhammapada verse numbers (checked: the 305 "
            "stories cover verses 1–423; verse 416 is explained twice, by the Jotika and the Jaṭila stories).  "
            "The numbers in the Ganthārambhakathā are stanza numbers of the preface, not verses."],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    return {"pli-att-dhp": {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units)}}


# ---------------------------------------------------------- Kaṅkhāvitaraṇī
# Rule ids of the Kaṅkhāvitaraṇī units → segment groups of the Vinaya works (pli.vin.bu.*,
# pli.vin.bi.*, SuttaCentral's Vibhaṅga division): rules that the Vibhaṅga treats as one unit
# share a group; bhikkhunī rules shared with the bhikkhus have no Bhikkhunīvibhaṅga section of
# their own and point to the bhikkhu rule; the Bhikkhunīvibhaṅga has only sekhiya 1 and 75.
VIN_COMBINED = {("bu", "as"): (1, 7), ("bi", "as"): (1, 7), ("bi", "pd"): (2, 8), ("bi", "pc"): (91, 93)}
VIN_SHARED_BI = {"pj01": "bu.pj01", "pj02": "bu.pj02", "pj03": "bu.pj03", "pj04": "bu.pj04",
                 "ss07": "bu.ss05", "ss08": "bu.ss08", "ss09": "bu.ss09", "ss14": "bu.ss10",
                 "ss15": "bu.ss11", "ss16": "bu.ss12", "ss17": "bu.ss13"}


def vinaya_groups(rule_ids: list[str]) -> list[str]:
    out = []
    for rid in rule_ids:
        _, side, r = rid.split(".")
        cls, num = re.match(r"([a-z]+)(\d+)", r).groups()
        num = int(num)
        g = None
        comb = VIN_COMBINED.get((side, cls))
        if comb and comb[0] <= num <= comb[1]:
            g = f"vin.{side}.{cls}{comb[0]:02d}-{comb[1]:02d}"
        elif side == "bi" and r in VIN_SHARED_BI:
            g = "vin." + VIN_SHARED_BI[r]
        elif side == "bi" and cls == "sk":
            g = f"vin.bi.sk{num:02d}" if num in (1, 75) else None
        elif side == "bi" and cls == "pc" and num > 96:
            g = None                      # shared pācittiyas 97–166: no Bhikkhunīvibhaṅga section
        else:
            g = rid
        if g and g not in out:
            out.append(g)
    return out


def build_kkh() -> dict:
    units = minor.kkh_units(ROMN / "vin04t.nrf.xml")
    for u in units:
        u.rules = list(u.on)
        u.on = vinaya_groups(u.rules)

    def rule_label(u, zh=False):
        if not u.rules:
            return None
        side = "bi" if ".bi." in u.rules[0] else "bu"
        cls = re.sub(r"\d+$", "", u.rules[0].split(".")[-1])
        nums = [int(re.search(r"\d+$", x).group()) for x in u.rules]
        rng = f"{nums[0]}" if len(nums) == 1 else f"{nums[0]}–{nums[-1]}"
        en, z = KKH_CLASS[cls]
        if zh:
            return f"{'比丘尼' if side == 'bi' else '比丘'}{z} {rng}"
        return f"{'Bhikkhunī ' if side == 'bi' else ''}{en} {rng}"

    def rules_loc(u):
        if not u.rules:
            return {}
        out = {"rules": rule_label(u)}
        if not u.on:
            out["on_note"] = "shared bhikkhunī pācittiyas 97–166: no Bhikkhunīvibhaṅga section of their own"
        return out

    segs = make_segments(units, work="pli-att-pm", prefix="pli-att.", siglum="Kkh", zh="波羅提木叉注",
                         target_fmt=rule_label, target_zh=lambda u: rule_label(u, True), extra_loc=rules_loc)
    meta = {
        "id": "pli-att-pm", "title_zh": "波羅提木叉注（Kaṅkhāvitaraṇī）",
        "title_orig": "Kaṅkhāvitaraṇī (Mātikaṭṭhakathā, Pātimokkha-aṭṭhakathā)",
        "title_en": "Commentary on the Pātimokkha (Kaṅkhāvitaraṇī)", "collection": "pali-atthakatha",
        "tradition": "buddhism", "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": "pli-vin-bu", "interpreter": "buddhaghosa",
        "authority_zh": "上座部大寺派對比丘與比丘尼波羅提木叉（戒經）的標準注釋，逐條說明戒條的制定因緣、構成要件（aṅga）、"
                        "犯與不犯；傳統歸於覺音，應 Soṇa 長老之請而作。",
        "date_zh": "約西元 5 世紀，斯里蘭卡。",
        "languages": ["pli"], "sources": [SRC_VRI],
        "unitization_zh": "一條（或標題所合併的數條）戒之注為一組：比丘戒 pli-att.kkh.pj01…，比丘尼戒 pli-att.kkh.bi.pj05…；"
                          "另有 Ganthārambhakathā、Nidānavaṇṇanā（戒經序）、僧殘結語與 Nigamanakathā。"
                          "locators.on 依「pli.vin.bu.pj01」式戒條編號（比丘尼戒為 pli.vin.bi.*，依比丘尼波羅提木叉編號）。",
        "coverage": {"complete": True, "scope_zh": "Kaṅkhāvitaraṇī 全書（比丘與比丘尼波羅提木叉之注）。",
                     "excluded_zh": "同一 CSCD 檔（vin04t.nrf.xml）前半的 Dvemātikāpāḷi（兩部戒經本文）屬律藏根本文，不在本作品內。"},
        "translation_note_zh": "只有巴利原文。",
        "notes": COMMON_NOTES + [
            "Rule numbering: nissaggiya and pācittiya headings restart in every vagga; numbers are made "
            "continuous with the vagga offsets of the Pātimokkha (bhikkhu pc: 1, 11, …, 71 (12 rules), 83; "
            "bhikkhunī pc: 1, 11, …, 71 (13 rules), 84).  locators.rules gives the rule numbers a unit covers.",
            "locators.on follows the Vinaya works' groups (pli.vin.bu.pj01 …, pli.vin.bi.pj05 …): rules the "
            "Vibhaṅga treats as one unit point to the combined group (as01-07, bhikkhunī pd02-08 and pc91-93); "
            "bhikkhunī rules shared with the bhikkhus have no Bhikkhunīvibhaṅga section and point to the bhikkhu "
            "rule (bhikkhunī pj 1–4 → bhikkhu pj 1–4; ss 7, 8, 9 → bhikkhu ss 5, 8, 9; ss 14–17 → bhikkhu ss "
            "10–13); the bhikkhunī sekhiyas point to sk01/sk75 (the only ones SuttaCentral's Bhikkhunīvibhaṅga "
            "has); the shared bhikkhunī pācittiyas 97–166 have no target (locators.on_note).",
            "commentary_on = pli-vin-bu as assigned; the bhikkhunī part comments on the Bhikkhunī Pātimokkha "
            "(locators.on pli.vin.bi.*)."],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    return {"pli-att-pm": {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units)}}


# ------------------------------------------------------------ Visuddhimagga
VISM_ZH = {1: "說戒品", 2: "說頭陀支品"}


def build_vism() -> dict:
    units = minor.vism_units(ROMN / "e0101n.mul.xml")
    for u in units:
        u.context = ["Visuddhimagga"] + [c for c in u.context if c != "Visuddhimagga"]

    def chap(u):
        return int(u.key.split(".")[0])

    segs = make_segments(units, work="pli-vism", prefix="pli-vism.", siglum="Vism", zh="清淨道論", src_note_ed="V",
                         target_fmt=lambda u: f"{chap(u)}", target_zh=lambda u: f"第 {chap(u)} 品 {VISM_ZH[chap(u)]}")
    meta = {
        "id": "pli-vism", "title_zh": "清淨道論（第 1–2 品）", "title_orig": "Visuddhimagga (Sīlaniddesa, Dhutaṅganiddesa)",
        "title_en": "The Path of Purification, chapters 1–2 (Virtue; Ascetic Practices)", "collection": "pali-atthakatha",
        "tradition": "buddhism", "system": "theravada", "layer": "tradition_commentary", "genre": "commentary",
        "commentary_on": None, "interpreter": "buddhaghosa",
        "authority_zh": "覺音所撰的上座部修行與教義總綱（戒、定、慧），大寺派正統見解的總結，後世上座部的權威論書；"
                        "第 1 品詳論戒（sīla）的定義、利益、分類與清淨，第 2 品論十三頭陀支。",
        "date_zh": "約西元 430 年前後，斯里蘭卡阿努拉德普拉大寺。",
        "languages": ["pli"], "sources": [SRC_VRI],
        "unitization_zh": "依 CSCD 小標題，一節（kathā）為一組：pli-vism.01.00 為卷首 Nidānādikathā（傳統上屬第 1 品導言），"
                          "pli-vism.01.01–01.11 為第 1 品各節，pli-vism.02.01–02.14 為第 2 品十三頭陀支與總論；"
                          "超過約 5,000 字元者在段落邊界切成數節。",
        "coverage": {"complete": True, "scope_zh": "卷首 Nidānādikathā 與第 1 品（Sīlaniddesa）、第 2 品（Dhutaṅganiddesa）全文。",
                     "excluded_zh": "第 3–23 品不在本次指派範圍。"},
        "translation_note_zh": "只有巴利原文（Ñāṇamoli 英譯受版權保護，未採用）。",
        "notes": COMMON_NOTES + [
            "The CSCD Visuddhimagga has no PTS page milestones; locators give VRI and Myanmar pages and CSCD "
            "paragraph numbers (which differ from Ñāṇamoli's chapter.paragraph numbering)."],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    return {"pli-vism": {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units)}}


# ------------------------------------------------------------- Milindapañha
def build_milinda() -> dict:
    import json
    titles = {}
    for f in sorted((BILARA / "root" / "pli" / "ms" / "sutta" / "kn" / "mil").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        hs = [v.strip() for k, v in d.items() if re.search(r":0\.\d+$", k) and v.strip()]
        titles[f.name.split("_")[0]] = hs[-1] if hs else ""
    units = milinda.pali_units(ROMN / "s0518m.nrf.xml", titles)
    assert sorted(u.key for u in units) == sorted(titles), "Milinda units ≠ SuttaCentral uids"
    files = [(SACRED / "sbe35" / f"sbe35{i:02d}.htm", 35) for i in range(3, 16)] + \
            [(SACRED / "sbe36" / f"sbe36{i:02d}.htm", 36) for i in range(3, 16)]
    paras = milinda.english_paragraphs(files)
    starts = milinda.align(units, paras)
    ends = starts[1:] + [len(paras)]
    emarks = [(pg, p.pos + q) for p in paras for pg, q in p.tmarks]
    YI = milinda.page_interval([p.pos for p in paras], emarks)

    # Pali coordinates of every line start (for part boundaries)
    pos = 0
    line_pos, pmarks = {}, []
    for u in units:
        for ln in u.lines:
            line_pos[id(ln)] = pos
            pmarks += [(pg, pos + p) for pg, p in milinda.line_markers(ln)]
            pos += len(ln.text) + 1
    count = {}
    segs = []
    omitted = []
    def english_cuts(u, parts, a: int, b: int) -> list[int]:
        """English paragraph index where every Pali part starts (monotone DP on the Trenckner
        coordinate); b = no English left for that part."""
        cuts = [a]
        if len(parts) > 1:
            xs = milinda.page_scale([line_pos[id(u.lines[idx[0]])] for idx in parts[1:]], pmarks, 0)
            cand = list(range(a + 1, b + 1))
            K, INF = len(xs), float("inf")
            dp = [[INF] * len(cand) for _ in range(K)]
            bk = [[0] * len(cand) for _ in range(K)]

            def dist(j, x):
                if j >= b:
                    return 2.0
                lo, hi = YI[j]
                pen = 0.0 if (paras[j].number is not None or paras[j].kind == "heading") else 0.15
                return max(lo - x, 0.0, x - hi) + pen

            for k in range(K):
                for ci, j in enumerate(cand):
                    c = dist(j, xs[k])
                    if k == 0:
                        dp[k][ci] = c
                        continue
                    best, arg = INF, 0
                    for cj in range(ci + 1 if j == b else ci):       # strictly earlier, or both at b
                        if dp[k - 1][cj] < best:
                            best, arg = dp[k - 1][cj], cj
                    dp[k][ci] = best + c
                    bk[k][ci] = arg
            ci = min(range(len(cand)), key=lambda c: dp[K - 1][c])
            chosen = [0] * K
            for k in range(K - 1, -1, -1):
                chosen[k] = cand[ci]
                ci = bk[k][ci]
            cuts += chosen
        return cuts + [b]

    OMIT = re.compile(r"best consulted in the P[âa]li|This dilemma treats of")
    for ui, u in enumerate(units):
        u.refs = assign_refs(u.lines)
        a, b = starts[ui], ends[ui]
        untranslated = any(OMIT.search(p.text) for p in paras[a:b])
        limit = 4500
        while True:
            parts = split_parts(u.lines, limit=limit)
            if untranslated:                       # only the translator's note: keep it in part 1
                cuts = [a, b] + [b] * (len(parts) - 1)
            else:
                cuts = english_cuts(u, parts, a, b)
            longest = max(sum(len(p.text) + 1 for p in paras[cuts[i]:cuts[i + 1]]) for i in range(len(parts)))
            if longest <= 8500 or limit <= 1500:
                break
            limit = int(limit * 0.8)               # the translation of this pañha is wordier: cut finer
        for pi, idx in enumerate(parts):
            count[u.key] = count.get(u.key, 0) + 1
            n = len(parts)
            sid = f"pli.{u.key}" + (f".p{pi + 1:02d}" if n > 1 else "")
            lines = [u.lines[i] for i in idx]
            eng = [p for p in paras[cuts[pi]:cuts[pi + 1]]]
            pts = fmt_pages(*page_span(lines, "P"), "Mil")
            ptxt = f" ({pi + 1}/{n})" if n > 1 else ""
            heading = u.heading
            loc = {"conventional": f"Mil {u.key[3:]}" + (f" ({pts})" if pts else ""), "suttacentral": u.key}
            if pts:
                loc["pts"] = pts
            vri = fmt_pages(*page_span(lines, "V"), "VRI")
            if vri:
                loc["vri"] = vri
            pr = para_range(lines)
            loc["cscd"] = "s0518m.nrf.xml" + (f" ¶{pr}" if pr else "")
            seg = {"id": sid, "work": "pli-mil",
                   "label": f"Mil {u.key[3:]} – {heading}{ptxt}",
                   "label_zh": f"彌蘭王問經 {u.key[3:]}・{heading}{ptxt.replace(' (', '（').replace(')', '）')}",
                   "tradition": "buddhism", "system": "theravada", "locators": loc, "group": f"pli.{u.key}",
                   "context": [c for c in u.context if c] + ([heading] if heading not in u.context else [])}
            body = [p.text for p in eng]
            if eng:
                sbe = [p.sbe for p in eng if p.sbe[1]] + [p.sbe_end for p in eng if p.sbe_end[1]]
                if sbe:
                    v1, p1 = sbe[0]
                    v2, p2 = sbe[-1]
                    loc["sbe"] = f"SBE {v1}, p. {p1}" if (v1, p1) == (v2, p2) else \
                        (f"SBE {v1}, pp. {p1}–{p2}" if v1 == v2 else f"SBE {v1}, p. {p1} – SBE {v2}, p. {p2}")
                seg["texts"] = [{"role": "translation", "lang": "en", "source_id": SRC_RD, "text": "\n".join(body)}]
            elif not untranslated:
                seg["notes"] = ["No English for this part: Rhys Davids' translation of the pañha is attached to "
                                "the neighbouring part of the same group."]
            if untranslated:
                seg.setdefault("notes", []).append(
                    "Rhys Davids did not translate this dilemma (his bracketed note in part 1 says so); the Pali "
                    "is complete.")
                omitted.append(sid)
            seg["line_meta"] = LINE_META
            seg["lines"] = [{"ref": u.refs[i], "o": u.lines[i].text} for i in idx]
            segs.append(seg)
    used = sum(len(s.get("texts", [{}])[0].get("text", "")) for s in segs if s.get("texts"))
    meta = {
        "id": "pli-mil", "title_zh": "彌蘭王問經（Milindapañha）", "title_orig": "Milindapañha",
        "title_en": "The Questions of King Milinda", "collection": "pali-paracanonical",
        "tradition": "buddhism", "system": "theravada", "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "準經典：緬甸第六次結集版列入小部（Khuddaka Nikāya），斯里蘭卡與泰國傳統視為藏外但具權威的典籍；"
                        "覺音注釋書多次引用為權證。以彌蘭王（Menander）與那先（Nāgasena）比丘的問答，說明無我、業報、涅槃與戒行等疑難。",
        "date_zh": "核心部分約西元前 1 世紀至西元 1 世紀成於西北印度，後續擴充；巴利本於 5 世紀前已在斯里蘭卡流傳。",
        "languages": ["pli", "en"], "sources": [SRC_VRI, SRC_RD, SRC_SC],
        "unitization_zh": "一問（pañha）為一組，組號即 SuttaCentral 編號（pli.mil3.1.9 等，mil1–mil8 共 248 組，與 CSCD 標題一一對應）；"
                          "巴利文超過約 4,500 字元者在段落邊界切成數節。Rhys Davids 英譯依兩本共有的 Trenckner（PTS）頁碼對齊到各問與各節。",
        "coverage": {"complete": True,
                     "scope_zh": "巴利文全書（序偈、外緣品、彌蘭問、難問序、難問、推論問、譬喻問、結語）；Rhys Davids 英譯第 I–VII 卷正文。",
                     "excluded_zh": "英譯者導論、腳注、附錄與勘誤未收；Rhys Davids 自行略去未譯的兩則難問（Gabbhāvakkanti、Vatthaguyhanidassana）只有其括號說明，巴利原文完整。"},
        "translation_note_zh": "英譯為 T. W. Rhys Davids（SBE 35–36，1890/1894，公有領域；sacred-texts.com 轉錄，非商業使用）。中文由整理者依巴利文與英譯轉述。",
        "notes": [
            COMMON_NOTES[0], COMMON_NOTES[1], COMMON_NOTES[2],
            "Segment ids and groups use SuttaCentral's Milindapañha uids (mil1 … mil8), assigned by walking the "
            "CSCD headings (1:1 with SuttaCentral's 248 files).",
            "English: sacred-texts.com HTML of SBE 35–36, Books I–VII.  Cleaning: navigation, footnote reference "
            "marks and footnotes removed; SBE page numbers removed (kept as locators.sbe); Trenckner page "
            "numbers '[25]' removed from the text (used for alignment); '[paragraph continues]' removed and "
            "paragraphs split by an SBE page break re-joined; ruled separator lines dropped; italics (used for "
            "dotted consonants, e.g. Nirvâ<i>n</i>a) stripped; HTML entities decoded; whitespace collapsed; "
            "paragraphs joined with a newline.",
            "Alignment: the Trenckner page numbers present in both texts give a page coordinate for every Pali "
            "unit start and English paragraph start; a monotone dynamic programme assigns each pañha its first "
            "English paragraph, strongly preferring Rhys Davids' headings and numbered sections.  Rhys Davids' "
            "chapters do not always coincide with the CSCD vaggas (e.g. CSCD Anumānapañha vaggas 1–3 = his Book IV "
            "chapters 6–8), so the English of one pañha may begin with his chapter heading.",
        ] + [f"Source repair: {r}" for r in milinda.REPAIRS],
        "acquired_by": AGENT, "acquired_at": DATE, "script": SCRIPT,
    }
    write_work(meta, segs)
    return {"pli-mil": {"segments": len(segs), "units": len(units), "chars": sum(u.size() for u in units),
                        "english_chars": used, "english_total": sum(len(p.text) for p in paras),
                        "omitted_by_translator": omitted, "repairs": list(milinda.REPAIRS)}}


def main() -> None:
    clear_previous_build()
    stats = write_sources()
    msmap = scmap.MsdivMap(BILARA)
    res = {}
    res.update(build_nikayas(msmap))
    res.update(build_pj())
    res.update(build_dhp())
    res.update(build_kkh())
    res.update(build_vism())
    res.update(build_milinda())
    print(stats)
    for k, v in res.items():
        print(k, {a: b for a, b in v.items() if a not in ("anomalies",)}, v.get("anomalies", ""))


if __name__ == "__main__":
    main()
