"""Āpastamba and Gautama Dharmasūtras: GRETIL Sanskrit + G. Bühler, SBE 2 (sacred-texts).

Line-aligned: one line per sūtra (or per sūtra range where the Sanskrit e-text groups several
sūtras in one entry).  Āpastamba: one unit per khaṇḍa, split into parts of <= 15 sūtras;
Gautama: one unit per adhyāya, split into parts of <= 15 sūtras.
"""

from __future__ import annotations

import math
import re

import common as C

XID = "{http://www.w3.org/XML/1998/namespace}id"

AP_PAGES = {i: f"hin/sbe02/sbe02{i + 3:02d}.htm" for i in range(1, 62)}     # page order = khaṇḍa order
GA_PAGES = {ch: f"hin/sbe02/sbe02{64 + ch:02d}.htm" for ch in range(1, 29)}

# ------------------------------------------------------------------ English (Bühler, SBE 2)
# Corrections of the sacred-texts numbering, keyed by (page, paragraph-start text prefix):
#   a printed number that is a typo, or a sūtra whose number was lost in the transcription.
EN_NUMBER_FIXES = {
    ("hin/sbe02/sbe0212.htm", "24. If it thunders in the second part"): 23,
    ("hin/sbe02/sbe0269.htm", "8. (If they have been once honoured"): 28,
}
EN_UNNUMBERED_SUTRAS = {
    ("hin/sbe02/sbe0205.htm", "He who has been initiated shall dwell"): 11,
    ("hin/sbe02/sbe0206.htm", "A Brâhmana declares: Since a devout student"): 26,
    ("hin/sbe02/sbe0207.htm", "If he obtains other things"): 3,
    ("hin/sbe02/sbe0233.htm", "Some declare, that the student"): 3,
}


def bühler_sutras(page: str) -> dict[tuple[int, int], str]:
    """{(first sūtra, last sūtra): text} of one Bühler page (Bühler sometimes translates two
    sūtras together, "13-14."); unnumbered paragraphs that are page-break continuations are
    joined to the preceding sūtra."""
    out: dict[int, str] = {}
    spans: dict[int, int] = {}
    last = cur = 0
    for b in C.st_blocks(page):
        if b["tag"] != "P":
            continue
        t = b["text"]
        if t.startswith("[paragraph continues]"):
            t = t[len("[paragraph continues]"):].strip()
            C._count("sbe02_paragraph_continues_markers_removed")
        n = None
        m = re.match(r"^(\d+)(?:-(\d+))?[.,]\s+(.*)$", t)      # one number is printed "3,"
        end = None
        for (pg, prefix), num in EN_NUMBER_FIXES.items():
            if pg == page and t.startswith(prefix):
                n, t = num, m.group(3)
                C._count("sbe02_number_typos_corrected")
                break
        else:
            for (pg, prefix), num in EN_UNNUMBERED_SUTRAS.items():
                if pg == page and t.startswith(prefix):
                    n = num
                    C._count("sbe02_unnumbered_sutras_assigned")
                    break
            else:
                if m:
                    n, t = int(m.group(1)), m.group(3)
                    end = int(m.group(2)) if m.group(2) else None
        if n is None:
            if not out:
                raise ValueError(f"{page}: text before first sūtra: {t[:60]}")
            out[cur] += " " + t
            C._count("sbe02_continuation_paragraphs_joined")
            continue
        if n != last + 1:
            raise ValueError(f"{page}: sūtra {n} after {last}: {t[:60]}")
        out[n] = t
        cur = n
        if end:
            spans[n] = end
            C._count("sbe02_sutra_ranges")
        last = end or n
    return {(k, spans.get(k, k)): C.ws(v) for k, v in out.items()}


