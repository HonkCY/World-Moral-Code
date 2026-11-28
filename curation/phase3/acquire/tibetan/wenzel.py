"""H. Wenzel, "Bśes-pai phrin-yig ('Friendly Epistle')", Journal of the Pali Text Society 1886,
pp. 1–32 — English translation (from the Tibetan) of Nāgārjuna's Suhṛllekha, with extracts that
Wenzel translated from the Tibetan commentary of Mahāmati (Blo-gros-chen-po).

Two independent OCR texts of the same printed volume (archive.org) are used:
  B  journalofpalitex0000unse   (base text: its OCR is markedly better)
  A  journalpalitext12socigoog  (Google scan) — second witness
Every character of the output comes from B, except where the curated witness-choice list
(wenzel_choices.tsv) takes A's reading of the same printed words.

Processing (each step is recorded in the work notes):
  1. the article region runs from Wenzel's title line ('In Sanscrit: Suhridlekha (sic); …') to
     the colophon ending 'Bande Dpal-rtsegs.'; the preface is not used;
  2. running page headers ('8 NAGARJUNA'S "FRIENDLY EPISTLE."', 'BŚES PAI PHRIN YIG. 7') are
     removed; a paragraph that starts with a note mark right before a page header is a page-foot
     footnote; lone printer's marks (<= 3 characters) are dropped;
  3. lines are joined; a line-end hyphen is removed or kept according to the curated list
     wenzel_hyphen.tsv (removed when the halves form one word, kept in compounds such as
     'Yoga-lord');
  4. structure (on B): a verse starts with '<n>. ' where n is the next expected number (OCR digit
     confusions such as 8/3, 9/2 accepted only at that position); 'Comm.' paragraphs are Wenzel's
     translations from Mahāmati's commentary; all other paragraphs, and reference parentheses
     closing a verse ('(Cf. …)', '(s. …)'), are Wenzel's own annotations;
  5. witness reconciliation: B and A are aligned word by word (difflib on letter keys); where
     they differ, wenzel_choices.tsv records which reading is used (B by default; A where B's
     word is not a word and A's is, plus a few reviewed cases);
  6. whitespace normalised.  OCR errors that both witnesses share, or that the choice rule does
     not cover, are NOT corrected.
"""

from __future__ import annotations

import csv
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import read, ws  # noqa: E402

IA = "https://archive.org/download/"
WITNESS = {
    "A": IA + "journalpalitext12socigoog/journalpalitext12socigoog_djvu.txt",
    "B": IA + "journalofpalitex0000unse/journalofpalitex0000unse_djvu.txt",
}
META = {
    "A": "https://archive.org/metadata/journalpalitext12socigoog",
    "B": "https://archive.org/metadata/journalofpalitex0000unse",
}
HYPHEN_TSV = HERE / "wenzel_hyphen.tsv"
CHOICES_TSV = HERE / "wenzel_choices.tsv"

TITLE_START = re.compile(r"^In Sans\S*\s*:")
END = re.compile(r"Dpal-rtsegs[.,]")
PAGE = "\x00PAGE"


def is_header_line(ln: str) -> bool:
    s = ln.strip()
    if len(s) > 50:
        return False
    if re.search(r"(?i)\bpai\s+ph\S{1,4}\s+\S?ig\b", s):
        return True
    return bool(re.search(r"(?i)epist\w*\W{0,4}\d{0,3}\W{0,3}$", s) and
                re.search(r"(?i)n\S{0,3}g\S{0,3}r\S{0,2}j|n\S{0,2}a\S{0,3}a\S{0,3}j", s))


def article_lines(w: str) -> list[str]:
    lines = read(WITNESS[w]).split("\n")
    s = next(i for i, ln in enumerate(lines) if TITLE_START.search(ln.strip()))
    e = next(i for i in range(s, len(lines)) if END.search(lines[i]))
    return [PAGE if is_header_line(ln) else ln.rstrip() for ln in lines[s:e + 1]]


FOOTMARK = re.compile(r"^(?:[*†‡§¶]|\d{1,2}\s|[‘'´`]\s|[\"“]\s)")


