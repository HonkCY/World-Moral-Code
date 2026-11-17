"""Phase 2: blind, dimension-by-dimension re-assessment tasks for every comparison.

Assessors see the taxonomy definitions (docs/relation-taxonomy.md sections 2-4,
without the worked examples that state the curator's own conclusions), both
claims as currently stored, and the source texts. They do NOT see any earlier
assessment, blind-check result or curator note on the relation.

Run:  python3 curation/phase2/make_blind_tasks.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "curation" / "verification"))
from make_recheck_tasks import _interp_ids, _j, sources  # noqa: E402

from cekb.kb import load  # noqa: E402

OUT = ROOT / "curation" / "phase2" / "blind" / "tasks"


def definitions() -> str:
    doc = (ROOT / "docs" / "relation-taxonomy.md").read_text(encoding="utf-8")
    start = doc.index("## 2. 模型")
    end = doc.index("## 5. 歷史與相容")
    return doc[start:end].strip()


def main() -> None:
    kb = load()
    OUT.mkdir(parents=True, exist_ok=True)
    defs = definitions()
    strip = lambda c: {k: v for k, v in c.items() if k != "provenance" and not k.startswith("_")}  # noqa: E731
    for rid, rel in kb.relations.items():
        a, b = kb.claims[rel["a"]], kb.claims[rel["b"]]
        body = [f"# Blind comparison task: {rid}", "",
                f"Comparison question as originally posed by the curator (it may itself be badly posed): {rel['question_zh']}", "",
                "## Definitions you must apply", defs, "",
                "## Claim A", "```json", _j(strip(a)), "```", "",
                "## Claim B", "```json", _j(strip(b)), "```", "",
                sources(kb, sorted(set(a["segment_ids"]) | set(b["segment_ids"])), _interp_ids(a) | _interp_ids(b))]
        (OUT / f"{rid}.md").write_text("\n".join(body), encoding="utf-8")
    print(f"wrote {len(kb.relations)} tasks to {OUT}")


if __name__ == "__main__":
    main()
