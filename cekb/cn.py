"""Derived Conditional Norm (CN) view — computed on demand, never stored.

CN ("who must / must-not do what, under which conditions, unless …") is only a
*derived* representation. It applies to action norms; for virtues, ideals,
value rankings and constitutive rules we return the reason it does not apply,
instead of forcing the claim into the template (report.md §7.1, H1/H2).
"""

from __future__ import annotations

MODALITY = {"action_obligation": "O（應當）", "action_prohibition": "F（不得）"}

NOT_APPLICABLE = {
    "virtue_or_character": "主張的核心是德性或態度，不是可以獨立描述的行為；硬套 CN 會把態度誤寫成行為。",
    "ideal_or_exhortation": "理想性的勸勉，強度與承擔者常依詮釋而變；CN 的單一模態會抹掉這點。",
    "value_ranking": "價值排序（X 重於 Y），本身不是行為規範；只有在具體衝突情境下才導出行為。",
    "voluntary_commitment": "以「已受持」為條件的承諾；可寫成條件式，但需另行表示自願受持的狀態。",
    "constitutive_rule": "構成性規則（X 算作 Y），不是命令；違反的後果是「不成立」而非受罰。",
    "other": "類型未定，不自動推導。",
}


def derive(claim: dict) -> dict:
    ct = claim["claim_type"]
    if ct not in MODALITY:
        return {"applicable": False, "reason_zh": NOT_APPLICABLE.get(ct, "不適用")}
    rules = [{
        "rule": "r1",
        "if_zh": claim["scope"]["conditions_zh"] or "（無明示條件）",
        "bearer_zh": claim["scope"]["addressees_zh"] or "（未明示）",
        "modality": MODALITY[ct],
        "action_zh": claim["principle"]["statement_zh"],
    }]
    for i, ex in enumerate(claim["exceptions"], start=2):
        rules.append({"rule": f"r{i}", "if_zh": ex["statement_zh"], "modality": "例外（覆寫 r1）",
                      "overrides": "r1", "layer": ex["support"]["layer"]})
    return {"applicable": True, "rules": rules,
            "caveat_zh": "這是由主張自動推導的檢視方式，不是原文，也不是主張本身。"}
