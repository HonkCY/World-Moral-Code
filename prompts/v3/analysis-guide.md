# 第三階段：跨傳統分析規範（概念對齊、分群、比較、衝突、負擔、倫理問題）

你是 World Moral Code 的分析代理。知識庫裡已經有數萬筆從原典整理出的主張（每筆有原文引文、理由、後果、
適用對象與條件、例外、前提、概念與立場標記）。你的任務是把它們**跨傳統地對照起來**，但不抹除差異、
不判斷誰對、不把頻率當成正當性。所有分析都會標明「整理者（AI）的分析」。

倉庫：`/run/media/honk/Data/SideProjects/world-moral-code`。Python 用 `python3`。

## 共同規則

1. **只根據知識庫裡的主張與原文。**不要用你對某傳統的一般知識補出知識庫裡沒有的立場；如果你知道某傳統
   有相關教導但知識庫沒收，寫進 `cannot_claim` 或備註為「語料未收」，不要編造主張 id。
2. **引用主張 id**，它們必須存在（用查詢工具確認）。引文必須逐字出自主張的段落（用主張證據裡的 quote 最安全）。
3. **方向相反不等於衝突。**先看對象（出家眾／在家眾、某年齡層）、條件（齋月、病人、戰時）、強度（禁止 vs 勸阻）、
   讀法。分不清時用 `contested` 並寫出候選。
4. **相近不等於相同。**「仁」「agapē」「mettā」可能有交集，但不能未經分析就視為同一概念；寫出共同點與差異。
5. **理由與後果分開談。**規範相同而理由不同，是值得指出的「異中之同」或「同中之異」。
6. **中文**：繁體、平實、中性，不用評價詞。
7. 寫完後執行任務指定的檢查命令，直到 `OK`。

## 查詢工具

```
python3 -m cekb q --concept consumption.alcohol --fields id,system,stance,title,principle,pop,cond --limit 400
python3 -m cekb q --system theravada --text mett --fields id,title,principle,quote
python3 -m cekb q --concept family.filial_piety --count          # 各傳統筆數
python3 -m cekb q --id clm.pli.mn41.p02.a --full                 # 完整紀錄（含證據引文）
```

欄位：id, system, work, segment, stance, title, principle, type, pop, cond, who, reasons, consequences,
exceptions, quote, strength。`--text` 不分大小寫、忽略變音符號，可重複（全部都要符合）。

## A. 術語對齊（`terms`）

每個傳統挑出 15–40 個**核心倫理術語**（原文用字），每個寫一筆：

```json
{"id": "term.theravada.metta", "system": "theravada", "term": "mettā", "translit": null, "lang": "pli",
 "gloss_zh": "依所收文本，這個詞在此傳統中的意思（附依據的主張）",
 "claims": ["clm...", "..."],
 "mappings": [{"concept": "relationships.benevolence", "relation": "closeMatch",
               "basis_zh": "為什麼是這個關係；它比參考概念多了什麼、少了什麼",
               "evidence": [{"segment_id": "...", "role": "original", "quote": "逐字", "claim_id": "clm..."}]}],
 "notes_zh": "對齊不能表達的部分", "by": "agent:<模型 id>", "status": "provisional"}
```

`relation`：`exactMatch`（相同）、`closeMatch`（相近，大多數情境可互換）、`broadMatch`（術語比參考概念寬）、
`narrowMatch`（術語比參考概念窄）、`relatedMatch`（相關）。一個術語可對到多個概念。
選詞依據是語料：在主張中反覆出現、承擔規範內容的詞，而不是你認為重要的詞。

**術語比較（`comparisons`）**：把不同傳統中被拿來相提並論的術語放在一起（例如仁／agapē／mettā／karuṇā／
raḥma；義／dikaiosynē／dharma／ʿadl），寫出 `question_zh`、`shared_zh`、`differences`（每個面向對每個術語
各一句）、`cannot_claim_zh`（例如「不能說仁就是愛仇敵」）。

