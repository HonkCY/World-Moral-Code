"""Static HTML review site (review/). No server, no JS framework.

    python -m cekb render   →   open review/index.html
"""

from __future__ import annotations

import json

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import cn, mdlite
from .kb import list_runs, load
from .util import REVIEW_OUT, RUNS, load_json, now_iso
from .verify import build_report, check_interpretation, relation_display_type

TPL_DIR = __import__("pathlib").Path(__file__).parent / "templates"

LAYER_ZH = {"primary_text": "原文", "tradition_commentary": "傳統詮釋", "scholarly": "現代學術",
            "translation": "譯文詮釋", "model_inference": "模型推論", "curator": "整理者分析"}
STATUS_ZH = {"explicit": "原文明確", "interpretive": "需詮釋", "contested": "多種解讀",
             "unsupported": "來源不支持", "undetermined": "無法判定"}
TYPE_ZH = {"action_obligation": "行為義務", "action_prohibition": "行為禁止",
           "virtue_or_character": "德性／態度", "ideal_or_exhortation": "理想／勸勉",
           "voluntary_commitment": "自願承諾", "constitutive_rule": "構成性規則",
           "value_ranking": "價值排序", "other": "其他"}
ISTATUS_ZH = {"direct_textual_claim": "直接文本主張", "reasonable_interpretation": "合理詮釋",
              "contested": "存在爭議", "undeterminable": "無法判定"}
REL_ZH = {"equivalent": "真正等價", "partial_overlap": "部分重疊", "complementary": "互補",
          "tension": "張力", "contradiction": "矛盾", "undetermined": "無法判定"}
JKIND_ZH = {"analogy": "類比", "thought_experiment": "思想實驗", "conceptual_definition": "概念界定",
            "reciprocity": "互惠", "appeal_to_authority": "訴諸權威", "divine_command": "神的命令",
            "imitation_of_god": "效法神", "appeal_to_consequence": "訴諸後果",
            "appeal_to_human_nature": "訴諸人性", "rhetorical_question": "反問",
            "exemplar": "典範人物", "other": "其他"}
OUTCOME_ZH = {"character": "品格", "relational": "人際", "social_political": "社會政治",
              "supernatural_reward": "超自然獎賞", "supernatural_status": "超自然身分",
              "moral_evaluation": "道德評價", "other": "其他"}
WORK_ZH = {"analects": "論語", "mencius": "孟子", "matthew": "馬太福音"}


def _run_candidates() -> dict[str, list[dict]]:
    """unit_id -> list of {run, output, checks}."""
    out: dict[str, list[dict]] = {}
    for meta in list_runs():
        for u in meta["units"]:
            udir = RUNS / meta["run_id"] / "units" / u["unit_id"]
            if (udir / "raw_output.json").exists():
                out.setdefault(u["unit_id"], []).append({
                    "run": meta, "output": load_json(udir / "raw_output.json"),
                    "checks": load_json(udir / "checks.json") if (udir / "checks.json").exists() else {}})
    return out


def main() -> None:
    kb = load()
    report = build_report(kb)
    env = Environment(loader=FileSystemLoader(TPL_DIR), autoescape=select_autoescape(["html"]))
    audits_path = REVIEW_OUT.parent / "curation" / "verification" / "results.json"
    audits = load_json(audits_path) if audits_path.exists() else {"claims": {}, "relations": {}}
    env.globals.update(kb_audits=audits["claims"], kb_audit_resolutions=audits.get("resolutions", {}),
                       kb_recheck=audits.get("recheck", {}), kb_round3=audits.get("round3", {}),
                       kb_round3_rel=audits.get("round3_relations", {}),
                       LAYER_ZH=LAYER_ZH, STATUS_ZH=STATUS_ZH, TYPE_ZH=TYPE_ZH, ISTATUS_ZH=ISTATUS_ZH,
                       REL_ZH=REL_ZH, JKIND_ZH=JKIND_ZH, OUTCOME_ZH=OUTCOME_ZH, WORK_ZH=WORK_ZH,
                       kb=kb, generated_at=now_iso(), derive_cn=cn.derive,
                       rel_type=relation_display_type, report=report,
                       interp_check=lambda it: check_interpretation(kb, it),
                       tojson=lambda o: json.dumps(o, ensure_ascii=False, indent=2))
    REVIEW_OUT.mkdir(exist_ok=True)
    cands = _run_candidates()
    claims_by_seg: dict[str, list[dict]] = {}
    for c in kb.claims.values():
        for s in c["segment_ids"][:1]:
            claims_by_seg.setdefault(s, []).append(c)
    interps_by_seg: dict[str, list[dict]] = {}
    for it in kb.interpretations.values():
        for s in it["segment_ids"]:
            interps_by_seg.setdefault(s, []).append(it)
    pages = []
    for sid, seg in kb.segments.items():
        html = env.get_template("passage.html").render(
            seg=seg, claims=claims_by_seg.get(sid, []), interps=interps_by_seg.get(sid, []),
            runs=cands.get(sid, []))
        fn = f"p-{sid}.html"
        (REVIEW_OUT / fn).write_text(html, encoding="utf-8")
        pages.append((seg, fn, len(claims_by_seg.get(sid, []))))
    for name in ("index", "comparisons", "failures", "audit"):
        html = env.get_template(f"{name}.html").render(
            pages=pages, runs=list_runs(), claims_by_seg=claims_by_seg)
        (REVIEW_OUT / f"{name}.html").write_text(html, encoding="utf-8")
    docs = [("phase1-report.md", "report.html", "第一階段報告"), ("data-model.md", "data-model.html", "資料模型")]
    for src, out, title in docs:
        path = REVIEW_OUT.parent / "docs" / src
        if path.exists():
            html = env.get_template("doc.html").render(doc_title=title, doc_src=f"docs/{src}",
                                                       doc_html=mdlite.render(path.read_text(encoding="utf-8")))
            (REVIEW_OUT / out).write_text(html, encoding="utf-8")
    print(f"wrote {len(pages) + 4 + len(docs)} pages to {REVIEW_OUT}")
