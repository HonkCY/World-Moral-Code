"""Cut every work into extraction batches (deterministic).

    python3 curation/phase3/make_batches.py [work ...]      # default: every work with metadata

Writes work/phase3/batches/<work>/<batch>.json (+ .md for reading) and updates
work/phase3/batches/manifest.json. Segments that already carry phase-1 claims are skipped
(their claims were curated in phases 1–2). Segments of one `group` (a long sutta's parts, one
Vinaya rule's origin/rule/analysis/non-offence) stay in the same batch unless the group alone is
over budget.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from cekb.corpus3 import CJK_LANGS, load_works, normalise, segment_display  # noqa: E402
from cekb.util import DATA, SEGMENTS, load_json  # noqa: E402

OUT = ROOT / "work" / "phase3" / "batches"
DENSE_GENRES = {"wisdom", "monastic_code", "law_code", "catechism", "guideline", "morality_book",
                "declaration", "professional_code", "classic"}
BUDGET = {("cjk", True): 9_000, ("cjk", False): 14_000, ("alpha", True): 22_000, ("alpha", False): 45_000}
MAX_SEGS = {True: 24, False: 40}


# Texts that must not be given to AI agents (translator / publisher requested no AI use; see
# work/phase3/STATUS.md). Any source record with "ai_input": "excluded" is added at run time.
AI_EXCLUDED_SOURCES = {"sc-en-sujato-sutta", "sc-en-kovilo-pv", "sc-en-brahmali"}


# Texts left out of agent input for efficiency only (they stay on the site for readers): the Chinese
# Union Version duplicates the WEB English for comprehension and its revision's licence is unclear.
EFFICIENCY_EXCLUDED = {"ebible-cmn-cu89t"}


def ai_excluded() -> set[str]:
    from cekb.corpus3 import load_sources
    return AI_EXCLUDED_SOURCES | EFFICIENCY_EXCLUDED | \
        {sid for sid, s in load_sources().items() if s.get("ai_input") == "excluded"}


def for_ai(seg: dict, excluded: set[str]) -> dict:
    """The segment as an AI agent may see it: texts from excluded sources removed."""
    seg = json.loads(json.dumps(seg))
    keys = [k for k, m in seg.get("line_meta", {}).items() if m["source_id"] in excluded]
    if keys:
        for k in keys:
            seg["line_meta"].pop(k)
        for ln in seg.get("lines", []):
            for k in keys:
                ln.pop(k, None)
    if "texts" in seg:
        seg["texts"] = [t for t in seg["texts"] if t["source_id"] not in excluded]
    if keys or any(t["source_id"] in excluded for t in seg.get("texts", [])):
        seg.setdefault("notes", []).append("AI input: a translation of this segment is withheld at the publisher's request.")
    return seg


def seg_size(seg: dict) -> int:
    n = sum(len(t["text"]) for t in seg.get("texts", []))
    for c in seg.get("commentaries", []):
        n += sum(len(b) for b in c["blocks"])
    for t in seg.get("texts", []):
        n += sum(len(b) for b in t.get("embedded_commentary", {}).get("blocks", []))
    return n


def phase1_segments() -> set[str]:
    out = set()
    for p in (DATA / "claims").glob("*.json"):
        if p.name.startswith("p3-"):
            continue
        for c in load_json(p)["claims"]:
            out.update(c["segment_ids"])
    return out


# works with a Chinese translation whose source text is alphabetic: batch them by the alphabetic budget
# (added 2026-12-10 for riyad-salihin: ar + en + zh-Hans gave one hadith per batch under the CJK budget)
ALPHA_SOURCE = {"riyad-salihin"}


def is_cjk(work: dict) -> bool:
    if work.get("id") in ALPHA_SOURCE:
        return False
    return any(lang in CJK_LANGS for lang in work.get("languages", []))


SCREEN_OUT = ROOT / "work" / "phase3" / "screen-batches"
SCREEN_RUNS = ROOT / "runs" / "phase3" / "screen"


def screened_no(work_id: str) -> tuple[set[str], set[str]]:
    """(segments screened 'no', segments screened at all) from runs/phase3/screen/<work>/*.json."""
    no, seen = set(), set()
    d = SCREEN_RUNS / work_id
    if d.exists():
        for p in sorted(d.glob("*.json")):
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except ValueError:
                continue
            for r in doc.get("screening", []):
                seen.add(r["segment_id"])
                if r.get("normative") == "no":
                    no.add(r["segment_id"])
    return no, seen


def screened_yes(work_id: str) -> set[str]:
    out = set()
    d = SCREEN_RUNS / work_id
    if d.exists():
        for p in sorted(d.glob("*.json")):
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except ValueError:
                continue
            out |= {r["segment_id"] for r in doc.get("screening", []) if r.get("normative") == "yes"}
    return out


def build(work_id: str, works: dict, done: set[str], all_segments: dict, screen: bool = False,
          screen_first: bool = False) -> list[dict]:
    work = works[work_id]
    excluded = ai_excluded()
    segs = [normalise(for_ai(s, excluded)) for s in load_json(SEGMENTS / f"{work_id}.json")["segments"]]
    segs.sort(key=lambda s: s.get("order", 0))
    todo = [s for s in segs if s["id"] not in done]
    if screen_first and not screen:
        no, seen = screened_no(work_id)
        unscreened = [s["id"] for s in todo if s["id"] not in seen]
        if unscreened:
            print(f"  {work_id}: {len(unscreened)} segments not screened yet — left out of extraction batches")
        todo = [s for s in todo if s["id"] in seen and s["id"] not in no]
    dense = work.get("genre") in DENSE_GENRES
    budget = BUDGET[("cjk" if is_cjk(work) else "alpha", dense)]
    max_segs = MAX_SEGS[dense]
    if work.get("collection") == "bible":      # screened first: mostly narrative 'partial' segments
        budget, max_segs = (40_000, 24) if dense else (75_000, 36)
    if screen:
        budget, max_segs = (30_000 if is_cjk(work) else 90_000), 120
    # group consecutive segments that share a `group`
    units: list[list[dict]] = []
    for s in todo:
        g = s.get("group")
        if units and g and units[-1][0].get("group") == g:
            units[-1].append(s)
        else:
            units.append([s])
    # a group bigger than one batch is split into consecutive chunks
    split_units: list[list[dict]] = []
    size_of = (lambda s: len(screen_display(s))) if screen else seg_size
    for unit in units:
        if len(unit) <= max_segs and sum(size_of(s) for s in unit) <= budget:
            split_units.append(unit)
            continue
        chunk, csz = [], 0
        for s in unit:
            ssz = size_of(s)
            if chunk and (csz + ssz > budget or len(chunk) >= max_segs):
                split_units.append(chunk)
                chunk, csz = [], 0
            chunk.append(s)
            csz += ssz
        if chunk:
            split_units.append(chunk)
    units = split_units
    size_of = (lambda s: len(screen_display(s))) if screen else seg_size
    # screen-first works: bound the number of clearly normative ('yes') segments per batch so that
    # dense stretches (law codes inside narrative books) do not produce oversized outputs
    yes_ids = screened_yes(work_id) if (screen_first and not screen) else set()
    MAX_YES = 12
    batches, cur, size, ycount = [], [], 0, 0
    for unit in units:
        usz = sum(size_of(s) for s in unit) + (0 if screen else context_size(unit, work, all_segments) // 2)
        uy = sum(1 for s in unit if s["id"] in yes_ids)
        if cur and (size + usz > budget or len(cur) + len(unit) > max_segs or (yes_ids and ycount + uy > MAX_YES)):
            batches.append(cur)
            cur, size, ycount = [], 0, 0
        cur = cur + unit
        size += usz
        ycount += uy
    if cur:
        batches.append(cur)
    out = []
    wdir = (SCREEN_OUT if screen else OUT) / work_id
    wdir.mkdir(parents=True, exist_ok=True)
    for old in wdir.glob("*.json"):
        old.unlink()
    for old in wdir.glob("*.md"):
        old.unlink()
    for i, b in enumerate(batches, 1):
        bid = f"{work_id}.{'s' if screen else 'b'}{i:03d}"
        ctx = [] if screen else context_for(b, work, all_segments)
        doc = {"batch_id": bid, "work": work, "segment_ids": [s["id"] for s in b],
               "output_path": f"runs/phase3/{'screen' if screen else 'extract'}/{work_id}/{bid}.json",
               "segments": b, "context_segments": ctx}
        (wdir / f"{bid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (wdir / f"{bid}.md").write_text(render_md(doc, screen=screen), encoding="utf-8")
        out.append({"batch_id": bid, "segment_ids": doc["segment_ids"], "size": sum(seg_size(s) for s in b)})
    return out


def context_for(batch: list[dict], work: dict, all_segments: dict) -> list[dict]:
    """Read-only context: for commentary works, the commented root segments (via locators.on)."""
    if work.get("layer") != "tradition_commentary":
        return []
    want = []
    for s in batch:
        on = (s.get("locators") or {}).get("on")
        for key in (on if isinstance(on, list) else [on]):
            if key and key not in want:
                want.append(key)
    idx = _ctx_index(all_segments)
    excluded = ai_excluded()
    out = []
    for key in want:
        hits = idx.get(key, [])
        out.extend(normalise(for_ai(h, excluded)) for h in sorted(hits, key=lambda x: x.get("order", 0)))
    return out


_CTX_CACHE: dict = {}


def _ctx_index(all_segments: dict) -> dict:
    key = id(all_segments)
    if key not in _CTX_CACHE:
        idx: dict = {}
        for x in all_segments.values():
            idx.setdefault(x["id"], []).append(x)
            if x.get("group"):
                idx.setdefault(x["group"], []).append(x)
        _CTX_CACHE.clear()
        _CTX_CACHE[key] = idx
    return _CTX_CACHE[key]


def context_size(unit, work, all_segments) -> int:
    return sum(seg_size(s) for s in context_for(unit, work, all_segments))


def screen_display(seg: dict) -> str:
    """Compact view for screening: the translation if there is one (else the original), no line refs."""
    texts = seg.get("texts", [])
    tr = [t for t in texts if t["role"] == "translation"]
    use = tr[:1] or [t for t in texts if t["role"] == "original"][:1]
    body = " ".join(t["text"] for t in use)
    return f"## {seg['id']}  {seg.get('label_zh') or seg['label']}\n{body}"


def render_md(doc: dict, screen: bool = False) -> str:
    w = doc["work"]
    lines = [f"# 批次 {doc['batch_id']}", "",
             f"- 作品：{w['title_zh']}（{w['title_orig']}），work id `{w['id']}`；tradition `{w['tradition']}`，system `{w['system']}`；"
             f"layer `{w['layer']}`，genre `{w['genre']}`" + (f"；interpreter `{w.get('interpreter')}`" if w.get("interpreter") else ""),
             f"- 權威地位：{w.get('authority_zh', '')}",
             f"- 年代：{w.get('date_zh', '')}",
             f"- 譯文說明：{w.get('translation_note_zh') or '—'}",
             f"- 輸出路徑：`{doc['output_path']}`",
             f"- 本批段落（{len(doc['segment_ids'])}）：" + ", ".join(f"`{s}`" for s in doc["segment_ids"]),
             "", "---", ""]
    for s in doc["segments"]:
        lines.append(screen_display(s) if screen else segment_display(s))
        if s.get("context"):
            lines.append(f"（上層：{' / '.join(s['context'])}）")
        lines.append("")
    if doc["context_segments"]:
        lines += ["---", "", "## 唯讀上下文（被注釋的原典；不要為它們建立篩選紀錄或主張）", ""]
        for s in doc["context_segments"]:
            lines.append(segment_display(s))
            lines.append("")
    return "\n".join(lines)


# works whose segments are screened in a separate, cheap pass before extraction
SCREEN_FIRST = {"pli-sn", "pli-an", "pli-thag", "pli-thig", "pli-ud", "pli-vv", "pli-pv", "pli-iti",
                "pli-att-dn", "pli-att-mn", "pli-att-an", "pli-att-sn", "pli-att-kp", "pli-att-snp", "pli-att-dhp",
                "pli-att-pm", "pli-mil", "quran", "zhuangzi", "riyad-salihin", "liji", "smith-tms",
                "epictetus-discourses", "seneca-letters", "chrysostom-matthew"}


def is_screen_first(wid: str, work: dict) -> bool:
    return wid in SCREEN_FIRST or work.get("collection") == "bible"


def main(argv: list[str]) -> None:
    works = load_works()
    screen = "--screen" in argv
    argv = [a for a in argv if a != "--screen"]
    targets = argv or sorted(works)
    done = phase1_segments()
    all_segments = {}
    need_ctx = any(works[w].get("layer") == "tradition_commentary" for w in targets if w in works)
    if need_ctx:
        for p in sorted(SEGMENTS.glob("*.json")):
            for s in load_json(p)["segments"]:
                all_segments[s["id"]] = s
    base = SCREEN_OUT if screen else OUT
    man_p = base / "manifest.json"
    manifest = json.loads(man_p.read_text(encoding="utf-8")) if man_p.exists() else {}
    for wid in targets:
        if wid not in works:
            print(f"skip {wid}: no work metadata")
            continue
        if screen and not is_screen_first(wid, works[wid]):
            continue
        manifest[wid] = build(wid, works, done, all_segments, screen=screen,
                              screen_first=is_screen_first(wid, works[wid]))
        n = sum(len(b["segment_ids"]) for b in manifest[wid])
        print(f"{wid:<28} {len(manifest[wid]):>4} {'screen ' if screen else ''}batches  {n:>6} segments")
    base.mkdir(parents=True, exist_ok=True)
    man_p.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