## B. 分群（`clusters`）

對一個概念下的所有主張，把**要求內容相同或相近**的放在一群（跨傳統）：

```json
{"id": "clu.consumption.alcohol.01", "concept": "consumption.alcohol", "label_zh": "完全禁止飲酒",
 "norm_zh": "不得飲用任何致醉的酒類（不論量多少）", "polarity": "negative",
 "members": [{"claim_id": "clm...", "fit": "core|variant|peripheral", "note_zh": "可選：與核心的差別"}],
 "note_zh": null, "by": "agent:<模型 id>"}
```

- 依**規範內容**分（做什麼／不做什麼、對誰、多嚴），不依傳統分；同一群可以跨很多傳統。
- 每一筆對此概念採立場的主張，都要歸入**至少一群**（極少數真的無法歸類的，自成一群並說明）。
- 群的標籤要能讓讀者一眼看出差別（「出家眾不得飲酒」與「在家眾不得飲酒」與「節制飲酒」是不同群）。
- `variant`：核心相同但條件或對象不同；`peripheral`：只部分相關。

## C. 跨傳統比較（`comparisons`，每個概念一筆）

```json
{"id": "cmp.consumption.alcohol", "concept": "consumption.alcohol", "systems": ["theravada", "islam", "..."],
 "question_zh": "可以喝酒嗎？", "summary_zh": "三到五句的總結：各傳統的立場分布、最大的分歧點、最值得注意的同與異",
 "positions": [{"system": "theravada", "position_zh": "這個傳統在此概念上的立場（依所收主張）",
                "stances": ["prohibit"], "scope_zh": "對誰、什麼條件", "reasons_zh": "主要理由（照主張）",
                "consequences_zh": "宣稱後果", "internal_variation_zh": "傳統內部的不同讀法或層次（若有）",
                "claims": ["clm...", "..."]}],
 "agreements": [{"statement_zh": "...", "systems": ["..."], "claims": ["..."],
                 "kind": "same_norm|same_norm_different_reasons|overlapping|complementary"}],
 "differences": [{"aspect": "norm|scope|population|strength|reasons|consequences|assumptions|exceptions|form",
                  "statement_zh": "...", "claims": ["..."]}],
 "conflicts": ["conf.…"], "cannot_claim": ["目前不能這樣說的話，例如「所有宗教都禁酒」"],
 "clusters": ["clu.…"], "by": "agent:<模型 id>", "status": "provisional|contested|settled"}
```

只列有主張的傳統。`positions[].claims` 至少一筆，挑最能代表的（最多約 12 筆）。`complementary` 必須有正面
證據：兩邊處理同一問題的不同面向，而且能指出各自說了對方沒說的什麼——「沒看到衝突」不算互補。

## D. 衝突（`conflicts`）

```json
{"id": "conf.consumption.alcohol.theravada-christianity", "type": "logical|contextual|resource|justification_only|interpretive|intra_tradition|translation_granularity|no_conflict",
 "alternative_types": [], "title_zh": "短標題", "question_zh": "這組衝突問的是什麼",
 "claims": ["clm.a", "clm.b"], "systems": ["...", "..."], "concepts": ["..."],
 "description_zh": "兩邊各要求什麼", "conditions_zh": "在什麼條件下真的衝突（對象、時間、情境）",
 "resolution_zh": "能否靠適用範圍、優先次序或讀法化解；各傳統自己有沒有處理",
 "for_person_zh": "對同時接受兩者的人意味著什麼（不替他做決定）",
 "resource": null,
 "evidence": [{"segment_id": "...", "role": "original", "quote": "逐字", "claim_id": "clm.a", "side": "a"}],
 "by": "agent:<模型 id>", "status": "provisional|contested|settled"}
```

- `logical`：相同條件下，一方要求的正是另一方禁止的。
- `contextual`：看似相反，實際適用不同對象、時間或前提（例如出家眾戒律 vs 在家倫理；齋戒 vs 病人豁免）。
- `resource`：邏輯上相容，但合計的時間、金錢、精力、睡眠超過一個人能負擔（填 `resource`：kind、estimate_zh、
  assumptions_zh，並寫明假設）。
