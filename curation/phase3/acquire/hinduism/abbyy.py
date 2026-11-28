"""Read the ABBYY FineReader OCR XML of an archive.org scan into lines with geometry and font size.

Each line: {'page': n (0-based leaf), 'l','t','r','b': box, 'fs': dominant font size,
'bold': share of bold characters, 'italic': share of italic chars, 'text': str}.
Characters are joined as recognised; ABBYY's word starts become spaces.
"""

from __future__ import annotations

import gzip
import json
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

NS = "{http://www.abbyy.com/FineReader_xml/FineReader6-schema-v1.xml}"


def read_lines(path: Path) -> list[dict]:
    out: list[dict] = []
    page = -1
    block = -1
    with gzip.open(path, "rb") as fh:
        for ev, el in ET.iterparse(fh, events=("start", "end")):
            tag = el.tag
            if ev == "start":
                if tag == NS + "page":
                    page += 1
                elif tag == NS + "block":
                    block += 1
                continue
            if tag == NS + "line":
                chars: list[str] = []
                runs: list[list] = []          # [text, bold] per formatting run
                sizes: Counter = Counter()
                nbold = nital = n = 0
                for fmt in el.findall(NS + "formatting"):
                    fs = fmt.get("fs") or "0"
                    bold = fmt.get("bold") == "true"
                    ital = fmt.get("italic") == "true"
                    run: list[str] = []
                    for cp in fmt.findall(NS + "charParams"):
                        ch = cp.text or ""
                        if cp.get("wordStart") == "true" and chars and chars[-1] != " ":
                            chars.append(" ")
                            run.append(" ")
                        chars.append(ch if ch else " ")
                        run.append(ch if ch else " ")
                        if ch.strip():
                            sizes[fs] += 1
                            n += 1
                            nbold += bold
                            nital += ital
                    if run:
                        runs.append(["".join(run), 1 if bold else 0])
                text = "".join(chars).strip()
                if text:
                    out.append({"page": page, "block": block, "l": int(el.get("l")), "t": int(el.get("t")),
                                "r": int(el.get("r")), "b": int(el.get("b")),
                                "fs": float(sizes.most_common(1)[0][0]) if sizes else 0.0,
                                "bold": round(nbold / n, 2) if n else 0.0,
                                "italic": round(nital / n, 2) if n else 0.0,
                                "text": text, "runs": runs})
                el.clear()
            elif tag == NS + "page":
                el.clear()
    return out


def cached_lines(path: Path, cache: Path) -> list[dict]:
    """read_lines() with a JSON cache next to the scratch outputs (rebuilt if the source changes)."""
    key = f"{path.stat().st_size}:v3"
    if cache.exists():
        data = json.loads(cache.read_text(encoding="utf-8"))
        if data.get("key") == key:
            return data["lines"]
    lines = read_lines(path)
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps({"key": key, "lines": lines}, ensure_ascii=False), encoding="utf-8")
    return lines
