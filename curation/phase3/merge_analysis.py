"""Merge per-concept analyses, term alignments, burden scenarios and topics into data/.

    python3 curation/phase3/merge_analysis.py

Sources (raw agent outputs, never modified):
  runs/phase3/analysis/concepts/<concept>.json   (+ revise/<concept>.json preferred when it passes; update/<concept>.json,
                                                  written by conceptfix.py prune, preferred over both)
  runs/phase3/analysis/terms/<system>.json        {"system", "terms": [...], "comparisons": [...]}
  runs/phase3/analysis/term-comparisons/*.json    {"comparisons": [...]}
  runs/phase3/analysis/burden/*.json              {"scenarios": [...]}
  runs/phase3/analysis/topics/*.json              {"topics": [...]}
Targets: data/analysis/{clusters,comparisons,conflicts,burden}.json, data/ontology/alignments.json, data/topics3.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from cekb import analysis as AN  # noqa: E402
from cekb.kb import load  # noqa: E402
from cekb.util import DATA  # noqa: E402

RUN = ROOT / "runs" / "phase3" / "analysis"


def _read(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _write(path: Path, key: str, items: list, note: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps({"note": note}, ensure_ascii=False)[:-1] + f', "{key}": [\n')
        fh.write(",\n".join(json.dumps(x, ensure_ascii=False) for x in items))
        fh.write("\n]}\n")


def main() -> int:
    kb = load()
    clusters, comparisons, conflicts, problems = [], [], [], []
    cdir = RUN / "concepts"
    for p in sorted(cdir.glob("*.json")) if cdir.exists() else []:
        con = p.stem
        chosen = None
        for cand in (RUN / "update" / f"{con}.json", RUN / "revise" / f"{con}.json", p):
            doc = _read(cand)
            if doc is None:
                continue
            errs, _ = AN.check_concept_file(kb, doc)
            if errs:
                problems.append({"concept": con, "file": str(cand.relative_to(ROOT)), "errors": errs[:10]})
                continue
            chosen = doc
            break
        if not chosen:
            continue
        clusters += chosen.get("clusters", [])
        if chosen.get("comparison"):
            comparisons.append(chosen["comparison"])
        conflicts += chosen.get("conflicts", [])
    note = "AI analysis (整理者的分析), merged by curation/phase3/merge_analysis.py from runs/phase3/analysis/. Not human-reviewed."
    _write(DATA / "analysis" / "clusters.json", "clusters", clusters, note)
    _write(DATA / "analysis" / "comparisons.json", "comparisons", comparisons, note)
    _write(DATA / "analysis" / "conflicts.json", "conflicts", conflicts, note)
    terms, tcmps = [], []
    for p in sorted((RUN / "terms").glob("*.json")) if (RUN / "terms").exists() else []:
        doc = _read(p) or {}
        terms += doc.get("terms", [])
        tcmps += doc.get("comparisons", [])
    for p in sorted((RUN / "term-comparisons").glob("*.json")) if (RUN / "term-comparisons").exists() else []:
        tcmps += (_read(p) or {}).get("comparisons", [])
    if terms or tcmps:
        path = DATA / "ontology" / "alignments.json"
        with open(path, "w", encoding="utf-8") as fh:
            json.dump({"note": note, "terms": terms, "comparisons": tcmps}, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    burden = []
    for p in sorted((RUN / "burden").glob("*.json")) if (RUN / "burden").exists() else []:
        burden += (_read(p) or {}).get("scenarios", [])
    if burden:
        _write(DATA / "analysis" / "burden.json", "scenarios", burden, note)
    topics = []
    for p in sorted((RUN / "topics").glob("*.json")) if (RUN / "topics").exists() else []:
        topics += (_read(p) or {}).get("topics", [])
    if topics:
        _write(DATA / "topics3.json", "topics", topics, note)
    overviews = []
    for p in sorted((RUN / "overviews").glob("*.json")) if (RUN / "overviews").exists() else []:
        doc = _read(p) or {}
        if doc.get("overview"):
            overviews.append(doc["overview"])
    if overviews:
        _write(DATA / "analysis" / "overviews.json", "overviews", overviews, note)
    errs = AN.check(kb)
    print(f"clusters {len(clusters)}, comparisons {len(comparisons)}, conflicts {len(conflicts)}, terms {len(terms)}, "
          f"term comparisons {len(tcmps)}, burden {len(burden)}, topics {len(topics)}; problems {len(problems)}; check errors {len(errs)}")
    for e in errs[:40]:
        print("ERROR", e)
    (ROOT / "work" / "phase3" / "merge-analysis-report.json").write_text(
        json.dumps({"problems": problems, "check_errors": errs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
