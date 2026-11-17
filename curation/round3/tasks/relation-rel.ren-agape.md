# Round-3 fix task: rel.ren-agape

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.ren-agape",
 "a": "clm.m2a6.a",
 "b": "clm.mt0543.a",
 "question_zh": "孟子的「擴充惻隱之心（仁之端）」與耶穌的「要愛仇敵」可以對齊嗎？",
 "assessment": {
  "type": "undetermined",
  "rationale_zh": "無法可靠判定。兩者表面上都屬於「對他人的仁愛」，但對齊所需的條件都不成立：（1）範圍：孟子 2A6 談的是對受苦者（孺子將入於井）的不忍之心，沒有談到仇敵；耶穌的重點正是仇敵。（2）根據：孟子訴諸人人本有的四端；馬太訴諸效法天父。（3）概念：「仁」與「愛」（ἀγαπᾶτε）的概念邊界，需要比本 pilot 更大的語料（例如孟子對愛有差等的討論）才能判斷，而那些段落不在本輪語料中。原始構想文件本身也提醒「仁」與「愛」不能未經分析就視為同一概念。所以這裡不給重疊、互補或張力的判斷。",
  "evidence": [
   {
    "segment_id": "mencius.2A.06",
    "role": "original",
    "quote": "今人乍見孺子將入於井，皆有怵惕惻隱之心。"
   },
   {
    "segment_id": "matthew.05.43-48",
    "role": "translation",
    "quote": "love your enemies"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "對象範圍",
    "verdict_zh": "無法比較：2A6 未談仇敵"
   },
   {
    "dimension_zh": "根據",
    "verdict_zh": "不同：人性本有 vs 效法天父"
   },
   {
    "dimension_zh": "概念對齊",
    "verdict_zh": "語料不足，無法判定"
   }
  ],
  "interpretation_dependent": true,
  "context_dependent": true,
  "confidence": "high",
  "assessed_by": "agent:claude-opus-5-5",
  "date": "2026-11-17"
 },
 "independent_check": {
  "method_zh": "盲評：評估者只看到兩筆主張的內容（含引文），看不到整理者的判斷；Claude Sonnet 5.5 一位、Claude Opus 5.5 兩位。",
  "workflow_run_id": "wf_f8587833-143",
  "date": "2026-11-17",
  "assessments": [
   {
    "assessor": "claude-sonnet-5-5",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   }
  ],
  "verdict_type": "complementary",
  "agreement_with_assessment": "0/3",
  "summary_zh": "盲評 3 位：complementary×3；與整理者判斷一致 0/3",
  "note_zh": "分歧：盲評一致判互補，整理者判無法判定（認為「仁」與「愛」的概念對齊需要本輪語料之外的段落）。何時應該說「無法判定」而不是給出關係，是待使用者決定的比較標準。"
 }
}
```

## Outstanding items (15) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "rationale_zh 第（3）點與結尾「原始構想文件本身也提醒…」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "理由引用了兩項不在修訂後主張與來源文本內的內容：一是「原始構想文件」的提醒，二是「孟子對愛有差等的討論」。後者可以當作「語料缺口」來承認，但前者是外部文件，讀者無法在這份紀錄裡核對。把「仁」與「愛」的概念邊界當成判定依據，等於用語料外的背景知識支撐「無法判定」。",
  "suggested_fix_zh": "刪除對「原始構想文件」的訴求，只用本輪主張與來源文本能核對的內容立論。「仁／愛概念邊界需要更大語料」可以留作一句明確標示為限制的說明，不要當成判斷的實質理由。"
 },
 {
  "item": "R2",
  "element": "evidence[1]（matthew.05.43-48，role: translation，quote: \"love your enemies\"）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "主張 B 自己的 note_zh 寫明，原文層證據以 SBLGNT 希臘文為準，WEB 英譯只作輔助。rationale 的概念對齊論點卻以 ἀγαπᾶτε 為核心。證據卻引用英譯 \"love your enemies\"，沒引希臘原文 ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν。證據層級和論點不對應。",
  "suggested_fix_zh": "改引原文層：「ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς」，英譯只當輔助。"
 },
 {
  "item": "R3",
  "element": "evidence 整體（缺少對「根據」維度的證據）",
  "problem_type": "missing_reading",
  "explanation_zh": "「根據」維度的判斷是「人性本有 vs 效法天父」，但 evidence 只列了孟子的孺子入井句和 \"love your enemies\"。支撐這個維度的句子都沒列：孟子的「人皆有不忍人之心」「惻隱之心，仁之端也」，以及馬太第 45 節的「ὅπως γένησθε υἱοὶ…」與天父使日照雨的句子。另外，孺子入井句支撐的是「範圍」維度，與「概念對齊」關係較遠。",
  "suggested_fix_zh": "為每個維度配上對應證據。「根據」維度補孟子「惻隱之心，仁之端也」和馬太第 45 節的希臘原文。"
 },
 {
  "item": "R4",
  "element": "dimensions[2]「根據：不同：人性本有 vs 效法天父」",
  "problem_type": "status_overclaim",
  "explanation_zh": "主張 B 把 imitation_of_god 標成 interpretive，並註明 ὅτι 句直接說明的是「成為天父的兒子」，要連到第 48 節才明確是效法神。第 48 節另立為 clm.mt0548.a，不在 B 內。dimension 卻把「效法天父」寫成確定的「根據」差異，沒保留這個不確定性。",
  "suggested_fix_zh": "改成「根據：孟子明言人性本有四端；馬太的根據在於天父不分善惡施恩（效法神的讀法為詮釋性，需連到第 48 節）」。"
 },
 {
  "item": "R5",
  "element": "dimensions[0]「對象範圍：無法比較」與 dimensions[2]「概念對齊：語料不足」",
  "problem_type": "other",
  "explanation_zh": "這兩個維度沒有給出可比較的判斷，只是在說「不能比」。但依 complementary 的定義，「側重面不同、沒有共同核心」正好就是不可比的情形，也就是盲評三位給 complementary 的理由。紀錄沒有說明為什麼「範圍不重疊、無共同核心」不足以導出 complementary，反而導出「不給互補」。結論裡「不給重疊、互補或張力」的排除是斷言，沒有論證。",
  "suggested_fix_zh": "明說 undetermined 與 complementary 的分界：complementary 要求「相容」，而相容與否取決於孟子的愛有差等是否與愛仇敵衝突，這在本輪語料外，所以無法確認相容。若不能這樣論證，建議改判 complementary 並附上相容性未確認的限定。"
 },
 {
  "item": "R6",
  "element": "assessment.confidence: high",
  "problem_type": "status_overclaim",
  "explanation_zh": "類型是 undetermined，而且盲評三位一致判 complementary（0/3 同意）。整理者在這種分歧下標 high，與自己「語料不足、無法可靠判定」的說法不相稱，也看不出把握在何處。比較合理的說法是：高度確信的是「兩者範圍與根據不同」，不是「應歸為 undetermined」。",
  "suggested_fix_zh": "信心降為 medium 或 low，並說明信心是針對「無法對齊」還是針對「類型選擇」。"
 },
 {
  "item": "R7",
  "element": "assessment.type: undetermined",
  "problem_type": "classification",
  "explanation_zh": "兩筆主張的內容在修訂後的文本內可以對照：A 是擴充惻隱之心等四端，B 是愛仇敵並為逼迫者禱告。兩者都關乎對他人的善意，且沒有文本層面的矛盾。所以 complementary 很有力。不過「相容」要看孟子愛有差等是否與愛仇敵衝突，這超出本輪語料，undetermined 也有合理辯護空間。講理的人看法可能不同。",
  "suggested_fix_zh": "類型可以維持 undetermined，但要把理由改寫成可核對的形式（見上各項）。也可以改判 complementary，並註記「相容性在語料外尚未確認」。這屬於整理者與使用者的標準問題，不是明顯錯誤。"
 },
 {
  "item": "R8",
  "element": "rationale_zh 第（3）點",
  "problem_type": "unsupported_statement",
  "explanation_zh": "判為「無法判定」的關鍵理由，用到的是兩筆主張和本輪來源都沒有的材料：一是「孟子對愛有差等的討論」，這些段落本輪語料裡沒有；二是「原始構想文件本身也提醒」，這份文件不在修訂後主張或來源之內。只看本輪語料，第（1）（2）點指出的是範圍和根據不同。這類差異本身屬於能比較的差異，套用定義應導向 complementary 或 partial_overlap，推不出「無法對齊」。",
  "suggested_fix_zh": "把判斷建立在現有語料上。如果仍要判 undetermined，就明說是基於方法上的保留：只靠 2A6 與太 5:43-48 這兩段，界定不了「仁」與 ἀγάπη 的概念對應。外部文件和本輪語料外的段落不要當成證據，可以移到 note 或 known_issues。"
 },
 {
  "item": "R9",
  "element": "question_zh／對齊對象（Claim A 的範圍）",
  "problem_type": "wrong_scope",
  "explanation_zh": "Claim A 的原則是「凡有四端於我者，知皆擴而充之」，講的是四端全部擴充；問題卻把它縮成「擴充惻隱之心（仁之端）」。只拿惻隱／仁這一端出來比較，是整理者做的選取，主張本身並沒有這樣限定。",
  "suggested_fix_zh": "在問題或 rationale 裡註明：比較只取四端中的惻隱（仁之端）一端，這是整理者的選取；或者把問題改成以「擴充四端」整體為比較對象。"
 },
 {
  "item": "R10",
  "element": "dimensions「根據」：效法天父",
  "problem_type": "status_overclaim",
  "explanation_zh": "Claim B 把天父普降日雨這條理由歸為 imitation_of_god，狀態標的是 interpretive。附註也說明：ὅτι 子句直接解釋的是「成為天父的兒子」，要讀成「效法」，得連到第 48 節，而第 48 節另立為 clm.mt0548.a。rationale 和維度直接寫成「效法天父」，把詮釋性的判斷當成了明文。此外，Claim B 還有兩條修辭問句（稅吏、外邦人），訴諸的是「超越互惠」，這個維度沒有反映出來。",
  "suggested_fix_zh": "改成「人性本有（2A6 明文）vs 成為天父的兒子／天父不分善惡普施（第 45 節；讀成效法要連到第 48 節，屬詮釋）」，並補上「只愛愛你的人有何賞賜」這種超越互惠的論證。"
 },
 {
  "item": "R11",
  "element": "dimensions「對象範圍」",
  "problem_type": "other",
  "explanation_zh": "「無法比較：2A6 未談仇敵」說得太絕對。2A6 確實沒有談到仇敵，但原文的「苟能充之，足以保四海」明白指出，擴充的方向是推到普遍範圍。這一點可以拿來和馬太「不只愛愛你們的人」比較：兩者都從近處推向更廣，差在馬太明確把仇敵、逼迫者納進來。注意不要用 Legge 譯文的「love and protect」，「love」只出現在譯文裡。",
  "suggested_fix_zh": "改成「不同：2A6 以孺子入井為例，擴充至『保四海』，未明言仇敵；馬太明確要求及於仇敵與逼迫者」。"
 },
 {
  "item": "R12",
  "element": "缺漏維度：語氣／規範強度",
  "problem_type": "missing_reading",
  "explanation_zh": "Claim A 的原則狀態是 interpretive。附註說「矣」是陳述語氣，也可以讀成條件句，勸勉語氣其實來自 Legge 的祈使譯法和朱注。Claim B 的 ἀγαπᾶτε 則是明文命令（action_obligation）。兩者在規範強度上的差異是比較的重要維度，rationale 沒有提到。問題把 A 寫成「擴充惻隱之心」，看起來像祈使，其實隱含了譯文和注文的讀法。",
  "suggested_fix_zh": "新增維度「規範語氣」：A 是陳述／條件句，勸勉的讀法屬詮釋（來自 Legge 譯法和朱注）；B 是明文命令。"
 },
 {
  "item": "R13",
  "element": "evidence",
  "problem_type": "other",
  "explanation_zh": "兩條證據都不夠切題。A 只引了孺子入井句，那是主張的理由；被比較的原則句「凡有四端於我者，知皆擴而充之矣」和「惻隱之心，仁之端也」都沒有引。B 引的是 WEB 譯文「love your enemies」，沒有引 SBLGNT 原文，但 rationale 本身又引了 ἀγαπᾶτε。",
  "suggested_fix_zh": "A 補引原則句和「惻隱之心，仁之端也」。B 改引原文「ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς」；如果要支撐「根據」維度，再加第 45 節。"
 },
 {
  "item": "R14",
  "element": "confidence: high",
  "problem_type": "status_overclaim",
  "explanation_zh": "評估自己標了 interpretation_dependent 和 context_dependent 都是 true，盲評 3 位也一致判 complementary（與整理者一致 0/3），主要理由又依賴本輪語料以外的材料。在這種情況下標 high 信心偏高。",
  "suggested_fix_zh": "信心降為 low 或 medium，並在 rationale 裡說明這次判斷取決於「何時應判無法判定」這條比較標準，而這條標準還待使用者決定。"
 },
 {
  "item": "R15",
  "element": "question_zh「耶穌的」",
  "problem_type": "other",
  "explanation_zh": "馬太 5:43-48 這一段只寫「ἐγὼ δὲ λέγω ὑμῖν」，段內沒有點名說話者；Claim B 的標題也沒有歸屬給耶穌。這個歸屬來自福音書上下文，屬輕微問題。",
  "suggested_fix_zh": "改成「馬太 5:44 的『要愛仇敵』」，或註明說話者的歸屬來自段外上下文。"
 }
]
```

