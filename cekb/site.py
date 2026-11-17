"""View helpers for the generated site (explore mode + audit mode).

Everything here turns knowledge-base records into reader-facing structures.
No new content is created: labels are fixed translations of schema values,
and every quote shown comes from the records.
"""

from __future__ import annotations

import re

from . import relations as R
from .verify import _elements

WORK_ZH = {"analects": "論語", "mencius": "孟子", "matthew": "馬太福音"}
WORK_ORDER = ["analects", "mencius", "matthew"]
TRAD_ORDER = ["confucianism", "christianity"]
TYPE_ZH = {"action_obligation": "行為義務", "action_prohibition": "行為禁止",
           "virtue_or_character": "德性／態度", "ideal_or_exhortation": "理想／勸勉",
           "voluntary_commitment": "自願承諾", "constitutive_rule": "構成性規則",
           "value_ranking": "價值排序", "other": "其他（類型待定）"}
ISTATUS_PLAIN = {"direct_textual_claim": "原文有直接依據", "reasonable_interpretation": "合理的詮釋",
                 "contested": "有不同讀法", "undeterminable": "無法判定"}
LAYER_PLAIN = {"primary_text": "原文", "tradition_commentary": "傳統注釋", "scholarly": "現代學術",
               "translation": "譯文的理解", "model_inference": "模型推論", "curator": "整理者的分析"}
STATUS_PLAIN = {"explicit": "明說", "interpretive": "需詮釋", "contested": "有多種讀法",
                "unsupported": "來源不支持", "undetermined": "無法判定"}
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
URL_ROLE = {"original": "原文", "translation": "譯文", "commentary": "同版注釋"}


# ------------------------------------------------------------------ urls
def claim_url(cid: str) -> str:
    return f"claim-{cid}.html"


def compare_url(rid: str) -> str:
    return f"compare-{rid}.html"


def topic_url(tid: str) -> str:
    return f"{tid.replace('.', '-')}.html"


def text_url(seg: str) -> str:
    return f"text-{seg}.html"


def audit_claim_url(kb, cid: str) -> str:
    return f"p-{kb.claims[cid]['segment_ids'][0]}.html#{cid}"


def audit_rel_url(rid: str) -> str:
    return f"comparisons.html#{rid}"


# ------------------------------------------------------------------ labels
def support_text(sup: dict) -> str:
    """Plain label: where the content comes from, and how firmly."""
    layer, status = sup["layer"], sup["status"]
    if layer == "primary_text":
        return {"explicit": "原文有直接依據", "interpretive": "依原文・整理者解讀", "contested": "原文有多種讀法",
                "undetermined": "依原文・無法判定", "unsupported": "原文不支持"}[status]
    base = LAYER_PLAIN[layer]
    if layer == "tradition_commentary" and status == "interpretive":
        return "傳統注釋的讀法"
    return f"{base}・{STATUS_PLAIN[status]}"


def is_greek(text: str) -> bool:
    return bool(GREEK.search(text or ""))


def quote_source(kb, ev: dict) -> str:
    if "interpretation_id" in ev:
        it = kb.interpretations.get(ev["interpretation_id"])
        if not it:
            return ev["interpretation_id"]
        who = kb.registry.get(it["interpreter"], {}).get("name_zh", it["interpreter"])
        return f"{who}（{LAYER_PLAIN.get(it['layer'], it['layer'])}）"
    seg = kb.segments.get(ev.get("segment_id", ""))
    role = ev.get("role", "original")
    label = seg["label"] if seg else ev.get("segment_id", "")
    if role == "translation" and seg:
        src = next((t["source_id"] for t in seg["texts"] if t["role"] == "translation"), "")
        tr = "WEB 英譯" if "web" in src else ("Legge 英譯" if "legge" in src else "譯文")
        return f"{label}・{tr}"
    if role == "commentary":
        return f"{label}・同版注釋（朱熹《集注》，含所引諸家）"
    return f"{label}・原文"


def reading_text(kb, c: dict) -> str:
    rd = c["reading"]
    if rd["basis"] == "primary_text":
        return "依原文整理" if c["interpretation_status"] == "direct_textual_claim" else "整理者依原文的解讀"
    comm = kb.registry.get(rd.get("community") or "", {}).get("name_zh", "")
    lab = rd.get("label_zh") or ""
    return f"{lab}的讀法" + (f"（{comm}）" if comm and comm not in lab else "")


