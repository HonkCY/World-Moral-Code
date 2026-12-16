"""Apply the concept-tag completion proposals (runs/phase3/retag/<w>/<b>.json, Codex) to the revised batches.

    python3 curation/phase3/apply_retag.py [--dry-run] [work ...]

For every proposal file: each addition {claim_id, concept, stance} is added to that claim's stances[] when the claim still
exists in runs/phase3/revise/<w>/<b>.json, the concept and stance ids are valid, the claim does not already carry the concept
and stays within check3.MAX_STANCES. The revised batch is backed up once as <b>.pretag.json, rewritten, and re-checked with
check-batch; on any error it is restored. What was applied or skipped (with the reason) goes to runs/phase3/retag/<w>/<b>.applied.json.
Re-running is safe: additions already present are skipped as 'already tagged'.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cekb.check3 import MAX_STANCES, check_batch  # noqa: E402

RUNS = ROOT / "runs" / "phase3"


def main(argv: list[str]) -> None:
    dry = "--dry-run" in argv
    works = [a for a in argv if not a.startswith("--")]
    concepts = {c["id"] for c in json.loads((ROOT / "data/ontology/concepts.json").read_text())["concepts"]}
    stances = {s["id"] for s in json.loads((ROOT / "data/ontology/vocab.json").read_text())["stances"]}
    tot = {"files": 0, "applied": 0, "skipped": 0, "failed": 0}
    for prop in sorted((RUNS / "retag").glob("*/*.json")):
        if prop.name.endswith(".applied.json") or (works and prop.parent.name not in works):
            continue
        w, b = prop.parent.name, prop.stem
        rout = RUNS / "revise" / w / f"{b}.json"
        bfile = ROOT / "work/phase3/batches" / w / f"{b}.json"
        try:
            p = json.loads(prop.read_text())
            doc = json.loads(rout.read_text())
        except (OSError, ValueError):
            continue
        tot["files"] += 1
        claims = {c["id"]: c for c in doc["claims"]}
        applied, skipped = [], []
        for a in p.get("additions", []):
            cid, con, st = a.get("claim_id"), a.get("concept"), a.get("stance")
            c = claims.get(cid)
            why = ("claim gone" if c is None else "unknown concept" if con not in concepts else
                   "unknown stance" if st not in stances else
                   "already tagged" if any(s.get("concept") == con for s in c["stances"]) else
                   "stance cap" if len(c["stances"]) >= MAX_STANCES else None)
            if why:
                skipped.append({**a, "reason": why})
                continue
            c["stances"].append({"concept": con, "stance": st})
            applied.append(a)
        if applied and not dry:
            bf = json.loads(bfile.read_text())
            errs = check_batch(doc, bf)[0]
            if errs:
                tot["failed"] += 1
                skipped += [{**a, "reason": "check-batch: " + errs[0][:120]} for a in applied]
                applied = []
            else:
                backup = RUNS / "revise" / w / f"{b}.pretag.json"
                if not backup.exists():
                    backup.write_bytes(rout.read_bytes())
                rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        apf = prop.parent / f"{b}.applied.json"
        if not dry:
            rec_applied, rec_skipped = applied, skipped
            if apf.exists():  # a re-run (e.g. after a later revision replaced the batch): keep the earlier record
                prev = json.loads(apf.read_text())
                key = lambda a: (a.get("claim_id"), a.get("concept"))
                seen = {key(a) for a in prev.get("applied", [])}
                rec_applied = prev.get("applied", []) + [a for a in applied if key(a) not in seen]
                rec_skipped = [s for s in skipped if not (s["reason"] == "already tagged" and key(s) in seen)]
            apf.write_text(json.dumps(
                {"batch_id": b, "proposals": str(prop.relative_to(ROOT)), "target": str(rout.relative_to(ROOT)),
                 "applied": rec_applied, "skipped": rec_skipped}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        tot["applied"] += len(applied)
        tot["skipped"] += len(skipped)
    print(json.dumps(tot), "(dry run)" if dry else "")


if __name__ == "__main__":
    main(sys.argv[1:])