## Claim A (current)
```json
{
 "id": "clm.m2a6.a",
 "segment_ids": [
  "mencius.2A.06"
 ],
 "tradition": "confucianism",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "擴充四端",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "凡是自身有四端的人，知道把它們全都擴而充之，就會像火剛燃起、泉剛湧出。",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。"
    }
   ],
   "note_zh": "原句句末「矣」是陳述語氣，也可讀成條件句（知擴充，則若火始然）。「應當擴充」的勸勉語氣來自 Legge 的祈使譯法（let them know to give them all their development and completion）、朱注「學者於此，反求默識而擴充之」，以及下文的後果句，不是原句字面。朱注：「知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣」；「日新又新」的引申不在原文。"
  }
 },
 "justifications": [
  {
   "statement_zh": "孺子將入於井：人人都會生出怵惕惻隱之心，而且不是為了結交孩子的父母、博取鄉黨朋友的稱譽，也不是因為厭惡那個「聲」——所以說人人都有不忍人之心。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "今人乍見孺子將入於井，皆有怵惕惻隱之心。"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "所以謂人皆有不忍人之心者"
     }
    ],
    "note_zh": "「聲」，朱注：「聲，名也」；Legge 作 the reputation of having been unmoved by such a thing（被認為無動於衷的名聲）。本筆保留原字。把這個例子歸為「思想實驗」是整理者的分類。"
   },
   "kind": "thought_experiment"
  },
  {
   "statement_zh": "人有四端，如同有四肢。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人之有是四端也，猶其有四體也。"
     }
    ]
   },
   "kind": "analogy"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "能擴充四端，就足以安保四海。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "苟能充之，足以保四海"
     }
    ],
    "note_zh": "「保」，Legge 作 love and protect all within the four seas；朱注：「四海雖遠，亦吾度內，無難保者」。"
   },
   "outcome_type": "social_political",
   "direction": "if_followed"
  },
  {
   "statement_zh": "不擴充四端，就不足以侍奉父母。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "苟不充之，不足以事父母。"
     }
    ],
    "note_zh": "朱注：「不能充之，則雖事之至近而不能矣」，讀成連最切近的侍奉父母都做不到。"
   },
   "outcome_type": "relational",
   "direction": "if_violated"
  },
  {
   "statement_zh": "有四端卻自稱做不到的人，是戕害自己；說自己的君主做不到的人，是戕害君主。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。"
     }
    ],
    "note_zh": "原文「不能」沒有寫出受詞：Legge 補作 cannot develop them；朱注「自謂不能者，物欲蔽之耳」說的是自稱不能的原因。「謂其君不能者」沒有重複「有是四端」，本筆依上句承前讀。原文評價的是「自謂不能」這種自我否定，不是直接說「不擴充」的後果。"
   },
   "outcome_type": "moral_evaluation",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "凡有四端於我者（四端在自己身上的人）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "凡有四端於我者"
    },
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "人之有是四端也，猶其有四體也。"
    }
   ],
   "note_zh": "「於我」，朱注作「四端在我」，Legge 作 in themselves，指在自己身上，不是界定某一群人。原文又說「人之有是四端也，猶其有四體也」，所以適用對象可讀成所有人；這是整理者推論，原句沒有直說。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "人皆有不忍人之心。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人皆有不忍人之心。"
     }
    ]
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "缺少惻隱、羞惡、辭讓、是非任何一心，就不是人。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。"
     }
    ],
    "note_zh": "原文四句分立，缺任何一心都「非人也」。Legge 作 is essential to man。"
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "惻隱、羞惡、辭讓、是非四心，分別是仁、義、禮、智之「端」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。"
     }
    ],
    "note_zh": "「端」，朱注：「端，緒也」；Legge 作 principle。本筆保留原字。"
   },
   "kind": "anthropological"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m2a6.b"
 ],
 "known_issues_zh": [
  "候選 c3（為政者以不忍人之心行不忍人之政）是政治理想，本輪為控制範圍未收錄。",
  "分類分歧：「無四心非人也」——模型判為構成性規則，整理者判為人性前提。",
  "claim_type 標為 ideal_or_exhortation，是依章旨及 Legge 祈使譯法、朱注「學者於此，反求默識而擴充之」的讀法；原句「知皆擴而充之矣」是陳述或條件句式。是否改類屬分類體系問題，留給專案負責人。",
  "本筆是原文層讀法；勸勉讀法的來源只在 note 標出，沒有把 reading 改成集注社群，以免把不同讀者社群合併。",
  "朱注「眾人雖有不忍人之心，然物慾害之，存焉者寡」與程子「人皆有是心，惟君子為能擴而充之」都區分「人皆有」與「實際能擴充」。原文沒有這個區分，本筆不列入 exceptions。",
  "〔整理者推論〕claimed_consequences 第三項（自賊／賊其君）標 if_violated，是把「有四端而自謂不能」視為放棄擴充；原文評價的是這種自我否定，不是不擴充這個行為的後果。"
 ]
}
```

