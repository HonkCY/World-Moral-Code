"""Alignment aid (not part of the build): propose where Mei's English for each Mozi paragraph
begins, for a human to check and freeze in mei_align.json.

    python3 -I curation/phase3/acquire/mohism-legalism/align_propose.py <chapter> [...]

For every chapter it prints, per Wikisource paragraph boundary, the end of paragraph k and the
start of paragraph k+1 (Chinese) next to the English around the proposed cut.  The proposal is
a length-proportional dynamic programme over English sentence starts, with a bonus for cuts at
English paragraph starts and at sentences opening with "Motse"/"Mo Tse" where the Chinese
paragraph opens with 子墨子 / 墨子.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from build import mozi_paragraphs  # noqa: E402
from mei import chapters  # noqa: E402

mei_chapters = chapters

SENT = re.compile(r"(?<=[.?!:;])[\"”’)]*\s+(?=[\"“‘(]*[A-Z])")


def sentences(paras: list[dict]) -> list[tuple[int, bool]]:
    """[(offset in chapter text, starts an English paragraph)]"""
    out, off = [], 0
    for p in paras:
        out.append((off, True))
        for m in SENT.finditer(p["text"]):
            out.append((off + m.end(), False))
        off += len(p["text"]) + 1
    return out


def propose(n: int):
    zh = mozi_paragraphs(n)
    en_paras = mei_chapters()[n]
    text = "\n".join(p["text"] for p in en_paras)
    sents = sentences(en_paras)
    zl = [len(p["text"]) for p in zh]
    Z = sum(zl)
    E = len(text)
    m = len(zh)
    targets = []
    acc = 0
    for i in range(m - 1):
        acc += zl[i]
        targets.append(acc / Z)
    k = len(sents)
    INF = float("inf")
    # best[i][j]: cost with boundary i placed at sentence j
    best = [[INF] * k for _ in range(m - 1)]
    back = [[-1] * k for _ in range(m - 1)]

    def cost(i, j):
        off, ps = sents[j]
        c = (off / E - targets[i]) ** 2 * 400
        if ps:
            c -= 0.6
        start = text[off:off + 12]
        if zh[i + 1]["text"].startswith(("子墨子", "墨子")) and start.startswith(("Motse", "Mo Tse")):
            c -= 0.3
        return c
    for j in range(1, k):
        if m > 1:
            best[0][j] = cost(0, j)
    for i in range(1, m - 1):
        run_min, run_arg = INF, -1
        for j in range(1, k):
            if best[i - 1][j - 1] < run_min:
                run_min, run_arg = best[i - 1][j - 1], j - 1
            if run_min < INF:
                best[i][j] = run_min + cost(i, j)
                back[i][j] = run_arg
    cuts = []
    if m > 1:
        j = min(range(k), key=lambda x: best[m - 2][x])
        for i in range(m - 2, -1, -1):
            cuts.append(j)
            j = back[i][j]
        cuts.reverse()
    return zh, text, [sents[j][0] for j in cuts]


def show(n: int, span: int = 3, width: int = 64) -> None:
    """Print each proposed cut with the candidate sentence starts around it (index 0 = proposal)."""
    zh, text, cuts = propose(n)
    sents = sentences(mei_chapters()[n])
    offs = [o for o, _ in sents]
    print(f"===== ch {n}: {len(zh)} zh paras, {len(text)} en chars")
    for i, off in enumerate(cuts):
        a, b = zh[i]["text"], zh[i + 1]["text"]
        print(f"--- {n}:{i + 2:02d}  ZH …{a[-18:]} ‖ {b[:24]}…")
        j0 = offs.index(off)
        for d in range(-span, span + 1):
            j = j0 + d
            if 0 < j < len(sents):
                o, ps = sents[j]
                e = offs[j + 1] if j + 1 < len(offs) else len(text)
                frag = text[o:min(e, o + width)].replace("\n", " ")
                print(f"   {'*' if d == 0 else ' '}{d:+d}{'¶' if ps else ' '} {frag}")


def snippet(text: str, off: int, prev: int, words: int = 5) -> str:
    """Shortest prefix (>= `words` words) of the text at `off` that first occurs at `off` after `prev`."""
    toks = re.finditer(r"\S+", text[off:off + 400])
    ends = [m.end() for m in toks]
    for w in range(words, len(ends) + 1):
        snip = text[off:off + ends[w - 1]]
        if text.find(snip, prev) == off:
            return snip
    raise ValueError("no unique snippet at %d" % off)


def apply(spec: str) -> None:
    """spec: '<ch>:<para>=<delta>' (choose the sentence `delta` away from the proposal) or
    '<ch>:<para>=s:<literal start snippet>' or '<ch>:<para>=none' (no English) — several
    separated by ';'.  Writes the chosen start snippets for the whole chapter to mei_align.json
    (proposals are taken for the paragraphs not mentioned)."""
    import json
    from mei import ALIGN
    align = json.loads(ALIGN.read_text(encoding="utf-8")) if ALIGN.exists() else {}
    by_ch: dict[int, dict[int, str]] = {}
    for item in [x.strip() for x in spec.split(";") if x.strip()]:
        key, val = item.split("=", 1)
        ch, para = key.split(":")
        by_ch.setdefault(int(ch), {})[int(para)] = val
    for n, dec in sorted(by_ch.items()):
        zh, text, cuts = propose(n)
        sents = sentences(mei_chapters()[n])
        offs = [o for o, _ in sents]
        prev = 0
        for i, off in enumerate(cuts):
            para = i + 2
            sid = f"mozi.{n:02d}.{para:02d}"
            val = dec.get(para, "0")
            if val == "none":
                align[sid] = None
                continue
            if val.startswith("s:"):
                snip = val[2:]
                at = text.find(snip, prev)
                if at < 0:
                    raise ValueError(f"{sid}: snippet not found: {snip!r}")
            else:
                at = offs[offs.index(off) + int(val)]
                snip = snippet(text, at, prev)
            align[sid] = snip
            prev = at + 1
    ALIGN.write_text(json.dumps(dict(sorted(align.items())), ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--apply":
        apply(sys.argv[2])
    else:
        for a in sys.argv[1:]:
            show(int(a))
