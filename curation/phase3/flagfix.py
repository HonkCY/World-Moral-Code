"""Apply the hand decisions on the claim-text pass's structural flags (work/phase3/textfix-flags.json).

    python3 curation/phase3/flagfix.py apply [--dry-run]     runs/phase3/flagfix/ff*.json -> revise batches
    python3 curation/phase3/flagfix.py summary               -> data/analysis/flagfix.json (audit page)

Decision file: {"group", "model", "date", "items": [{"flag"?, "claim_id", "decision": "fixed"|"no_change", "basis_zh",
"ops": [...]}]}. "flag" is the index in textfix-flags.json; items without it are related corrections found on the way.
ops: ["rm", concept] | ["st", concept, new_stance] | ["rep", concept, new_concept, new_stance, domain, definition_zh, why_zh] | ["type", claim_type] |
["pop", [ids]] ([] = the text names a group the population list has no id for) | ["set", path, value] |
["sub", path, old, new] | ["note", text] | ["int", interpretation_id, old, new] (summary_zh) | ["del"].
Every changed batch must still pass check-batch (no new errors); backup <batch>.preflag.json. Removed / replaced stances are
recorded in runs/phase3/conceptfix/<group>.applied.json so that `conceptfix.py prune` updates the concept analyses.
"""
from __future__ import annotations

import copy
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conceptfix as CF  # noqa: E402
import textfix as TF  # noqa: E402

OUT = ROOT / "runs/phase3/flagfix"
FLAGS = ROOT / "work/phase3/textfix-flags.json"


def _files():
    return [p for p in sorted(OUT.glob("ff*.json")) if not p.name.endswith(".applied.json")]


def _op(doc, c, op, log):
    k = op[0]
    sts = c["stances"]
    if k in ("rm", "st", "rep"):
        hit = [s for s in sts if s["concept"] == op[1]]
        if not hit:
            raise ValueError(f"no stance on {op[1]}")
        if k == "rm":
            if len(sts) == len(hit):
                raise ValueError("would remove the last stance")
            c["stances"] = [s for s in sts if s["concept"] != op[1]]
            log.append({"claim_id": c["id"], "concept": op[1], "action": "remove"})
        elif k == "st":
            if hit[0]["stance"] == op[2]:
                raise ValueError("stance unchanged")
            log.append({"claim_id": c["id"], "concept": op[1], "action": "restance", "old_stance": hit[0]["stance"],
                        "new_stance": op[2]})
            hit[0]["stance"] = op[2]
        else:
            hit[0]["concept"], hit[0]["stance"] = op[2], op[3]
            cps = [x for x in c.get("concept_proposals") or [] if "proposed:" + x["label_zh"] != op[1]]
            if op[2].startswith("proposed:"):
                cps.append({"label_zh": op[2].split(":", 1)[1], "domain": op[4], "definition_zh": op[5], "why_zh": op[6]})
            c["concept_proposals"] = cps
            log.append({"claim_id": c["id"], "concept": op[1], "action": "replace", "new_concept": op[2],
                        "new_stance": op[3]})
    elif k == "type":
        c["claim_type"] = op[1]
    elif k == "pop":
        c["population"]["tags"] = op[1]
    elif k == "set":
        cont, key = TF._resolve(c, op[1])
        cont[key] = op[2]
    elif k == "sub":
        cont, key = TF._resolve(c, op[1])
        if op[2] not in cont[key]:
            raise ValueError(f"text not found in {op[1]}: {op[2]}")
        cont[key] = cont[key].replace(op[2], op[3])
    elif k == "note":
        c.setdefault("known_issues_zh", []).append(op[1])
    elif k == "int":
        i = next((i for i in doc["interpretations"] if i["id"] == op[1]), None)
        if not i or op[2] not in i["summary_zh"]:
            raise ValueError(f"interpretation text not found: {op[1]}")
        i["summary_zh"] = i["summary_zh"].replace(op[2], op[3])
    elif k == "del":
        doc["claims"] = [x for x in doc["claims"] if x["id"] != c["id"]]
    else:
        raise ValueError(f"unknown op {k}")


