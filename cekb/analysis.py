"""Phase-3 analysis records: concept alignment, norm clusters, cross-system comparisons,
conflicts and resource-burden scenarios.  Schemas + mechanical checks only.

Files (all under data/):
  ontology/alignments.json   tradition terms ↔ reference concepts (SKOS-style), term comparisons
  analysis/clusters.json     norm clusters: claims with the same normative content, across systems
  analysis/comparisons.json  per-concept cross-system comparison (異同)
  analysis/conflicts.json    conflict records, typed (logical / contextual / resource / …)
  analysis/burden.json       resource-burden scenarios (time / money …) with explicit assumptions

Everything here is AI analysis ("整理者的分析") and is labelled as such in the UI; quotes are
checked verbatim like claim evidence.
"""
from __future__ import annotations

import jsonschema

from .util import DATA, load_json

SKOS = ["exactMatch", "closeMatch", "broadMatch", "narrowMatch", "relatedMatch"]
CONFLICT_TYPES = ["logical", "contextual", "resource", "justification_only", "interpretive",
                  "intra_tradition", "translation_granularity", "no_conflict"]
STATUS = ["provisional", "contested", "settled"]

_EV = {"type": "object", "additionalProperties": False, "required": ["quote"],
       "properties": {"segment_id": {"type": "string"}, "interpretation_id": {"type": "string"},
                      "role": {"enum": ["original", "translation", "commentary"]},
                      "quote": {"type": "string", "minLength": 1},
                      "claim_id": {"type": "string"}, "side": {"type": ["string", "null"]}}}

TERM = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "system", "term", "gloss_zh", "mappings", "claims", "by", "status"],
    "properties": {
        "id": {"type": "string", "pattern": r"^term\.[A-Za-z0-9._-]+$"},
        "system": {"type": "string"}, "term": {"type": "string", "minLength": 1},
        "translit": {"type": ["string", "null"]}, "lang": {"type": ["string", "null"]},
        "gloss_zh": {"type": "string", "minLength": 1},
        "claims": {"type": "array", "items": {"type": "string"}},
        "mappings": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["concept", "relation", "basis_zh"],
            "properties": {"concept": {"type": "string"}, "relation": {"enum": SKOS},
                           "basis_zh": {"type": "string", "minLength": 1},
                           "evidence": {"type": "array", "items": _EV}}}},
        "notes_zh": {"type": ["string", "null"]},
        "by": {"type": "string", "pattern": r"^(agent|human):"}, "status": {"enum": STATUS},
    },
}

TERM_COMPARISON = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "terms", "question_zh", "shared_zh", "differences", "cannot_claim_zh", "by", "status"],
    "properties": {
        "id": {"type": "string", "pattern": r"^tcmp\.[A-Za-z0-9._-]+$"},
        "terms": {"type": "array", "minItems": 2, "items": {"type": "string"}},
        "question_zh": {"type": "string"},
        "shared_zh": {"type": "array", "items": {"type": "string"}},
        "differences": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["aspect_zh", "by_term"],
            "properties": {"aspect_zh": {"type": "string"},
                           "by_term": {"type": "object", "additionalProperties": {"type": "string"}}}}},
        "cannot_claim_zh": {"type": "array", "items": {"type": "string"}},
        "evidence": {"type": "array", "items": _EV},
        "by": {"type": "string"}, "status": {"enum": STATUS},
    },
}

CLUSTER = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "concept", "label_zh", "norm_zh", "members", "by"],
    "properties": {
        "id": {"type": "string", "pattern": r"^clu\.[A-Za-z0-9._-]+$"},
        "concept": {"type": "string"}, "label_zh": {"type": "string", "minLength": 1},
        "norm_zh": {"type": "string", "minLength": 1},
        "polarity": {"enum": ["positive", "negative", "qualifier", "mixed"]},
        "members": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["claim_id", "fit"],
            "properties": {"claim_id": {"type": "string"}, "fit": {"enum": ["core", "variant", "peripheral"]},
                           "note_zh": {"type": "string"}}}},
        "note_zh": {"type": ["string", "null"]},
        "by": {"type": "string"},
    },
}

