"""Summarise the independent sample audit (workflows/audit.js) into data/analysis/audit3.json for the site.

    python3 curation/phase3/audit_summary.py [--run audit2 --out data/analysis/audit3-rerun.json]

Inputs: work/phase3/audit-sample.json (the stratified sample and its frame, from audit_sample.py) and the auditor's verdicts
in runs/phase3/audit/<group>.json. Per system: counts, rates and Wilson 95 % intervals; overall: the plain sample rate and
the rate re-weighted by each system's share of phase-3 claims (the sample over-represents small systems on purpose).
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs" / "phase3" / "audit"
OUT = ROOT / "data" / "analysis" / "audit3.json"


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def main() -> int:
    global RUN, OUT
    if "--run" in sys.argv:
        RUN = ROOT / "runs" / "phase3" / sys.argv[sys.argv.index("--run") + 1]
    if "--out" in sys.argv:
        OUT = ROOT / sys.argv[sys.argv.index("--out") + 1]
    sp = sys.argv[sys.argv.index("--sample") + 1] if "--sample" in sys.argv else "work/phase3/audit-sample.json"
    sample = json.loads((ROOT / sp).read_text(encoding="utf-8"))
    frame = sample.get("frame", {})
    sys_of_group = {g["id"]: g["id"].split("-", 1)[1] for g in sample["groups"]}
    by_sys = defaultdict(Counter)
    cats = Counter()
    majors, models, dates = [], Counter(), set()
    for p in sorted(RUN.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        s = sys_of_group.get(d.get("group"), d.get("group", "").split("-", 1)[-1])
        models[d.get("auditor_model")] += 1
        dates.add(d.get("date"))
        for c in d.get("claims", []):
            v = c.get("verdict")
            by_sys[s][v] += 1
            if v in ("minor", "major"):
                cats.update(c.get("categories", []))
            if v == "major":
                majors.append({"claim_id": c["claim_id"], "system": s, "categories": c.get("categories", []),
                               "explanation_zh": c.get("explanation_zh", "")})
    systems = []
    tot = Counter()
    wsum = wmaj = wmin = 0.0
    pop_total = sum(f.get("population", 0) for f in frame.values()) or 1
    for s in sorted(by_sys):
        c = by_sys[s]
        n = sum(c.values())
        tot.update(c)
        pop = frame.get(s, {}).get("population", 0)
        lo, hi = wilson(c["major"], n)
        lo2, hi2 = wilson(c["minor"] + c["major"], n)
        systems.append({"system": s, "population": pop, "checked": n, "correct": c["correct"], "minor": c["minor"],
                        "major": c["major"], "major_rate": c["major"] / n if n else 0, "major_ci95": [lo, hi],
                        "any_error_rate": (c["minor"] + c["major"]) / n if n else 0, "any_error_ci95": [lo2, hi2]})
        if n:
            w = pop / pop_total
            wsum += w
            wmaj += w * c["major"] / n
            wmin += w * c["minor"] / n
    n = sum(tot.values())
    out = {
        "note": "Independent sample audit of phase-3 claims (curation/phase3/workflows/audit.js), summarised by "
                "curation/phase3/audit_summary.py. AI auditor, not human-reviewed.",
        "auditor_models": sorted(m for m in models if m), "dates": sorted(x for x in dates if x),
        "seed": sample.get("seed"),
        "checked": n, "correct": tot["correct"], "minor": tot["minor"], "major": tot["major"],
        "sample_major_rate": tot["major"] / n if n else 0, "sample_major_ci95": list(wilson(tot["major"], n)),
        "sample_any_error_rate": (tot["minor"] + tot["major"]) / n if n else 0,
        "weighted_major_rate": wmaj / wsum if wsum else 0, "weighted_minor_rate": wmin / wsum if wsum else 0,
        "categories": cats.most_common(), "systems": systems, "majors": majors,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"audited {n}: correct {tot['correct']}, minor {tot['minor']}, major {tot['major']}; "
          f"weighted major {out['weighted_major_rate']:.3f}, minor {out['weighted_minor_rate']:.3f} → {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