# ---------------------------------------------------------------- Āpastamba Sanskrit (GRETIL)
# Special cases of the analysed GRETIL text (raw substring -> replacement), each an editorial
# remark of the inputter that the generic rules below cannot recognise.
AP_SPECIAL = [
    ("(yad ucchiṣtaṃ[ut\\śiṣ] [prāśñāti[pra\\aś])1.1.4.1.", ""),   # words repeated from 1.1.4.1
    ("( uttiṣṭhet tūṣṇīṃ vā 1.2.7.1)", ""),                        # words repeated from 1.2.7.1
    ("(sarvata upetam) double sandhi?", ""),
    ("(pāṃsūn [opya-ekavāsaso ?)", ""),
    ("( = K 19, 1:om.hi, 2:nivedayante ) )", ""),
    ("nundate (nudante)", "nundate"),                              # inputter's suggested correction
]


def ap_clean(t: str) -> str:
    for a, b in AP_SPECIAL:
        if a in t:
            t = t.replace(a, b)
            C._count("apastamba_editorial_remarks_removed")
    n0 = len(t)
    t = re.sub(r"\[\*[^\]]*\]", "", t)                              # [*ed. ...] notes on the print
    t = re.sub(r"\[([^\[\]\s]+) ?\[[^\]]*\]", r"\1", t)             # [form[analysis] -> form
    t = re.sub(r"(?<=\S)\[[^\]]*\]", "", t)                        # form[analysis] -> form
    t = t.replace("[", "")                                          # bare '[' before analysed forms
    t = re.sub(r"\(\s*(?:=|K\b|\*|<|\d+\s*[+=])[^)]*\)", "", t)      # notes on K / variants / numbering
    t = re.sub(r"(?<=\S)\((?!\s)[^()\s]*\)", "", t)                 # stem notes: word(stem)
    t = re.sub(r"\(ś\)\??\s*", "", t)                               # '(ś)' = verse marker of the inputter
    t = re.sub(r"#\d*", "", t).replace("*", "")                     # variant markers
    if len(t) != n0:
        C._count("apastamba_lines_with_analysis_removed")
    t = C.ws(t)
    if re.search(r"[\[\]\\()*<>#=+!?]", t):
        raise ValueError(f"unclean Āpastamba line: {t}")
    return t


COLOPHON: list[str] = []

# Khaṇḍas in which the GRETIL sūtra numbers differ from those of Bühler's translation:
# (praśna, khaṇḍa) -> {GRETIL (first, last): Bühler (first, last) | "+" (= belongs to the
# preceding entry)}; unlisted entries keep their numbers.
AP_RENUMBER: dict[tuple[int, int], dict[tuple[int, int], tuple[int, int] | str]] = {
    # GRETIL 2.6.13.2 'dāyena avyatikramaś ca ubhayoḥ' = Bühler 2 + 3; afterwards Bühler = GRETIL + 1
    (2, 13): {(2, 2): (2, 3), **{(g, g): (g + 1, g + 1) for g in range(3, 13)}},
    # GRETIL 2.10.27.18 + 19-20 ('... bandhayet / ā samāpatteḥ / asamāpattau nāśyaḥ') = Bühler 18-19
    (2, 27): {(18, 18): (18, 19), (19, 20): "+", (21, 21): (20, 20)},
}


def apastamba_sanskrit() -> list[dict]:
    """[{praśna, paṭala, khaṇḍa, first, last, text}] in text order (parts a/b merged)."""
    root = C.tei_root("sa_ApastambadharmasUtra.xml")
    body = root.find(f".//{C.TEI}body")
    raw = "\n".join(C.tei_text(p) for p in body.iter(f"{C.TEI}p"))
    rows: list[dict] = []
    for line in raw.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("//samāptaṃ"):
            COLOPHON.append(C.nfc(C.ws(line)))
            continue
        m = re.match(r"^Ap\.?(\d)\.(\d+)\.(\d+)\.(\d+)(?:-(\d+))?([abc])?/\s*(.*)$", line)
        if m and line.startswith("Ap."):
            C._count("apastamba_locator_typos_tolerated")
        if not m:
            # one line of 2.? is a continuation without locator: join to the previous row
            rows[-1]["raw"] += " " + line
            C._count("apastamba_continuation_lines_joined")
            continue
        pr, pa, kh, s1, s2, part, text = m.groups()
        key = (int(pr), int(pa), int(kh), int(s1), int(s2 or s1))
        if part in ("b", "c") and rows and rows[-1]["key"] == key:
            rows[-1]["raw"] += " " + text
            continue
        rows.append({"key": key, "raw": text})
    out = []
    for r in rows:
        pr, pa, kh, s1, s2 = r["key"]
        out.append({"prasna": pr, "patala": pa, "khanda": kh, "first": s1, "last": s2,
                    "text": C.nfc(ap_clean(r["raw"]))})
    return out


