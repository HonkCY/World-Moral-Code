"""Sukhmani Sahib: Gurmukhi from the Shabad OS database (SGPC Shabadarth text), English from
M. A. Macauliffe, The Sikh Religion vol. 3 (Oxford 1909), pp. 197-271, taken from the ABBYY
FineReader OCR of the University of Toronto copy on the Internet Archive
(thesikhreligio203macauoft_abbyy.gz).  No public-domain transcription of these pages exists
(Wikisource has not transcribed them), so the OCR is used as it is; see the report for its
known defects.  Footnotes become segment commentaries (layer 'translation')."""

from __future__ import annotations

import gzip
import html
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import gurbani
from sukhmani_spec import STANZA_ANCHORS

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "sikhism"
ABBYY = "ia__thesikhreligio203macauoft_abbyy.gz"
VOCAB_FILES = ["ia__thesikhreligio203macauoft_djvu.txt", "ia__thesikhreligion01macauoft_djvu.txt",
               "ia__sikhreligionitsg03unse_djvu.txt", "ia__sikhreligionitsg015799mbp_djvu.txt"]
LEAF_OFFSET = 15            # scan leaf index = book page + 15
FIRST_LEAF, LAST_LEAF = 212, 286

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV",
         "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV"]
NUM_LINE = re.compile(r"^[1-8IilD|!S]$")          # a stanza number on a line of its own (OCR variants)
SUP = "⁣"                                       # marks a superscript (footnote reference) span


@dataclass
class OLine:
    leaf: int
    text: str                  # with superscripts as SUP+chars+SUP
    fs: float
    sups: list[str] = field(default_factory=list)


def abbyy_lines() -> list[OLine]:
    t = gzip.decompress((CACHE / ABBYY).read_bytes()).decode("utf-8")
    pages = t.split("<page ")[1:]
    out: list[OLine] = []
    for leaf in range(FIRST_LEAF, LAST_LEAF + 1):
        pg = pages[leaf]
        for lm in re.finditer(r"<line [^>]*>(.*?)</line>", pg, re.S):
            text, fss, sups = "", [], []
            for fm in re.finditer(r"<formatting ([^>]*)>(.*?)</formatting>", lm.group(1), re.S):
                attrs = fm.group(1)
                chars = html.unescape("".join(re.findall(r"<charParams[^>]*>([^<]*)</charParams>", fm.group(2))))
                m = re.search(r'fs="([\d.]+)"', attrs)
                if m:
                    fss.append(float(m.group(1)))
                if 'superscript="true"' in attrs and chars.strip():
                    text += SUP + chars + SUP
                    sups.append(chars.strip())
                else:
                    text += chars
            out.append(OLine(leaf, text, max(fss) if fss else 0.0, sups))
    return out


RUNNING = re.compile(r"^(\S{1,4}\s+THE SIKH RELIGION|HYMNS OF GURU ARJAN\s+\S{1,4})\s*$")
FOOT_START = re.compile(r"^(" + SUP + r")?[1-9*](" + SUP + r")?\s+\S")


def page_split(lines: list[OLine]) -> tuple[list[OLine], dict[int, list[str]]]:
    """Body lines (running heads removed) and footnotes {leaf: [text of note 1, note 2, ...]}."""
    body: list[OLine] = []
    notes: dict[int, list[str]] = {}
    by_leaf: dict[int, list[OLine]] = {}
    for ln in lines:
        by_leaf.setdefault(ln.leaf, []).append(ln)
    for leaf, ls in by_leaf.items():
        if ls and RUNNING.match(ls[0].text.replace(SUP, "")):
            ls = ls[1:]
        # footnote block: the last run of lines that starts with "N text" (set in a smaller
        # size, or among the last lines of the page)
        k = len(ls)
        for i in range(len(ls)):
            if FOOT_START.match(ls[i].text) and (ls[i].fs <= 10.5 or i >= len(ls) - 12) \
                    and all(FOOT_START.match(x.text) or x.fs <= 10.5 or not NUM_LINE.match(x.text.strip())
                            for x in ls[i:]):
                k = i
                break
        body += ls[:k]
        cur: list[str] | None = None
        for ln in ls[k:]:
            t = ln.text.replace(SUP, "")
            if FOOT_START.match(ln.text):
                cur = [re.sub(r"^[1-9*]\s+", "", t)]
                notes.setdefault(leaf, []).append(cur)
            else:
                cur.append(t)
    return body, {leaf: [" ".join(x) for x in v] for leaf, v in notes.items()}


# ------------------------------------------------------------------ hyphenation
HYPHEN_WITNESS = "ia__sikhreligionitsg015799mbp_djvu.txt"   # another scan of the same printing


