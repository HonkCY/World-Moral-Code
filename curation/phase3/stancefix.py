"""Stance-direction pass: find and fix stances that point the wrong way (the 2026-12-23 audit's most serious error).

    python3 curation/phase3/stancefix.py candidates [--min 0.85] [--size 25] [--round N]
        [--valence work/phase3/concept-valence.json]   (concepts classified good/bad/neutral instead of usage statistics)
        -> work/phase3/stancefix-groups.json (round 1) / stancefix-groups<N>.json (later rounds skip stances already reviewed)
    python3 curation/phase3/stancefix.py items <group>
    python3 curation/phase3/stancefix.py check runs/phase3/stancefix/<group>.json
    python3 curation/phase3/stancefix.py apply [--dry-run]

The error: a text that condemns the ABSENCE or neglect of something good ("良朋勝友不交，設為一過") was tagged with the good
thing + condemn (relationships.friendship: condemn), so per-concept views read it as condemning friendship; likewise praise
of the absence of a vice tagged vice + praise. A stance must state the text's attitude toward the concept's subject itself.

candidates: every phase-3 stance whose direction is opposite to the concept's usual direction (a concept counts as
"positive" when >= --min of its require/recommend/praise/discourage/prohibit/condemn stances are positive, "negative"
likewise), plus every stance of the Daoist ledger works (where the "不 X 為過" pattern is systematic). Groups of
<= --size stances, one system per group (small works share a group).
A group's decision file (written by workflows/stancefix.js):
  {"group", "model", "date", "decisions": [{"claim_id", "concept", "old_stance", "action": "keep"|"change",
    "new_stance"?, "basis_zh"}]}
apply: changes the stance in runs/phase3/revise/<work>/<batch>.json (backup <batch>.prefix.json, written once; a batch that
was never revised is copied from runs/phase3/extract first — merge.py prefers revise/), re-runs
check-batch (restores on error) and records what was applied in runs/phase3/stancefix/<group>.applied.json. Only the
stance changes; the concept stays, so cluster membership in the concept analyses stays valid.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

RUNS = ROOT / "runs" / "phase3"
OUT = RUNS / "stancefix"
GROUPS = ROOT / "work" / "phase3" / "stancefix-groups.json"   # round 1; later rounds: stancefix-groups<N>.json


def _all_groups() -> dict:
    out = {}
    for f in sorted(GROUPS.parent.glob("stancefix-groups*.json")):
        out.update({g["id"]: g for g in json.loads(f.read_text(encoding="utf-8"))["groups"]})
    return out
POS = {"require", "recommend", "praise"}
NEG = {"discourage", "prohibit", "condemn"}
LEDGERS = {"gongguoge", "ganying", "yinzhiwen", "liaofan"}
VALENCE_FILE = [None]   # set by --valence


def _work_batch(kb, c) -> tuple[str, str]:
    seg = kb.segments.get(c["segment_ids"][0], {})
    return seg.get("work", ""), ((c.get("provenance") or {}).get("extraction") or {}).get("unit_id", "")


def candidates(minshare: float, size: int, rnd: int = 1) -> None:
    from cekb.kb import _is_p3, load
    kb = load()
    pol = defaultdict(Counter)
    for c in kb.claims.values():
        for s in c.get("stances", []):
            if s["stance"] in POS:
                pol[s["concept"]]["pos"] += 1
            elif s["stance"] in NEG:
                pol[s["concept"]]["neg"] += 1
    val = {}
    if VALENCE_FILE[0]:   # semantic valence (concept names a good / a bad / a neutral domain) instead of the usage statistics
        sem = json.loads(Path(VALENCE_FILE[0]).read_text(encoding="utf-8"))["valence"]
        pol = {}
        val = {k: {"good": "pos", "bad": "neg"}[x["v"]] for k, x in sem.items() if x["v"] in ("good", "bad")}
    for con, n in pol.items():
        tot = n["pos"] + n["neg"]
        if tot >= 20 and n["pos"] / tot >= minshare:
            val[con] = "pos"
        elif tot >= 20 and n["neg"] / tot >= minshare:
            val[con] = "neg"
    reviewed = {(i["claim_id"], i["concept"]) for g in _all_groups().values() for i in g["items"]} if rnd > 1 else set()
    out = GROUPS if rnd == 1 else GROUPS.with_name(f"stancefix-groups{rnd}.json")
    prefix = "sf" if rnd == 1 else f"s{rnd}"
    by_work = defaultdict(list)
    sys_of = {}
    for c in kb.claims.values():
        if not _is_p3(c):
            continue
        w, b = _work_batch(kb, c)
        sys_of[w] = c.get("system") or c["tradition"]
        for s in c.get("stances", []):
            v, st = val.get(s["concept"]), s["stance"]
            odd = (v == "pos" and st in NEG) or (v == "neg" and st in POS)
            if (c["id"], s["concept"]) in reviewed:
                continue
            if odd or (w in LEDGERS and rnd == 1):
                by_work[w].append({"claim_id": c["id"], "concept": s["concept"], "stance": st, "work": w, "batch": b,
                                   "why": "opposite to the concept's usual direction" if odd else "ledger text"})
    # pack works of one system together (a group may hold several small works); never split a claim's stances
    groups, cur = [], []
    def flush():
        if cur:
            groups.append({"id": f"{prefix}{len(groups) + 1:03d}", "system": sys_of[cur[0]["work"]],
                           "works": sorted({i["work"] for i in cur}), "items": list(cur)})
            cur.clear()
    last_sys = None
    for w in sorted(by_work, key=lambda w: (sys_of[w], w)):
        if last_sys is not None and sys_of[w] != last_sys:
            flush()
        last_sys = sys_of[w]
        for it in sorted(by_work[w], key=lambda x: (x["batch"], x["claim_id"], x["concept"])):
            if len(cur) >= size and cur[-1]["claim_id"] != it["claim_id"]:
                flush()
            cur.append(it)
    flush()
    out.write_text(json.dumps({"round": rnd, "min_share": minshare, "valence": val, "groups": groups}, ensure_ascii=False, indent=1)
                      + "\n", encoding="utf-8")
    n = sum(len(g["items"]) for g in groups)
    print(f"{n} stances in {len({i['claim_id'] for g in groups for i in g['items']})} claims, {len(groups)} groups "
          f"({len(val)} concepts with a clear direction) -> {out.relative_to(ROOT)}")


def check(path: str) -> list[str]:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    groups = _all_groups()
    stances = {s["id"] for s in json.loads((ROOT / "data/ontology/vocab.json").read_text())["stances"]}
    g = groups.get(d.get("group"))
    if not g:
        return [f"unknown group {d.get('group')}"]
    want = {(i["claim_id"], i["concept"]): i["stance"] for i in g["items"]}
    errs, seen = [], set()
    for k in ("group", "model", "date", "decisions"):
        if k not in d:
            errs.append(f"missing key {k}")
    for x in d.get("decisions", []):
        key = (x.get("claim_id"), x.get("concept"))
        if key not in want:
            errs.append(f"{key}: not an item of this group")
            continue
        if key in seen:
            errs.append(f"{key}: decided twice")
        seen.add(key)
        if x.get("old_stance") != want[key]:
            errs.append(f"{key}: old_stance should be {want[key]}")
        if x.get("action") not in ("keep", "change"):
            errs.append(f"{key}: action must be keep or change")
        if x.get("action") == "change":
            ns = x.get("new_stance")
            if ns not in stances:
                errs.append(f"{key}: new_stance {ns!r} is not a stance id")
            elif ns == want[key]:
                errs.append(f"{key}: new_stance equals the old one (use keep)")
        if not (x.get("basis_zh") or "").strip():
            errs.append(f"{key}: basis_zh missing")
    miss = [k for k in want if k not in seen]
    if miss:
        errs.append(f"{len(miss)} item(s) without a decision, e.g. {miss[:3]}")
    return errs


def apply(dry: bool) -> None:
    from cekb.check3 import check_batch
    groups = _all_groups()
    tot = Counter()
    for p in sorted(OUT.glob("*.json")):
        if p.name.endswith(".applied.json"):
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        if check(str(p)):
            tot["invalid files"] += 1
            continue
        g = groups[d["group"]]
        batch_of = {(i["claim_id"], i["concept"]): i["batch"] for i in g["items"]}
        changes = defaultdict(list)
        for x in d["decisions"]:
            if x["action"] == "change":
                changes[batch_of[(x["claim_id"], x["concept"])]].append(x)
            else:
                tot["kept"] += 1
        applied, skipped = [], []
        work_of = {i["batch"]: i["work"] for i in g["items"]}
        for b, xs in changes.items():
            w = work_of[b]
            rout = RUNS / "revise" / w / f"{b}.json"
            src = rout if rout.exists() else RUNS / "extract" / w / f"{b}.json"   # batch never revised: start from extract
            doc = json.loads(src.read_text(encoding="utf-8"))
            claims = {c["id"]: c for c in doc["claims"]}
            done = []
            for x in xs:
                c = claims.get(x["claim_id"])
                s = next((s for s in (c or {}).get("stances", []) if s["concept"] == x["concept"]), None)
                if s is None:
                    skipped.append({**x, "reason": "claim or stance gone"}); continue
                if s["stance"] == x["new_stance"]:
                    skipped.append({**x, "reason": "already changed"}); continue
                if s["stance"] != x["old_stance"]:
                    skipped.append({**x, "reason": f"stance is now {s['stance']}"}); continue
                s["stance"] = x["new_stance"]
                done.append(x)
            if not done or dry:
                applied += done
                continue
            bf = json.loads((ROOT / "work/phase3/batches" / w / f"{b}.json").read_text(encoding="utf-8"))
            errs = check_batch(doc, bf)[0]
            if errs:
                skipped += [{**x, "reason": "check-batch: " + errs[0][:120]} for x in done]
                continue
            backup = rout.with_name(f"{b}.prefix.json")
            if not backup.exists():
                backup.write_bytes(src.read_bytes())
            rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            applied += done
        tot["changed"] += len(applied)
        tot["skipped"] += len(skipped)
        if not dry:
            apf = p.with_name(f"{d['group']}.applied.json")
            prev = json.loads(apf.read_text(encoding="utf-8")) if apf.exists() else {"applied": [], "skipped": []}
            key = lambda x: (x["claim_id"], x["concept"])
            seen = {key(x) for x in prev["applied"]}
            apf.write_text(json.dumps({"group": d["group"], "applied": prev["applied"] + [x for x in applied if key(x) not in seen],
                                       "skipped": [s for s in skipped if not (s["reason"] == "already changed" and key(s) in seen)]},
                                      ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(tot), "(dry run)" if dry else "")


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else ""
    if cmd == "candidates":
        mins = float(argv[argv.index("--min") + 1]) if "--min" in argv else 0.85
        size = int(argv[argv.index("--size") + 1]) if "--size" in argv else 25
        rnd = int(argv[argv.index("--round") + 1]) if "--round" in argv else 1
        if "--valence" in argv:
            VALENCE_FILE[0] = argv[argv.index("--valence") + 1]
        candidates(mins, size, rnd)
    elif cmd == "items":   # the items of one group, for the reviewing agent
        g = _all_groups()[argv[1]]
        print(f"{g['id']} ({g['system']}): claim_id | concept | current stance")
        print("\n".join(f"{i['claim_id']} | {i['concept']} | {i['stance']}" for i in g["items"]))
    elif cmd == "check":
        e = check(argv[1])
        print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    elif cmd == "apply":
        apply("--dry-run" in argv)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