- `justification_only`：要求相近、理由不同（這不是衝突，但要記錄）。
- `interpretive`：只有某些讀法下衝突。`intra_tradition`：同一傳統內不同文本或社群的分歧。
  `translation_granularity`：譯文或切分造成的假衝突。`no_conflict`：檢查過、看似衝突但不構成。
- 證據至少兩筆（雙方各一），`claim_id` 與 `side` 對應。
- 同一傳統內的衝突也要記（例如律典與經典的差異、不同注釋者）。
- 不要把「沒有談到」當成衝突。

## E. 資源負擔（`burden`）

為「一個人想同時遵行某組規範／建議，每週要多少時間」寫情境：

```json
{"id": "burden.who-adult-basics", "title_zh": "WHO 成人身體活動＋睡眠＋…", "person_zh": "一位 18–64 歲、全職工作的成人",
 "assumptions_zh": ["…每一條假設…"],
 "items": [{"label_zh": "中等強度有氧活動", "claims": ["clm..."], "minutes_per_week": [150, 300],
            "money_note_zh": null, "basis_zh": "依主張原文的數字", "fixed_time_zh": "是否綁定特定時段（如日出前、安息日）"}],
 "notes_zh": ["與其他情境疊加時的注意事項"], "by": "agent:<模型 id>"}
```

數字只能來自主張原文；原文沒給時間的項目，在 `basis_zh` 寫出你的估算假設，範圍要寬。

## F. 倫理問題（`topics3`）

讀者帶來的問題（「可以說謊嗎？」「該怎樣對待傷害你的人？」「財富該怎麼用？」），每題列出直接回答它的主張：

```json
{"id": "topic.lying", "title_zh": "說謊", "short_zh": "可以說謊嗎？", "question_zh": "可以說謊嗎？有沒有例外？",
 "description_zh": "這一題收了哪些傳統、主要的分歧在哪裡（兩三句）", "concept_category_zh": ["誠實與真實"],
 "concepts": ["speech.lying", "speech.truthfulness"],
 "members": [{"claim_id": "clm...", "reason_zh": "為什麼它回答這個問題", "quote": "該主張證據引文中的一段（逐字）"}],
 "notes_zh": ["閱讀提醒"]}
```

`quote` 必須是該主張某段證據引文的子字串（驗證器會檢查）。每題每個傳統挑 1–8 筆最直接的主張。

## G. 傳統總覽（`overviews`，每個傳統一份）

讓第一次接觸這個傳統的讀者，在幾分鐘內看懂它的生活準則大概是什麼樣子，並能點進主張查證：

```json
{"id": "ov.theravada", "system": "theravada",
 "summary_zh": "三到六句：這個傳統（依所收語料）最核心的生活準則、它們的根據、適用的人",
 "sections": [
   {"title_zh": "最常見的要求與禁止", "points": [{"text_zh": "一句話", "claims": ["clm...", "..."]}]},
   {"title_zh": "理由與根據", "points": [...]},
   {"title_zh": "宣稱的後果與世界觀", "points": [...]},
   {"title_zh": "對誰說：身分與層次", "points": [...]},
   {"title_zh": "內部的不同讀法與層次", "points": [...]},
   {"title_zh": "與其他傳統相比特別之處", "points": [...]}],
 "coverage_zh": "這份總覽依據哪些典籍；哪些重要文獻沒有收（直說）",
 "cannot_claim_zh": ["不能從這些語料推出的話"],
 "by": "agent:<模型 id>", "status": "provisional"}
```

每個 point 至少一筆主張 id（最多約 6 筆），文字只能概括那些主張；不要寫語料中沒有的教義。「與其他傳統相比」只能
依據比較紀錄（data/analysis/comparisons.json）或查詢工具查到的其他傳統主張。
