#!/usr/bin/env python3
"""Build the Pali Vinaya works of World Moral Code (phase 3, group pali-vinaya).

    bash curation/phase3/acquire/pali-vinaya/fetch.sh        # once: fills the cache
    python3 -I curation/phase3/acquire/pali-vinaya/build.py  # deterministic rebuild

Input  (read-only cache): .cache/sources/pali-vinaya/bilara-data  — sparse checkout of
       suttacentral/bilara-data (branch `published`): Pali root text (Mahāsaṅgīti edition),
       Bhikkhu Brahmali's English translation, html markup templates, page references.
Output: data/corpus/sources/{sc-pli-ms-vin,sc-en-brahmali}.json
        data/corpus/works/{pli-vin-bu,pli-vin-bi,pli-vin-kd}.json
        data/corpus/segments/{pli-vin-bu,pli-vin-bi,pli-vin-kd}.json

Every character of segment text is copied from the cached files.  Cleaning: whitespace is
collapsed and trimmed; in the English, the inline tags <i lang='pi'>, <em>, <a href> are
removed (their inner text is kept) and the verse-joint marker <j> becomes a space.  Nothing
else is changed.  The html templates are used only to find structure (sections, headings,
rule paragraphs); the reference files only to compute PTS page locators.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
import sys
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import segment_display, write_source, write_work  # noqa: E402
import labels_zh as LZ  # noqa: E402

BD = ROOT / ".cache" / "sources" / "pali-vinaya" / "bilara-data"
SCRIPT = "curation/phase3/acquire/pali-vinaya/build.py"
RETRIEVED = "2026-11-19"
ACQUIRED_BY = "agent:claude-opus-5-5"
SRC_PLI = "sc-pli-ms-vin"
SRC_EN = "sc-en-brahmali"
LIMIT = 5000      # a segment's Pali and English text are each kept at or below this many characters
SHORT = 1500      # a Vibhaṅga rule whose whole text fits in this many characters stays one segment

LINE_META = {"o": {"role": "original", "lang": "pli", "source_id": SRC_PLI},
             "en": {"role": "translation", "lang": "en", "source_id": SRC_EN}}


# ----------------------------------------------------------------------------- files
def git_head() -> str:
    return subprocess.run(["git", "-C", str(BD), "rev-parse", "HEAD"], capture_output=True,
                          check=True, text=True).stdout.strip()


def rel_paths(prefix: str) -> dict[str, str]:
    """uid -> path relative to root/pli/ms/ (without the _root-pli-ms.json suffix)."""
    base = BD / "root" / "pli" / "ms"
    out = {}
    for p in sorted((base / "vinaya").rglob("*_root-pli-ms.json")):
        rel = p.relative_to(base).as_posix()[: -len("_root-pli-ms.json")]
        uid = rel.rsplit("/", 1)[-1]
        if uid.startswith(prefix):
            out[uid] = rel
    return out


def load(rel: str):
    def j(p: Path):
        with open(p, encoding="utf-8") as fh:
            return json.load(fh, object_pairs_hook=OrderedDict)
    R = j(BD / "root" / "pli" / "ms" / f"{rel}_root-pli-ms.json")
    T = j(BD / "translation" / "en" / "brahmali" / f"{rel}_translation-en-brahmali.json")
    H = j(BD / "html" / "pli" / "ms" / f"{rel}_html.json")
    rp = BD / "reference" / "pli" / "ms" / f"{rel}_reference.json"
    F = j(rp) if rp.exists() else {}
    assert list(R) == list(H) and set(T) <= set(R), rel
    return R, T, H, F


USED_FILES: dict[str, list[str]] = {"root": [], "translation": [], "html": [], "reference": []}


def note_files(rel: str) -> None:
    USED_FILES["root"].append(f"root/pli/ms/{rel}_root-pli-ms.json")
    USED_FILES["translation"].append(f"translation/en/brahmali/{rel}_translation-en-brahmali.json")
    USED_FILES["html"].append(f"html/pli/ms/{rel}_html.json")
    rp = f"reference/pli/ms/{rel}_reference.json"
    if (BD / rp).exists():
        USED_FILES["reference"].append(rp)


def files_hash(paths: list[str]) -> str:
    h = hashlib.sha256()
    for rp in sorted(set(paths)):
        h.update(rp.encode() + b"\0")
        h.update((BD / rp).read_bytes() + b"\0")
    return h.hexdigest()


# ----------------------------------------------------------------------------- text
WS = re.compile(r"\s+")
EN_TAG = re.compile(r"</?(?:i|em|a)\b[^>]*>")


def clean_pli(s: str) -> str:
    return WS.sub(" ", s).strip()


def clean_en(s: str) -> str:
    s = s.replace("<j>", " ")
    s = EN_TAG.sub("", s)
    if "<" in s or ">" in s:
        raise ValueError(f"unexpected markup in translation: {s!r}")
    return WS.sub(" ", s).strip()


# ----------------------------------------------------------------------------- html structure
TAG = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9]*)([^>]*)>")
VOID = {"hr", "br", "img", "meta", "link", "input"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
PARA_OPEN = {"p", "dt", "li", "blockquote", "dl", "ul", "ol", "hr"}


def parse_html(H: dict) -> dict:
    """Per segment key: the open elements around its text, and what opened right before it."""
    st: list[tuple[str, tuple]] = []
    out = {}

    def run(fragment: str, opened: list | None):
        for m in TAG.finditer(fragment):
            close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
            if tag in VOID:
                if opened is not None:
                    opened.append(tag)
                continue
            if close:
                for i in range(len(st) - 1, -1, -1):
                    if st[i][0] == tag:
                        del st[i:]
                        break
            else:
                c = re.search(r"class='([^']*)'", attrs)
                st.append((tag, tuple(c.group(1).split()) if c else ()))
                if opened is not None:
                    opened.append(tag)

    for key, tpl in H.items():
        pre, _, post = tpl.partition("{}")
        opened: list[str] = []
        run(pre, opened)
        secs = [c[0] for t, c in st if t == "section" and c and c[0] != "range"]
        heading = next((t for t, _ in st if t in HEADINGS), None)
        pcls = next((c for t, c in reversed(st) if t == "p"), ())
        licls = next((c for t, c in reversed(st) if t == "li"), ())
        if any(t in HEADINGS or t == "section" for t in opened):
            quality = 3
        elif any(t in PARA_OPEN for t in opened):
            quality = 2
        else:
            quality = 0
        out[key] = {"secs": secs, "header": any(t == "header" for t, _ in st), "heading": heading,
                    "rule": any(t == "p" and "rule" in c for t, c in st), "pcls": pcls, "licls": licls,
                    "quality": quality, "opened": opened}
        run(post, None)
    return out


# ----------------------------------------------------------------------------- PTS pages
PTS = re.compile(r"pts-vp-pli(\d+)\.(\d+)(?:-(\d+))?")
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}


class PageTracker:
    def __init__(self):
        self.cur = None

    def at(self, key: str, F: dict):
        for m in PTS.finditer(F.get(key, "")):
            self.cur = (int(m.group(1)), int(m.group(3) or m.group(2)))
        return self.cur


def pts_range(pages: list) -> str | None:
    pages = [p for p in pages if p]
    if not pages:
        return None
    a, b = pages[0], pages[-1]
    if a == b:
        return f"Vin {ROMAN[a[0]]} {a[1]}"
    if a[0] == b[0]:
        return f"Vin {ROMAN[a[0]]} {a[1]}–{b[1]}"
    return f"Vin {ROMAN[a[0]]} {a[1]}–{ROMAN[b[0]]} {b[1]}"


# ----------------------------------------------------------------------------- lines
class Line:
    __slots__ = ("key", "o", "en", "kind", "quality", "page", "info", "h2", "h3")

    def __init__(self, key, R, T, info, page):
        self.key = key
        self.o = clean_pli(R[key])
        self.en = clean_en(T.get(key, ""))
        self.kind = "heading" if info["heading"] else ("rule" if info["rule"] else None)
        self.quality = info["quality"]
        self.page = page
        self.info = info
        self.h2 = self.h3 = None

    def empty(self) -> bool:
        return not self.o and not self.en

    def as_json(self) -> dict:
        d = {"ref": self.key}
        if self.o:
            d["o"] = self.o
        if self.en:
            d["en"] = self.en
        if self.kind:
            d["kind"] = self.kind
        return d


def editorial(info: dict) -> bool:
    """Paragraphs the markup marks as the translator's own additions (class='add')."""
    return "add" in info["pcls"]


