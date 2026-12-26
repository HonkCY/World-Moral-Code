"""Phase-3 website: site/ — explore the whole knowledge base, compare traditions, see conflicts
and statistics, review claims (human) and build a Personal Ethics Portfolio.

    python3 -m cekb site            → site/index.html   (works from file://, no server needed)
    python3 -m cekb serve           → same site on http://127.0.0.1:8770 with saving to disk

Static pages are generated with Jinja2; interactive parts (search, compare, review, portfolio) are
small vanilla-JS apps that read data/*.js shards (script tags, so file:// works).
The phase-1/2 site in review/ is left as it is; this site links to it for the eight curated
claim-pair comparisons and the phase-1 audit pages.
"""
from __future__ import annotations

import json
import os
import re
import gzip
import shutil
from collections import Counter, defaultdict
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import analysis as AN
from . import cn
from .corpus3 import CJK_LANGS, commentary_blocks
from .kb import load
from .render import _commit, _timestamp
from .util import DATA, ROOT, load_json

SITE_OUT = ROOT / "site"
TPL = Path(__file__).parent / "templates" / "v3"
STATIC = Path(__file__).parent / "static"

LAYER_PLAIN = {"primary_text": "原文", "tradition_commentary": "傳統注釋的讀法", "scholarly": "現代學術",
               "translation": "譯文的理解", "model_inference": "模型推論", "curator": "整理者的分析"}
STATUS_PLAIN = {"explicit": "原文直接說", "interpretive": "需要解讀", "contested": "有多種讀法",
                "unsupported": "來源不支持", "undetermined": "無法判定"}
ISTATUS_PLAIN = {"direct_textual_claim": "原文直接的主張", "reasonable_interpretation": "合理的詮釋",
                 "contested": "有不同讀法", "undeterminable": "無法判定"}
TYPE_ZH = {"action_obligation": "應當做", "action_prohibition": "不可做", "virtue_or_character": "德性／心態",
           "ideal_or_exhortation": "理想／勸勉", "voluntary_commitment": "自願承諾", "constitutive_rule": "構成性規則",
           "value_ranking": "價值排序", "recommendation": "建議", "permission": "允許／豁免", "other": "其他"}
VERDICT_ZH = {"ok": "獨立驗證未發現問題", "revised": "依獨立驗證意見修訂過", "flagged": "驗證意見未完全解決",
              "not_checked": "尚未獨立驗證"}
SPEECH_ZH = {"direct_teaching": "直接教導", "dialogue_answer": "對話中的回答", "rule_formulation": "制定的規則",
             "verse_maxim": "偈頌／格言", "narrative_example": "敘事中的典範", "narrative_character_speech": "敘事人物的話",
             "commentary": "注釋", "catechism_answer": "教理問答", "argument": "論證", "recommendation_statement": "建議",
             "prayer_hymn": "祈禱／讚歌", "other": "其他"}
CONFLICT_ZH = {"logical": "邏輯衝突", "contextual": "表面衝突（條件或對象不同）", "resource": "資源衝突",
               "justification_only": "理由不同、要求相近", "interpretive": "取決於詮釋",
               "intra_tradition": "同一傳統內的分歧", "translation_granularity": "翻譯或切分造成的假衝突",
               "no_conflict": "檢查後不構成衝突"}
SKOS_ZH = {"exactMatch": "相同", "closeMatch": "相近", "broadMatch": "較寬", "narrowMatch": "較窄", "relatedMatch": "相關"}
DIFF_ZH = {"norm": "要求本身", "scope": "適用範圍", "population": "對象", "strength": "強度", "reasons": "理由",
           "consequences": "宣稱後果", "assumptions": "前提", "exceptions": "例外", "form": "形式"}


def _vocab():
    v = load_json(DATA / "ontology" / "vocab.json")
    return {k: {x["id"]: x for x in v[k]} for k in ("stances", "populations", "justification_kinds",
                                                     "outcome_types", "strength_levels")}


