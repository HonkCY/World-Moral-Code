"""Upaniṣads: Taittirīya (complete), Īśā (complete), Bṛhadāraṇyaka book 5.

Sanskrit: GRETIL (Taittirīya with Śaṅkara's bhāṣya, input Ivan Andrijanić; Īśā and Bṛhadāraṇyaka,
Kāṇva recension, with the commentary ascribed to Śaṅkara, Sansknet input).  Only the root text
is used; the commentary is skipped.
English: F. Max Müller, SBE 1 (Īśā, 1879) and SBE 15 (Taittirīyaka, Bṛhadāraṇyaka, 1884).

* Taittirīya: one segment per anuvāka; lines = GRETIL kaṇḍikās (Sanskrit only); Müller's
  translation of the anuvāka as a separate text (his paragraph numbering does not follow the
  kaṇḍikās).
* Bṛhadāraṇyaka 5: one segment per brāhmaṇa; same layout.
* Īśā: four segments by theme (1-3, 4-8, 9-14, 15-18); line-aligned per verse.
"""

from __future__ import annotations

import re

import common as C

XID = "{http://www.w3.org/XML/1998/namespace}id"

TAITT_PAGES = [f"hin/sbe15/sbe15{i:03d}.htm" for i in range(22, 53)]
BAU5_PAGES = [f"hin/sbe15/sbe15{i:03d}.htm" for i in range(79, 94)]
ISA_PAGE = "hin/sbe01/sbe01243.htm"
ISA_GROUPS = [(1, 3), (4, 8), (9, 14), (15, 18)]

ORD = {"FIRST": 1, "SECOND": 2, "THIRD": 3, "FOURTH": 4, "FIFTH": 5, "SIXTH": 6, "SEVENTH": 7,
       "EIGHTH": 8, "NINTH": 9, "TENTH": 10, "ELEVENTH": 11, "TWELFTH": 12, "THIRTEENTH": 13,
       "FOURTEENTH": 14, "FIFTEENTH": 15}
VALLI_EN = {1: "Śikṣāvallī", 2: "Brahmānandavallī", 3: "Bhṛguvallī"}
VALLI_ZH = {1: "〈教學篇〉（Śikṣāvallī）", 2: "〈梵喜篇〉（Brahmānandavallī）", 3: "〈婆利古篇〉（Bhṛguvallī）"}


def müller_text(page: str) -> tuple[list[str], list[str]]:
    """(headings, paragraphs) of a Müller page: running header, page-number paragraphs and the
    notes after the '____' separator are dropped; '[paragraph continues]' markers removed."""
    heads: list[str] = []
    paras: list[str] = []
    for b in C.st_blocks(page):
        t = b["text"]
        if b["tag"].startswith("H"):
            heads.append(t)
            continue
        if "at sacred-texts.com" in t and b["align"] == "center":
            continue                                       # running header of the web page
        if re.fullmatch(r"(?:p\. \d+\s*)+", t):
            C._count("upanisad_page_number_paragraphs_removed")
            continue
        if re.fullmatch(r"_+", t):
            C._count("upanisad_notes_sections_dropped")
            break                                          # Müller's notes follow
        if t.startswith("[paragraph continues]"):
            t = t[len("[paragraph continues]"):].strip()
            C._count("upanisad_paragraph_continues_markers_removed")
            if paras:
                paras[-1] += " " + t
                continue
        paras.append(t)
    return heads, paras


def _seg_common(work: str) -> dict:
    return {"work": work, "tradition": "hinduism", "system": "hinduism"}


