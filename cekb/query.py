"""Compact search over claims for analysis agents (and humans).

    python3 -m cekb q --system theravada --text "mett" --limit 20
    python3 -m cekb q --concept consumption.alcohol --fields id,system,stance,title,principle,pop,cond
    python3 -m cekb q --id clm.pli.mn41.p02.a --full

Prints one claim per line (tab-separated) or, with --full, the whole record as JSON.
Text matching is case-insensitive and ignores diacritics (mettā = metta).
"""
from __future__ import annotations

import json
import sys
import unicodedata

from .kb import load


def fold(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    return "".join(ch for ch in s if not unicodedata.combining(ch)).lower()


def claim_text(c: dict) -> str:
    parts = [c.get("title_zh", ""), c["principle"]["statement_zh"]]
    for k in ("justifications", "claimed_consequences", "exceptions", "assumptions"):
        parts += [e["statement_zh"] for e in c.get(k, [])]
    for el in [c["principle"]] + [e for k in ("justifications", "claimed_consequences", "exceptions") for e in c.get(k, [])]:
        parts += [ev.get("quote", "") for ev in el["support"]["evidence"]]
    return fold(" ".join(parts))


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="cekb q")
    ap.add_argument("--system"); ap.add_argument("--work"); ap.add_argument("--concept"); ap.add_argument("--domain")
    ap.add_argument("--stance"); ap.add_argument("--text", action="append", help="substring (repeatable, all must match)")
    ap.add_argument("--id", action="append"); ap.add_argument("--type")
    ap.add_argument("--limit", type=int, default=50); ap.add_argument("--full", action="store_true")
    ap.add_argument("--count", action="store_true", help="only print counts by system")
    ap.add_argument("--fields", default="id,system,stance,title,principle")
    a = ap.parse_args(argv)
    kb = load()
    concepts = {}
    try:
        from .util import DATA, load_json
        concepts = {c["id"]: c for c in load_json(DATA / "ontology" / "concepts.json")["concepts"]}
    except OSError:
        pass
    want_text = [fold(t) for t in (a.text or [])]
    rows = []
    for c in kb.claims.values():
        sysid = c.get("system") or c["tradition"]
        if a.id and c["id"] not in a.id:
            continue
        if a.system and sysid != a.system:
            continue
        if a.type and c["claim_type"] != a.type:
            continue
        seg = kb.segments.get(c["segment_ids"][0], {})
        if a.work and seg.get("work") != a.work:
            continue
        sts = c.get("stances", [])
        if a.concept and not any(s["concept"] == a.concept for s in sts):
            continue
        if a.domain and not any(concepts.get(s["concept"], {}).get("domain") == a.domain for s in sts):
            continue
        if a.stance and not any(s["stance"] == a.stance and (not a.concept or s["concept"] == a.concept) for s in sts):
            continue
        if want_text:
            t = claim_text(c)
            if not all(w in t for w in want_text):
                continue
        rows.append((sysid, seg, c))
    rows.sort(key=lambda r: (r[0], r[2]["id"]))
    if a.count:
        from collections import Counter
        for k, v in Counter(r[0] for r in rows).most_common():
            print(f"{k}\t{v}")
        print(f"total\t{len(rows)}")
        return 0
    for sysid, seg, c in rows[: a.limit]:
        if a.full:
            print(json.dumps({k: v for k, v in c.items() if not k.startswith("_")}, ensure_ascii=False))
            continue
        out = []
        for f in a.fields.split(","):
            if f == "id":
                out.append(c["id"])
            elif f == "system":
                out.append(sysid)
            elif f == "work":
                out.append(seg.get("work", ""))
            elif f == "segment":
                out.append(seg.get("label_zh") or seg.get("label", ""))
            elif f == "stance":
                st = [s for s in c.get("stances", []) if not a.concept or s["concept"] == a.concept]
                out.append(",".join(f"{s['stance']}:{s['concept']}" for s in st))
            elif f == "title":
                out.append(c.get("title_zh", ""))
            elif f == "principle":
                out.append(c["principle"]["statement_zh"].replace("\n", " "))
            elif f == "type":
                out.append(c["claim_type"])
            elif f == "pop":
                out.append(",".join((c.get("population") or {}).get("tags", [])))
            elif f == "cond":
                out.append((c["scope"].get("conditions_zh") or "").replace("\n", " "))
            elif f == "who":
                out.append((c["scope"].get("addressees_zh") or "").replace("\n", " "))
            elif f == "reasons":
                out.append(" | ".join(f"{j['kind']}: {j['statement_zh']}" for j in c.get("justifications", [])))
            elif f == "consequences":
                out.append(" | ".join(f"{x['outcome_type']}: {x['statement_zh']}" for x in c.get("claimed_consequences", [])))
            elif f == "exceptions":
                out.append(" | ".join(x["statement_zh"] for x in c.get("exceptions", [])))
            elif f == "quote":
                evs = c["principle"]["support"]["evidence"]
                out.append(" / ".join(f"[{e.get('segment_id', e.get('interpretation_id', ''))}|{e.get('role', '')}] {e['quote']}" for e in evs[:2]))
            elif f == "strength":
                s = c.get("strength") or {}
                out.append(f"{s.get('level', '')}:{s.get('native_label') or ''}")
        print("\t".join(out))
    if len(rows) > a.limit and not a.full:
        print(f"... {len(rows) - a.limit} more (use --limit)", file=sys.stderr)
    return 0