def key_quotes(c: dict, limit: int = 2) -> list[dict]:
    """The principle's evidence, original-language quotes first, then interpretation quotes."""
    ev = c["principle"]["support"]["evidence"]
    orig = [e for e in ev if e.get("role", "original") == "original" and "segment_id" in e]
    interp = [e for e in ev if "interpretation_id" in e or e.get("role") == "commentary"]
    tr = [e for e in ev if e.get("role") == "translation"]
    ordered = orig + interp + tr if c["reading"]["basis"] == "primary_text" else interp + orig + tr
    return ordered[:limit]


def element_groups(c: dict) -> list[tuple[str, str, list]]:
    """(key, heading, elements) for the non-empty parts of a claim, in reading order."""
    groups = [("justifications", "為什麼（理由）", c["justifications"]),
              ("exceptions", "例外", c["exceptions"]),
              ("claimed_consequences", "文本宣稱的後果", c["claimed_consequences"]),
              ("assumptions", "背後的前提", c["assumptions"])]
    return [g for g in groups if g[2]]


def scope_lines(c: dict) -> list[str]:
    s = c["scope"]
    out = []
    if s.get("addressees_zh"):
        out.append(f"對象：{s['addressees_zh']}")
    if s.get("conditions_zh"):
        out.append(f"條件：{s['conditions_zh']}")
    return out


# ------------------------------------------------------------------ relations
def rel_view(rel: dict) -> dict:
    lab = R.label(rel)
    cur = rel.get("current") or {}
    s = cur.get("summary") or {}
    cands = [c["label"] for c in s.get("candidates", []) if not c.get("historical")] if s.get("status") == "contested" else []
    if lab is None:
        title = "有爭議：" + "／".join(R.LABEL_ZH[c] for c in cands)
        css = "contested"
    else:
        title = R.LABEL_ZH[lab]
        css = lab
    return {"label": lab, "title": title, "css": css, "status": s.get("status"),
            "status_zh": R.STATUS_ZH.get(s.get("status"), ""), "candidates": cands}


def dim_rows(rel: dict) -> list[dict]:
    cur = rel.get("current")
    if not cur:
        return []
    rows = []
    for k in ("comparability", "normative_overlap", "compatibility", "complementarity", "justification_relation"):
        d = cur["dimensions"][k]
        rows.append({"key": k, "name": R.DIM_ZH[k], "value": d["value"], "value_zh": R.VALUE_ZH[k][d["value"]],
                     "basis": d["basis_zh"], "contested": d.get("status") == "contested",
                     "alternatives": [{"value_zh": R.VALUE_ZH[k][a["value"]], **a} for a in d.get("alternatives", [])],
                     "evidence": d.get("evidence", []), "na": d["value"] == "not_applicable"})
    return rows


# ------------------------------------------------------------------ indexes
def build_indexes(kb) -> dict:
    claims_by_seg: dict[str, list] = {}
    for c in kb.claims.values():
        claims_by_seg.setdefault(c["segment_ids"][0], []).append(c)
    topics_by_claim: dict[str, list] = {}
    for t in kb.topics.values():
        for m in t["members"]:
            topics_by_claim.setdefault(m["claim_id"], []).append((t, m))
    rels_by_claim: dict[str, list] = {}
    for r in kb.relations.values():
        for side in ("a", "b"):
            rels_by_claim.setdefault(r[side], []).append(r)
    interps_by_seg: dict[str, list] = {}
    for it in kb.interpretations.values():
        for s in it["segment_ids"]:
            interps_by_seg.setdefault(s, []).append(it)
    segs_by_work: dict[str, list] = {}
    for s in kb.segments.values():
        segs_by_work.setdefault(s["work"], []).append(s)
    return {"claims_by_seg": claims_by_seg, "topics_by_claim": topics_by_claim, "rels_by_claim": rels_by_claim,
            "interps_by_seg": interps_by_seg, "segs_by_work": segs_by_work}


def topic_relations(kb, t: dict) -> list[dict]:
    ids = {m["claim_id"] for m in t["members"]}
    return [r for r in kb.relations.values() if r["a"] in ids and r["b"] in ids]


def topic_unassessed_pairs(kb, t: dict) -> int:
    """Cross-tradition member pairs that have no comparison record (shown as 'not assessed')."""
    ids = [m["claim_id"] for m in t["members"]]
    have = {frozenset((r["a"], r["b"])) for r in kb.relations.values()}
    n = 0
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if kb.claims[a]["tradition"] != kb.claims[b]["tradition"] and frozenset((a, b)) not in have:
                n += 1
    return n