def text_size(lines: list[Line]) -> int:
    """Size the corpus check sees: the longer of the joined Pali and the joined English text."""
    o = [ln.o for ln in lines if ln.o]
    e = [ln.en for ln in lines if ln.en]
    return max(sum(map(len, o)) + max(len(o) - 1, 0), sum(map(len, e)) + max(len(e) - 1, 0))


CUT_PENALTY = {3: 0.0, 2: 0.25, 0: 3.0}


def split_lines(lines: list[Line], limit: int = LIMIT) -> list[list[Line]]:
    """Cut a run of lines into the fewest parts of at most `limit` characters, preferring cuts
    at headings/sections, then at paragraph starts, and balancing the part sizes."""
    if text_size(lines) <= limit:
        return [lines]
    n_l = len(lines)
    po = [0] * (n_l + 1); pe = [0] * (n_l + 1); co = [0] * (n_l + 1); ce = [0] * (n_l + 1)
    for i, ln in enumerate(lines):
        po[i + 1] = po[i] + len(ln.o); pe[i + 1] = pe[i] + len(ln.en)
        co[i + 1] = co[i] + (1 if ln.o else 0); ce[i + 1] = ce[i] + (1 if ln.en else 0)

    def size(i, j):
        return max(po[j] - po[i] + max(co[j] - co[i] - 1, 0), pe[j] - pe[i] + max(ce[j] - ce[i] - 1, 0))

    total = size(0, n_l)
    # a cut inside a paragraph is allowed only when that paragraph alone exceeds the limit
    allowed = [True] * (n_l + 1)
    starts = [i for i in range(n_l) if i == 0 or lines[i].quality >= 2] + [n_l]
    for a, b in zip(starts, starts[1:]):
        oversize = size(a, b) > limit
        for i in range(a + 1, b):
            allowed[i] = oversize
    n = max(2, math.ceil(total / limit))
    while True:
        target = total / n
        INF = float("inf")
        best = [[INF] * (n_l + 1) for _ in range(n + 1)]
        back = [[-1] * (n_l + 1) for _ in range(n + 1)]
        best[0][0] = 0.0
        for k in range(1, n + 1):
            for j in range(1, n_l + 1):
                for i in range(j - 1, -1, -1):
                    s = size(i, j)
                    if s > limit and j - i > 1:
                        break
                    if best[k - 1][i] == INF or not allowed[i]:
                        continue
                    cost = best[k - 1][i] + ((s - target) / target) ** 2
                    if i > 0:
                        cost += CUT_PENALTY[lines[i].quality]
                    if cost < best[k][j]:
                        best[k][j] = cost; back[k][j] = i
        if best[n][n_l] < INF:
            parts, j = [], n_l
            for k in range(n, 0, -1):
                i = back[k][j]
                parts.append(lines[i:j]); j = i
            return parts[::-1]
        n += 1


# ----------------------------------------------------------------------------- segments
SC_CLASS = {"pj": "Pj", "ss": "Ss", "ay": "Ay", "np": "NP", "pc": "Pc", "pd": "Pd", "sk": "Sk", "as": "As"}


def sc_acronym(uid: str) -> tuple[str, str]:
    """('Bu Pj', '1') for pli-tv-bu-vb-pj1, ('Kd', '1') for pli-tv-kd1 (SuttaCentral style)."""
    m = re.match(r"pli-tv-(bu|bi)-vb-([a-z]+)(\d+(?:-\d+)?)$", uid)
    if m:
        return f"{m.group(1).capitalize()} {SC_CLASS[m.group(2)]}", m.group(3).replace("-", "–")
    m = re.match(r"pli-tv-kd(\d+)$", uid)
    if m:
        return "Kd", m.group(1)
    raise ValueError(uid)


