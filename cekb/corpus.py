"""Corpus acquisition: fetch sources, keep snapshots, extract segments.

Driven by data/corpus/spec.json (human-edited). Produces:
  data/corpus/manifest.json        versioned manifest (url, sha256, licence, ...)
  data/corpus/snapshots/*          committed raw snapshots (redistributable sources only)
  data/corpus/segments/<work>.json extracted segments with stable ids and locators

Extraction is anchor-based and deterministic: a segment is the text between a
line containing `start` and the line containing `end` (exclusive) in a source.
"""

from __future__ import annotations

import json
import re
import urllib.parse
from pathlib import Path

from . import wikitext
from .util import (CACHE, CORPUS, SEGMENTS, SNAPSHOTS, dump_json, fetch_bytes,
                   load_json, now_iso, sha256_bytes)

SPEC = CORPUS / "spec.json"
MANIFEST = CORPUS / "manifest.json"


# --------------------------------------------------------------------- sources
def source_url(src: dict) -> str:
    kind = src["kind"]
    if kind == "wikisource_raw":
        title = urllib.parse.quote(src["title"])
        return f"https://{src['site']}/w/index.php?title={title}&action=raw"
    if kind in ("bible_api", "raw_url"):
        return src["url"]
    raise ValueError(f"unknown source kind {kind}")


def _snapshot_path(src: dict) -> Path:
    ext = {"wikisource_raw": "wiki", "bible_api": "json", "raw_url": "txt"}[src["kind"]]
    if src.get("commit_snapshot", True):
        return SNAPSHOTS / f"{src['id']}.{ext}"
    return CACHE / "sources" / f"{src['id']}.{ext}"


def fetch_sources(spec: dict, refresh: bool = False) -> dict:
    """Fetch every source (or reuse the existing snapshot) and update the manifest."""
    old = {m["id"]: m for m in load_json(MANIFEST)["sources"]} if MANIFEST.exists() else {}
    entries = []
    for src in spec["sources"]:
        path = _snapshot_path(src)
        url = source_url(src)
        prev = old.get(src["id"], {})
        if refresh or not path.exists():
            data = fetch_bytes(url)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            retrieved = now_iso()
        else:
            data = path.read_bytes()
            retrieved = prev.get("retrieved_at", now_iso())
        digest = sha256_bytes(data)
        changed = bool(prev) and prev.get("sha256") not in (None, digest)
        entries.append({
            "id": src["id"],
            "title": src.get("display_title", src.get("title", src["id"])),
            "kind": src["kind"],
            "url": url,
            "retrieved_at": retrieved,
            "sha256": digest,
            "bytes": len(data),
            "snapshot": str(path.relative_to(CORPUS.parent.parent)) if src.get("commit_snapshot", True) else None,
            "snapshot_committed": src.get("commit_snapshot", True),
            "edition": src.get("edition"),
            "license": src["license"],
            "license_note": src.get("license_note"),
            "attribution": src.get("attribution"),
            "notes": src.get("notes", []),
            "changed_since_last_fetch": changed,
        })
    manifest = {"manifest_version": spec["manifest_version"], "generated_at": now_iso(),
                "sources": entries}
    dump_json(manifest, MANIFEST)
    return manifest


def read_source_text(spec: dict, source_id: str) -> str:
    src = next(s for s in spec["sources"] if s["id"] == source_id)
    return _snapshot_path(src).read_text(encoding="utf-8")


# ------------------------------------------------------------------ extraction
def _line_span(lines: list[str], start: str, end: str | None) -> list[str]:
    try:
        i = next(k for k, ln in enumerate(lines) if start in ln)
    except StopIteration:
        raise ValueError(f"start anchor not found: {start!r}") from None
    j = len(lines)
    if end:
        try:
            j = next(k for k in range(i + 1, len(lines)) if end in lines[k])
        except StopIteration:
            raise ValueError(f"end anchor not found after start: {end!r}") from None
    return lines[i:j]


