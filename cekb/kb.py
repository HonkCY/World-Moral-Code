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
    _snapshot_cache: dict = field(default_factory=dict)

    # ---------------------------------------------------------- text access
    def segment_text(self, seg_id: str, role: str) -> str:
        seg = self.segments[seg_id]
        return " ".join(t["text"] for t in seg["texts"] if t["role"] == role)

    def segment_commentary(self, seg_id: str) -> str:
        seg = self.segments[seg_id]
        blocks = []
        for t in seg["texts"]:
            blocks.extend(t.get("embedded_commentary", {}).get("blocks", []))
        return "\n".join(blocks)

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
    return KB(spec=spec, manifest=manifest, registry=registry, segments=load_segments(),
              interpretations=_collect(DATA / "interpretations", "interpretations"),
              claims=_collect(DATA / "claims", "claims"), relations=relations,
              failures=failures, reviews=reviews, live_checks=live, topics=topics)


def list_runs() -> list[dict]:
    out = []
    for d in sorted(RUNS.glob("*/meta.json")):
        out.append(load_json(d))
    return out