def ref_range(lines: list[Line]) -> dict:
    a, b = lines[0].key, lines[-1].key
    ua, la = a.split(":"); ub, lb = b.split(":")
    (pa, na), (pb, nb) = sc_acronym(ua), sc_acronym(ub)
    if a == b:
        sc, conv = a, f"{pa} {na}:{la}"
    elif ua == ub:
        sc, conv = f"{ua}:{la}–{lb}", f"{pa} {na}:{la}–{lb}"
    else:
        assert pa == pb, (a, b)
        sc, conv = f"{a}–{b}", f"{pa} {na}:{la}–{nb}:{lb}"
    loc = {"conventional": conv, "suttacentral": sc}
    pts = pts_range([ln.page for ln in lines])
    if pts:
        loc["pts"] = pts
    return loc


def make_segment(sid, work, lines, label, label_zh, group, context, acr=None) -> dict:
    lines = [ln for ln in lines if not ln.empty()]
    assert lines, sid
    seg = {"id": sid, "work": work, "label": label, "label_zh": label_zh,
           "tradition": "buddhism", "system": "theravada",
           "locators": ref_range(lines), "group": group, "context": context,
           "line_meta": LINE_META, "lines": [ln.as_json() for ln in lines]}
    return seg


def emit(out: list, base_id, work, lines, label, label_zh, group, context, acr, sep):
    """Append one segment, or numbered parts if the lines exceed LIMIT.  `context` is a list,
    or a function giving the context of a part from its lines."""
    parts = split_lines([ln for ln in lines if not ln.empty()])
    ctx = context if callable(context) else (lambda _lines: context)
    if len(parts) == 1:
        out.append(make_segment(base_id, work, parts[0], label, label_zh, group, ctx(parts[0]), acr))
        return
    n = len(parts)
    for i, p in enumerate(parts, 1):
        out.append(make_segment(f"{base_id}{sep}p{i:02d}", work, p, f"{label}, part {i}/{n}",
                                f"{label_zh}（{i}/{n}）", group, ctx(p), acr))


# ----------------------------------------------------------------------------- Vibhaṅga
CLASS_ORDER = ["pj", "ss", "ay", "np", "pc", "pd", "sk", "as"]
CLASS_ACR = {"pj": "Pj", "ss": "Ss", "ay": "Ay", "np": "NP", "pc": "Pc", "pd": "Pd", "sk": "Sk", "as": "As"}
FUNCS = ["origin", "rule", "analysis", "nonoffence", "cases"]
FUNC_EN = {"origin": "origin story", "rule": "final ruling", "analysis": "analysis (definitions, permutations)",
           "nonoffence": "non-offences", "cases": "case studies"}
UID_RE = re.compile(r"pli-tv-(bu|bi)-vb-([a-z]+)(\d+)(?:-(\d+))?$")
STATS = Counter()
PROBLEMS: list[str] = []
GIST_KEYS: list[tuple] = []      # Khandhaka headings used in labels (for the label_zh table)


def unit_key(uid):
    m = UID_RE.match(uid)
    return (CLASS_ORDER.index(m.group(2)), int(m.group(3)))


def unit_code(uid) -> tuple[str, str, str, str]:
    """('bu', 'pd', '02-08', '2–8') for pli-tv-bu-vb-pd2-8."""
    m = UID_RE.match(uid)
    a, b = int(m.group(3)), m.group(4)
    if b:
        return m.group(1), m.group(2), f"{a:02d}-{int(b):02d}", f"{a}–{int(b)}"
    return m.group(1), m.group(2), f"{a:02d}", f"{a}"


def header_info(R, T, P):
    """Header lines (inside <header>): the path (collection, division, chapter, subchapter) and
    the title of the text."""
    ctx, title_o, title_en = [], "", ""
    for k, inf in P.items():
        if not inf["header"]:
            continue
        o, en = clean_pli(R[k]), clean_en(T.get(k, ""))
        if inf["heading"] == "h1":
            title_o, title_en = o, en
        elif o and o != "~":
            ctx.append(o)
    return ctx, title_o, title_en


def strip_num(title: str) -> str:
    return re.sub(r"^[\d–\-\.\s]+", "", title).strip()


