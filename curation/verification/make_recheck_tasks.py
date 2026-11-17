"""Build task files for the second (re-check) verification round.

Each claim task contains: the REVISED claim, the current source texts, the
first-round audit findings and the curator's stated resolution. Each relation
task contains the revised relation plus both claims. Re-checkers verify the
fixes and look for problems the revision introduced.

Run:  python3 curation/verification/make_recheck_tasks.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cekb.kb import load  # noqa: E402
from cekb.util import load_json  # noqa: E402

OUT = ROOT / "curation" / "verification" / "tasks-recheck"
RESULTS = ROOT / "curation" / "verification" / "results.json"


def _j(o) -> str:
    return json.dumps(o, ensure_ascii=False, indent=1)


def _interp_ids(obj) -> set[str]:
    found = set()
    if isinstance(obj, dict):
        if "interpretation_id" in obj:
            found.add(obj["interpretation_id"])
        for v in obj.values():
            found |= _interp_ids(v)
    elif isinstance(obj, list):
        for v in obj:
            found |= _interp_ids(v)
    return found


def sources(kb, seg_ids, extra_ids=()) -> str:
    parts = ["## Source texts (the ONLY material you may rely on)",
             "Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = "
             "translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's "
             "集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.",
             ""]
    ids = set(extra_ids)
    for s in seg_ids:
        for role in ("original", "translation"):
            t = kb.segment_text(s, role)
            if t:
                parts += [f"### {s}/{role}", t, ""]
        com = kb.segment_commentary(s)
        if com:
            parts += [f"### {s}/commentary", com, ""]
        ids |= {i for i, it in kb.interpretations.items() if s in it["segment_ids"]}
    for i in sorted(ids):
        it = kb.interpretations[i]
        who = kb.registry.get(it["interpreter"], {}).get("name_zh", it["interpreter"])
        loc = it["location"]
        where = loc.get("url") or loc.get("segment_id") or loc.get("source_id")
        parts += [f"### {i}  (interpreter: {who}; community: {kb.community_of(i)}; location: {where})",
                  it["quote"], ""]
    return "\n".join(parts)


def main() -> None:
    kb = load()
    res = load_json(RESULTS)
    OUT.mkdir(exist_ok=True)
    for cid, audits in res["claims"].items():
        c = kb.claims[cid]
        shown = {k: v for k, v in c.items() if k != "provenance"}
        shown["curation_notes_zh"] = c["provenance"]["curation"]["notes_zh"]
        prior = []
        for a in audits:
            for n, i in enumerate(a["issues"], 1):
                prior.append({"auditor": a["auditor"].split(" ")[0], "n": n, **i})
        body = [f"# Re-check of revised claim: {cid}", "",
                "## The REVISED claim", "```json", _j(shown), "```", "",
                "## First-round audit findings (against the PREVIOUS version)", "```json", _j(prior), "```", "",
                "## Curator's stated resolution", res["resolutions"].get(cid, "(none)"), "",
                "## Curator's general policy on declined findings", res.get("resolution_policy_zh", ""), "",
                sources(kb, c["segment_ids"], _interp_ids(c))]
        (OUT / f"claim-{cid}.md").write_text("\n".join(body), encoding="utf-8")
    for rid, rel in kb.relations.items():
        a, b = kb.claims[rel["a"]], kb.claims[rel["b"]]
        strip = lambda c: {k: v for k, v in c.items() if k != "provenance"}  # noqa: E731
        body = [f"# Re-check of comparison: {rid}", "",
                "## The comparison record (curator's assessment + blind-check summary)", "```json", _j(rel), "```", "",
                "## Claim A", "```json", _j(strip(a)), "```", "",
                "## Claim B", "```json", _j(strip(b)), "```", "",
                sources(kb, sorted(set(a["segment_ids"]) | set(b["segment_ids"])), _interp_ids(a) | _interp_ids(b))]
        (OUT / f"relation-{rid}.md").write_text("\n".join(body), encoding="utf-8")
    print(f"wrote {len(res['claims'])} claim and {len(kb.relations)} relation tasks to {OUT}")


if __name__ == "__main__":
    main()