def vocabulary() -> Counter:
    """Whole-word counts over the OCR texts of vols. 1 and 3 (all three scans of vol. 3)."""
    c: Counter = Counter()
    for f in VOCAB_FILES:
        p = CACHE / f
        c.update(w.lower() for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", p.read_text(encoding="utf-8", errors="replace")))
    return c


def _witness() -> str:
    t = (CACHE / HYPHEN_WITNESS).read_text(encoding="utf-8", errors="replace")
    return re.sub(r"[ \t]+", " ", t)


def join_lines(texts: list[str], vocab: Counter, witness: str, stats: Counter, log: list) -> str:
    """Join the OCR lines of one stanza.  Undoing line-break hyphenation is the only change.
    The Toronto OCR usually drops the hyphen at a line end ('medi' / 'tation'); the same
    printing scanned by another library (Internet Archive 'sikhreligionitsg015799mbp') keeps it
    ('medi-' / 'tation'), so a hyphen counts as printed when either OCR shows it at this line
    break (the other OCR is searched for the last word(s) of the line + '-' + line break + the
    first word of the next line).  A printed hyphen is removed when the joined word occurs as a
    word in the OCR of Macauliffe's volumes, kept when the hyphenated compound occurs, and kept
    otherwise.  Lines without a printed hyphen are joined with a space."""
    out = ""
    for t in texts:
        t = t.strip()
        if not out:
            out = t
            continue
        m1 = re.search(r"(?:(\S+) )?([A-Za-z]+)(-?)$", out)
        m2 = re.match(r"([a-z]+)", t)
        if m1 and m2:
            prev, a, hy, b = m1.group(1), m1.group(2), m1.group(3), m2.group(1)
            if not hy:
                ctx = re.escape(a) + r"-\s*\n\s*" + re.escape(b)
                if prev:
                    ctx = re.escape(prev) + " " + ctx
                if re.search(ctx, witness):
                    hy = "-"
                    stats["hyphen_from_witness"] += 1
            if hy:
                if vocab[(a + b).lower()] >= 1:
                    out = re.sub(r"-?$", "", out) + t
                    stats["hyphen_removed"] += 1
                    log.append(f"{a}-|{b} -> {a}{b}")
                else:
                    out = (out if out.endswith("-") else out + "-") + t
                    stats["hyphen_kept"] += 1
                    log.append(f"{a}-|{b} -> {a}-{b}")
                continue
        out = out + " " + t
    return re.sub(r"\s+", " ", out).strip()


# ------------------------------------------------------------------ structure
@dataclass
class Stanza:
    key: str                    # '01.0-salok', '01.1' ...
    lines: list[OLine]
    number_line: str | None = None


def english_structure() -> tuple[list[Stanza], dict[int, list[str]]]:
    body, notes = page_split(abbyy_lines())
    texts = [ln.text.replace(SUP, "") for ln in body]
    start = next(i for i, t in enumerate(texts) if t.startswith("SUKHMANI"))
    end = next(i for i, t in enumerate(texts) if t.startswith("LUNAR DAYS"))
    title_line = body[start]
    body = body[start + 1:end]
    stanzas: list[Stanza] = []
    cur_ash = 0
    for ln in body:
        t = ln.text.replace(SUP, "").strip()
        m = re.match(r"^(SLOK|ASHTAPADI)\s+([IVXL]+)\b", t)
        if m:
            n = ROMAN.index(m.group(2)) + 1
            if m.group(1) == "SLOK":
                cur_ash = n
                stanzas.append(Stanza(f"{n:02d}.0-salok", []))
            else:
                assert n == cur_ash, (n, cur_ash)
                stanzas.append(Stanza(f"{n:02d}.1", []))
            continue
        st = stanzas[-1]
        anchors = STANZA_ANCHORS.get(cur_ash, {})
        if NUM_LINE.match(t) and not st.key.endswith("salok"):
            cur_num = int(st.key.split(".")[1])
            # a clean digit is the printed stanza number; other characters are OCR variants of
            # a number and stand for the next stanza
            num = int(t) if t.isdigit() else (cur_num + 1 if st.lines else cur_num)
            if st.lines:                         # a number line starts the next stanza
                if num <= cur_num:
                    raise ValueError(f"ashtapadi {cur_ash}: stanza number {t!r} after {cur_num}")
                stanzas.append(Stanza(f"{cur_ash:02d}.{num}", [], t))
            else:
                if num != cur_num:
                    raise ValueError(f"ashtapadi {cur_ash}: first stanza numbered {t!r}")
                st.number_line = t
            continue
        hit = [k for k, a in anchors.items() if t.startswith(a)]
        if hit and st.lines:
            cur_num = int(st.key.split(".")[1])
            if hit[0] <= cur_num:
                raise ValueError(f"anchor for stanza {hit[0]} found after stanza {cur_num}: {t!r}")
            stanzas.append(Stanza(f"{cur_ash:02d}.{hit[0]}", []))
        stanzas[-1].lines.append(ln)
    stanzas[0].lines.insert(0, title_line)     # 'SUKHMANI' + its footnote reference (title note)
    return stanzas, notes


def english_units() -> tuple[dict[str, dict], Counter]:
    stanzas, notes = english_structure()
    vocab = vocabulary()
    witness = _witness()
    stats: Counter = Counter()
    hyph_log: list[str] = []
    used: dict[int, int] = {}
    out: dict[str, dict] = {}
    for st in stanzas:
        texts, fns = [], []
        leaves = []
        for ln in st.lines:
            t = ln.text
            leaves.append(ln.leaf)
            # footnote references: superscript spans, numbered in reading order on each page
            def sup(m: re.Match) -> str:
                used[ln.leaf] = used.get(ln.leaf, 0) + 1
                k = used[ln.leaf]
                page_notes = notes.get(ln.leaf, [])
                if k <= len(page_notes):
                    fns.append((ln.leaf, k, page_notes[k - 1]))
                    stats["markers_superscript"] += 1
                else:
                    stats["superscript_without_note"] += 1
                return ""
            t = re.sub(SUP + r"[^" + SUP + r"]*" + SUP, sup, t)
            # an asterisk standing alone is a reference mark the OCR did not set as superscript
            if re.search(r"\s\*\s*$", t):
                used[ln.leaf] = used.get(ln.leaf, 0) + 1
                k = used[ln.leaf]
                page_notes = notes.get(ln.leaf, [])
                if k <= len(page_notes):
                    fns.append((ln.leaf, k, page_notes[k - 1]))
                    stats["markers_asterisk"] += 1
                t = re.sub(r"\s\*\s*$", "", t)
            texts.append(t)
        if st.key == "01.0-salok":
            texts = texts[1:]                  # drop the 'SUKHMANI' title line itself
        text = join_lines(texts, vocab, witness, stats, hyph_log)
        out[st.key] = {"text": text, "notes": fns, "number_line": st.number_line,
                       "pages": sorted({l - LEAF_OFFSET for l in leaves})}
    # footnotes whose reference mark the OCR lost: attach to the stanza holding that page
    for leaf, nl in notes.items():
        for k in range(used.get(leaf, 0) + 1, len(nl) + 1):
            page = leaf - LEAF_OFFSET
            holders = [key for key, u in out.items() if page in u["pages"]]
            target = holders[0] if holders else None
            if target is None:
                raise ValueError(f"no stanza on page {page} for footnote {k}")
            out[target]["notes"].append((leaf, k, nl[k - 1]))
            out[target].setdefault("unplaced_notes", []).append(k)
            stats["notes_without_marker"] += 1
    stats["hyphenation_log"] = hyph_log
    return out, stats


def gurmukhi_units() -> dict[str, list[dict]]:
    lines = gurbani.bani_lines("SKMI")
    out: dict[str, list[dict]] = {}
    i = 0
    assert lines[0]["text"] == "ਗਉੜੀ ਸੁਖਮਨੀ ਮਃ ੫ ॥", lines[0]
    ash = 0
    key = None
    cur: list[dict] = []
    pending_head: list[dict] = [lines[0]]        # composition heading goes with the first salok
    for ln in lines[1:]:
        t = ln["text"]
        if t == "ਸਲੋਕੁ ॥":
            if key:
                out[key] = cur
            ash += 1
            key, cur = f"{ash:02d}.0-salok", pending_head + [ln]
            pending_head = []
            continue
        if t == "ਅਸਟਪਦੀ ॥":
            out[key] = cur
            key, cur = f"{ash:02d}.1", [ln]
            continue
        cur.append(ln)
        m = re.search(r"॥([੦-੯]+)॥(?:[੦-੯]+॥)?$", t)
        if m and not key.endswith("salok"):
            n = gurbani.gurmukhi_int(m.group(1))
            assert key == f"{ash:02d}.{n}", (key, n, t)
            # the 'Rahau' couplet after pad 1 of ashtapadi 1 belongs to pad 1
            out[key] = cur
            key, cur = (f"{ash:02d}.{n + 1}" if n < 8 else None), []
        elif t.endswith("ਰਹਾਉ ॥") and key == "01.2":
            out["01.1"] += cur
            cur = []
    if key and cur:
        out[key] = cur
    assert ash == 24 and len(out) == 24 * 9, (ash, len(out))
    return out