def build_vibhanga(div: str) -> list[dict]:
    work = f"pli-vin-{div}"
    dname = "Bhikkhuvibhaṅga" if div == "bu" else "Bhikkhunīvibhaṅga"
    dacr = "Bu" if div == "bu" else "Bi"
    uids = sorted(rel_paths(f"pli-tv-{div}-vb").items(), key=lambda kv: unit_key(kv[0]))
    segs: list[dict] = []
    pages = PageTracker()
    vagga_count: Counter = Counter()
    for uid, rel in uids:
        R, T, H, F = load(rel)
        note_files(rel)
        P = parse_html(H)
        _, cls, code, num_disp = unit_code(uid)
        ctx_head, title_o, title_en = header_info(R, T, P)
        lines = []
        for k in R:
            page = pages.at(k, F)
            if P[k]["header"]:
                continue
            ln = Line(k, R, T, P[k], page)
            if editorial(P[k]):
                STATS["skipped_translator_additions"] += 1
                PROBLEMS.append(f"{k}: translator's addition (class='add', no Pali) not included: “{ln.en}”")
                continue
            if ln.empty():
                STATS["skipped_empty_lines"] += 1
                continue
            lines.append(ln)
        if not lines:
            STATS["files_without_text"] += 1
            PROBLEMS.append(f"{uid}: no Pali text in the source (title “{title_en}”); nothing to include")
            continue
        STATS[f"{div}_files"] += 1
        acr = f"{dacr} {CLASS_ACR[cls]} {num_disp}"
        kanda_ctx = ctx_head[:3]
        rule_ctx = ctx_head + ([title_o] if title_o else [])
        name_zh = LZ.rule_name(div, cls, code)
        cls_zh = LZ.CLASS_ZH[cls]
        div_zh = LZ.DIV_ZH[div]
        unit_label = f"{acr} {strip_num(title_o)} (“{strip_num(title_en)}”)"
        unit_label_zh = f"{div_zh}・{cls_zh} {num_disp}（{name_zh}）"
        group = f"pli.vin.{div}.{cls}{code}"

        # ---- classify lines
        buckets: dict[str, list[Line]] = {f: [] for f in FUNCS}
        intro, veranja, tail = [], [], []
        seq: list[str] = []
        cur = None
        pending: list[Line] = []
        seen_origin = seen_rule = ended = False
        for ln in lines:
            secs = ln.info["secs"]
            top = secs[0] if secs else None
            pcls = ln.info["pcls"]
            first = ln.key.split(":")[1].split(".")[0]
            if cls == "as":
                (tail if first in ("4", "5") else buckets["rule"]).append(ln)
                continue
            if uid == "pli-tv-bu-vb-pj1" and first in ("1", "2", "3", "4"):
                veranja.append(ln)
                continue
            if ended:
                tail.append(ln)
                continue
            if top == "patimokkha":
                fn = "rule" if (seen_origin or seen_rule) else "intro"
                if fn == "rule":
                    seen_rule = True
            elif top == "nidana":
                if seen_rule:
                    raise ValueError(f"{ln.key}: origin story after the final ruling")
                fn = "origin"; seen_origin = True
            elif top in ("suttanta", "jataka", "kamma", "formal-statement"):
                fn = "analysis" if seen_rule else "origin"
                seen_origin = seen_origin or not seen_rule
            elif top in ("padabhajaniya", "cakka"):
                fn = "analysis"
            elif top == "anapatti":
                fn = "nonoffence"
            elif top == "vinaya-vinita":
                fn = "cases"
            elif top is None:
                if cur is None and not intro:
                    # unsectioned lines before anything else (e.g. the homage “Namo tassa …” that
                    # opens a book) go with whatever follows them
                    pending.append(ln)
                    continue
                fn = cur or "origin"
            else:
                raise ValueError(f"{ln.key}: unexpected section {top}")
            if fn == "intro":
                intro.extend(pending + [ln])
            else:
                buckets[fn].extend(pending + [ln])
                if not seq or seq[-1] != fn:
                    seq.append(fn)
                cur = fn
            pending = []
            if "endsutta" in pcls:
                ended = True
        if pending:
            buckets["origin"][:0] = pending
            seq.insert(0, "origin") if (not seq or seq[0] != "origin") else None
        # functions must follow the text order origin < rule < analysis < nonoffence < cases
        if [FUNCS.index(f) for f in seq] != sorted(FUNCS.index(f) for f in seq) or len(seq) != len(set(seq)):
            raise ValueError(f"{uid}: functions out of order: {seq}")

        # ---- class introduction (first rule of a class)
        if intro:
            segs.append(make_segment(f"pli.vin.{div}.{cls}.intro", work, intro,
                                     f"{dacr} {CLASS_ACR[cls]} introduction ({ctx_head[2] if len(ctx_head) > 2 else cls})",
                                     f"{div_zh}・{cls_zh}・誦出序", f"pli.vin.{div}.{cls}", kanda_ctx,
                                     f"{dacr} {CLASS_ACR[cls]} {num_disp}"))
        # ---- Verañja chapter (opens pli-tv-bu-vb-pj1)
        if veranja:
            emit(segs, f"pli.vin.{div}.veranja", work, veranja,
                 "Bu Verañjakaṇḍa (“At Verañjā: the origin of the Monastic Law”)",
                 "比丘分別・毘蘭若章（律的緣起）", f"pli.vin.{div}.veranja", ctx_head[:2], "Bu Pj 1", ".")

        # ---- tail: vagga end + summary verse / class conclusion / book conclusion
        vagga_lines, concl_lines, book_lines = [], [], []
        state = "vagga"
        for ln in tail:
            top = ln.info["secs"][0] if ln.info["secs"] else None
            first = ln.key.split(":")[1].split(".")[0]
            if cls == "as" and first in ("4", "5"):
                state = "book"
            elif top == "patimokkha" and state == "vagga":
                state = "concl"
            {"vagga": vagga_lines, "concl": concl_lines, "book": book_lines}[state].append(ln)
        has_uddana = any("uddana" in ln.info["secs"] for ln in vagga_lines)
        if vagga_lines and not has_uddana:
            # a lone end-of-subchapter line stays with the rule it closes
            last = [f for f in FUNCS if buckets[f]][-1]
            buckets[last].extend(vagga_lines)
            if any("endvagga" in ln.info["pcls"] for ln in vagga_lines):
                vagga_count[cls] += 1
            vagga_lines = []

        # ---- the rule itself
        body = [ln for f in FUNCS for ln in buckets[f]]
        if cls == "as":
            segs.append(make_segment(f"pli.vin.{div}.{cls}{code}", work, body,
                                     f"{dacr} As 1–7 Adhikaraṇasamatha (“The settling of legal issues”): introduction, the seven principles, conclusion",
                                     f"{div_zh}・{cls_zh} 1–7（{name_zh}）", group, rule_ctx, acr))
            STATS[f"{div}_rules"] += 7
        elif text_size(body) <= SHORT:
            present = ", ".join(FUNC_EN[f] for f in FUNCS if buckets[f])
            segs.append(make_segment(f"pli.vin.{div}.{cls}{code}", work, body,
                                     f"{unit_label}: whole rule ({present})",
                                     unit_label_zh, group, rule_ctx, acr))
            STATS[f"{div}_single_segment_rules"] += 1
            STATS[f"{div}_rules"] += rule_count(code)
        else:
            for f in FUNCS:
                if buckets[f]:
                    emit(segs, f"{group}.{f}", work, buckets[f], f"{unit_label}: {FUNC_EN[f]}",
                         f"{unit_label_zh}・{LZ.FUNC_ZH[f]}", group, rule_ctx, acr, "-")
            STATS[f"{div}_rules"] += rule_count(code)
        for f in FUNCS:
            if buckets[f]:
                STATS[f"{div}_has_{f}"] += 1

        if vagga_lines:
            vagga_count[cls] += 1
            vn = vagga_count[cls]
            vname = next((ln.o for ln in vagga_lines if "endvagga" in ln.info["pcls"]), "")
            segs.append(make_segment(f"pli.vin.{div}.{cls}.vagga{vn:02d}", work, vagga_lines,
                                     f"{dacr} {CLASS_ACR[cls]} end of subchapter {vn} ({vname.rstrip('. ')}) with its summary verse",
                                     f"{div_zh}・{cls_zh}・第 {vn} 品結（攝頌）", f"pli.vin.{div}.{cls}",
                                     kanda_ctx, acr))
        if concl_lines:
            segs.append(make_segment(f"pli.vin.{div}.{cls}.conclusion", work, concl_lines,
                                     f"{dacr} {CLASS_ACR[cls]} conclusion ({ctx_head[2] if len(ctx_head) > 2 else cls})",
                                     f"{div_zh}・{cls_zh}・誦畢（問清淨{'・攝頌' if any('uddana' in ln.info['secs'] for ln in concl_lines) else ''}）",
                                     f"pli.vin.{div}.{cls}", kanda_ctx, acr))
        if book_lines:
            segs.append(make_segment(f"pli.vin.{div}.conclusion", work, book_lines,
                                     f"{dname}: conclusion of the recitation of the Monastic Code",
                                     f"{LZ.WORK_ZH[div]}・總結（波羅提木叉誦畢）", f"pli.vin.{div}.conclusion",
                                     ctx_head[:2], acr))
    return segs


