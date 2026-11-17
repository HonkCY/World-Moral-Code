"""Phase 2 independent content review (D1) task files.

Relation tasks: the full v2 record (minus earlier blind summaries), both claims,
sources and the taxonomy. Topic tasks: the topic, its members, the titles of
all other claims (to spot omissions) and sources. Run:
    python3 curation/phase2/make_review_tasks.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "curation" / "verification"))
from make_recheck_tasks import _interp_ids, _j, sources  # noqa: E402

from cekb.kb import load  # noqa: E402

OUT = ROOT / "curation" / "phase2" / "review" / "tasks"


def strip(c):
    return {k: v for k, v in c.items() if k != "provenance" and not k.startswith("_")}


def main() -> None:
    kb = load()
    OUT.mkdir(parents=True, exist_ok=True)
    taxonomy = (ROOT / "docs" / "relation-taxonomy.md").read_text(encoding="utf-8")
    for rid, rel in kb.relations.items():
        a, b = kb.claims[rel["a"]], kb.claims[rel["b"]]
        r = {k: v for k, v in rel.items() if not k.startswith("_")}
        body = [f"# Content review: comparison {rid}", "",
                "## The comparison record under review (relation model v2)", "```json", _j(r), "```", "",
                "## Claim A", "```json", _j(strip(a)), "```", "", "## Claim B", "```json", _j(strip(b)), "```", "",
                "## Relation model definitions (docs/relation-taxonomy.md)", taxonomy, "",
                sources(kb, sorted(set(a["segment_ids"]) | set(b["segment_ids"])), _interp_ids(a) | _interp_ids(b))]
        (OUT / f"relation-{rid}.md").write_text("\n".join(body), encoding="utf-8")
    for tid, t in kb.topics.items():
        members = [kb.claims[m["claim_id"]] for m in t["members"]]
        others = [{"id": c["id"], "title_zh": c["title_zh"], "principle": c["principle"]["statement_zh"]}
                  for c in kb.claims.values() if c["id"] not in {m["claim_id"] for m in t["members"]}]
        segs = sorted({s for c in members for s in c["segment_ids"]})
        ids = set()
        for c in members:
            ids |= _interp_ids(c)
        body = [f"# Content review: topic {tid}", "",
                "Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence "
                "quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership "
                "asserts nothing about how members relate to each other.", "",
                "## Topic under review", "```json", _j(t), "```", "",
                "## Member claims", "```json", _j([strip(c) for c in members]), "```", "",
                "## All other claims (titles and principles only, to check for clear omissions)", "```json", _j(others), "```", "",
                sources(kb, segs, ids)]
        (OUT / f"topic-{tid}.md").write_text("\n".join(body), encoding="utf-8")
    print(f"wrote {len(kb.relations)} relation and {len(kb.topics)} topic tasks to {OUT}")


if __name__ == "__main__":
    main()