def _extract(raw: str, rule: dict) -> dict:
    mode = rule["mode"]
    if mode == "jizhu":  # Zhu Xi 集注 page: main text + annotate blocks
        span = _line_span(raw.splitlines(), rule["start"], rule.get("end"))
        main, notes = [], []
        for ln in span:
            if not ln.strip():
                continue
            m, n = wikitext.split_annotated(ln)
            if m:
                main.append(m)
            notes.extend(n)
        return {"text": "".join(main), "commentary_blocks": notes}
    if mode == "wiki_between":  # Legge pages: drop Chinese lines, keep English
        span = _line_span(raw.splitlines(), rule["start"], rule.get("end"))
        kept = []
        for ln in span:
            if "{{lang|zh|" in ln:
                continue
            c = wikitext.clean(ln).strip()
            if c and not c.startswith("{{"):
                kept.append(c)
        text = " ".join(kept)
        text = re.sub(r"\s+", " ", text).strip()
        return {"text": text}
    if mode == "bible_api":
        verses = json.loads(raw)["verses"]
        lo, hi = rule["verses"]
        chosen = [v for v in verses if v["chapter"] == rule["chapter"] and lo <= v["verse"] <= hi]
        return {"text": " ".join(f"[{v['verse']}] {v['text'].strip()}" for v in chosen),
                "verses": {str(v["verse"]): v["text"].strip() for v in chosen}}
    if mode == "morphgnt":
        chap, (lo, hi) = rule["chapter"], rule["verses"]
        words: dict[int, list[str]] = {}
        for ln in raw.splitlines():
            cols = ln.split(" ")
            if len(cols) < 7:
                continue
            bcv = cols[0]
            c, v = int(bcv[2:4]), int(bcv[4:6])
            if c == chap and lo <= v <= hi:
                words.setdefault(v, []).append(cols[3])
        sigla = re.compile("[⸀⸁⸂⸃⸄⸅]")
        verses = {str(v): sigla.sub("", " ".join(ws)) for v, ws in sorted(words.items())}
        return {"text": " ".join(f"[{v}] {t}" for v, t in verses.items()), "verses": verses,
                "cleaning": "removed SBLGNT variation-unit sigla ⸀⸁⸂⸃⸄⸅; words joined with spaces"}
    raise ValueError(f"unknown extraction mode {mode}")


def build_segments(spec: dict, out_dir: Path | None = None) -> dict[str, list[dict]]:
    """Rebuild the phase-1 segments from the committed snapshots.

    Phase-1 works (analects, mencius, matthew) now also hold phase-3 segments, so the rebuilt
    phase-1 records are MERGED into the existing files (same ids replaced, others kept) — this
    function must never shrink a segment file. `out_dir` lets tests write elsewhere."""
    by_work: dict[str, list[dict]] = {}
    for seg in spec["segments"]:
        texts = []
        for rule in seg["texts"]:
            raw = read_source_text(spec, rule["source"])
            got = _extract(raw, rule)
            entry = {"role": rule["role"], "lang": rule["lang"], "source_id": rule["source"],
                     "text": got["text"],
                     "extraction": {k: v for k, v in rule.items() if k not in ("role", "lang", "source")}}
            if "verses" in got:
                entry["verses"] = got["verses"]
            if "cleaning" in got:
                entry["extraction"]["cleaning"] = got["cleaning"]
            if got.get("commentary_blocks"):
                entry["embedded_commentary"] = {
                    "interpreter_ref": rule.get("commentary_interpreter"),
                    "blocks": got["commentary_blocks"],
                    "layer": "tradition_commentary",
                    "note": "Commentary printed interleaved with the text in this edition; "
                            "kept separate from the primary text.",
                }
            if not entry["text"]:
                raise ValueError(f"{seg['id']}: empty text from {rule['source']}")
            texts.append(entry)
        out = {k: seg[k] for k in ("id", "work", "label", "tradition", "locators", "group") if k in seg}
        out["texts"] = texts
        if seg.get("notes"):
            out["notes"] = seg["notes"]
        by_work.setdefault(seg["work"], []).append(out)
    target_dir = out_dir or SEGMENTS
    for work, segs in by_work.items():
        path = target_dir / f"{work}.json"
        existing = load_json(SEGMENTS / f"{work}.json")["segments"] if (SEGMENTS / f"{work}.json").exists() else []
        rebuilt = {s["id"]: s for s in segs}
        merged = [rebuilt.pop(s["id"], s) for s in existing] + list(rebuilt.values())
        if out_dir is None:
            if len(merged) < len(existing):
                raise RuntimeError(f"refusing to shrink {path}")
            from .corpus3 import WORKS_DIR
            if (WORKS_DIR / f"{work}.json").exists():
                # keep the compact one-segment-per-line layout of phase-3 files
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write('{"work": ' + json.dumps(work, ensure_ascii=False) + ', "segments": [\n')
                    fh.write(",\n".join(json.dumps(s, ensure_ascii=False) for s in merged))
                    fh.write("\n]}\n")
                continue
        dump_json({"work": work, "segments": merged if out_dir is None else segs}, path)
    return by_work


def load_segments() -> dict[str, dict]:
    """All segments of all works; line-aligned (phase-3) segments get derived `texts`."""
    from .corpus3 import normalise
    out = {}
    for p in sorted(SEGMENTS.glob("*.json")):
        for s in load_json(p)["segments"]:
            out[s["id"]] = normalise(s)
    return out


def run(refresh: bool = False) -> None:
    spec = load_json(SPEC)
    m = fetch_sources(spec, refresh=refresh)
    segs = build_segments(spec)
    n = sum(len(v) for v in segs.values())
    print(f"sources: {len(m['sources'])}, segments: {n}")
    for e in m["sources"]:
        flag = "  CHANGED" if e["changed_since_last_fetch"] else ""
        print(f"  {e['id']:<28} {e['bytes']:>8} B  {e['sha256'][:12]}{flag}")
