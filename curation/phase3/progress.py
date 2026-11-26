"""Pipeline progress per work: batches, extracted, verified, revised (or not needed), failing checks.

    python3 curation/phase3/progress.py [--check]     (--check also runs check-batch on finished outputs)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
RUNS = ROOT / "runs" / "phase3"


def main(argv) -> int:
    man = json.loads((ROOT / "work" / "phase3" / "batches" / "manifest.json").read_text(encoding="utf-8"))
    rows, tot = [], [0, 0, 0, 0, 0]
    check = "--check" in argv
    if check:
        from cekb.check3 import check_batch
    for wid in sorted(man):
        bs = man[wid]
        if not bs:
            continue
        x = v = r = done = bad = 0
        for b in bs:
            bid = b["batch_id"]
            xp = RUNS / "extract" / wid / f"{bid}.json"
            vp = RUNS / "verify" / wid / f"{bid}.json"
            rp = RUNS / "revise" / wid / f"{bid}.json"
            x += xp.exists()
            v += vp.exists()
            r += rp.exists()
            if vp.exists():
                try:
                    vd = json.loads(vp.read_text(encoding="utf-8"))
                    clean = all(c.get("verdict") == "ok" for c in vd.get("claims", [])) and not vd.get("missing") and not vd.get("screening")
                except ValueError:
                    clean = False
                done += rp.exists() or clean
            if check and xp.exists():
                try:
                    doc = json.loads((rp if rp.exists() else xp).read_text(encoding="utf-8"))
                    bf = json.loads((ROOT / "work" / "phase3" / "batches" / wid / f"{bid}.json").read_text(encoding="utf-8"))
                    bad += bool(check_batch(doc, bf, strict=False)[0])
                except Exception:  # noqa: BLE001
                    bad += 1
        rows.append((wid, len(bs), x, v, r, done, bad))
        for i, n in enumerate((len(bs), x, v, r, done)):
            tot[i] += n
    print(f"{'work':<22} {'batches':>7} {'extract':>7} {'verify':>7} {'revise':>7} {'done':>5}" + (" bad" if check else ""))
    for wid, n, x, v, r, d, bad in rows:
        if x or v:
            print(f"{wid:<22} {n:>7} {x:>7} {v:>7} {r:>7} {d:>5}" + (f" {bad:>3}" if check else ""))
    print(f"{'TOTAL':<22} {tot[0]:>7} {tot[1]:>7} {tot[2]:>7} {tot[3]:>7} {tot[4]:>5}   ({sum(1 for r in rows if r[2] == 0)} works not started)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
