"""Helpers for analysing a concept that is too large for one analysis agent (workflows/analyze_big.js).

    python3 curation/phase3/big_concept.py parts CONCEPT [--max 800]     -> JSON list of parts (lists of works)
    python3 curation/phase3/big_concept.py check-part PARTFILE            -> OK / errors (coverage of the part's works)
    python3 curation/phase3/big_concept.py assemble PLAN OUT              -> writes the concept file from a plan + part files

A part file (runs/phase3/analysis/parts/<concept>/<i>.json):
  {"concept", "part": i, "works": [...], "model", "clusters": [{"id": "clu.<concept>.p<i>.NN", "label_zh", "norm_zh",
   "polarity", "members": [{"claim_id", "fit", "note_zh"?}], "note_zh"}], "positions": [{"system", "position_zh", ...}],
   "conflicts": [full conflict records, ids conf.<concept>.<slug>], "notes_zh"}
A plan (runs/phase3/analysis/parts/<concept>/plan.json):
  {"concept", "model", "clusters": [{"id": "clu.<concept>.NN", "label_zh", "norm_zh", "polarity", "note_zh",
   "from": ["clu.<concept>.p1.03", ...], "extra_members": [...]?}], "comparison": {...}, "conflicts": [...], "notes_zh"}
assemble copies the members of every part cluster listed in "from" (each part cluster must be used exactly once) into
the final cluster, so the synthesis agent never has to retype thousands of member entries.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cekb.kb import load  # noqa: E402

PARTS = ROOT / "runs" / "phase3" / "analysis" / "parts"


def _members(kb, con):
    out = {}
    for c in kb.claims.values():
        if any(s["concept"] == con for s in c.get("stances", [])):
            seg = kb.segments.get(c["segment_ids"][0], {})
            out[c["id"]] = (c.get("system") or c["tradition"], seg.get("work", ""))
    return out


def parts(con: str, cap: int) -> list[list[str]]:
    kb = load()
    m = _members(kb, con)
    by_work = Counter(w for _, w in m.values())
    sys_of = {w: s for s, w in m.values()}
    # keep a system's works together where possible: order works by system size, then work size
    ssize = Counter(s for s, _ in m.values())
    works = sorted(by_work, key=lambda w: (-ssize[sys_of[w]], sys_of[w], -by_work[w]))
    out, cur, n = [], [], 0
    for w in works:
        if cur and n + by_work[w] > cap:
            out.append(cur); cur, n = [], 0
        cur.append(w); n += by_work[w]
    if cur:
        out.append(cur)
    return out


def check_part(path: str) -> list[str]:
    d = json.loads(Path(path).read_text())
    con, i, works = d.get("concept"), d.get("part"), set(d.get("works", []))
    kb = load()
    m = _members(kb, con)
    want = {cid for cid, (_, w) in m.items() if w in works}
    errs, got = [], set()
    for cl in d.get("clusters", []):
        if not str(cl.get("id", "")).startswith(f"clu.{con}.p{i}."):
            errs.append(f"{cl.get('id')}: part cluster ids must start with clu.{con}.p{i}.")
        for k in ("label_zh", "norm_zh", "polarity", "members"):
            if not cl.get(k):
                errs.append(f"{cl.get('id')}: {k} missing")
        for mm in cl.get("members", []):
            cid = mm.get("claim_id")
            if cid not in want:
                errs.append(f"{cl.get('id')}: {cid} is not a claim of this part with a stance on {con}")
            got.add(cid)
    miss = sorted(want - got)
    if miss:
        errs.append(f"{len(miss)} claim(s) of this part in no cluster, e.g. {miss[:5]}")
    for cf in d.get("conflicts", []):
        if not str(cf.get("id", "")).startswith(f"conf.{con}."):
            errs.append(f"{cf.get('id')}: conflict ids must start with conf.{con}.")
    return errs


def assemble(plan_path: str, out_path: str) -> list[str]:
    plan = json.loads(Path(plan_path).read_text())
    con = plan["concept"]
    pdir = Path(plan_path).parent
    pcl = {}
    for f in sorted(pdir.glob("[0-9]*.json")):
        for cl in json.loads(f.read_text()).get("clusters", []):
            pcl[cl["id"]] = cl
    errs, used = [], Counter()
    clusters = []
    for fc in plan.get("clusters", []):
        mem, seen = [], set()
        for src in fc.get("from", []):
            used[src] += 1
            if src not in pcl:
                errs.append(f"{fc.get('id')}: unknown part cluster {src}")
                continue
            for mm in pcl[src]["members"]:
                if mm["claim_id"] not in seen:
                    seen.add(mm["claim_id"]); mem.append(mm)
        for mm in fc.get("extra_members", []):
            if mm["claim_id"] not in seen:
                seen.add(mm["claim_id"]); mem.append(mm)
        clusters.append({"id": fc["id"], "concept": con, "label_zh": fc["label_zh"], "norm_zh": fc["norm_zh"],
                         "polarity": fc["polarity"], "members": mem, "note_zh": fc.get("note_zh"),
                         "by": fc.get("by") or f"agent:{plan.get('model', '')}"})
    for k in sorted(set(pcl) - set(used)):
        errs.append(f"part cluster {k} is not used in any final cluster")
    for k, n in used.items():
        if n > 1:
            errs.append(f"part cluster {k} is used {n} times")
    if errs:
        return errs
    doc = {"concept": con, "model": plan.get("model"), "clusters": clusters, "comparison": plan.get("comparison"),
           "conflicts": plan.get("conflicts", []), "notes_zh": plan.get("notes_zh"), "assembled_from": str(pdir.relative_to(ROOT)) if pdir.is_relative_to(ROOT) else str(pdir)}
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return []


def main(argv):
    cmd = argv[0]
    if cmd == "parts":
        cap = int(argv[argv.index("--max") + 1]) if "--max" in argv else 800
        print(json.dumps(parts(argv[1], cap)))
    elif cmd == "check-part":
        e = check_part(argv[1]); print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    elif cmd == "assemble":
        e = assemble(argv[1], argv[2]); print("\n".join(e) + f"\n{len(e)} error(s)" if e else f"OK wrote {argv[2]}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