class SiteData:
    """Everything the templates need, computed once."""

    def __init__(self, kb):
        self.kb = kb
        self.vocab = _vocab()
        self.domains = {d["id"]: d for d in load_json(DATA / "ontology" / "domains.json")["domains"]}
        self.concepts = {c["id"]: c for c in load_json(DATA / "ontology" / "concepts.json")["concepts"]}
        self.an = AN.load_all()
        self.systems = sorted([e for e in kb.registry.values() if e.get("comparison_system")],
                              key=lambda e: (e.get("sort", 99), e["id"]))
        self.system_ids = [s["id"] for s in self.systems]
        self.works = dict(kb.works)
        for wid in ("analects", "mencius", "matthew"):   # phase-1 works without metadata yet
            if wid not in self.works and any(s["work"] == wid for s in kb.segments.values()):
                trad = next(s["tradition"] for s in kb.segments.values() if s["work"] == wid)
                self.works[wid] = {"id": wid, "title_zh": {"analects": "論語", "mencius": "孟子", "matthew": "馬太福音"}[wid],
                                   "title_orig": wid, "tradition": trad, "system": trad, "layer": "primary_text",
                                   "genre": "classic", "coverage": {"complete": False, "scope_zh": "第一階段 pilot 段落"}}
        self.screening = {}
        sdir = DATA / "screening"
        if sdir.exists():
            for p in sorted(sdir.glob("*.json")):
                for r in load_json(p)["screening"]:
                    self.screening[r["segment_id"]] = r
        # ------------------------------------------------------------ claims
        self.claims = kb.claims
        self.claims_by_seg = defaultdict(list)
        self.claims_by_work = defaultdict(list)
        self.claims_by_system = defaultdict(list)
        self.claims_by_concept = defaultdict(list)
        for c in self.claims.values():
            sysid = self.system_of(c)
            self.claims_by_system[sysid].append(c)
            for sid in c["segment_ids"][:1]:
                self.claims_by_seg[sid].append(c)
                seg = kb.segments.get(sid)
                if seg:
                    self.claims_by_work[seg["work"]].append(c)
            for st in c.get("stances", []):
                self.claims_by_concept[st["concept"]].append(c)
        # ------------------------------------------------------------ text pages
        self.pages_by_work: dict[str, list[dict]] = {}
        self.page_of_seg: dict[str, str] = {}
        segs_by_work = defaultdict(list)
        for s in kb.segments.values():
            segs_by_work[s["work"]].append(s)
        for wid, segs in segs_by_work.items():
            segs.sort(key=lambda s: (s.get("order", 0), s["id"]))
            # a page = consecutive segments of one group (a long sutta's parts, a Vinaya rule, a chapter) or,
            # for ungrouped segments, of one context (a vagga, a book); at most 40 segments per page
            pages, cur, cur_key = [], [], None
            for s in segs:
                key = ("g", s["group"]) if s.get("group") else ("c", tuple(s.get("context") or ()))
                if cur and (key != cur_key or len(cur) >= 40):
                    pages.append((cur_key, cur))
                    cur = []
                cur.append(s)
                cur_key = key
            if cur:
                pages.append((cur_key, cur))
            out = []
            for i, (key, ss) in enumerate(pages, 1):
                pid = f"{i:04d}"
                url = f"text/{wid}/{pid}.html"
                title = self._page_title(ss)
                if key[0] == "c" and key[1] and len(ss) > 1:
                    title = f"{key[1][-1]}：{title}"
                out.append({"id": pid, "url": url, "segments": ss, "title": title})
                for s in ss:
                    self.page_of_seg[s["id"]] = url
            self.pages_by_work[wid] = out
        # ------------------------------------------------------------ analysis indexes
        self.clusters_by_concept = defaultdict(list)
        self.clusters_by_claim = defaultdict(list)
        for cl in self.an["clusters"].values():
            self.clusters_by_concept[cl["concept"]].append(cl)
            for m in cl["members"]:
                self.clusters_by_claim[m["claim_id"]].append(cl)
        self.comparison_by_concept = {c["concept"]: c for c in self.an["comparisons"].values()}
        self.conflicts_by_claim = defaultdict(list)
        self.conflicts_by_concept = defaultdict(list)
        for cf in self.an["conflicts"].values():
            for cid in cf["claims"]:
                self.conflicts_by_claim[cid].append(cf)
            for con in cf.get("concepts", []):
                self.conflicts_by_concept[con].append(cf)
        self.terms_by_system = defaultdict(list)
        self.terms_by_concept = defaultdict(list)
        for t in self.an["terms"].values():
            self.terms_by_system[t["system"]].append(t)
            for m in t["mappings"]:
                self.terms_by_concept[m["concept"]].append((t, m))
        self.overview_by_system = {o["system"]: o for o in self.an.get("overviews", {}).values()}
        self.relations_by_claim = defaultdict(list)
        for r in kb.relations.values():
            self.relations_by_claim[r["a"]].append(r)
            self.relations_by_claim[r["b"]].append(r)
        self.topics = dict(kb.topics)
        t3 = DATA / "topics3.json"
        if t3.exists():
            for t in load_json(t3)["topics"]:
                self.topics[t["id"]] = t
        self.topics_by_claim = defaultdict(list)
        for t in self.topics.values():
            for m in t["members"]:
                self.topics_by_claim[m["claim_id"]].append(t)
        self.stats = load_json(DATA / "analysis" / "stats.json") if (DATA / "analysis" / "stats.json").exists() else {}
        self.audit3 = load_json(DATA / "analysis" / "audit3.json") if (DATA / "analysis" / "audit3.json").exists() else {}
        self.audit3b = load_json(DATA / "analysis" / "audit3-rerun.json") if (DATA / "analysis" / "audit3-rerun.json").exists() else {}
        self.audit3c = load_json(DATA / "analysis" / "audit3-fresh.json") if (DATA / "analysis" / "audit3-fresh.json").exists() else {}
        self.audit3d = load_json(DATA / "analysis" / "audit3-concepts.json") if (DATA / "analysis" / "audit3-concepts.json").exists() else {}
        self.conceptfix = load_json(DATA / "analysis" / "conceptfix.json") if (DATA / "analysis" / "conceptfix.json").exists() else {}
        self.textfix = load_json(DATA / "analysis" / "textfix.json") if (DATA / "analysis" / "textfix.json").exists() else {}
        self.flagfix = load_json(DATA / "analysis" / "flagfix.json") if (DATA / "analysis" / "flagfix.json").exists() else {}
        self.audit3e = load_json(DATA / "analysis" / "audit3-textfix.json") if (DATA / "analysis" / "audit3-textfix.json").exists() else {}
        self.vlog = {}
        vdir = DATA / "verification3"
        if vdir.exists():
            for p in sorted(vdir.glob("*.json")):
                self.vlog.update({k: v for k, v in load_json(p)["claims"].items() if not k.startswith("_")})
        from .corpus3 import load_sources
        self.sources = load_sources()

    # ---------------------------------------------------------------- helpers
    def system_of(self, c: dict) -> str:
        return c.get("system") or c["tradition"]

    def sysname(self, sid: str) -> str:
        e = self.kb.registry.get(sid)
        return e["name_zh"] if e else sid

    def _page_title(self, segs: list[dict]) -> str:
        a, b = segs[0], segs[-1]
        la = a.get("label_zh") or a["label"]
        if len(segs) == 1:
            return la
        lb = b.get("label_zh") or b["label"]
        return f"{la} — {lb}"

    def domain_of(self, concept: str) -> str | None:
        if concept in self.concepts:
            return self.concepts[concept]["domain"]
        return None

    def claim_domains(self, c: dict) -> list[str]:
        """Every domain a claim touches, in stance order. A proposed concept (not in the ontology) counts under the domain
        the extractor gave it on this claim, or the one it usually has elsewhere."""
        if not hasattr(self, "_proposed_domain"):
            seen = defaultdict(Counter)
            for x in self.claims.values():
                for p in x.get("concept_proposals") or []:
                    if p.get("domain") in self.domains:
                        seen["proposed:" + p["label_zh"]][p["domain"]] += 1
            self._proposed_domain = {k: v.most_common(1)[0][0] for k, v in seen.items()}
        own = {"proposed:" + p["label_zh"]: p.get("domain") for p in c.get("concept_proposals") or []}
        out = []
        for s in c.get("stances", []):
            con = s["concept"]
            d = self.domain_of(con) or (own.get(con) if own.get(con) in self.domains else self._proposed_domain.get(con))
            if d and d not in out:
                out.append(d)
        return out

    def concept_label(self, concept: str) -> str:
        if concept.startswith("proposed:"):
            return concept.split(":", 1)[1] + "（提議中的概念）"
        c = self.concepts.get(concept)
        return c["label_zh"] if c else concept

    def stance_label(self, s: str) -> str:
        return self.vocab["stances"].get(s, {}).get("label_zh", s)

    def stance_polarity(self, s: str) -> str:
        return self.vocab["stances"].get(s, {}).get("polarity", "qualifier")

    def segment_label(self, sid: str) -> str:
        s = self.kb.segments.get(sid)
        if not s:
            return sid
        return s.get("label_zh") or s["label"]

    def work_title(self, wid: str) -> str:
        w = self.works.get(wid)
        return w["title_zh"] if w else wid

    def verdict(self, c: dict) -> str:
        v = c.get("provenance", {}).get("verification", {}).get("verdict")
        if v:
            return v
        by = c.get("provenance", {}).get("curation", {}).get("by", "")
        return "phase1" if by.startswith("agent:") and not c.get("system") else "not_checked"


