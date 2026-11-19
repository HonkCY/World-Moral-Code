"""Descriptive statistics over the whole knowledge base (concept doc Step 7; 12.3).

    python3 -m cekb stats   →  data/analysis/stats.json  (+ CSV files for download)

Every number is descriptive of the *collected corpus*. Frequencies are not legitimacy; corpora
differ in size and genre; unitization changes counts (so both claims and norm clusters are
reported); traditions are not independent samples. The site prints these caveats with the numbers.
"""
from __future__ import annotations

import csv
import io
from collections import Counter, defaultdict

from . import analysis as AN
from .kb import load
from .util import DATA, dump_json, load_json

SUPER = {"supernatural_reward", "supernatural_status", "divine_punishment", "karmic_rebirth", "liberation_salvation"}
WORLD = {"worldly_benefit", "worldly_harm", "social_political", "relational", "legal_penalty", "communal_sanction"}
CHAR = {"character", "psychological", "moral_evaluation"}
HEALTH = {"health_risk"}
GENERAL_POP = {"all_people", "adherents", "laity", "householders"}


def pct(a, b):
    return round(100.0 * a / b, 1) if b else 0.0


def compute(kb=None) -> dict:
    from .site3 import SiteData, svg_bars, svg_heat
    kb = kb or load()
    sd = SiteData(kb)
    vocab = sd.vocab
    an = AN.load_all()
    systems = [s for s in sd.systems if sd.claims_by_system.get(s["id"])]
    sids = [s["id"] for s in systems]
    names = {s["id"]: s["name_zh"] for s in systems}
    dom_ids = list(sd.domains)
    dom_names = {d: sd.domains[d]["label_zh"] for d in dom_ids}

    segs_by_sys = Counter()
    chars_by_sys = Counter()
    for s in kb.segments.values():
        w = sd.works.get(s["work"], {})
        sid = w.get("system") or s.get("system") or s["tradition"]
        segs_by_sys[sid] += 1
        chars_by_sys[sid] += sum(len(t["text"]) for t in s.get("texts", []) if t["role"] == "original") or \
            sum(len(t["text"]) for t in s.get("texts", []) if t["role"] == "translation")
    norm_by_sys = Counter()
    for sid_seg, r in sd.screening.items():
        seg = kb.segments.get(sid_seg)
        if seg and r.get("normative") in ("yes", "partial"):
            w = sd.works.get(seg["work"], {})
            norm_by_sys[w.get("system") or seg["tradition"]] += 1
    clusters_by_sys = defaultdict(set)
    for cl in an["clusters"].values():
        for m in cl["members"]:
            c = kb.claims.get(m["claim_id"])
            if c:
                clusters_by_sys[sd.system_of(c)].add(cl["id"])

    per = {}
    for sid in sids:
        cs = sd.claims_by_system[sid]
        n = len(cs)
        dom = Counter()
        con = Counter()
        typ = Counter(c["claim_type"] for c in cs)
        stance_pol = Counter()
        strength = Counter((c.get("strength") or {}).get("level", "unspecified") for c in cs)
        jk = Counter()
        oc = Counter()
        groups = Counter()
        has_j = has_c = has_cond = has_exc = has_ass = restricted = 0
        n_exc = 0
        for c in cs:
            ds = {sd.domain_of(st["concept"]) for st in c.get("stances", [])} - {None}
            for d in ds:
                dom[d] += 1
            for st in c.get("stances", []):
                con[st["concept"]] += 1
                stance_pol[sd.stance_polarity(st["stance"])] += 1
            kinds = {j["kind"] for j in c.get("justifications", [])}
            for k in kinds:
                jk[k] += 1
            ots = {x["outcome_type"] for x in c.get("claimed_consequences", [])}
            for o in ots:
                oc[o] += 1
            if ots & SUPER:
                groups["super"] += 1
            if ots & WORLD:
                groups["world"] += 1
            if ots & CHAR:
                groups["char"] += 1
            if ots & HEALTH:
                groups["health"] += 1
            has_j += bool(kinds)
            has_c += bool(ots)
            has_cond += bool(c["scope"].get("conditions_zh"))
            has_exc += bool(c.get("exceptions"))
            n_exc += len(c.get("exceptions", []))
            has_ass += bool(c.get("assumptions"))
            tags = set((c.get("population") or {}).get("tags", []))
            restricted += bool(tags and not tags <= GENERAL_POP)
        per[sid] = {
            "name": names[sid], "claims": n, "segments": segs_by_sys[sid], "normative_segments": norm_by_sys[sid],
            "chars": chars_by_sys[sid], "clusters": len(clusters_by_sys[sid]),
            "works": sum(1 for w in sd.works.values() if w.get("system") == sid),
            "by_domain": dict(dom), "by_concept": dict(con), "by_type": dict(typ), "by_strength": dict(strength),
            "stance_polarity": dict(stance_pol), "justification_kinds": dict(jk), "outcome_types": dict(oc),
            "outcome_groups": dict(groups),
            "pct_with_reason": pct(has_j, n), "pct_with_consequence": pct(has_c, n), "pct_with_conditions": pct(has_cond, n),
            "pct_with_exceptions": pct(has_exc, n), "mean_exceptions": round(n_exc / n, 2) if n else 0,
            "pct_with_assumptions": pct(has_ass, n), "pct_population_restricted": pct(restricted, n),
            "by_domain_rows": [[dom_names[d], v] for d, v in sorted(dom.items(), key=lambda x: -x[1]) if d in dom_names][:14],
            "justification_rows": [[vocab["justification_kinds"].get(k, {}).get("label_zh", k), pct(v, n)]
                                   for k, v in jk.most_common(10)],
            "outcome_rows": [[vocab["outcome_types"].get(k, {}).get("label_zh", k), pct(v, n)] for k, v in oc.most_common(10)],
        }

    # ------------------------------------------------------------ sections for the stats page
    sections = []
    rows = []
    for sid in sids:
        p = per[sid]
        rows.append([names[sid], p["works"], f"{p['segments']:,}", f"{p['normative_segments']:,}", f"{p['claims']:,}",
                     round(p["claims"] / p["normative_segments"], 2) if p["normative_segments"] else "—",
                     p["clusters"] or "—"])
    sections.append({"id": "scale", "title": "規模",
                     "note": "段：收錄的原文段落數；有規範內容：篩選時判定含規範性內容（是或部分）的段數；規範分群：該傳統的主張落在多少個「要求內容相同」的分群——同一教導重複出現時，主張筆數會增加，分群數不會。",
                     "tables": [{"columns": ["傳統", "典籍", "段", "有規範內容的段", "主張", "每段主張數", "規範分群"], "rows": rows}]})

    def cov_cell(r, c):
        n = per[r]["claims"] or 1
        v = per[r]["by_domain"].get(c, 0)
        return (v / n / 0.35, str(v) if v else "", f"{names[r]}・{dom_names[c]}：{v} 筆（佔 {pct(v, n)}%）")
    cov_svg = svg_heat(sids, dom_ids, cov_cell, col_labels=dom_names, row_labels=names,
                       link=lambda r, c: f"domain/{c}.html")
    sections.append({"id": "coverage", "title": "涵蓋：各傳統談到哪些生活領域",
                     "note": "顏色深淺是該傳統的主張中、談到這個領域的比例（35% 以上為最深）；數字是筆數。一筆主張可同時涉及多個領域。",
                     "charts": [{"svg": cov_svg}]})

    def dist_table(key, labels, title, note):
        cols = list(labels)
        trs = []
        for sid in sids:
            d = per[sid][key]
            tot = sum(d.values()) or 1
            trs.append([names[sid]] + [f"{pct(d.get(k, 0), tot)}%" for k in cols])
        return {"title": title, "note": note, "columns": ["傳統"] + [labels[k] for k in cols], "rows": trs}

    from .site3 import TYPE_ZH
    sections.append({"id": "form", "title": "規範的形式與分量",
                     "tables": [dist_table("by_type", TYPE_ZH, "主張類型", "德性、勸勉與健康建議不會被改寫成「必須」。"),
                                dist_table("stance_polarity", {"positive": "正向（必須、建議、允許、讚揚）", "negative": "負向（禁止、勸阻、譴責）", "qualifier": "說明（例外、排序、界定）"},
                                           "立場方向", "以「主張 × 概念」計。"),
                                dist_table("by_strength", {k: v["label_zh"] for k, v in vocab["strength_levels"].items()},
                                           "文本自己給的分量", "「未說明」表示文本沒有分級的線索（多數語錄、格言如此）；律典與健康指引有明確分級。")]})
    jk_cols = [k for k, _ in Counter({k: sum(per[s]["justification_kinds"].get(k, 0) for s in sids)
                                     for k in vocab["justification_kinds"]}).most_common(9)]
    sections.append({"id": "reasons", "title": "理由：各傳統怎樣說明「為什麼」",
                     "note": "每一格是該傳統的主張中，至少給出一個此類理由的比例。很多主張不給理由。",
                     "tables": [{"columns": ["傳統", "有給理由"] + [vocab["justification_kinds"][k]["label_zh"] for k in jk_cols],
                                 "rows": [[names[s], f"{per[s]['pct_with_reason']}%"] +
                                          [f"{pct(per[s]['justification_kinds'].get(k, 0), per[s]['claims'])}%" for k in jk_cols] for s in sids]}]})
    sections.append({"id": "consequences", "title": "宣稱的後果",
                     "note": "超自然：業報與來世、天國、神罰、超自然賞報；現世：財富、刑罰、人際與社會；品格與心理；健康風險（統計）。宗教傳統宣稱的超自然後果與健康指引的統計風險不是同一類證據，這裡只是並列。",
                     "tables": [{"columns": ["傳統", "有宣稱後果", "超自然", "現世", "品格與心理", "健康風險"],
                                 "rows": [[names[s], f"{per[s]['pct_with_consequence']}%",
                                           f"{pct(per[s]['outcome_groups'].get('super', 0), per[s]['claims'])}%",
                                           f"{pct(per[s]['outcome_groups'].get('world', 0), per[s]['claims'])}%",
                                           f"{pct(per[s]['outcome_groups'].get('char', 0), per[s]['claims'])}%",
                                           f"{pct(per[s]['outcome_groups'].get('health', 0), per[s]['claims'])}%"] for s in sids]}]})
    sections.append({"id": "complexity", "title": "條件複雜度",
                     "note": "有條件：寫出了適用的時間、狀態或情境；對象受限：只對特定身分（出家眾、統治者、某年齡層……）而非所有人；有前提：文本可見的神學、形上學或人性論前提。",
                     "tables": [{"columns": ["傳統", "有條件", "有例外", "平均例外數", "對象受限", "有前提"],
                                 "rows": [[names[s], f"{per[s]['pct_with_conditions']}%", f"{per[s]['pct_with_exceptions']}%",
                                           per[s]["mean_exceptions"], f"{per[s]['pct_population_restricted']}%",
                                           f"{per[s]['pct_with_assumptions']}%"] for s in sids]}]})
    # similarity of concerns
    csets = {s: {c for c, v in per[s]["by_concept"].items() if v >= 1 and not c.startswith("proposed:")} for s in sids}

    def sim_cell(a, b):
        A, B = csets[a], csets[b]
        j = len(A & B) / len(A | B) if (A | B) else 0
        return (j / 0.6, f"{j:.2f}" if a != b else "", f"{names[a]} × {names[b]}：共同概念 {len(A & B)}／聯集 {len(A | B)}（Jaccard {j:.2f}）")
    sections.append({"id": "similarity", "title": "關注重疊度",
                     "note": "兩個傳統有主張談到的概念，交集除以聯集（Jaccard）。它衡量「關心的事情」重疊多少，不衡量「立場」是否相同；語料越大，談到的概念越多，數值也會受影響。",
                     "charts": [{"svg": svg_heat(sids, sids, sim_cell, col_labels=names, row_labels=names)}]})
    # distinctive concepts
    tot_con = Counter()
    for s in sids:
        tot_con.update(per[s]["by_concept"])
    all_claims = sum(per[s]["claims"] for s in sids) or 1
    dist_rows = []
    for s in sids:
        n = per[s]["claims"] or 1
        lifts = []
        for con, v in per[s]["by_concept"].items():
            if v < 3 or con not in sd.concepts:
                continue
            lift = (v / n) / (tot_con[con] / all_claims)
            lifts.append((lift, con, v))
        lifts.sort(reverse=True)
        dist_rows.append([names[s], "、".join(f"{sd.concepts[c]['label_zh']}（{v}）" for _, c, v in lifts[:6]) or "—"])
    sections.append({"id": "distinctive", "title": "各傳統特別常談的概念",
                     "note": "相對於全部語料，該傳統的主張中比例特別高的概念（至少 3 筆）。這反映收錄文本的重心，例如律典會讓出家生活的概念特別突出。",
                     "tables": [{"columns": ["傳統", "概念（筆數）"], "rows": dist_rows}]})
    # conflicts
    cf_types = Counter(c["type"] for c in an["conflicts"].values())
    if cf_types:
        from .site3 import CONFLICT_ZH
        sections.append({"id": "conflicts", "title": "衝突分析的分類",
                         "tables": [{"columns": ["類型", "組數"], "rows": [[CONFLICT_ZH.get(k, k), v] for k, v in cf_types.most_common()]}]})
    # burden scenarios
    if an["burden"]:
        brows = []
        for b in an["burden"].values():
            lo = sum(i["minutes_per_week"][0] for i in b["items"])
            hi = sum(i["minutes_per_week"][1] for i in b["items"])
            brows.append([b["title_zh"], f"{lo / 60:.1f}–{hi / 60:.1f} 小時", f"{lo / 60 / 7:.1f}–{hi / 60 / 7:.1f} 小時"])
        sections.append({"id": "burden", "title": "資源負擔：如果全部照做，每週要多少時間",
                         "note": "依各項規範或建議所寫的時間要求加總，假設寫在情境說明中；不含工作、通勤等。只是估算，不是建議。",
                         "tables": [{"columns": ["情境", "每週", "平均每天"], "rows": brows}]})

    # ------------------------------------------------------------ pipeline (audit page)
    pipe = {}
    for wid in sorted(sd.works):
        cs = sd.claims_by_work.get(wid, [])
        segs = [s for s in kb.segments.values() if s["work"] == wid]
        if not segs:
            continue
        vv = Counter(sd.verdict(c) for c in cs)
        pipe[wid] = {"segments": len(segs),
                     "normative": sum(1 for s in segs if sd.screening.get(s["id"], {}).get("normative") in ("yes", "partial")),
                     "screened": sum(1 for s in segs if s["id"] in sd.screening),
                     "claims": len(cs), "ok": vv.get("ok", 0), "revised": vv.get("revised", 0),
                     "flagged": vv.get("flagged", 0), "not_checked": vv.get("not_checked", 0) + vv.get("phase1", 0)}
    return {"note": "Descriptive statistics of the collected corpus (cekb/stats.py). Not a ranking of traditions.",
            "systems": per, "sections": sections, "coverage_svg": cov_svg, "pipeline": {"works": pipe},
            "downloads": [["claims.csv", "全部主張（CSV：傳統、典籍、類型、分量、概念、立場、理由數、後果數、驗證狀態）"],
                          ["coverage.csv", "傳統 × 領域主張數（CSV）"]],
            "_csv": _csvs(sd, sids, dom_ids, per)}


