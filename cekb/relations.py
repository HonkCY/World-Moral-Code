"""Relation model v2: independent dimensions + a derived summary label.

See docs/relation-taxonomy.md. The summary label is never judged directly; it is
derived from the dimensions by `derive_label`, and stored labels must agree.
"""

from __future__ import annotations

import copy

COMPARABILITY = ["same_question", "related_question", "thematic_only", "unrelated", "undetermined"]
OVERLAP = ["same", "partial", "none", "undetermined", "not_applicable"]
COMPATIBILITY = ["compatible", "tension", "contradiction", "undetermined", "not_applicable"]
COMPLEMENTARITY = ["supported", "not_supported", "undetermined", "not_applicable"]
JUSTIFICATION = ["same", "partly_shared", "different", "undetermined", "not_applicable"]
DIMENSIONS = {"comparability": COMPARABILITY, "normative_overlap": OVERLAP, "compatibility": COMPATIBILITY,
              "complementarity": COMPLEMENTARITY, "justification_relation": JUSTIFICATION}

LABELS = ["equivalent", "partial_overlap", "complementary", "tension", "contradiction",
          "thematic_only", "not_comparable", "insufficient_evidence", "not_assessed"]
SUMMARY_STATUS = ["settled", "provisional", "contested"]
DIFF_ASPECTS = ["form", "scope", "addressee", "strength", "justification", "premise", "worldview", "consequence"]

LABEL_ZH = {"equivalent": "真正等價", "partial_overlap": "部分重疊", "complementary": "互補",
            "tension": "張力", "contradiction": "矛盾", "thematic_only": "只有主題相近",
            "not_comparable": "無法形成有意義的比較", "insufficient_evidence": "證據不足，無法判定",
            "not_assessed": "尚未評估"}
DIM_ZH = {"comparability": "可比性", "normative_overlap": "規範內容重疊", "compatibility": "相容性",
          "complementarity": "互補的正面證據", "justification_relation": "理由關係"}
VALUE_ZH = {
    "comparability": {"same_question": "回答同一問題", "related_question": "回答相關問題", "thematic_only": "只有主題相近",
                      "unrelated": "無關", "undetermined": "無法判定"},
    "normative_overlap": {"same": "相同", "partial": "部分重疊", "none": "沒有交集", "undetermined": "無法判定",
                          "not_applicable": "不適用"},
    "compatibility": {"compatible": "可以同時遵行", "tension": "張力", "contradiction": "矛盾", "undetermined": "無法判定",
                      "not_applicable": "不適用"},
    "complementarity": {"supported": "有正面證據", "not_supported": "沒有", "undetermined": "無法判定",
                        "not_applicable": "不適用"},
    "justification_relation": {"same": "相同", "partly_shared": "部分相同", "different": "不同",
                               "undetermined": "無法判定", "not_applicable": "不適用"},
}
ASPECT_ZH = {"form": "規範形式", "scope": "適用範圍", "addressee": "對象", "strength": "強度", "justification": "理由",
             "premise": "前提", "worldview": "世界觀", "consequence": "宣稱後果"}
STATUS_ZH = {"settled": "目前無已知的合理反對", "provisional": "暫定", "contested": "有爭議"}
MIGRATION_NOTE = "由第一版機械轉換，未重新評估"

# legacy (v1) types, for relation_display_type() and migration
LEGACY_OF = {"equivalent": "equivalent", "partial_overlap": "partial_overlap", "complementary": "complementary",
             "tension": "tension", "contradiction": "contradiction"}


def derive_label(dims: dict | None) -> str:
    """Summary label from dimension values (docs/relation-taxonomy.md section 3)."""
    if dims is None:
        return "not_assessed"
    v = {k: dims[k]["value"] for k in DIMENSIONS}
    comp = v["comparability"]
    if comp == "undetermined":
        return "insufficient_evidence"
    if comp == "unrelated":
        return "not_comparable"
    if comp == "thematic_only":
        return "thematic_only"
    if v["compatibility"] == "contradiction":
        return "contradiction"
    if v["compatibility"] == "tension":
        return "tension"
    if v["normative_overlap"] == "same" and v["compatibility"] == "compatible":
        return "equivalent"
    if v["normative_overlap"] == "partial":
        return "partial_overlap"
    if v["normative_overlap"] == "none" and v["compatibility"] == "compatible" and v["complementarity"] == "supported":
        return "complementary"
    return "insufficient_evidence"


def dims_with(dims: dict, **values) -> dict:
    """Copy of dims with some values replaced (used to derive candidate labels)."""
    d = copy.deepcopy(dims)
    for k, val in values.items():
        d[k]["value"] = val
    return d


