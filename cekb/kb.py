"""Load every part of the knowledge base into one in-memory object."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from . import wikitext
from .corpus import SPEC, load_segments, read_source_text
from .util import DATA, RUNS, load_json


@dataclass
class KB:
    spec: dict
    manifest: dict
    registry: dict[str, dict]
    segments: dict[str, dict]
    interpretations: dict[str, dict]
    claims: dict[str, dict]
    relations: dict[str, dict]
    failures: dict[str, dict]
    reviews: list[dict] = field(default_factory=list)
    live_checks: dict = field(default_factory=dict)
    topics: dict[str, dict] = field(default_factory=dict)
    works: dict[str, dict] = field(default_factory=dict)
    _snapshot_cache: dict = field(default_factory=dict)

    def work_of(self, seg_id: str) -> dict:
        """Work metadata of a segment ({} for phase-1 works without metadata)."""
        seg = self.segments.get(seg_id)
        return self.works.get(seg["work"], {}) if seg else {}

    def is_commentary_segment(self, seg_id: str) -> bool:
        return self.work_of(seg_id).get("layer") == "tradition_commentary"

    # ---------------------------------------------------------- text access
    def segment_text(self, seg_id: str, role: str) -> str:
        seg = self.segments[seg_id]
        return " ".join(t["text"] for t in seg["texts"] if t["role"] == role)

    def segment_commentary(self, seg_id: str) -> str:
        from .corpus3 import commentary_blocks
        return "\n".join(b for _, b in commentary_blocks(self.segments[seg_id]))

    def snapshot_text(self, source_id: str) -> str:
        if source_id not in self._snapshot_cache:
            raw = read_source_text(self.spec, source_id)
            self._snapshot_cache[source_id] = raw + "\n" + wikitext.clean(raw)
        return self._snapshot_cache[source_id]

    def community_of(self, interpretation_id: str) -> str | None:
        it = self.interpretations.get(interpretation_id)
        if not it:
            return None
        return self.registry.get(it["interpreter"], {}).get("community")

    def latest_human_review(self, record_id: str) -> dict | None:
        rs = [r for r in self.reviews if r["record_id"] == record_id]
        return rs[-1] if rs else None


def _collect(dirpath: Path, key: str) -> dict[str, dict]:
    out: dict[str, dict] = {}
    if not dirpath.exists():
        return out
    for p in sorted(dirpath.glob("*.json")):
        for rec in load_json(p)[key]:
            rec = dict(rec)
            rec["_file"] = str(p.relative_to(DATA.parent))
            out[rec["id"]] = rec
    return out


def load() -> KB:
    spec = load_json(SPEC)
    manifest = load_json(DATA / "corpus" / "manifest.json")
    registry = {e["id"]: e for e in load_json(DATA / "registry.json")["entities"]}
    relations = {r["id"]: r for r in load_json(DATA / "relations.json")["relations"]} \
        if (DATA / "relations.json").exists() else {}
    failures = {f["id"]: f for f in load_json(DATA / "failures.json")["failures"]} \
        if (DATA / "failures.json").exists() else {}
    reviews = []
    rp = DATA / "reviews.jsonl"
    if rp.exists():
        reviews = [json.loads(ln) for ln in rp.read_text(encoding="utf-8").splitlines() if ln.strip()]
    topics = {t["id"]: t for t in load_json(DATA / "topics.json")["topics"]} \
        if (DATA / "topics.json").exists() else {}
    live = load_json(DATA / "verification" / "live_sources.json") \
        if (DATA / "verification" / "live_sources.json").exists() else {}
    from .corpus3 import load_works
    claims = _collect(DATA / "claims", "claims")
    # phase-3 annotations of the curated phase-1 claims (stances, population, …) — kept in a separate file so
    # the phase-1 records themselves are never rewritten; merged here only where a field is absent
    ann_p = DATA / "claims" / "annotations" / "phase1.json"
    if ann_p.exists():
        for cid, extra in load_json(ann_p)["annotations"].items():
            if cid in claims:
                for k, v in extra.items():
                    claims[cid].setdefault(k, v)
                claims[cid]["_annotated"] = True
    return KB(spec=spec, manifest=manifest, registry=registry, segments=load_segments(), works=load_works(),
              interpretations=_collect(DATA / "interpretations", "interpretations"),
              claims=claims, relations=relations,
              failures=failures, reviews=reviews, live_checks=live, topics=topics)


def _is_p3(rec: dict) -> bool:
    return rec.get("_file", "").rsplit("/", 1)[-1].startswith("p3-")


def load_phase12() -> KB:
    """The knowledge base as it was in phases 1–2 (33 curated claims, their 15 segments, 37
    interpretations, 8 relations, 7 topics). The phase-1/2 review site in review/ is built from this
    view so that it stays what it was; the phase-3 site (site/) uses the full KB."""
    import copy as _copy
    kb = load()
    claims = {k: v for k, v in kb.claims.items() if not _is_p3(v)}
    interps = {k: v for k, v in kb.interpretations.items() if not _is_p3(v)}
    segs = set()
    for c in claims.values():
        segs.update(c["segment_ids"])
    for it in interps.values():
        segs.update(it["segment_ids"])
    out = _copy.copy(kb)
    out.claims = claims
    out.interpretations = interps
    out.segments = {k: v for k, v in kb.segments.items() if k in segs}
    out.works = {}
    return out


def list_runs() -> list[dict]:
    out = []
    for d in sorted(RUNS.glob("*/meta.json")):
        out.append(load_json(d))
    return out
