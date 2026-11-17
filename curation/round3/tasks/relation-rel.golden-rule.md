# Round-3 fix task: rel.golden-rule

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.golden-rule",
 "a": "clm.an1523.a",
 "b": "clm.mt0712.a",
 "question_zh": "「己所不欲，勿施於人」與「你們願意人怎樣待你們，也要怎樣待人」是同一條規範嗎？",
 "assessment": {
  "type": "partial_overlap",
  "rationale_zh": "兩者共享同一個核心結構：以「自己希望／不希望被怎樣對待」作為對待他人的標準。但方向不同：論語是消極的禁止（不要做自己不願受的事），馬太是積極的要求（要做自己希望別人做的事）。積極版要求的行為範圍比消極版大，所以不算真正等價。理由的層次也不同：論語原文只說它可「終身行之」，「推己及物」是朱熹的詮釋；馬太原文說「這就是律法和先知」——是總綱、等同還是訴諸權威，屬詮釋。",
  "evidence": [
   {
    "segment_id": "analects.15.23",
    "role": "original",
    "quote": "己所不欲，勿施於人。"
   },
   {
    "segment_id": "matthew.07.12",
    "role": "original",
    "quote": "οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
   },
   {
    "segment_id": "matthew.07.12",
    "role": "original",
    "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "核心結構",
    "verdict_zh": "相同：以自我期望為對待他人的標準"
   },
   {
    "dimension_zh": "規範方向",
    "verdict_zh": "不同：禁止（消極）vs 要求（積極）"
   },
   {
    "dimension_zh": "適用對象",
    "verdict_zh": "相近：兩者都以「人」泛稱"
   },
   {
    "dimension_zh": "原文給的地位",
    "verdict_zh": "不同：可終身行之的「一言」vs「這就是律法和先知」"
   }
  ],
  "interpretation_dependent": true,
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
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "partial_overlap",
    "confidence": "high"
   }
  ],
  "verdict_type": "partial_overlap",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：partial_overlap×3；與整理者判斷一致 3/3",
  "note_zh": null
 }
}
```

## Outstanding items (8) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "rationale 與維度「原文給的地位」：論語「可終身行之的一言」",
  "problem_type": "status_overclaim",
  "explanation_zh": "「有一言而可以終身行之者乎」是子貢的提問，孔子的回答是帶推度語氣的「其恕乎」（claim A 的 note 也點出這點）。把「可終身行之的一言」說成論語原文賦予該句的地位，略微把提問框架與推度回答當成確定的斷言。「推己及物」歸朱熹，這點處理正確。",
  "suggested_fix_zh": "改寫成「在子貢『有一言可終身行之』的提問下，孔子以推度語氣答『其恕乎』，並接上此句」，並註明這是問答框架，不是孔子直接宣稱它是終身之一言。"
 },
 {
  "item": "R2",
  "element": "evidence：matthew.07.12 引文「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」",
  "problem_type": "other",
  "explanation_zh": "此片段只涵蓋「你們也要照樣對待他們」，沒有包含支撐「以自我期望為標準」這個核心結構的「ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν」。引文能用，但不是最貼切的證據。另外，維度「原文給的地位」中論語那一側（「終身行之」「一言」）沒有被引為證據。",
  "suggested_fix_zh": "補入 matthew.07.12 的「ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι」，並補一筆 analects.15.23 的「有一言而可以終身行之者乎」或「可以終身行之」，對應各維度。"
 },
 {
  "item": "R3",
  "element": "rationale：「積極版要求的行為範圍比消極版大」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這是由「禁止／要求」的邏輯結構推出的判斷，不是任何一段原文直接說的。推論合理，但屬整理者的分析，並已由 interpretation_dependent=true 涵蓋。嚴格說應標明是推論。",
  "suggested_fix_zh": "加註「此為依規範形式所做的推論」，或把措辭改成較保守的「通常要求的行為範圍較大」。"
 },
 {
  "item": "R4",
  "element": "rationale_zh：「積極版要求的行為範圍比消極版大，所以不算真正等價」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這是整理者的邏輯推論，兩段原文都沒有這個說法。而且推論本身也站不穩：「做自己希望別人做的事」並不在邏輯上蘊含「不做自己不希望別人做的事」，兩者是不同的命題，不是大範圍包含小範圍。把差異說成「範圍大小」，等於預設了積極版涵蓋消極版。",
  "suggested_fix_zh": "改成「一是禁止、一是要求，兩者的義務內容與滿足條件不同（遵守禁止不一定滿足要求，反之亦然），所以不算等價」，並註明這是整理者的分析，不是原文說的。"
 },
 {
  "item": "R5",
  "element": "rationale_zh／dimensions「核心結構」：「以自己希望／不希望被怎樣對待作為標準」、「以自我期望為對待他人的標準」",
  "problem_type": "other",
  "explanation_zh": "論語原文只有「己所不欲」，沒有明說「被（別人）怎樣對待」；「done to yourself」是 Legge 譯文的補足。把它說成「被怎樣對待」接近譯文的讀法，原文也可以讀成更寬的「自己所厭惡的事」。另外，「自我期望」比較貼近馬太的 θέλητε（願意、希望），套在論語的「不欲」上，措辭偏向馬太一方。",
  "suggested_fix_zh": "核心結構改寫為「以自己的意欲／不欲為衡量如何對待他人的標準」，並在理由中註明「被施加於己」是對「己所不欲」的通行理解（Legge 譯文亦如此補出），原文沒有明說。"
 },
 {
  "item": "R6",
  "element": "dimensions「原文給的地位」：「可終身行之的『一言』」",
  "problem_type": "status_overclaim",
  "explanation_zh": "「可以終身行之」是子貢問句裡的措辭，孔子用帶推度語氣的「其恕乎」回答（Claim A 的 note 已記錄這一點）。這個維度把它寫成原文明確賦予的地位，沒有反映推度語氣，也沒有說明這句話來自問者的框架。",
  "suggested_fix_zh": "改為「孔子以推度語氣（其恕乎）回應子貢『可以終身行之的一言』之問」vs「γάρ 引出『這就是律法和先知』」。"
 },
 {
  "item": "R7",
  "element": "dimensions「適用對象」：「相近：兩者都以『人』泛稱」",
  "problem_type": "other",
  "explanation_zh": "兩邊的「人」在句法上的角色不同：論語的「人」是施加的對象（他人）；馬太的 οἱ ἄνθρωποι 是「對你們做事的人」（施事者），對待的對象是 αὐτοῖς。受話者也不同：論語是子貢（措辭未限定身分），馬太是第二人稱「你們」（本段沒有界定身分）。說「都以『人』泛稱」，掩蓋了這些差異。",
  "suggested_fix_zh": "分成兩點：受話者（子貢／泛指行為者 vs 第二人稱「你們」）；行為對象（「人」vs「他們」＝ οἱ ἄνθρωποι）。結論可以維持「相近」，但要寫出依據。"
 },
 {
  "item": "R8",
  "element": "evidence：analects.15.23 只引「己所不欲，勿施於人。」；matthew.07.12 只引「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」",
  "problem_type": "other",
  "explanation_zh": "證據不完整。「核心結構」維度依靠馬太的條件子句 ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι，「原文給的地位」維度依靠論語的「有一言而可以終身行之者乎」「其恕乎」，但這兩段都沒有列入比較紀錄的 evidence。",
  "suggested_fix_zh": "補引馬太的完整前半句（Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι），以及論語的「有一言而可以終身行之者乎？」「其恕乎！」。"
 }
]
```

## Claim A (current)
```json
{
 "id": "clm.an1523.a",
 "segment_ids": [
  "analects.15.23"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "己所不欲，勿施於人（恕）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "子貢問有沒有一句話可以終身奉行；孔子以「其恕乎」作答（不是直接斷言的語氣），並說：自己不想要的，不要加在別人身上。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "有一言而可以終身行之者乎？"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "其恕乎！己所不欲，勿施於人。"
    },
    {
     "segment_id": "analects.15.23",
     "role": "translation",
     "quote": "Is not reciprocity such a word?"
    }
   ],
   "note_zh": "「其……乎」語氣委婉，可讀為推度（大概是恕吧）；Legge 作反問「Is not reciprocity such a word?」（translation 層）。兩種讀法都不是直接斷言，本條不在兩者間取捨。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子貢（問者）；行為的對象是「人」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "子貢問曰"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "勿施於人"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "可以終身行之"
    }
   ],
   "note_zh": "原文沒有寫明適用條件，故 conditions_zh 留空。「可以終身行之」出自子貢的問句，孔子以「其恕乎」作答，等於隱含認可；這是奉行的時間長度，不是適用條件。規範措辭是否泛指任何行為者，屬整理者推論，見 known_issues_zh。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1523.b"
 ],
 "known_issues_zh": [
  "〔整理者推論〕「己所不欲，勿施於人」沒有點名行為者，可讀為泛指任何行為者、不限身分；這是從原文沒有限定推出的，原文沒有明說。",
  "原文的施行對象是「人」；集注作「推己及物」，用字為「物」。這是注疏層的讀法，本條（原文層）不收；集注讀法屬 clm.an1523.b 的範圍。",
  "分類：本條歸為 action_prohibition。但孔子的回答以「恕」為主，「己所不欲，勿施於人」是對恕的說明，本章也把恕當作可終身奉行的一言；集注所引尹氏稱之為「求仁之方」（注疏層）。是否另立德目或總綱原則類型，屬專案分類政策，留待專案負責人決定。"
 ]
}
```

## Claim B (current)
```json
{
 "id": "clm.mt0712.a",
 "segment_ids": [
  "matthew.07.12"
 ],
 "tradition": "christianity",
 "claim_type": "action_obligation",
 "title_zh": "金律：你們願意人怎樣待你們，也要怎樣待人",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "凡你們希望別人怎樣對待你們，你們也要照樣對待他們。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "translation",
     "quote": "whatever you desire for men to do to you, you shall also do to them"
    }
   ],
   "note_zh": "（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "因為這就是律法和先知。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
     }
    ],
    "note_zh": "γάρ 讓這句成為理由。它可以讀成訴諸經典權威，也可以讀成「這條原則等同或總結律法與先知」；分類由整理者保留未定。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）；對待的對象是「人」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "ὅσα ἐὰν θέλητε"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "οἱ ἄνθρωποι"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "句首 οὖν（所以）表示承接前文；本段只收 7:12，承接的內容沒有收錄。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### matthew.07.12/original
[12] Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς· οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται.

### matthew.07.12/translation
[12] Therefore whatever you desire for men to do to you, you shall also do to them; for this is the law and the prophets.

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。