COMPARISON = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "concept", "systems", "question_zh", "summary_zh", "positions", "agreements",
                 "differences", "cannot_claim", "by", "status"],
    "properties": {
        "id": {"type": "string", "pattern": r"^cmp\.[A-Za-z0-9._-]+$"},
        "concept": {"type": "string"}, "systems": {"type": "array", "minItems": 2, "items": {"type": "string"}},
        "question_zh": {"type": "string"}, "summary_zh": {"type": "string"},
        "positions": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["system", "position_zh", "claims"],
            "properties": {"system": {"type": "string"}, "position_zh": {"type": "string"},
                           "stances": {"type": "array", "items": {"type": "string"}},
                           "scope_zh": {"type": ["string", "null"]}, "reasons_zh": {"type": ["string", "null"]},
                           "consequences_zh": {"type": ["string", "null"]},
                           "internal_variation_zh": {"type": ["string", "null"]},
                           "claims": {"type": "array", "minItems": 1, "items": {"type": "string"}}}}},
        "agreements": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["statement_zh", "systems"],
            "properties": {"statement_zh": {"type": "string"}, "systems": {"type": "array", "items": {"type": "string"}},
                           "claims": {"type": "array", "items": {"type": "string"}},
                           "kind": {"enum": ["same_norm", "same_norm_different_reasons", "overlapping", "complementary"]}}}},
        "differences": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["aspect", "statement_zh"],
            "properties": {"aspect": {"enum": ["norm", "scope", "population", "strength", "reasons", "consequences",
                                               "assumptions", "exceptions", "form"]},
                           "statement_zh": {"type": "string"},
                           "claims": {"type": "array", "items": {"type": "string"}}}}},
        "conflicts": {"type": "array", "items": {"type": "string"}},
        "cannot_claim": {"type": "array", "items": {"type": "string"}},
        "clusters": {"type": "array", "items": {"type": "string"}},
        "by": {"type": "string"}, "status": {"enum": STATUS},
    },
}

CONFLICT = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "type", "title_zh", "claims", "systems", "concepts", "description_zh",
                 "conditions_zh", "resolution_zh", "evidence", "by", "status"],
    "properties": {
        "id": {"type": "string", "pattern": r"^conf\.[A-Za-z0-9._-]+$"},
        "type": {"enum": CONFLICT_TYPES},
        "alternative_types": {"type": "array", "items": {"enum": CONFLICT_TYPES}},
        "title_zh": {"type": "string"}, "question_zh": {"type": ["string", "null"]},
        "claims": {"type": "array", "minItems": 2, "items": {"type": "string"}},
        "systems": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "concepts": {"type": "array", "items": {"type": "string"}},
        "description_zh": {"type": "string"},
        "conditions_zh": {"type": "string"},          # under which conditions do they actually collide
        "resolution_zh": {"type": "string"},          # does scope / priority / interpretation dissolve it?
        "for_person_zh": {"type": ["string", "null"]},  # what it means for someone who accepts both
        "resource": {"type": ["object", "null"], "additionalProperties": False,
                     "properties": {"kind": {"enum": ["time", "money", "energy", "food", "sleep", "other"]},
                                    "estimate_zh": {"type": "string"}, "assumptions_zh": {"type": "string"}}},
        "evidence": {"type": "array", "minItems": 1, "items": _EV},
        "by": {"type": "string"}, "status": {"enum": STATUS},
    },
}

BURDEN = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "title_zh", "assumptions_zh", "items", "by"],
    "properties": {
        "id": {"type": "string", "pattern": r"^burden\.[A-Za-z0-9._-]+$"},
        "title_zh": {"type": "string"}, "person_zh": {"type": "string"},
        "assumptions_zh": {"type": "array", "items": {"type": "string"}},
        "items": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["label_zh", "claims", "minutes_per_week", "basis_zh"],
            "properties": {"label_zh": {"type": "string"}, "claims": {"type": "array", "items": {"type": "string"}},
                           "minutes_per_week": {"type": "array", "minItems": 2, "maxItems": 2,
                                                "items": {"type": "number"}},
                           "money_note_zh": {"type": ["string", "null"]},
                           "basis_zh": {"type": "string"}, "fixed_time_zh": {"type": ["string", "null"]}}}},
        "notes_zh": {"type": "array", "items": {"type": "string"}},
        "by": {"type": "string"},
    },
}