def label(rel: dict) -> str | None:
    """Current summary label of a relation (v1 or v2). None = contested (see candidates)."""
    if rel.get("schema_version") == 2:
        cur = rel.get("current")
        if not cur:
            return "not_assessed"
        return cur["summary"]["label"]
    a = rel.get("assessment")
    if not a:
        return "not_assessed"
    return {"undetermined": "insufficient_evidence"}.get(a["type"], a["type"])


def candidate_labels(rel: dict) -> list[str]:
    if rel.get("schema_version") == 2 and rel.get("current"):
        s = rel["current"]["summary"]
        if s["status"] == "contested":
            return [c["label"] for c in s["candidates"] if not c.get("historical")]
    lab = label(rel)
    return [lab] if lab else []


def legacy_type(rel: dict) -> str:
    """v1-compatible type: labels without a v1 counterpart map to 'undetermined'."""
    labs = candidate_labels(rel)
    if len(labs) != 1:
        return "undetermined"
    return LEGACY_OF.get(labs[0], "undetermined")


def check_v2(rel: dict) -> list[tuple[str, str]]:
    """Semantic rules beyond the JSON Schema. Returns (level, message)."""
    out: list[tuple[str, str]] = []
    cur = rel.get("current")
    if rel.get("status") == "not_assessed":
        if cur is not None:
            out.append(("error", "not_assessed relation must have current = null"))
        return out
    if cur is None:
        out.append(("error", "assessed relation without current assessment"))
        return out
    dims = cur["dimensions"]
    comp = dims["comparability"]["value"]
    gated = comp in ("same_question", "related_question")
    for k in ("normative_overlap", "compatibility", "complementarity", "justification_relation"):
        val = dims[k]["value"]
        if not gated and val != "not_applicable":
            out.append(("error", f"{k} must be not_applicable when comparability is {comp}"))
        if gated and val == "not_applicable":
            out.append(("error", f"{k} cannot be not_applicable when comparability is {comp}"))
    if gated and not cur.get("shared_question_zh"):
        out.append(("error", "a comparable pair needs shared_question_zh"))
    if dims["complementarity"]["value"] == "supported":
        if dims["compatibility"]["value"] != "compatible":
            out.append(("error", "complementarity 'supported' requires compatibility 'compatible'"))
        sides = {e.get("side") for d in cur["reading"]["differences"] for e in d.get("evidence", [])}
        if not {"a", "b"} <= sides:
            out.append(("error", "complementarity 'supported' requires evidenced differences quoting both sides"))
    if dims["normative_overlap"]["value"] in ("same", "partial") and not cur["reading"]["shared_content"]:
        out.append(("error", "normative overlap requires stated shared_content"))
    for sc in cur["reading"]["shared_content"]:
        sides = {e.get("side") for e in sc.get("evidence", [])}
        if not {"a", "b"} <= sides:
            out.append(("error", f"shared_content needs evidence from both sides: {sc['statement_zh'][:30]}"))
    if cur["dependence"]["interpretation_dependent"] and not cur["reading"]["interpretive_variation"]:
        out.append(("error", "interpretation_dependent requires interpretive_variation"))
    s = cur["summary"]
    derived = derive_label(dims)
    contested_dims = [k for k, d in dims.items() if d.get("status") == "contested"]
    if s["status"] == "contested":
        if s["label"] is not None:
            out.append(("error", "contested summary must have label null"))
        live = [c for c in s["candidates"] if not c.get("historical")]
        if len({c["label"] for c in live}) < 2:
            out.append(("error", "contested summary needs at least two distinct live (non-historical) candidate labels"))
        for c in live:
            over = c.get("dimensions") or {}
            if over and not any(dims[k].get("status") == "contested" and
                                v in [a["value"] for a in dims[k].get("alternatives", [])] for k, v in over.items()):
                out.append(("error", f"candidate {c['label']} must change a contested dimension to one of its listed alternatives"))
        if not contested_dims:
            out.append(("error", "contested summary but no dimension marked contested"))
        if derived not in [c["label"] for c in s["candidates"] if not c.get("historical")]:
            out.append(("error", f"derived label {derived} missing from candidates"))
    else:
        if s["label"] != derived:
            out.append(("error", f"summary label {s['label']} != derived {derived}"))
        if contested_dims:
            out.append(("error", f"dimensions {contested_dims} contested but summary is {s['status']}"))
    for c in s.get("candidates", []):
        if c.get("dimensions"):
            unknown = set(c["dimensions"]) - set(DIMENSIONS)
            if unknown:
                out.append(("error", f"candidate {c['label']} names unknown dimensions {sorted(unknown)}"))
                continue
            d2 = dims_with(dims, **c["dimensions"])
            if derive_label(d2) != c["label"]:
                out.append(("error", f"candidate {c['label']} does not follow from its dimension values"))
            comp2 = d2["comparability"]["value"]
            for k in ("normative_overlap", "compatibility", "complementarity", "justification_relation"):
                if (comp2 in ("same_question", "related_question")) == (d2[k]["value"] == "not_applicable"):
                    out.append(("error", f"candidate {c['label']}: {k} is inconsistent with comparability {comp2}"))
        elif c["label"] != derived:
            out.append(("error", f"candidate {c['label']} differs from the derived label but gives no dimension values"))
    for k, d in dims.items():
        if d.get("status") == "contested":
            if not d.get("alternatives"):
                out.append(("error", f"contested dimension {k} lists no alternatives"))
    skeleton = (cur.get("migrated_from_v1") and s["status"] == "provisional"
                and any(h.get("version") == 1 for h in rel.get("history", []))
                and all(d["basis_zh"] == MIGRATION_NOTE for d in dims.values()))
    if cur.get("migrated_from_v1") and not skeleton:
        out.append(("error", "migrated_from_v1 is set but the record is not an untouched mechanical migration"))
    if skeleton:   # mechanical skeleton: content gaps are expected until re-assessed
        out = [("warning", m) if lvl == "error" and ("shared_content" in m or "differences" in m or
                                                     "interpretive_variation" in m) else (lvl, m) for lvl, m in out]
        out.append(("warning", "migrated from v1 and not yet re-assessed"))
    return out


