#!/usr/bin/env python3
"""Phase 3 acquisition, group chinese-mahayana: build the corpus files from the cached CBETA XML.

    bash curation/phase3/acquire/chinese-mahayana/fetch.sh
    python3 -I curation/phase3/acquire/chinese-mahayana/build.py [--fresh]

`--fresh` first deletes this group's segment files, but only if git does not track them
(write_work carries existing records over unchanged, so a rebuild after a change to the
unitization or labels needs --fresh; committed files are never deleted).

Reads only .cache/sources/chinese-mahayana/ (the sparse xml-p5 clone and the cached CBETA copyright
page) and writes
    data/corpus/sources/{cbeta-t1484,cbeta-t1429,cbeta-t1431,cbeta-t1488,cbeta-t1811-names}.json
    data/corpus/works/{fanwang,sifen-bhiksu,sifen-bhiksuni,youposai}.json
    data/corpus/segments/{fanwang,sifen-bhiksu,sifen-bhiksuni,youposai}.json
    curation/phase3/acquire/chinese-mahayana/build_summary.json

Works (East-Asian Mahāyāna, CBETA's Taishō text, Classical Chinese only):
    fanwang          T1484 梵網經 卷下 (with the 菩薩戒序 printed at the head of 卷下)
    sifen-bhiksu     T1429 四分律比丘戒本 (Dharmaguptaka bhikṣu prātimokṣa, 250 rules)
    sifen-bhiksuni   T1431 四分比丘尼戒本 (Dharmaguptaka bhikṣuṇī prātimokṣa, 348 rules)
    youposai         T1488 優婆塞戒經 (whole sūtra, 28 chapters)
T1811 智顗《菩薩戒義疏》 is read only for the traditional names of the 58 Fanwang precepts (label_zh).

Every check below aborts the build if it fails: segments must tile the in-scope paragraphs exactly
(every character once, in order), precept/rule counts must equal the counts stated in the texts,
and the Taishō's small-type decade counters (（一十）…（一百）) must sit on the rule they count.
Deterministic: same cache → identical output (no clock, no randomness).
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import write_source, write_work  # noqa: E402
from cbetaxml import Block, CbetaError, Reader, taisho_range  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "chinese-mahayana"
XMLP5 = CACHE / "cbeta-xml-p5"
COPYRIGHT_HTML = CACHE / "web" / "cbeta-copyright.html"
RETRIEVED = "2026-11-19"
ACQUIRED_BY = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/chinese-mahayana/build.py"
TRADITION, SYSTEM = "buddhism", "east-asian-mahayana"
MAX_PROSE = 1500          # Classical Chinese size target per segment (characters of original text)

FILES = {  # key: (volume, number, source id)
    "T1484": ("24", "1484", "cbeta-t1484"),
    "T1429": ("22", "1429", "cbeta-t1429"),
    "T1431": ("22", "1431", "cbeta-t1431"),
    "T1488": ("24", "1488", "cbeta-t1488"),
    "T1811": ("40", "1811", "cbeta-t1811-names"),
}


class BuildError(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise BuildError(msg)


# =========================================================================== numerals, labels
_CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def cn_int(s: str) -> int:
    """Chinese numeral (一 … 九十九, 一百 … 一百九十九) → int."""
    need(s and all(c in "一二三四五六七八九十百" for c in s), f"not a numeral: {s!r}")
    total = 0
    if "百" in s:
        a, s = s.split("百", 1)
        total += (_CN[a] if a else 1) * 100
    if "十" in s:
        a, s = s.split("十", 1)
        total += (_CN[a] if a else 1) * 10
    if s:
        total += _CN[s]
    return total


PUNCT = "，、；：。！？"
QUOTES = "「」『』"


def incipit(text: str, limit: int = 16) -> str:
    """First words of a text for a label: quotation marks removed, cut at a punctuation mark."""
    t = "".join(ch for ch in text.replace("\n", "") if ch not in QUOTES)
    t = re.sub(r"（[^）]*）", "", t)              # drop small-type notes from labels
    t = t.strip(PUNCT)
    if len(t) <= limit:
        return t
    cut = max(t.rfind(p, 0, limit + 1) for p in PUNCT)
    if cut >= 5:
        return t[:cut] + "…"
    return t[:limit] + "…"


# =========================================================================== spans, documents
@dataclass
class Span:
    block: Block
    a: int
    b: int

    @property
    def text(self) -> str:
        return self.block.text[self.a:self.b]


def full(b: Block) -> Span:
    return Span(b, 0, len(b.text))


def div(b: Block) -> str:
    """Type of the innermost CBETA <cb:div> around a block ('' if none)."""
    return b.div_path[-1] if b.div_path else ""


class Doc:
    def __init__(self, key: str):
        vol, no, sid = FILES[key]
        self.key, self.vol, self.no, self.source_id = key, vol, no, sid
        self.rel = f"T/T{vol}/T{vol}n{no}.xml"
        self.path = XMLP5 / self.rel
        self.reader = Reader(self.path)
        self.blocks = self.reader.read()
        self.header = self.reader.header()
        self.sha256 = hashlib.sha256(self.path.read_bytes()).hexdigest()
        kinds = {b.kind for b in self.blocks}
        need(kinds <= {"p", "verse", "head", "jhead", "byline", "mulu"}, f"{key}: unexpected block kinds {kinds}")

    def scope(self, pred=lambda b: True) -> list[Block]:
        return [b for b in self.blocks if b.kind in ("p", "verse") and pred(b)]

    def locators(self, spans: list[Span]) -> dict:
        lb1 = spans[0].block.lb_at(spans[0].a)
        lb2 = spans[-1].block.lb_at(spans[-1].b - 1)
        return {"taisho": f"T{self.vol}, no. {self.no}, p. {taisho_range(lb1, lb2)}",
                "cbeta": f"T{self.vol}n{self.no}_p{lb1}"}


def make_segment(doc: Doc, work: str, sid: str, label: str, label_zh: str, spans: list[Span],
                 group: str, context: list[str], conventional: str,
                 extra_loc: dict | None = None) -> tuple[dict, list[Span]]:
    """A text segment plus the spans it was cut from (the spans feed check_tiling)."""
    need(spans and all(s.b > s.a for s in spans), f"{sid}: empty span")
    text = "\n".join(s.text for s in spans)
    need(text == text.strip() and "\n\n" not in text, f"{sid}: stray whitespace")
    loc = {"conventional": conventional}
    loc.update(doc.locators(spans))
    if extra_loc:
        loc.update(extra_loc)
    seg = {"id": sid, "work": work, "label": label, "label_zh": label_zh,
           "tradition": TRADITION, "system": SYSTEM, "locators": loc, "group": group, "context": context,
           "texts": [{"role": "original", "lang": "lzh", "source_id": doc.source_id, "text": text}]}
    hits: dict[tuple, int] = {}
    for s in spans:
        for off, ref, comp, ch in s.block.attrs.get("normal_gaiji", []):
            if s.a <= off < s.b:
                key = (ch, s.block.lb_at(off), ref, comp)
                hits[key] = hits.get(key, 0) + 1
    notes = [f"「{ch}」 (Taishō line {lb}{f', {n} times' if n > 1 else ''}) renders CBETA gaiji {ref} {comp}, which "
             f"has no Unicode code point, by CBETA's own normal_unicode mapping U+{ord(ch):04X}."
             for (ch, lb, ref, comp), n in hits.items()]
    if notes:
        seg["notes"] = notes
    return seg, spans


def check_tiling(work: str, scope: list[Block], seg_spans: list[list[Span]]):
    """The spans of all segments, in order, must cover every in-scope block exactly once, in order."""
    i, off = 0, 0
    for spans in seg_spans:
        for s in spans:
            need(i < len(scope), f"{work}: spans run past the in-scope text")
            need(s.block is scope[i] and s.a == off,
                 f"{work}: gap/overlap at block {i} (lb {scope[i].lb_start}) offset {off}: got lb {s.block.lb_start} "
                 f"offset {s.a}")
            off = s.b
            need(off <= len(scope[i].text), f"{work}: span past block end")
            if off == len(scope[i].text):
                i, off = i + 1, 0
    need(i == len(scope) and off == 0, f"{work}: in-scope text not fully covered (stopped at block {i}/{len(scope)})")


def partition(lengths: list[int], maxlen: int) -> list[tuple[int, int]]:
    """Consecutive groups of paragraphs: the fewest groups whose sizes are ≤ maxlen (a single longer
    paragraph is its own group), and among those the most even sizes (integer least squares)."""
    n = len(lengths)
    pre = [0]
    for ln in lengths:
        pre.append(pre[-1] + ln)
    total = pre[n]
    for k in range(1, n + 1):
        inf = None
        f = [[inf] * (n + 1) for _ in range(k + 1)]
        back = [[None] * (n + 1) for _ in range(k + 1)]
        f[0][0] = 0
        for g in range(1, k + 1):
            for j in range(1, n + 1):
                for i in range(g - 1, j):
                    if f[g - 1][i] is None:
                        continue
                    size = pre[j] - pre[i]
                    if j - i > 1 and size > maxlen:
                        continue
                    c = f[g - 1][i] + (k * size - total) ** 2
                    if f[g][j] is None or c < f[g][j]:
                        f[g][j], back[g][j] = c, i
        if f[k][n] is not None:
            out, j = [], n
            for g in range(k, 0, -1):
                i = back[g][j]
                out.append((i, j))
                j = i
            return out[::-1]
    raise BuildError("partition failed")


# =========================================================================== T1811 precept names
def fanwang_names(doc: Doc) -> dict:
    """The 10 + 48 precept names as 智顗說・灌頂記《菩薩戒義疏》 introduces them ('第一、殺戒，…')."""
    pat = re.compile(r"^第([一二三四五六七八九十]+)[、，]?([^，。、：；！？「」『』（）]{1,10}?戒)")
    found = []
    for b in doc.scope(lambda b: b.kind == "p"):
        m = pat.match(b.text)
        if m:
            found.append((cn_int(m.group(1)), m.group(2), b.lb_start))
    nums = [n for n, _, _ in found]
    need(nums == list(range(1, 11)) + list(range(1, 49)), f"T1811: unexpected precept sequence {nums}")
    return {"major": [(nm, lb) for _, nm, lb in found[:10]], "minor": [(nm, lb) for _, nm, lb in found[10:]]}


# =========================================================================== 梵網經 卷下
FW_TITLE = "梵網經"
FW_JUAN = "盧舍那佛說菩薩心地戒品第十 卷下"


def build_fanwang(doc: Doc, names: dict):
    W = "fanwang"
    j2 = [b for b in doc.blocks if b.juan == 2]
    scope = [b for b in j2 if b.kind in ("p", "verse")]
    jh = [b.text for b in j2 if b.kind == "jhead"]
    need(jh[0] == "梵網經盧舍那佛說菩薩心地戒品第十卷下", f"fanwang: juan-2 title {jh[0]!r}")
    heads = [b.text for b in j2 if b.kind == "head"]
    need(heads == ["梵網經菩薩戒序"], f"fanwang: juan-2 heads {heads}")
    xu = [b for b in scope if div(b) == "xu"]
    body = [b for b in scope if div(b) == "other"]
    need(len(xu) == 1 and [*xu, *body] == scope, "fanwang: unexpected juan-2 structure")

    ctx = [FW_TITLE, FW_JUAN]
    segs = []

    def add(sid, label, label_zh, spans, group, context, conv, extra=None):
        segs.append(make_segment(doc, W, sid, label, label_zh, spans, group, context, conv, extra))

    add("fanwang.jiexu", "梵網經・菩薩戒序", f"《梵網經》〈菩薩戒序〉（卷下卷首）「{incipit(xu[0].text)}」",
        [full(xu[0])], "fanwang.jiexu", [FW_TITLE, "菩薩戒序"], "菩薩戒序")

    mj = [i for i, b in enumerate(body) if b.kind == "p" and b.text.endswith("是菩薩波羅夷罪。")]
    need(len(mj) == 10 and mj == list(range(mj[0], mj[0] + 10)), f"fanwang: major precepts at {mj}")
    need(sum("是菩薩波羅夷罪" in b.text for b in body) == 10, "fanwang: 波羅夷罪 outside the ten")
    intro = body[:mj[0]]
    vi = [i for i, b in enumerate(intro) if b.kind == "verse"]
    need(len(vi) == 1, "fanwang: expected one verse before the major precepts")
    v = vi[0]
    p01, verse, p02, mintro = intro[:v], intro[v], intro[v + 1:-1], intro[-1]
    need(p01 and p02 and "有十重波羅提木叉" in mintro.text, "fanwang: intro structure")
    add("fanwang.intro.p01", "梵網經・卷下・經首 1", f"《梵網經》卷下・經首第 1 段「{incipit(p01[0].text)}」",
        [full(b) for b in p01], "fanwang.intro", ctx, "卷下 經首 1")
    add("fanwang.intro.verse", "梵網經・卷下・經首偈", f"《梵網經》卷下・盧舍那佛偈「{incipit(verse.text, 12)}」",
        [full(verse)], "fanwang.intro", ctx, "卷下 經首偈")
    add("fanwang.intro.p02", "梵網經・卷下・經首 2", f"《梵網經》卷下・經首第 2 段「{incipit(p02[0].text)}」",
        [full(b) for b in p02], "fanwang.intro", ctx, "卷下 經首 2")
    cmaj = ctx + ["十重波羅提木叉"]
    add("fanwang.major.intro", "梵網經・十重戒前文", f"《梵網經》卷下・十重戒前文「{incipit(mintro.text, 18)}」",
        [full(mintro)], "fanwang.major", cmaj, "十重 前文")
    for n, i in enumerate(mj, 1):
        nm, _ = names["major"][n - 1]
        add(f"fanwang.major{n:02d}", f"梵網經・十重 {n}（{nm}）", f"《梵網經》卷下・十重戒第 {n}（{nm}）",
            [full(body[i])], "fanwang.major", cmaj, f"十重 {n}", {"number": n})
    mconcl = body[mj[-1] + 1]
    need(mconcl.text.startswith("「善學諸仁者") and "十波羅提木叉" in mconcl.text, "fanwang: major conclusion")
    add("fanwang.major.concl", "梵網經・十重戒結文", f"《梵網經》卷下・十重戒結文「{incipit(mconcl.text)}」",
        [full(mconcl)], "fanwang.major", cmaj, "十重 結")
    nintro = body[mj[-1] + 2]
    need("四十八輕今當說" in nintro.text, "fanwang: minor intro")
    cmin = ctx + ["四十八輕戒"]
    add("fanwang.minor.intro", "梵網經・四十八輕戒前文", f"《梵網經》卷下・四十八輕戒前文「{incipit(nintro.text, 20)}」",
        [full(nintro)], "fanwang.minor", cmin, "四十八輕 前文")

    k = mj[-1] + 3
    minors: list[tuple[list[Span], Span | None]] = []
    cur: list[Span] = []
    concl_re = re.compile(r"如是([十九])戒，應當學，?敬心奉持[，。].*", re.S)
    while len(minors) < 48:
        need(k < len(body), "fanwang: ran out of text before 48 minor precepts")
        b = body[k]
        k += 1
        need(b.kind == "p", f"fanwang: verse inside the minor precepts at {b.lb_start}")
        c = b.text.count("犯輕垢罪")
        if c == 0:
            cur.append(full(b))
            continue
        need(c == 1, f"fanwang: two 犯輕垢罪 in one paragraph at {b.lb_start}")
        end = b.text.index("犯輕垢罪。") + len("犯輕垢罪。")
        if end < len(b.text):
            need(concl_re.fullmatch(b.text[end:]), f"fanwang: unexpected text after 犯輕垢罪 at {b.lb_start}")
            cur.append(Span(b, 0, end))
            minors.append((cur, Span(b, end, len(b.text))))
        else:
            cur.append(full(b))
            minors.append((cur, None))
        cur = []
    at = [i + 1 for i, (_, c) in enumerate(minors) if c is not None]
    need(at == [10, 20, 30, 39, 48], f"fanwang: group conclusions after {at}")
    sizes = [int(concl_re.fullmatch(c.text).group(1) == "十") for _, c in minors if c is not None]
    need(sizes == [1, 1, 1, 0, 0], "fanwang: 如是十戒/九戒 sequence")
    start = 1
    for n, (spans, concl) in enumerate(minors, 1):
        nm, _ = names["minor"][n - 1]
        add(f"fanwang.minor{n:02d}", f"梵網經・四十八輕 {n}（{nm}）", f"《梵網經》卷下・四十八輕戒第 {n}（{nm}）",
            spans, "fanwang.minor", cmin, f"四十八輕 {n}", {"number": n})
        if concl is not None:
            add(f"fanwang.minor{start:02d}-{n:02d}.concl", f"梵網經・四十八輕 {start}–{n} 結文",
                f"《梵網經》卷下・四十八輕戒第 {start}–{n} 戒結文「{incipit(concl.text)}」",
                [concl], "fanwang.minor", cmin, f"四十八輕 {start}–{n} 結")
            start = n + 1
    tail = body[k:]
    need(len(tail) == 3 and [b.kind for b in tail] == ["p", "p", "verse"], "fanwang: closing structure")
    need(tail[0].text.startswith("「諸佛子！是四十八輕戒"), "fanwang: closing paragraph 1")
    add("fanwang.concl.p01", "梵網經・卷下・結文 1", f"《梵網經》卷下・結文第 1 段「{incipit(tail[0].text)}」",
        [full(tail[0])], "fanwang.concl", ctx, "卷下 結文 1")
    add("fanwang.concl.p02", "梵網經・卷下・結文 2", f"《梵網經》卷下・結文第 2 段「{incipit(tail[1].text)}」",
        [full(tail[1])], "fanwang.concl", ctx, "卷下 結文 2")
    add("fanwang.concl.verse", "梵網經・卷下・卷末偈", f"《梵網經》卷下・卷末偈「{incipit(tail[2].text, 12)}」",
        [full(tail[2])], "fanwang.concl", ctx, "卷下 卷末偈")
    check_tiling(W, scope, [sp for _, sp in segs])
    stats = {"major": 10, "minor": len(minors), "scope_chars": sum(len(b.text.replace("\n", "")) for b in scope),
             "out_of_scope_juan1_chars": sum(len(b.text.replace("\n", "")) for b in doc.scope(lambda b: b.juan == 1))}
    return [s for s, _ in segs], stats


# =========================================================================== 四分戒本
SIFEN_CLASSES = {
    # key: (name in the texts, common short name, rule-ending pattern, incipit cut pattern, id width)
    "pj": ("波羅夷", "波羅夷", r"波羅夷，不共住", r"(?:是|此)比丘尼?波羅夷", 2),
    "ss": ("僧伽婆尸沙", "僧殘", r"僧伽婆尸沙", r"(?:(?:是|此)比丘尼?)?(?:犯[初三]法應捨，)?僧伽婆尸沙", 2),
    "ay": ("不定", "不定", r"是名不定法", r"有住信優婆夷", 2),
    "np": ("尼薩耆波逸提", "捨墮", r"尼薩耆波逸提", r"尼薩耆波逸提", 2),
    "pc": ("波逸提", "單墮", r"波逸提", r"波逸提", 3),
    "pd": ("波羅提提舍尼", "悔過", r"是名悔過法", r"(?:是比丘應向|犯應懺悔)", 2),
    "sk": ("眾學", "眾學", r"應當學", r"應當學", 3),
    "as": ("滅諍", "滅諍", r"當與", r"，當與", 2),
}
INTRO_RE = re.compile(r"^「諸大(?:德|姊)！(?:是|此)(.*?)(波羅夷|僧伽婆尸沙|不定|尼薩耆波逸提|波逸提|波羅提提舍尼|眾學戒|滅諍)法，"
                      r"半月半月說，戒經中來。")
CLS_BY_NAME = {"波羅夷": "pj", "僧伽婆尸沙": "ss", "不定": "ay", "尼薩耆波逸提": "np", "波逸提": "pc",
               "波羅提提舍尼": "pd", "眾學戒": "sk", "滅諍": "as"}
CONCL_RE = re.compile(r"^「諸大(?:德|姊)！我已說")
DECADE_RE = re.compile(r"（([一二三四五六七八九十百]+)）")


def rule_incipit(cls: str, text: str) -> str:
    t = re.sub(r"^「?若比丘尼?[！，]?", "", text)
    m = re.search(SIFEN_CLASSES[cls][3], t)
    if m and m.start() > 0:
        t = t[:m.start()]
    t = re.sub(r"。[^。]{1,3}$", "", t.rstrip(PUNCT))     # e.g. 「…兩張半㲲。過者」 → 「…兩張半㲲」
    return incipit(t, 16)


def build_sifen(doc: Doc, nun: bool):
    W = "sifen-bhiksuni" if nun else "sifen-bhiksu"
    title = "四分比丘尼戒本" if nun else "四分律比丘戒本"
    expected = ({"pj": 8, "ss": 17, "np": 30, "pc": 178, "pd": 8, "sk": 100, "as": 7} if nun else
                {"pj": 4, "ss": 13, "ay": 2, "np": 30, "pc": 90, "pd": 4, "sk": 100, "as": 7})
    scope = doc.scope()
    jh = [b.text for b in doc.blocks if b.kind == "jhead"]
    need(len(jh) == 2 and jh[0] == title, f"{W}: juan titles {jh}")
    pre = [b for b in scope if div(b) == "xu"]
    body = [b for b in scope if div(b) == "jing"]
    need(len(pre) == 1 and [*pre, *body] == scope, f"{W}: unexpected structure")
    by = [b.text for b in doc.blocks if b.kind == "byline"]
    need(by == ["西太原寺沙門懷素集", "後秦三藏佛陀耶舍譯"], f"{W}: bylines {by}")
    segs = []

    def add(sid, label, label_zh, spans, group, context, conv, extra=None):
        segs.append(make_segment(doc, W, sid, label, label_zh, spans, group, context, conv, extra))

    add(f"{W}.preface", f"{title}・懷素序", f"《{title}》懷素序「{incipit(pre[0].text)}」", [full(pre[0])],
        f"{W}.preface", [title, "序（西太原寺沙門懷素集）"], "懷素序")
    need(body[0].kind == "verse", f"{W}: opening verse")
    j = next(k for k in range(1, len(body)) if "是事如是持" in body[k].text)
    need(all(b.kind == "p" for b in body[1:j + 1]) and "我已說戒經序" in "".join(b.text for b in body[1:j + 1]),
         f"{W}: 戒經序")
    cn = [title, "戒經序"]
    add(f"{W}.nidana.verse", f"{title}・戒經序偈", f"《{title}》戒經序・偈「{incipit(body[0].text, 12)}」",
        [full(body[0])], f"{W}.nidana", cn, "戒經序 偈")
    add(f"{W}.nidana.recital", f"{title}・戒經序", f"《{title}》戒經序・說戒問答與序文", [full(b) for b in body[1:j + 1]],
        f"{W}.nidana", cn, "戒經序")
    i = j + 1
    stats = {}
    while i < len(body):
        m = INTRO_RE.match(body[i].text)
        if not m:
            break
        cls = CLS_BY_NAME[m.group(2)]
        name, short, endpat, _, width = SIFEN_CLASSES[cls]
        stated = m.group(1)
        section = f"{stated}{m.group(2)}法"
        need(cls not in stats, f"{W}: section {cls} twice")
        intro = [body[i]]
        i += 1
        rules: list[list[Block]] = []
        cur: list[Block] = []
        while not CONCL_RE.match(body[i].text):
            b = body[i]
            i += 1
            need(b.kind == "p", f"{W}: verse inside section {cls}")
            if cls == "as" and not rules and not cur and "應與" not in b.text:
                intro.append(b)            # 「若比丘尼有諍事起，即應除滅。」 before the seven rules
                continue
            cur.append(b)
            if re.search(endpat, b.text):
                rules.append(cur)
                cur = []
        need(not cur, f"{W}: unterminated rule in {cls} at {cur[0].lb_start if cur else ''}")
        concl = []
        while True:
            b = body[i]
            i += 1
            concl.append(b)
            if "是事如是持" in b.text:
                break
        exp = cn_int(stated) if stated else 100
        need(exp == expected[cls] and len(rules) == exp, f"{W}: {cls}: stated {stated!r}, found {len(rules)} rules")
        for n, r in enumerate(rules, 1):
            for dm in DECADE_RE.finditer("".join(b.text for b in r)):
                need(cn_int(dm.group(1)) == n, f"{W}: {cls}{n}: decade counter （{dm.group(1)}） on the wrong rule")
        stats[cls] = len(rules)
        ctx = [title, section]
        grp = f"{W}.{cls}"
        cls_zh = name if name == short else f"{name}（{short}）"
        add(f"{W}.{cls}.intro", f"{title}・{section}・前文", f"《{title}》{section}・誦出前文",
            [full(b) for b in intro], grp, ctx, f"{name} 前文")
        for n, r in enumerate(rules, 1):
            add(f"{W}.{cls}{n:0{width}d}", f"{title}・{name} {n}",
                f"《{title}》{cls_zh}第 {n} 條「{rule_incipit(cls, r[0].text)}」",
                [full(b) for b in r], grp, ctx, f"{name} {n}", {"number": n})
        add(f"{W}.{cls}.concl", f"{title}・{section}・結問", f"《{title}》{section}・結說問清淨",
            [full(b) for b in concl], grp, ctx, f"{name} 結")
    need(stats == expected, f"{W}: sections {stats}")
    rest = body[i:]
    fv = next(k for k, b in enumerate(rest) if b.kind == "verse")
    summary, rest = rest[:fv], rest[fv:]
    need(summary and "此是佛所說" in summary[0].text, f"{W}: summary paragraph")
    sk = next(k for k, b in enumerate(rest) if b.kind == "p" and "釋迦牟尼如來" in b.text)
    qifo, closing = rest[:sk + 1], rest[sk + 1:]
    need([b.kind for b in qifo] == ["verse", "p"] * 7, f"{W}: seven-Buddha section")
    need(len(closing) == 1 and closing[0].kind == "verse", f"{W}: closing verse")
    ce = [title, "說戒竟"]
    add(f"{W}.summary", f"{title}・總結", f"《{title}》總結「{incipit(summary[0].text, 14)}」",
        [full(b) for b in summary], f"{W}.ending", ce, "總結")
    add(f"{W}.qifo", f"{title}・七佛略說戒經", f"《{title}》七佛略說戒經（毘婆尸佛至釋迦牟尼佛）",
        [full(b) for b in qifo], f"{W}.ending", ce, "七佛戒經")
    add(f"{W}.closing-verse", f"{title}・卷末偈", f"《{title}》卷末偈「{incipit(closing[0].text, 12)}」",
        [full(closing[0])], f"{W}.ending", ce, "卷末偈")
    check_tiling(W, scope, [sp for _, sp in segs])
    stats["total_rules"] = sum(stats.values())
    stats["scope_chars"] = sum(len(b.text.replace("\n", "")) for b in scope)
    return [s for s, _ in segs], stats


# =========================================================================== 優婆塞戒經
YP = "優婆塞戒經"
ORD = {"初": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6}


def build_youposai(doc: Doc):
    W = "youposai"
    scope = doc.scope()
    chapters = []
    juan_title = {}
    cur = None
    for b in doc.blocks:
        if b.kind == "mulu" and b.attrs.get("type") == "品":
            cur = {"n": int(b.attrs["n"]), "mulu": b.text, "head": None, "paras": []}
            chapters.append(cur)
        elif b.kind == "head":
            need(cur is not None and cur["head"] is None, f"youposai: stray head {b.text}")
            cur["head"] = b.text
        elif b.kind in ("p", "verse"):
            need(cur is not None, "youposai: text before the first chapter")
            cur["paras"].append(b)
        elif b.kind == "jhead" and b.attrs.get("fun") == "open" and not b.attrs.get("type"):
            m = re.fullmatch(r"優婆塞戒經(卷第[一二三四五六七])", b.text)
            need(m, f"youposai: juan title {b.text}")
            juan_title[int(b.attrs["juan_n"])] = m.group(1)
    need([c["n"] for c in chapters] == list(range(1, 29)), "youposai: chapters 1–28")
    need(sorted(juan_title) == list(range(1, 8)), "youposai: juan 1–7")
    need([b for c in chapters for b in c["paras"]] == scope, "youposai: chapters do not cover the text")
    segs = []
    stats = {"chapters": 28}

    def add(sid, label, label_zh, spans, group, context, conv, extra=None):
        segs.append(make_segment(doc, W, sid, label, label_zh, spans, group, context, conv, extra))

    for ch in chapters:
        c = ch["n"]
        name = re.sub(r"之一$", "", re.sub(r"^優婆塞戒經", "", ch["head"]))
        need(re.fullmatch(r"[^第]+品第[一二三四五六七八九十]+", name), f"youposai: chapter name {name}")
        need(cn_int(name.split("品第")[1]) == c and re.sub(r"[^一-鿿]", "", ch["mulu"]) in name.replace("、", ""),
             f"youposai: chapter {c} name {name} / mulu {ch['mulu']}")
        base = f"youposai.{c:02d}"
        paras = ch["paras"]
        # prose runs; precept units of chapter 14 are cut out first
        units: list = []          # ("prose", [blocks]) | ("seg", spec)
        if c == 14:
            k6 = [i for i, b in enumerate(paras) if "優婆塞者有六重法" in b.text]
            need(len(k6) == 1, "youposai 14: 六重法 paragraph")
            k6 = k6[0]
            fail = [i for i, b in enumerate(paras) if "得失意罪" in b.text]
            need(len(fail) == 28 and fail == list(range(k6 + 2, k6 + 30)), f"youposai 14: 失意罪 paragraphs {fail}")
            six = paras[k6]
            ends = [(m.group(1), m.end()) for m in re.finditer(r"是名([初二三四五六])重。", six.text)]
            need([ORD[o] for o, _ in ends] == [1, 2, 3, 4, 5, 6] and ends[-1][1] == len(six.text),
                 "youposai 14: six 重 markers")
            mc = paras[k6 + 1]
            need("若受如是優婆塞戒" in mc.text, "youposai 14: conclusion of the six")
            units.append(("prose", paras[:k6]))
            starts = [0] + [e for _, e in ends[:-1]]
            for n, ((o, e), s0) in enumerate(zip(ends, starts), 1):
                units.append(("major", n, o, Span(six, s0, e)))
            units.append(("major-concl", mc))
            for n, i in enumerate(fail, 1):
                units.append(("minor", n, paras[i]))
            units.append(("prose", paras[k6 + 30:]))
            stats["youposai14_major"] = 6
            stats["youposai14_minor"] = 28
        else:
            units.append(("prose", paras))
        # split prose runs at juan boundaries, then partition by size
        prose_parts: list[list[Block]] = []
        plan = []
        for u in units:
            if u[0] != "prose":
                plan.append(u)
                continue
            runs: list[list[Block]] = []
            for b in u[1]:
                if runs and runs[-1][-1].juan == b.juan:
                    runs[-1].append(b)
                else:
                    runs.append([b])
            for run in runs:
                for i0, i1 in partition([len(b.text) for b in run], MAX_PROSE):
                    prose_parts.append(run[i0:i1])
                    plan.append(("part", len(prose_parts)))
        nparts = len(prose_parts)
        whole = nparts == 1 and len(plan) == 1
        for u in plan:
            if u[0] == "part":
                n = u[1]
                blocks = prose_parts[n - 1]
                juan = juan_title[blocks[0].juan]
                ctx = [YP, juan, name]
                if whole:
                    add(base, f"{YP}・{name}", f"《{YP}》{juan}〈{name}〉", [full(b) for b in blocks], base, ctx, name)
                else:
                    add(f"{base}.p{n:02d}", f"{YP}・{name} {n}/{nparts}",
                        f"《{YP}》{juan}〈{name}〉第 {n} 段（共 {nparts} 段）「{incipit(blocks[0].text)}」",
                        [full(b) for b in blocks], base, ctx, f"{name} {n}/{nparts}")
            elif u[0] == "major":
                _, n, o, span = u
                juan = juan_title[span.block.juan]
                m = re.search(r"(雖為[^。]+)。", span.text)
                need(m, f"youposai: 六重 {n} clause")
                add(f"{base}.major{n:02d}", f"{YP}・{name}・六重法 {n}",
                    f"《{YP}》{juan}〈{name}〉六重法・{o}重「{incipit(m.group(1), 28)}」",
                    [span], base, [YP, juan, name, "六重法"], f"{name} 六重 {n}", {"number": n})
            elif u[0] == "major-concl":
                b = u[1]
                juan = juan_title[b.juan]
                add(f"{base}.major.concl", f"{YP}・{name}・六重法結文",
                    f"《{YP}》{juan}〈{name}〉六重法結文「{incipit(b.text)}」",
                    [full(b)], base, [YP, juan, name, "六重法"], f"{name} 六重 結")
            elif u[0] == "minor":
                _, n, b = u
                juan = juan_title[b.juan]
                m = re.search(r"受持戒已，(.+?)，是優婆塞得失意罪", b.text, re.S)
                need(m, f"youposai: 失意罪 {n} condition")
                add(f"{base}.minor{n:02d}", f"{YP}・{name}・失意罪 {n}",
                    f"《{YP}》{juan}〈{name}〉失意罪第 {n} 條「{incipit(m.group(1), 18)}」",
                    [full(b)], base, [YP, juan, name, "失意罪"], f"{name} 失意 {n}", {"number": n})
    check_tiling(W, scope, [sp for _, sp in segs])
    stats["scope_chars"] = sum(len(b.text.replace("\n", "")) for b in scope)
    return [s for s, _ in segs], stats


# =========================================================================== sources
def git_info() -> tuple[str, str]:
    sha = subprocess.run(["git", "-C", str(XMLP5), "rev-parse", "HEAD"], capture_output=True, text=True,
                         check=True).stdout.strip()
    date = subprocess.run(["git", "-C", str(XMLP5), "log", "-1", "--format=%cs"], capture_output=True, text=True,
                          check=True).stdout.strip()
    return sha, date


def cbeta_usage_statement() -> str:
    """CBETA's usage statement, verbatim from the cached copyright page."""
    s = COPYRIGHT_HTML.read_text(encoding="utf-8", errors="strict")
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    lines = [html.unescape(x).strip() for x in re.sub(r"<[^>]+>", "\n", s).split("\n")]
    lines = [x for x in lines if x]
    a = lines.index("CBETA 電子佛典資料庫使用說明：")
    b = next(i for i in range(a, len(lines)) if lines[i].startswith("」授權，受相關著作權法保護"))
    keep: list[str] = []
    for x in lines[a:b + 1]:
        if x.startswith("《印順法師") or x.startswith("本資料庫之《呂澂"):   # about other collections
            if not keep or keep[-1] != "[…]":
                keep.append("[…]")
        else:
            keep.append(x)
    out = " ".join(keep)
    need("非營利性用途" in out and "Creative Commons 姓名標示-非商業性-相同方式分享 3.0 台灣" in out,
         "CBETA usage statement not found")
    return out.replace("「 Creative", "「Creative").replace("條款 」", "條款」")