# ------------------------------------------------------------------- parallel translations for quotes
def _norm(t: str) -> str:
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", t or "")).strip()


def parallel_for_quote(sd: "SiteData", ev: dict) -> list[tuple[str, str, str]]:
    """For an original-language quote from a line-aligned segment, the human translations of the same
    line(s): [(label, lang, text)]. Display only — translations withheld from AI are still shown to people."""
    if ev.get("role", "original") != "original" or "segment_id" not in ev:
        return []
    seg = sd.kb.segments.get(ev["segment_id"])
    if not seg or not seg.get("lines") or not seg.get("line_meta"):
        return []
    okey = next((k for k, m in seg["line_meta"].items() if m["role"] == "original"), None)
    if not okey:
        return []
    q = _norm(ev["quote"])
    lines = seg["lines"]
    joiner = "" if seg["line_meta"][okey].get("lang") in CJK_LANGS else " "
    hit = None
    for i in range(len(lines)):
        acc = ""
        for j in range(i, min(i + 12, len(lines))):
            part = _norm(lines[j].get(okey, ""))
            acc = (acc + joiner + part) if acc else part
            if q and q in acc:
                hit = (i, j)
                break
        if hit:
            break
    if not hit:
        return []
    out = []
    for k, m in seg["line_meta"].items():
        if m["role"] != "translation":
            continue
        parts = [lines[x].get(k, "") for x in range(hit[0], hit[1] + 1) if lines[x].get(k)]
        if parts:
            src = sd.sources.get(m["source_id"], {})
            label = src.get("translator") or src.get("title") or m["source_id"]
            out.append((label, m["lang"], ("" if m["lang"] in CJK_LANGS else " ").join(parts)))
    return out


