"""Build round-3 fix tasks from the re-check journal.

An item is outstanding when either re-checker judged a first-round finding
not fixed / partially fixed / declined without good reason, or reported a
new issue. Run:  python3 curation/round3/make_tasks.py [claims|relations]
(relation tasks are built after the claim revisions are applied, so they show the revised claims)
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "curation" / "verification"))
from make_recheck_tasks import _interp_ids, _j, sources  # noqa: E402

from cekb.kb import load  # noqa: E402
from cekb.util import load_json  # noqa: E402

V = ROOT / "curation" / "verification"
OUT = ROOT / "curation" / "round3" / "tasks"
OPEN = ("not_fixed", "partially_fixed", "declined_unjustified")


def recheck_results() -> list[dict]:
    lines = (V / "recheck_workflow_journal.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(ln)["result"] for ln in lines if ln.strip() and json.loads(ln)["type"] == "result"]


def outstanding() -> tuple[dict, dict]:
    first = load_json(V / "results.json")["claims"]
    claims, rels = defaultdict(list), defaultdict(list)
    by_claim = defaultdict(list)
    for r in recheck_results():
        if "claim_id" in r:
            by_claim[r["claim_id"]].append(r)
        else:
            for k, i in enumerate(r["issues"], 1):
                rels[r["relation_id"]].append({"item": f"R{len(rels[r['relation_id']]) + 1}", **i})
    for cid, rs in by_claim.items():
        prior = {}
        for a in first.get(cid, []):
            for n, i in enumerate(a["issues"], 1):
                prior[(a["auditor"].split(" ")[0], n)] = i
        verdicts = defaultdict(list)
        for r in rs:
            for p in r["prior"]:
                verdicts[(p["auditor"].split(" ")[0], p["n"])].append(p)
        for key, ps in sorted(verdicts.items()):
            if any(p["status"] in OPEN for p in ps) and key in prior:
                claims[cid].append({"item": f"P-{key[0].replace('claude-', '')}-{key[1]}",
                                    "first_round_finding": prior[key],
                                    "recheck": [{"status": p["status"], "comment_zh": p["comment_zh"]} for p in ps]})
        k = 0
        for r in rs:
            for i in r["new_issues"]:
                k += 1
                claims[cid].append({"item": f"N{k}", "new_issue": i})
    return claims, rels


def main() -> None:
    kb = load()
    claims, rels = outstanding()
    only = sys.argv[1] if len(sys.argv) > 1 else None   # "claims" | "relations" | None (both)
    if only == "relations":
        claims = {}
    elif only == "claims":
        rels = {}
    OUT.mkdir(parents=True, exist_ok=True)
    for cid, items in claims.items():
        c = {k: v for k, v in kb.claims[cid].items() if not k.startswith("_")}
        body = [f"# Round-3 fix task: {cid}", "",
                "## Current claim (data/claims, exactly as stored)", "```json", _j(c), "```", "",
                f"## Outstanding items ({len(items)})",
                "P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. "
                "N* = a new issue raised by a re-checker. Items may duplicate each other.",
                "```json", _j(items), "```", "",
                sources(kb, c["segment_ids"], _interp_ids(c))]
        (OUT / f"claim-{cid}.md").write_text("\n".join(body), encoding="utf-8")
    for rid, items in rels.items():
        rel = {k: v for k, v in kb.relations[rid].items() if not k.startswith("_")}
        a, b = kb.claims[rel["a"]], kb.claims[rel["b"]]
        strip = lambda x: {k: v for k, v in x.items() if k != "provenance" and not k.startswith("_")}  # noqa: E731
        body = [f"# Round-3 fix task: {rid}", "",
                "## Current comparison record (data/relations.json, exactly as stored)", "```json", _j(rel), "```", "",
                f"## Outstanding items ({len(items)}) — from two re-checkers; may duplicate", "```json", _j(items), "```", "",
                "## Claim A (current)", "```json", _j(strip(a)), "```", "",
                "## Claim B (current)", "```json", _j(strip(b)), "```", "",
                sources(kb, sorted(set(a["segment_ids"]) | set(b["segment_ids"])), _interp_ids(a) | _interp_ids(b))]
        (OUT / f"relation-{rid}.md").write_text("\n".join(body), encoding="utf-8")
    print(json.dumps({"claims": {k: len(v) for k, v in sorted(claims.items())},
                      "relations": {k: len(v) for k, v in sorted(rels.items())}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
