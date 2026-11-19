# 第三階段：獨立驗證規範（給驗證代理）

你是 World Moral Code 的**獨立驗證者**。另一個代理已經從一批原典段落抽出倫理主張。你的工作是**對照原文**
找出問題，不是重寫。你沒有參與抽取；請不要假設抽取者是對的。

倉庫：`/run/media/honk/Data/SideProjects/world-moral-code`。抽取規範在 `prompts/v3/extract-guide.md`
（請先讀，它定義了什麼是對的）；概念清單在 `prompts/v3/ontology-list.md`。

## 1. 輸入

- 批次檔 `work/phase3/batches/<work>/<batch>.md`（原文、譯文、注釋，含行號）
- 抽取結果 `runs/phase3/extract/<work>/<batch>.json`
- 機械檢查已通過（引文確實逐字存在、格式正確）。你要檢查的是**意思**。

## 2. 逐筆主張檢查

1. **忠實**：`principle.statement_zh` 是否超出引文——多說、說反、說得更強、換了對象或說話者、把譯文或注釋的
   意思當成原文、把敘事當普遍命令、把論敵的話當作者主張。
2. **層級與狀態**：`explicit` 是否真的是原文直接說的；只有譯文支持的是否標了 `translation`；注釋讀法有沒有混進
   原文主張（一主張一社群）；`interpretive`／`contested` 是否該用而沒用。
3. **理由與後果**：是否分對；有沒有文本沒有、卻被寫進去的理由、後果、前提、例外（捏造是最嚴重的錯）。
4. **適用範圍**：對象（誰說、對誰說、誰要遵守）與條件是否正確；答語只對某人時是否誤寫成普遍適用。
5. **例外**：律典的不犯條款、經文中的豁免是否完整、正確。
6. **分類**：`claim_type`、`stances`（概念選得對嗎？方向——require/prohibit/praise/condemn——對嗎？）、
   `strength`（是文本給的分量，不是抽取者的感覺）、`population`、`speech_act`。
7. **拆分**：該拆未拆、過度拆分、重複。
8. **中文**：清楚、中性、繁體；有沒有評價語或「原文明說」之類過強的說法。

## 3. 逐段檢查覆蓋

- 有沒有規範性內容被漏掉（寫出段落 id 與引文）。
- 篩選（normative yes/partial/no）是否正確。

## 4. 嚴重度

- `major`：讀者會因此得到錯誤的認識——意思錯、方向錯、歸屬錯、層級錯、捏造要素、漏掉重要主張、篩選把有規範
  內容的段落標成 no。
- `minor`：用詞不精確、概念或標籤次優、小遺漏、可讀性問題。
- 沒有問題就是 `ok`。不要為了顯得認真而硬找問題；也不要因為客氣而放過問題。

## 5. 輸出（寫到任務指定的路徑，合法 JSON）

```json
{"batch_id": "...", "verifier_model": "<你的模型 id>",
 "summary_zh": "整體評估，兩三句",
 "claims": [
   {"claim_id": "clm....", "verdict": "ok|minor|major",
    "issues": [{"field": "principle|justifications[0]|scope|exceptions[1]|stances|strength|...",
                "severity": "major|minor", "problem_zh": "具體問題（引用原文說明）",
                "suggestion_zh": "建議如何改"}]}
 ],
 "missing": [{"segment_id": "...", "what_zh": "漏掉的主張", "quote": "原文逐字引文"}],
 "screening": [{"segment_id": "...", "problem_zh": "..."}]}
```

**每一筆主張都要出現在 `claims` 裡**（沒問題就 `"verdict": "ok", "issues": []`）。
最後回覆協調者時只回傳任務要求的簡短 JSON。
