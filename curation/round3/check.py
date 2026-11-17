"""Validate a proposed round-3 revision before it is accepted.

    python3 curation/round3/check.py claim    curation/round3/claims/<id>.json
    python3 curation/round3/check.py relation curation/round3/relations/<id>.json

Prints OK, or one error per line (exit status 1). Checks: JSON Schema, every
quote verbatim at its stated location, layer/status rules, locked fields
unchanged (ids, segments, tradition, alternatives, provenance; relation
endpoints and type).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import jsonschema  # noqa: E402

from cekb import schema, verify  # noqa: E402
from cekb.kb import load  # noqa: E402

CLAIM_LOCKED = ("id", "segment_ids", "tradition", "alternatives", "provenance")
REL_LOCKED = ("id", "a", "b", "question_zh", "independent_check")


def _schema_errors(obj, sch) -> list[str]:
    return [f"schema: {'/'.join(map(str, e.path)) or '(root)'}: {e.message[:200]}"
            for e in jsonschema.Draft202012Validator(sch).iter_errors(obj)]


def check_claim(path: Path) -> list[str]:
    kb = load()
    new = {k: v for k, v in json.loads(path.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    old = kb.claims.get(new.get("id"))
    if old is None:
        return [f"unknown claim id {new.get('id')}"]
    errs = _schema_errors(new, schema.CLAIM)
    errs += [f"locked field changed: {k}" for k in CLAIM_LOCKED if new.get(k) != old.get(k)]
    if errs:
        return errs
    kb.claims[new["id"]] = new
    return [f"{i['where']}: {i['message']}" for i in verify.check_claim(kb, new) if i["level"] == "error"]


def check_relation(path: Path) -> list[str]:
    kb = load()
    new = {k: v for k, v in json.loads(path.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    old = kb.relations.get(new.get("id"))
    if old is None:
        return [f"unknown relation id {new.get('id')}"]
    errs = _schema_errors(new, schema.RELATION)
    errs += [f"locked field changed: {k}" for k in REL_LOCKED if new.get(k) != old.get(k)]
    if (new.get("assessment") or {}).get("type") != (old.get("assessment") or {}).get("type"):
        errs.append("locked field changed: assessment.type (relation types are decided by the user)")
    if errs:
        return errs
    return [i["message"] for i in verify.check_relation(kb, new) if i["level"] == "error"]


def main() -> int:
    kind, path = sys.argv[1], Path(sys.argv[2])
    errs = (check_claim if kind == "claim" else check_relation)(path)
    for e in errs:
        print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
