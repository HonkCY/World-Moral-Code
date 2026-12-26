"""Core set: at most 50 hand-picked claims per tradition, in short plain sentences, for people who want something small to use.

data/core/<system>.json is written by hand (one AI curator). Every item points at a claim of the full data base and quotes the
base text itself; `check` verifies the pointers, the quotations, the codes and that no stance was changed silently.
Written into site/data at build time: core.json, core.csv, core-concepts.csv; page core.html.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from .kb import DATA

DIR = DATA / "core"
LIMIT = 50
COLUMNS = [
    ("id", "核心集編號。試作期間可能變動，正式版發布後才固定。"),
    ("system", "傳統代號。"), ("source_zh", "出處。"),
    ("statement_zh", "短句，中文是整理者的轉述。"),
    ("condition_zh", "適用條件；空白表示核心校對時沒有發現要另外註明的條件。"),
    ("applies_to", "這條規範適用於誰，代號見 codes.csv。這一欄逐筆校對過，可以拿來篩選。"),
    ("concept_stance", "「概念=立場」，多組以 | 分隔。只留主要的概念，完整的在主張頁。只適合用來找相關主張，不能單獨拿來比較傳統。"),
    ("concept_zh", "同一欄的中文。"),
    ("rank_zh", "立場是 rank 時，寫明誰高於誰（A > B）。"),
    ("define_zh", "立場是 define 時，寫明定義的內容。內容相反的主張可能都標 define，比較時請看這一欄。"),
    ("limited", "yes 表示立場只在 condition_zh 寫的情況下成立，不要當成對整個主題的態度。"),
    ("domains", "生活領域。"),
    ("quote", "原文引文，多段以「 ‖ 」分隔。"),
    ("note_zh", "解讀上要注意的地方。"),
    ("claim_id", "完整主張的編號。"), ("url", "完整主張頁。"),
]


def load() -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(DIR.glob("*.json"))]


def check(sd) -> list[str]:
    bad = []
    for d in load():
        if len(d["items"]) > LIMIT:
            bad.append(f"{d['system']}: more than {LIMIT} items")
        for k in ("id", "claim_id", "statement_zh"):
            dup = [v for v, n in Counter(i[k] for i in d["items"]).items() if n > 1]
            bad += [f"{d['system']}: duplicate {k} {v}" for v in dup]
        for it in d["items"]:
            c = sd.claims.get(it["claim_id"])
            if not c:
                bad.append(f"{it['id']}: no claim {it['claim_id']}"); continue
            if sd.system_of(c) != d["system"]:
                bad.append(f"{it['id']}: claim of another system")
            if (c.get("reading") or {}).get("basis", "primary_text") != "primary_text":
                bad.append(f"{it['id']}: not a primary-text claim")
            if not it["applies_to"] or set(it["applies_to"]) - set(sd.vocab["populations"]):
                bad.append(f"{it['id']}: applies_to {it['applies_to']}")
            own = {f"{s['concept']}={s['stance']}" for s in c.get("stances") or []}
            for cs in it["concept_stance"]:
                con, st = cs.rsplit("=", 1)
                if st not in sd.vocab["stances"] or not (con in sd.concepts or con.startswith("proposed:")):
                    bad.append(f"{it['id']}: unknown code {cs}")
                elif own and cs not in own:         # phase-1 claims carry no stances: the core set supplies them
                    bad.append(f"{it['id']}: {cs} is not a stance of {it['claim_id']}")
            if any(cs.endswith("=rank") for cs in it["concept_stance"]) != bool(it.get("rank_zh")):
                bad.append(f"{it['id']}: rank stance and rank_zh do not go together")
            if any(cs.endswith("=define") for cs in it["concept_stance"]) != bool(it.get("define_zh")):
                bad.append(f"{it['id']}: define stance and define_zh do not go together")
            if it["id"] in d.get("retired_ids", []):
                bad.append(f"{it['id']}: retired id used again")
            if not it["quotes"]:
                bad.append(f"{it['id']}: no quotation")
            for q in it["quotes"]:
                seg = sd.kb.segments.get(q["segment_id"])
                if not seg and (q["segment_id"], q["quote"]) in {(e.get("segment_id"), e.get("quote")) for e in
                                                                 c["principle"]["support"].get("evidence") or []}:
                    continue        # a text kept out of the public repository: the quotation was verified with the claim
                if not seg or "".join(q["quote"].split()) not in "".join(json.dumps(seg, ensure_ascii=False).replace("\\n", "").replace('\\"', '"').split()):
                    bad.append(f"{it['id']}: quotation not in {q['segment_id']}: {q['quote'][:30]}")
    return bad


def _label(sd, con: str) -> str:
    return con.split(":", 1)[1] if con.startswith("proposed:") else sd.concepts[con]["label_zh"]


def rows(sd, doc: dict) -> list[dict]:
    from .export import SITE_URL
    out = []
    for it in doc["items"]:
        pairs = [cs.rsplit("=", 1) for cs in it["concept_stance"]]
        doms = []
        for con, _ in pairs:
            d = sd.domain_of(con)
            for x in ([d] if d else sd.claim_domains(sd.claims[it["claim_id"]])):
                if x not in doms:
                    doms.append(x)
        out.append({"id": it["id"], "system": doc["system"],
                    "source_zh": it.get("source_zh") or sd.segment_label(sd.claims[it["claim_id"]]["segment_ids"][0]),
                    "statement_zh": it["statement_zh"], "condition_zh": it.get("condition_zh") or "",
                    "applies_to": it["applies_to"], "concept_stance": it["concept_stance"],
                    "concept_zh": [f"{_label(sd, c)}：{sd.vocab['stances'][s]['label_zh']}" for c, s in pairs],
                    "rank_zh": it.get("rank_zh", ""), "define_zh": it.get("define_zh", ""),
                    "limited": "yes" if it.get("condition_zh") else "no", "domains": doms, "quote": [q["quote"] for q in it["quotes"]],
                    "note_zh": it.get("note_zh", ""), "claim_id": it["claim_id"],
                    "url": f"{SITE_URL}claim.html?id={it['claim_id']}"})
    return out


def write(sd, out: Path) -> dict:
    """Write the files; return what the page needs."""
    from .export import QUOTE_SEP, _write
    bad = check(sd)
    if bad:
        raise ValueError("core set: " + "; ".join(bad[:20]))
    docs = load()
    name = {s["id"]: s["name_zh"] for s in sd.systems}
    sets = [{"id": d["system"], "name_zh": name[d["system"]], "missing_zh": d["missing_zh"], "retired_ids": d.get("retired_ids", []), "rows": rows(sd, d),
             "domains": Counter(x for r in rows(sd, d) for x in r["domains"])} for d in docs]
    cell = lambda k, v: (QUOTE_SEP if k == "quote" else "|").join(v) if isinstance(v, list) else v    # noqa: E731
    files = [_write(out / "core.csv", [k for k, _ in COLUMNS],
                    ([cell(k, r[k]) for k, _ in COLUMNS] for s in sets for r in s["rows"]))]
    js = {"name": "World Moral Code core set", "status": "pilot", "human_reviewed": False,
          "note_zh": "AI 整理，未經人工審閱。每個傳統最多 50 筆，不代表整個傳統，也不代表整理者贊同。",
          "licence_zh": "短句與標註 CC BY-NC-SA 4.0；引文依各來源條款。", "columns": dict(COLUMNS),
          "systems": [{"id": s["id"], "name_zh": s["name_zh"], "missing_zh": s["missing_zh"], "retired_ids": s["retired_ids"], "items": s["rows"]} for s in sets]}
    p = out / "core.json"
    p.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    files.append({"name": p.name, "rows": sum(len(s["rows"]) for s in sets), "mb": round(p.stat().st_size / 1e6, 2)})

    # how every concept used in the core set is treated in the FULL data, per tradition
    used = sorted({cs.rsplit("=", 1)[0] for d in docs for it in d["items"] for cs in it["concept_stance"]})
    pol = {k: v["polarity"] for k, v in sd.vocab["stances"].items()}
    n: dict = {}
    for c in sd.claims.values():
        for s in c.get("stances") or []:
            t = n.setdefault((s["concept"], sd.system_of(c)), Counter())
            t[pol[s["stance"]]] += 1
            t["n"] += 1
            t["conditional"] += bool((c.get("scope") or {}).get("conditions_zh") or c.get("exceptions"))

    def crow():
        for con in used:
            for s in sd.systems:
                t = n.get((con, s["id"]), Counter())
                yield [con, _label(sd, con), s["id"], t["n"], t["positive"], t["negative"], t["qualifier"], t["conditional"],
                       "yes" if t["n"] else "not_seen"]
    files.append(_write(out / "core-concepts.csv", ["concept", "label_zh", "system", "n_claims", "positive", "negative",
                                                    "define_rank_exempt", "with_condition_or_exception", "seen"], crow()))
    return {"sets": sets, "files": files, "columns": COLUMNS, "limit": LIMIT}
