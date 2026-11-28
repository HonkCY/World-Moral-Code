"""Read a PDF through poppler's `pdftohtml -xml` and return its text as styled lines.

Each line: {"page": int, "top": int, "left": int, "size": int, "font": family, "bold": bool,
            "italic": bool, "spans": [(family, size, text)], "text": str}
Spans keep the font of every run so that legacy-encoded runs (Walkman-Chanakya Devanagari,
URW Palladio SKT transliteration) can be decoded separately from ordinary Latin text.
"""

from __future__ import annotations

import html
import re
import subprocess
from pathlib import Path

_FONT = re.compile(r'<fontspec id="(\d+)" size="(-?\d+)" family="([^"]+)" color="([^"]+)"/>')
_TEXT = re.compile(r'<text top="(-?\d+)" left="(-?\d+)" width="(-?\d+)" height="(-?\d+)" font="(\d+)">(.*?)</text>', re.S)
_PAGE = re.compile(r'<page number="(\d+)"[^>]*>(.*?)</page>', re.S)


def poppler_version() -> str:
    out = subprocess.run(["pdftohtml", "-v"], capture_output=True, text=True)
    return (out.stderr or out.stdout).splitlines()[0].strip()


def xml(pdf: Path, cache_dir: Path) -> str:
    """pdftohtml -xml output, cached next to the build (deterministic for a given poppler version)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    out = cache_dir / (pdf.stem + ".xml")
    if not out.exists():
        res = subprocess.run(["pdftohtml", "-xml", "-i", "-stdout", "-q", str(pdf)], capture_output=True, check=True)
        out.write_bytes(res.stdout)
    return out.read_text(encoding="utf-8")


def lines(doc: str, merge_tol: int = 4) -> list[dict]:
    fonts: dict[str, tuple[int, str]] = {}
    for m in _FONT.finditer(doc):
        fonts[m.group(1)] = (int(m.group(2)), m.group(3).split("+", 1)[-1])
    out: list[dict] = []
    for pm in _PAGE.finditer(doc):
        page = int(pm.group(1))
        elems = []
        for m in _TEXT.finditer(pm.group(2)):
            raw = m.group(6)
            bold = "<b>" in raw
            italic = "<i>" in raw
            text = html.unescape(re.sub(r"<[^>]+>", "", raw))
            size, fam = fonts[m.group(5)]
            elems.append((int(m.group(1)), int(m.group(2)), int(m.group(4)), size, fam, bold, italic, text))
        elems.sort(key=lambda e: (e[0], e[1]))
        # group into lines: same baseline region (top within tolerance)
        cur: list = []
        for e in elems:
            if cur and abs(e[0] - cur[0][0]) <= merge_tol:
                cur.append(e)
            else:
                if cur:
                    out.append(_mk(page, cur))
                cur = [e]
        if cur:
            out.append(_mk(page, cur))
    return out


def _mk(page: int, elems: list) -> dict:
    elems = sorted(elems, key=lambda e: e[1])
    # dominant font = the one covering most characters
    weight: dict = {}
    for e in elems:
        weight[(e[3], e[4])] = weight.get((e[3], e[4]), 0) + len(e[7])
    size, fam = max(weight, key=weight.get)
    return {"page": page, "top": min(e[0] for e in elems), "left": elems[0][1], "size": size, "font": fam,
            "bold": any(e[5] for e in elems), "italic": all(e[6] for e in elems),
            "spans": [(e[4], e[3], e[7]) for e in elems], "text": "".join(e[7] for e in elems)}