LICENSE = ("CBETA 電子佛典資料庫：Creative Commons 姓名標示-非商業性-相同方式分享 3.0 台灣（CC BY-NC-SA 3.0 TW），"
           "限個人或團體非營利使用；底本《大正新脩大藏經》© 大藏出版株式會社，CBETA 經版權者授權輸入與公開。"
           "XML 檔頭聲明：Available for non-commercial use when distributed with this header intact.")
ATTRIBUTION = "CBETA 電子佛典集成（財團法人佛教電子佛典基金會）；底本《大正新脩大藏經》（大藏出版株式會社 ©）"


def source_record(doc: Doc, commit: str, cdate: str, usage: str, title: str, extra: list[str]) -> dict:
    h = doc.header
    need(h["availability"] == "Available for non-commercial use when distributed with this header intact.",
         f"{doc.key}: availability {h['availability']!r}")
    need(h["source"] == "大正新脩大藏經", f"{doc.key}: sourceDesc {h['source']!r}")
    return {
        "id": doc.source_id,
        "title": title,
        "urls": [f"https://github.com/cbeta-org/xml-p5/blob/{commit}/{doc.rel}",
                 "https://github.com/cbeta-org/xml-p5", "https://www.cbeta.org/copyright.php"],
        "retrieved_at": RETRIEVED,
        "version": f"cbeta-org/xml-p5 master@{commit} (commit date {cdate}); file revision date {h['date']}",
        "sha256": {doc.rel: doc.sha256},
        "edition": (f"CBETA 數位版《大正新脩大藏經》第 {int(doc.vol)} 冊 No. {doc.no}（XML TEI P5，{h['extent']}）；"
                    f"{h['project'].get('zh-Hant', '')}"),
        "translator": h["author"] or None,
        "language": "lzh",
        "license": LICENSE,
        "license_url": "https://www.cbeta.org/copyright.php",
        "redistributable": "non_commercial",
        "attribution": ATTRIBUTION,
        "notes": [
            "Written by the chinese-mahayana acquisition group (World Moral Code phase 3); script " + SCRIPT + ".",
            f"File {doc.rel} of a shallow, blob-less, sparse git clone of github.com/cbeta-org/xml-p5 "
            f"(commit {commit}); sha256 is that of the XML file as checked out.",
            "TEI header of the file (kept here because CBETA asks that its header and version information travel "
            f"with the text): titles {' | '.join(h['titles'])}; author line 「{h['author']}」; extent {h['extent']}; "
            f"publicationStmt date {h['date']}; availability: {h['availability']} "
            f"Contributors (projectDesc): {h['project'].get('zh-Hant', '')} / {h['project'].get('en', '')}.",
            "Licence: CBETA copyright page (https://www.cbeta.org/copyright.php, retrieved 2026-11-19; the xml-p5 "
            "README points to the same page). CBETA usage statement, verbatim: " + usage,
            "Classical Chinese canonical text: public domain as a work; the restrictions are those of the CBETA "
            "digital edition (non-commercial; derived texts under the same CC BY-NC-SA terms; CBETA's statement "
            "and version information to accompany redistribution).",
            "Only <body> was read. The stand-off critical apparatus in <back> (Taishō 校注 with readings of the "
            "宋、元、明、宮、聖 editions, CBETA 校注) was not copied into segments; the body already carries "
            "CBETA's adopted reading.",
        ] + extra,
    }