# ---------------------------------------------------------------- Gautama Sanskrit (GRETIL)
# <p> elements that carry only an Ānandāśrama (GautAA) id: "join" = part of the preceding
# Stenzler sūtra; (chapter, sūtra) = the Stenzler number that the e-text leaves unassigned.
GA_ID_FIXES = {("GautSt_6.2", "GautAA_1.6.1"): (6, 1),     # first sūtra of ch. 6 mis-numbered
               ("GautSt_14.32", "GautAA_2.5.31"): (14, 33),  # second '14.32' is 14.33
               ("GautSt_23.5", "GautAA_3.5.4"): (23, 4)}     # first '23.5' is 23.4
GA_AA_ONLY = {
    "GautAA_1.5.14b": "join",       # rest of GautSt 5.16 (AA 1.5.14a + b)
    "GautAA_1.7.10": (7, 10),       # GautSt 7.10 has no id in the e-text
    "GautAA_1.9.2": "join",         # 'snātakaḥ', counted with GautSt 9.1
    "GautAA_2.1.59": "join",
    "GautAA_2.6.32": "join",
    "GautAA_3.10.51": (28, 53),     # closing 'iti dharmo dharmaḥ' = Bühler 28.53
}
def gautama_sanskrit() -> dict[int, list[tuple[int, str]]]:
    """chapter -> [(sūtra (Stenzler numbering), text)]; entries sharing an id are joined."""
    root = C.tei_root("sa_gautama-dharmasUtra.xml")
    body = root.find(f".//{C.TEI}body")
    out: dict[int, list[list]] = {}
    last_ch = 0
    for p in body.findall(f"{C.TEI}p"):
        xid = p.get(XID)
        if not xid:
            continue
        text = C.nfc(C.ws(C.tei_text(p)))
        if xid in GA_AA_ONLY:
            # a sūtra of the Ānandāśrama edition without its own Stenzler number
            target = GA_AA_ONLY[xid]
            rows = out[last_ch]
            if target == "join":
                rows[-1][1] += " " + text
                C._count("gautama_aa_only_sutras_joined_to_previous")
            else:
                ch_t, s_t = target
                rows.append([s_t, text])
                C._count("gautama_aa_only_sutras_numbered")
            continue
        m = re.fullmatch(r"GautSt_(\d+)\.(\d+)[a-d]?", xid)     # 2.1a-d: one Stenzler sūtra in parts
        if not m:
            raise ValueError(xid)
        ch, s = int(m.group(1)), int(m.group(2))
        fix = GA_ID_FIXES.get((xid, p.get("corresp")))
        if fix:
            ch, s = fix
            C._count("gautama_xml_id_typos_corrected")
        last_ch = ch
        rows = out.setdefault(ch, [])
        if rows and rows[-1][0] == s:
            rows[-1][1] += " " + text
            C._count("gautama_split_sutras_joined")
        else:
            rows.append([s, text])
    return {ch: [(s, t) for s, t in rows] for ch, rows in out.items()}


