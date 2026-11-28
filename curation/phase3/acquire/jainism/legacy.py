"""Decode legacy (pre-Unicode) font encodings found in Vikalp Printers' PDFs.

1. Walkman-Chanakya 901 (a Remington-layout Devanagari font, same family as Kruti Dev): the PDF
   text layer stores the font's 8-bit codes (e.g. "lE;Xn'kZue~" for सम्यग्दर्शनम्).  Decoding is
   a deterministic code-to-character mapping plus the reordering that the font performs visually
   (the short-i sign "f" is typed before its consonant cluster; the reph "Z" after it).  This does
   not change the text: it recovers the characters that are printed.
2. URW Palladio SKT: an 8-bit transliteration font; a few Latin-1 code points stand for IAST
   letters (È = ṣ, É = ṃ, õ = ṇ ...).

The tables were built from the font's standard Remington mapping and checked against the
printed pages (rendered images) and against an independent Unicode transcription of the
Tattvārthasūtra (Sanskrit Wikisource); see verify_legacy() in build_tattvartha.py.
"""

from __future__ import annotations

import re
import unicodedata

# ---------------------------------------------------------------- Walkman-Chanakya 901 → Unicode
# Ordered: longer sequences first.  Values may contain the placeholders "f" (short i, reordered
# later) and "Z" (reph, reordered later).
PAIRS: list[tuple[str, str]] = [
    # vowels
    ("vks", "ओ"), ("vkS", "औ"), ("vk", "आ"), ("v", "अ"), ("bZ", "ई"), ("b", "इ"), ("m", "उ"),
    ("mQ", "ऊ"), ("Å", "ऊ"), (",s", "ऐ"), (",", "ए"), ("_", "ऋ"), ("Í", "ऋ"), ("Æ", "ऌ"),
    # conjunct glyphs
    ("{k", "क्ष"), ("{", "क्ष्"), ("=k", "त्र"), ("=", "त्र्"), ("K", "ज्ञ"), ("J", "श्र"),
    ("Ùk", "त्त"), ("Ù", "त्त्"), ("}", "द्व"), ("|", "द्य"), ("Ø", "क्र"), ("æ", "द्र"), ("¼", "द्ध"),
    ("Â", "न्न"), ("Ï", "स्र"), ("Ð", "स्त्र"),
    ("Á", "द्म"), ("ß", "ह्र"), ("à", "ह्व"), ("á", "ह्य"), ("â", "हृ"), ("ã", "ह्म"), ("É", "ह्न"),
    ("Ñ", "कृ"), ("#", "रु"), (":", "रू"), ("Ô", "्य"),
    # consonants: "<half>k" is the full letter
    ("Dk", "क"), ("d", "क"), ("D", "क्"), ("[k", "ख"), ("[", "ख्"), ("Xk", "ग"), ("x", "ग"), ("X", "ग्"),
    ("?k", "घ"), ("?", "घ्"), ("³", "ङ"), ("Ä", "ङ"),
    ("Pk", "च"), ("p", "च"), ("P", "च्"), ("Ó", "च"), ("N", "छ"), ("Tk", "ज"), ("t", "ज"), ("T", "ज्"),
    (">", "झ"), ("¥", "ञ"), ("×", "ञ्"), ("Û", "ञ्"),
    ("V", "ट"), ("B", "ठ"), ("M", "ड"), ("<", "ढ"), (".k", "ण"), (".", "ण्"),
    ("Rk", "त"), ("r", "त"), ("R", "त्"), ("Fk", "थ"), ("F", "थ्"), ("n", "द"),
    ("/k", "ध"), ("/", "ध्"), ("èk", "ध"), ("è", "ध्"), ("Uk", "न"), ("u", "न"), ("U", "न्"),
    ("iQ", "फ"), ("Ik", "प"), ("i", "प"), ("I", "प्"), ("Q", "फ"), ("¶", "फ्"), ("Ck", "ब"), ("c", "ब"), ("C", "ब्"),
    ("Hk", "भ"), ("H", "भ्"), ("Ek", "म"), ("e", "म"), ("E", "म्"),
    (";", "य"), ("¸", "य्"), ("Õ", "य्"), ("j", "र"), ("Yk", "ल"), ("y", "ल"), ("Y", "ल्"), ("G", "ळ"),
    ("Ok", "व"), ("o", "व"), ("O", "व्"),
    ("'k", "श"), ("'", "श्"), ("Ük", "श"), ("Ü", "श्"), ('"k', "ष"), ('"', "ष्"),
    ("Lk", "स"), ("l", "स"), ("L", "स्"), ("g", "ह"),
    # signs
    ("ks", "ो"), ("kS", "ौ"), ("k", "ा"), ("h", "ी"), ("q", "ु"), ("w", "ू"), ("`", "ृ"),
    ("s", "े"), ("S", "ै"), ("a", "ं"), ("¡", "ँ"), ("%", "ः"), ("À", "श्"), ("~", "्"), ("¿", "ऽ"),
    ("z", "्र"), ("ª", "्र"), ("+", "़"),
    ("£", "र्f"), ("±", "Zं"), ("¯", "\ue001"),
    ("AA", "॥"), ("A", "।"), ("&", "-"), ("]", ","), ("-", "."),
]
_MATRAS = set("ािीुूृेैोौंःँॅ़")
_VIRAMA = "्"