# =========================================================================== works
CLEANING = [
    "Cleaning (cbetaxml.py): text of the CBETA <body> only. Dropped: <lb>/<pb> line and page markers "
    "(kept as locators), <anchor> apparatus anchors, <milestone>, <cb:docNumber>, <cb:mulu> table-of-contents "
    "entries, headings (<head>, <cb:jhead>) and translator/compiler lines (<byline>), which are used for labels and "
    "`context` only. Kept: every <p> paragraph (including CBETA's run-in paragraphs, cb:place='inline') as one line, "
    "lines joined with '\\n'; every verse group (<lg>) with one <l> per line; <caesura/> adds nothing (the CBETA "
    "punctuation already ends each half-line). Small-type interlinear notes printed in the Taishō line "
    "(<note place='inline'>, e.g. 「（如是三說）」, the respondents' answers in the opening ritual, the decade counters "
    "（一十）…（一百）) are kept in fullwidth parentheses （…）. Layout whitespace inside paragraphs was removed "
    "(Chinese has no inter-word spaces). CBETA's modern punctuation (新式標點) and its corrections of the Taishō "
    "are kept as published; nothing else was changed.",
    "Gaiji: <g> elements are replaced by the character of the file's own <charDecl> unicode mapping; CB00595 "
    "[麩-夫+少], which has no Unicode code point, is rendered 麨 by CBETA's declared normal_unicode mapping "
    "(U+9EA8); every segment where this happens says so in its `notes`.",
    "Locators: `taisho` = Taishō volume, number, page + column (a/b/c) + line, e.g. 'T24, no. 1484, p. 1004b16–20', "
    "computed from CBETA's <lb> ids of the first and last character of the segment; `cbeta` = CBETA line id of "
    "the first character (e.g. T24n1484_p1004b16); `conventional` = position inside the work; `number` = rule or "
    "precept number where there is one.",
    "Completeness is checked by build.py: the segments, in order, cover every character of the in-scope "
    "paragraphs exactly once (no gap, overlap or reordering), and rule/precept counts equal the counts stated "
    "in the text; any mismatch aborts the build.",
    "label_zh is navigation metadata written by the acquisition agent, not text. Quoted words in label_zh "
    "(「…」) are the first words of the segment (quotation marks and small-type notes removed, cut at a "
    "punctuation mark; for rules, after the opening 若比丘！/若比丘尼，and before the penalty clause).",
]


