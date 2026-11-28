"""Read Gurbani lines from the Shabad OS database (monorepo shabados/shabados, directory
database/, sparse checkout under .cache/sources/sikhism/shabados-mono at a pinned commit).

Every line's primary content (asset SSA2 = SGPC 'Shabadaarth', 2009-2012) is used.  The database
adds vishraam (pause) marks from the Damdami Taksal Vishraam Pothi as ';' (main pause), ',' and
'.' (lighter pauses); Gurbani itself uses only ॥ and । as punctuation, so these three ASCII
characters are reading apparatus and are removed (they never occur otherwise)."""

from __future__ import annotations

import hashlib
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CACHE = ROOT / ".cache" / "sources" / "sikhism"
DB = CACHE / "shabados-mono" / "database"
COMMIT = "d0f2ef368aed7337adb7eecd116cb87733aeb2c5"
REPO_URL = "https://github.com/shabados/shabados"

_VISHRAAM = re.compile(r"[;.,]")
_DIG = "੦੧੨੩੪੫੬੭੮੯"


def gurmukhi_int(s: str) -> int:
    return int("".join(str(_DIG.index(c)) for c in s))


def bani_line_ids(bani: str) -> list[str]:
    d = tomllib.loads((DB / "collections" / "banis" / f"{bani}.toml").read_text(encoding="utf-8"))
    return [lid for sec in d["sections"] for lid in sec["lines"]]


def line_path(lid: str) -> Path:
    return DB / "collections" / "lines" / lid[0] / lid[:2] / f"{lid}.toml"


def bani_lines(bani: str) -> list[dict]:
    out = []
    for lid in bani_line_ids(bani):
        d = tomllib.loads(line_path(lid).read_text(encoding="utf-8"))
        prim = [c for c in d["content"] if c["type"] == "primary"]
        if len(prim) != 1 or prim[0]["assets"] != ["SSA2"]:
            raise ValueError(f"line {lid}: unexpected primary content {prim}")
        p = prim[0]
        raw = p["data"]
        text = re.sub(r" {2,}", " ", _VISHRAAM.sub("", raw)).strip()
        if re.search(r"[A-Za-z0-9]", text):
            raise ValueError(f"line {lid}: unexpected Latin characters in {raw!r}")
        out.append({"id": lid, "page": p.get("page"), "line": p.get("line"), "raw": raw, "text": text})
    return out


def files_sha256(banis: list[str]) -> str:
    """sha256 over the bani files and every line file used (sorted path + bytes)."""
    paths = [DB / "collections" / "banis" / f"{b}.toml" for b in banis]
    for b in banis:
        paths += [line_path(lid) for lid in bani_line_ids(b)]
    h = hashlib.sha256()
    for p in sorted(set(paths)):
        h.update(str(p.relative_to(DB)).encode())
        h.update(b"\0")
        h.update(p.read_bytes())
    return h.hexdigest()
