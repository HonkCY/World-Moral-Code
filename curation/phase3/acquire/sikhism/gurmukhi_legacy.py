"""Decode text set in the legacy ASCII-mapped Gurmukhi fonts (GurbaniLipi / GurbaniAkhar /
AnmolLipi family) into Unicode Gurmukhi.

These fonts draw Gurmukhi glyphs at ASCII code points, in *visual* order: the sihari (ਿ) glyph
is typed before the consonant it belongs to, a tippi/bindi/adhak glyph is sometimes typed before
the vowel sign it sits above (e.g. "nMU" for ਨੂੰ), and some independent vowels are drawn as a
carrier letter plus a vowel sign.  Decoding therefore (1) maps each code to its Unicode
character(s), (2) moves every sihari after the consonant cluster that follows it, (3) puts a
nasal sign (ੰ ਂ) or adhak (ੱ) that precedes a vowel sign after that vowel sign (Unicode logical
order), (4) writes the independent vowels as the single Unicode letters (ੳ+ੁ -> ਉ, ਅ+ਾ -> ਆ,
ੲ+ਿ -> ਇ ...), and (5) applies Unicode NFC.  This is a change of character encoding only:
`encode()` is the inverse, and build.py checks for every decoded run that encode(decode(x))
reproduces x (modulo the two codes that draw the same character -- '~' and '`' are both the adhak
ੱ, 'ü' and 'u' are both the aunkar ੁ, 'ƒ' is a ligature for "nUM" ਨੂੰ -- and modulo the visual-order swap of step 3, see
`canonical_codes()`).

Only code points that occur in the SGPC Sikh Rehat Maryada files are mapped; anything else
raises, so that a new code is never silently mis-decoded.
"""

from __future__ import annotations

import re
import unicodedata

# code -> Unicode (single code points unless noted)
CONSONANTS = {
    "a": "ੳ",  # ੳ ura (vowel carrier)
    "A": "ਅ",  # ਅ aira
    "e": "ੲ",  # ੲ iri (vowel carrier)
    "s": "ਸ", "h": "ਹ", "k": "ਕ", "K": "ਖ", "g": "ਗ", "G": "ਘ",
    "|": "ਙ", "c": "ਚ", "C": "ਛ", "j": "ਜ", "J": "ਝ", "\\": "ਞ",
    "t": "ਟ", "T": "ਠ", "f": "ਡ", "F": "ਢ", "x": "ਣ", "q": "ਤ",
    "Q": "ਥ", "d": "ਦ", "D": "ਧ", "n": "ਨ", "p": "ਪ", "P": "ਫ",
    "b": "ਬ", "B": "ਭ", "m": "ਮ", "X": "ਯ", "r": "ਰ", "l": "ਲ",
    "v": "ਵ", "V": "ੜ",
    "S": "ਸ਼",  # ਸ਼
    "^": "ਖ਼",  # ਖ਼
    "Z": "ਗ਼",  # ਗ਼
    "z": "ਜ਼",  # ਜ਼
    "&": "ਫ਼",  # ਫ਼
    "L": "ਲ਼",  # ਲ਼
}
# subjoined (pairin) letters: attach to the preceding consonant
SUBJOINED = {
    "R": "੍ਰ",  # ੍ਰ
    "H": "੍ਹ",  # ੍ਹ
    "Í": "੍ਵ",  # ੍ਵ
}
SIHARI = "i"
SIGNS = {
    "w": "ਾ", "I": "ੀ", "u": "ੁ", "ü": "ੁ", "U": "ੂ", "y": "ੇ",
    "Y": "ੈ", "o": "ੋ", "O": "ੌ", "M": "ੰ", "N": "ਂ",
    "`": "ੱ", "~": "ੱ",
    "W": "ਾਂ",  # ਾਂ
}
OTHER = {
    "E": "ਓ",  # ਓ
    "å": "ੴ",  # ੴ
    "ƒ": "ਨੂੰ",  # ਨੂੰ ligature
    "[": "।", "]": "॥",  # । ॥
}
DIGITS = {str(i): chr(0x0A66 + i) for i in range(10)}
# characters that keep their identity (punctuation, quotes, space)
PASS = set(" !(),-./:;?‘’“”")

# independent vowels written as carrier + sign
COMPOSE = {
    "ੳੁ": "ਉ",  # ਉ
    "ੳੂ": "ਊ",  # ਊ
    "ਅਾ": "ਆ",  # ਆ
    "ਅੈ": "ਐ",  # ਐ
    "ਅੌ": "ਔ",  # ਔ
    "ੲਿ": "ਇ",  # ਇ
    "ੲੀ": "ਈ",  # ਈ
    "ੲੇ": "ਏ",  # ਏ
}