def rule_count(code: str) -> int:
    if "-" in code:
        a, b = code.split("-")
        return int(b) - int(a) + 1
    return 1


# ----------------------------------------------------------------------------- Khandhaka
def build_khandhaka() -> list[dict]:
    work = "pli-vin-kd"
    segs: list[dict] = []
    pages = PageTracker()
    rels = rel_paths("pli-tv-kd")
    for n in range(1, 23):
        uid = f"pli-tv-kd{n}"
        rel = rels[uid]
        R, T, H, F = load(rel)
        note_files(rel)
        P = parse_html(H)
        head = [clean_pli(R[k]) for k in R if P[k]["header"] and clean_pli(R[k])]
        kd_title = head[-1]                       # e.g. "1. Mahākhandhaka"
        ctx_base = head                           # ["Theravāda Vinayapiṭaka", "Mahāvagga", "1. Mahākhandhaka"]
        kd_zh = LZ.KD_ZH[n]
        part_zh = "大品" if n <= 10 else "小品"
        sections: "OrderedDict[int, list[Line]]" = OrderedDict()
        uddana: list[Line] = []
        in_uddana = False
        run_h2 = run_h3 = None
        pending: list[Line] = []
        for k in R:
            page = pages.at(k, F)
            if P[k]["header"]:
                continue
            ln = Line(k, R, T, P[k], page)
            if ln.empty():
                STATS["skipped_empty_lines"] += 1
                PROBLEMS.append(f"{k}: segment empty in both Pali and English in the source; skipped")
                continue
            if ln.kind == "heading":
                if ln.info["heading"] == "h2":
                    run_h2, run_h3 = ln, None
                elif ln.info["heading"] == "h3":
                    run_h3 = ln
            ln.h2, ln.h3 = run_h2, run_h3
            if editorial(P[k]):
                raise ValueError(f"{k}: unexpected translator's addition in the Khandhaka")
            if P[k]["secs"] and P[k]["secs"][0] == "uddana":
                in_uddana = True
            if in_uddana:
                uddana.append(ln)
                continue
            sec = int(k.split(":")[1].split(".")[0])
            if sec == 0:            # a heading before section 1 (outside the header) opens section 1
                pending.append(ln)
                continue
            sections.setdefault(sec, []).extend(pending + [ln])
            pending = []

        assert not pending, uid

        def kd_ctx(lines, base=ctx_base):
            first = lines[0]
            out = list(base)
            if first.h2 is not None:
                out.append(first.h2.o or first.h2.en)
            if first.h3 is not None:
                out.append(first.h3.o or first.h3.en)
            return out

        for sec, lines in sections.items():
            heads = [ln for ln in lines if ln.kind == "heading"]
            own = (next((ln for ln in heads if ln.o), None)
                   or next((ln for ln in heads if ln.info["heading"] == "h2"), None))
            cont = own is None and lines[0].h2 is not None
            src = own if own is not None else lines[0].h2
            sub = heads[0] if (cont and heads) else None       # translator's sub-heading, if any
            title_o, title_en = (src.o, src.en) if src is not None else ("", "")
            disp = title_o or title_en
            label = (f"Kd {n}:{sec} {strip_num(kd_title)} — {disp}"
                     + (f" (“{strip_num(title_en)}”)" if title_o and title_en else "")
                     + (" (continued)" if cont else "")
                     + (f" — {sub.en}" if sub is not None else ""))
            gist = LZ.kd_gist(n, disp)
            sub_gist = LZ.kd_gist(n, sub.en) if sub is not None else None
            inner = (gist or "") + ("・續" if cont and gist else "") + (f"：{sub_gist}" if sub_gist else "")
            label_zh = f"{part_zh}・{kd_zh} 第 {sec} 節" + (f"（{inner}）" if inner else "")
            GIST_KEYS.append((n, disp, strip_num(title_en) if title_o else "", "main"))
            if sub is not None:
                GIST_KEYS.append((n, sub.en, "", "sub"))
            sid = f"pli.vin.kd{n:02d}.{sec:02d}"
            emit(segs, sid, work, lines, label, label_zh, sid, kd_ctx, f"Kd {n}", ".")
            STATS["kd_sections"] += 1
        if uddana:
            sid = f"pli.vin.kd{n:02d}.uddana"
            emit(segs, sid, work, uddana, f"Kd {n} {strip_num(kd_title)} — summary verses (uddāna) and closing lines",
                 f"{part_zh}・{kd_zh}・攝頌（目錄偈）", sid, ctx_base, f"Kd {n}", ".")
            STATS["kd_uddana"] += 1
        else:
            PROBLEMS.append(f"{uid}: no closing summary verse (uddāna) in this edition")
    return segs


