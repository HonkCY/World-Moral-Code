"""Concepts, stances and population for the 33 curated phase-1 claims, which were written before the concept list existed.

    python3 curation/phase3/phase1_tags.py        then merge_analysis.py, stats, site

The phase-1 records are immutable: the tags go to data/claims/annotations/phase1.json, which cekb/kb.py merges at load time only
where a field is absent. Every tagged claim is also placed in a cluster of that concept (runs/phase3/analysis/update/).
Tags chosen by one AI reader from the claim and its source; no second reader. "V" / "P" after the cluster = variant / peripheral.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
RUN = ROOT / "runs/phase3/analysis"
OUT = ROOT / "data/claims/annotations/phase1.json"
FIT = {"V": "variant", "P": "peripheral"}

CH, ALL, AD = ["children"], ["all_people"], ["adherents"]
T = {   # claim: (population, "concept=stance@cluster[V|P] ...")
    "an0205.a": (CH, "family.filial_piety=require@07 social.ritual_propriety=require@13 death.funeral=require@01 death.ancestor_rites=require@01"),
    "an0205.b": (CH, "family.filial_piety=define@14 social.ritual_propriety=require@13 family.obedience_parents=define@11V"),
    "an0206.a": (CH, "family.filial_piety=define@08 health.body_care=recommend@01V"),
    "an0206.b": (CH, "family.filial_piety=require@08V"),
    "an0206.c": (CH, "family.filial_piety=define@08V"),
    "an0207.a": (CH, "family.filial_piety=define@29 relationships.respect=require@10V"),
    "an0208.a": (CH, "family.filial_piety=define@29"),
    "an0208.b": (CH, "family.filial_piety=define@29"),
    "an0208.c": (CH, "family.filial_piety=define@14 family.obedience_parents=require@06"),
    "an1436.a": (ALL, "relationships.enemies=require@19V relationships.retaliation=define@20 relationships.gratitude=require@02"),
    "an1436.b": (ALL, "relationships.enemies=define@19V relationships.gratitude=require@02 justice.fairness=praise@29"),
    "an1523.a": (ALL, "relationships.golden_rule=require@01"),
    "an1523.b": (ALL, "relationships.golden_rule=define@04 self.core_virtue=define@19"),
    "m2a6.a": (ALL, "self.conscience=define@07 self.cultivation=recommend@22 relationships.compassion=recommend@08"),
    "m2a6.b": (["scholars"], "self.conscience=define@07 self.cultivation=recommend@22"),
    "m4a17.a": (["men", "women"], "social.ritual_propriety=require@07 sexuality.modesty=require@13 meta.exceptions=require@01 life.saving_life=require@16V"),
    "m4a17.b": (ALL, "meta.exceptions=define@01 social.ritual_propriety=define@07 self.mean=define@02"),
    "m4a26.a": (CH, "family.filial_piety=rank@11 family.ancestors=rank@07 sexuality.procreation=rank@01"),
    "m4a26.b": (CH, "family.filial_piety=define@11 family.ancestors=require@07 sexuality.procreation=require@01 family.obedience_parents=define@11"),
    "m4a26.c": (CH, "meta.exceptions=define@03 sexuality.marriage=define@27V"),
    "m6a10.a": (ALL, "self.core_virtue=rank@23 courage.martyrdom=praise@05"),
    "mt0510.a": (AD, "courage.persecution=praise@04 mind.joy=recommend@04"),
    "mt0538.a": (AD, "war.nonresistance=require@01 relationships.enemies=require@03 relationships.retaliation=prohibit@02 generosity.giving=require@18"),
    "mt0538.augustine": (AD, "war.nonresistance=define@08V mind.intention=define@05V"),
    "mt0538.aquinas": (AD, "war.nonresistance=define@08 mind.intention=define@05V"),
    "mt0538.ccc": (AD, "relationships.enemies=require@32V war.nonresistance=require@01V life.self_defense=permit@05V"),
    "mt0538.luther": (AD, "war.nonresistance=define@08P"),
    "mt0538.mennonite": (AD, "war.nonresistance=require@03V war.peacemaking=require@09V"),
    "mt0538.tolstoy": (AD, "war.nonresistance=require@01V"),
    "mt0543.a": (AD, "relationships.enemies=require@32 worship.prayer=require@78"),
    "mt0548.a": (AD, "self.exemplar=recommend@02V"),
    "mt0601.a": (AD, "generosity.motive=require@05 worship.sincerity=require@01"),
    "mt0712.a": (ALL, "relationships.golden_rule=require@02"),
}


def main() -> None:
    from cekb.kb import load
    kb = load()
    untagged = {i for i, c in kb.claims.items() if not c.get("_file", "").rsplit("/", 1)[-1].startswith("p3-")}
    assert untagged == {"clm." + k for k in T}, untagged ^ {"clm." + k for k in T}
    ann, place = {}, {}
    for k, (pop, tags) in T.items():
        cid, sts = "clm." + k, []
        for t in tags.split():
            head, clu = t.split("@")
            con, st = head.split("=")
            fit = FIT.get(clu[-1], "core")
            sts.append({"concept": con, "stance": st})
            place.setdefault(con, []).append((f"clu.{con}.{clu[:2]}", cid, fit))
        ann[cid] = {"stances": sts, "population": {"tags": pop}}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({"note": "Tags added in phase 3 to the immutable phase-1 claims (curation/phase3/phase1_tags.py). "
                               "AI reader, not human-reviewed.", "model": "claude-opus-5-6", "date": "2026-12-26",
                               "annotations": ann}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    from cekb import analysis as AN
    kb = load()
    for con, xs in place.items():
        doc = None
        for sub in ("update", "revise", "concepts"):     # same order as merge_analysis.py
            p = RUN / sub / f"{con}.json"
            if not p.exists():
                continue
            cand = json.loads(p.read_text(encoding="utf-8"))
            by = {c["id"]: c for c in cand["clusters"]}
            if any(q not in by for q, _, _ in xs):
                continue
            for q, cid, fit in xs:
                if all(m["claim_id"] != cid for m in by[q]["members"]):
                    by[q]["members"].append({"claim_id": cid, "fit": fit})
            errs, _ = AN.check_concept_file(kb, cand)
            if not errs:
                doc = cand
                break
            print(con, sub, errs[:3])
        if not doc:
            raise SystemExit(f"{con}: no analysis file could take the new members")
        (RUN / "update" / f"{con}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(ann), "claims tagged;", sum(map(len, place.values())), "tags in", len(place), "concepts")


if __name__ == "__main__":
    main()