def _topic3():
    from .schema import TOPIC
    return {**TOPIC, "properties": {**TOPIC["properties"],
                                    "concepts": {"type": "array", "items": {"type": "string"}},
                                    "notes_zh": {"type": "array", "items": {"type": "string"}},
                                    # "life": starts from a personal trouble; paths = kinds of answer and what each asks
                                    "kind": {"enum": ["life"]},
                                    # voices: people in the texts who went through it (not claims; quotes are checked)
                                    "voices": {"type": "array", "items": {
                                        "type": "object", "additionalProperties": False,
                                        "required": ["segment_id", "who_zh", "text_zh", "quote"],
                                        "properties": {k: {"type": "string", "minLength": 1} for k in
                                                       ("segment_id", "who_zh", "text_zh", "quote", "note_zh")}}},
                                    "paths": {"type": "array", "items": {
                                        "type": "object", "additionalProperties": False,
                                        "required": ["title_zh", "text_zh", "cost_zh", "claims"],
                                        "properties": {"title_zh": {"type": "string"}, "text_zh": {"type": "string"},
                                                       "cost_zh": {"type": "string"},
                                                       "claims": {"type": "array", "minItems": 1,
                                                                  "items": {"type": "string"}}}}}}}


TOPIC3 = _topic3()

OVERVIEW = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "system", "summary_zh", "sections", "coverage_zh", "cannot_claim_zh", "by", "status"],
    "properties": {
        "id": {"type": "string", "pattern": r"^ov\.[A-Za-z0-9._-]+$"}, "system": {"type": "string"},
        "summary_zh": {"type": "string", "minLength": 1},
        "sections": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["title_zh", "points"],
            "properties": {"title_zh": {"type": "string"}, "points": {"type": "array", "items": {
                "type": "object", "additionalProperties": False, "required": ["text_zh", "claims"],
                "properties": {"text_zh": {"type": "string"}, "claims": {"type": "array", "minItems": 1,
                                                                          "items": {"type": "string"}}}}}}}},
        "coverage_zh": {"type": "string"}, "cannot_claim_zh": {"type": "array", "items": {"type": "string"}},
        "by": {"type": "string"}, "status": {"enum": STATUS},
    },
}

FILES = {
    "terms": (DATA / "ontology" / "alignments.json", "terms", TERM),
    "term_comparisons": (DATA / "ontology" / "alignments.json", "comparisons", TERM_COMPARISON),
    "clusters": (DATA / "analysis" / "clusters.json", "clusters", CLUSTER),
    "comparisons": (DATA / "analysis" / "comparisons.json", "comparisons", COMPARISON),
    "conflicts": (DATA / "analysis" / "conflicts.json", "conflicts", CONFLICT),
    "burden": (DATA / "analysis" / "burden.json", "scenarios", BURDEN),
    "topics": (DATA / "topics3.json", "topics", TOPIC3),
    "overviews": (DATA / "analysis" / "overviews.json", "overviews", OVERVIEW),
}


def load_all() -> dict[str, dict[str, dict]]:
    out = {}
    for name, (path, key, _) in FILES.items():
        out[name] = {r["id"]: r for r in load_json(path).get(key, [])} if path.exists() else {}
    return out