def work_meta(wid: str, **kw) -> dict:
    meta = {"id": wid, "tradition": TRADITION, "system": SYSTEM, "layer": "primary_text", "languages": ["lzh"],
            "acquired_by": ACQUIRED_BY, "acquired_at": RETRIEVED, "script": SCRIPT}
    meta.update(kw)
    return meta


WORK_IDS = ["fanwang", "sifen-bhiksu", "sifen-bhiksuni", "youposai"]


def fresh() -> None:
    for wid in WORK_IDS:
        p = ROOT / "data" / "corpus" / "segments" / f"{wid}.json"
        if not p.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", str(p)],
                                 capture_output=True).returncode == 0
        need(not tracked, f"{p} is tracked by git; refusing to delete it")
        p.unlink()


def main():
    need(XMLP5.joinpath(".git").exists(), "run fetch.sh first")
    if "--fresh" in sys.argv[1:]:
        fresh()
    commit, cdate = git_info()
    usage = cbeta_usage_statement()
    docs = {k: Doc(k) for k in FILES}
    names = fanwang_names(docs["T1811"])

    fw, fw_stats = build_fanwang(docs["T1484"], names)
    bq, bq_stats = build_sifen(docs["T1429"], nun=False)
    bn, bn_stats = build_sifen(docs["T1431"], nun=True)
    yp, yp_stats = build_youposai(docs["T1488"])

    note = docs["T1484"].reader.taisho_note
    note29 = docs["T1429"].reader.taisho_note
    note31 = docs["T1431"].reader.taisho_note
    fw_notes_src = [f"Taishō apparatus (校注) on the 菩薩戒序 printed at the head of 卷下: {note('1003003')} "
                    f"(1003003); on the title of the sūtra: {note('0997007')} (0997007); on the translator line: "
                    f"{note('0997008')} (0997008)."]
    sifen_notes = [f"Taishō apparatus (校注) on the compiler line of the preface (西太原寺沙門懷素集): "
                   f"{note29('1015003')} (1015003); {note29('1015006')} (1015006). On the translator line "
                   f"「後秦三藏佛陀耶舍譯」: {note29('1015014')} (1015014). On the title: {note29('1015013')} (1015013)."]
    nun_notes = [f"Taishō apparatus (校注) on the preface: {note31('1030008')} (1030008). On the title: "
                 f"{note31('1031002')} (1031002). On the translator line 「後秦三藏佛陀耶舍譯」: {note31('1031003')} "
                 "(1031003)."]
    for need_note in (note("1003003"), note29("1015014"), note31("1031003")):
        need(need_note, "Taishō note missing")

    sources = [
        source_record(docs["T1484"], commit, cdate, usage,
                      "CBETA 電子佛典集成 XML P5：《大正新脩大藏經》第 24 冊 No. 1484《梵網經》", fw_notes_src),
        source_record(docs["T1429"], commit, cdate, usage,
                      "CBETA 電子佛典集成 XML P5：《大正新脩大藏經》第 22 冊 No. 1429《四分律比丘戒本》", sifen_notes),
        source_record(docs["T1431"], commit, cdate, usage,
                      "CBETA 電子佛典集成 XML P5：《大正新脩大藏經》第 22 冊 No. 1431《四分比丘尼戒本》", nun_notes),
        source_record(docs["T1488"], commit, cdate, usage,
                      "CBETA 電子佛典集成 XML P5：《大正新脩大藏經》第 24 冊 No. 1488《優婆塞戒經》", []),
        source_record(docs["T1811"], commit, cdate, usage,
                      "CBETA 電子佛典集成 XML P5：《大正新脩大藏經》第 40 冊 No. 1811《菩薩戒義疏》（隋 智顗說、灌頂記）"
                      "——只取其中《梵網經》十重四十八輕戒的戒名作 label_zh，不用於段落文字",
                      ["Use: only the precept names with which the commentary opens its discussion of each Fanwang "
                       "precept (paragraphs beginning 「第一、殺戒」 … 「第四十八、破法戒」; regex in build.py "
                       "fanwang_names, which requires exactly the sequence 1–10, 1–48). No commentary text is "
                       "stored. Names used, with the Taishō line of each: major " +
                       "、".join(f"{i}{nm}({lb})" for i, (nm, lb) in enumerate(names['major'], 1)) + "; minor " +
                       "、".join(f"{i}{nm}({lb})" for i, (nm, lb) in enumerate(names['minor'], 1)) + "."]),
    ]
    for s in sources:
        write_source(s)

    c = commit[:12]
    works = []
    works.append((work_meta(
        "fanwang",
        title_zh="梵網經（盧舍那佛說菩薩心地戒品第十）卷下",
        title_orig="梵網經盧舍那佛說菩薩心地戒品第十 卷下",
        title_en="Brahmā's Net Sūtra (Fanwang jing), fascicle 2: the bodhisattva precepts",
        collection="taisho-tripitaka", genre="scripture",
        authority_zh=("漢傳佛教菩薩戒最主要的戒經：卷下所說「十重四十八輕戒」是中國、韓國、日本出家與在家菩薩戒的通行戒本，"
                      "單獨流通的《梵網經菩薩戒本》即取自本卷，至今漢傳寺院於半月布薩時誦出。歷代注疏甚多，"
                      "如隋智顗說、灌頂記《菩薩戒義疏》，唐法藏《梵網經菩薩戒本疏》等。"),
        date_zh=("大正藏本題「後秦龜茲國三藏鳩摩羅什譯」（5 世紀初）；現代學界多認為本經是 5 世紀中後期在中國編成的經典"
                 "（約 450–480 年間），並非由梵本譯出。卷下卷首的〈菩薩戒序〉宋、元、明、宮本皆無（大正藏校注 1003003）。"),
        sources=["cbeta-t1484", "cbeta-t1811-names"],
        unitization_zh=("依經文結構切分：卷首〈菩薩戒序〉一段；卷下經首散文兩段與其間「我今盧舍那」偈各一段；"
                        "十重戒前文一段、十重戒每戒一段（fanwang.major01–10）、十重戒結文一段；四十八輕戒前文一段、"
                        "每一輕戒一段（fanwang.minor01–48，第 36 戒連同十三則誓願合為一段）；原文附在第 10、20、30、39、48 戒"
                        "之後的「如是十戒／九戒，應當學……」結語，於「犯輕垢罪。」之後切開，各自成段；卷末散文兩段與卷末偈各一段。"),
        coverage={"complete": True,
                  "scope_zh": ("卷下全文：卷首〈梵網經菩薩戒序〉、十重戒 10 條、四十八輕戒 48 條，以及前後經文與兩首偈，"
                               f"共 {fw_stats['scope_chars']} 字（含 CBETA 新式標點）。"),
                  "excluded_zh": ("卷上（〈梵網經序〉兩篇與卷上正文：盧舍那佛說十發趣、十長養、十金剛、十地等四十法門，"
                                  f"約 {fw_stats['out_of_scope_juan1_chars']} 字）不在本次指定範圍；大正藏與 CBETA 校勘記不收。")},
        translation_note_zh="只收漢文原典（CBETA 新式標點本），無外文譯本；中文轉述由整理者依原文撰寫。",
        notes=[f"Text: CBETA XML P5, T/T24/T24n1484.xml (source cbeta-t1484; github.com/cbeta-org/xml-p5 commit {c}), "
               "the Taishō text with CBETA's corrections and modern punctuation (新式標點 by 李明芳). "
               "Scope: juan 2 = the 菩薩戒序 (printed in the Taishō after the end of 卷上 and before the 卷下 title) "
               "and the whole of 卷下 (1003a15–1010a23).",
               "Precept names in labels (殺戒 … 謗三寶戒; 不敬師友戒 … 破法戒) are quoted from 隋 智顗說、灌頂記"
               "《菩薩戒義疏》 T1811 (source cbeta-t1811-names; 智顗 538–597, 灌頂 561–632); the sūtra itself does "
               "not name its precepts, and later commentaries name some of them differently.",
               "Each major precept ends 「是菩薩波羅夷罪。」 and each minor precept 「犯輕垢罪。」; build.py groups "
               "paragraphs on these endings and requires exactly 10 and 48.",
               "Quotation marks are as punctuated by CBETA: each group of precepts is one speech of the Buddha "
               "(佛言：「佛子！…); following the convention for a quotation that runs over several paragraphs, every "
               "following paragraph opens with 「 and the closing 」 stands only at the end of the group's concluding "
               "formula (e.g. fanwang.major.concl, fanwang.minor01-10.concl).",
               ] + CLEANING,
    ), fw))
    works.append((work_meta(
        "sifen-bhiksu",
        title_zh="四分律比丘戒本",
        title_orig="四分律比丘戒本",
        title_en="Bhikṣu Prātimokṣa of the Four-Part Vinaya (Dharmaguptaka)",
        collection="taisho-tripitaka", genre="monastic_code",
        authority_zh=("法藏部（曇無德部）《四分律》的比丘波羅提木叉（戒經），250 條，半月半月布薩時誦出。自唐代道宣（596–667）"
                      "弘揚四分律、成立南山律宗以後，《四分律》成為漢傳佛教出家受具足戒與持戒的主要依據，至今漢傳（及受其影響的"
                      "韓國、越南等地）比丘仍依四分戒本誦戒。它與上座部巴利《波羅提木叉》（227 條）是不同部派的傳本："
                      "條數、次序與文句都不同（例如眾學法 100 條對 75 條，波逸提 90 條對 92 條）。"),
        date_zh=("戒條出自佛陀耶舍與竺佛念等在長安譯出的《四分律》（後秦，約 410–412 年）；本戒本是唐代西太原寺懷素（7 世紀）"
                 "依律文集出的誦本（序：「故今詳撿律本，參驗戒心，依於正文，錄之如左」）。大正藏底本卷首題「後秦三藏佛陀耶舍譯」，"
                 "宋、元、明、宮、聖本無此題（大正藏校注 1015014），宋元明宮本序題作「懷素依律集出」（校注 1015006）。"),
        sources=["cbeta-t1429"],
        unitization_zh=("一條戒一段：四波羅夷（pj01–04）、十三僧伽婆尸沙（ss01–13）、二不定（ay01–02）、三十尼薩耆波逸提（np01–30）、"
                        "九十波逸提（pc001–090）、四波羅提提舍尼（pd01–04）、百眾學（sk001–100）、七滅諍（as01–07）；"
                        "每篇的誦出前文（.intro）與結說問清淨（.concl）各一段。另有懷素序、戒經序偈、戒經序（說戒問答與序文）、"
                        "總結、七佛略說戒經、卷末偈各一段。"),
        coverage={"complete": True,
                  "scope_zh": (f"全文：250 條戒（4＋13＋2＋30＋90＋4＋100＋7）連同懷素序、戒經序、各篇前文與結語、七佛略說戒經與卷末偈，"
                               f"共 {bq_stats['scope_chars']} 字（含 CBETA 新式標點）。"),
                  "excluded_zh": "大正藏與 CBETA 校勘記不收。"},
        translation_note_zh="只收漢文原典（CBETA 新式標點本），無外文譯本；中文轉述由整理者依原文撰寫。",
        notes=[f"Text: CBETA XML P5, T/T22/T22n1429.xml (source cbeta-t1429; commit {c}); punctuation by 南林尼僧苑.",
               "Textual transmission: the Dharmaguptaka (法藏部 / 曇無德部) prātimokṣa in the Chinese recension compiled "
               "from the 四分律 by 懷素 (Tang) — a different transmission from the Theravāda Pāli Pātimokkha "
               "(pli-vin-bu): 250 rules here against 227 there, a different order of the pācittiya and a much longer "
               "śaikṣa section (100, including rules on conduct at stūpas). Registry entity requested: "
               "tx-dharmaguptaka-pratimoksa.",
               "Sections are found by their own opening formula (「諸大德！是…法，半月半月說，戒經中來。」) and closing "
               "formula (「諸大德！我已說…」 … 「是事如是持」); rules by their penalty clause (波羅夷，不共住 / 僧伽婆尸沙 / "
               "是名不定法 / 尼薩耆波逸提 / 波逸提 / 是名悔過法 / 應當學 / 當與…). Each section's rule count is checked against "
               "the number the text states (四、十三、二、三十、九十、四、七; 眾學 100), and the Taishō's small-type "
               "decade counters （一十）…（一百） are checked to fall on rules 10, 20, … of their section.",
               "Ids: pc and sk use three digits (pc001–090, sk001–100) so that the bhikṣu and bhikṣuṇī codes share one "
               "pattern; the other classes use two.",
               ] + CLEANING,
    ), bq))
    works.append((work_meta(
        "sifen-bhiksuni",
        title_zh="四分比丘尼戒本",
        title_orig="四分比丘尼戒本",
        title_en="Bhikṣuṇī Prātimokṣa of the Four-Part Vinaya (Dharmaguptaka)",
        collection="taisho-tripitaka", genre="monastic_code",
        authority_zh=("法藏部（曇無德部）《四分律》的比丘尼波羅提木叉，348 條，是漢傳比丘尼受戒與半月誦戒所依的戒本；"
                      "與上座部巴利比丘尼《波羅提木叉》（311 條）屬不同部派的傳本。"),
        date_zh=("戒條出自後秦佛陀耶舍與竺佛念等所譯《四分律》（約 410–412 年）；本戒本是唐代西太原寺懷素依律集出的誦本。"
                 "大正藏底本卷首題「後秦三藏佛陀耶舍譯」，宋、元、宮本作「大唐西太原寺沙門懷素依律集出」，明本作「唐西太原寺沙門"
                 "懷素依律集」（大正藏校注 1031003）；懷素序宋元明宮四本俱無（校注 1030008）。"),
        sources=["cbeta-t1431"],
        unitization_zh=("一條戒一段：八波羅夷（pj01–08）、十七僧伽婆尸沙（ss01–17）、三十尼薩耆波逸提（np01–30）、"
                        "一百七十八波逸提（pc001–178）、八波羅提提舍尼（pd01–08）、百眾學（sk001–100）、七滅諍（as01–07）；"
                        "每篇的誦出前文（.intro）與結說問清淨（.concl）各一段（滅諍前文含「若比丘尼有諍事起，即應除滅」一句）。"
                        "另有懷素序、戒經序偈、戒經序、總結、七佛略說戒經、卷末偈各一段。"),
        coverage={"complete": True,
                  "scope_zh": (f"全文：348 條戒（8＋17＋30＋178＋8＋100＋7）連同懷素序、戒經序、各篇前文與結語、七佛略說戒經與卷末偈，"
                               f"共 {bn_stats['scope_chars']} 字（含 CBETA 新式標點）。"),
                  "excluded_zh": "大正藏與 CBETA 校勘記不收。"},
        translation_note_zh="只收漢文原典（CBETA 新式標點本），無外文譯本；中文轉述由整理者依原文撰寫。",
        notes=[f"Text: CBETA XML P5, T/T22/T22n1431.xml (source cbeta-t1431; commit {c}); punctuation by 南林尼僧苑.",
               "Textual transmission: the Dharmaguptaka bhikṣuṇī prātimokṣa (Chinese recension compiled from the "
               "四分律 by 懷素); the Pāli bhikkhunī pātimokkha (pli-vin-bi) is a different transmission (311 rules). "
               "Registry entity requested: tx-dharmaguptaka-pratimoksa.",
               "Sections and rules are found and counted as in sifen-bhiksu (stated counts 八、十七、三十、一百七十八、八、"
               "七; 眾學 100). This text has only one small-type decade counter （一十） (on 僧伽婆尸沙 10), which is checked.",
               "In the conclusion of the 波逸提 section CBETA's punctuation splits 「今問諸大姊」 over two paragraphs "
               "(「今問 / 「諸大姊：是中清淨不？…）; kept as published.",
               ] + CLEANING,
    ), bn))
    works.append((work_meta(
        "youposai",
        title_zh="優婆塞戒經",
        title_orig="優婆塞戒經",
        title_en="Upāsaka-śīla Sūtra (Sūtra on the Precepts of Lay Followers)",
        collection="taisho-tripitaka", genre="scripture",
        authority_zh=("大乘在家菩薩戒的根本經典：佛為善生長者子說在家菩薩的發心、悲心、自利利他、供養、六波羅蜜與戒法；"
                      "〈受戒品〉所列六重法與二十八條「失意罪」（後世稱「六重二十八輕」）是漢傳寺院傳授在家菩薩戒（優婆塞戒）"
                      "所依的戒相。"),
        date_zh="北涼曇無讖（385–433）譯，一般記為 426 年譯於姑臧（今甘肅武威）。",
        sources=["cbeta-t1488"],
        unitization_zh=("以品為單位（youposai.01–28）；超過約 1,500 字的品在段落處分成 .p01、.p02…（分段數取最少，"
                        "各段長度儘量平均，不跨卷）。〈受戒品第十四〉的戒條另行切出：六重法每重一段（.major01–06，"
                        "依原文「是名初重……是名六重」在段落內切開）、六重法結文一段、失意罪每條一段（.minor01–28），"
                        "其餘經文照一般規則分段。"),
        coverage={"complete": True,
                  "scope_zh": (f"全經七卷二十八品全文，共 {yp_stats['scope_chars']} 字（含 CBETA 新式標點；未超過約 120,000 字，"
                               "故依指示收全經而非只收第 14–28 品）。"),
                  "excluded_zh": "大正藏與 CBETA 校勘記不收。"},
        translation_note_zh="只收漢文原典（CBETA 新式標點本），無外文譯本；中文轉述由整理者依原文撰寫。",
        notes=[f"Text: CBETA XML P5, T/T24/T24n1488.xml (source cbeta-t1488; commit {c}); punctuation by 波羅, "
               "re-proofed by 張革豐.",
               f"Scope decision: the task asked for the whole sūtra if it is ≤ ~120,000 characters, otherwise chapters "
               f"14–28; the cleaned text of all 28 chapters is {yp_stats['scope_chars']} characters, so the whole sūtra "
               "is included.",
               "Chapter names come from CBETA's <head> (e.g. 優婆塞戒經受戒品第十四 → 受戒品第十四; 業品第二十四之一 → "
               "業品第二十四); chapters 19 (雜品) and 24 (業品) run across a juan break (卷第四/五, 卷第六/七) and are "
               "split there.",
               "〈受戒品〉: the six grave rules are one CBETA paragraph; it is cut after each 「是名初重。」 … 「是名六重。」, "
               "so .major01 also carries the opening words 「既授戒已，復作是言：『優婆塞者有六重法。」. The 28 失意罪 "
               "are one paragraph each (build.py requires exactly 28 consecutive paragraphs containing 得失意罪).",
               ] + CLEANING,
    ), yp))

    summary = {"commit": commit, "commit_date": cdate,
               "files": {d.rel: d.sha256 for d in docs.values()},
               "stats": {"fanwang": fw_stats, "sifen-bhiksu": bq_stats, "sifen-bhiksuni": bn_stats,
                         "youposai": yp_stats},
               "works": {}}
    for meta, segs in works:
        write_work(meta, segs)
        sizes = sorted(len(s["texts"][0]["text"]) for s in segs)
        summary["works"][meta["id"]] = {"segments": len(segs), "max_chars": sizes[-1],
                                        "median_chars": sizes[len(sizes) // 2],
                                        "total_chars": sum(sizes)}
    (HERE / "build_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n",
                                             encoding="utf-8")
    print(json.dumps(summary["works"], ensure_ascii=False))
    print(json.dumps(summary["stats"], ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (BuildError, CbetaError) as e:
        print("BUILD FAILED:", e, file=sys.stderr)
        sys.exit(1)