# ------------------------------------------------------------------- URLs
# Shard mode (static hosting with a size limit, e.g. GitHub Pages): instead of one HTML file per claim, every claim page is
# rendered with the same template, packed into CLAIM_SHARDS gzip JSON shards (data/claim-shards/<n>.json.gz) and shown by one
# shell page, claim.html?id=<claim id>, which picks the shard by the FNV-1a hash of the id (same function in assets/app3.js).
CLAIM_SHARDS = 0


def claim_shard(cid: str) -> int:
    h = 0x811C9DC5
    for b in cid.encode("utf-8"):
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h % CLAIM_SHARDS


def claim_url(cid: str) -> str:
    return f"claim.html?id={cid}" if CLAIM_SHARDS else f"claim/{cid}.html"


def concept_url(cid: str) -> str:
    return f"concept/{cid}.html"


def domain_url(did: str) -> str:
    return f"domain/{did}.html"


def system_url(sid: str) -> str:
    return f"system/{sid}.html"


def work_url(wid: str) -> str:
    return f"work/{wid}.html"


def conflict_url(cid: str) -> str:
    return f"conflict/{cid}.html"


def topic_url(tid: str) -> str:
    return f"topic/{tid}.html"


# ------------------------------------------------------------------- text helpers
def is_cjk(lang: str) -> bool:
    return lang in CJK_LANGS


