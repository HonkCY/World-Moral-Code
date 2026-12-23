"""Consequence-direction pass: claimed_consequences[].direction (if_followed / if_violated) pointing the wrong way.

    python3 curation/phase3/consfix.py candidates [--size 25]     -> work/phase3/consfix-groups.json
    python3 curation/phase3/consfix.py items <group>
    python3 curation/phase3/consfix.py check runs/phase3/consfix/<group>.json
    python3 curation/phase3/consfix.py apply [--dry-run]

Found by the re-audit of 2026-12-24 (both remaining majors): "人主不察社稷之利害…索國之無危亂，不可得矣" is what happens when
the norm 察公利 is VIOLATED, but was marked if_followed. Candidates: a punishment / harm / sanction marked if_followed, or a
reward / benefit / liberation marked if_violated (the latter is often right: "violating it bars liberation").
Decision file: {"group", "model", "date", "decisions": [{"claim_id", "index", "statement_zh", "old_direction",
"action": "keep"|"change", "new_direction"?, "basis_zh"}]}. apply edits runs/phase3/revise/<work>/<batch>.json (backup
<batch>.precons.json; a never-revised batch is copied from extract first), re-runs check-batch, records <group>.applied.json.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

RUNS = ROOT / "runs" / "phase3"
OUT = RUNS / "consfix"
GROUPS = ROOT / "work" / "phase3" / "consfix-groups.json"
NEGO = {"divine_punishment", "worldly_harm", "legal_penalty", "communal_sanction"}
POSO = {"supernatural_reward", "worldly_benefit", "liberation_salvation"}
DIRS = {"if_followed", "if_violated", "unspecified"}


def candidates(size: int) -> None:
    from cekb.kb import _is_p3, load
    kb = load()
    rows = defaultdict(list)
    sys_of = {}
    for c in kb.claims.values():
        if not _is_p3(c):
            continue
        seg = kb.segments.get(c["segment_ids"][0], {})
        w = seg.get("work", "")
        b = ((c.get("provenance") or {}).get("extraction") or {}).get("unit_id", "")
        sys_of[w] = c.get("system") or c["tradition"]
        for i, q in enumerate(c.get("claimed_consequences", [])):
            o, d = q.get("outcome_type"), q.get("direction")
            if (o in NEGO and d == "if_followed") or (o in POSO and d == "if_violated"):
                rows[w].append({"claim_id": c["id"], "index": i, "statement_zh": q.get("statement_zh", ""),
                                "outcome_type": o, "direction": d, "work": w, "batch": b})
    groups, cur = [], []

    def flush():
        if cur:
            groups.append({"id": f"cf{len(groups) + 1:03d}", "system": sys_of[cur[0]["work"]], "items": list(cur)})
            cur.clear()
    last = None
    for w in sorted(rows, key=lambda w: (sys_of[w], w)):
        if last is not None and sys_of[w] != last:
            flush()
        last = sys_of[w]
        for it in rows[w]:
            if len(cur) >= size:
                flush()
            cur.append(it)
    flush()
    GROUPS.write_text(json.dumps({"groups": groups}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{sum(len(g['items']) for g in groups)} consequences in {len(groups)} groups -> {GROUPS.relative_to(ROOT)}")


def _groups() -> dict:
    return {g["id"]: g for g in json.loads(GROUPS.read_text(encoding="utf-8"))["groups"]}


def check(path: str) -> list[str]:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    g = _groups().get(d.get("group"))
    if not g:
        return [f"unknown group {d.get('group')}"]
    want = {(i["claim_id"], i["index"]): i["direction"] for i in g["items"]}
    errs, seen = [], set()
    for k in ("group", "model", "date", "decisions"):
        if k not in d:
            errs.append(f"missing key {k}")
    for x in d.get("decisions", []):
        key = (x.get("claim_id"), x.get("index"))
        if key not in want:
            errs.append(f"{key}: not an item of this group"); continue
        if key in seen:
            errs.append(f"{key}: decided twice")
        seen.add(key)
        if x.get("old_direction") != want[key]:
            errs.append(f"{key}: old_direction should be {want[key]}")
        if x.get("action") not in ("keep", "change"):
            errs.append(f"{key}: action must be keep or change")
        if x.get("action") == "change" and (x.get("new_direction") not in DIRS or x.get("new_direction") == want[key]):
            errs.append(f"{key}: new_direction must be another of {sorted(DIRS)}")
        if not (x.get("basis_zh") or "").strip():
            errs.append(f"{key}: basis_zh missing")
    miss = [k for k in want if k not in seen]
    if miss:
        errs.append(f"{len(miss)} item(s) without a decision, e.g. {miss[:3]}")
    return errs


def apply(dry: bool) -> None:
    from cekb.check3 import check_batch
    groups = _groups()
    tot = Counter()
    for p in sorted(OUT.glob("cf*.json")):
        if p.name.endswith(".applied.json"):
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        if check(str(p)):
            tot["invalid files"] += 1; continue
        g = groups[d["group"]]
        meta = {(i["claim_id"], i["index"]): i for i in g["items"]}
        by_batch = defaultdict(list)
        for x in d["decisions"]:
            if x["action"] == "change":
                by_batch[(meta[(x["claim_id"], x["index"])]["work"], meta[(x["claim_id"], x["index"])]["batch"])].append(x)
            else:
                tot["kept"] += 1
        applied, skipped = [], []
        for (w, b), xs in by_batch.items():
            rout = RUNS / "revise" / w / f"{b}.json"
            src = rout if rout.exists() else RUNS / "extract" / w / f"{b}.json"
            doc = json.loads(src.read_text(encoding="utf-8"))
            claims = {c["id"]: c for c in doc["claims"]}
            done = []
            for x in xs:
                cs = (claims.get(x["claim_id"]) or {}).get("claimed_consequences", [])
                stmt = meta[(x["claim_id"], x["index"])]["statement_zh"]
                q = cs[x["index"]] if x["index"] < len(cs) and cs[x["index"]].get("statement_zh") == stmt else \
                    next((q for q in cs if q.get("statement_zh") == stmt), None)
                if q is None:
                    skipped.append({**x, "reason": "consequence gone"}); continue
                if q.get("direction") == x["new_direction"]:
                    skipped.append({**x, "reason": "already changed"}); continue
                if q.get("direction") != x["old_direction"]:
                    skipped.append({**x, "reason": f"direction is now {q.get('direction')}"}); continue
                q["direction"] = x["new_direction"]
                done.append(x)
            if not done or dry:
                applied += done; continue
            bf = json.loads((ROOT / "work/phase3/batches" / w / f"{b}.json").read_text(encoding="utf-8"))
            errs = check_batch(doc, bf)[0]
            if errs:
                skipped += [{**x, "reason": "check-batch: " + errs[0][:120]} for x in done]; continue
            backup = rout.with_name(f"{b}.precons.json")
            if not backup.exists():
                backup.write_bytes(src.read_bytes())
            rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            applied += done
        tot["changed"] += len(applied); tot["skipped"] += len(skipped)
        if not dry:   # a re-run keeps the earlier record; changes already in place count as applied
            apf = p.with_name(f"{d['group']}.applied.json")
            prev = json.loads(apf.read_text(encoding="utf-8")) if apf.exists() else {"applied": []}
            key = lambda x: (x["claim_id"], x["index"])
            rec = prev["applied"] + [x for x in applied if key(x) not in {key(y) for y in prev["applied"]}]
            rec += [{k: v for k, v in s.items() if k != "reason"} for s in skipped
                    if s["reason"] == "already changed" and key(s) not in {key(y) for y in rec}]
            apf.write_text(json.dumps({"group": d["group"], "applied": rec,
                                       "skipped": [s for s in skipped if s["reason"] != "already changed"]},
                                      ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(tot), "(dry run)" if dry else "")


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else ""
    if cmd == "candidates":
        candidates(int(argv[argv.index("--size") + 1]) if "--size" in argv else 25)
    elif cmd == "items":
        g = _groups()[argv[1]]
        print(f"{g['id']} ({g['system']}): claim_id | index | outcome_type | current direction | statement_zh")
        print("\n".join(f"{i['claim_id']} | {i['index']} | {i['outcome_type']} | {i['direction']} | {i['statement_zh']}" for i in g["items"]))
    elif cmd == "check":
        e = check(argv[1]); print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    elif cmd == "apply":
        apply("--dry-run" in argv)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
