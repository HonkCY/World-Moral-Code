"""Human review log (append-only). Kept separate from AI curation on purpose.

    python -m cekb review clm.analects.02.07.a --decision accept --reviewer honk --note "..."

Decisions never overwrite data; the review site shows the latest human decision
next to the AI-agent assessment so the two can be compared.
"""

from __future__ import annotations

import json

from .kb import load
from .util import DATA, now_iso

LOG = DATA / "reviews.jsonl"


def record(record_id: str, decision: str, reviewer: str, note: str = "") -> None:
    kb = load()
    known = set(kb.claims) | set(kb.relations) | set(kb.interpretations) | set(kb.failures)
    if record_id not in known:
        raise SystemExit(f"unknown record id: {record_id}")
    entry = {"record_id": record_id, "decision": decision, "reviewer": f"human:{reviewer}",
             "note": note, "at": now_iso()}
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"recorded {decision} for {record_id}")