def short(text: str, n: int = 90) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 1] + "…"


def ev_text(ev: dict) -> str:
    return ev.get("quote", "")


def claim_quotes(c: dict, limit: int = 3) -> list[dict]:
    """Key quotes for a claim: principle evidence first, original before translation."""
    out, seen = [], set()
    evs = list(c["principle"]["support"]["evidence"])
    for el in c.get("justifications", []) + c.get("claimed_consequences", []):
        evs += el["support"]["evidence"]
    evs.sort(key=lambda e: {"original": 0, "commentary": 1, "translation": 2}.get(e.get("role", "original"), 3))
    for e in evs:
        q = e.get("quote", "")
        if q in seen:
            continue
        seen.add(q)
        out.append(e)
        if len(out) >= limit:
            break
    return out


def portfolio_payload(sd: SiteData, c: dict) -> dict:
    """Fields the Personal Ethics Portfolio captures when a claim is added."""
    return {"id": c["id"], "title": c.get("title_zh") or short(c["principle"]["statement_zh"], 24),
            "system": sd.system_of(c), "system_zh": sd.sysname(sd.system_of(c)),
            "principle": c["principle"]["statement_zh"],
            "justifications": [{"kind": j["kind"], "text": j["statement_zh"]} for j in c.get("justifications", [])],
            "consequences": [{"type": x["outcome_type"], "text": x["statement_zh"]} for x in c.get("claimed_consequences", [])],
            "assumptions": [{"kind": a["kind"], "text": a["statement_zh"]} for a in c.get("assumptions", [])],
            "scope": {"addressees": c["scope"].get("addressees_zh"), "conditions": c["scope"].get("conditions_zh")},
            "exceptions": [e["statement_zh"] for e in c.get("exceptions", [])],
            "stances": [{"concept": s["concept"], "stance": s["stance"], "polarity": sd.stance_polarity(s["stance"])}
                        for s in c.get("stances", [])]}