# ------------------------------------------------------------------------------ Taittirīya
def taittiriya() -> tuple[list[dict], dict]:
    root = C.tei_root("sa_taittirIyopaniSad-zaMkarabhASya.xml")
    kand: dict[tuple[int, int], list[tuple[int, str]]] = {}
    for p in root.iter(f"{C.TEI}p"):
        x = p.get(XID)
        if x and x.startswith("TaittU_"):
            v, a, k = map(int, x[len("TaittU_"):].split("."))
            kand.setdefault((v, a), []).append((k, C.nfc(C.ws(C.tei_text(p)))))
    keys = sorted(kand)
    if len(keys) != 31 or len(TAITT_PAGES) != 31:
        raise ValueError("Taittirīya: expected 31 anuvākas")
    segs, stats = [], {"anuvakas": 0, "kandikas": 0}
    for (v, a), page in zip(keys, TAITT_PAGES):
        heads, paras = müller_text(page)
        h = [x for x in heads if x.upper().endswith("ANUVÂKA.")]
        if not h or ORD.get(h[-1].split()[0].upper()) != a:
            raise ValueError(f"{page} is not anuvāka {v}.{a}: {heads}")
        en = " ".join(paras)
        notes = []
        if (v, a) == (2, 1):
            notes.append("Müller's translation of this anuvāka is preceded by the peace invocation "
                         "('Harih, Om! May it (the Brahman) protect us both ...', saha nāv avatu) that "
                         "opens the second vallī; the GRETIL Sanskrit e-text does not contain it.")
        seg = {
            "id": f"taittiriya.{v}.{a:02d}",
            **_seg_common("upanisad-tait"),
            "label": f"Taittirīya Upaniṣad {v}.{a}",
            "label_zh": f"《鷓鴣氏奧義書》第 {v} 篇第 {a} 章",
            "locators": {"conventional": f"TU {v}.{a}",
                         "gretil": f"TaittU_{v}.{a}.1" + (f"–{v}.{a}.{len(kand[(v, a)])}" if len(kand[(v, a)]) > 1 else ""),
                         "muller_sbe15": f"{['', 'I', 'II', 'III'][v]}, {a}"},
            "group": f"taittiriya.{v}",
            "context": ["Taittirīya Upaniṣad", f"Vallī {v} ({VALLI_EN[v]})", f"Anuvāka {a}"],
            "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-taittiriya-up"}},
            "lines": [{"ref": f"{v}.{a}.{k}", "o": t} for k, t in kand[(v, a)]],
            "texts": [{"role": "translation", "lang": "en", "source_id": "st-muller-sbe15", "text": en}],
        }
        if notes:
            seg["notes"] = notes
        segs.append(seg)
        stats["anuvakas"] += 1
        stats["kandikas"] += len(kand[(v, a)])
    return segs, stats


# ------------------------------------------------------------------------- Bṛhadāraṇyaka 5
def brhadaranyaka5() -> tuple[list[dict], dict]:
    s = (C.GRETIL_DIR / "corpustei" / "sa_bRhadAraNyakopaniSadkANva-recension-comm.xml").read_text(encoding="utf-8")
    root = C.tei_root("sa_bRhadAraNyakopaniSadkANva-recension-comm.xml")
    paras: dict[int, list[tuple[int, str]]] = {}
    for hi in root.iter(f"{C.TEI}hi"):
        t = C.tei_text(hi)
        m = re.search(r"\|\|\s*BrhUp_5,(\d+)\.(\d+)\s*\|\|\s*$", t)
        if not m:
            continue
        b, p = int(m.group(1)), int(m.group(2))
        text = C.nfc(C.ws(t[:m.start()]))
        paras.setdefault(b, []).append((p, text))
    if sorted(paras) != list(range(1, 16)):
        raise ValueError(f"BAU 5 brāhmaṇas: {sorted(paras)}")
    segs, stats = [], {"brahmanas": 0, "paragraphs": 0}
    for b, page in zip(range(1, 16), BAU5_PAGES):
        heads, prs = müller_text(page)
        h = [x for x in heads if x.upper().endswith("BRÂHMANA.")]
        if not h or ORD.get(h[-1].split()[0].upper()) != b:
            raise ValueError(f"{page} is not BAU 5.{b}: {heads}")
        segs.append({
            "id": f"brhadaranyaka.5.{b:02d}",
            **_seg_common("upanisad-brhad5"),
            "label": f"Bṛhadāraṇyaka Upaniṣad 5.{b}",
            "label_zh": f"《大森林奧義書》第 5 章第 {b} 梵書",
            "locators": {"conventional": f"BU 5.{b}", "gretil": f"BrhUp_5,{b}",
                         "muller_sbe15": f"V, {b}"},
            "group": "brhadaranyaka.5",
            "context": ["Bṛhadāraṇyaka Upaniṣad (Kāṇva)", "Adhyāya 5 (Khila-kāṇḍa)", f"Brāhmaṇa {b}"],
            "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-brhadaranyaka-up"}},
            "lines": [{"ref": f"5.{b}.{p}", "o": t} for p, t in sorted(paras[b])],
            "texts": [{"role": "translation", "lang": "en", "source_id": "st-muller-sbe15", "text": " ".join(prs)}],
        })
        stats["brahmanas"] += 1
        stats["paragraphs"] += len(paras[b])
    return segs, stats