## Claim B (current)
```json
{
 "id": "clm.mt0543.a",
 "segment_ids": [
  "matthew.05.43-48"
 ],
 "tradition": "christianity",
 "claim_type": "action_obligation",
 "title_zh": "要愛仇敵，為逼迫你們的人禱告",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "要愛你們的仇敵，為逼迫你們的人禱告。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς"
    },
    {
     "segment_id": "matthew.05.43-48",
     "role": "translation",
     "quote": "love your enemies"
    }
   ],
   "note_zh": "WEB 第 44 節作「love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you」，比 SBLGNT 多出 bless those who curse you、do good to those who hate you 兩項，禱告對象也多了 mistreat you。SBLGNT 沒有這些，本筆以 SBLGNT 為準，不收；兩者為何不同，所提供的材料沒有說明。（中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "天父使日頭照惡人也照好人，降雨給義人也給不義的人。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους."
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
     }
    ],
    "note_zh": "statement_zh 本身是第 45 節 ὅτι 句的直述。標 interpretive 的是「把它歸為效法天父的理由」這層判斷：這要連到第 48 節「如同你們的天父」（ὡς ὁ πατὴρ ὑμῶν）才明確，故一併引第 48 節。ὅτι 句承接的是前面的 ὅπως 子句，還是第 44 節的命令，本筆不作取捨。"
   },
   "kind": "imitation_of_god"
  },
  {
   "statement_zh": "你們若愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;"
     }
    ]
   },
   "kind": "rhetorical_question"
  },
  {
   "statement_zh": "你們若只問候你們的弟兄，做了什麼過人的事？外邦人不也這樣做嗎？",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν;"
     }
    ],
    "note_zh": "WEB 第 47 節作 friends／what more do you do than others／tax collectors，和希臘文 ἀδελφοὺς（弟兄）／τί περισσὸν ποιεῖτε（做了什麼過人的事，沒有「比別人」）／ἐθνικοὶ（外邦人）不同，本筆依希臘文。"
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "（愛仇敵、為逼迫者禱告）為了／以致於成為你們天上之父的兒子。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"
     }
    ],
    "note_zh": "ὅπως 子句表目的還是結果，本筆不作取捨。direction 標 if_followed 只表示「成為兒子」接在遵行命令之後，不代表選了條件式讀法。γένησθε 是「成為」；υἱοί 是「兒子」，WEB 作 children。"
   },
   "outcome_type": "supernatural_status",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "ἐγὼ δὲ λέγω ὑμῖν"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "受話者「你們」有一位在天上的父。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"
     }
    ],
    "note_zh": "原文作「父」（πατήρ），本段沒有出現「神」一詞。第 45 節日頭、降雨的內容已列在 justifications[0]，這裡不重複。"
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "第 48 節（要完全）另立為 clm.mt0548.a；兩筆屬同一段論證。本筆 justifications[0] 引第 48 節只為支撐「效法天父」的歸類。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

### mencius.2A.06/original
孟子曰：「人皆有不忍人之心。先王有不忍人之心，斯有不忍人之政矣。以不忍人之心，行不忍人之政，治天下可運之掌上。所以謂人皆有不忍人之心者，今人乍見孺子將入於井，皆有怵惕惻隱之心。非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。由是觀之，無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。人之有是四端也，猶其有四體也。有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。苟能充之，足以保四海；苟不充之，不足以事父母。」

### mencius.2A.06/translation
Mencius said, 'All men have a mind which cannot bear to see the sufferings of others. 'The ancient kings had this commiserating mind, and they, as a matter of course, had likewise a commiserating government. When with a commiserating mind was practised a commiserating government, to rule the kingdom was as easy a matter as to make anything go round in the palm. When I say that all men have a mind which cannot bear to see the sufferings of others, my meaning may be illustrated thus: even now-a-days, if men suddenly see a child about to fall into a well, they will without exception experience a feeling of alarm and distress. They will feel so, not as a ground on which they may gain the favour of the child's parents, nor as a ground on which they may seek the praise of their neighbours and friends, nor from a dislike to the reputation of having been unmoved by such a thing. From this case we may perceive that the feeling of commiseration is essential to man, that the feeling of shame and dislike is essential to man, that the feeling of modesty and complaisance is essential to man, and that the feeling of approving and disapproving is essential to man. The feeling of commiseration is the principle of benevolence. The feeling of shame and dislike is the principle of righteousness. The feeling of modesty and complaisance is the principle of propriety. The feeling of approving and disapproving is the principle of knowledge. Men have these four principles just as they have their four limbs. When men, having these four principles, yet say of themselves that they cannot develop them, they play the thief with themselves, and he who says of his prince that he cannot develop them plays the thief with his prince. Since all men have these four principles in themselves, let them know to give them all their development and completion, and the issue will be like that of fire which has begun to burn, or that of a spring which has begun to find vent. Let them have their complete development, and they will suffice to love and protect all within the four seas. Let them be denied that development, and they will not suffice for a man to serve his parents with.'

### mencius.2A.06/commentary
天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。
言眾人雖有不忍人之心，然物慾害之，存焉者寡，故不能察識而推之政事之閒；惟聖人全體此心，隨感而應，故其所行無非不忍人之政也。
怵，音黜。內，讀為納。要，平聲。惡，去聲，下同。乍，猶忽也。怵惕，驚動貌。惻，傷之切也。隱，痛之深也。此即所謂不忍人之心也。內，結。要，求。聲，名也。言乍見之時，便有此心，隨見而發，非由此三者而然也。程子曰：「滿腔子是惻隱之心。」謝氏曰：「人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。」
惡，去聲，下同。羞，恥己之不善也。惡，憎人之不善也。辭，解使去己也。讓，推以與人也。是，知其善而以為是也。非，知其惡而以為非也。人之所以為心，不外乎是四者，故因論惻隱而悉數之。言人若無此，則不得謂之人，所以明其必有也。
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。心，統性情者也。端，緒也。因其情之發，而性之本然可得而見，猶有物在中而緒見於外也。
四體，四支，人之所必有者也。自謂不能者，物欲蔽之耳。
擴，音廓。擴，推廣之意。充，滿也。四端在我，隨處發見。知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣。能由此而遂充之，則四海雖遠，亦吾度內，無難保者；不能充之，則雖事之至近而不能矣。此章所論人之性情，心之體用，本然全具，而各有條理如此。學者於此，反求默識而擴充之，則天之所以與我者，可以無不盡矣。程子曰：「人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。」又曰：「四端不言信者，既有誠心為四端，則信在其中矣。」愚按：四端之信，猶五行之土。無定位，無成名，無專氣。而水、火、金、木，無不待是以生者。故土於四行無不在，於四時則寄王焉，其理亦猶是也。

### int.m2a6.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。

### int.m2a6.xieshi  (interpreter: 謝氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。

### int.m2a6.zhuxi.qingxing  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。
