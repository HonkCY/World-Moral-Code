"""Files for people who want the data, not the site: CSV written into site/data at build time (not kept in git).

claims-<system>.csv   one row per claim, with the full statement, the quotation and links
coverage.csv          traditions x domains (0 = no claim tagged there in the collected texts)
codes.csv             every code used in the claim files (stances, concepts, claim types, populations...) with its meaning
works.csv             which texts were collected, from which sources, and what was left out
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

SITE_URL = "https://honkcy.github.io/World-Moral-Code/"
LAYERS = {"primary_text": "primary_text", "commentary_work": "commentary", "interpretation": "commentary"}

QUOTE_SEP = " ‖ "

# Chinese meanings for the code table; a code missing here fails the build (see code_rows)
STANCE_MEANING = {
    "require": "要求這樣做或抱持這種態度。", "recommend": "鼓勵、勸勉或建議，但不是硬性要求。", "permit": "明說可以。",
    "praise": "稱讚這種德行、人或理想。", "discourage": "勸人不要，但沒有禁止。", "prohibit": "不准。",
    "condemn": "譴責這種惡行、行為或人。", "exempt": "說明某條規範的例外或豁免。",
    "rank": "拿這個主題和別的事物比高低。代號不記錄誰高於誰，請看 statement_zh。", "define": "說明這種德行或義務是什麼，不表示贊成或反對。內容相反的主張可能都標 define，請看 statement_zh。"}
TYPE_MEANING = {
    "action_obligation": "應該做某個行為。", "action_prohibition": "不應該做某個行為。",
    "virtue_or_character": "談德行、態度或品格，不是單一行為。", "ideal_or_exhortation": "理想或勸勉。",
    "voluntary_commitment": "自願受持之後才適用的承諾。", "constitutive_rule": "規定什麼算作什麼，或怎樣才成立。",
    "value_ranking": "說一種價值或義務重於另一種。", "recommendation": "建議這樣做，不是義務。",
    "permission": "允許做，或免除義務。", "other": "不屬於以上各類。"}
STRENGTH_MEANING = {
    "absolute": "最根本的規範，或文本說沒有例外。", "strong": "明確有約束力，或強烈建議。", "moderate": "有約束力但較輕，或一般建議。",
    "weak": "次要、可選或附條件。", "unspecified": "文本沒有說輕重。"}

COLUMNS = [
    ("id", "主張編號。"),
    ("system", "傳統代號（中文名稱見下表）。"),
    ("work", "典籍代號，對應 works.csv 的 work。"),
    ("source_zh", "出處，中文標示到章節。"),
    ("text_layer", "文本層級：primary_text（典籍本文）、commentary（注疏或解釋性著作的說法）。"),
    ("claim_type", "主張類型，全部代號見下方代號表。"),
    ("title_zh", "短標題，只供瀏覽；判斷意思請看 statement_zh。"),
    ("statement_zh", "完整主張，中文是整理者的轉述。"),
    ("addressees_zh", "說話或規範的對象。依語境推定的會註明；空白表示沒有另外記錄，不等於適用所有人。"),
    ("conditions_zh", "適用條件；空白表示沒有另外記錄，不等於無條件，條件可能已寫在 statement_zh 裡。"),
    ("population", "對象標籤，指這條規範適用於誰，多個以 | 分隔；空白表示沒有對應的標籤。目前只有斯多葛學派逐筆校對過；其他傳統各批標準不一，先不要拿來篩選。"),
    ("concept_stance", "概念與立場成對寫成「概念=立場」，多組以 | 分隔。立場是對概念主題的態度，只表示方向，不表示輕重；rank 不含誰高於誰，define 不含定義了什麼，內容相反的主張可能同代號，請看 statement_zh。代號見 codes.csv。"),
    ("domains", "這筆主張涉及的生活領域，可以不只一個。空白表示沒有可對應的領域。"),
    ("strength", "文本給的分量：absolute、strong、moderate、weak、unspecified（文本沒有明示）。大部分是 unspecified，不適合拿來排輕重。"),
    ("interpretation", "direct_textual_claim（原文直接說）、reasonable_interpretation（需要解讀）、contested（有不同讀法）、undeterminable（無法確定）。"),
    ("reasons_zh", "文本給的理由，多項以「；」分隔。"),
    ("n_consequences", "文本宣稱的後果有幾項；內容見主張頁。"),
    ("n_exceptions", "例外有幾項；內容見主張頁。"),
    ("quote", "支持主張的全部引文，逐字取自所用底本，多段以「 ‖ 」分隔，原文排在前面。理由與後果的引文見主張頁。"),
    ("n_quotes", "引文有幾段。"),
    ("quote_role", "引文是 original（原文）、translation（譯文）或 commentary（注釋），多段以 | 分隔，順序同 quote。"),
    ("ai_check", "第一輪 AI 驗證的結果：ok（沒有提出意見）、revised（提出意見後已修訂）、flagged（重大意見被修訂者駁回）、"
                 "not_checked／phase1（沒有經過這一輪）。這不是可信度排名，revised 不代表比 ok 差；都不是人工審閱。"),
    ("url", "主張頁，有全部引文、理由、後果、例外與已知問題。"),
]


def _write(path: Path, header: list, rows) -> dict:
    n = 0
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:   # BOM: spreadsheet programs then read it as UTF-8
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
            n += 1
    return {"name": path.name, "rows": n, "mb": round(path.stat().st_size / 1e6, 1)}


def claim_row(sd, c: dict) -> list:
    seg = sd.kb.segments.get(c["segment_ids"][0], {})
    evs = c["principle"]["support"].get("evidence") or []
    evs = sorted((e for e in evs if e.get("quote")), key=lambda e: e.get("role", "original") != "original")
    sc = c.get("scope") or {}
    basis = (c.get("reading") or {}).get("basis", "primary_text")
    return [c["id"], sd.system_of(c), seg.get("work", ""), sd.segment_label(c["segment_ids"][0]), LAYERS.get(basis, basis),
            c["claim_type"], c.get("title_zh", ""), c["principle"]["statement_zh"], sc.get("addressees_zh") or "",
            sc.get("conditions_zh") or "", "|".join((c.get("population") or {}).get("tags") or []),
            "|".join(f"{s['concept']}={s['stance']}" for s in c.get("stances", [])), "|".join(sd.claim_domains(c)),
            (c.get("strength") or {}).get("level", ""), c.get("interpretation_status", ""),
            "；".join(j["statement_zh"].rstrip("。") for j in c.get("justifications", [])),
            len(c.get("claimed_consequences", [])), len(c.get("exceptions", [])), QUOTE_SEP.join(e["quote"] for e in evs), len(evs),
            "|".join(e.get("role", "original") for e in evs),
            sd.verdict(c), f"{SITE_URL}claim.html?id={c['id']}"]


def code_rows(sd):
    from .site3 import ISTATUS_PLAIN, TYPE_ZH
    v = {k: list(x.values()) for k, x in sd.vocab.items()}
    for x in v["stances"]:
        yield ["stance", x["id"], x["label_zh"], STANCE_MEANING[x["id"]], ""]
    for k, zh in TYPE_ZH.items():
        yield ["claim_type", k, zh, TYPE_MEANING[k], ""]
    for x in v["populations"]:
        yield ["population", x["id"], x["label_zh"], "", ""]
    for x in v["strength_levels"]:
        yield ["strength", x["id"], x["label_zh"], STRENGTH_MEANING[x["id"]], ""]
    for k, zh in ISTATUS_PLAIN.items():
        yield ["interpretation", k, zh, "", ""]
    for k, x in sd.domains.items():
        yield ["domain", k, x["label_zh"], "", k]
    for x in sd.concepts.values():
        yield ["concept", x["id"], x["label_zh"], x.get("definition_zh", ""), x["domain"]]
    defs, doms, used = defaultdict(Counter), defaultdict(Counter), set()
    for c in sd.claims.values():
        used.update(s["concept"] for s in c.get("stances", []) if s["concept"].startswith("proposed:"))
        for p in c.get("concept_proposals") or []:
            defs["proposed:" + p["label_zh"]][p.get("definition_zh") or ""] += 1
            doms["proposed:" + p["label_zh"]][p.get("domain") or ""] += 1
    top = lambda n: n.most_common(1)[0][0] if n else ""      # noqa: E731
    for k in sorted(used):
        yield ["proposed_concept", k, k.split(":", 1)[1], top(defs[k]), top(doms[k])]


def write_downloads(sd, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    head = [k for k, _ in COLUMNS]
    systems = []
    for s in sd.systems:
        cs = sorted(sd.claims_by_system.get(s["id"], []), key=lambda c: c["id"])
        if cs:
            systems.append({"id": s["id"], "name_zh": s["name_zh"],
                            **_write(out / f"claims-{s['id']}.csv", head, (claim_row(sd, c) for c in cs))})
    doms = list(sd.domains)
    rows = []
    for s in systems:
        n = dict.fromkeys(doms, 0)
        for c in sd.claims_by_system[s["id"]]:
            for d in sd.claim_domains(c):
                n[d] += 1
        works = [w for w in sd.works.values() if w.get("system") == s["id"]]
        rows.append([s["id"], len(works), s["rows"]] + [n[d] for d in doms])
    cov = _write(out / "coverage.csv", ["system", "n_works", "n_claims"] + doms, rows)

    def work_rows():
        for w in sorted(sd.works.values(), key=lambda w: (str(w.get("system")), w["id"])):
            cv = w.get("coverage") or {}
            yield [w["id"], w.get("system", ""), w["title_zh"], w.get("title_orig", ""), w.get("layer", ""), w.get("genre", ""),
                   w.get("date_zh", ""), "yes" if cv.get("complete") else "no", cv.get("scope_zh") or "", cv.get("excluded_zh") or "",
                   "|".join(w.get("sources") or [])]
    wk = _write(out / "works.csv", ["work", "system", "title_zh", "title_orig", "layer", "genre", "date_zh", "complete",
                                    "scope_zh", "excluded_zh", "sources"], work_rows())
    cd = _write(out / "codes.csv", ["kind", "code", "label_zh", "meaning_zh", "domain"], code_rows(sd))
    small = [("立場", "stance"), ("主張類型", "claim_type"), ("對象", "population")]
    codes = [(zh, [r[1:4] for r in code_rows(sd) if r[0] == k]) for zh, k in small]
    return {"systems": systems, "codes_file": cd, "codes": codes, "coverage": cov, "works": wk, "columns": COLUMNS,
            "domains": [(d, x["label_zh"]) for d, x in sd.domains.items()]}
