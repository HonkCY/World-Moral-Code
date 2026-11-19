"""Evidence verification.

Mechanical checks only — nothing here asks a model whether a claim is true:
  1. every quote is verbatim at the location it claims (NFC + whitespace only);
  2. layer rules: what may be labelled `explicit`, what needs commentary evidence;
  3. reading rules: one claim = one reading = one interpretive community;
  4. relation rules: no relation type other than `undetermined` without an assessment.

Results are written to data/verification/report.json and shown in the review site.
"""

from __future__ import annotations

import html
import re

from .kb import KB, load
from .util import DATA, contains_verbatim, dump_json, fetch_bytes, load_json, now_iso

VERIF_DIR = DATA / "verification"


# ----------------------------------------------------------- interpretations
def check_interpretation(kb: KB, it: dict) -> dict:
    loc = it["location"]
    kind = loc["kind"]
    if kind == "segment_commentary":
        ok = contains_verbatim(kb.segment_commentary(loc["segment_id"]), it["quote"])
        return {"status": "verified" if ok else "not_found", "method": "segment commentary (snapshot)"}
    if kind == "segment_text":
        ok = contains_verbatim(kb.segment_text(loc["segment_id"], loc.get("role", "original")), it["quote"])
        return {"status": "verified" if ok else "not_found", "method": "segment text (snapshot)"}
    if kind == "snapshot":
        ok = contains_verbatim(kb.snapshot_text(loc["source_id"]), it["quote"])
        return {"status": "verified" if ok else "not_found", "method": f"snapshot {loc['source_id']}"}
    if kind == "url":
        live = kb.live_checks.get(it["id"])
        if not live:
            return {"status": "pending_live_check", "method": "url (run verify-sources)"}
        return {"status": live["status"], "method": f"live fetch {live['checked_at']}"}
    return {"status": "error", "method": kind}


def _page_text(raw: bytes) -> str:
    text = raw.decode("utf-8", errors="replace")
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)  # spaces left behind by removed inline tags
    return text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')


def verify_sources_live(timeout: int = 40) -> int:
    kb = load()
    results = {}
    for it in kb.interpretations.values():
        if it["location"]["kind"] != "url":
            continue
        url = it["location"]["url"]
        try:
            page = _page_text(fetch_bytes(url, timeout=timeout))
            quote = it["quote"].replace("’", "'")
            status = "verified" if contains_verbatim(page, quote) else "not_found"
        except Exception as exc:  # network errors are recorded, not hidden
            status = f"fetch_failed: {type(exc).__name__}"
        results[it["id"]] = {"url": url, "status": status, "checked_at": now_iso()}
        print(f"{status:<26} {it['id']}")
    dump_json(results, VERIF_DIR / "live_sources.json")
    return 0 if all(r["status"] == "verified" for r in results.values()) else 1


# -------------------------------------------------------------------- claims
def _check_evidence(kb: KB, ev: dict) -> tuple[bool, str]:
    q = ev["quote"]
    if "interpretation_id" in ev:
        it = kb.interpretations.get(ev["interpretation_id"])
        if not it:
            return False, f"unknown interpretation {ev['interpretation_id']}"
        return contains_verbatim(it["quote"], q), f"in {ev['interpretation_id']}"
    if "segment_id" in ev:
        if ev["segment_id"] not in kb.segments:
            return False, f"unknown segment {ev['segment_id']}"
        if ev.get("role") == "commentary":
            return contains_verbatim(kb.segment_commentary(ev["segment_id"]), q), f"in {ev['segment_id']} commentary"
        roles = [ev["role"]] if "role" in ev else ["original", "translation"]
        ok = any(contains_verbatim(kb.segment_text(ev["segment_id"], r), q) for r in roles)
        return ok, f"in {ev['segment_id']} {'/'.join(roles)}"
    return False, "evidence has no location"


def _elements(claim: dict):
    yield "principle", claim["principle"]
    for k in ("justifications", "claimed_consequences", "exceptions", "assumptions"):
        for i, el in enumerate(claim[k]):
            yield f"{k}[{i}]", el
    yield "scope", claim["scope"]


