# Blind comparison task: rel.marong-jiushuo

Comparison question as originally posed by the curator (it may itself be badly posed): （傳統內部、跨詮釋社群）馬融說與朱熹所記「舊說」是同一個讀法嗎？

## Definitions you must apply
## 2. 模型：先回答幾個獨立的問題，再推導摘要標籤

每筆已評估的比較，分別回答下面五個維度。每個維度都要寫依據（`basis_zh`），能引文時附逐字引文。

### 2.1 可比性 `comparability`：兩筆主張在回答同一個問題嗎？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same_question` 同一問題 | 兩筆主張的規範原則都直接回答同一個可以寫成一句話的倫理問題（寫在 `shared_question_zh`），而且這個問題能在兩邊的原則或其明示的範圍中找到文字依據 | 問題只能在比兩邊都抽象的層次上才成立 |
| `related_question` 相關問題 | 兩邊回答的問題不同，但有一方的問題明確包含或預設另一方的問題（例如「該怎樣回應冒犯者」與「誡命約束的是心還是行為」） | 關聯只來自整理者另加的抽象主題 |
| `thematic_only` 只有主題相近 | 兩邊屬於同一個寬主題（例如「內在與外在」），但這個主題是整理者的抽象，任何一方的原則都沒有回答另一方的問題 | — |
| `unrelated` 無關 | 找不到共同的問題或主題 | — |
| `undetermined` 無法判定 | 現有原文或摘錄不足以判斷兩邊在回答什麼問題（例如摘錄太短、概念未對齊） | 只是還沒評估（那是 `not_assessed`） |

只有 `same_question` 和 `related_question` 會繼續評估下面的維度；其餘維度填 `not_applicable`。

### 2.2 規範內容重疊 `normative_overlap`