def migrate_v1(rel: dict, date: str) -> dict:
    """Mechanical v1 -> v2 conversion. Old assessment goes to history verbatim; the new
    current assessment is provisional and says it was not re-assessed."""
    if rel.get("schema_version") == 2:
        return rel
    a = rel.get("assessment")
    base = {k: rel[k] for k in ("id", "a", "b", "question_zh")}
    hist = list(rel.get("history", []))
    if a is not None:
        hist.append({"version": 1, "superseded_on": date, "reason_zh": "第二版關係模型：由第一版機械轉換",
                     "assessment": copy.deepcopy(a)})
    out = {**base, "schema_version": 2, "status": "assessed" if a else "not_assessed",
           "current": None, "independent_check": rel.get("independent_check"), "history": hist}
    if a is None:
        return out
    note = MIGRATION_NOTE
    t = a["type"]
    table = {
        "equivalent": ("same_question", "same", "compatible", "not_applicable"),
        "partial_overlap": ("same_question", "partial", "compatible", "not_applicable"),
        "complementary": ("related_question", "none", "compatible", "supported"),
        "tension": ("same_question", "undetermined", "tension", "not_applicable"),
        "contradiction": ("same_question", "undetermined", "contradiction", "not_applicable"),
        "undetermined": ("undetermined", "not_applicable", "not_applicable", "not_applicable"),
    }
    comp, ov, cp, cm = table[t]
    if comp in ("same_question", "related_question") and cm == "not_applicable":
        cm = "undetermined"
    dims = {
        "comparability": {"value": comp, "basis_zh": note},
        "normative_overlap": {"value": ov, "basis_zh": note},
        "compatibility": {"value": cp, "basis_zh": note},
        "complementarity": {"value": cm, "basis_zh": note},
        "justification_relation": {"value": "undetermined" if comp != "undetermined" else "not_applicable",
                                   "basis_zh": note},
    }
    ev = [dict(e, side=None) for e in a.get("evidence", [])]
    shared = [{"statement_zh": f"（第一版理由，待重新整理）{a['rationale_zh'][:80]}", "evidence": []}] if ov in ("same", "partial") else []
    out["current"] = {
        "shared_question_zh": rel["question_zh"] if comp != "undetermined" else None,
        "dimensions": dims,
        "dependence": {"interpretation_dependent": a.get("interpretation_dependent", False),
                       "context_dependent": a.get("context_dependent", False), "notes_zh": None},
        "summary": {"label": derive_label(dims), "status": "provisional", "candidates": []},
        "reading": {"shared_content": shared, "surface_similarities": [], "differences": [],
                    "interpretive_variation": ([{"side": None, "reading_zh": "見第一版理由", "effect_zh": note}]
                                               if a.get("interpretation_dependent") else []),
                    "cannot_claim": []},
        "rationale_zh": a["rationale_zh"], "evidence": ev, "confidence": a.get("confidence", "low"),
        "assessed_by": a.get("assessed_by", "agent:unknown"), "date": date, "migrated_from_v1": True,
    }
    return out
