"""Static site in review/: explore mode (reading) + audit mode (verification). No server needed.

    python -m cekb render   →   open review/index.html

The output directory is generated: it is cleared and rebuilt on every run. Set
SOURCE_DATE_EPOCH to make the timestamp (and therefore the output) reproducible.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import cn, mdlite
from . import relations as R
from . import site as S
from .kb import list_runs, load_phase12
from .util import REVIEW_OUT, ROOT, RUNS, load_json
from .verify import build_report, check_interpretation, relation_display_type

TPL_DIR = Path(__file__).parent / "templates"
STATIC = Path(__file__).parent / "static"

LAYER_ZH = {"primary_text": "原文", "tradition_commentary": "傳統詮釋", "scholarly": "現代學術",
            "translation": "譯文詮釋", "model_inference": "模型推論", "curator": "整理者分析"}
STATUS_ZH = {"explicit": "原文明確", "interpretive": "需詮釋", "contested": "多種解讀",
             "unsupported": "來源不支持", "undetermined": "無法判定"}
ISTATUS_ZH = {"direct_textual_claim": "直接文本主張", "reasonable_interpretation": "合理詮釋",
              "contested": "存在爭議", "undeterminable": "無法判定"}
REL_ZH_V1 = {"equivalent": "真正等價", "partial_overlap": "部分重疊", "complementary": "互補",
             "tension": "張力", "contradiction": "矛盾", "undetermined": "無法判定"}
JKIND_ZH = {"analogy": "類比", "thought_experiment": "思想實驗", "conceptual_definition": "概念界定",
            "reciprocity": "互惠", "appeal_to_authority": "訴諸權威", "divine_command": "神的命令",
            "imitation_of_god": "效法神", "appeal_to_consequence": "訴諸後果",
            "appeal_to_human_nature": "訴諸人性", "rhetorical_question": "反問",
            "exemplar": "典範人物", "other": "其他"}
OUTCOME_ZH = {"character": "品格", "relational": "人際", "social_political": "社會政治",
              "supernatural_reward": "超自然獎賞", "supernatural_status": "超自然身分",
              "moral_evaluation": "道德評價", "other": "其他"}
DOCS = [("phase1-report.md", "report.html", "第一階段報告", "report"),
        ("phase2-report.md", "phase2-report.html", "第二階段報告", "report2"),
        ("data-model.md", "data-model.html", "資料模型", "data-model"),
        ("relation-taxonomy.md", "taxonomy.html", "關係模型", "taxonomy")]


def _timestamp() -> str:
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    t = datetime.fromtimestamp(int(epoch), timezone.utc) if epoch else datetime.now(timezone.utc)
    return t.replace(microsecond=0).isoformat()


def _commit() -> str:
    """Short HEAD, marked '+uncommitted' when data/, docs/, curation/ or cekb/ have uncommitted changes."""
    try:
        head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True,
                                       stderr=subprocess.DEVNULL).strip()
        dirty = subprocess.check_output(["git", "-C", str(ROOT), "status", "--porcelain", "--", "data", "docs",
                                         "curation", "cekb"], text=True, stderr=subprocess.DEVNULL).strip()
        return head + ("+uncommitted" if dirty else "")
    except Exception:  # noqa: BLE001 - not a git checkout
        return "unknown"


def _run_candidates() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for meta in list_runs():
        for u in meta["units"]:
            udir = RUNS / meta["run_id"] / "units" / u["unit_id"]
            if (udir / "raw_output.json").exists():
                out.setdefault(u["unit_id"], []).append({
                    "run": meta, "output": load_json(udir / "raw_output.json"),
                    "checks": load_json(udir / "checks.json") if (udir / "checks.json").exists() else {}})
    return out


def _clean(out: Path) -> None:
    out.mkdir(exist_ok=True)
    for p in out.glob("*.html"):
        p.unlink()
    if (out / "assets").exists():
        shutil.rmtree(out / "assets")
    (out / "assets").mkdir()


def build(out: Path = REVIEW_OUT, kb=None) -> list[str]:
    kb = kb or load_phase12()
    report = build_report(kb)
    idx = S.build_indexes(kb)
    audits_path = ROOT / "curation" / "verification" / "results.json"
    audits = load_json(audits_path) if audits_path.exists() else {"claims": {}, "relations": {}}
    from .validate import collect_errors
    n_errors = len(collect_errors(kb))

    env = Environment(loader=FileSystemLoader(TPL_DIR), autoescape=select_autoescape(["html"]))
    env.globals.update(
        kb=kb, idx=idx, report=report, generated_at=_timestamp(), source_commit=_commit(),
        kb_audits=audits["claims"], kb_audit_resolutions=audits.get("resolutions", {}),
        kb_recheck=audits.get("recheck", {}), kb_round3=audits.get("round3", {}),
        kb_round3_rel=audits.get("round3_relations", {}),
        LAYER_ZH=LAYER_ZH, STATUS_ZH=STATUS_ZH, TYPE_ZH=S.TYPE_ZH, ISTATUS_ZH=ISTATUS_ZH,
        ISTATUS_PLAIN=S.ISTATUS_PLAIN, LAYER_PLAIN=S.LAYER_PLAIN, STATUS_PLAIN=S.STATUS_PLAIN, REL_ZH=REL_ZH_V1, REL_ZH_V1=REL_ZH_V1, JKIND_ZH=JKIND_ZH,
        OUTCOME_ZH=OUTCOME_ZH, WORK_ZH=S.WORK_ZH, WORK_ORDER=S.WORK_ORDER, TRAD_ORDER=S.TRAD_ORDER,
        LABEL_ZH=R.LABEL_ZH, ASPECT_ZH=R.ASPECT_ZH,
        derive_cn=cn.derive, rel_type=relation_display_type, rel_view=S.rel_view, dim_rows=S.dim_rows,
        interp_check=lambda it: check_interpretation(kb, it),
        support_text=S.support_text, quote_source=lambda ev: S.quote_source(kb, ev),
        reading_text=lambda c: S.reading_text(kb, c), key_quotes=S.key_quotes, is_greek=S.is_greek,
        claim_url=S.claim_url, compare_url=S.compare_url, topic_url=S.topic_url, text_url=S.text_url,
        audit_claim_url=lambda cid: S.audit_claim_url(kb, cid), audit_rel_url=S.audit_rel_url,
        tojson=lambda o: json.dumps(o, ensure_ascii=False, indent=2),
        docs_present={name for src, name, _, _ in DOCS if (ROOT / "docs" / src).exists()})
    _clean(out)
    written: list[str] = []

    out_root = out.resolve()

    def page(name: str, template: str, mode: str, nav: str = "", counterpart: str | None = None, **ctx) -> None:
        target = (out / name).resolve()
        if target.parent != out_root or not name.endswith(".html"):
            raise ValueError(f"refusing to write outside the site directory: {name!r}")
        html = env.get_template(template).render(mode=mode, nav=nav, counterpart=counterpart, **ctx)
        target.write_text(html, encoding="utf-8")
        written.append(name)

    # ---------------------------------------------------------------- assets
    for f in ("site.css", "app.js"):
        shutil.copyfile(STATIC / f, out / "assets" / f)
    docs = S.search_docs(kb, idx)
    blob = json.dumps({"docs": docs}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (out / "assets" / "search-index.js").write_text("window.CEKB_SEARCH = " + blob + ";\n", encoding="utf-8")

    # ---------------------------------------------------------------- explore mode
    topics = list(kb.topics.values())
    topic_counts = {}
    for t in topics:
        cnt: dict[str, int] = {}
        for m in t["members"]:
            tr = kb.claims[m["claim_id"]]["tradition"]
            cnt[tr] = cnt.get(tr, 0) + 1
        topic_counts[t["id"]] = [(tr, cnt[tr]) for tr in S.TRAD_ORDER if tr in cnt]
    topic_rel_counts = {t["id"]: len(S.topic_relations(kb, t)) for t in topics}
    n_trad = {tr: sum(1 for c in kb.claims.values() if c["tradition"] == tr) for tr in S.TRAD_ORDER}
    work_claims = {w: sum(len(idx["claims_by_seg"].get(s["id"], [])) for s in idx["segs_by_work"].get(w, []))
                   for w in S.WORK_ORDER}
    featured_ids = ["rel.golden-rule", "rel.injury-kindness", "rel.righteousness-over-life"]
    featured = [kb.relations[i] for i in featured_ids if i in kb.relations]
    page("index.html", "explore/home.html", "explore", "home", "audit-index.html", topics=topics,
         topic_counts=topic_counts, topic_rel_counts=topic_rel_counts, n_trad=n_trad, featured=featured,
         work_claims=work_claims)
    page("topics.html", "explore/topics.html", "explore", "topics", "audit-index.html", topics=topics,
         topic_rel_counts=topic_rel_counts)
    for t in topics:
        by_trad = []
        for tr in S.TRAD_ORDER:
            ms = [(kb.claims[m["claim_id"]], m) for m in t["members"] if kb.claims[m["claim_id"]]["tradition"] == tr]
            if ms:
                by_trad.append((tr, ms))
        page(S.topic_url(t["id"]), "explore/topic.html", "explore", "topics", "audit-index.html", t=t,
             by_trad=by_trad, rels=S.topic_relations(kb, t), unassessed=S.topic_unassessed_pairs(kb, t))
    rels = list(kb.relations.values())
    page("compare.html", "explore/compare_index.html", "explore", "compare", "comparisons.html", rels=rels)
    for r in rels:
        page(S.compare_url(r["id"]), "explore/compare.html", "explore", "compare", S.audit_rel_url(r["id"]),
             r=r, a=kb.claims[r["a"]], b=kb.claims[r["b"]])
    page("texts.html", "explore/texts.html", "explore", "texts", "audit-index.html")
    for sid, seg in kb.segments.items():
        cs = idx["claims_by_seg"].get(sid, [])
        seg_rels = []
        for c in cs:
            for r in idx["rels_by_claim"].get(c["id"], []):
                if r not in seg_rels:
                    seg_rels.append(r)
        page(S.text_url(sid), "explore/text.html", "explore", "texts", f"p-{sid}.html", seg=seg,
             primary=[c for c in cs if c["reading"]["basis"] == "primary_text"],
             interp=[c for c in cs if c["reading"]["basis"] != "primary_text"], rels=seg_rels)
    for cid, c in kb.claims.items():
        seg = kb.segments[c["segment_ids"][0]]
        page(S.claim_url(cid), "explore/claim.html", "explore", "", S.audit_claim_url(kb, cid), c=c, seg=seg,
             kq=S.key_quotes(c), scope=S.scope_lines(c), groups=S.element_groups(c),
             alternatives=[kb.claims[a] for a in c.get("alternatives", []) if a in kb.claims],
             rels=idx["rels_by_claim"].get(cid, []), topics=idx["topics_by_claim"].get(cid, []),
             human=kb.latest_human_review(cid))
    used_types = sorted({c["claim_type"] for c in kb.claims.values()})
    page("search.html", "explore/search.html", "explore", "search", "audit-index.html", topics=topics,
         used_types=used_types)
    page("guide.html", "explore/guide.html", "explore", "guide", "taxonomy.html")

    # ---------------------------------------------------------------- audit mode
    cands = _run_candidates()
    claims_by_seg = idx["claims_by_seg"]
    pages = []
    for sid, seg in kb.segments.items():
        fn = f"p-{sid}.html"
        page(fn, "passage.html", "audit", "audit-home", S.text_url(sid), seg=seg, claims=claims_by_seg.get(sid, []),
             interps=idx["interps_by_seg"].get(sid, []), runs=cands.get(sid, []))
        pages.append((seg, fn, len(claims_by_seg.get(sid, []))))
    common = dict(pages=pages, runs=list_runs(), claims_by_seg=claims_by_seg, n_errors=n_errors)
    page("audit-index.html", "audit_index.html", "audit", "audit-home", "index.html", **common)
    page("comparisons.html", "comparisons.html", "audit", "comparisons", "compare.html", **common)
    page("failures.html", "failures.html", "audit", "failures", "index.html", **common)
    page("audit.html", "audit.html", "audit", "runs", "index.html", **common)
    for src, name, title, nav in DOCS:
        p = ROOT / "docs" / src
        if p.exists():
            page(name, "doc.html", "audit", nav, "guide.html" if nav == "taxonomy" else "index.html",
                 doc_title=title, doc_src=f"docs/{src}", doc_html=mdlite.render(p.read_text(encoding="utf-8")))
    return written


def main() -> None:
    written = build()
    print(f"wrote {len(written)} pages to {REVIEW_OUT}")