def check(kb, an: dict | None = None) -> list[str]:
    """Schema + reference + verbatim-quote checks for every analysis record."""
    from .verify import _check_evidence
    an = an or load_all()
    concepts = {c["id"] for c in load_json(DATA / "ontology" / "concepts.json")["concepts"]}
    systems = {e["id"] for e in kb.registry.values() if e.get("comparison_system")}
    errs = []
    for name, (_, _, sch) in FILES.items():
        v = jsonschema.Draft202012Validator(sch)
        for rid, rec in an.get(name, {}).items():
            for e in v.iter_errors(rec):
                errs.append(f"{rid}: schema: {'/'.join(map(str, e.path))} {e.message[:150]}")
    def claims_ok(rid, ids):
        for cid in ids:
            if cid not in kb.claims:
                errs.append(f"{rid}: unknown claim {cid}")
    for rid, t in an.get("terms", {}).items():
        claims_ok(rid, t.get("claims", []))
        if t.get("system") not in systems:
            errs.append(f"{rid}: unknown system {t.get('system')}")
        for m in t.get("mappings", []):
            if m.get("concept") not in concepts:
                errs.append(f"{rid}: unknown concept {m.get('concept')}")
            for ev in m.get("evidence", []):
                ok, how = _check_evidence(kb, ev)
                if not ok:
                    errs.append(f"{rid}: quote not verbatim ({how}): {ev['quote'][:40]}")
    for rid, t in an.get("term_comparisons", {}).items():
        for tid in t.get("terms", []):
            if tid not in an["terms"]:
                errs.append(f"{rid}: unknown term {tid}")
    for rid, c in an["clusters"].items():
        if c.get("concept") not in concepts:
            errs.append(f"{rid}: unknown concept {c.get('concept')}")
        claims_ok(rid, [m["claim_id"] for m in c.get("members", [])])
    for rid, c in an["comparisons"].items():
        if c.get("concept") not in concepts:
            errs.append(f"{rid}: unknown concept {c.get('concept')}")
        for p in c.get("positions", []):
            claims_ok(rid, p.get("claims", []))
            if p.get("system") not in systems:
                errs.append(f"{rid}: unknown system {p.get('system')}")
        for k in ("agreements", "differences"):
            for it in c.get(k, []):
                claims_ok(rid, it.get("claims", []))
        for cf in c.get("conflicts", []):
            if cf not in an["conflicts"]:
                errs.append(f"{rid}: unknown conflict {cf}")
        for cl in c.get("clusters", []):
            if cl not in an["clusters"]:
                errs.append(f"{rid}: unknown cluster {cl}")
    for rid, c in an["conflicts"].items():
        claims_ok(rid, c.get("claims", []))
        for con in c.get("concepts", []):
            if con not in concepts:
                errs.append(f"{rid}: unknown concept {con}")
        for ev in c.get("evidence", []):
            ok, how = _check_evidence(kb, ev)
            if not ok:
                errs.append(f"{rid}: quote not verbatim ({how}): {ev['quote'][:40]}")
            if ev.get("claim_id") and ev["claim_id"] in kb.claims and "segment_id" in ev:
                if ev["segment_id"] not in kb.claims[ev["claim_id"]]["segment_ids"]:
                    errs.append(f"{rid}: evidence for {ev['claim_id']} is not from that claim's segments")
    for rid, ov in an.get("overviews", {}).items():
        if ov.get("system") not in systems:
            errs.append(f"{rid}: unknown system {ov.get('system')}")
        for sec in ov.get("sections", []):
            for pt in sec.get("points", []):
                claims_ok(rid, pt.get("claims", []))
    from .verify import check_topic
    for rid, t in an.get("topics", {}).items():
        for vc in t.get("voices", []):
            seg = kb.segments.get(vc["segment_id"])
            body = " ".join(" ".join(x["text"].split()) for x in (seg or {}).get("texts", []))
            if not seg or " ".join(vc["quote"].split()) not in body:
                errs.append(f"{rid}: voice quote not found in {vc['segment_id']}")
        listed = {m["claim_id"] for m in t.get("members", [])}
        for pth in t.get("paths", []):
            for x in pth["claims"]:
                if x not in listed:
                    errs.append(f"{rid}: path claim {x} is not a member")
        for i in check_topic(kb, t):
            errs.append(f"{rid}: {i['where']}: {i['message']}")
        for con in t.get("concepts", []):
            if con not in concepts:
                errs.append(f"{rid}: unknown concept {con}")
    for rid, b in an.get("burden", {}).items():
        for it in b.get("items", []):
            claims_ok(rid, it.get("claims", []))
            lo, hi = it["minutes_per_week"]
            if lo > hi or lo < 0:
                errs.append(f"{rid}: bad minutes range {it['minutes_per_week']}")
    return errs