def apply(dry: bool) -> None:
    from cekb.check3 import check_batch
    from cekb.kb import load
    kb = load()
    for p in _files():
        d = json.loads(p.read_text(encoding="utf-8"))
        apf = OUT / f"{d['group']}.applied.json"
        if apf.exists():
            print(d["group"], "already applied"); continue
        by, bad, log, tot = defaultdict(list), [], [], Counter()
        for it in d["items"]:
            tot[it["decision"]] += 1
            if not it.get("basis_zh"):
                bad.append((it["claim_id"], "no basis"))
            if it["claim_id"] not in kb.claims:
                bad.append((it["claim_id"], "not in the KB")); continue
            if it.get("ops"):
                by[CF._work_batch(kb, kb.claims[it["claim_id"]])].append(it)
        docs = {}
        for (w, b), items in by.items():
            rout, src = TF._doc_path(w, b)
            doc = json.loads(src.read_text(encoding="utf-8"))
            bf = json.loads((TF.BATCHES / w / f"{b}.json").read_text(encoding="utf-8"))
            before = set(check_batch(copy.deepcopy(doc), bf)[0])
            for it in items:
                c = next((x for x in doc["claims"] if x["id"] == it["claim_id"]), None)
                if c is None:
                    bad.append((it["claim_id"], f"not in batch {w}/{b}")); continue
                for op in it["ops"]:
                    try:
                        _op(doc, c, op, log); tot["op:" + op[0]] += 1
                    except (ValueError, KeyError, IndexError, TypeError) as e:
                        bad.append((it["claim_id"], op[:2], repr(e)))
                cur = c.setdefault("provenance", {}).get("curation") or {}
                c["provenance"]["curation"] = {"by": f"agent:{d['model']}", "date": d["date"], "notes_zh":
                                               (cur["notes_zh"] + " ／ " if cur.get("notes_zh") else "")
                                               + f"結構旗標處理（{d['group']}）：{it['basis_zh']}"}
            bad += [(f"{w}/{b}", e) for e in check_batch(doc, bf)[0] if e not in before]
            docs[(w, b)] = (rout, src, doc)
        print(d["group"], dict(tot), "batches", len(docs), "works", " ".join(sorted({w for w, _ in docs})))
        if bad:
            print("NOT APPLIED:", *bad[:40], sep="\n  "); continue
        if dry:
            continue
        for rout, src, doc in docs.values():
            backup = rout.with_name(rout.stem + ".preflag.json")
            rout.parent.mkdir(parents=True, exist_ok=True)
            if not backup.exists():
                backup.write_bytes(src.read_bytes())
            rout.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        if log:
            (CF.OUT / f"{d['group']}.applied.json").write_text(json.dumps(
                {"group": d["group"], "applied": log, "skipped": []}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        apf.write_text(json.dumps({"group": d["group"], "counts": dict(tot)}, ensure_ascii=False) + "\n", encoding="utf-8")


def summary() -> None:
    n = len(json.loads(FLAGS.read_text(encoding="utf-8"))["flags"])
    seen, dec, extra = {}, Counter(), 0
    for p in _files():
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("separate"):       # a later correction round, not part of the flag work the audit page reports
            continue
        for it in d["items"]:
            if it.get("flag") is None:
                extra += 1
            elif it["flag"] not in seen:
                seen[it["flag"]] = it["decision"]
    dec.update(seen.values())
    out = {"flags": n, "decided": len(seen), "fixed": dec["fixed"], "no_change": dec["no_change"], "related_items": extra}
    (ROOT / "data/analysis/flagfix.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["apply"]:
        apply("--dry-run" in sys.argv)
    elif sys.argv[1:2] == ["summary"]:
        summary()
    else:
        print(__doc__)