# ------------------------------------------------------------------- charts (inline SVG)
def svg_bars(rows: list[tuple[str, float]], width: int = 560, unit: str = "", max_value: float | None = None) -> str:
    """Horizontal bar chart. rows: (label, value)."""
    if not rows:
        return ""
    mx = max_value or max(v for _, v in rows) or 1
    bar_h, gap, lab_w = 18, 6, 170
    h = len(rows) * (bar_h + gap) + 4
    out = [f'<svg class="chart" viewBox="0 0 {width} {h}" role="img" width="100%" preserveAspectRatio="xMinYMin meet">']
    for i, (lab, v) in enumerate(rows):
        y = i * (bar_h + gap) + 2
        w = (width - lab_w - 60) * (v / mx if mx else 0)
        val = f"{v:.0f}{unit}" if isinstance(v, (int, float)) and float(v).is_integer() else f"{v:.1f}{unit}"
        out.append(f'<text x="{lab_w - 6}" y="{y + bar_h - 5}" text-anchor="end" class="cl">{_esc(lab)}</text>'
                   f'<rect x="{lab_w}" y="{y}" width="{max(w, 0.5):.1f}" height="{bar_h}" rx="3" class="cb"/>'
                   f'<text x="{lab_w + w + 5:.1f}" y="{y + bar_h - 5}" class="cv">{val}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_heat(rows: list[str], cols: list[str], cell, col_labels: dict | None = None, row_labels: dict | None = None,
             link=None) -> str:
    """Heatmap: cell(r, c) -> (value 0..1, text, title)."""
    cw, ch, lw, top = 34, 22, 150, 110
    w = lw + cw * len(cols) + 4
    h = top + ch * len(rows) + 4
    out = [f'<svg class="chart heat" viewBox="0 0 {w} {h}" role="img" width="100%" preserveAspectRatio="xMinYMin meet">']
    for j, c in enumerate(cols):
        x = lw + j * cw + cw / 2
        lab = (col_labels or {}).get(c, c)
        out.append(f'<text transform="translate({x:.0f},{top - 6}) rotate(-60)" class="cl">{_esc(lab)}</text>')
    for i, r in enumerate(rows):
        y = top + i * ch
        lab = (row_labels or {}).get(r, r)
        out.append(f'<text x="{lw - 6}" y="{y + ch - 7}" text-anchor="end" class="cl">{_esc(lab)}</text>')
        for j, c in enumerate(cols):
            v, txt, title = cell(r, c)
            x = lw + j * cw
            op = 0.06 + 0.94 * max(0.0, min(1.0, v))
            rect = (f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" rx="2" class="hc" '
                    f'style="fill-opacity:{op:.2f}"><title>{_esc(title)}</title></rect>'
                    f'<text x="{x + cw / 2:.0f}" y="{y + ch - 7}" text-anchor="middle" class="hv{" hi" if v > .55 else ""}">{_esc(txt)}</text>')
            if link:
                href = link(r, c)
                if href:
                    rect = f'<a href="{_esc(href)}">{rect}</a>'
            out.append(rect)
    out.append("</svg>")
    return "".join(out)


def _esc(s) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