# ---------------------------------------------------------------- per-concept analysis output (agents)
def check_concept_file(kb, doc: dict) -> tuple[list[str], list[str]]:
    """runs/phase3/analysis/concepts/<concept>.json:
       {"concept", "model", "clusters": [...], "comparison": {...}|null, "conflicts": [...]}"""
    errs, warns = [], []
    con = doc.get("concept")
    concepts = {c["id"] for c in load_json(DATA / "ontology" / "concepts.json")["concepts"]}
    if con not in concepts:
        return [f"unknown concept {con!r}"], warns
    members = {c["id"] for c in kb.claims.values() if any(s["concept"] == con for s in c.get("stances", []))}
    an = {"terms": {}, "term_comparisons": {}, "burden": {}, "topics": {},
          "clusters": {c["id"]: c for c in doc.get("clusters", [])},
          "comparisons": {doc["comparison"]["id"]: doc["comparison"]} if doc.get("comparison") else {},
          "conflicts": {c["id"]: c for c in doc.get("conflicts", [])}}
    # conflicts may reference conflicts written for other concepts: allow ids that exist on disk
    other = set(load_all()["conflicts"])
    for e in check(kb, an):
        ref = e.split("unknown conflict ", 1)[1] if "unknown conflict " in e else None
        if ref is None or ref not in other:
            errs.append(e)
    covered = set()
    for cl in doc.get("clusters", []):
        if not cl.get("id", "").startswith(f"clu.{con}."):
            errs.append(f"{cl.get('id')}: cluster ids must start with clu.{con}.")
        if cl.get("concept") != con:
            errs.append(f"{cl.get('id')}: concept must be {con}")
        for m in cl.get("members", []):
            covered.add(m.get("claim_id"))
            if m.get("claim_id") not in members:
                warns.append(f"{cl.get('id')}: {m.get('claim_id')} has no stance on {con}")
    missing = sorted(members - covered)
    if missing:
        errs.append(f"{len(missing)} claim(s) with a stance on {con} are in no cluster, e.g. {missing[:5]}")
    cmp = doc.get("comparison")
    syss = {(kb.claims[c].get("system") or kb.claims[c]["tradition"]) for c in members}
    if cmp:
        if cmp.get("id") != f"cmp.{con}":
            errs.append(f"comparison id must be cmp.{con}")
        if cmp.get("concept") != con:
            errs.append("comparison.concept mismatch")
        have = {p.get("system") for p in cmp.get("positions", [])}
        if syss - have:
            errs.append(f"comparison lacks positions for systems with claims: {sorted(syss - have)}")
        for p in cmp.get("positions", []):
            for cid in p.get("claims", []):
                c = kb.claims.get(cid)
                if c and (c.get("system") or c["tradition"]) != p.get("system"):
                    errs.append(f"position {p.get('system')}: claim {cid} belongs to another system")
    elif len(syss) >= 2:
        errs.append(f"{len(syss)} systems have claims on {con}: a comparison record is required")
    for cf in doc.get("conflicts", []):
        if not cf.get("id", "").startswith(f"conf.{con}."):
            errs.append(f"{cf.get('id')}: conflict ids must start with conf.{con}.")
        sides = {e.get("side") for e in cf.get("evidence", [])}
        if len(cf.get("evidence", [])) < 2:
            errs.append(f"{cf.get('id')}: needs evidence from both sides")
        for cid in cf.get("claims", []):
            c = kb.claims.get(cid)
            if c and (c.get("system") or c["tradition"]) not in cf.get("systems", []):
                errs.append(f"{cf.get('id')}: systems must list the system of {cid}")
    return errs, warns


def main_check_concept(path: str) -> int:
    import json
    from pathlib import Path
    from .kb import load
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    errs, warns = check_concept_file(load(), doc)
    for w in warns[:80]:
        print("WARN ", w)
    for e in errs[:200]:
        print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0