def check_claim(kb: KB, claim: dict) -> list[dict]:
    issues = []

    def add(level, where, msg):
        issues.append({"level": level, "where": where, "message": msg})

    for where, el in _elements(claim):
        sup = el["support"]
        quotes_ok = True
        for ev in sup["evidence"]:
            ok, how = _check_evidence(kb, ev)
            if not ok:
                quotes_ok = False
                add("error", where, f"quote not verbatim ({how}): {ev['quote'][:40]}")
        layer, status = sup["layer"], sup["status"]

        def _comm_seg(e):   # quote taken from a commentary/catechism WORK (phase 3)
            return "segment_id" in e and kb.is_commentary_segment(e["segment_id"]) and e.get("role", "original") == "original"
        has_primary = any("segment_id" in e and e.get("role", "original") in ("original", "translation")
                          and not _comm_seg(e) for e in sup["evidence"])
        has_interp = any("interpretation_id" in e or e.get("role") == "commentary" or _comm_seg(e)
                         for e in sup["evidence"])
        if status == "explicit" and layer != "primary_text":
            add("error", where, f"`explicit` is reserved for the primary-text layer (got {layer})")
        if status == "explicit" and not has_primary:
            add("error", where, "`explicit` support without a primary-text quote")
        if layer in ("tradition_commentary", "scholarly") and not has_interp:
            add("error", where, f"layer {layer} must cite an interpretation record")
        if layer in ("model_inference", "curator") and status == "explicit":
            add("error", where, f"{layer} can never be `explicit`")
        if layer == "primary_text" and not has_primary and status != "undetermined":
            add("error", where, "primary_text layer without primary-text evidence")
        if layer == "primary_text" and status in ("explicit", "interpretive") and has_primary and not any(
                "segment_id" in e and e.get("role", "original") == "original" and not _comm_seg(e)
                for e in sup["evidence"]):
            add("error", where, "primary_text layer cites only a translation — quote the original language, "
                                "or label the element with layer `translation`")
        if not sup["evidence"] and layer not in ("curator", "model_inference") and status != "undetermined":
            add("error", where, "no evidence given")
        if quotes_ok and sup["evidence"]:
            pass

    # reading rules
    rd = claim["reading"]
    comm_segs = [sid for sid in claim["segment_ids"] if kb.is_commentary_segment(sid)]
    if rd["basis"] == "commentary_work":
        if not comm_segs:
            add("error", "reading", "basis commentary_work but none of the claim's segments belongs to a commentary work")
        interp = {kb.work_of(sid).get("interpreter") for sid in comm_segs} - {None}
        comms = {kb.registry.get(i, {}).get("community") for i in interp}
        if rd["community"] not in comms:
            add("error", "reading", f"reading.community {rd['community']} is not the community of the work's interpreter {sorted(interp)}")
    elif comm_segs and rd["basis"] == "primary_text":
        add("error", "reading", "claim rests on a commentary/catechism work — use basis commentary_work with its community")
    if rd["basis"] == "interpretation":
        if not rd["interpretation_ids"]:
            add("error", "reading", "interpretation-based reading lists no interpretations")
        comms = {kb.community_of(i) for i in rd["interpretation_ids"]}
        if None in comms:
            add("error", "reading", "reading cites an unknown interpretation")
        if len(comms - {None}) > 1:
            add("error", "reading", f"one claim mixes interpretive communities {sorted(c for c in comms if c)} — split it")
        if rd["community"] not in comms:
            add("error", "reading", f"reading.community {rd['community']} does not match its interpretations")
    if rd["community"] is not None:
        ent = kb.registry.get(rd["community"])
        if not ent or ent["kind"] != "interpretive_community":
            kind = ent["kind"] if ent else "unknown"
            add("error", "reading", f"community must be an interpretive_community (got {kind})")
    trad = kb.registry.get(claim["tradition"])
    if not trad or trad["kind"] != "tradition":
        add("error", "tradition", "tradition must reference an entity of kind `tradition`")
    for sid in claim["segment_ids"]:
        if sid not in kb.segments:
            add("error", "segment_ids", f"unknown segment {sid}")
    for alt in claim.get("alternatives", []):
        other = kb.claims.get(alt)
        if not other:
            add("error", "alternatives", f"unknown alternative {alt}")
        elif claim["id"] not in other.get("alternatives", []):
            add("warning", "alternatives", f"alternative link to {alt} is not reciprocal")
    if claim["interpretation_status"] == "contested" and not claim.get("alternatives"):
        add("warning", "interpretation_status", "contested claim without linked alternative readings")
    return issues


# ----------------------------------------------------------------- relations
def check_relation(kb: KB, rel: dict) -> list[dict]:
    issues = []
    for side in ("a", "b"):
        if rel[side] not in kb.claims:
            issues.append({"level": "error", "where": side, "message": f"unknown claim {rel[side]}"})
    if rel.get("schema_version") == 2:
        return issues + _check_relation_v2(kb, rel)
    a = rel["assessment"]
    if a is None:
        return issues
    if a["type"] != "undetermined":
        if not a["evidence"]:
            issues.append({"level": "error", "where": "assessment", "message": "typed relation without evidence"})
        for ev in a["evidence"]:
            ok, how = _check_evidence(kb, ev)
            if not ok:
                issues.append({"level": "error", "where": "assessment", "message": f"quote not verbatim ({how})"})
    if rel["a"] in kb.claims and rel["b"] in kb.claims:
        if kb.claims[rel["a"]]["tradition"] == kb.claims[rel["b"]]["tradition"]:
            issues.append({"level": "info", "where": "relation", "message": "intra-tradition comparison"})
    ic = rel.get("independent_check")
    if ic and ic.get("verdict_type") and ic["verdict_type"] != a["type"]:
        issues.append({"level": "warning", "where": "independent_check",
                       "message": f"independent check says {ic['verdict_type']}, assessment says {a['type']}"})
    return issues


def _rel_evidence(rel: dict):
    """(where, evidence) for every quote in a v2 relation's current assessment."""
    cur = rel.get("current") or {}
    for e in cur.get("evidence", []):
        yield "evidence", e
    for k, d in (cur.get("dimensions") or {}).items():
        for e in d.get("evidence", []):
            yield f"dimensions.{k}", e
    rd = cur.get("reading") or {}
    for part in ("shared_content", "surface_similarities", "cannot_claim", "differences"):
        for i, item in enumerate(rd.get(part, [])):
            for e in item.get("evidence", []):
                yield f"reading.{part}[{i}]", e


def _check_relation_v2(kb: KB, rel: dict) -> list[dict]:
    from . import relations as R
    issues = [{"level": lvl, "where": "relation", "message": m} for lvl, m in R.check_v2(rel)]
    cur = rel.get("current")
    if not cur:
        return issues
    sides = {"a": rel["a"], "b": rel["b"]}
    for where, ev in _rel_evidence(rel):
        ok, how = _check_evidence(kb, ev)
        if not ok:
            issues.append({"level": "error", "where": where, "message": f"quote not verbatim ({how}): {ev['quote'][:40]}"})
        side = ev.get("side")
        if side in sides and ok and sides[side] in kb.claims:
            own = set(kb.claims[sides[side]]["segment_ids"])
            segs = {ev["segment_id"]} if "segment_id" in ev else \
                set(kb.interpretations.get(ev.get("interpretation_id"), {}).get("segment_ids", []))
            if not segs & own:
                issues.append({"level": "error", "where": where,
                               "message": f"evidence marked side {side} does not come from that claim's passage"})
    shown = {cur["summary"]["label"]} | {c["label"] for c in cur["summary"].get("candidates", [])
                                          if cur["summary"]["status"] == "contested"}
    if shown - {None, "not_assessed", "insufficient_evidence", "not_comparable"} and not cur["evidence"]:
        issues.append({"level": "error", "where": "current", "message": "assessed relation without evidence"})
    if rel["a"] in kb.claims and rel["b"] in kb.claims:
        if kb.claims[rel["a"]]["tradition"] == kb.claims[rel["b"]]["tradition"]:
            issues.append({"level": "info", "where": "relation", "message": "intra-tradition comparison"})
    return issues