# ----------------------------------------------------------------------- alignment
def align_ranges(sa: list[tuple[int, int, str]], en: dict[tuple[int, int], str], where: str) -> list[dict]:
    """Merge Sanskrit entries (first, last, text) and Bühler entries {(first, last): text} into
    lines whose sūtra ranges coincide on both sides (a line may hold several sūtras)."""
    en_list = sorted((a, b, t) for (a, b), t in en.items())
    lines, i, j = [], 0, 0
    while i < len(sa) or j < len(en_list):
        if i >= len(sa) or j >= len(en_list):
            raise ValueError(f"{where}: unmatched tail (sa {sa[i:i+2]}, en {en_list[j:j+2]})")
        a0 = sa[i][0]
        if en_list[j][0] != a0:
            raise ValueError(f"{where}: Sanskrit starts at {a0}, Bühler at {en_list[j][0]}")
        o_parts, e_parts = [sa[i][2]], [en_list[j][2]]
        o_end, e_end = sa[i][1], en_list[j][1]
        i += 1
        j += 1
        while o_end != e_end:
            if o_end < e_end:
                if i >= len(sa) or sa[i][0] != o_end + 1:
                    raise ValueError(f"{where}: Sanskrit gap after {o_end}")
                o_parts.append(sa[i][2]); o_end = sa[i][1]; i += 1
            else:
                if j >= len(en_list) or en_list[j][0] != e_end + 1:
                    raise ValueError(f"{where}: Bühler gap after {e_end}")
                e_parts.append(en_list[j][2]); e_end = en_list[j][1]; j += 1
        rng = f"{a0}" if a0 == o_end else f"{a0}-{o_end}"
        lines.append({"rng": rng, "o": " ".join(o_parts), "en": " ".join(e_parts)})
    return lines


# ----------------------------------------------------------------------- segments
def parts(n: int, cap: int = 15) -> list[tuple[int, int]]:
    """Split n lines into ceil(n/cap) near-equal consecutive parts (index ranges)."""
    k = max(1, math.ceil(n / cap))
    base, extra = divmod(n, k)
    out, a = [], 0
    for i in range(k):
        size = base + (1 if i < extra else 0)
        out.append((a, a + size))
        a += size
    return out


def sutra_range(lines: list[dict]) -> tuple[int, int]:
    nums = []
    for ln in lines:
        m = re.search(r"(\d+)(?:-(\d+))?$", ln["ref"])
        if not m:
            continue
        nums += [int(m.group(1)), int(m.group(2) or m.group(1))]
    return min(nums), max(nums)


ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV",
         "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI",
         "XXVII", "XXVIII", "XXIX", "XXX", "XXXI", "XXXII"]


def build_apastamba() -> tuple[list[dict], dict]:
    sa = apastamba_sanskrit()
    by_kh: dict[tuple[int, int], list[dict]] = {}
    for r in sa:
        by_kh.setdefault((r["prasna"], r["khanda"]), []).append(r)
    keys = sorted(by_kh)
    if len(keys) != 61:
        raise ValueError(f"expected 61 khaṇḍas, got {len(keys)}")
    segments, stats = [], {"khandas": 0, "lines": 0, "sutras_en": 0, "parts": 0}
    for idx, (pr, kh) in enumerate(keys, 1):
        rows = by_kh[(pr, kh)]
        pa = rows[0]["patala"]
        en = bühler_sutras(AP_PAGES[idx])
        heading = [b["text"] for b in C.st_blocks(AP_PAGES[idx]) if b["tag"].startswith("H")]
        want = f"KHANDA {kh}"
        if not any(want in h.upper().replace("  ", " ") for h in heading):
            raise ValueError(f"page {AP_PAGES[idx]} is not praśna {pr} khaṇḍa {kh}: {heading}")
        ren = AP_RENUMBER.get((pr, kh), {})
        sa_rows: list[tuple[int, int, str]] = []
        for r in rows:
            k = (r["first"], r["last"])
            if k in ren:
                C._count("apastamba_sutras_renumbered_to_buhler")
                if ren[k] == "+":
                    a, b, t = sa_rows[-1]
                    sa_rows[-1] = (a, b, t + " " + r["text"])
                else:
                    a, b = ren[k]
                    sa_rows.append((a, b, r["text"]))
            else:
                sa_rows.append((r["first"], r["last"], r["text"]))
        al = align_ranges(sa_rows, en, f"Āpastamba {pr}.{pa}.{kh}")
        lines = [{"ref": f"{pr}.{pa}.{kh}.{x['rng']}", "o": x["o"], "en": x["en"]} for x in al]
        if (pr, kh) == keys[-1] and COLOPHON:
            lines.append({"ref": f"{pr}.{pa}.{kh}.colophon", "o": " ".join(COLOPHON)})
        stats["khandas"] += 1
        stats["lines"] += len(lines)
        stats["sutras_en"] += len(en)
        for a, b in parts(len(lines)):
            part = lines[a:b]
            s0, s1 = sutra_range(part)
            human = f"{s0}–{s1}" if s0 != s1 else f"{s0}"
            segments.append({
                "id": f"apastamba.{pr}.{kh:02d}.{s0:02d}-{s1:02d}",
                "work": "apastamba-ds",
                "label": f"Āpastamba Dharmasūtra {pr}.{pa}.{kh}.{human}",
                "label_zh": f"《阿帕斯坦巴法經》第 {pr} 問第 {pa} 章第 {kh} 節 第 {human} 條",
                "tradition": "hinduism", "system": "hinduism",
                "locators": {"conventional": f"ĀpDh {pr}.{pa}.{kh}.{human}",
                             "buhler_sbe2": f"Prasna {ROMAN[pr]}, Patala {pa}, Khanda {kh}, {human}",
                             "olivelle": f"Āp {pr}.{kh}.{human}"},
                "group": f"apastamba.{pr}.{kh:02d}",
                "context": ["Āpastamba Dharmasūtra", f"Praśna {pr}", f"Paṭala {pa}", f"Khaṇḍa {kh}"],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-apastamba-ds"},
                              "en": {"role": "translation", "lang": "en", "source_id": "st-buhler-sbe02"}},
                "lines": part,
            })
            stats["parts"] += 1
    return segments, stats