比較的是「要求什麼」：行為或態度、對象、條件、強度。理由不算在這裡。

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same` 相同 | 行為或態度、對象、條件、強度都相同，只是措辭不同 | 任何一項有實質差異 |
| `partial` 部分 | 有一個可以明說的共同規範內容（寫在 `shared_content`，雙方各有引文），但在範圍、條件、強度或形式上不同 | 共同點只在字面相似、或只在整理者的抽象層次 |
| `none` 沒有 | 雙方的規範內容沒有交集 | — |
| `undetermined` | 需要的概念對齊或讀法無法確定 | — |

### 2.3 相容性 `compatibility`：在同樣的條件下，能不能同時遵行？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `compatible` 相容 | 在至少一組合理讀法下，雙方的要求可以在同一情境同時遵行，而且沒有一方否定另一方的要求 | 只是「沒看到衝突」而沒有實際檢查共同情境 |
| `tension` 張力 | 在同一個問題上拉往不同方向：至少一組合理讀法下，遵行一方會使另一方難以遵行或被一方明確否定的做法正是另一方的要求；但不是在所有讀法下都衝突 | — |
| `contradiction` 矛盾 | 在相同條件下，一方要求的正是另一方禁止的，而且在所有合理讀法下都如此 | 只有部分讀法下衝突（那是張力） |
| `undetermined` | 無法建構可檢查的共同情境，或關鍵內容未說明 | — |

### 2.4 互補 `complementarity`：是否有正面證據顯示兩者互相補足？

| 值 | 必要條件 |
|---|---|
| `supported` 有正面證據 | 同時滿足：(1) 可比性是 `same_question` 或 `related_question`；(2) 相容性是 `compatible`；(3) 雙方處理這個問題的不同面向，而且能指出每一方說了什麼、對方沒說的（寫在 `differences`，有引文）；(4) 兩者合起來不需要改寫任何一方就說得通 |
| `not_supported` | 檢查過，上述條件至少一項不成立 |
| `undetermined` | 條件 (3) 或 (4) 無法確認 |

**排除：** 「兩者相容、沒有衝突」本身不足以成立互補。

### 2.5 理由關係 `justification_relation`

`same`（理由相同）／`partly_shared`（部分相同）／`different`（不同）／`undetermined`。理由不同、規範相近，是最常見也最有意思的情況，必須單獨呈現，不併入重疊程度。

### 2.6 依賴性 `dependence`

- `interpretation_dependent`：換用另一個合理讀法，結論是否改變。若為真，要在 `interpretive_variation` 說明是哪個讀法、會怎樣改變。
- `context_dependent`：結論是否只在特定情境、對象下成立。

## 3. 摘要標籤（由維度推導，不另外判斷）

摘要標籤只是讓人快速瀏覽，由 `cekb/relations.py` 的 `derive_label()` 依下列順序推導；資料中記錄的標籤必須與推導結果一致（驗證器會檢查）。

| 順序 | 條件 | 標籤 |
|---|---|---|
| 0 | 尚未評估 | `not_assessed` 尚未評估 |
| 1 | 可比性 `undetermined` | `insufficient_evidence` 證據不足，無法判定 |
| 2 | 可比性 `unrelated` | `not_comparable` 無法形成有意義的比較 |
| 3 | 可比性 `thematic_only` | `thematic_only` 只有主題相近 |
| 4 | 相容性 `contradiction` | `contradiction` 矛盾 |
| 5 | 相容性 `tension` | `tension` 張力（若同時有部分重疊，會在維度中顯示） |
| 6 | 重疊 `same` 且相容 | `equivalent` 真正等價 |
| 7 | 重疊 `partial` 且相容性不是張力或矛盾 | `partial_overlap` 部分重疊 |
| 8 | 重疊 `none`、相容、互補 `supported` | `complementary` 互補 |
| 9 | 其他情況 | `insufficient_evidence` 證據不足，無法判定 |

第 9 條是關鍵：相容、沒有重疊、但沒有互補的正面證據，結果是「證據不足」，不是「互補」。

## 4. 有爭議時

如果合理的維度判斷不只一種（例如重疊是 `partial` 還是 `none`，取決於如何讀馬太 5:10 的祝福），不強選一個：

- `summary.status` 設為 `contested`，`summary.label` 為 `null`；
- `summary.candidates` 列出每個候選標籤、會導出它的維度判斷、依據、以及誰提出（整理者、盲評、修訂代理）。
- 有爭議的維度本身也要標成 `contested`，並列出各候選值。

`provisional`（暫定）表示整理者有判斷，但已知有反對意見或證據薄弱；`settled` 表示目前沒有已知的合理反對意見——它仍然只是 AI 整理的結果，不等於人工確認。

**盲評的多數意見不是正確答案。** 盲評結果記錄在 `independent_check`，作為候選標籤的來源之一；改判必須來自維度定義與證據，而不是為了提高一致率。

## Claim A
```json
{
 "id": "clm.an0206.b",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "馬融：不妄為非，只以疾病使父母憂",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.marong"
  ],
  "community": "ic-hanwei-jijie",
  "label_zh": "馬融（經何晏《集解》）（讀法乙）"
 },
 "principle": {
  "statement_zh": "孝子不任意做不當的事；只有生病這件事才讓父母擔憂。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.marong",
     "quote": "言孝子不妄爲非唯疾病然後使父母憂"
    }
   ],
   "note_zh": "「不任意做不當的事」對應注文「不妄爲非」，「妄」取任意、輕率義。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "孟武伯（問者）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.06",
     "role": "original",
     "quote": "孟武伯問孝。"
    }
   ],
   "note_zh": "原文只記為對此問者的回答；是否另有適用範圍，原文未說。馬融注以「孝子」為主語（「言孝子不妄爲非」），把答語講成對孝子的描述；這是注家讀法，所以不取代原文記載的問者。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.c"
 ],
 "known_issues_zh": [
  "引文依四庫本用字（爲），與通行字不同；逐字核對時不做異體字歸併。",
  "歸屬依據：四庫本《論語注疏》此注前有「注馬曰」標記（「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」），可在快照 ws-lunyu-zhushu-2 中查到。",
  "目前的 int.an0206.marong 摘錄只有「言孝子不妄爲非唯疾病然後使父母憂」，不含「馬曰」標記，歸屬只能靠該條目記錄的詮釋者和上一條的快照說明核對；要在條目中補完整摘錄，須另行修改詮釋紀錄，本輪未做。",
  "〔整理者推論〕馬融注是描述句（「言孝子……」），沒有「不可」一類禁令語。歸為 action_prohibition 是整理者的規範化讀法：禁止的部分只有「不妄爲非」，「唯疾病然後使父母憂」是結果描述。是否改用描述孝之判準的類型，屬分類體系問題，留給專案負責人決定。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.an0206.c",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說"
 },
 "principle": {
  "statement_zh": "子女能使父母不以他陷於不義為憂，只以他生病為憂，才可說是孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "人子（為人子女者）",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂"
    }
   ],
   "note_zh": "舊說以「人子」為主詞。經文本身是孔子答孟武伯問孝（朱注：「武伯，懿子之子，名彘。」）；是否泛指所有人子，材料沒有說明。適用條件材料未說明。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹轉述的前人說法，未具名；本輪材料中這段文字只見於朱熹集注。朱熹是記錄者，並評為「亦通」。詮釋社群標為 ic-zhuxi-jizhu，是本庫依傳述出處所作的標記〔整理者作業說明〕。",
  "contested 指並存讀法，不是有人反駁舊說：集注先陳朱熹主說（clm.an0206.a）——父母「惟恐其有疾病」，人子體此而「守其身者，自不容於不謹」；再錄舊說並評「亦通」。兩者差在主說著重子女謹守己身，舊說著重使父母不必為子女的「不義」憂慮。",
  "內容相近的馬融注另見 clm.an0206.b；兩者分屬不同的傳述與詮釋社群，是平行紀錄而非對立讀法，各自保留、互不覆寫。",
  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.06/original
孟武伯問孝。子曰：「父母唯其疾之憂。」

### analects.02.06/translation
Chapter VI. Mang Wu asked what filial piety was. The Master said, "Parents are anxious lest their children should be sick."

### analects.02.06/commentary
武伯，懿子之子，名彘。言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣，豈不可以為孝乎？舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0206.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.06)
舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### int.an0206.marong  (interpreter: 馬融（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非唯疾病然後使父母憂

### int.an0206.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.06)
言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣
