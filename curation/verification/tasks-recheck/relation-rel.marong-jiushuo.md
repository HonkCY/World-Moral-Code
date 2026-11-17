# Re-check of comparison: rel.marong-jiushuo

## The comparison record (curator's assessment + blind-check summary)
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
  "statement_zh": "孝子不胡作非為；只有生病這件事才讓父母擔憂。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.marong",
     "quote": "言孝子不妄爲非唯疾病然後使父母憂"
    }
   ]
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
   "note_zh": "原文只記為對此問者的回答；是否另有適用範圍，原文未說。"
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
  "歸屬依據：四庫本《論語注疏》此注前有「注馬曰」標記（「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」），可在快照 ws-lunyu-zhushu-2 中查到。"
 ],
 "_file": "data/claims/analects.json"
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
  "label_zh": "朱熹所記舊說（讀法乙）"
 },
 "principle": {
  "statement_zh": "子女能使父母不必擔心他陷於不義，只擔心他生病，才可說是孝。",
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
  "addressees_zh": null,
  "conditions_zh": null,
  "support": {
   "status": "undetermined",
   "layer": "curator",
   "evidence": [],
   "note_zh": "原文未說明"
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
  "「舊說」是朱熹以前的未具名讀法，朱熹只是記錄者，並評為「亦通」。詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。",
  "內容與馬融注（clm.an0206.b）幾乎相同；兩者分屬不同的傳述，保留為各自獨立的紀錄、互不覆寫。",
  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"
 ],
 "_file": "data/claims/analects.json"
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
言孝子不妄爲非唯疾病然後使父母憂

### int.an0206.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.06)
言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣
