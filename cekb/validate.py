"""Full validation: JSON Schema conformance + referential integrity + verification."""

from __future__ import annotations

import jsonschema

from . import schema
from .kb import load
from . import verify
from .verify import build_report


def collect_errors(kb) -> list[str]:
    errs: list[str] = []

    schema_bad: set[str] = set()

    def chk(obj, sch, label):
        clean = {k: v for k, v in obj.items() if not k.startswith("_")}
        for e in jsonschema.Draft202012Validator(sch).iter_errors(clean):
            errs.append(f"{label}: schema: {'/'.join(map(str, e.path))} {e.message[:160]}")
            schema_bad.add(label)

    for it in kb.interpretations.values():
        chk(it, schema.INTERPRETATION, it["id"])
        if it["interpreter"] not in kb.registry or kb.registry[it["interpreter"]]["kind"] != "interpreter":
            errs.append(f"{it['id']}: interpreter must be a registry entity of kind interpreter")
        for s in it["segment_ids"]:
            if s not in kb.segments:
                errs.append(f"{it['id']}: unknown segment {s}")
    for c in kb.claims.values():
        chk(c, schema.CLAIM, c["id"])
    for r in kb.relations.values():
        chk(r, schema.RELATION_V2 if r.get("schema_version") == 2 else schema.RELATION, r["id"])
    for t in kb.topics.values():
        chk(t, schema.TOPIC, t["id"])
        for i in verify.check_topic(kb, t):
            errs.append(f"{t['id']}: {i['where']}: {i['message']}")
    for f in kb.failures.values():
        chk(f, schema.FAILURE, f["id"])
    for e in kb.registry.values():
        if e["kind"] not in schema.ENTITY_KINDS:
            errs.append(f"registry {e['id']}: bad kind {e['kind']}")
        if e["kind"] == "interpreter":
            comm = kb.registry.get(e.get("community", ""))
            if not comm or comm["kind"] != "interpretive_community":
                errs.append(f"registry {e['id']}: interpreter.community must be an interpretive_community")
    target = kb
    if schema_bad & set(kb.relations):   # semantic checks assume schema-valid records; report, don't crash
        import copy as _copy
        target = _copy.copy(kb)          # never mutate the caller's KB (render uses it afterwards)
        target.relations = {k: v for k, v in kb.relations.items() if k not in schema_bad}
    rep = build_report(target)
    for k, v in rep["interpretations"].items():
        if v["status"] not in ("verified",):
            errs.append(f"{k}: interpretation quote {v['status']}")
    for k, issues in list(rep["claims"].items()) + list(rep["relations"].items()):
        for i in issues:
            if i["level"] == "error":
                errs.append(f"{k}: {i['where']}: {i['message']}")
    return errs


def main() -> int:
    kb = load()
    errs = collect_errors(kb)
    print(f"segments={len(kb.segments)} interpretations={len(kb.interpretations)} "
          f"claims={len(kb.claims)} relations={len(kb.relations)} failures={len(kb.failures)}")
    for e in errs:
        print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0
