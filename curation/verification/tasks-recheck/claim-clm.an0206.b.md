# Re-check of revised claim: clm.an0206.b

## The REVISED claim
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
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c3 把馬融與朱熹所記「舊說」合成一筆，但兩者屬於不同詮釋社群（漢魏古注／朱熹集注），因此拆成兩筆。第二輪（獨立複核後）修訂：適用範圍改為原文記載的問者。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.addressees_zh / scope.support.note_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "scope 寫「原文未說明」，addressees_zh 為 null。但原文 analects.02.06/original 明確寫「孟武伯問孝。子曰…」，朱熹注也說明武伯是懿子之子、名彘。所以本章的對話對象有交代，只是沒有講這個回答適用於誰。「原文未說明」的說法過於絕對，與提供的原文不符。",
  "suggested_fix_zh": "把 note_zh 改成較精確的說法，例如「原文記載為答孟武伯之問，未說明是否另有適用範圍或條件」。addressees_zh 可填孟武伯（問者），並標明是情境對象而非規範範圍。若維持 undetermined，也要避免寫成「原文未說明」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.support.status (contested)",
  "problem_type": "status_underclaim",
  "explanation_zh": "馬融注「言孝子不妄爲非唯疾病然後使父母憂」直接說出了 statement_zh 的兩個要點：不妄為非、只有疾病才使父母憂。就「這是馬融的讀法」而言，證據是明示的。有爭議的是這個讀法與朱熹主讀法（父母憂子之疾，所以人子要謹守其身）之間的取捨，不是引文是否支持該陳述。把 principle 的 support.status 標成 contested，會把「歸屬於馬融的證據強度」和「讀法有分歧」混在一起。朱熹也說舊說「亦通」，並非全盤否定。",
  "suggested_fix_zh": "principle.support.status 改為 explicit（在 tradition_commentary 層、歸屬馬融），並把有爭議這一點留在 interpretation_status 和 known_issues_zh。可補一句：朱熹以另一讀法為主，並稱此「舊說」亦通。若 schema 規定 contested 要標在 support 上，則需在註記中說明它指的是讀法之間的分歧。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "claim_type (action_prohibition)",
  "problem_type": "classification",
  "explanation_zh": "馬融注的語氣是描述性的：「言孝子不妄爲非」「唯疾病然後使父母憂」，說的是孝子的狀態或表現，沒有「不可…」這類禁令。把它歸為 action_prohibition，是把描述式的孝行標準轉成禁令，屬於策展者的推論。這個分類站得住腳，但不是文本明示的。",
  "suggested_fix_zh": "可改用較中性的類型，例如德性或品格理想，或規範性標準。若保留 action_prohibition，應在 known_issues_zh 註明這是由描述句推出的規範性讀法。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.statement_zh (孝子不胡作非為)",
  "problem_type": "other",
  "explanation_zh": "「妄爲非」的「妄」是輕率、任意之意。「胡作非為」是強度較高的成語，帶有恣意作惡的貶義，語氣比引文重。這是細微的措辭問題，但原文沒有那麼強的語氣。",
  "suggested_fix_zh": "改成較貼近引文的說法，例如「孝子不妄為非（不輕率、任意地做不當之事）」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 記為 undetermined，note 寫「原文未說明」。但這條主張依據的是馬融讀法，而馬融注文明說主語是「孝子」（「言孝子不妄爲非……」）。所以在 tradition_commentary 層，適用對象其實有文本依據，不是完全無從判定。「原文未說明」只對經文本身成立，套在以注疏為基礎的讀法上並不準確。",
  "suggested_fix_zh": "addressees_zh 填「孝子（為人子者）」，support 的 layer 改為 tradition_commentary、status 改為 explicit，evidence 引 int.an0206.marong 的「言孝子」。conditions_zh 可以維持 null，並註明經文本身沒有說明。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.support.evidence",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹集注引了「舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。」這和馬融讀法實質相同，等於另一部注疏轉述並承認這個讀法（「亦通」）。主張沒有引用這段，少了一條佐證；也沒有交代朱熹把這個讀法列為「舊說」、自己主張以父母愛子之心為主的關係，而這正是判定 contested 的依據。",
  "suggested_fix_zh": "在 evidence 補上 analects.02.06/zhuxi-commentary 的「舊說……亦通」一句，標為 tradition_commentary 佐證。並在 note 說明：朱熹以另一讀法為主，把此說列為可通的舊說，因此兩說並存。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.status",
  "problem_type": "other",
  "explanation_zh": "principle 的 layer 是 tradition_commentary，引文是馬融原話，而馬融確實明說了這個意思。就「注疏是否這樣說」來看，證據是 explicit。status 標成 contested，是把「這個讀法是否符合經文」的爭議（已由 interpretation_status: contested 表達），和「證據是否支持陳述」混在一起，兩個層次界線不清。",
  "suggested_fix_zh": "principle.support.status 改為 explicit（指馬融注明說），讀法本身有爭議的資訊保留在 interpretation_status: contested 和 reading 欄位。如果 schema 規定以注疏為基礎的讀法一律標 contested，就在 note_zh 說明這一點。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "馬融注是「言孝子……」的描述句，界定孝子是什麼樣子：不妄為非，所以讓父母擔憂的只有疾病。「不妄爲非」可以看成禁止，但主張的核心（只以疾病使父母憂）是對孝行的正面描述或判準，不是單純的行為禁令。歸為 action_prohibition 勉強可以接受，但會讓人誤以為重點只在禁止。",
  "suggested_fix_zh": "考慮改用描述孝的判準或德性特徵的類型（如果 schema 有 virtue/characterization 一類）。若維持 action_prohibition，可在 known_issues_zh 註明禁止的部分只有「不妄爲非」，後半句是結果描述。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "reading.label_zh / interpretation_ids",
  "problem_type": "unsupported_statement",
  "explanation_zh": "提供的 int.an0206.marong 摘錄只有注文本身，沒有作者標示，也沒有出處（何晏《集解》）。「馬融」和「經何晏《集解》」這兩個歸屬，在本次提供的材料裡無法核實，只能從 id 名稱推得。",
  "suggested_fix_zh": "在詮釋條目裡附上歸屬依據（例如《集解》原文的「馬曰」字樣和版本頁碼），讓歸屬可以獨立核對。"
 }
]
```

## Curator's stated resolution
適用範圍改為原文記載的問者。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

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
