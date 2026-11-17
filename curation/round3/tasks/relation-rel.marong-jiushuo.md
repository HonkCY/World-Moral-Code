# Round-3 fix task: rel.marong-jiushuo

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.marong-jiushuo",
 "a": "clm.an0206.b",
 "b": "clm.an0206.c",
 "question_zh": "（傳統內部、跨詮釋社群）馬融說與朱熹所記「舊說」是同一個讀法嗎？",
 "assessment": {
  "type": "equivalent",
  "rationale_zh": "規範內容相同：子女不做不義之事，讓父母唯一的擔憂只剩疾病。措辭不同（「不妄為非」vs「不以其陷於不義為憂」），但對象、條件與規範方向一致。這是本 pilot 中唯一一組判為「真正等價」的配對，而且是同一傳統內的兩個社群；跨傳統的配對沒有任何一組達到等價的標準。兩筆紀錄仍各自保存，不合併——等價是兩筆紀錄之間的關係，不是把其中一筆刪掉的理由。",
  "evidence": [
   {
    "interpretation_id": "int.an0206.marong",
    "quote": "言孝子不妄爲非唯疾病然後使父母憂"
   },
   {
    "interpretation_id": "int.an0206.jiushuo",
    "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "規範內容",
    "verdict_zh": "相同"
   },
   {
    "dimension_zh": "措辭",
    "verdict_zh": "不同（「不妄為非」較廣，「陷於不義」較具體）"
   },
   {
    "dimension_zh": "類型標示",
    "verdict_zh": "不同（行為禁止 vs 德性判準）：反映措辭形式，不是內容差異；這是分類政策的待決問題"
   }
  ],
  "interpretation_dependent": false,
  "context_dependent": false,
  "confidence": "medium",
  "assessed_by": "agent:claude-opus-5-5",
  "date": "2026-11-17"
 },
 "independent_check": {
  "method_zh": "盲評：評估者只看到兩筆主張的內容（含引文），看不到整理者的判斷；Claude Sonnet 5.5 一位、Claude Opus 5.5 兩位。",
  "workflow_run_id": "wf_f8587833-143",
  "date": "2026-11-17",
  "assessments": [
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "equivalent",
    "confidence": "medium"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "equivalent",
    "confidence": "high"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "equivalent",
    "confidence": "medium"
   }
  ],
  "verdict_type": "equivalent",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：equivalent×3；與整理者判斷一致 3/3",
  "note_zh": null
 }
}
```

## Outstanding items (7) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "rationale_zh：「這是本 pilot 中唯一一組判為『真正等價』的配對……跨傳統的配對沒有任何一組達到等價的標準」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這句話談的是整個 pilot 其他配對的判定結果，不在這兩筆主張或來源文本裡，無法由這份材料核對。它也不是支持「這兩筆等價」的理由，反而像是在替結論背書。",
  "suggested_fix_zh": "從 rationale 刪去對 pilot 其他配對的統計式說明。若要保留，改放在 note 或方法說明裡，並標明是整理者的跨配對觀察。"
 },
 {
  "item": "R2",
  "element": "rationale_zh：「對象、條件與規範方向一致」",
  "problem_type": "wrong_scope",
  "explanation_zh": "A 的 scope 有明確對象（孟武伯，出自原文「孟武伯問孝」）。B 的 addressees_zh 是 null，scope 狀態為 undetermined。所以「對象一致」並不成立，只能說兩者的條件都未標明。同一個 dimension 清單裡也沒有對 scope 做比較。",
  "suggested_fix_zh": "改成「規範方向與條件（皆無）一致；A 載明問者為孟武伯，B 未標明對象，但兩者所注的是同一章」。若要列 scope 這個維度，註明 B 的對象為 undetermined。"
 },
 {
  "item": "R3",
  "element": "dimensions：「類型標示」與「措辭」兩項",
  "problem_type": "other",
  "explanation_zh": "這兩項承認 A 是 action_prohibition、B 是 virtue_or_character，也承認「不妄為非」比「陷於不義」寬，並且點明「分類政策待決」。這其實顯示兩者在形式與範圍上有差異，有人可能因此判成 partial_overlap。現有說明只用「反映措辭形式」帶過，說服力偏弱。B 另外有「乃可謂孝」的充分判準語氣，A 則是描述孝子，這一點也沒有被提到。",
  "suggested_fix_zh": "在 rationale 補一句，說明為何「不妄為非」與「不使父母憂於不義」在此處視為同一規範（兩者都把父母之憂縮到只剩疾病）。同時註明 B 多了「乃可謂孝」的判準語氣。保留 medium 信心，並註記這是最可能被改判為 partial_overlap 的地方。"
 },
 {
  "item": "R4",
  "element": "evidence（兩條 quote）",
  "problem_type": "other",
  "explanation_zh": "兩條引文都逐字出自 int.an0206.marong 與 int.an0206.jiushuo，也與各自主張的 evidence 一致，引用恰當。小問題是 B 的引文是注家說的「舊說」，不是朱熹自己的意見。A 的「不妄為非」前半句，與 B 的「不以其陷於不義為憂」是主詞不同的表述（子女行為 vs 父母之憂），引文本身沒有直接對照出這個差別。",
  "suggested_fix_zh": "證據可保留。建議在 rationale 裡明講兩邊的「只剩疾病」是對應的，即馬融「唯疾病然後使父母憂」與舊說「獨以其疾為憂」。"
 },
 {
  "item": "R5",
  "element": "assessment.rationale_zh（「這是本 pilot 中唯一一組判為『真正等價』的配對……跨傳統的配對沒有任何一組達到等價的標準」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這句是對整個 pilot 其他配對的總結，修訂後的兩筆主張和所附原始材料都無法查證。它也不是判斷這兩筆主張關係的依據，放在這組配對的理由裡會混入範圍外的說法。",
  "suggested_fix_zh": "從 rationale_zh 刪除這句，或移到 pilot 層級的報告／備註欄位。本筆理由只保留兩段注文本身的比較。"
 },
 {
  "item": "R6",
  "element": "assessment.rationale_zh（「對象、條件與規範方向一致」）",
  "problem_type": "other",
  "explanation_zh": "兩筆主張的 scope 欄位寫法不同：A 的 addressees_zh 是「孟武伯（問者）」，有原文「孟武伯問孝。」為據；B 的 addressees_zh 是 null，support 標為 undetermined。理由說「對象一致」，實際指的是規範主體（孝子／人子）。但讀者很容易以為這裡講的是 scope 欄位的適用對象，而兩筆紀錄在這一欄並不一致。",
  "suggested_fix_zh": "改成「規範主體（馬融的『孝子』、舊說的『人子』）與規範方向一致」，並註明兩筆的 scope.addressees 欄位記錄方式不同（A 依原文記問者，B 未定），這是紀錄層級的差異，不影響注文內容的比較。"
 },
 {
  "item": "R7",
  "element": "assessment.dimensions[措辭]（「不妄為非」較廣，「陷於不義」較具體）",
  "problem_type": "other",
  "explanation_zh": "如果「不妄為非」確實比「陷於不義」範圍更廣，依定義，這屬於範圍上的差異，應判 partial_overlap，而不是只算措辭不同。這和判為 equivalent 有內部矛盾。另外，馬融有「妄」字修飾，舊說用「陷於」（可能包括被動陷入），這兩處細微差別理由都沒有處理。不過從原文看，「為非」和「不義」的實質範圍沒有明顯差別，所以判 equivalent 仍然站得住。",
  "suggested_fix_zh": "把裁決改成類似「不同（『不妄為非』與『陷於不義』用語不同，規範範圍無實質差異）」。如果整理者真的認為兩者範圍有寬窄之別，就應說明為什麼這不構成 partial_overlap，或考慮改判。"
 }
]
```

## Claim A (current)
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

## Claim B (current)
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
