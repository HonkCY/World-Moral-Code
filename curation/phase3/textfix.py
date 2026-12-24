"""Claim-text revision pass (phase 3, 2026-12-24).

The fresh audit after the concept-choice pass (runs/phase3/audit4) found the remaining text errors in the claims
themselves: a word misread or an element left out (meaning), unclear or calqued Chinese, field names or editors' notes in
a sentence, classical Chinese copied instead of paraphrased (chinese_wording), an addressee or population wider than the
text (scope_addressee), a strength without a basis in the text (strength_type), a consequence or negation the text does
not state (invented_element). Agents re-read every claim of a batch against the source segments (as an AI may see them:
texts whose translators asked not to be used for AI are left out) and write field-level edits; this script checks and
applies them to the revised batches.

  python3 curation/phase3/textfix.py groups [--size 45]     # work/phase3/textfix-groups.json
  python3 curation/phase3/textfix.py items <group>          # source segments + the claims, with editable field paths
  python3 curation/phase3/textfix.py check <file>           # validate an agent's edits (simulated on the batch)
  python3 curation/phase3/textfix.py apply [--dry-run]      # edits -> runs/phase3/revise (backup <b>.pretext.json)
  python3 curation/phase3/textfix.py summary                # data/analysis/textfix.json + work/phase3/textfix-flags.json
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
OUT = RUNS / "textfix"
GROUPS = ROOT / "work" / "phase3" / "textfix-groups.json"
BATCHES = ROOT / "work" / "phase3" / "batches"
ORDER = ["theravada", "confucianism", "judaism", "christianity", "islam", "hinduism", "daojia", "jainism",
         "east-asian-mahayana", "legalism", "sikhism", "mohism", "daojiao", "stoicism"]
CATS = {"meaning", "chinese_wording", "scope_addressee", "strength_type", "invented_element", "direction",
        "narrative_as_rule", "layer", "other"}
EL = r"(?:justifications|claimed_consequences|exceptions|assumptions)\[\d+\]"
SUP = rf"(?:principle|scope|{EL})"
SET_PATHS = [rf"title_zh", rf"principle\.statement_zh", rf"{EL}\.statement_zh",
             r"claimed_consequences\[\d+\]\.(?:direction|outcome_type)", r"justifications\[\d+\]\.kind",
             r"assumptions\[\d+\]\.kind",
             r"scope\.(?:addressees_zh|conditions_zh)", r"population\.(?:tags|zh)",
             r"strength\.(?:level|native_label|note_zh)", r"known_issues_zh\[\d+\]", r"interpretation_status",
             rf"{SUP}\.support\.status", r"speech_act\.speaker_zh"]
NULLABLE = {"scope.addressees_zh", "scope.conditions_zh", "strength.native_label", "strength.note_zh",
            "speech_act.speaker_zh", "population.zh"}
REMOVE_PATHS = [EL, r"known_issues_zh\[\d+\]"]
ADD_PATHS = [r"justifications", r"claimed_consequences", r"exceptions", r"assumptions", r"known_issues_zh"]
EV_PATHS = [rf"{SUP}\.support"]
OPS = {"set": SET_PATHS, "remove": REMOVE_PATHS, "add": ADD_PATHS, "add_evidence": EV_PATHS}


def _vocab() -> dict:
    return json.loads((ROOT / "data/ontology/vocab.json").read_text(encoding="utf-8"))


def _ids(key: str) -> set:
    return {x["id"] for x in _vocab()[key]}


ENUMS = {"direction": {"if_followed", "if_violated", "unspecified"},
         "interpretation_status": {"direct_textual_claim", "reasonable_interpretation", "contested", "undeterminable"},
         "status": {"explicit", "interpretive", "contested", "undetermined"}}


def _doc_path(w: str, b: str) -> tuple[Path, Path]:
    rout = RUNS / "revise" / w / f"{b}.json"
    return rout, (rout if rout.exists() else RUNS / "extract" / w / f"{b}.json")


def groups(size: int) -> None:
    rows = []
    for bf in sorted(BATCHES.glob("*/*.json")):
        w, b = bf.parent.name, bf.stem
        rout, src = _doc_path(w, b)
        if not src.exists():
            continue
        doc = json.loads(src.read_text(encoding="utf-8"))
        cl = doc.get("claims") or []
        if not cl:
            continue
        sysid = Counter(c.get("system") or c.get("tradition") for c in cl).most_common(1)[0][0] or "other"
        chunks, cur, last = [], [], None
        for c in cl:   # split only between segments
            first = c["segment_ids"][0]
            if len(cur) >= size and first != last:
                chunks.append(cur); cur = []
            cur.append(c["id"]); last = first
        if cur:
            if chunks and len(cur) < size // 3:
                chunks[-1] += cur
            else:
                chunks.append(cur)
        for i, ch in enumerate(chunks):
            rows.append({"system": sysid, "work": w, "batch": b, "part": f"{i + 1}/{len(chunks)}", "claims": ch})
    rank = {s: i for i, s in enumerate(ORDER)}
    rows.sort(key=lambda r: (rank.get(r["system"], 99), r["work"], r["batch"], r["part"]))
    out = [{"id": f"tf{i + 1:04d}", **r} for i, r in enumerate(rows)]
    GROUPS.write_text(json.dumps({"groups": out}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    per = Counter()
    for g in out:
        per[g["system"]] += 1
    print(f"{sum(len(g['claims']) for g in out)} claims in {len(out)} groups -> {GROUPS.relative_to(ROOT)}")
    print(dict(per))


def _groups() -> dict:
    return {g["id"]: g for g in json.loads(GROUPS.read_text(encoding="utf-8"))["groups"]}


def _cut(s, n: int) -> str:
    s = ("" if s is None else str(s)).replace("\n", " ").strip()
    return s if len(s) <= n else s[:n] + "…"


def _ev(sup: dict | None, seg0: str) -> str:
    sup = sup or {}
    evs = sup.get("evidence") or []
    q = " ".join(("" if e.get("segment_id") == seg0 else f"[{e.get('segment_id')}]") +
                 f"{'譯' if e.get('role') == 'translation' else ''}「{_cut(e.get('quote'), 70)}」" for e in evs[:3])
    more = f" +{len(evs) - 3}" if len(evs) > 3 else ""
    return f"  〔{sup.get('status', '?')}/{sup.get('layer', '?')}{(' ' + q) if q else ''}{more}〕"


def _claim_view(c: dict) -> str:
    seg0 = c["segment_ids"][0]
    st = c.get("strength") or {}
    sa = c.get("speech_act") or {}
    rd = c.get("reading") or {}
    L = [f"### {c['id']}  [{c['claim_type']} | 讀法 {rd.get('basis')}{' ' + ','.join(rd.get('interpretation_ids') or []) if rd.get('interpretation_ids') else ''}"
         f" | {c.get('interpretation_status')} | 說話者 {sa.get('speaker_zh')} ({sa.get('mode')}) | 段 {', '.join(c['segment_ids'])}]",
         f"title_zh: {c.get('title_zh')}",
         f"principle.statement_zh: {c['principle']['statement_zh']}" + _ev(c["principle"].get("support"), seg0)]
    for k in ("justifications", "claimed_consequences", "exceptions", "assumptions"):
        for i, e in enumerate(c.get(k) or []):
            tag = {"justifications": lambda e: e.get("kind"), "assumptions": lambda e: e.get("kind"),
                   "claimed_consequences": lambda e: f"{e.get('outcome_type')}, {e.get('direction')}",
                   "exceptions": lambda e: None}[k](e)
            L.append(f"{k}[{i}].statement_zh{f' ({tag})' if tag else ''}: {e.get('statement_zh')}" + _ev(e.get("support"), seg0))
    sc = c.get("scope") or {}
    L.append(f"scope.addressees_zh: {sc.get('addressees_zh')} | scope.conditions_zh: {sc.get('conditions_zh')}"
             + _ev(sc.get("support"), seg0))
    po = c.get("population") or {}
    L.append(f"population.tags: {json.dumps(po.get('tags') or [])} | population.zh: {po.get('zh')}")
    L.append(f"strength.level: {st.get('level')} | strength.native_label: {st.get('native_label')} | "
             f"strength.note_zh: {st.get('note_zh')}")
    for i, k in enumerate(c.get("known_issues_zh") or []):
        L.append(f"known_issues_zh[{i}]: {k}")
    L.append("（立場，不在本輪修改）" + "; ".join(f"{s['concept']} {s['stance']}" for s in c.get("stances") or []))
    if c.get("alternatives"):
        L.append("alternatives: " + ", ".join(c["alternatives"]))
    return "\n".join(L)


def items(gid: str) -> None:
    from cekb.kb import load
    from cekb.corpus3 import segment_display
    g = _groups()[gid]
    rout, src = _doc_path(g["work"], g["batch"])
    doc = json.loads(src.read_text(encoding="utf-8"))
    want = set(g["claims"])
    cl = [c for c in doc["claims"] if c["id"] in want]
    kb = load()
    segs = []
    for c in cl:
        for s in c["segment_ids"]:
            if s not in segs:
                segs.append(s)
    print(f"# {gid} ({g['system']}) — batch {g['batch']} part {g['part']}: {len(cl)} claims, {len(segs)} segments\n")
    print("## 原文（AI 可用的部分；有些譯文應譯者要求不提供）\n")
    for s in segs:
        seg = kb.segments.get(s)
        print(segment_display(seg) if seg else f"## {s} (not found)")
        print()
    interp = {i["id"]: i for i in doc.get("interpretations") or []}
    used = [i for i in sorted({x for c in cl for x in (c.get("reading") or {}).get("interpretation_ids") or []}) if i in interp]
    if used:
        print("## 本批的注釋讀法紀錄")
        for i in used:
            it = interp[i]
            print(f"- {i}: {_cut(it.get('source_zh') or it.get('label_zh') or it.get('commentator_zh'), 60)} — "
                  f"{_cut(it.get('summary_zh') or it.get('statement_zh'), 200)}")
        print()
    print("## 主張（欄位路徑可直接用於 edits；〔status/layer 引文〕是該欄的證據）\n")
    for c in cl:
        print(_claim_view(c) + "\n")


# ------------------------------------------------------------------ edits

def _resolve(c: dict, path: str):
    """(container, key) for a dotted path with [i] indices; raises KeyError/IndexError/TypeError."""
    toks = re.findall(r"[^.\[\]]+|\[\d+\]", path)
    cur = c
    for t in toks[:-1]:
        cur = cur[int(t[1:-1])] if t.startswith("[") else cur[t]
    last = toks[-1]
    key = int(last[1:-1]) if last.startswith("[") else last
    if isinstance(key, int):
        cur[key]   # IndexError if absent
    elif not isinstance(cur, dict):
        raise TypeError(path)
    return cur, key


def _value_errs(path: str, v, pops: set, outs: set, jkinds: set, akinds: set, levels: set) -> str | None:
    leaf = path.split(".")[-1]
    if v is None:
        return None if path in NULLABLE else "value may not be null"
    if path == "population.tags":
        if not (isinstance(v, list) and v and all(t in pops for t in v)):
            return f"population.tags must be a non-empty list of population ids: {sorted(pops)}"
        return None
    if not isinstance(v, str) or not v.strip():
        return "value must be a non-empty string"
    if leaf == "direction" and v not in ENUMS["direction"]:
        return f"direction must be one of {sorted(ENUMS['direction'])}"
    if leaf == "outcome_type" and v not in outs:
        return f"outcome_type must be one of {sorted(outs)}"
    if leaf == "kind" and v not in (jkinds if path.startswith("justifications") else akinds):
        return "unknown kind"
    if path == "strength.level" and v not in levels:
        return f"strength.level must be one of {sorted(levels)}"
    if path == "interpretation_status" and v not in ENUMS["interpretation_status"]:
        return f"interpretation_status must be one of {sorted(ENUMS['interpretation_status'])}"
    if leaf == "status" and v not in ENUMS["status"]:
        return f"support.status must be one of {sorted(ENUMS['status'])}"
    return None


def _apply_edits(doc: dict, edits: list, gclaims: set) -> list[str]:
    """Apply edits in place (sets and evidence first, by the indices as printed; then removals; then additions)."""
    v = _vocab()
    pops, outs = {x["id"] for x in v["populations"]}, {x["id"] for x in v["outcome_types"]}
    jkinds = {x["id"] for x in v["justification_kinds"]}
    akinds = {"anthropological", "theological", "metaphysical", "social_order", "other"}
    levels = {x["id"] for x in v["strength_levels"]}
    claims = {c["id"]: c for c in doc["claims"]}
    errs, removals, adds = [], [], []
    for n, x in enumerate(edits):
        cid, op, path = x.get("claim_id"), x.get("op"), x.get("path") or ""
        tag = f"edit {n} ({cid} {op} {path})"
        if cid not in gclaims or cid not in claims:
            errs.append(f"{tag}: claim not in this group"); continue
        if op not in OPS:
            errs.append(f"{tag}: op must be one of {sorted(OPS)}"); continue
        if not any(re.fullmatch(p, path) for p in OPS[op]):
            errs.append(f"{tag}: path not editable with {op}; allowed patterns: {OPS[op]}"); continue
        if x.get("category") not in CATS:
            errs.append(f"{tag}: category must be one of {sorted(CATS)}")
        if not (x.get("basis_zh") or "").strip():
            errs.append(f"{tag}: basis_zh missing")
        c = claims[cid]
        try:
            if op == "add":
                cont = c.setdefault(path, [])
                val = x.get("value")
                if path == "known_issues_zh":
                    if not (isinstance(val, str) and val.strip()):
                        errs.append(f"{tag}: value must be a string"); continue
                elif not (isinstance(val, dict) and (val.get("statement_zh") or "").strip() and isinstance(val.get("support"), dict)):
                    errs.append(f"{tag}: value must be a full element object (statement_zh, support{{status, layer, evidence}}, "
                                "plus outcome_type+direction for a consequence, kind for a justification/assumption)"); continue
                adds.append((cont, val)); continue
            cont, key = _resolve(c, path)
            if op == "set":
                e = _value_errs(re.sub(r"\[\d+\]", "", path) if path.startswith(("scope", "population", "strength", "speech")) else path,
                                x.get("value"), pops, outs, jkinds, akinds, levels)
                if e:
                    errs.append(f"{tag}: {e}"); continue
                cont[key] = x.get("value")
            elif op == "remove":
                removals.append((cont, cont[key]))
            else:   # add_evidence
                ev = x.get("value")
                if not (isinstance(ev, dict) and ev.get("segment_id") and ev.get("role") in ("original", "translation", "commentary")
                        and (ev.get("quote") or "").strip()):
                    errs.append(f"{tag}: value must be {{segment_id, role (original|translation|commentary), quote}}"); continue
                cont[key].setdefault("evidence", []).append({k: ev[k] for k in ("segment_id", "role", "quote") if k in ev})
        except (KeyError, IndexError, TypeError):
            errs.append(f"{tag}: path does not exist on this claim"); continue
    for cont, obj in removals:
        for i, o in enumerate(cont):
            if o is obj:
                del cont[i]; break
    for cont, val in adds:
        cont.append(val)
    return errs


def _load_result(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check(path: str, quiet: bool = False) -> list[str]:
    from cekb.check3 import check_batch
    d = _load_result(path)
    g = _groups().get(d.get("group"))
    if not g:
        return [f"unknown group {d.get('group')}"]
    errs = [f"missing key {k}" for k in ("group", "model", "date", "reviewed", "edits") if k not in d]
    if errs:
        return errs
    if d["reviewed"] != len(g["claims"]):
        errs.append(f"reviewed must be {len(g['claims'])} (every claim of the group)")
    gcl = set(g["claims"])
    for f in d.get("flags") or []:
        if f.get("claim_id") not in gcl or not (f.get("issue_zh") or "").strip():
            errs.append(f"flag needs claim_id (of this group) and issue_zh: {str(f)[:80]}")
    rout, src = _doc_path(g["work"], g["batch"])
    doc = json.loads(src.read_text(encoding="utf-8"))
    if (OUT / f"{d['group']}.applied.json").exists():
        return errs   # already applied: the batch has changed since
    new = copy.deepcopy(doc)
    errs += _apply_edits(new, d["edits"], gcl)
    bf = json.loads((BATCHES / g["work"] / f"{g['batch']}.json").read_text(encoding="utf-8"))
    before = set(check_batch(copy.deepcopy(doc), bf)[0])
    after = check_batch(new, bf)[0]
    errs += [f"check-batch: {e}" for e in after if e not in before]
    return errs


def apply(dry: bool) -> None:
    from cekb.check3 import check_batch
    gs = _groups()
    tot = Counter()
    for p in sorted(OUT.glob("tf*.json")):
        if p.name.endswith(".applied.json"):
            continue
        d = _load_result(str(p))
        apf = OUT / f"{d.get('group')}.applied.json"
        if apf.exists():
            tot["already applied"] += 1; continue
        if check(str(p)):
            tot["invalid files"] += 1; print("invalid:", p.name); continue
        g = gs[d["group"]]
        tot["groups"] += 1
        if not d["edits"]:
            if not dry:
                apf.write_text(json.dumps({"group": d["group"], "edits": 0, "claims": []}, ensure_ascii=False) + "\n",
                               encoding="utf-8")
            continue
        rout, src = _doc_path(g["work"], g["batch"])
        doc = json.loads(src.read_text(encoding="utf-8"))
        bf = json.loads((BATCHES / g["work"] / f"{g['batch']}.json").read_text(encoding="utf-8"))
        before = set(check_batch(copy.deepcopy(doc), bf)[0])
        errs = _apply_edits(doc, d["edits"], set(g["claims"]))
        errs += [e for e in check_batch(doc, bf)[0] if e not in before]
        if errs:
            tot["failed groups"] += 1; print("failed:", d["group"], errs[0][:160]); continue
        by_claim = defaultdict(list)
        for x in d["edits"]:
            by_claim[x["claim_id"]].append(x)
        for c in doc["claims"]:
            xs = by_claim.get(c["id"])
            if not xs:
                continue
            cur = (c.setdefault("provenance", {}).get("curation") or {})
            note = f"文字修正（{d['group']}）：{_cut(xs[0]['basis_zh'], 100)}" + (f"（共 {len(xs)} 處）" if len(xs) > 1 else "")
            c["provenance"]["curation"] = {"by": f"agent:{d['model']}", "date": d["date"],
                                           "notes_zh": (cur.get("notes_zh") + " ／ " if cur.get("notes_zh") else "") + note}
        tot["edits"] += len(d["edits"])
        tot["claims edited"] += len(by_claim)
        for x in d["edits"]:
            tot[f"cat:{x['category']}"] += 1
        if dry:
            continue
        backup = rout.with_name(f"{g['batch']}.pretext.json")
        if not backup.exists():
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(src.read_bytes())
        rout.parent.mkdir(parents=True, exist_ok=True)
        rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        apf.write_text(json.dumps({"group": d["group"], "edits": len(d["edits"]), "claims": sorted(by_claim)},
                                  ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(tot, ensure_ascii=False), "(dry run)" if dry else "")


def summary() -> None:
    gs = _groups()
    done, cats, flags, edited, reviewed = [], Counter(), [], 0, 0
    per_sys = defaultdict(Counter)
    for p in sorted(OUT.glob("tf*.applied.json")):
        gid = p.name.split(".")[0]
        d = _load_result(str(OUT / f"{gid}.json"))
        g = gs[gid]
        done.append(gid)
        reviewed += d["reviewed"]
        a = json.loads(p.read_text(encoding="utf-8"))
        edited += len(a.get("claims") or [])
        per_sys[g["system"]]["reviewed"] += d["reviewed"]
        per_sys[g["system"]]["edited"] += len(a.get("claims") or [])
        for x in d["edits"]:
            cats[x["category"]] += 1
        flags += [{"group": gid, **f} for f in d.get("flags") or []]
    tot_claims = sum(len(g["claims"]) for g in gs.values())
    out = {"date": "2026-12-24", "groups_total": len(gs), "groups_done": len(done), "claims_total": tot_claims,
           "claims_reviewed": reviewed, "claims_edited": edited, "edits": sum(cats.values()),
           "edits_by_category": dict(cats.most_common()),
           "by_system": {s: dict(c) for s, c in per_sys.items()}, "flags": len(flags)}
    (ROOT / "data/analysis/textfix.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (ROOT / "work/phase3/textfix-flags.json").write_text(json.dumps({"flags": flags}, ensure_ascii=False, indent=1) + "\n",
                                                          encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


def main(argv: list[str]) -> None:
    if not argv:
        print(__doc__); return
    cmd = argv[0]
    if cmd == "groups":
        groups(int(argv[argv.index("--size") + 1]) if "--size" in argv else 45)
    elif cmd == "items":
        items(argv[1])
    elif cmd == "check":
        errs = check(argv[1])
        print("\n".join(errs[:40]) if errs else "OK")
    elif cmd == "apply":
        apply("--dry-run" in argv)
    elif cmd == "summary":
        summary()
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