# ------------------------------------------------------------------ search index
def _claim_text(kb, c: dict) -> dict:
    originals, readings = [], []
    for _, e in _elements(c):
        for ev in e["support"]["evidence"]:
            if "interpretation_id" in ev or ev.get("role") == "commentary":
                readings.append(ev["quote"])
            else:
                originals.append(ev["quote"])
    for iid in c["reading"].get("interpretation_ids", []):
        it = kb.interpretations.get(iid)
        if it:
            readings.append(it["reading_label_zh"])
    rest = [e["statement_zh"] for _, e in _elements(c) if e is not c["principle"] and e.get("statement_zh")]
    rest += scope_lines(c) + list(c.get("known_issues_zh", []))
    return {"statement": c["principle"]["statement_zh"], "text": rest, "original": sorted(set(originals)),
            "readings": sorted(set(readings))}


def search_docs(kb, idx) -> list[dict]:
    docs = []
    order = 0
    for w in WORK_ORDER:
        for s in sorted(idx["segs_by_work"].get(w, []), key=lambda s: s["id"]):
            for c in idx["claims_by_seg"].get(s["id"], []):
                order += 1
                tps = idx["topics_by_claim"].get(c["id"], [])
                txt = _claim_text(kb, c)
                docs.append({"type": "claim", "id": c["id"], "url": claim_url(c["id"]), "title": c["title_zh"],
                             "context": f"{kb.registry[c['tradition']]['name_zh']}・{s['label']}",
                             "badge": f"{TYPE_ZH[c['claim_type']]}・{reading_text(kb, c)}・{ISTATUS_PLAIN[c['interpretation_status']]}",
                             "traditions": [c["tradition"]], "works": [s["work"]], "topics": [t["id"] for t, _ in tps],
                             "claim_type": c["claim_type"],
                             "basis": "primary_text" if c["reading"]["basis"] == "primary_text" else "interpretation",
                             "keywords": [t["short_zh"] for t, _ in tps] + [t["title_zh"] for t, _ in tps],
                             "order": order, **txt})
    for t in kb.topics.values():
        order += 1
        members = [kb.claims[m["claim_id"]] for m in t["members"]]
        docs.append({"type": "topic", "id": t["id"], "url": topic_url(t["id"]), "title": t["title_zh"],
                     "context": "倫理問題", "statement": t["question_zh"], "text": [t["description_zh"]],
                     "keywords": [t["short_zh"]] + t["concept_category_zh"],
                     "traditions": sorted({c["tradition"] for c in members}),
                     "works": sorted({kb.segments[c["segment_ids"][0]]["work"] for c in members}),
                     "topics": [t["id"]], "order": order})
    for r in kb.relations.values():
        order += 1
        a, b = kb.claims[r["a"]], kb.claims[r["b"]]
        v = rel_view(r)
        cur = r.get("current") or {}
        tids = sorted({t["id"] for t, _ in idx["topics_by_claim"].get(r["a"], [])} &
                      {t["id"] for t, _ in idx["topics_by_claim"].get(r["b"], [])})
        docs.append({"type": "compare", "id": r["id"], "url": compare_url(r["id"]),
                     "title": f"{a['title_zh']} ↔ {b['title_zh']}", "context": "比較",
                     "badge": v["title"], "statement": cur.get("shared_question_zh") or r["question_zh"],
                     "text": [cur.get("rationale_zh", "")], "keywords": [v["title"]],
                     "traditions": sorted({a["tradition"], b["tradition"]}),
                     "works": sorted({kb.segments[a["segment_ids"][0]]["work"], kb.segments[b["segment_ids"][0]]["work"]}),
                     "topics": tids, "order": order})
    for w in WORK_ORDER:
        for s in sorted(idx["segs_by_work"].get(w, []), key=lambda s: s["id"]):
            order += 1
            orig = " ".join(t["text"] for t in s["texts"] if t["role"] == "original")
            trans = " ".join(t["text"] for t in s["texts"] if t["role"] == "translation")
            docs.append({"type": "text", "id": s["id"], "url": text_url(s["id"]), "title": s["label"],
                         "context": f"{kb.registry[s['tradition']]['name_zh']}・{WORK_ZH[w]}", "original": [orig],
                         "text": [trans], "traditions": [s["tradition"]], "works": [w],
                         "topics": sorted({t["id"] for c in idx["claims_by_seg"].get(s["id"], [])
                                           for t, _ in idx["topics_by_claim"].get(c["id"], [])}),
                         "order": order})
    return docs