def _csvs(sd, sids, dom_ids, per) -> dict[str, str]:
    out = {}
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["id", "system", "work", "segment", "claim_type", "strength", "concepts", "stances", "domains",
                "n_justifications", "n_consequences", "n_exceptions", "verification", "title_zh"])
    for c in sorted(sd.claims.values(), key=lambda c: c["id"]):
        seg = sd.kb.segments.get(c["segment_ids"][0], {})
        sts = c.get("stances", [])
        w.writerow([c["id"], sd.system_of(c), seg.get("work", ""), c["segment_ids"][0], c["claim_type"],
                    (c.get("strength") or {}).get("level", ""), "|".join(s["concept"] for s in sts),
                    "|".join(s["stance"] for s in sts), "|".join(sorted({sd.domain_of(s["concept"]) or "" for s in sts} - {""})),
                    len(c.get("justifications", [])), len(c.get("claimed_consequences", [])), len(c.get("exceptions", [])),
                    sd.verdict(c), c.get("title_zh", "")])
    out["claims.csv"] = buf.getvalue()
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["system"] + dom_ids)
    for s in sids:
        w.writerow([s] + [per[s]["by_domain"].get(d, 0) for d in dom_ids])
    out["coverage.csv"] = buf.getvalue()
    return out


def main() -> int:
    st = compute()
    csvs = st.pop("_csv")
    dump_json(st, DATA / "analysis" / "stats.json")
    for name, text in csvs.items():
        (DATA / "analysis" / name).write_text(text, encoding="utf-8")
    print(f"stats for {len(st['systems'])} systems; {len(st['sections'])} sections → data/analysis/stats.json")
    return 0
