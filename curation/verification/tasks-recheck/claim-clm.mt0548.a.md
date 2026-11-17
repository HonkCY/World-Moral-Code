# Re-check of revised claim: clm.mt0548.a

## The REVISED claim
```json
{
 "id": "clm.mt0548.a",
 "segment_ids": [
  "matthew.05.43-48"
 ],
 "tradition": "christianity",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "你們要完全，像天父完全一樣",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "你們要完全（或：你們將會完全），如同你們天上的父是完全的。",
  "support": {
   "status": "contested",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
    },
    {
     "segment_id": "matthew.05.43-48",
     "role": "translation",
     "quote": "Therefore you shall be perfect, just as your Father in heaven is perfect."
    }
   ],
   "note_zh": "Ἔσεσθε 是未來式直陳語氣，可讀成命令（你們要），也可讀成應許或預言（你們將會）；英譯 shall be 同樣兩可。"
  }
 },
 "justifications": [
  {
   "statement_zh": "完全的標準是天父自己（「如同你們天上的父」）。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
     }
    ]
   },
   "kind": "imitation_of_god"
  },
  {
   "statement_zh": "第 48 節以 οὖν（所以）承接上文：第 45 節天父不分善惡施予日頭和雨，第 46–47 節只愛愛你們的人、只問候弟兄，與稅吏、外邦人無異。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐπὶ πονηροὺς καὶ ἀγαθοὺς"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "τί περισσὸν ποιεῖτε"
     }
    ],
    "note_zh": "照這個語境，「完全」可以讀成把愛擴及仇敵，也就是限定在愛這方面的完全；也可以讀成一般性的完全。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分），即第 43–44 節「我告訴你們」的聽者",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "Ἔσεσθε οὖν ὑμεῖς"
    },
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
   "statement_zh": "天父是完全的。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
     }
    ]
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "contested",
 "alternatives": [],
 "known_issues_zh": [
  "爭議點：(1) Ἔσεσθε 是命令還是應許；(2) τέλειος 是限於愛的面向，還是一般性的完全。本輪沒有收錄相關的傳統詮釋。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c3。第二輪（獨立複核後）修訂：改引希臘文；標出 Ἔσεσθε 的語氣兩可；理由補上第 46–47 節的語境；前提刪去重複的「可作效法的標準」；受話者改為「你們」。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.support / justifications.support / assumptions.support（layer 與 evidence 引文）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "三處 support 都標 layer=primary_text，但實際引文全是英文譯文（\"Therefore you shall be perfect...\"，role 也自標 translation）。希臘原文 Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν 並未被引用。justification 的說明還特別提到希臘文 οὖν，卻沒有用希臘文原文當證據。引譯文卻標原典層，層級與證據不一致。",
  "suggested_fix_zh": "evidence 改引希臘原文 v.48（及 οὖν），layer 保持 primary_text。若只引英譯，layer 就標 translation，並另附原文片段。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "justifications[0]（「由所以連接上文對天父一視同仁的描述」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這一條的主張是 οὖν 連接到天父一視同仁（v.45 的日出、降雨），但引文只有 \"Therefore you shall be perfect\"，沒有任何 v.45 內容，引文撐不起主張內容。另外，οὖν 緊接在 v.46-47（只愛愛你的人、只問候弟兄，稅吏和外邦人也如此）之後。把推論只連到 v.45，忽略了 v.46-47 的對比論證。「完全的標準是天父自己」這半句則由 ὡς（just as）明示，不需要靠 οὖν 推論。同一條裡混了 explicit 與 interpretive 兩種強度。",
  "suggested_fix_zh": "拆成兩條。一條是「標準是天父」，引 ὡς 子句，標 explicit。另一條是「承接 v.45-47 的論證」，引 v.45 與 v.46-47 的原文，標 interpretive，並說明 οὖν 的承接範圍包含 v.46-47。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "interpretation_status = contested，與 known_issues_zh / reading.interpretation_ids",
  "problem_type": "unsupported_statement",
  "explanation_zh": "整體標 contested，但 interpretation_ids 為空、known_issues_zh 為空，提供的材料裡也沒有任何注疏或爭議性讀法可佐證。原則本身又標 explicit。「有爭議」沒有任何依據可查，狀態與其餘欄位內部不一致。可能是因為 τέλειος 的語義（完全／成熟）有爭議，但這點沒有被記錄，提供的文本也無法支持。",
  "suggested_fix_zh": "若確有爭議讀法，在 known_issues_zh 與 interpretation_ids 中列出並附注疏來源。否則把狀態降為 explicit，或標為 undetermined 並說明材料不足。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.statement_zh（「你們要完全」，祈使）",
  "problem_type": "missing_reading",
  "explanation_zh": "希臘文 Ἔσεσθε 是未來式直陳語氣，英譯 \"shall be\" 也有這種曖昧。記錄直接譯成祈使「要完全」，並標 explicit，沒有註明未來式語氣、祈使或預言兩種讀法。claim_type=ideal_or_exhortation 大致可辯護，但文字語氣上的細微差別沒被標示。另外，這句與上文 v.44 愛仇敵的語境斷開，原則沒有交代完全的內容就是 v.44-47 所述。",
  "suggested_fix_zh": "在 note 中說明 Ἔσεσθε 為未來式並常作命令用，並把 v.44-45 的愛仇敵、一視同仁寫進語境。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "assumptions[0]（「天父是完全的，可作效法的標準」）",
  "problem_type": "status_overclaim",
  "explanation_zh": "引文 \"your Father in heaven is perfect\" 只支持「天父是完全的」。「可作效法的標準」是從 ὡς 比較結構推出的，而且與 justification 重複，那一條又被自己標成 interpretive。同一命題在兩處強度不同（explicit 對 interpretive）。",
  "suggested_fix_zh": "assumption 只保留「天父是完全的」並標 explicit。「可作標準」歸入 justification，維持 interpretive，避免重複。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "scope（addressees_zh=null，status=undetermined）",
  "problem_type": "status_underclaim",
  "explanation_zh": "本段以 ἐγὼ δὲ λέγω ὑμῖν 明確對「你們」說話，並以 \"that you may be children of your Father\" 界定受話者與天父的關係。記錄寫「原文未說明」過於保守，至少 addressees 可以填「受話者（ὑμεῖς）」，並說明本段內未界定其具體身分。",
  "suggested_fix_zh": "addressees_zh 填「被稱為『你們』的受話者（v.44 起）」，並註明此段未界定具體身分。conditions 維持 null。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "interpretation_status / known_issues_zh",
  "problem_type": "other",
  "explanation_zh": "整筆主張標為 contested，但 reading.basis 是 primary_text、interpretation_ids 為空、known_issues_zh 為空，principle 本身又標 explicit。檔案裡看不到任何紀錄說明到底哪裡有爭議。從原文確實找得到兩個爭議點：(1) Ἔσεσθε 是未來直說式，可以讀成命令（「你們要」），也可以讀成應許或預言（「你們將會」）；(2) τέλειοι 可以指絕對的道德完美，也可以指完整、成熟。但這兩點都沒有寫出來，contested 這個標記沒有根據可查。",
  "suggested_fix_zh": "在 known_issues_zh 寫明爭議點：Ἔσεσθε 未來式的語氣是命令還是應許，τέλειος 是完美還是完整、成熟。如果無法寫出具體爭議，就把 interpretation_status 降為 interpretive。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "justifications[0].evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這條理由說 οὖν 承接上文「天父一視同仁」的描述，但引文只有 \"Therefore you shall be perfect\"，沒有引第45節描述天父一視同仁的經文。光看引文，看不出所連接的內容。",
  "suggested_fix_zh": "補上第45節的引文（ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς… / \"For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust\"），並加上 role 為 original 的希臘文 οὖν 引文。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications / principle（語境讀法）",
  "problem_type": "missing_reading",
  "explanation_zh": "οὖν 承接的不只是第45節，也包括第46–47節：只愛愛你們的人有什麼賞賜？只問候弟兄，比別人多做了什麼（τί περισσὸν ποιεῖτε）？照這個語境，「完全」可以讀成把愛擴及仇敵、勝過稅吏和外邦人那種有條件的愛，也就是限定在愛這方面的完全。現在的 principle 把第48節抽離上下文，寫成一般性的「要完全」，沒有列出這個由原文直接提供的語境讀法，也沒有收入第46–47節的賞賜和「多做」論證。",
  "suggested_fix_zh": "把讀法拆開：讀法一，在愛仇敵、一視同仁的愛上要完全（依據第44–47節）；讀法二，一般性的道德完美。也可以另立一條理由，記錄第46–47節的論證：賞賜，以及勝過稅吏和外邦人。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "principle.support / assumptions[0].support（layer 與 evidence role）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "layer 標為 primary_text，但唯一的 evidence 是 role 為 translation 的英文譯文，沒有引第48節的希臘原文。「你們要」的命令語氣和「完全」這個詞，都是翻譯層面的選擇，原文是 Ἔσεσθε… τέλειοι。",
  "suggested_fix_zh": "補上 role 為 original 的引文「Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν」，或在備註說明中文的命令語氣是翻譯選擇。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope.addressees_zh",
  "problem_type": "status_underclaim",
  "explanation_zh": "原文有明確的對象：ὑμεῖς（你們），也就是第43–44節「你們聽見有話說……我告訴你們」的聽眾。scope 卻寫 undetermined、「原文未說明」，說得太絕對了。原文沒說明的是這些聽眾的範圍有多廣，不是有沒有對象。",
  "suggested_fix_zh": "addressees_zh 填「耶穌的聽眾（你們）」，標 explicit。對象能否延伸到所有信徒，另外標為 interpretive。"
 }
]
```

## Curator's stated resolution
改引希臘文；標出 Ἔσεσθε 的語氣兩可；理由補上第 46–47 節的語境；前提刪去重複的「可作效法的標準」；受話者改為「你們」。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.