def _is_consonant(ch: str) -> bool:
    return "क" <= ch <= "ह" or ch in "क़ख़ग़ज़ड़ढ़फ़य़"


def walkman(s: str) -> str:
    """Decode a Walkman-Chanakya string to Unicode Devanagari."""
    # 1. code → character (longest match first)
    out = []
    i = 0
    keys = sorted({k for k, _ in PAIRS}, key=len, reverse=True)
    table = dict(PAIRS)
    while i < len(s):
        for k in keys:
            if s.startswith(k, i):
                out.append(table[k])
                i += len(k)
                break
        else:
            out.append(s[i])
            i += 1
    t = "".join(out)
    # 2. short i ("f"): move after the following consonant cluster (C(्C)*)
    chars = list(t)
    j = 0
    res: list[str] = []
    while j < len(chars):
        c = chars[j]
        if c in ("f", "\ue001"):
            k = j + 1
            cluster: list[str] = []
            if k < len(chars) and _is_consonant(chars[k]):
                cluster.append(chars[k])
                k += 1
                while k + 1 < len(chars) and chars[k] == _VIRAMA and _is_consonant(chars[k + 1]):
                    cluster += chars[k:k + 2]
                    k += 2
                if k < len(chars) and chars[k] == "़":
                    cluster.append(chars[k])
                    k += 1
                res += cluster + (["ि"] if c == "f" else ["ि", "ं"])
                j = k
                continue
            res += ["ि"] if c == "f" else ["ि", "ं"]     # stray sign: keep as the vowel sign
            j += 1
            continue
        res.append(c)
        j += 1
    t = "".join(res)
    # 3. reph ("Z", typed after the cluster and its signs): "र्" before the cluster
    chars = list(t)
    while "Z" in chars:
        z = chars.index("Z")
        p = z - 1
        while p >= 0 and chars[p] in _MATRAS:
            p -= 1
        # p is the last consonant of the cluster; walk back over C्C
        while p - 2 >= 0 and chars[p - 1] == _VIRAMA and _is_consonant(chars[p - 2]):
            p -= 2
        if p < 0:
            chars[z:z + 1] = []
            continue
        chars[z:z + 1] = []
        chars[p:p] = ["र", _VIRAMA]
    t = "".join(chars)
    # the font lets the anusvara be typed before u/ū (visually identical): store it after them
    t = t.replace("ंु", "ुं").replace("ंू", "ूं")
    return unicodedata.normalize("NFC", t)


# ---------------------------------------------------------------- Devanagari → IAST (for checks only)
_V = {"अ": "a", "आ": "ā", "इ": "i", "ई": "ī", "उ": "u", "ऊ": "ū", "ऋ": "ṛ", "ॠ": "ṝ", "ऌ": "ḷ",
      "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au"}
_M = {"ा": "ā", "ि": "i", "ी": "ī", "ु": "u", "ू": "ū", "ृ": "ṛ", "ॄ": "ṝ", "े": "e", "ै": "ai",
      "ो": "o", "ौ": "au"}
_C = {"क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ṅ", "च": "c", "छ": "ch", "ज": "j", "झ": "jh",
      "ञ": "ñ", "ट": "ṭ", "ठ": "ṭh", "ड": "ḍ", "ढ": "ḍh", "ण": "ṇ", "त": "t", "थ": "th", "द": "d",
      "ध": "dh", "न": "n", "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r",
      "ल": "l", "ळ": "ḷ", "व": "v", "श": "ś", "ष": "ṣ", "स": "s", "ह": "h"}


def iast(s: str) -> str:
    out = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in _C:
            out.append(_C[ch])
            nxt = s[i + 1] if i + 1 < len(s) else ""
            if nxt == "़":
                i += 1
                nxt = s[i + 1] if i + 1 < len(s) else ""
            if nxt == _VIRAMA:
                i += 2
                continue
            if nxt in _M:
                out.append(_M[nxt])
                i += 2
                continue
            out.append("a")
        elif ch in _V:
            out.append(_V[ch])
        elif ch == "ं":
            out.append("ṃ")
        elif ch == "ः":
            out.append("ḥ")
        elif ch == "ँ":
            out.append("m̐")
        elif ch == "ऽ":
            out.append("'")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


# ---------------------------------------------------------------- URW Palladio SKT → Unicode
SKT: dict[str, str] = {
    # verified on rendered pages and on the book's own "Guide to transliteration" (Tattvārthasūtra 2018,
    # p. 420): ahiÉsā = ahiṃsā, Āptamīmā Ú sā = Āptamīmāṁsā, Jðānārõavaí = Jñānārṇavaḥ,
    # ãjuvimāna = Ṛjuvimāna, ‘Õayacakko’ = ‘Ṇayacakko’, ±Èatprāgbhāra = Īṣatprāgbhāra,
    # Tīrthaôkara = Tīrthaṅkara (dot above), Harivañśa = Harivańśa (acute), Ò = ḷ
    "È": "ṣ", "É": "ṃ", "Ú": "ṁ", "õ": "ṇ", "Õ": "Ṇ", "ç": "ḍ", "Ç": "ṭ", "ô": "ṅ", "ñ": "ń",
    "ð": "ñ", "Ã": "ṛ", "ã": "Ṛ", "Í": "ḥ", "±": "Ī", "Ò": "ḷ",
}


def skt(s: str) -> str:
    return "".join(SKT.get(c, c) for c in s)


DEVANAGARI = re.compile(r"[ऀ-ॿ]")