# ------------------------------------------------------------------- client data
def client_data(sd: SiteData) -> dict[str, str]:
    """data/*.js shards for search / compare / review / portfolio."""
    files = {}
    systems = [{"id": s["id"], "name": s["name_zh"], "n": len(sd.claims_by_system.get(s["id"], []))}
               for s in sd.systems if sd.claims_by_system.get(s["id"])]
    meta = {
        "systems": systems,
        "works": {w["id"]: [w["title_zh"], w.get("system")] for w in sd.works.values()},
        "concepts": {c["id"]: [c["label_zh"], c["domain"]] for c in sd.concepts.values()},
        "domains": {d["id"]: d["label_zh"] for d in sd.domains.values()},
        "stances": {k: [v["label_zh"], v["polarity"]] for k, v in sd.vocab["stances"].items()},
        "types": TYPE_ZH,
        "verdicts": VERDICT_ZH,
        "conflicts": {cf["id"]: [cf["type"], cf["title_zh"], cf["claims"], cf.get("concepts", [])]
                      for cf in sd.an["conflicts"].values()},
        "conflict_types": CONFLICT_ZH,
        "comparisons": {c["concept"]: {"summary": c["summary_zh"], "q": c["question_zh"],
                                       "pos": {p["system"]: [p["position_zh"], p["claims"][:12]] for p in c["positions"]},
                                       "conflicts": c.get("conflicts", [])}
                        for c in sd.an["comparisons"].values()},
    }
    files["meta.js"] = "window.WMC_META=" + _js(meta) + ";\n"
    for s in systems:
        rows = []
        for c in sorted(sd.claims_by_system[s["id"]], key=lambda c: c["id"]):
            seg = sd.kb.segments.get(c["segment_ids"][0], {})
            rows.append([c["id"], seg.get("work", ""), c.get("title_zh") or short(c["principle"]["statement_zh"], 24),
                         short(c["principle"]["statement_zh"], 160),
                         "|".join(st["concept"] for st in c.get("stances", [])),
                         "|".join(st["stance"] for st in c.get("stances", [])),
                         c["claim_type"], (c.get("strength") or {}).get("level", ""), sd.verdict(c),
                         sd.segment_label(c["segment_ids"][0]),
                         " ".join(ev_text(e) for e in claim_quotes(c, 2))[:240],
                         "|".join(sd.claim_domains(c))])
        files[f"claims-{s['id']}.js"] = (f"(window.WMC_CLAIMS=window.WMC_CLAIMS||{{}})[{json.dumps(s['id'])}]=" + _js(rows) + ";\n")
    # full-text shards of the texts themselves (loaded on demand by the search page)
    for wid in sd.pages_by_work:
        rows = []
        for pg in sd.pages_by_work[wid]:
            for seg in pg["segments"]:
                txt = " ／ ".join(t["text"] for t in seg.get("texts", []))
                rows.append([seg["id"], pg["url"], seg.get("label_zh") or seg["label"], txt])
        files[f"texts-{wid}.js"] = (f"(window.WMC_TEXTS=window.WMC_TEXTS||{{}})[{json.dumps(wid)}]=" + _js(rows) + ";\n")
    return files


