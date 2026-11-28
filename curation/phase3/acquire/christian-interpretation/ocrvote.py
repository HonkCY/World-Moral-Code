"""Conservative multi-witness OCR consensus.

Several independent OCRs of the *same printed text* (different scans of the same edition/plates)
are aligned token by token against a base witness (difflib on letter-only keys).  A span of the
base is replaced only when at least `min_agree` other witnesses (default: all of them) propose
exactly the same replacement for exactly the same span, and that reading has more support than the
base's own reading.  Differences of letter case only (small capitals) are not differences.
Optional extra rules: a base word that is not in a given vocabulary may take the aligned word of
another witness that is; a word the base printed out of place may be put back where the others
have it.  Nothing is ever typed or inferred: every output token comes from a downloaded witness.
Paragraph breaks are carried as the token "¶".
"""

from __future__ import annotations

import re
from difflib import SequenceMatcher

PARA = "¶"


def tokens(paragraphs: list[str]) -> list[str]:
    out: list[str] = []
    for k, p in enumerate(paragraphs):
        if k:
            out.append(PARA)
        out += p.split()
    return out


def untokens(toks: list[str]) -> list[str]:
    paras, cur = [], []
    for t in toks:
        if t == PARA:
            if cur:
                paras.append(" ".join(cur))
            cur = []
        else:
            cur.append(t)
    if cur:
        paras.append(" ".join(cur))
    return paras


def tidy_spacing(text: str) -> str:
    """Whitespace normalisation applied to every witness before tokenising, so that OCR spacing
    around punctuation does not split tokens differently: no space before , ; : ? ! . ) ], none after
    ( [, none around an em dash."""
    text = re.sub(r"(?<=\S)\s+(?=[,;:?!.)\]])", "", text)
    text = re.sub(r"(?<=[(\[])\s+", "", text)
    text = re.sub(r"\s*—\s*", "—", text)
    return re.sub(r"[ \t]+", " ", text).strip()


def key(t: str) -> str:
    """Alignment key: letters/digits only, ignoring footnote reference marks (^ * † ... and a
    1-2 digit number glued to the end of a word or punctuation)."""
    if t == PARA:
        return PARA
    s = re.sub(r"[\^*†‡§¶°®™]", "", t)
    s = re.sub(r"(?<=[^\d\s])\d{1,2}$", "", s)
    k = re.sub(r"[^0-9a-z]", "", s.lower())
    return k or t


def vote(base: list[str], others: list[list[str]], strays: list[str] | None = None,
         vocab: set[str] | None = None, min_agree: int | None = None,
         forms: set[str] | None = None, guard=None, vocab_min: int = 1) -> tuple[list[str], list[tuple[str, str]]]:
    """Return (consensus tokens, list of (base text, replacement text) changes).

    `strays`: tokens the base witness printed out of place (removed from `base` by the caller).  Where
    all other witnesses insert a one-token reading at the same position, the readings differ but are
    similar, and one of them equals a stray, the stray is put back there (the base itself thus
    supplies the reading, the other witnesses its position).

    `forms`: case-sensitive word forms of a reference text; a tie between the base reading and another
    reading (equal support) is decided for the reading whose words are all attested forms when the
    base reading's are not.

    `guard(base_span, replacement) -> bool`: a change (replacement or insertion, base_span empty) is
    applied only if the guard accepts it (e.g. only OCR-like differences)."""
    if not others:
        return list(base), []
    need = len(others) if min_agree is None else min_agree
    strays = list(strays or [])
    bk = [key(t) for t in base]
    props = []
    for o in others:
        ok = [key(t) for t in o]
        sm = SequenceMatcher(None, bk, ok, autojunk=False)
        d: dict = {}
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                # one-to-one: vote token by token (paragraph breaks are never exchanged with words)
                for k in range(i2 - i1):
                    if (base[i1 + k] == PARA) != (o[j1 + k] == PARA):
                        continue
                    d[i1 + k] = (i1 + k + 1, (o[j1 + k],))
            elif tag == "delete" or tag == "replace":
                if PARA in base[i1:i2]:
                    if tag == "delete":       # paragraph breaks are never voted away
                        k = i1
                        while k < i2:
                            if base[k] == PARA:
                                k += 1
                                continue
                            e = k
                            while e < i2 and base[e] != PARA:
                                e += 1
                            d[k] = (e, ())
                            k = e
                    continue
                d[i1] = (i2, tuple(t for t in o[j1:j2] if t != PARA))
            elif tag == "insert":
                d[("ins", i1)] = tuple(t for t in o[j1:j2] if t != PARA)
        props.append(d)
    out: list[str] = []
    changes: list[tuple[str, str]] = []
    i = 0
    n = len(base)
    while i <= n:
        ins = [d.get(("ins", i)) for d in props]
        best_ins, cnt_ins = _most_common([x for x in ins if x])
        # never insert at the very start/end of the base: the other witnesses may simply extend further
        if 0 < i < n and best_ins and cnt_ins >= need and (guard is None or guard((), best_ins)):
            out += list(best_ins)
            changes.append(("", " ".join(best_ins)))
        elif 0 < i < n and strays:
            hit = _stray_here(i, ins, props, strays)
            if hit is not None:
                out.append(hit)
                strays.remove(hit)
                changes.append(("", f"{hit} (displaced token restored)"))
        if i == n:
            break
        cand = [d.get(i) for d in props]
        best, cnt = _most_common([c for c in cand if c is not None and not _same(c[1], base[i:c[0]])])
        if best is not None:
            # votes for the base's own reading of the same span: the base itself + agreeing witnesses
            base_votes = 1 + sum(1 for c in cand if c is not None and c[0] == best[0] and _same(c[1], base[i:best[0]]))
        tie_won = (best is not None and forms is not None and cnt >= need and cnt == base_votes
                   and _attested(best[1], forms) and not _attested(base[i:best[0]], forms))
        if (best is not None and cnt >= need and (cnt > base_votes or tie_won)
                and (guard is None or guard(tuple(base[i:best[0]]), best[1]))):
            end, repl = best
            if tuple(base[i:end]) != repl:
                out += list(repl)
                changes.append((" ".join(base[i:end]), " ".join(repl)))
                i = end
                continue
        out.append(base[i])
        i += 1
    if vocab:
        out, more = _vocab_pass(out, others, vocab, vocab_min)
        changes += more
    return out, changes