class LegacyDecodeError(ValueError):
    pass


def decode(s: str) -> str:
    """Legacy-font string -> Unicode Gurmukhi (NFC)."""
    out: list[str] = []
    pending_sihari = False
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == SIHARI:
            if pending_sihari:
                raise LegacyDecodeError(f"two siharis in a row at {i}: {s!r}")
            pending_sihari = True
            i += 1
            continue
        if ch in CONSONANTS:
            cluster = CONSONANTS[ch]
            i += 1
            while i < n and s[i] in SUBJOINED:
                cluster += SUBJOINED[s[i]]
                i += 1
            if pending_sihari:
                cluster += "ਿ"
                pending_sihari = False
            out.append(cluster)
            continue
        if pending_sihari:
            raise LegacyDecodeError(f"sihari not followed by a consonant at {i}: {s!r}")
        if ch in SUBJOINED:  # pairin after a vowel sign etc. (should not happen)
            raise LegacyDecodeError(f"stray subjoined letter {ch!r} at {i}: {s!r}")
        if ch in SIGNS:
            out.append(SIGNS[ch])
        elif ch in OTHER:
            out.append(OTHER[ch])
        elif ch in DIGITS:
            out.append(DIGITS[ch])
        elif ch in PASS:
            out.append(ch)
        else:
            raise LegacyDecodeError(f"unmapped legacy code {ch!r} (U+{ord(ch):04X}) at {i}: {s!r}")
        i += 1
    if pending_sihari:
        raise LegacyDecodeError(f"sihari at end of string: {s!r}")
    text = "".join(out)
    text = _MARK_BEFORE_VOWEL.sub(r"\2\1", text)   # step 3 (one pass suffices: no stacked marks)
    for k, v in COMPOSE.items():
        text = text.replace(k, v)
    return unicodedata.normalize("NFC", text)


# nasal sign / adhak typed before a dependent vowel sign (visual stacking order)
_MARK_BEFORE_VOWEL = re.compile("([\u0a02\u0a70\u0a71])([\u0a3e\u0a40-\u0a4c])")
_CODE_BEFORE_VOWEL = re.compile("([MN`~])([wIuüUyYoOW])")


def canonical_codes(s: str) -> str:
    """Legacy string with the alternate codes unified and marks put after vowel signs
    (the legacy-side image of decoding step 3), for the round-trip check."""
    s = s.translate(str.maketrans({"~": "`", "ü": "u", "ƒ": "nUM"}))
    return _CODE_BEFORE_VOWEL.sub(r"\2\1", s)


# ------------------------------------------------------------------ inverse (for verification)
_REV_SINGLE: dict[str, str] = {}
for _tab in (CONSONANTS, SUBJOINED, SIGNS, OTHER, DIGITS):
    for _k, _v in _tab.items():
        if _k in ("~", "ü", "ƒ"):
            continue  # alternates of '`' and 'u', and the ligature for "nUM"
        _REV_SINGLE.setdefault(_v, _k)
_DECOMPOSE = {v: k for k, v in COMPOSE.items()}


def encode(u: str) -> str:
    """Unicode Gurmukhi -> legacy codes (canonical choice for alternates)."""
    u = unicodedata.normalize("NFC", u)
    # undo NFC decomposition of nukta letters into the legacy single codes
    for v in ("ਸ਼", "ਖ਼", "ਗ਼", "ਜ਼", "ਫ਼",
              "ਲ਼"):
        u = u.replace(v, "\x00" + _REV_SINGLE[v] + "\x01")
    for k, v in _DECOMPOSE.items():
        u = u.replace(k, v)
    keys = sorted((k for k in _REV_SINGLE if "\x00" not in k), key=len, reverse=True)
    out: list[str] = []
    i = 0
    while i < len(u):
        if u[i] == "\x00":
            j = u.index("\x01", i)
            out.append(u[i + 1:j])
            i = j + 1
            continue
        if u[i] == "ਿ":  # sihari: move before the cluster it follows
            j = len(out) - 1
            while j > 0 and out[j] in SUBJOINED:
                j -= 1
            out.insert(j, SIHARI)
            i += 1
            continue
        for k in keys:
            if u.startswith(k, i):
                out.append(_REV_SINGLE[k])
                i += len(k)
                break
        else:
            out.append(u[i])
            i += 1
    return "".join(out)


def same_codes(a: str, b: str) -> bool:
    """Compare two legacy strings modulo alternate codes and the visual-order mark swap."""
    return canonical_codes(a) == canonical_codes(b)