def check_topic(kb: KB, topic: dict) -> list[dict]:
    """Every member must exist and cite a fragment of one of its own evidence quotes."""
    issues = []
    seen = set()
    for m in topic["members"]:
        c = kb.claims.get(m["claim_id"])
        if c is None:
            issues.append({"level": "error", "where": m["claim_id"], "message": "unknown claim"})
            continue
        if m["claim_id"] in seen:
            issues.append({"level": "error", "where": m["claim_id"], "message": "listed twice"})
        seen.add(m["claim_id"])
        quotes = [ev["quote"] for _, e in _elements(c) for ev in e["support"]["evidence"]]
        if not any(m["quote"] in q for q in quotes):
            issues.append({"level": "error", "where": m["claim_id"],
                           "message": f"topic quote is not part of the claim's evidence: {m['quote'][:30]}"})
    return issues


def relation_label(rel: dict) -> str | None:
    """v2 summary label (None when contested)."""
    from . import relations as R
    return R.label(rel)


def relation_display_type(rel: dict) -> str:
    """v1-compatible type. Unassessed relations are ALWAYS shown as undetermined (never overlap);
    v2 labels without a v1 counterpart, and contested relations, also map to undetermined."""
    if rel.get("schema_version") == 2:
        from . import relations as R
        return R.legacy_type(rel)
    return rel["assessment"]["type"] if rel.get("assessment") else "undetermined"


# ---------------------------------------------------------------- candidates
def check_candidates(kb: KB, cands: dict, unit: dict) -> dict:
    """Annotate model candidates with mechanical quote checks (does not modify them)."""
    refs = unit["refs"]
    out = []
    for c in cands.get("candidates", []):
        checks = []
        els = [("principle", c["principle"])] + \
              [(f"{k}[{i}]", e) for k in ("justifications", "claimed_consequences", "exceptions", "assumptions")
               for i, e in enumerate(c[k])]
        for where, el in els:
            for ev in el["support"]["evidence"]:
                text = refs.get(ev["source_ref"])
                ok = text is not None and contains_verbatim(text, ev["quote"])
                checks.append({"where": where, "source_ref": ev["source_ref"], "quote": ev["quote"],
                               "verbatim": ok, "unknown_ref": text is None})
            if el["support"]["status"] == "explicit" and el["support"]["layer"] != "primary_text":
                checks.append({"where": where, "rule": "explicit-only-primary", "verbatim": False})
        n = len([x for x in checks if "quote" in x])
        good = len([x for x in checks if x.get("verbatim") and "quote" in x])
        out.append({"candidate_id": c["candidate_id"], "quotes": n, "verbatim": good,
                    "failures": [x for x in checks if not x.get("verbatim")]})
    return {"unit_id": cands.get("unit_id"), "checked_at": now_iso(), "candidates": out}


# --------------------------------------------------------------------- main
def build_report(kb: KB) -> dict:
    rep = {"generated_at": now_iso(), "interpretations": {}, "claims": {}, "relations": {}}
    for iid, it in kb.interpretations.items():
        rep["interpretations"][iid] = check_interpretation(kb, it)
    for cid, c in kb.claims.items():
        rep["claims"][cid] = check_claim(kb, c)
    for rid, r in kb.relations.items():
        rep["relations"][rid] = check_relation(kb, r)
    return rep


def main() -> int:
    kb = load()
    rep = build_report(kb)
    dump_json(rep, VERIF_DIR / "report.json")
    bad_int = {k: v for k, v in rep["interpretations"].items() if v["status"] != "verified"}
    errs = [(k, i) for k, v in rep["claims"].items() for i in v if i["level"] == "error"]
    rerrs = [(k, i) for k, v in rep["relations"].items() for i in v if i["level"] == "error"]
    print(f"interpretations: {len(rep['interpretations'])} ({len(bad_int)} not verified)")
    for k, v in bad_int.items():
        print(f"  {v['status']:<20} {k}")
    print(f"claims: {len(rep['claims'])} ({len(errs)} errors)")
    for k, i in errs:
        print(f"  ERROR {k} {i['where']}: {i['message']}")
    print(f"relations: {len(rep['relations'])} ({len(rerrs)} errors)")
    for k, i in rerrs:
        print(f"  ERROR {k} {i['where']}: {i['message']}")
    return 1 if (errs or rerrs or any(v["status"] == "not_found" for v in bad_int.values())) else 0