def paragraphs(w: str) -> list[dict]:
    """[{kind: para|foot|mark, lines, after_page}] in reading order (headers removed)."""
    paras: list[dict] = []
    cur: list[str] = []
    after_page = False
    pending_page = False

    def close():
        nonlocal cur, after_page, pending_page
        if cur:
            paras.append({"kind": "para", "lines": cur, "after_page": after_page, "before_page": False})
            after_page = False
        cur = []

    for ln in article_lines(w):
        if ln == PAGE:
            close()
            if paras:
                paras[-1]["before_page"] = True
            after_page = True
            continue
        if not ln.strip():
            close()
            continue
        cur.append(ln.strip())
    close()
    for p in paras:
        t = "\n".join(p["lines"])
        if len(t.strip()) <= 3:
            p["kind"] = "mark"
    # footnotes: note-mark paragraphs immediately before a page break
    for i, p in enumerate(paras):
        if p["before_page"]:
            j = i
            while j >= 0 and paras[j]["kind"] == "para" and FOOTMARK.match(paras[j]["lines"][0]) \
                    and not VSTART.match(paras[j]["lines"][0]):
                paras[j]["kind"] = "foot"
                if j + 1 < len(paras) and paras[j + 1].get("after_page") is False:
                    pass
                j -= 1
                if j >= 0 and not paras[j]["before_page"] and paras[j + 1]["kind"] == "foot":
                    # only consecutive paragraphs that all sit at the page foot
                    if not FOOTMARK.match(paras[j]["lines"][0]):
                        break
    return paras


