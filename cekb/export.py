"""Files for people who want the data, not the site: CSV written into site/data at build time (not kept in git).

claims-<system>.csv   one row per claim, with the full statement, the quotation and links
coverage.csv          traditions x domains (0 = no claim tagged there in the collected texts)
works.csv             which texts were collected, from which sources, and what was left out
"""
from __future__ import annotations

import csv
from pathlib import Path

SITE_URL = "https://honkcy.github.io/World-Moral-Code/"
LAYERS = {"primary_text": "primary_text", "commentary_work": "commentary", "interpretation": "commentary"}

COLUMNS = [
    ("id", "主張編號。"),
    ("system", "傳統代號（中文名稱見下表）。"),
    ("work", "典籍代號，對應 works.csv 的 work。"),
    ("source_zh", "出處，中文標示到章節。"),
    ("text_layer", "文本層級：primary_text（典籍本文）、commentary（注疏或解釋性著作的說法）。"),
    ("claim_type", "主張類型，例如 action_obligation（應做）、action_prohibition（不應做）、virtue_or_character（德行與品格）。"),
    ("title_zh", "短標題，只供瀏覽；判斷意思請看 statement_zh。"),
    ("statement_zh", "完整主張，中文是整理者的轉述。"),
    ("addressees_zh", "原文說的對象；空白表示原文沒有明說。"),
    ("conditions_zh", "適用條件；空白表示原文沒有明說。"),
    ("population", "對象標籤，多個以 | 分隔；空白表示沒有對應的標籤，請看 addressees_zh。"),
    ("concept_stance", "概念與立場成對寫成「概念=立場」，多組以 | 分隔。立場是對概念主題的態度。"),
    ("domains", "這筆主張涉及的生活領域，可以不只一個。空白表示沒有可對應的領域。"),
    ("strength", "文本給的分量：absolute、strong、moderate、weak、unspecified（文本沒有明示）。"),
    ("interpretation", "direct_textual_claim（原文直接說）、reasonable_interpretation（需要解讀）、contested（有不同讀法）、undeterminable（無法確定）。"),
    ("reasons_zh", "文本給的理由，多項以「；」分隔。"),
    ("n_consequences", "文本宣稱的後果有幾項；內容見主張頁。"),
    ("n_exceptions", "例外有幾項；內容見主張頁。"),
    ("quote", "支持主張的第一段引文，逐字取自所用底本。其餘引文見主張頁。"),
    ("quote_role", "引文是 original（原文）、translation（譯文）或 commentary（注釋）。"),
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
    ev = next((e for e in evs if e.get("quote") and e.get("role", "original") == "original"),
              next((e for e in evs if e.get("quote")), {}))
    sc = c.get("scope") or {}
    basis = (c.get("reading") or {}).get("basis", "primary_text")
    return [c["id"], sd.system_of(c), seg.get("work", ""), sd.segment_label(c["segment_ids"][0]), LAYERS.get(basis, basis),
            c["claim_type"], c.get("title_zh", ""), c["principle"]["statement_zh"], sc.get("addressees_zh") or "",
            sc.get("conditions_zh") or "", "|".join((c.get("population") or {}).get("tags") or []),
            "|".join(f"{s['concept']}={s['stance']}" for s in c.get("stances", [])), "|".join(sd.claim_domains(c)),
            (c.get("strength") or {}).get("level", ""), c.get("interpretation_status", ""),
            "；".join(j["statement_zh"].rstrip("。") for j in c.get("justifications", [])),
            len(c.get("claimed_consequences", [])), len(c.get("exceptions", [])), ev.get("quote", ""), ev.get("role", "original") if ev else "",
            sd.verdict(c), f"{SITE_URL}claim.html?id={c['id']}"]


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
    return {"systems": systems, "coverage": cov, "works": wk, "columns": COLUMNS,
            "domains": [(d, x["label_zh"]) for d, x in sd.domains.items()]}