# ----------------------------------------------------------------------------- completeness
def verify_complete(work: str, segs: list[dict], prefix: str) -> None:
    """Every non-header, non-empty bilara segment of the work's files appears exactly once."""
    want = []
    src = {}
    if prefix == "pli-tv-kd":
        uids = sorted(rel_paths(prefix).items(), key=lambda kv: int(kv[0][len("pli-tv-kd"):]))
    else:
        uids = sorted(rel_paths(prefix).items(), key=lambda kv: unit_key(kv[0]))
    for uid, rel in uids:
        R, T, H, F = load(rel)
        P = parse_html(H)
        for k in R:
            src[k] = (clean_pli(R[k]), clean_en(T.get(k, "")))
            if not P[k]["header"] and not editorial(P[k]) and (src[k][0] or src[k][1]):
                want.append(k)
    got = [ln["ref"] for s in segs for ln in s["lines"]]
    for s in segs:              # every line is the cleaned source text, verbatim
        for ln in s["lines"]:
            assert (ln.get("o", ""), ln.get("en", "")) == src[ln["ref"]], (s["id"], ln["ref"])
    order = {k: i for i, k in enumerate(want)}
    assert [order[k] for k in got] == sorted(order[k] for k in got), f"{work}: lines out of source order"
    dup = [k for k, c in Counter(got).items() if c > 1]
    missing = set(want) - set(got)
    extra = set(got) - set(want)
    assert not dup and not missing and not extra, (work, dup[:5], sorted(missing)[:5], sorted(extra)[:5])
    STATS[f"{work}_lines"] = len(got)


# ----------------------------------------------------------------------------- metadata
def sources(commit: str) -> None:
    lic_pub = json.loads((BD / "_publication.json").read_text(encoding="utf-8"))
    pub = next(v for v in (lic_pub.values() if isinstance(lic_pub, dict) else lic_pub)
               if v.get("publication_number") == "scpub8")
    site = json.loads((BD / "root/en/site/licensing_root-en-site.json").read_text(encoding="utf-8"))
    tree = f"https://github.com/suttacentral/bilara-data/tree/{commit}"
    write_source({
        "id": SRC_PLI,
        "title": "Pali Vinaya Piṭaka (Bhikkhuvibhaṅga, Bhikkhunīvibhaṅga, Khandhaka), Mahāsaṅgīti edition as published by SuttaCentral (bilara-data)",
        "urls": [f"{tree}/root/pli/ms/vinaya", "https://suttacentral.net/licensing"],
        "retrieved_at": RETRIEVED,
        "version": f"bilara-data published@{commit}",
        "sha256": {"root/pli/ms/vinaya (Bhikkhuvibhaṅga, Bhikkhunīvibhaṅga, Khandhaka files; path-sorted concatenation)": files_hash(USED_FILES["root"]),
                   "html/pli/ms/vinaya (structure templates for the same files)": files_hash(USED_FILES["html"]),
                   "reference/pli/ms/vinaya (page references for the same files)": files_hash(USED_FILES["reference"]),
                   "root/en/site/licensing_root-en-site.json": hashlib.sha256((BD / "root/en/site/licensing_root-en-site.json").read_bytes()).hexdigest()},
        "edition": "Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 (Pali root text in SuttaCentral's Bilara segmentation)",
        "translator": None,
        "language": "pli",
        "license": "Public domain (ancient original text; SuttaCentral licensing statement, section 3)",
        "license_url": "https://suttacentral.net/licensing",
        "redistributable": "yes",
        "attribution": "Mahāsaṅgīti Tipiṭaka / SuttaCentral (bilara-data)",
        "notes": [
            "Licence statement (SuttaCentral licensing page, string licensing:24, as published in bilara-data root/en/site/licensing_root-en-site.json): "
            + re.sub(r"<[^>]+>", "", site["licensing:24"]),
            "Reference data (licensing:25): " + re.sub(r"<[^>]+>", "", site["licensing:25"]),
            "SuttaCentral's request about AI (licensing:26–27, not a licence term): " + re.sub(r"<[^>]+>", "", site["licensing:27"]),
            f"Files: {len(set(USED_FILES['root']))} root files (221 Bhikkhuvibhaṅga, 126 Bhikkhunīvibhaṅga, 22 Khandhaka); "
            "Parivāra (pli-tv-pvr) and the separate Pātimokkha files (pli-tv-bu-pm, pli-tv-bi-pm) not used.",
            "The html and reference files of the same commit were used only for structure (sections, headings, rule paragraphs) and PTS page locators; no text was taken from them.",
            "Downloaded with a shallow, blob-less, sparse git clone (curation/phase3/acquire/pali-vinaya/fetch.sh).",
            "Same edition and commit as the Sutta Piṭaka root text recorded by the pali-sutta group as sc-pli-ms-sutta; kept as a separate record because the file set differs (the coordinator may merge the two).",
        ],
    })
    write_source({
        "id": SRC_EN,
        "title": "Bhikkhu Brahmali, “Theravāda Collection on Monastic Law” — English translation of the Pali Vinaya Piṭaka (SuttaCentral)",
        "urls": [f"{tree}/translation/en/brahmali/vinaya",
                 "https://github.com/suttacentral/bilara-data/blob/published/LICENSE.md"],
        "retrieved_at": RETRIEVED,
        "version": f"bilara-data published@{commit} (publication {pub['publication_number']}: {pub.get('publication_status', '')})",
        "sha256": {"translation/en/brahmali/vinaya (same file set; path-sorted concatenation)": files_hash(USED_FILES["translation"]),
                   "LICENSE.md": hashlib.sha256((BD / "LICENSE.md").read_bytes()).hexdigest(),
                   "_publication.json": hashlib.sha256((BD / "_publication.json").read_bytes()).hexdigest()},
        "edition": "SuttaCentral Bilara edition (segment-aligned with the Mahāsaṅgīti Pali)",
        "translator": "Bhikkhu Brahmali",
        "language": "en",
        "license": "CC0 1.0 (public domain dedication)",
        "license_url": pub["license"]["license_url"],
        "redistributable": "yes",
        "attribution": "Bhikkhu Brahmali / SuttaCentral",
        "notes": [
            "Licence statement in bilara-data _publication.json (scpub8): " + pub["license"]["license_statement"],
            "bilara-data LICENSE.md: " + " ".join((BD / "LICENSE.md").read_text(encoding="utf-8").split()),
            "Translation process (publication record): " + pub.get("translation_process", ""),
            "Note for the project: the licence statement above ends with the translator's request not to use the work in AI training datasets, for developing AI models or algorithms, or in AI-derived technologies; SuttaCentral's licensing page (licensing:27) similarly asks that its content not be used to create datasets for generative AI. These are requests, not licence conditions (the licence is CC0); whether the claim-extraction stages may read this translation is for the user to decide (see work/phase3/acquire/pali-vinaya.md).",
            "Translator's notes (bilara-data comment/en/brahmali) were not used.",
        ],
    })