def _attested(toks, forms) -> bool:
    words = [w for t in toks for w in re.findall(r"[A-Za-z]+", t)]
    return bool(words) and all(w in forms for w in words)


def _same(a, b) -> bool:
    """Same reading, ignoring letter case (small capitals are OCR'd either way)."""
    return tuple(x.casefold() for x in a) == tuple(x.casefold() for x in b)


def _most_common(items):
    """(most frequent item, its count); ties resolved by first occurrence."""
    best, cnt = None, 0
    for x in items:
        c = items.count(x)
        if c > cnt:
            best, cnt = x, c
    return best, cnt


def _similar(a: str, b: str) -> bool:
    return SequenceMatcher(None, key(a), key(b)).ratio() >= 0.6


def _stray_here(i, ins, props, strays):
    """A stray base token belongs at insertion point i if some witness inserts exactly that word there
    and every other witness has a similar word at that place (inserted, or inside a replacement of
    the preceding base token)."""
    for s in strays:
        exact = [k for k, x in enumerate(ins) if x and len(x) == 1 and key(x[0]) == key(s)]
        if not exact:
            continue
        ok = True
        for k, d in enumerate(props):
            if k in exact:
                continue
            x = ins[k]
            if x and any(_similar(t, s) for t in x):
                continue
            prev = d.get(i - 1)
            if prev and prev[0] == i and any(_similar(t, s) for t in prev[1]):
                continue
            ok = False
        if ok:
            return s
    return None


def _vocab_pass(toks, others, vocab, vocab_min=1):
    """Second pass: a token whose letters form no word of `vocab` is replaced by the aligned token of
    another witness when that word is in `vocab`, is similar to the base token, is offered by at least
    `vocab_min` witnesses, and no witness offers a different in-vocab word (one-to-one alignments)."""
    changes = []
    out = list(toks)
    aligned = []
    tk = [key(t) for t in out]
    for o in others:
        sm = SequenceMatcher(None, tk, [key(t) for t in o], autojunk=False)
        m = {}
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("equal", "replace") and i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    m[i1 + k] = o[j1 + k]
        aligned.append(m)
    for i, t in enumerate(out):
        k = key(t)
        # candidates: tokens with letters whose letters/digits form no vocabulary word ("tne", "1he")
        if t == PARA or k in vocab or not re.search(r"[a-z]", k) or (k.isalnum() and not k.isalpha() and k[:-2].isalpha()):
            continue
        cands = [m[i] for m in aligned if i in m and key(m[i]).isalpha() and key(m[i]) in vocab]
        if (cands and len({key(c) for c in cands}) == 1 and len(cands) >= vocab_min
                and SequenceMatcher(None, k, key(cands[0])).ratio() >= 0.5):
            # keep the base token's outer punctuation, take the other witness's word
            lead = re.match(r"^[^\w]*", t).group(0)
            trail = re.search(r"[^\w]*$", t).group(0)
            core = re.sub(r"^[^\w]+|[^\w]+$", "", cands[0])
            new = lead + core + trail
            if new != t:
                changes.append((t, new + " (vocabulary)"))
                out[i] = new
    return out, changes


def dehyphenate(text: str) -> str:
    """Join words broken at line ends ('be-\\ntrayed' -> 'betrayed'); blank lines between the halves
    (footnotes/page furniture already removed) are tolerated."""
    return re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])", "", text)