# ------------------------------------------------------------------ line joining
def _load_hyphen() -> dict[tuple[str, str], str]:
    out = {}
    if HYPHEN_TSV.exists():
        for row in csv.reader(open(HYPHEN_TSV, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
            if row and not row[0].startswith("#"):
                out[(row[0], row[1])] = row[2]
    return out


_HYPH: dict | None = None
HYPHEN_SEEN: dict[tuple[str, str], int] = {}


def join_lines(lines: list[str]) -> str:
    """Join physical lines.  A line-end hyphen joins the halves without a space; the hyphen is
    removed when wenzel_hyphen.tsv says 'join', kept when it says 'keep'."""
    global _HYPH
    if _HYPH is None:
        _HYPH = _load_hyphen()
    out = ""
    for ln in lines:
        ln = ln.strip()
        if not out:
            out = ln
            continue
        m = re.search(r"([A-Za-z]+)-$", out)
        if m and not out.endswith("--"):
            r = re.match(r"([A-Za-z]+)", ln)
            pair = (m.group(1), r.group(1) if r else "")
            HYPHEN_SEEN[pair] = HYPHEN_SEEN.get(pair, 0) + 1
            if _HYPH.get(pair) == "join":
                out = out[:-1] + ln
            else:
                out = out + ln
        else:
            out = out + " " + ln
    return ws(out)


# ------------------------------------------------------------------ structure (B)
COMM = re.compile(r"^[\W_]{0,3}\s*(?:Comm|Gomm|Oomm)\b(?!\.?\))")
VSTART = re.compile(r"^[\W_]{0,2}\s*([0-9IlOSB]{1,3})(?:[.,]\s+|\s+(?=[A-Z(‘“\"']))")
CONFUSE = {("3", "8"), ("8", "3"), ("2", "9"), ("9", "2"), ("1", "7"), ("7", "1"),
           ("I", "1"), ("l", "1"), ("B", "5"), ("S", "5")}
TERMINAL = re.compile(r"""[.?!]["'”’)\]]*\s*$""")
NOTE_INLINE = re.compile(r"^(?:On |Cf\.|\(Cf\.|\(cf\.|\(s\.|\(S\.|S\. |s\. )")
REF_MARK = r"(?:\bCf\.|\bcf\.|\b[sS][.!]\s|Dharm|Dhamm|Udanav|Manu,|Divyav|Bohtl|Spr\.|ibid)"
TRAILING_REF = re.compile(r"""(?<=[.?!”’"])\s+(\((?=[^()]*""" + REF_MARK + r""")[^()]*(?:\([^()]*\)[^()]*)*\)\.?)\s*$""")


def num_ok(tok: str, n: int) -> bool:
    t = str(n)
    if tok == t:
        return True
    if len(tok) == len(t) and all(a == b or (a, b) in CONFUSE for a, b in zip(tok, t)):
        return True
    return len(tok) == len(t) + 1 and tok.startswith(t)


def parse_structure(w: str = "B") -> dict:
    verses: dict[int, dict] = {}
    title, invoc, colophon = [], [], []
    dropped: list[str] = []
    cur = 0
    block: tuple[str, list] | None = None
    phase = "title"
    for p in paragraphs(w):
        if p["kind"] == "mark":
            dropped.append("printer's mark: " + " ".join(p["lines"]))
            continue
        if p["kind"] == "foot":
            if cur:
                verses[cur]["notes"].append(list(p["lines"]))
                dropped.append(f"page-foot footnote -> annotation of v{cur}: " + " ".join(p["lines"])[:70])
            continue
        first = True
        for ln in p["lines"]:
            m = VSTART.match(ln)
            if m and cur < 123 and num_ok(m.group(1), cur + 1):
                cur += 1
                phase = "verses"
                verses[cur] = {"lines": [ln[m.end():]], "comm": [], "notes": [], "ocr_number": m.group(1),
                               "start_line": ln}
                block = ("verse", verses[cur]["lines"])
                first = False
                continue
            if phase == "title":
                if re.match(r"^Praise to Manju", ln) or (block and block[0] == "invoc"):
                    invoc.append(ln)
                    block = ("invoc", invoc)
                else:
                    title.append(ln)
                    block = ("title", title)
                first = False
                continue
            if cur == 123 and first and re.match(r"^(The friendly epistle|Translated, corrected)", ln):
                colophon.append([ln])
                block = ("colophon", colophon[-1])
                first = False
                continue
            if COMM.match(ln):
                nb = [ln]
                verses[cur]["comm"].append(nb)
                block = ("comm", nb)
                first = False
                continue
            bkind, blines = block
            prev_text = join_lines(blines)
            if first:
                if bkind == "verse" and (not TERMINAL.search(prev_text) or re.match(r"^[a-z]", ln)):
                    blines.append(ln)
                elif bkind in ("comm", "note", "colophon") and (re.match(r"^[a-z]", ln) or not TERMINAL.search(prev_text)):
                    blines.append(ln)
                else:
                    nb = [ln]
                    verses[cur]["notes"].append(nb)
                    block = ("note", nb)
            else:
                if bkind == "verse" and TERMINAL.search(prev_text) and NOTE_INLINE.match(ln):
                    nb = [ln]
                    verses[cur]["notes"].append(nb)
                    block = ("note", nb)
                else:
                    blines.append(ln)
            first = False
    return {"title": title, "invocation": invoc, "verses": verses, "colophon": colophon, "dropped": dropped}


def pieces(struct: dict) -> list[tuple[str, str]]:
    """Ordered (piece_id, text) for the whole article; piece ids: title, invocation, v001,
    v001.comm1, v001.note1, …, colophon1, colophon2.  A closing reference parenthesis of a verse is
    split off as its first note."""
    out = [("title", join_lines(struct["title"])), ("invocation", join_lines(struct["invocation"]))]
    for n in sorted(struct["verses"]):
        v = struct["verses"][n]
        text = join_lines(v["lines"])
        notes = [join_lines(x) for x in v["notes"]]
        m = TRAILING_REF.search(text)
        if m:
            notes.insert(0, m.group(1))
            text = text[:m.start()].rstrip()
        out.append((f"v{n:03d}", text))
        for k, c in enumerate(v["comm"], 1):
            out.append((f"v{n:03d}.comm{k}", join_lines(c)))
        for k, x in enumerate(notes, 1):
            out.append((f"v{n:03d}.note{k}", x))
    for k, c in enumerate(struct["colophon"], 1):
        out.append((f"colophon{k}", join_lines(c)))
    return out


# ------------------------------------------------------------------ witness reconciliation
def key(tok: str) -> str:
    return re.sub(r"[^a-z0-9]", "", tok.lower())


def a_stream() -> list[str]:
    """Witness A's article as words (punctuation-only tokens left out, so that a reading taken
    from A never brings A's stray punctuation with it)."""
    toks: list[str] = []
    for p in paragraphs("A"):
        if p["kind"] == "mark":
            continue
        toks += [t for t in join_lines(p["lines"]).split() if key(t)]
    return toks


def candidates(pcs: list[tuple[str, str]]) -> list[dict]:
    """Word-level disagreements between B (pieces) and A (whole article)."""
    btoks, owner = [], []
    for pid, text in pcs:
        for t in text.split():
            btoks.append(t)
            owner.append(pid)
    atoks = a_stream()
    sm = SequenceMatcher(None, [key(t) for t in btoks], [key(t) for t in atoks], autojunk=False)
    out = []
    seen: dict[tuple, int] = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "replace" or (i2 - i1) > 3 or (j2 - j1) > 3:
            continue
        if len({owner[i] for i in range(i1, i2)}) != 1:
            continue
        b = " ".join(btoks[i1:i2])
        a = " ".join(atoks[j1:j2])
        pid = owner[i1]
        k = (pid, b, a)
        seen[k] = seen.get(k, 0) + 1
        out.append({"piece": pid, "b": b, "a": a, "occ": seen[k], "i1": i1, "i2": i2})
    return out, btoks, owner


def _load_choices() -> dict[tuple, str]:
    out = {}
    if CHOICES_TSV.exists():
        for row in csv.reader(open(CHOICES_TSV, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
            if row and not row[0].startswith("#") and len(row) >= 5:
                out[(row[0], row[1], row[2], int(row[3]))] = row[4]
    return out


def reconcile(pcs: list[tuple[str, str]], strict: bool = True) -> tuple[list[tuple[str, str]], dict]:
    cands, btoks, owner = candidates(pcs)
    choices = _load_choices()
    toks = list(btoks)
    stats = {"candidates": len(cands), "taken_from_A": 0, "kept_B": 0, "missing": []}
    for c in sorted(cands, key=lambda c: -c["i1"]):
        dec = choices.get((c["piece"], c["b"], c["a"], c["occ"]))
        if dec is None:
            stats["missing"].append(c)
            dec = "B"
        if dec == "A":
            toks[c["i1"]:c["i2"]] = c["a"].split()
            owner[c["i1"]:c["i2"]] = [c["piece"]] * len(c["a"].split())
            stats["taken_from_A"] += 1
        else:
            stats["kept_B"] += 1
    if strict and stats["missing"]:
        raise SystemExit(f"{len(stats['missing'])} OCR disagreements not in {CHOICES_TSV.name}; "
                         "run wenzel_choices.py")
    out: dict[str, list[str]] = {}
    order: list[str] = []
    for t, pid in zip(toks, owner):
        if pid not in out:
            out[pid] = []
            order.append(pid)
        out[pid].append(t)
    result = [(pid, " ".join(out.get(pid, []))) for pid, _ in pcs]
    return result, stats


NOISE_TAIL = re.compile(r"""(?<=[.?!;:,)])\s+(?=\S{1,3}$)(\S{1,3})$""")
# punctuation only (incl. '_'), a 1-2 letter fragment without a full stop, or a quote + digit
NOISE_TOKEN = re.compile(r"""(?:[^\w\s]|_){1,3}|[A-Za-zé]{1,2}|[“"‘'][0-9]""")


def tidy(text: str, stats: dict) -> str:
    """Recorded clean-ups: (1) footnote reference asterisks are removed; (2) after the final
    punctuation, a last token that is scanner noise — punctuation only, a one- or two-letter
    fragment without a full stop, or a quote followed by a digit ('fw', 'é', '“4', '|', ',') —
    is removed (references such as 'v.', 'ff.', '5.)' are not touched)."""
    if "*" in text:
        stats["asterisks"] = stats.get("asterisks", 0) + text.count("*")
        text = ws(text.replace("*", " "))
        text = re.sub(r"\s+([,;:.)])", r"\1", text)
    while True:
        m = NOISE_TAIL.search(text)
        if not m or not NOISE_TOKEN.fullmatch(m.group(1)):
            break
        stats.setdefault("noise_tails", []).append(m.group(1))
        text = text[:m.start()].rstrip()
    return text


def parse() -> dict:
    """Final structure: {'title','invocation','verses':{n:{'text','comm':[...],'notes':[...]}},
    'colophon':[...], 'dropped', 'stats'}"""
    struct = parse_structure("B")
    pcs = pieces(struct)
    rec, stats = reconcile(pcs)
    rec = [(pid, tidy(t, stats)) for pid, t in rec]
    d = dict(rec)
    verses = {}
    for n in sorted(struct["verses"]):
        vid = f"v{n:03d}"
        verses[n] = {"text": d[vid],
                     "comm": [d[p] for p, _ in pcs if p.startswith(vid + ".comm")],
                     "notes": [d[p] for p, _ in pcs if p.startswith(vid + ".note")],
                     "ocr_number": struct["verses"][n]["ocr_number"]}
    return {"title": d["title"], "invocation": d["invocation"], "verses": verses,
            "colophon": [d[p] for p, _ in pcs if p.startswith("colophon")],
            "dropped": struct["dropped"], "stats": stats}


if __name__ == "__main__":
    struct = parse_structure("B")
    pcs = pieces(struct)
    for pid, text in pcs:
        print(f"{pid}\t{text}")
    print("DROPPED", struct["dropped"], file=sys.stderr)