COMMON_NOTES = [
    "Text: bilara-data root/pli/ms/vinaya (Pali, Mahāsaṅgīti edition) and translation/en/brahmali/vinaya (English), aligned by SuttaCentral segment id; each line keeps that id as `ref`.",
    "Cleaning: whitespace collapsed and trimmed in both texts; in the English the inline tags <i lang='pi' translate='no'>, <em> and <a href=…> were removed with their inner text kept (the <a> tags only appear in the translator's bracketed cross-references, e.g. “(To be expanded as in Bi NP 1:2.1.21–2.1.43, …)”), and the verse-joint marker <j> was replaced by a space. No other change.",
    "Header lines of each SuttaCentral text (collection, division, chapter, title) are not repeated as lines; they are used for `context` and labels.",
    "Headings inserted by the translator (empty in the Pali, e.g. “Origin story”, “Final ruling”, “Definitions”, “Permutations”, “Non-offenses”) are kept as lines with only `en` and `kind: heading`; headings present in the Pali are kept with both texts and `kind: heading`.",
    "Lines inside paragraphs that the SuttaCentral markup classes as rules (class='rule': preliminary and final rulings, allowances, prohibitions) carry `kind: rule`.",
    "Where Brahmali translated several Pali segments in one English segment, the other segments have no `en`; segments with neither text are left out.",
    "Locators: `suttacentral` = SuttaCentral uid and segment range; `conventional` = SuttaCentral acronym with the same range; `pts` = Pali Text Society edition volume and page(s) computed from bilara-data reference/pli/ms/vinaya (pts-vp-pli markers).",
    "Labels: `label` uses the Pali title and Brahmali's English title from the text header; `label_zh` (rule names, chapter names, function names) was written by the acquisition agent and is navigation metadata, not text.",
]


