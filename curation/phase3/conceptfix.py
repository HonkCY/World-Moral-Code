"""Concept-choice pass: review the secondary concepts added by the 2026-12-11 tag-completion pass.

    python3 curation/phase3/conceptfix.py candidates [--size 80]   -> work/phase3/conceptfix-groups.json   (round 1, cc*)
    python3 curation/phase3/conceptfix.py candidates --round 2      -> work/phase3/conceptfix-groups2.json  (round 2, cd*)
    python3 curation/phase3/conceptfix.py items <group>
    python3 curation/phase3/conceptfix.py check runs/phase3/conceptfix/<group>.json
    python3 curation/phase3/conceptfix.py apply [--dry-run]
    python3 curation/phase3/conceptfix.py prune [--dry-run]       (after merge.py: update the concept analyses)
    python3 curation/phase3/conceptfix.py place-todo | place-items <concept> | place-apply <file>   (round-2 replacements)
    python3 curation/phase3/conceptfix.py touch-todo | touch-items <concept> | touch-apply <file>   (comparison texts)
    python3 curation/phase3/conceptfix.py summary                 -> data/analysis/conceptfix.json (site)

Round 1 (workflows/conceptfix.js): every stance added by the tag-completion pass — keep / remove / restance.
Round 2 (workflows/conceptfix2.js): ORIGINAL stances picked by heuristics — a stance id that sits oddly with the claim type
(MISMATCH: e.g. virtue_or_character + require / define, voluntary_commitment + require), a concept an earlier reviewer
doubted (stancefix-concept-doubts.json, round-1 orig_doubts), a concept tagged twice — keep / restance / remove / replace.
A replace puts the claim on another concept: place-todo lists them, workflows/conceptplace.js places each into that
concept's clusters (and comparison position), place-apply checks and writes runs/phase3/analysis/update/<concept>.json.

Why: the independent audits of 2026-12-24 found the CHOICE of concept to be the largest remaining error class (74 of 119
minor findings on the fresh sample): a stance on a concept the claim does not itself talk about ("概念硬套"; the concept
appears only in a reason, an example, the narrative setting, or is an inference). Of the stances on audited claims, those
added by the tag-completion pass (apply_retag.py, 42,683 still in the KB) were named in such findings 5.6 times as often as
the original ones (63/232 vs 24/494), and the issue rate grows with the number of stances (1: 7 %, 2: 18 %, 3: 25 %,
4: 71 % of claims). So every added stance is reviewed: keep / remove / restance.

Decision file (workflows/conceptfix.js): {"group", "model", "date", "decisions": [{"claim_id", "concept",
"action": "keep"|"remove"|"restance", "new_stance"?, "basis_zh"? (remove/restance)}], "orig_doubts"?: [{"claim_id",
"concept", "doubt_zh"}]}. apply edits runs/phase3/revise/<work>/<batch>.json (backup <batch>.preconcept.json; a never-revised
batch is copied from extract first), re-runs check-batch, records <group>.applied.json.
prune: a removed stance leaves the claim in that concept's clusters / comparison / conflicts. For every concept analysis
(the file merge_analysis.py would choose) it drops members that no longer carry the concept and what becomes empty
(clusters, comparison positions, agreements across < 2 systems, conflicts without two sides, references to dropped
records), and writes runs/phase3/analysis/update/<concept>.json, which merge_analysis.py prefers. Report:
work/phase3/conceptfix-prune.json (per concept: removed members, dropped records, share of members removed).
"""
from __future__ import annotations

import copy
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

RUNS = ROOT / "runs" / "phase3"
OUT = RUNS / "conceptfix"
GROUPS = ROOT / "work" / "phase3" / "conceptfix-groups.json"
ANA = RUNS / "analysis"
ACTIONS = {"keep", "remove", "restance", "replace"}   # replace: round 2 only


def _concepts() -> set:
    return {c["id"] for c in json.loads((ROOT / "data/ontology/concepts.json").read_text(encoding="utf-8"))["concepts"]}


def _stances() -> set:
    return {s["id"] for s in json.loads((ROOT / "data/ontology/vocab.json").read_text(encoding="utf-8"))["stances"]}


def _retag() -> dict:
    out = {}
    for p in (RUNS / "retag").glob("*/*.applied.json"):
        for x in json.loads(p.read_text(encoding="utf-8")).get("applied", []):
            out[(x["claim_id"], x["concept"])] = x
    return out


def _work_batch(kb, c) -> tuple[str, str]:
    seg = kb.segments.get(c["segment_ids"][0], {})
    return seg.get("work", ""), ((c.get("provenance") or {}).get("extraction") or {}).get("unit_id", "")


def _make_groups(rows, sys_of, size: int, prefix: str) -> list:
    groups, cur = [], []

    def flush():
        if cur:
            groups.append({"id": f"{prefix}{len(groups) + 1:04d}", "system": sys_of[cur[0]["work"]], "items": list(cur)})
            cur.clear()
    last = None
    for w in sorted(rows, key=lambda w: (sys_of[w], w)):
        if last is not None and sys_of[w] != last:
            flush()
        last = sys_of[w]
        for it in sorted(rows[w], key=lambda i: i["claim_id"]):
            if len(cur) >= size:
                flush()
            cur.append(it)
    flush()
    return groups


def candidates(size: int) -> None:
    from cekb.kb import _is_p3, load
    kb = load()
    rt = _retag()
    rows, sys_of = defaultdict(list), {}
    for c in kb.claims.values():
        if not _is_p3(c):
            continue
        add = [{"concept": s["concept"], "stance": s["stance"]} for s in c["stances"] if (c["id"], s["concept"]) in rt]
        if not add:
            continue
        w, b = _work_batch(kb, c)
        sys_of[w] = c.get("system") or c["tradition"]
        rows[w].append({"claim_id": c["id"], "work": w, "batch": b, "added": add})
    groups = _make_groups(rows, sys_of, size, "cc")
    GROUPS.write_text(json.dumps({"groups": groups}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    n = sum(len(i["added"]) for g in groups for i in g["items"])
    print(f"{sum(len(g['items']) for g in groups)} claims, {n} added stances in {len(groups)} groups -> "
          f"{GROUPS.relative_to(ROOT)}")


def _groups() -> dict:
    out = {}
    for f in sorted(GROUPS.parent.glob("conceptfix-groups*.json")):
        out.update({g["id"]: g for g in json.loads(f.read_text(encoding="utf-8"))["groups"]})
    return out


ALL_ST = {"require", "recommend", "permit", "praise", "discourage", "prohibit", "condemn", "exempt", "rank", "define"}
MISMATCH = {   # round 2: an original stance whose id sits oddly with the claim type (the audit's stance-type findings)
    "virtue_or_character": {"require", "recommend", "prohibit", "define", "permit", "exempt"},
    "other": {"require", "prohibit", "define"},
    "ideal_or_exhortation": {"require", "prohibit", "define", "permit"},
    "voluntary_commitment": {"require", "prohibit"},
    "action_obligation": ALL_ST - {"require", "recommend"},
    "recommendation": ALL_ST - {"recommend", "discourage"},
    "value_ranking": ALL_ST - {"rank"},
    "permission": ALL_ST - {"permit", "exempt"},
}


def candidates2(size: int) -> None:
    """Round 2: ORIGINAL stances (not added by the tag-completion pass) that a reviewer doubted (stancefix concept doubts,
    round-1 orig_doubts), that sit oddly with the claim type (MISMATCH), or that repeat a concept already on the claim."""
    from cekb.kb import _is_p3, load
    kb = load()
    rt = _retag()
    doubt = defaultdict(list)
    for x in json.loads((ROOT / "work/phase3/stancefix-concept-doubts.json").read_text(encoding="utf-8"))["items"]:
        doubt[(x["claim_id"], x["concept"])].append(x["concept_doubt_zh"])
    for p in sorted(OUT.glob("cc*.json")):
        if not p.name.endswith(".applied.json"):
            for o in json.loads(p.read_text(encoding="utf-8")).get("orig_doubts", []) or []:
                doubt[(o.get("claim_id"), o.get("concept"))].append(o.get("doubt_zh", ""))
    rows, sys_of = defaultdict(list), {}
    for c in kb.claims.values():
        if not _is_p3(c):
            continue
        dec, seen = [], set()
        for s in c["stances"]:
            con = s["concept"]
            if (c["id"], con) in rt or con.startswith("proposed:"):
                seen.add(con); continue
            why = []
            if con in seen:
                why.append("同一概念在本筆已有另一個立場")
            if s["stance"] in MISMATCH.get(c["claim_type"], ()):
                why.append(f"主張類型 {c['claim_type']} 配 {s['stance']}")
            why += [f"先前審查者質疑概念：{d}" for d in doubt.get((c["id"], con), []) if d]
            seen.add(con)
            if why and con not in {d["concept"] for d in dec}:
                dec.append({"concept": con, "stance": s["stance"], "why": "；".join(why)})
        if dec:
            w, b = _work_batch(kb, c)
            sys_of[w] = c.get("system") or c["tradition"]
            rows[w].append({"claim_id": c["id"], "work": w, "batch": b, "added": dec})
    groups = _make_groups(rows, sys_of, size, "cd")
    f = GROUPS.with_name("conceptfix-groups2.json")
    f.write_text(json.dumps({"groups": groups}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    n = sum(len(i["added"]) for g in groups for i in g["items"])
    print(f"{sum(len(g['items']) for g in groups)} claims, {n} stances in {len(groups)} groups -> {f.relative_to(ROOT)}")


def _concept_notes() -> dict:
    """id -> 'label：definition' (+ ' ▸ boundary note') from prompts/v3/ontology-list.md."""
    notes, cur = {}, None
    for line in (ROOT / "prompts/v3/ontology-list.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"- `([a-z_]+\.[a-z0-9_]+)` (.*)", line)
        if m:
            cur = m.group(1)
            notes[cur] = m.group(2).strip()
        elif cur and line.startswith("  ▸"):
            notes[cur] += " " + line.strip()
        elif not line.strip() or line.startswith("#"):
            cur = None
    return notes


def _cut(s: str | None, n: int) -> str:
    s = (s or "").replace("\n", " ").strip()
    return s if len(s) <= n else s[:n] + "…"


def items(gid: str) -> None:
    from cekb.kb import load
    kb = load()
    g = _groups()[gid]
    rt = _retag()
    notes = _concept_notes()
    cons = sorted({s["concept"] for i in g["items"] for s in kb.claims[i["claim_id"]]["stances"]})
    r1 = gid.startswith("cc")
    lab = "補標" if r1 else "待判"
    print(f"# {g['id']} ({g['system']}): {len(g['items'])} claims, "
          f"{sum(len(i['added']) for i in g['items'])} {lab} stances to decide\n")
    print("## Concepts that occur here (id 標籤：定義 ▸ 邊界說明)")
    for con in cons:
        if not con.startswith("proposed:"):
            print(f"- {con} {notes.get(con, '')}")
    print("\n## Claims")
    for it in g["items"]:
        c = kb.claims[it["claim_id"]]
        added = {a["concept"] for a in it["added"]}
        sc = c.get("scope") or {}
        lines = [f"### {c['id']}  [{c['claim_type']}]  {c.get('title_zh', '')}  (段 {', '.join(c['segment_ids'])})",
                 f"原則：{c['principle']['statement_zh']}"]
        scope = "；".join(x for x in (sc.get("addressees_zh") and f"對象 {sc['addressees_zh']}",
                                       sc.get("conditions_zh") and f"條件 {sc['conditions_zh']}") if x)
        if scope:
            lines.append(f"範圍：{_cut(scope, 120)}")
        js = [_cut(j.get("statement_zh"), 70) for j in (c.get("justifications") or [])[:2]]
        if js:
            lines.append("理由：" + "｜".join(js))
        qs = [_cut(q.get("statement_zh"), 70) for q in (c.get("claimed_consequences") or [])[:2]]
        if qs:
            lines.append("後果：" + "｜".join(qs))
        orig = [f"{s['concept']} {s['stance']}" for s in c["stances"] if s["concept"] not in added]
        lines.append("原有立場：" + ("; ".join(orig) if orig else "（無）"))
        for a in it["added"]:
            now = " / ".join(s["stance"] for s in c["stances"] if s["concept"] == a["concept"]) or "(已不在)"
            if r1:
                b = (rt.get((c["id"], a["concept"])) or {}).get("basis_zh")
                lines.append(f"補標（待判）：{a['concept']} {now}" + (f" — 補標依據：{_cut(b, 90)}" if b else ""))
            else:
                lines.append(f"待判：{a['concept']} {now} — 列入原因：{_cut(a.get('why'), 160)}")
        print("\n".join(lines) + "\n")


_KB = []


def _kb():
    if not _KB:
        from cekb.kb import load
        _KB.append(load())
    return _KB[0]


def check(path: str) -> list[str]:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    g = _groups().get(d.get("group"))
    if not g:
        return [f"unknown group {d.get('group')}"]
    want = {(i["claim_id"], a["concept"]): a["stance"] for i in g["items"] for a in i["added"]}
    n_st = {}
    kb = _kb()
    for i in g["items"]:
        n_st[i["claim_id"]] = len(kb.claims[i["claim_id"]]["stances"])
    st = _stances()
    done = (OUT / f"{d['group']}.applied.json").exists()   # KB-state checks only make sense before applying
    errs, seen, removed = [], set(), Counter()
    for k in ("group", "model", "date", "decisions"):
        if k not in d:
            errs.append(f"missing key {k}")
    for x in d.get("decisions", []):
        key = (x.get("claim_id"), x.get("concept"))
        if key not in want:
            errs.append(f"{key}: not a 補標 stance of this group"); continue
        if key in seen:
            errs.append(f"{key}: decided twice")
        seen.add(key)
        a = x.get("action")
        if a not in ACTIONS:
            errs.append(f"{key}: action must be one of {sorted(ACTIONS)}"); continue
        if a == "restance" and (x.get("new_stance") not in st or x.get("new_stance") == want[key]):
            errs.append(f"{key}: new_stance must be another stance id ({want[key]} now): {sorted(st)}")
        if a in ("remove", "restance") and not (x.get("basis_zh") or "").strip():
            errs.append(f"{key}: basis_zh missing")
        if a == "remove":
            removed[key[0]] += 1
        if a == "replace":
            have = {s["concept"] for s in kb.claims[key[0]]["stances"]}
            if not d["group"].startswith("cd"):
                errs.append(f"{key}: replace is not allowed in this round")
            if x.get("new_concept") not in _concepts() or (x.get("new_concept") in have and not done):
                errs.append(f"{key}: new_concept must be a listed concept id not already on the claim")
            if x.get("new_stance") not in st:
                errs.append(f"{key}: replace needs new_stance (one of {sorted(st)})")
            if not (x.get("basis_zh") or "").strip():
                errs.append(f"{key}: basis_zh missing")
    rmset = {(x.get("claim_id"), x.get("concept")) for x in d.get("decisions", []) if x.get("action") == "remove"}
    for cid in ([] if done else removed):   # what stays once the removals are applied (checked before applying)
        if not [s for s in kb.claims[cid]["stances"] if (cid, s["concept"]) not in rmset]:
            errs.append(f"{cid}: removing every stance — keep at least one (the best-fitting) or restance it")
    for o in d.get("orig_doubts", []) or []:
        if not (o.get("claim_id") in n_st and o.get("concept") and (o.get("doubt_zh") or "").strip()):
            errs.append(f"orig_doubts entry needs claim_id (of this group), concept, doubt_zh: {str(o)[:80]}")
    miss = [k for k in want if k not in seen]
    if miss:
        errs.append(f"{len(miss)} 補標 stance(s) without a decision, e.g. {miss[:3]}")
    return errs


def apply(dry: bool) -> None:
    from cekb.check3 import check_batch
    groups = _groups()
    tot = Counter()
    for p in sorted(list(OUT.glob("cc*.json")) + list(OUT.glob("cd*.json"))):
        if p.name.endswith(".applied.json"):
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        if check(str(p)):
            tot["invalid files"] += 1; continue
        g = groups[d["group"]]
        meta = {i["claim_id"]: i for i in g["items"]}
        old = {(i["claim_id"], a["concept"]): a["stance"] for i in g["items"] for a in i["added"]}
        apf = p.with_name(f"{d['group']}.applied.json")
        prev = json.loads(apf.read_text(encoding="utf-8")) if apf.exists() else {"applied": []}
        done_keys = {(y["claim_id"], y["concept"]) for y in prev["applied"]}
        by_batch = defaultdict(list)
        for x in d["decisions"]:
            if x["action"] == "keep":
                tot["kept"] += 1; continue
            if (x["claim_id"], x["concept"]) in done_keys:   # applied by an earlier run: never apply twice
                tot["already applied"] += 1; continue
            it = meta[x["claim_id"]]
            by_batch[(it["work"], it["batch"])].append({**x, "old_stance": old[(x["claim_id"], x["concept"])]})
        applied, skipped = [], []
        for (w, b), xs in by_batch.items():
            rout = RUNS / "revise" / w / f"{b}.json"
            src = rout if rout.exists() else RUNS / "extract" / w / f"{b}.json"
            doc = json.loads(src.read_text(encoding="utf-8"))
            claims = {c["id"]: c for c in doc["claims"]}
            done = []
            for x in xs:
                c = claims.get(x["claim_id"])
                sts = (c or {}).get("stances", [])
                hits = [s for s in sts if s["concept"] == x["concept"]]
                if not hits:
                    (applied if x["action"] == "remove" and c else skipped).append(
                        {**x, "reason": "already removed"} if c else {**x, "reason": "claim gone"})
                    continue
                s = next((h for h in hits if h["stance"] == x["old_stance"]), hits[0])
                if x["action"] == "remove":
                    if len(sts) <= 1:
                        skipped.append({**x, "reason": "last stance"}); continue
                    sts.remove(s)
                elif x["action"] == "replace":
                    if any(h["concept"] == x["new_concept"] for h in sts):
                        skipped.append({**x, "reason": "new concept already on the claim"}); continue
                    s["concept"], s["stance"] = x["new_concept"], x["new_stance"]
                else:
                    if s["stance"] == x["new_stance"]:
                        applied.append(x); continue
                    if s["stance"] != x["old_stance"]:
                        skipped.append({**x, "reason": f"stance is now {s['stance']}"}); continue
                    s["stance"] = x["new_stance"]
                done.append(x)
            if not done or dry:
                applied += done; continue
            bf = json.loads((ROOT / "work/phase3/batches" / w / f"{b}.json").read_text(encoding="utf-8"))
            errs = check_batch(doc, bf)[0]
            if errs:
                skipped += [{**x, "reason": "check-batch: " + errs[0][:120]} for x in done]; continue
            backup = rout.with_name(f"{b}.preconcept.json")
            if not backup.exists():
                backup.parent.mkdir(parents=True, exist_ok=True)
                backup.write_bytes(src.read_bytes())
            rout.parent.mkdir(parents=True, exist_ok=True)
            rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            applied += done
        tot["removed"] += sum(1 for x in applied if x["action"] == "remove")
        tot["restanced"] += sum(1 for x in applied if x["action"] == "restance")
        tot["replaced"] += sum(1 for x in applied if x["action"] == "replace")
        tot["skipped"] += len(skipped)
        if not dry and (applied or skipped):   # a re-run keeps the earlier record
            key = lambda x: (x["claim_id"], x["concept"])
            have = {key(y) for y in prev["applied"]}
            rec = prev["applied"] + [{k: v for k, v in x.items() if k != "reason"} for x in applied if key(x) not in have]
            apf.write_text(json.dumps({"group": d["group"], "applied": rec, "skipped": skipped},
                                      ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(tot), "(dry run)" if dry else "")


# ------------------------------------------------------------------ analyses
def _removed() -> set:
    """(claim_id, concept) pairs whose stance this pass removed (from runs/phase3/conceptfix/*.applied.json)."""
    out = set()
    for p in OUT.glob("*.applied.json"):
        for x in json.loads(p.read_text(encoding="utf-8")).get("applied", []):
            if x.get("action") in ("remove", "replace"):
                out.add((x["claim_id"], x["concept"]))
    return out


def _added() -> set:
    """(claim_id, concept) pairs this pass put on a claim (round-2 replace): they must be placed in that concept's analysis."""
    out = set()
    for p in OUT.glob("*.applied.json"):
        for x in json.loads(p.read_text(encoding="utf-8")).get("applied", []):
            if x.get("action") == "replace":
                out.add((x["claim_id"], x["new_concept"]))
    return out


def prune(dry: bool) -> None:
    """Only what this pass removed is taken out: analyses also cite, on purpose, claims tagged with neighbouring concepts
    (cross-concept conflicts, comparison positions), and those stay."""
    from cekb.kb import load
    from cekb import analysis as AN
    kb = load()
    has = defaultdict(set)   # concept -> claims carrying it now
    for c in kb.claims.values():
        for s in c.get("stances", []):
            has[s["concept"]].add(c["id"])
    rm = defaultdict(set)
    for cid, con in _removed():
        if cid in kb.claims and cid not in has[con]:
            rm[con].add(cid)
    sysof = lambda cid: kb.claims[cid].get("system") or kb.claims[cid]["tradition"]
    docs, report = {}, {}
    for con in sorted(rm):
        path, doc = _base(kb, con)
        if doc is None:
            report[con] = {"error": "no passing analysis file"}; continue
        new = copy.deepcopy(doc)
        gone = rm[con]
        r = Counter()
        cls = []
        for cl in new.get("clusters", []):
            before = len(cl["members"])
            cl["members"] = [m for m in cl["members"] if m["claim_id"] not in gone]
            r["members_removed"] += before - len(cl["members"])
            r["members_before"] += before
            if cl["members"]:
                cls.append(cl)
            else:
                r["clusters_dropped"] += 1
        new["clusters"] = cls
        confs = []
        for cf in new.get("conflicts", []):
            out = {x for x in cf["claims"] if x in gone and not any(x in has[k] for k in cf.get("concepts", []))}
            if out:
                r["conflicts_touched"] += 1
                cf["claims"] = [x for x in cf["claims"] if x not in out]
                cf["evidence"] = [e for e in cf.get("evidence", []) if e.get("claim_id") not in out]
                if len(cf["evidence"]) < 2 or len({e.get("side") for e in cf["evidence"]}) < 2 or len(cf["claims"]) < 2:
                    r["conflicts_dropped"] += 1
                    continue
                cf["systems"] = [s for s in cf["systems"] if s in {sysof(x) for x in cf["claims"]}]
            confs.append(cf)
        dropped_cf = {cf["id"] for cf in new.get("conflicts", [])} - {cf["id"] for cf in confs}
        new["conflicts"] = confs
        cmp = new.get("comparison")
        if cmp:
            pos = []
            for ps in cmp.get("positions", []):
                b = len(ps["claims"])
                ps["claims"] = [x for x in ps["claims"] if x not in gone]
                if ps["claims"]:
                    pos.append(ps)
                    if len(ps["claims"]) < b:
                        r["positions_touched"] += 1
                else:   # the cited claims are gone; keep the position if the system still has claims on the concept
                    incl = {m["claim_id"] for c in cls for m in c["members"]}
                    rest = sorted(x for x in has[con] & incl if sysof(x) == ps["system"])
                    if rest:
                        ps["claims"] = rest[:12]
                        pos.append(ps)
                        r["positions_refilled"] += 1
                    else:
                        r["positions_dropped"] += 1
            cmp["positions"] = pos
            alive = {ps["system"] for ps in pos}
            cmp["systems"] = [s for s in cmp["systems"] if s in alive]
            ags = []
            for ag in cmp.get("agreements", []):
                lost = {sysof(x) for x in ag.get("claims", []) if x in gone}
                if "claims" in ag:
                    ag["claims"] = [x for x in ag["claims"] if x not in gone]
                have_sys = {sysof(x) for x in ag.get("claims", [])}
                ag["systems"] = [s for s in ag["systems"] if s in alive and (s in have_sys or s not in lost)]
                if len(ag["systems"]) >= 2:
                    ags.append(ag)
                else:
                    r["agreements_dropped"] += 1
            cmp["agreements"] = ags
            for df in cmp.get("differences", []):
                if df.get("claims") and set(df["claims"]) & gone:
                    df["claims"] = [x for x in df["claims"] if x not in gone]
                    if not df["claims"]:
                        r["differences_emptied"] += 1
            if "clusters" in cmp:
                cmp["clusters"] = [x for x in cmp["clusters"] if x in {c["id"] for c in cls}]
            if "conflicts" in cmp:
                cmp["conflicts"] = [x for x in cmp["conflicts"] if x not in dropped_cf]
            if len(pos) < 2:
                new["comparison"] = None
                r["comparison_dropped"] += 1
        docs[con] = (path, doc, new, dropped_cf)
        report[con] = dict(r)
    # a comparison may cite another concept's conflict
    gone_cf = set().union(*[d[3] for d in docs.values()]) if docs else set()
    if gone_cf:
        for p in sorted((ANA / "concepts").glob("*.json")):
            con = p.stem
            if con not in docs:
                path, doc = _base(kb, con)
                if doc is None or not (doc.get("comparison") and gone_cf & set(doc["comparison"].get("conflicts", []))):
                    continue
                docs[con] = (path, doc, copy.deepcopy(doc), set())
                report.setdefault(con, {})
            cmp = docs[con][2].get("comparison")
            if cmp and gone_cf & set(cmp.get("conflicts", [])):
                cmp["conflicts"] = [x for x in cmp["conflicts"] if x not in gone_cf]
                report[con]["foreign_conflict_refs_dropped"] = 1
    wrote, still = 0, []
    for con, (path, doc, new, _) in docs.items():
        if new == doc:
            continue
        rep = report[con]
        rep["share_removed"] = round(rep.get("members_removed", 0) / max(1, rep.get("members_before", 1)), 3)
        rep["from"] = str(path.relative_to(ROOT))
        errs = AN.check_concept_file(kb, new)[0]
        if errs:
            rep["errors"] = errs[:5]; still.append(con)
        if not dry:
            out = ANA / "update" / f"{con}.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            new["pruned_by"] = "curation/phase3/conceptfix.py prune (members whose stance on the concept was removed)"
            out.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        wrote += 1
    rp = ROOT / "work" / "phase3" / "conceptfix-prune.json"
    if not dry:   # a later run adds to the earlier record and keeps the ORIGINAL base file in "from"
        prev = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
        for k, v in report.items():
            if not v:
                continue
            o = prev.get(k)
            if not o or "from" not in o:
                prev[k] = v; continue
            for f, n in v.items():
                if isinstance(n, int) and f != "members_before":
                    o[f] = o.get(f, 0) + n
            o["share_removed"] = round(o.get("members_removed", 0) / max(1, o.get("members_before", 1)), 3)
            if v.get("errors"):
                o["errors"] = v["errors"]
            else:
                o.pop("errors", None)
        rp.write_text(json.dumps(prev, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tot = Counter()
    for v in report.values():
        for k, n in v.items():
            if isinstance(n, int):
                tot[k] += n
    print(f"{wrote} concept analyses updated{' (dry run)' if dry else ''}; {dict(tot)}; still failing: {still}")


# ------------------------------------------------------------------ placing replaced-in claims (round 2)
PLACE = RUNS / "conceptfix-place"
_ONLY_MISSING = ("in no cluster", "comparison lacks positions", "a comparison record is required")


def _base(kb, con: str):
    """The analysis a concept is built on: the first of update / revise / concepts that passes, or whose only errors are
    claims (or systems) the pass newly put on the concept."""
    from cekb import analysis as AN
    for cand in (ANA / "update" / f"{con}.json", ANA / "revise" / f"{con}.json", ANA / "concepts" / f"{con}.json"):
        try:
            doc = json.loads(cand.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        errs = AN.check_concept_file(kb, doc)[0]
        if all(any(k in e for k in _ONLY_MISSING) for e in errs):
            return cand, doc
    return None, None


def _todo(kb) -> dict:
    out = {}
    by = defaultdict(list)
    for cid, con in sorted(_added()):
        c = kb.claims.get(cid)
        if c and con in {s["concept"] for s in c["stances"]}:
            by[con].append(cid)
    for con, cids in by.items():
        _, doc = _base(kb, con)
        inc = {m["claim_id"] for cl in (doc or {}).get("clusters", []) for m in cl["members"]}
        rest = [x for x in cids if x not in inc]
        if rest:
            out[con] = rest
    return out


def place_todo() -> None:
    from cekb.kb import load
    t = _todo(load())
    f = ROOT / "work" / "phase3" / "conceptfix-place.json"
    f.write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{sum(len(v) for v in t.values())} claims to place in {len(t)} concepts -> {f.relative_to(ROOT)}")


def place_items(con: str) -> None:
    from cekb.kb import load
    kb = load()
    t = _todo(kb).get(con, [])
    path, doc = _base(kb, con)
    notes = _concept_notes()
    sysof = lambda cid: kb.claims[cid].get("system") or kb.claims[cid]["tradition"]
    print(f"# {con} {notes.get(con, '')}\nanalysis base: {path.relative_to(ROOT) if path else 'NONE'}\n")
    print("## Clusters (id [polarity] label — norm; members; two core examples)")
    for cl in (doc or {}).get("clusters", []):
        ex = [kb.claims[m["claim_id"]]["principle"]["statement_zh"] for m in cl["members"]
              if m["fit"] == "core" and m["claim_id"] in kb.claims][:2]
        print(f"- {cl['id']} [{cl.get('polarity', '')}] {cl['label_zh']} — {cl['norm_zh']}; {len(cl['members'])} members; "
              + " ｜ ".join(_cut(e, 60) for e in ex))
    cmp = (doc or {}).get("comparison")
    have = sorted({p["system"] for p in cmp["positions"]}) if cmp else []
    print(f"\n## Comparison: {'positions for ' + ', '.join(have) if cmp else 'none'}")
    need = sorted({sysof(x) for x in t} - set(have))
    if cmp and need:
        print(f"Systems of the new claims WITHOUT a position (write one each in \"positions\"): {', '.join(need)}")
    elif not cmp:
        syss = sorted({sysof(c["id"]) for c in kb.claims.values() if any(s["concept"] == con for s in c["stances"])})
        if len(syss) >= 2:
            print(f"No comparison yet but {len(syss)} systems now have claims ({', '.join(syss)}): write \"comparison\".")
    print("\n## Claims to place")
    for cid in t:
        c = kb.claims[cid]
        print(f"### {cid} [{c['claim_type']}] ({sysof(cid)}) {c.get('title_zh', '')}\n原則：{c['principle']['statement_zh']}\n"
              f"立場：{'; '.join(s['concept'] + ' ' + s['stance'] for s in c['stances'])}\n")


def place_apply(path: str, dry: bool = False) -> list[str]:
    from cekb.kb import load
    from cekb import analysis as AN
    kb = load()
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    con = d.get("concept")
    todo = _todo(kb).get(con, [])
    bpath, doc = _base(kb, con)
    if doc is None:
        return [f"{con}: no base analysis"]
    new = copy.deepcopy(doc)
    errs = []
    by = d.get("by") or f"agent:{d.get('model', 'unknown')}"
    cls = {c["id"]: c for c in new["clusters"]}
    nums = [int(m.group(1)) for c in cls for m in [re.search(r"\.(\d+)$", c)] if m]
    nxt = max(nums, default=0) + 1
    keymap = {}
    for nc in d.get("new_clusters", []) or []:
        if not (nc.get("key") and nc.get("label_zh") and nc.get("norm_zh")):
            errs.append(f"new cluster needs key, label_zh, norm_zh: {str(nc)[:80]}"); continue
        cid = f"clu.{con}.{nxt:02d}"; nxt += 1
        cl = {"id": cid, "concept": con, "label_zh": nc["label_zh"], "norm_zh": nc["norm_zh"], "members": [], "by": by}
        if nc.get("polarity"):
            cl["polarity"] = nc["polarity"]
        if nc.get("note_zh"):
            cl["note_zh"] = nc["note_zh"]
        new["clusters"].append(cl); cls[cid] = cl; keymap[nc["key"]] = cid
    placed = set()
    for p in d.get("placements", []) or []:
        x = p.get("claim_id")
        if x not in todo:
            errs.append(f"{x}: not a claim to place in {con}"); continue
        tgt = p.get("cluster", "")
        tgt = keymap.get(tgt[4:], tgt) if tgt.startswith("new:") else tgt
        if tgt not in cls:
            errs.append(f"{x}: unknown cluster {p.get('cluster')}"); continue
        if p.get("fit") not in ("core", "variant", "peripheral"):
            errs.append(f"{x}: fit must be core / variant / peripheral"); continue
        m = {"claim_id": x, "fit": p["fit"]}
        if p.get("note_zh"):
            m["note_zh"] = p["note_zh"]
        cls[tgt]["members"].append(m); placed.add(x)
    if set(todo) - placed:
        errs.append(f"not placed: {sorted(set(todo) - placed)[:5]}")
    new["clusters"] = [c for c in new["clusters"] if c["members"]]
    sysof = lambda cid: kb.claims[cid].get("system") or kb.claims[cid]["tradition"]
    if d.get("comparison") and not new.get("comparison"):
        new["comparison"] = d["comparison"]
    cmp = new.get("comparison")
    if cmp:
        pos = {p["system"]: p for p in cmp["positions"]}
        for ps in d.get("positions", []) or []:
            if ps.get("system") in pos:
                errs.append(f"position for {ps.get('system')} exists already (its claims are extended automatically)"); continue
            pos[ps.get("system")] = ps; cmp["positions"].append(ps)
            if ps.get("system") not in cmp["systems"]:
                cmp["systems"].append(ps.get("system"))
        for x in placed:
            p = pos.get(sysof(x))
            if p is not None and x not in p["claims"]:
                p["claims"].append(x)
    errs += AN.check_concept_file(kb, new)[0]
    if not errs and not dry:
        out = ANA / "update" / f"{con}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        new["placed_by"] = f"curation/phase3/conceptfix.py place-apply ({Path(path).name})"
        out.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return errs


# ------------------------------------------------------------------ comparison touch-up after removals
TOUCH = RUNS / "conceptfix-touch"
TOUCH_FIELDS = ("position_zh", "scope_zh", "reasons_zh", "consequences_zh", "internal_variation_zh")


def touch_todo() -> None:
    """Concepts whose comparison lost much: >= 10 % of members removed, a position dropped / refilled, an agreement
    dropped, or >= 3 positions lost cited claims (from work/phase3/conceptfix-prune.json)."""
    rep = json.loads((ROOT / "work/phase3/conceptfix-prune.json").read_text(encoding="utf-8"))
    sel = sorted(k for k, v in rep.items() if isinstance(v, dict) and "from" in v and (
        v.get("share_removed", 0) >= 0.10 or v.get("positions_dropped") or v.get("positions_refilled")
        or v.get("agreements_dropped") or v.get("comparison_dropped") or v.get("positions_touched", 0) >= 3))
    f = ROOT / "work" / "phase3" / "conceptfix-touch.json"
    f.write_text(json.dumps(sel, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"{len(sel)} concepts -> {f.relative_to(ROOT)}")


def touch_items(con: str) -> None:
    from cekb.kb import load
    kb = load()
    rep = json.loads((ROOT / "work/phase3/conceptfix-prune.json").read_text(encoding="utf-8")).get(con, {})
    old = json.loads((ROOT / rep["from"]).read_text(encoding="utf-8")).get("comparison") or {}
    cur = json.loads((ANA / "update" / f"{con}.json").read_text(encoding="utf-8")).get("comparison")
    gone = {cid for cid, c in _removed() if c == con}
    pr = lambda cid: _cut(kb.claims[cid]["principle"]["statement_zh"], 90) if cid in kb.claims else "?"
    print(f"# {con} {_concept_notes().get(con, '')}")
    if not cur:
        print("The comparison was dropped (fewer than two systems remain). Nothing to edit: write {\"concept\", \"no_change\": true}.")
        return
    print(f"question_zh: {cur['question_zh']}\nsummary_zh: {cur['summary_zh']}\n")
    oldpos = {p["system"]: p for p in old.get("positions", [])}
    curpos = {p["system"]: p for p in cur["positions"]}
    for sysid in sorted(set(oldpos) | set(curpos)):
        o, p = oldpos.get(sysid), curpos.get(sysid)
        lost = [x for x in (o or {}).get("claims", []) if x in gone]
        if p is None:
            print(f"## position {sysid}: DROPPED (no claims left) — remove it from summary, agreements, differences")
            continue
        print(f"## position {sysid}" + (" (its cited claims were all removed; refilled)" if lost and not set(o["claims"]) - gone else ""))
        for k in TOUCH_FIELDS:
            print(f"{k}: {p.get(k)}")
        print("cited claims now: " + " ｜ ".join(f"{x}: {pr(x)}" for x in p["claims"]))
        if lost:
            print("REMOVED from this concept (the text must no longer rest on them): " + " ｜ ".join(f"{x}: {pr(x)}" for x in lost))
        print()
    print("## agreements (now)")
    for i, a in enumerate(cur.get("agreements", [])):
        print(f"{i}. [{a.get('kind', '')}] {a['statement_zh']} — systems {a['systems']}")
    dropped = [a for a in old.get("agreements", []) if a["statement_zh"] not in {b["statement_zh"] for b in cur.get("agreements", [])}]
    for a in dropped:
        print(f"(dropped) {a['statement_zh']} — systems {a['systems']}")
    print("## differences (now)")
    for i, a in enumerate(cur.get("differences", [])):
        print(f"{i}. [{a['aspect']}] {a['statement_zh']}")
    print("## cannot_claim (now)")
    for i, a in enumerate(cur.get("cannot_claim", [])):
        print(f"{i}. {a}")


def touch_apply(path: str, dry: bool = False) -> list[str]:
    from cekb.kb import load
    from cekb import analysis as AN
    kb = load()
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    con = d.get("concept")
    f = ANA / "update" / f"{con}.json"
    try:
        doc = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [f"{con}: no update/{con}.json"]
    if d.get("no_change"):
        return []
    cmp = doc.get("comparison")
    if not cmp:
        return [f"{con}: no comparison to edit (write no_change)"]
    errs = []
    if d.get("summary_zh"):
        cmp["summary_zh"] = d["summary_zh"]
    pos = {p["system"]: p for p in cmp["positions"]}
    for p in d.get("positions", []) or []:
        if p.get("system") not in pos:
            errs.append(f"no position for {p.get('system')}"); continue
        for k in TOUCH_FIELDS:
            if k in p:
                pos[p["system"]][k] = p[k]
    for k in ("agreements", "differences", "cannot_claim"):
        if k in d:
            cmp[k] = d[k]
    errs += AN.check_concept_file(kb, doc)[0]
    if not errs and not dry:
        doc["touched_by"] = f"curation/phase3/conceptfix.py touch-apply ({Path(path).name})"
        f.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return errs


def summary() -> None:
    """data/analysis/conceptfix.json: what the pass reviewed and changed (shown on the site's audit page)."""
    import subprocess
    out = {"note": "Concept-choice pass (curation/phase3/conceptfix.py), Sonnet 5.6 reviewers, 2026-12-24. AI review, not human."}
    for rnd, pre in (("round1", "cc"), ("round2", "cd")):
        dec, claims, act = 0, set(), Counter()
        for p in sorted(OUT.glob(f"{pre}*.json")):
            if p.name.endswith(".applied.json"):
                for x in json.loads(p.read_text(encoding="utf-8")).get("applied", []):
                    act[x["action"]] += 1
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            dec += len(d["decisions"])
            claims |= {x["claim_id"] for x in d["decisions"]}
        out[rnd] = {"groups": len([p for p in OUT.glob(f"{pre}*.json") if not p.name.endswith(".applied.json")]),
                    "reviewed": dec, "claims": len(claims), "removed": act["remove"], "restanced": act["restance"],
                    "replaced": act["replace"]}

    def count(rev: str, path: str, key: str) -> int:
        try:
            txt = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
            return len(json.loads(txt)[key])
        except (subprocess.CalledProcessError, ValueError, KeyError):
            return 0
    base = "72b33975"   # last commit before this pass
    cur = lambda path, key: len(json.loads((ROOT / path).read_text(encoding="utf-8"))[key])
    touched = 0
    for p in TOUCH.glob("*.json"):
        if not json.loads(p.read_text(encoding="utf-8")).get("no_change"):
            touched += 1
    out["analysis"] = {"clusters_before": count(base, "data/analysis/clusters.json", "clusters"),
                       "clusters_after": cur("data/analysis/clusters.json", "clusters"),
                       "conflicts_before": count(base, "data/analysis/conflicts.json", "conflicts"),
                       "conflicts_after": cur("data/analysis/conflicts.json", "conflicts"),
                       "comparisons_after": cur("data/analysis/comparisons.json", "comparisons"),
                       "touch_reviewed": len(list(TOUCH.glob("*.json"))), "touched": touched,
                       "placed": sum(len(json.loads(p.read_text(encoding="utf-8")).get("placements", []))
                                     for p in PLACE.glob("*.json"))}
    f = ROOT / "data" / "analysis" / "conceptfix.json"
    f.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else ""
    if cmd == "candidates":
        size = int(argv[argv.index("--size") + 1]) if "--size" in argv else 80
        if "--round" in argv and argv[argv.index("--round") + 1] == "2":
            candidates2(size)
        else:
            candidates(size)
    elif cmd == "items":
        items(argv[1])
    elif cmd == "check":
        e = check(argv[1]); print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    elif cmd == "apply":
        apply("--dry-run" in argv)
    elif cmd == "prune":
        prune("--dry-run" in argv)
    elif cmd == "summary":
        summary()
    elif cmd == "touch-todo":
        touch_todo()
    elif cmd == "touch-items":
        touch_items(argv[1])
    elif cmd == "touch-apply":
        e = touch_apply(argv[1], "--dry-run" in argv); print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    elif cmd == "place-todo":
        place_todo()
    elif cmd == "place-items":
        place_items(argv[1])
    elif cmd == "place-apply":
        e = place_apply(argv[1], "--dry-run" in argv); print("\n".join(e) + f"\n{len(e)} error(s)" if e else "OK")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
