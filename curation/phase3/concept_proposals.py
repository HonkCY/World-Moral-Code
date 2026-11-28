"""Collect the concepts extraction agents proposed (stances on "proposed:<label>") for consolidation.

    python3 curation/phase3/concept_proposals.py          → work/phase3/concept-proposals.json

The consolidation decision is written to data/ontology/proposal-map.json:
    {"map": {"proposed:<label>": "<existing concept id>" | "<new concept id>"},
     "new_concepts": [{"id", "domain", "label_zh", "label_en", "definition_zh", "from": [labels…]}]}
curation/phase3/build_ontology.py adds new_concepts to the ontology (origin "proposals-v1") and
curation/phase3/merge.py rewrites the stances of merged claims through the map (the raw outputs in
runs/ keep the original proposal; the claim's stance note records it).
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / "runs" / "phase3"


def main() -> int:
    props = defaultdict(lambda: {"count": 0, "domains": defaultdict(int), "definitions": set(), "whys": set(),
                                 "examples": [], "stances": defaultdict(int)})
    seen_batches = set()
    # revised batches first, so that a batch's revision wins over its original extraction
    for p in sorted((RUNS / "revise").glob("*/*.json")) + sorted((RUNS / "extract").glob("*/*.json")):
        if p.name.endswith((".patch.json", ".resolutions.json")):
            continue
        key = (p.parent.name, p.name)
        if key in seen_batches:
            continue
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        seen_batches.add(key)
        for c in doc.get("claims", []):
            cps = {cp["label_zh"]: cp for cp in c.get("concept_proposals", [])}
            for st in c.get("stances", []):
                if not st["concept"].startswith("proposed:"):
                    continue
                label = st["concept"].split(":", 1)[1]
                e = props[label]
                e["count"] += 1
                e["stances"][st["stance"]] += 1
                cp = cps.get(label) or next(iter(cps.values()), None)
                if cp:
                    e["domains"][cp.get("domain", "?")] += 1
                    if cp.get("definition_zh"):
                        e["definitions"].add(cp["definition_zh"])
                    if cp.get("why_zh"):
                        e["whys"].add(cp["why_zh"])
                if len(e["examples"]) < 4:
                    e["examples"].append({"claim": c["id"], "title": c.get("title_zh", ""),
                                          "principle": c["principle"]["statement_zh"][:120]})
    out = []
    for label, e in sorted(props.items(), key=lambda x: -x[1]["count"]):
        out.append({"label_zh": label, "count": e["count"], "domains": dict(e["domains"]),
                    "stances": dict(e["stances"]), "definitions": sorted(e["definitions"])[:4],
                    "whys": sorted(e["whys"])[:3], "examples": e["examples"]})
    path = ROOT / "work" / "phase3" / "concept-proposals.json"
    path.write_text(json.dumps({"proposals": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(out)} distinct proposed concepts, {sum(x['count'] for x in out)} stances → {path.relative_to(ROOT)}")
    for x in out[:25]:
        print(f"  {x['count']:>4}  {x['label_zh']}  {x['domains']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