def work_meta(wid: str, segs: list[dict], commit: str) -> dict:
    base = {"collection": "pali-tipitaka", "tradition": "buddhism", "system": "theravada",
            "layer": "primary_text", "genre": "monastic_code", "languages": ["pli", "en"],
            "sources": [SRC_PLI, SRC_EN],
            "translation_note_zh": "英譯為 Bhikkhu Brahmali《Theravāda Collection on Monastic Law》（SuttaCentral，CC0）；中文由整理者依巴利文與英譯轉述。",
            "acquired_by": ACQUIRED_BY, "acquired_at": RETRIEVED, "script": SCRIPT}
    notes = [f"bilara-data commit {commit} (branch published)."] + COMMON_NOTES
    if wid == "pli-vin-bu":
        return {"id": wid, "title_zh": "比丘分別（大分別）", "title_orig": "Mahāvibhaṅga (Bhikkhuvibhaṅga)",
                "title_en": "The Great Analysis (analysis of the monks' Monastic Code)", **base,
                "authority_zh": "上座部視為佛語（三藏・律藏・經分別）。所含二二七條比丘學處即上座部比丘每半月誦出的《波羅提木叉》，至今仍是上座部僧團的戒律依據；學處之外的緣起故事、語釋與犯相分別亦屬聖典。",
                "date_zh": "口傳形成約前 5–前 3 世紀：學處條文為較早層，緣起、語釋、犯相與判例的定型較晚；依上座部傳統於前 1 世紀在斯里蘭卡寫定。",
                "unitization_zh": "以學處（戒條）為單位，依原典結構按功能切分：制戒因緣（origin）、最終戒條（rule；先前的初制與隨制留在制戒因緣中）、語釋與犯相（analysis）、不犯（nonoffence）、判例（cases）；超過約 5,000 字元者在標題或段落處再分 -p01、-p02…。全文不超過約 1,500 字元的短學處（多為眾學）整條一段。各篇之首的誦出序、篇末的誦畢問清淨與攝頌、品末攝頌、毘蘭若章與全書總結各自成段。",
                "coverage": {"complete": True,
                             "scope_zh": "比丘分別全部 227 條學處（波羅夷 4、僧殘 13、不定 2、捨墮 30、波逸提 92、悔過 4、眾學 75、滅諍 7）及其緣起、語釋、犯相、不犯與判例，連同毘蘭若章、各篇誦出序與結語、品末攝頌與全書總結。",
                             "excluded_zh": None},
                "notes": notes + [
                    "Verañjakaṇḍa (pli-tv-bu-vb-pj1 sections 1–4) is its own unit (pli.vin.bu.veranja…), not part of Pārājika 1.",
                    "The seven adhikaraṇasamatha are one segment (pli.vin.bu.as01-07), as in the source (one text, pli-tv-bu-vb-as1-7); its sections 4–5 (summary of the whole recitation, end of the Mahāvibhaṅga) are pli.vin.bu.conclusion.",
                    "Parivāra is out of scope (later analytical compendium); the separate Bhikkhu Pātimokkha text (pli-tv-bu-pm) is not included because its rule wording is contained verbatim in the final rulings here.",
                ]}
    if wid == "pli-vin-bi":
        return {"id": wid, "title_zh": "比丘尼分別", "title_orig": "Bhikkhunīvibhaṅga",
                "title_en": "The Nuns' Analysis (analysis of the nuns' Monastic Code)", **base,
                "authority_zh": "上座部視為佛語（三藏・律藏・經分別）。本書只分別比丘尼特有的學處；與比丘共通的學處依比丘分別。上座部比丘尼傳承曾中斷，二十世紀末以來的復興在上座部內部仍有爭議，本書是相關討論的原典依據。",
                "date_zh": "口傳形成約前 5–前 3 世紀，晚於比丘分別的主體；依上座部傳統於前 1 世紀在斯里蘭卡寫定。",
                "unitization_zh": "與比丘分別相同：以學處為單位，按制戒因緣、戒條、語釋與犯相、不犯切分，過長者再分 -p01…；短學處整條一段。原典合併分別的學處（悔過 2–8、波逸提 91–93、滅諍 1–7）依原典合為一個單位。各篇誦出序、誦畢問清淨與全書總結各自成段。",
                "coverage": {"complete": True,
                             "scope_zh": "比丘尼分別中實際分別的全部學處：波羅夷 5–8、僧殘 1–6 與 10–13、捨墮 1–12、波逸提 1–96、悔過 1–8、眾學 1 與 75（原典其餘眾學省略，註明「略」）、滅諍 1–7（列名），以及各篇誦出序與結語、全書總結。與比丘共通而原典未重述的學處（波羅夷 1–4 等）原典本即無文，不屬缺漏。",
                             "excluded_zh": None},
                "notes": notes + [
                    "pli-tv-bi-vb-pj1-4 in the source is a header-only placeholder (“Rules in common with the monks”) with no text; nothing to include.",
                    "Rules analysed together in the source stay together: pli.vin.bi.pd02-08 (seven rules, one origin story and analysis), pli.vin.bi.pc91-93, pli.vin.bi.as01-07.",
                    "Parivāra is out of scope; the separate Bhikkhunī Pātimokkha text (pli-tv-bi-pm) is not included because its rule wording is contained in the final rulings here and in the Bhikkhuvibhaṅga.",
                ]}
    return {"id": wid, "title_zh": "犍度（大品・小品）", "title_orig": "Khandhaka (Mahāvagga, Cūḷavagga)",
            "title_en": "The Chapters (Great Division and Small Division)", **base,
            "authority_zh": "上座部視為佛語（三藏・律藏）。二十二犍度規定受戒、布薩、安居、自恣、衣食藥、羯磨、諍事處理、僧團威儀與比丘尼僧團等制度，並收錄佛陀成道與初轉法輪、兩次結集等敘事。",
            "date_zh": "口傳形成約前 5–前 3 世紀（第二結集的記述必晚於該事件，約佛滅後百年）；依上座部傳統於前 1 世紀在斯里蘭卡寫定。",
            "unitization_zh": "依 SuttaCentral（PTS 版）節號，一節一段（pli.vin.kdNN.SS）；超過約 5,000 字元的節在標題或段落處再分 .p01、.p02…。各犍度末的攝頌（uddāna）與結尾語另成一段（pli.vin.kdNN.uddana）。",
            "coverage": {"complete": True,
                         "scope_zh": "大品第 1–10 犍度與小品第 11–22 犍度全文（含攝頌）。",
                         "excluded_zh": None},
            "notes": notes + [
                "Sections follow the first number of the SuttaCentral segment ids (the section numbering of the PTS edition); the Pali kathā headings, which can span several sections, are given in `context` and labels.",
                "Khandhaka 14 (Samathakkhandhaka) has no closing summary verse in this edition.",
                "Parivāra is out of scope (later analytical compendium).",
            ]}


# ----------------------------------------------------------------------------- main
def committed(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    r = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"HEAD:{rel}"], capture_output=True)
    return r.returncode == 0


def main() -> int:
    dry = "--dry" in sys.argv
    if "--fresh" in sys.argv:
        # development aid: write_work() keeps existing records with the same id unchanged, so a
        # rebuild after a label change needs the old (uncommitted) file removed first.
        for wid in ("pli-vin-bu", "pli-vin-bi", "pli-vin-kd"):
            path = ROOT / "data" / "corpus" / "segments" / f"{wid}.json"
            if path.exists():
                if committed(path):
                    print(f"keeping {path.name}: it is committed (segments are immutable)")
                else:
                    path.unlink()
    commit = git_head()
    out = {}
    out["pli-vin-bu"] = build_vibhanga("bu")
    out["pli-vin-bi"] = build_vibhanga("bi")
    out["pli-vin-kd"] = build_khandhaka()
    verify_complete("pli-vin-bu", out["pli-vin-bu"], "pli-tv-bu-vb")
    verify_complete("pli-vin-bi", out["pli-vin-bi"], "pli-tv-bi-vb")
    verify_complete("pli-vin-kd", out["pli-vin-kd"], "pli-tv-kd")
    ids = Counter(s["id"] for segs in out.values() for s in segs)
    assert all(c == 1 for c in ids.values()), [i for i, c in ids.items() if c > 1][:5]
    if not dry:
        sources(commit)
        for wid, segs in out.items():
            write_work(work_meta(wid, segs, commit), segs)
    for wid, segs in out.items():
        sizes = sorted(max(len(" ".join(ln[k] for ln in s["lines"] if ln.get(k))) for k in ("o", "en")) for s in segs)
        print(f"{wid}: {len(segs)} segments, {STATS[wid + '_lines']} lines, max {sizes[-1]} chars, median {sizes[len(sizes) // 2]}")
    for k in sorted(STATS):
        print(f"  {k}: {STATS[k]}")
    for p in PROBLEMS:
        print("  NOTE", p)
    missing = sorted({(n, k) for n, k, _, _ in GIST_KEYS if LZ.kd_gist(n, k) is None})
    if missing:
        print(f"  label_zh: {len(missing)} Khandhaka headings without a Chinese gist")
    if "--gist-keys" in sys.argv:
        seen = set()
        for n, k, en, kind in GIST_KEYS:
            if (n, k) not in seen:
                seen.add((n, k)); print(f"GIST\t{n}\t{k}\t{en}\t{kind}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