def build_gautama() -> tuple[list[dict], dict]:
    sa = gautama_sanskrit()
    if sorted(sa) != list(range(1, 29)):
        raise ValueError(f"Gautama chapters: {sorted(sa)}")
    segments, stats = [], {"chapters": 0, "lines": 0, "sutras_en": 0, "parts": 0}
    for ch in range(1, 29):
        en = bühler_sutras(GA_PAGES[ch])
        heading = [b["text"] for b in C.st_blocks(GA_PAGES[ch]) if b["tag"].startswith("H")]
        if not any(h.upper().startswith(f"CHAPTER {ROMAN[ch]}") and
                   not h.upper().startswith(f"CHAPTER {ROMAN[ch]}I") and
                   not h.upper().startswith(f"CHAPTER {ROMAN[ch]}V") and
                   not h.upper().startswith(f"CHAPTER {ROMAN[ch]}X") for h in heading):
            raise ValueError(f"{GA_PAGES[ch]} is not chapter {ch}: {heading}")
        rows = sorted(sa[ch])
        nums_sa = [s for s, _ in rows]
        if nums_sa != list(range(1, len(nums_sa) + 1)):
            raise ValueError(f"Gautama {ch}: Sanskrit numbering {nums_sa}")
        al = align_ranges([(s, s, t) for s, t in rows], en, f"Gautama {ch}")
        lines = [{"ref": f"{ch}.{x['rng']}", "o": x["o"], "en": x["en"]} for x in al]
        stats["chapters"] += 1
        stats["lines"] += len(lines)
        stats["sutras_en"] += len(en)
        for a, b in parts(len(lines)):
            part = lines[a:b]
            s0, s1 = sutra_range(part)
            human = f"{s0}–{s1}" if s0 != s1 else f"{s0}"
            segments.append({
                "id": f"gautama.{ch:02d}.{s0:02d}-{s1:02d}",
                "work": "gautama-ds",
                "label": f"Gautama Dharmasūtra {ch}.{human}",
                "label_zh": f"《喬達摩法經》第 {ch} 章第 {human} 條",
                "tradition": "hinduism", "system": "hinduism",
                "locators": {"conventional": f"GDh {ch}.{human}",
                             "buhler_sbe2": f"Chapter {ROMAN[ch]}, {human}",
                             "gretil": f"GautSt_{ch}.{s0}" + ("" if s0 == s1 else f"–GautSt_{ch}.{s1}")},
                "group": f"gautama.{ch:02d}",
                "context": ["Gautama Dharmasūtra", f"Adhyāya {ch}"],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-gautama-ds"},
                              "en": {"role": "translation", "lang": "en", "source_id": "st-buhler-sbe02"}},
                "lines": part,
            })
            stats["parts"] += 1
    return segments, stats
