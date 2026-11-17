"""Relation file migration v1 -> v2 (see docs/relation-taxonomy.md section 5).

Idempotent: v2 records pass through unchanged. Old assessments are moved into
`history` verbatim, never edited or dropped.
"""

from __future__ import annotations

import json
from pathlib import Path

from .relations import migrate_v1
from .util import DATA, dump_json, now_iso


def migrate_file(obj: dict, date: str) -> dict:
    out = dict(obj)
    out["relations"] = [migrate_v1(r, date) for r in obj["relations"]]
    out["schema_version"] = 2
    return out


def main(path: str | None, out: str | None) -> int:
    src = Path(path) if path else DATA / "relations.json"
    obj = json.loads(src.read_text(encoding="utf-8"))
    new = migrate_file(obj, now_iso()[:10])
    changed = sum(1 for a, b in zip(obj["relations"], new["relations"]) if a is not b and a.get("schema_version") != 2)
    if out:
        dump_json(new, Path(out))
        print(f"wrote {out}: {len(new['relations'])} relations, {changed} migrated from v1")
    else:
        print(f"{src}: {len(new['relations'])} relations, {changed} would be migrated (use --out to write)")
    return 0
