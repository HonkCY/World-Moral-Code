# Re-check of revised claim: clm.an1436.b

## The REVISED claim
```json
{
 "id": "clm.an1436.b",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：「直」＝對所怨之人好惡取捨一以至公無私",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an1436.zhuxi.zhi",
   "int.an1436.zhuxi.laozi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹"
 },
 "principle": {
  "statement_zh": "對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必以德回報，不可忘。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"
    },
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所德者，則必以德報之，不可忘也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "以德報怨看似厚道，其實出於有意之私，使怨與德的回報都失去公平。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。"
     }
    ]
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "照孔子的話做，怨與德的回報各得其所；而且「怨有不讎」，仍不失寬厚。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "必如夫子之言，然後二者之報各得其所。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然怨有不讎，而德無不報，則又未嘗不厚也。"
     }
    ]
   },
   "outcome_type": "relational",
   "direction": "if_followed"
  }
 ],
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
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an1436.a"
 ],
 "known_issues_zh": [],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c2；補上朱熹「怨有不讎」一句——它說明「直」不等於報復，這是比較時的關鍵。第二輪（獨立複核後）修訂：原則與後果都補足引文。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh（後半句）與 support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的陳述包含兩部分：「對所怨者愛憎取捨出於至公無私＝直」與「對有恩於我者則必報，不可忘」。但 evidence 只引了 int.an1436.zhuxi.zhi 的前半句「於其所怨者，愛憎取捨，一以至公而無私，所謂直也。」。後半句「於其所德者，則必以德報之，不可忘也」確實見於朱熹注，但沒有放進引文，所以引文只支撐一半的陳述。",
  "suggested_fix_zh": "在 principle 的 evidence 補上「於其所德者，則必以德報之，不可忘也」，並指向注疏原文。或者把「必報有恩者」拆成獨立的陳述。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "claimed_consequences[0].support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "陳述寫「怨與德的回報各得其所」，但引文只有「然怨有不讎，而德無不報，則又未嘗不厚也」，沒有「各得其所」。「必如夫子之言，然後二者之報各得其所」這句才是依據，卻沒被引用。引文只涵蓋「仍不失寬厚」，沒涵蓋「各得其所」。",
  "suggested_fix_zh": "在 evidence 補上「必如夫子之言，然後二者之報各得其所」，或把陳述縮到引文實際涵蓋的範圍。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "reading.interpretation_ids（int.an1436.zhuxi.laozi）",
  "problem_type": "other",
  "explanation_zh": "reading 列了 int.an1436.zhuxi.laozi（「或人所稱，今見老子書」，講「以德報怨」出自老子），但 principle、justifications、consequences 的陳述和引文都沒用到它，也沒有任何元素說明這條出處怎麼影響主張。這條 ID 在此沒有支撐作用，容易讓人以為主張涵蓋了「出自老子」這個論點。",
  "suggested_fix_zh": "移除這條 interpretation_id，或把「以德報怨之說出自老子（朱熹注）」另寫成帶引文的背景陳述。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "justifications[0]（朱熹的論證結構）",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹注的推理有兩層。第一層是反問：「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，也就是孔子「何以報德」的邏輯。第二層是評價：或人之言「可謂厚矣」，但「出於有意之私」。主張的 justification 只記了第二層，漏掉第一層，也就是「怨與德的回報無法區分」這個結構性理由。",
  "suggested_fix_zh": "補一條 justification，引「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，並標為 tradition_commentary。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "known_issues_zh / assumptions",
  "problem_type": "other",
  "explanation_zh": "主張把「直」定義為「愛憎取捨，一以至公而無私」，這是朱熹的詮釋，不是原文字義。原文只說「以直報怨」。主張已標 interpretive、basis 為 interpretation，這部分沒問題。不過 known_issues_zh 為空，沒有註明「直」的內容是朱熹所加，也沒說明提供的材料裡沒有其他讀法可比較。譯文把「直」譯成 justice，與朱熹的「至公」大致吻合，但譯文層本身並未支撐「無私」這層意思。",
  "suggested_fix_zh": "在 known_issues_zh 註明「直＝至公無私」是朱熹的詮釋，原文僅作「以直報怨」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的後半句「對有恩於我的人則必報，不可忘」在朱注中有對應文字（「於其所德者，則必以德報之，不可忘也」），原文也有「以德報德」，但 evidence 只引了講「直」的那一句，沒有引這段。這半句因此沒有引文支撐。",
  "suggested_fix_zh": "在 evidence 補上朱注「於其所德者，則必以德報之，不可忘也。」，並可另引原文「以德報德」（primary_text）。也可以把這半句拆成另一條 principle，各自標出依據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "claimed_consequences[0].support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "consequence 的前半句「照孔子的話做，怨與德的回報各得其所」出自朱注「必如夫子之言，然後二者之報各得其所」，但 evidence 只引了「然怨有不讎，而德無不報，則又未嘗不厚也」。前半句沒有引文。",
  "suggested_fix_zh": "在 evidence 加上「必如夫子之言，然後二者之報各得其所。」"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications",
  "problem_type": "missing_reading",
  "explanation_zh": "原文本身有一個明確的理由：孔子反問「何以報德？」，朱注解為「於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，意思是以德報怨會讓報德無以為繼。這是 primary_text 層就有的論證，claim 卻只收了朱熹「出於有意之私」那一條。",
  "suggested_fix_zh": "新增一條 justification：以德報怨，則無以報有德之人。evidence 引原文「何以報德？」（primary_text，status explicit），再引朱注「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」作 tradition_commentary 佐證。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」。不過原文的情境就是如何回報別人的怨或德，朱注也明說適用於「於其所怨者」和「於其所德者」。適用對象（自己所怨的人、對自己有恩的人）其實找得到依據。",
  "suggested_fix_zh": "addressees 或 conditions 填入「回應自己所怨之人，以及對自己有恩之人」，引「於其所怨者」「於其所德者」，layer 標 tradition_commentary。若要維持 undetermined，note 應寫清楚未說明的是哪一項（例如施行者的身分），不要整體寫成原文未說明。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "reading.interpretation_ids",
  "problem_type": "other",
  "explanation_zh": "interpretation_ids 列了 int.an1436.zhuxi.laozi（「或人所稱，今見老子書」），但 claim 的各項內容都沒有用到這段。這段只考證「以德報怨」出自老子書，和「直」的定義或理由無關。",
  "suggested_fix_zh": "從 interpretation_ids 移除 int.an1436.zhuxi.laozi。若要保留出處考證，可放在 known_issues_zh 或背景欄位。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "原文「以直報怨，以德報德」是在規定該怎麼回報；朱熹對「直」的界定也是回報時取捨的方式（「愛憎取捨，一以至公而無私」），不是在描述一種持久的品格。標成 virtue_or_character 說得通，但標成行為規範類可能更貼切。",
  "suggested_fix_zh": "考慮改用行為規範類的 claim_type（例如 norm／prescription），或在 known_issues_zh 說明為何歸為 virtue_or_character。"
 }
]
```

## Curator's stated resolution
原則與後果都補足引文。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.14.36/original
或曰：「以德報怨，何如？」子曰：「何以報德？以直報怨，以德報德。」

### analects.14.36/translation
Chapter XXXVI. 1. Some one said, "What do you say concerning the principle that injury should be recompensed with kindness?" 2. The Master said, "With what then will you recompense kindness? 3. "Recompense injury with justice, and recompense kindness with kindness."

### analects.14.36/commentary
或人所稱，今見老子書。德，謂恩惠也。
言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。或人之言，可謂厚矣。然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。必如夫子之言，然後二者之報各得其所。然怨有不讎，而德無不報，則又未嘗不厚也。此章之言，明白簡約，而其指意曲折反覆。如造化之簡易易知，而微妙無窮，學者所宜詳玩也。

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。