def _js(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# ------------------------------------------------------------------- build
def build(out: Path = SITE_OUT, kb=None, only: set[str] | None = None, shards: int = 0) -> int:
    global CLAIM_SHARDS
    CLAIM_SHARDS = shards
    kb = kb or load()
    sd = SiteData(kb)
    env = Environment(loader=FileSystemLoader(TPL), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.globals.update(
        sd=sd, kb=kb, generated_at=_timestamp(), source_commit=_commit(),
        LAYER_PLAIN=LAYER_PLAIN, STATUS_PLAIN=STATUS_PLAIN, ISTATUS_PLAIN=ISTATUS_PLAIN, TYPE_ZH=TYPE_ZH,
        VERDICT_ZH=VERDICT_ZH, SPEECH_ZH=SPEECH_ZH, CONFLICT_ZH=CONFLICT_ZH, SKOS_ZH=SKOS_ZH, DIFF_ZH=DIFF_ZH,
        claim_url=claim_url, concept_url=concept_url, domain_url=domain_url, system_url=system_url,
        claim_shards=shards, work_url=work_url, conflict_url=conflict_url, topic_url=topic_url, short=short, is_cjk=is_cjk,
        claim_quotes=claim_quotes, derive_cn=cn.derive, commentary_blocks=commentary_blocks,
        svg_bars=svg_bars, svg_heat=svg_heat, tojson=_js,
        portfolio_payload=lambda c: portfolio_payload(sd, c),
        parallel_for_quote=lambda ev: parallel_for_quote(sd, ev),
        pop_labels=lambda tags: "、".join(sd.vocab["populations"].get(t, {}).get("label_zh", t) for t in tags))
    env.filters.update(
        sysname_of=sd.sysname,
        screen_of=lambda sid: sd.screening.get(sid, {}),
        claims_n=lambda sid: len(sd.claims_by_seg.get(sid, [])),
        concept_claims_n=lambda con: len(sd.claims_by_concept.get(con, [])),
        system_of_id=lambda cid: sd.system_of(sd.claims[cid]) if cid in sd.claims else None)
    if out.exists() and only is None:
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(parents=True, exist_ok=True)
    n = 0

    def page(rel: str, template: str, nav: str = "", **ctx):
        nonlocal n
        target = (out / rel).resolve()
        if out.resolve() not in target.parents or not rel.endswith(".html"):
            raise ValueError(f"refusing to write outside the site: {rel}")
        depth = rel.count("/")
        html = env.get_template(template).render(root="../" * depth, nav=nav, here=rel, **ctx)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
        n += 1

    for f in ("site.css", "v3.css"):
        shutil.copyfile(STATIC / f, out / "assets" / f)
    for f in (STATIC / "v3").glob("*.js"):
        shutil.copyfile(f, out / "assets" / f.name)
    for name, content in client_data(sd).items():
        (out / "data" / name).write_text(content, encoding="utf-8")
    from .export import write_downloads
    downloads = write_downloads(sd, out / "data")
    from . import core as CORE
    core_set = CORE.write(sd, out / "data")

    # --------------------------------------------------------------- pages
    page("index.html", "home.html", "home")
    page("guide.html", "guide.html", "guide")
    page("systems.html", "systems.html", "systems")
    for s in sd.systems:
        if sd.claims_by_system.get(s["id"]) or any(w.get("system") == s["id"] for w in sd.works.values()):
            page(system_url(s["id"]), "system.html", "systems", s=s)
    for wid, w in sd.works.items():
        page(work_url(wid), "work.html", "systems", w=w, pages=sd.pages_by_work.get(wid, []))
        pages = sd.pages_by_work.get(wid, [])
        for i, pg in enumerate(pages):
            page(pg["url"], "text.html", "systems", w=w, pg=pg,
                 prev=pages[i - 1] if i else None, next=pages[i + 1] if i + 1 < len(pages) else None)
    if shards:
        packs: dict[int, dict] = {}
        tpl = env.get_template("claim.html")
        for cid, c in sd.claims.items():
            html = tpl.render(root="", nav="", here="claim.html", c=c)
            title = html[html.index("<title>") + 7:html.index(" · World Moral Code</title>")]
            body = html[html.index('<main id="main">') + 16:html.rindex("</main>")]
            packs.setdefault(claim_shard(cid), {})[cid] = [title, body.strip()]
        (out / "data" / "claim-shards").mkdir(parents=True, exist_ok=True)
        for k, pack in packs.items():
            (out / "data" / "claim-shards" / f"{k}.json.gz").write_bytes(
                gzip.compress(json.dumps(pack, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9, mtime=0))
        page("claim.html", "claim_shell.html", "")
    else:
        for cid, c in sd.claims.items():
            page(claim_url(cid), "claim.html", "", c=c)
    page("domains.html", "domains.html", "domains")
    for did in sd.domains:
        page(domain_url(did), "domain.html", "domains", d=sd.domains[did])
    for con in sd.concepts.values():
        page(concept_url(con["id"]), "concept.html", "domains", con=con)
    page("topics.html", "topics.html", "topics")
    for t in sd.topics.values():
        page(topic_url(t["id"]), "topic.html", "topics", t=t)
    page("conflicts.html", "conflicts.html", "conflicts")
    for cf in sd.an["conflicts"].values():
        page(conflict_url(cf["id"]), "conflict.html", "conflicts", cf=cf)
    page("terms.html", "terms.html", "terms")
    page("compare.html", "compare.html", "compare")
    page("stats.html", "stats.html", "stats")
    page("downloads.html", "downloads.html", "downloads", dl=downloads)
    page("core.html", "core.html", "downloads", core=core_set)
    page("search.html", "search.html", "search")
    page("portfolio.html", "portfolio.html", "portfolio")
    page("review.html", "review.html", "review")
    page("sources.html", "sources.html", "sources")
    page("audit.html", "audit.html", "audit")
    return n


def main() -> int:
    n = build(shards=int(os.environ.get("WMC_CLAIM_SHARDS", "0") or 0))
    print(f"wrote {n} pages to {SITE_OUT}")
    return 0
