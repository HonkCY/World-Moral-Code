"""Phase-3 corpus store: many works, many sources, line-aligned texts.

Layout (all under data/corpus/):
  works/<work>.json      work metadata (one file per work)
  sources/<source>.json  source record: where the text came from, version, licence
  segments/<work>.json   {"work": ..., "segments": [...]}  (same file layout as phase 1)

A segment is the smallest citable unit of a work (a passage, a short sutta, a
section of a long sutta, a Vinaya rule, a pericope, a sūra section, ...).

Phase-1 segments store `texts` (one entry per role).  Phase-3 segments may
instead store aligned `lines` plus `line_meta`; `texts` are then derived on
load, so every quote check keeps working on plain strings:

    "line_meta": {"o":  {"role": "original",    "lang": "pli", "source_id": "sc-pli-ms"},
                  "en": {"role": "translation", "lang": "en",  "source_id": "sc-en-sujato"}},
    "lines": [{"ref": "mn41:7.1", "o": "...", "en": "..."}, ...]

Commentary printed with or about a segment goes in `commentaries` (or, phase-1
style, in texts[*].embedded_commentary) and is never mixed into the original.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import jsonschema

from .util import CORPUS, ROOT, SEGMENTS, dump_json, load_json

WORKS_DIR = CORPUS / "works"
SOURCES_DIR = CORPUS / "sources"

ID_RE = r"^[A-Za-z0-9][A-Za-z0-9._-]*$"
CJK_LANGS = {"lzh", "zh", "zh-Hant", "zh-Hans", "ja", "ko-Hani", "bo"}
ROLES = ["original", "translation"]

LAYERS_OF_WORK = ["primary_text", "tradition_commentary", "scholarly", "guideline"]
GENRES = ["scripture", "classic", "commentary", "catechism", "law_code", "monastic_code",
          "philosophy", "wisdom", "liturgy", "morality_book", "declaration", "professional_code",
          "guideline", "other"]

SOURCE = {
    "type": "object", "additionalProperties": True,
    "required": ["id", "title", "urls", "retrieved_at", "license", "attribution"],
    "properties": {
        "id": {"type": "string", "pattern": ID_RE},
        "title": {"type": "string", "minLength": 1},
        "urls": {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": r"^https?://"}},
        "retrieved_at": {"type": "string"},
        "version": {"type": ["string", "null"]},            # git commit, edition, publication year
        "sha256": {"type": ["object", "string", "null"]},   # {"file": "hash"} or one hash
        "edition": {"type": ["string", "null"]},
        "translator": {"type": ["string", "null"]},
        "language": {"type": ["string", "null"]},
        "license": {"type": "string", "minLength": 1},
        "license_url": {"type": ["string", "null"]},
        "redistributable": {"enum": ["yes", "non_commercial", "quotes_only", "unclear"]},
        "attribution": {"type": "string"},
        "notes": {"type": "array", "items": {"type": "string"}},
    },
}

WORK = {
    "type": "object", "additionalProperties": True,
    "required": ["id", "title_zh", "title_orig", "tradition", "system", "layer", "genre",
                 "authority_zh", "date_zh", "languages", "sources", "unitization_zh", "coverage"],
    "properties": {
        "id": {"type": "string", "pattern": ID_RE},
        "title_zh": {"type": "string", "minLength": 1},
        "title_orig": {"type": "string", "minLength": 1},
        "title_en": {"type": "string"},
        "collection": {"type": "string"},
        "tradition": {"type": "string"},
        "system": {"type": "string"},
        "layer": {"enum": LAYERS_OF_WORK},
        "genre": {"enum": GENRES},
        "commentary_on": {"type": ["string", "null"]},     # work id, for commentaries
        "interpreter": {"type": ["string", "null"]},       # registry id (commentaries, catechisms)
        "authority_zh": {"type": "string"},
        "date_zh": {"type": "string"},
        "languages": {"type": "array", "items": {"type": "string"}},
        "sources": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "unitization_zh": {"type": "string", "minLength": 1},
        "coverage": {"type": "object", "additionalProperties": False, "required": ["complete", "scope_zh"],
                     "properties": {"complete": {"type": "boolean"}, "scope_zh": {"type": "string"},
                                    "excluded_zh": {"type": ["string", "null"]}}},
        "segment_count": {"type": "integer"},
        "translation_note_zh": {"type": ["string", "null"]},
        "notes": {"type": "array", "items": {"type": "string"}},
        "acquired_by": {"type": "string"},
        "acquired_at": {"type": "string"},
        "script": {"type": "string"},
    },
}

_TEXT = {
    "type": "object", "additionalProperties": True, "required": ["role", "lang", "source_id", "text"],
    "properties": {"role": {"enum": ROLES}, "lang": {"type": "string"}, "source_id": {"type": "string"},
                   "text": {"type": "string", "minLength": 1}},
}

SEGMENT = {
    "type": "object", "additionalProperties": True,
    "required": ["id", "work", "label", "tradition", "locators"],
    "properties": {
        "id": {"type": "string", "pattern": ID_RE},
        "work": {"type": "string"},
        "label": {"type": "string", "minLength": 1},
        "label_zh": {"type": "string"},
        "tradition": {"type": "string"},
        "system": {"type": "string"},
        "locators": {"type": "object", "minProperties": 1},
        "group": {"type": "string"},
        "order": {"type": "integer"},
        "context": {"type": "array", "items": {"type": "string"}},
        "texts": {"type": "array", "items": _TEXT},
        "line_meta": {"type": "object", "additionalProperties": {
            "type": "object", "additionalProperties": False, "required": ["role", "lang", "source_id"],
            "properties": {"role": {"enum": ROLES}, "lang": {"type": "string"},
                           "source_id": {"type": "string"}, "joiner": {"type": "string"}}}},
        "lines": {"type": "array", "items": {"type": "object", "required": ["ref"],
                                             "properties": {"ref": {"type": "string"}}}},
        "commentaries": {"type": "array", "items": {
            "type": "object", "additionalProperties": True, "required": ["interpreter_ref", "source_id", "blocks"],
            "properties": {"interpreter_ref": {"type": "string"}, "source_id": {"type": "string"},
                           "lang": {"type": "string"},
                           "blocks": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                           "layer": {"enum": ["tradition_commentary", "scholarly", "translation"]},
                           "note": {"type": "string"}}}},
        "notes": {"type": "array", "items": {"type": "string"}},
    },
    "anyOf": [{"required": ["texts"]}, {"required": ["lines", "line_meta"]}],
}


# --------------------------------------------------------------------- texts
def _joiner(meta: dict) -> str:
    if "joiner" in meta:
        return meta["joiner"]
    return "" if meta.get("lang") in CJK_LANGS else " "


def derive_texts(seg: dict) -> list[dict]:
    """texts[] for a line-aligned segment (one entry per line_meta key, in key order)."""
    out = []
    for key, meta in seg.get("line_meta", {}).items():
        parts = [ln[key] for ln in seg.get("lines", []) if ln.get(key)]
        if not parts:
            continue
        out.append({"role": meta["role"], "lang": meta["lang"], "source_id": meta["source_id"],
                    "text": _joiner(meta).join(p.strip() for p in parts), "derived_from_lines": key})
    return out


def normalise(seg: dict) -> dict:
    """Return the segment with `texts` populated (derived texts appended after stored ones)."""
    if "lines" in seg and "line_meta" in seg:
        stored = seg.get("texts", [])
        have = {(t["role"], t["lang"], t["source_id"]) for t in stored}
        extra = [t for t in derive_texts(seg) if (t["role"], t["lang"], t["source_id"]) not in have]
        if extra:
            seg = dict(seg)
            seg["texts"] = list(stored) + extra
    return seg


def commentary_blocks(seg: dict) -> list[tuple[str | None, str]]:
    """(interpreter_ref, block) for every commentary block attached to a segment."""
    out = []
    for t in seg.get("texts", []):
        ec = t.get("embedded_commentary")
        if ec:
            out += [(ec.get("interpreter_ref"), b) for b in ec.get("blocks", [])]
    for c in seg.get("commentaries", []):
        out += [(c.get("interpreter_ref"), b) for b in c["blocks"]]
    return out


# ---------------------------------------------------------------------- I/O
def load_works() -> dict[str, dict]:
    out = {}
    if WORKS_DIR.exists():
        for p in sorted(WORKS_DIR.glob("*.json")):
            w = load_json(p)
            out[w["id"]] = w
    return out


def load_sources() -> dict[str, dict]:
    out = {}
    if SOURCES_DIR.exists():
        for p in sorted(SOURCES_DIR.glob("*.json")):
            s = load_json(p)
            out[s["id"]] = s
    man = CORPUS / "manifest.json"     # phase-1 sources
    if man.exists():
        for s in load_json(man)["sources"]:
            out.setdefault(s["id"], {"id": s["id"], "title": s["title"], "urls": [s["url"]],
                                     "license": s["license"], "phase": 1})
    return out


def write_source(src: dict) -> Path:
    jsonschema.validate(src, SOURCE)
    p = SOURCES_DIR / f"{src['id']}.json"
    dump_json(src, p)
    return p


def write_work(meta: dict, segments: list[dict]) -> Path:
    """Write work metadata + segments. Segments keep the given order; `order` is (re)numbered
    from 1 unless every segment already has one. Existing segment records with the same id
    are carried over unchanged (phase-1 records are immutable)."""
    wid = meta["id"]
    path = SEGMENTS / f"{wid}.json"
    old = {s["id"]: s for s in load_json(path)["segments"]} if path.exists() else {}
    out = []
    for seg in segments:
        out.append(old.get(seg["id"], seg))
    if not all("order" in s for s in out):
        for i, s in enumerate(out, 1):
            if s["id"] not in old:
                s["order"] = i
    meta = dict(meta)
    meta["segment_count"] = len(out)
    jsonschema.validate(meta, WORK)
    dump_json(meta, WORKS_DIR / f"{wid}.json")
    with open(path, "w", encoding="utf-8") as fh:   # compact-ish: one segment per line
        fh.write('{"work": ' + json.dumps(wid, ensure_ascii=False) + ', "segments": [\n')
        fh.write(",\n".join(json.dumps(s, ensure_ascii=False) for s in out))
        fh.write("\n]}\n")
    return path


def segment_work_index() -> dict[str, str]:
    """{segment_id: work_id} for every segment file, cached in .cache/ by file size+mtime."""
    from .util import CACHE
    cache_p = CACHE / "segment_index.json"
    try:
        cache = json.loads(cache_p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    out: dict[str, str] = {}
    changed = False
    for p in sorted(SEGMENTS.glob("*.json")):
        st = p.stat()
        key = f"{st.st_size}:{int(st.st_mtime)}"
        ent = cache.get(p.name)
        if not ent or ent.get("key") != key:
            ids = [s["id"] for s in load_json(p)["segments"]]
            ent = {"key": key, "ids": ids}
            cache[p.name] = ent
            changed = True
        for sid in ent["ids"]:
            out[sid] = p.stem
    if changed:
        cache = {k: v for k, v in cache.items() if (SEGMENTS / k).exists()}
        cache_p.parent.mkdir(parents=True, exist_ok=True)
        cache_p.write_text(json.dumps(cache), encoding="utf-8")
    return out


# -------------------------------------------------------------------- checks
def _git_head_segments(path: Path) -> dict[str, dict] | None:
    rel = path.relative_to(ROOT)
    try:
        raw = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel.as_posix()}"],
                             capture_output=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    try:
        return {s["id"]: s for s in json.loads(raw)["segments"]}
    except (ValueError, KeyError):
        return None


def check(work_ids: list[str] | None = None, registry: dict | None = None) -> tuple[list[str], list[str]]:
    """(errors, warnings) for the given works (default: every work with a metadata file)."""
    from .util import DATA
    if registry is None:
        registry = {e["id"]: e for e in load_json(DATA / "registry.json")["entities"]}
    works = load_works()
    sources = load_sources()
    errs: list[str] = []
    warns: list[str] = []
    all_ids: dict[str, str] = {}
    for p in sorted(SEGMENTS.glob("*.json")):
        for s in load_json(p)["segments"]:
            if s["id"] in all_ids and all_ids[s["id"]] != p.stem:
                errs.append(f"segment id {s['id']} appears in both {all_ids[s['id']]} and {p.stem}")
            all_ids[s["id"]] = p.stem
    targets = work_ids or sorted(works)
    seg_v = jsonschema.Draft202012Validator(SEGMENT)
    for wid in targets:
        w = works.get(wid)
        if w is None:
            errs.append(f"{wid}: no data/corpus/works/{wid}.json")
            continue
        for e in jsonschema.Draft202012Validator(WORK).iter_errors(w):
            errs.append(f"{wid}: work schema: {'/'.join(map(str, e.path))} {e.message[:160]}")
        for key, kinds in (("tradition", {"tradition"}), ("system", None)):
            ent = registry.get(w.get(key, ""))
            if not ent:
                errs.append(f"{wid}: {key} {w.get(key)!r} not in data/registry.json")
            elif kinds and ent["kind"] not in kinds:
                errs.append(f"{wid}: {key} must be a registry entity of kind {kinds}")
            elif key == "system" and not ent.get("comparison_system"):
                errs.append(f"{wid}: system {w['system']!r} is not marked comparison_system")
        for sid in w.get("sources", []):
            if sid not in sources:
                errs.append(f"{wid}: source {sid} has no data/corpus/sources/{sid}.json")
        path = SEGMENTS / f"{wid}.json"
        if not path.exists():
            errs.append(f"{wid}: no segments file")
            continue
        doc = load_json(path)
        if doc.get("work") != wid:
            errs.append(f"{wid}: segments file declares work {doc.get('work')!r}")
        segs = doc["segments"]
        if w.get("segment_count") not in (None, len(segs)):
            errs.append(f"{wid}: segment_count {w.get('segment_count')} but file has {len(segs)}")
        head = _git_head_segments(path)
        if head:
            now = {s["id"]: s for s in segs}
            for sid, rec in head.items():
                if sid not in now:
                    errs.append(f"{wid}: committed segment {sid} was removed")
                elif now[sid] != rec:
                    errs.append(f"{wid}: committed segment {sid} was modified (segments are immutable once committed)")
        seen_order = []
        for s in segs:
            for e in seg_v.iter_errors(s):
                errs.append(f"{s.get('id')}: segment schema: {'/'.join(map(str, e.path))} {e.message[:160]}")
            if s.get("work") != wid:
                errs.append(f"{s.get('id')}: work field {s.get('work')!r} != {wid}")
            if s.get("tradition") != w.get("tradition"):
                errs.append(f"{s.get('id')}: tradition {s.get('tradition')!r} != work tradition {w.get('tradition')!r}")
            if s.get("system", w.get("system")) != w.get("system"):
                errs.append(f"{s.get('id')}: system differs from the work's system")
            if "order" in s:
                seen_order.append(s["order"])
            n = normalise(s)
            if not n.get("texts"):
                errs.append(f"{s.get('id')}: no text")
                continue
            for t in n["texts"]:
                if t["source_id"] not in sources:
                    errs.append(f"{s['id']}: unknown source_id {t['source_id']}")
                if not t["text"].strip():
                    errs.append(f"{s['id']}: empty {t['role']} text")
            orig = [t for t in n["texts"] if t["role"] == "original"]
            if not orig and w.get("layer") != "guideline":
                warns.append(f"{s['id']}: translation only (claims will use the translation layer)")
            size = max(len(t["text"]) for t in n["texts"])
            limit = 4000 if any(t["lang"] in CJK_LANGS for t in n["texts"]) else 9000
            if size > limit:
                warns.append(f"{s['id']}: long segment ({size} chars) — consider splitting")
            for key, meta in s.get("line_meta", {}).items():
                if meta["source_id"] not in sources:
                    errs.append(f"{s['id']}: line_meta {key}: unknown source_id {meta['source_id']}")
            for c in s.get("commentaries", []):
                if c["interpreter_ref"] not in registry:
                    warns.append(f"{s['id']}: commentary interpreter {c['interpreter_ref']!r} not in registry")
                if c["source_id"] not in sources:
                    errs.append(f"{s['id']}: commentary source {c['source_id']} unknown")
        if seen_order and len(set(seen_order)) != len(seen_order):
            errs.append(f"{wid}: duplicate `order` values")
    return errs, warns


def main(work_ids: list[str] | None = None, quiet_warnings: bool = False) -> int:
    errs, warns = check(work_ids)
    works = load_works()
    targets = work_ids or sorted(works)
    for wid in targets:
        p = SEGMENTS / f"{wid}.json"
        n = len(load_json(p)["segments"]) if p.exists() else 0
        print(f"{wid:<28} {n:>6} segments")
    if not quiet_warnings:
        for w in warns[:200]:
            print("WARN ", w)
        if len(warns) > 200:
            print(f"WARN  ... {len(warns) - 200} more warnings")
    for e in errs:
        print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0


# Texts that must not be given to AI agents (translator / publisher requested no AI use; see
# docs/data-model.md). Any source record with "ai_input": "excluded" is added at run time.
AI_EXCLUDED_SOURCES = {"sc-en-sujato-sutta", "sc-en-kovilo-pv", "sc-en-brahmali"}


def ai_excluded_sources() -> set[str]:
    return AI_EXCLUDED_SOURCES | {sid for sid, s in load_sources().items() if s.get("ai_input") == "excluded"}


def strip_ai_excluded(seg: dict, excluded: set[str] | None = None) -> dict:
    """The segment as an AI agent may see it: texts from excluded sources removed."""
    excluded = ai_excluded_sources() if excluded is None else excluded
    seg = json.loads(json.dumps(seg))
    keys = [k for k, m in seg.get("line_meta", {}).items() if m["source_id"] in excluded]
    if keys:
        for k in keys:
            seg["line_meta"].pop(k)
        for ln in seg.get("lines", []):
            for k in keys:
                ln.pop(k, None)
    hit = bool(keys) or any(t["source_id"] in excluded for t in seg.get("texts", []))
    if "texts" in seg:
        seg["texts"] = [t for t in seg["texts"] if t["source_id"] not in excluded]
    if hit:
        seg.setdefault("notes", []).append("AI input: a translation of this segment is withheld at the publisher's request.")
    return seg


_EXCL: list = []


def segment_display(seg: dict, ai: bool = True) -> str:
    """Plain-text rendering of a segment for prompts and debugging. ai=True (the default) leaves out texts whose
    translators or publishers asked that they not be given to AI (agents run this command themselves)."""
    if ai:
        if not _EXCL:
            _EXCL.append(ai_excluded_sources())
        seg = strip_ai_excluded(seg, _EXCL[0])
    seg = normalise(seg)
    out = [f"## {seg['id']}  {seg.get('label_zh') or seg['label']}"]
    if seg.get("lines"):
        meta = seg["line_meta"]
        for ln in seg["lines"]:
            parts = [f"[{ln['ref']}]"] + [f"{k}: {ln[k]}" for k in meta if ln.get(k)]
            out.append("  ".join(parts))
    else:
        for t in seg["texts"]:
            out.append(f"[{t['role']} {t['lang']} {t['source_id']}] {t['text']}")
    for interp, block in commentary_blocks(seg):
        out.append(f"[commentary {interp}] {block}")
    return "\n".join(out)


_SAFE = re.compile(ID_RE)


def safe_id(text: str) -> str:
    """Make a segment-id fragment out of arbitrary text (ASCII letters, digits, ., _, -)."""
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip("-.")
    return s or "x"