# ---------------------------------------------------------------------------------- Īśā
def isa() -> tuple[list[dict], dict]:
    root = C.tei_root("sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml")
    verses: dict[int, str] = {}
    for hi in root.iter(f"{C.TEI}hi"):
        t = C.tei_text(hi)
        m = re.search(r"\|\|\s*IsUp_(\d+)\s*\|\|\s*$", t)
        if m:
            verses[int(m.group(1))] = C.nfc(C.ws(t[:m.start()]))
    if sorted(verses) != list(range(1, 19)):
        raise ValueError(f"Īśā verses {sorted(verses)}")
    # the peace invocation printed before the commentary's introduction
    body = root.find(f".//{C.TEI}body")
    shanti = None
    for lg in body.iter(f"{C.TEI}lg"):
        t = C.ws(C.tei_text(lg))
        if t.startswith("oṃ pūrṇam adaḥ"):
            shanti = C.nfc(t)
            break
    heads, paras = müller_text(ISA_PAGE)
    en: dict[int, str] = {}
    for p in paras:
        m = re.match(r"^(\d+)\.\s+(.*)$", p)
        if m:
            en[int(m.group(1))] = m.group(2)
        elif en:
            en[max(en)] += " " + p                              # page-break continuation
            C._count("isa_en_continuations_joined")
    if sorted(en) != list(range(1, 19)):
        raise ValueError(f"Müller Īśā verses {sorted(en)}")
    segs = []
    for a, b in ISA_GROUPS:
        lines = []
        if a == 1 and shanti:
            lines.append({"ref": "0", "o": shanti})
        lines += [{"ref": str(v), "o": verses[v], "en": en[v]} for v in range(a, b + 1)]
        seg = {
            "id": f"isa.{a:02d}-{b:02d}",
            **_seg_common("upanisad-isa"),
            "label": f"Īśā Upaniṣad {a}–{b}",
            "label_zh": f"《伊莎奧義書》第 {a}–{b} 頌",
            "locators": {"conventional": f"ĪU {a}–{b}", "vs_madhyandina": "Vājasaneyi-saṃhitā 40",
                         "muller_sbe1": f"Vâgasaneyi-samhitâ-upanishad {a}–{b}"},
            "group": "isa",
            "context": ["Īśā Upaniṣad (Īśāvāsya; Kāṇva recension)"],
            "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-isa-up"},
                          "en": {"role": "translation", "lang": "en", "source_id": "st-muller-sbe01"}},
            "lines": lines,
        }
        if a == 1 and shanti:
            seg["notes"] = ["Line ref 0 is the peace invocation (pūrṇam adaḥ ...) printed before the text in "
                            "the GRETIL e-text; it is not part of the 18 verses and Müller does not translate it."]
        segs.append(seg)
    return segs, {"verses": 18, "shanti": bool(shanti)}
