"""Merge phase-3 batch outputs into the knowledge base (deterministic, re-runnable).

    python3 curation/phase3/merge.py [work ...]

For every batch listed in work/phase3/batches/manifest.json:
  * take runs/phase3/revise/<work>/<batch>.json if it exists and passes check-batch,
    otherwise runs/phase3/extract/<work>/<batch>.json if it passes;
  * record per claim how it was verified (provenance.verification) from
    runs/phase3/verify/<work>/<batch>.json and the revision's resolutions;
  * write data/claims/p3-<work>.json, data/interpretations/p3-<work>.json,
    data/screening/<work>.json.
Batches that fail the checks are listed in work/phase3/merge-report.json and NOT merged.
Raw outputs under runs/ are never modified.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from cekb.check3 import check_batch  # noqa: E402
from cekb.util import DATA, load_json  # noqa: E402

RUNS = ROOT / "runs" / "phase3"
BATCHES = ROOT / "work" / "phase3" / "batches"


def _read(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _proposal_map() -> dict:
    p = DATA / "ontology" / "proposal-map.json"
    return json.loads(p.read_text(encoding="utf-8")).get("map", {}) if p.exists() else {}


PMAP = _proposal_map()


def _remap(c: dict) -> dict:
    """Rewrite proposed:<label> stances through the consolidation map (raw outputs keep the proposal)."""
    if not PMAP or not any(st["concept"].startswith("proposed:") for st in c.get("stances", [])):
        return c
    c = dict(c)
    out, seen = [], set()
    for st in c["stances"]:
        st = dict(st)
        tgt = PMAP.get(st["concept"])
        if tgt:
            note = f"（抽取時提議的概念「{st['concept'].split(':', 1)[1]}」，整合後歸入此概念）"
            st["note_zh"] = (st.get("note_zh", "") + note) if st.get("note_zh") else note
            st["concept"] = tgt
        k = (st["concept"], st["stance"])
        if k in seen:
            continue
        seen.add(k)
        out.append(st)
    c["stances"] = out
    return c


def merge_work(wid: str, batches: list[dict], report: dict) -> dict:
    claims, interps, screening = [], [], []
    vlog: dict = {}
    stats = {"batches": len(batches), "merged": 0, "missing": 0, "failed": 0, "claims": 0}
    for b in batches:
        bid = b["batch_id"]
        bfile = _read(BATCHES / wid / f"{bid}.json")
        chosen, source = None, None
        for kind in ("revise", "extract"):
            doc = _read(RUNS / kind / wid / f"{bid}.json")
            if doc is None:
                continue
            errs, _warns, _ = check_batch(doc, bfile, strict=False)
            if errs:
                report.setdefault("failed", []).append({"batch": bid, "stage": kind, "errors": errs[:20], "n_errors": len(errs)})
                continue
            chosen, source = doc, kind
            break
        if chosen is None:
            if not (RUNS / "extract" / wid / f"{bid}.json").exists():
                stats["missing"] += 1
                report.setdefault("missing", []).append(bid)
            else:
                stats["failed"] += 1
            continue
        ver = _read(RUNS / "verify" / wid / f"{bid}.json") or {}
        res = _read(RUNS / "revise" / wid / f"{bid}.resolutions.json") or {}
        res_by = {(r.get("claim_id"), r.get("issue")): r for r in res.get("resolutions", [])}
        for vc in ver.get("claims", []):
            if vc.get("issues"):
                vlog[vc["claim_id"]] = {"verdict": vc.get("verdict"), "by": ver.get("verifier_model"),
                                        "issues": [dict(it, resolution={k: v for k, v in (res_by.get((vc["claim_id"], i)) or {}).items()
                                                                         if k in ("action", "note_zh")} or None)
                                                   for i, it in enumerate(vc["issues"])]}
        for m in ver.get("missing", []):
            vlog.setdefault("_missing", []).append(dict(m, batch=bid))
        vmodel = ver.get("verifier_model", "unknown")
        verdicts = {c.get("claim_id"): c for c in ver.get("claims", [])}
        rejected = {(r.get("claim_id"), r.get("issue")) for r in res.get("resolutions", []) if r.get("action") == "rejected"}
        for c in chosen["claims"]:
            v = verdicts.get(c["id"])
            if not ver:
                verdict = {"verdict": "not_checked"}
            elif v is None:
                verdict = {"verdict": "ok" if c["provenance"]["extraction"]["relation_to_candidates"] != "curator_added" else "revised",
                           "issues": 0}
            else:
                issues = v.get("issues", [])
                majors_rejected = [i for i, it in enumerate(issues)
                                   if it.get("severity") == "major" and (c["id"], i) in rejected]
                if not issues:
                    verdict = {"verdict": "ok", "issues": 0}
                elif majors_rejected:
                    verdict = {"verdict": "flagged", "issues": len(issues),
                               "note_zh": "驗證者提出的重大意見被修訂者以理由駁回，見處理紀錄"}
                else:
                    verdict = {"verdict": "revised" if source == "revise" else "flagged", "issues": len(issues)}
            c = _remap(dict(c))
            c["provenance"] = dict(c["provenance"])
            c["provenance"]["verification"] = {"by": f"agent:{vmodel}", "date": ver.get("date", "2026-11-19"), **verdict}
            claims.append(c)
        interps.extend(chosen["interpretations"])
        screening.extend(chosen["screening"])
        stats["merged"] += 1
    # screening records from the separate screening pass (screen-first works) for segments that
    # did not go through extraction (normative = no) or whose batch is not merged yet
    have = {r["segment_id"] for r in screening}
    sdir = RUNS / "screen" / wid
    if sdir.exists():
        for p in sorted(sdir.glob("*.json")):
            doc = _read(p)
            if not doc:
                continue
            from cekb.check3 import check_screen
            errs, _ = check_screen(doc)
            if errs:
                report.setdefault("failed_screen", []).append({"batch": doc.get("batch_id"), "errors": errs[:10]})
                continue
            for r in doc["screening"]:
                if r["segment_id"] not in have:
                    screening.append(r)
                    have.add(r["segment_id"])
    stats["screened"] = len(screening)
    stats["claims"] = len(claims)
    note = (f"Phase-3 claims for work {wid}, merged by curation/phase3/merge.py from runs/phase3/. "
            "AI-extracted and AI-verified; not human-reviewed.")
    (DATA / "claims").mkdir(exist_ok=True)
    (DATA / "interpretations").mkdir(exist_ok=True)
    (DATA / "screening").mkdir(exist_ok=True)
    if claims:
        _dump({"note": note, "claims": claims}, DATA / "claims" / f"p3-{wid}.json")
    if interps:
        _dump({"note": note, "interpretations": interps}, DATA / "interpretations" / f"p3-{wid}.json")
    if screening:
        _dump({"note": note, "work": wid, "screening": screening}, DATA / "screening" / f"{wid}.json")
    if vlog:
        (DATA / "verification3").mkdir(exist_ok=True)
        (DATA / "verification3" / f"{wid}.json").write_text(json.dumps(
            {"note": "Independent AI verification findings and how the revision agent resolved them (phase 3).",
             "work": wid, "claims": vlog}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return stats


def _dump(obj, path: Path):
    key = next(k for k in ("claims", "interpretations", "screening") if k in obj)
    with open(path, "w", encoding="utf-8") as fh:
        head = {k: v for k, v in obj.items() if k != key}
        fh.write(json.dumps(head, ensure_ascii=False)[:-1] + f', "{key}": [\n')
        fh.write(",\n".join(json.dumps(x, ensure_ascii=False) for x in obj[key]))
        fh.write("\n]}\n")


def main(argv):
    manifest = load_json(BATCHES / "manifest.json")
    smf = BATCHES.parent / "screen-batches" / "manifest.json"
    if smf.exists():
        for wid in load_json(smf):
            manifest.setdefault(wid, [])
    targets = argv or sorted(manifest)
    report = {}
    total = {}
    for wid in targets:
        st = merge_work(wid, manifest[wid], report)
        total[wid] = st
        print(f"{wid:<28} merged {st['merged']}/{st['batches']}  claims {st['claims']}  screened {st.get('screened', 0)}  missing {st['missing']}  failed {st['failed']}")
    rp = ROOT / "work" / "phase3" / "merge-report.json"
    old = _read(rp) or {}
    old.update({wid: {"stats": total[wid]} for wid in targets})
    old["_last_problems"] = report
    rp.write_text(json.dumps(old, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
