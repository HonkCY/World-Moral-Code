"""Draw the stratified random sample for the independent quality audit (deterministic: fixed seed).

    python3 curation/phase3/audit_sample.py [--per-system 24] [--deep theravada=60,confucianism=60] [--group-size 10]
        [--seed N --out work/phase3/audit-sample-N.json]   (a fresh, independent sample)

Writes work/phase3/audit-sample.json ({"seed", "groups": [{"id", "claims": [...]}], "frame": {...}}) — pass its
"groups" to curation/phase3/workflows/audit.js. Only phase-3 claims are sampled (phase-1/2 claims had their own
three-round review). Within a system the sample is proportional to works, so large works do not crowd out small ones
entirely but still dominate as they do in the data.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from cekb.kb import _is_p3, load  # noqa: E402

SEED = 20261119


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-system", type=int, default=24)
    ap.add_argument("--deep", default="theravada=60,confucianism=60")
    ap.add_argument("--group-size", type=int, default=10)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out", default="work/phase3/audit-sample.json")
    a = ap.parse_args()
    deep = {k: int(v) for k, v in (x.split("=") for x in a.deep.split(",") if x)}
    kb = load()
    by_sys = defaultdict(list)
    for c in kb.claims.values():
        if _is_p3(c):
            by_sys[c.get("system") or c["tradition"]].append(c["id"])
    rng = random.Random(a.seed)
    sample, frame = [], {}
    for sysid in sorted(by_sys):
        ids = sorted(by_sys[sysid])
        n = min(len(ids), deep.get(sysid, a.per_system))
        pick = rng.sample(ids, n)
        frame[sysid] = {"population": len(ids), "sampled": n}
        sample += [(sysid, x) for x in sorted(pick)]
    groups, cur = [], []
    for sysid, cid in sample:
        if cur and (len(cur) >= a.group_size or cur[0][0] != sysid):
            groups.append(cur)
            cur = []
        cur.append((sysid, cid))
    if cur:
        groups.append(cur)
    out = {"seed": a.seed, "frame": frame,
           "groups": [{"id": f"g{i:03d}-{g[0][0]}", "claims": [c for _, c in g]} for i, g in enumerate(groups, 1)]}
    p = ROOT / a.out
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(sample)} claims in {len(groups)} groups → {p.relative_to(ROOT)}")
    for k, v in frame.items():
        print(f"  {k:<24} {v['sampled']:>4} / {v['population']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
