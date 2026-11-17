# Round-3 fix task: rel.zhi-inward

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.zhi-inward",
 "a": "clm.an1436.b",
 "b": "clm.mt0538.augustine",
 "question_zh": "換成詮釋層再比一次：朱熹的「直＝至公無私」與奧古斯丁的「內在心態」讀法，關係有沒有改變？",
 "assessment": {
  "type": "complementary",
  "rationale_zh": "到了詮釋層，兩者都把重點從外在回報移向內在：朱熹的「直」是對所怨之人愛憎取捨一以至公無私，且「怨有不讎」；奧古斯丁說這些誡命與其說關乎人前的行為，不如說關乎內心的態度。但兩者回答的不是同一個問題：朱熹談怎樣公正地回應怨與德（並明確區別兩者），奧古斯丁談不抵抗的誡命約束的是心還是行為，摘錄沒有說這個內心態度的內容。沒有共享的核心規範，但彼此相容，所以判為互補。這一組仍示範了：同一對文本換用不同詮釋社群的讀法，比較結果會從「張力」變成別的關係。",
  "evidence": [
   {
    "interpretation_id": "int.an1436.zhuxi.zhi",
    "quote": "一以至公而無私，所謂直也。"
   },
   {
    "interpretation_id": "int.mt0538.augustine.letter138",
    "quote": "these precepts pertain rather to the inward disposition of the heart"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "重點在內在而非外在行為",
    "verdict_zh": "方向相近"
   },
   {
    "dimension_zh": "回答的問題",
    "verdict_zh": "不同：怎樣公正回報怨與德 vs 誡命約束心還是行為"
   },
   {
    "dimension_zh": "對冒犯者應有的內在態度",
    "verdict_zh": "朱熹：公正無私；奧古斯丁摘錄未說明內容"
   }
  ],
  "interpretation_dependent": true,
  "context_dependent": false,
  "confidence": "low",
  "assessed_by": "agent:claude-opus-5-5",
  "date": "2026-11-17",
  "revision_note_zh": "原判為部分重疊，理由之一是奧古斯丁要求「忍耐與善意」；獨立複核指出這四個字不在奧古斯丁摘錄中（整理者補寫）。去掉這個依據後，部分重疊不再成立，改判互補、信心低。三位盲評者分別判為張力、互補、互補。"
 },
 "independent_check": {
  "method_zh": "盲評：評估者只看到兩筆主張的內容（含引文），看不到整理者的判斷；Claude Sonnet 5.5 一位、Claude Opus 5.5 兩位。",
  "workflow_run_id": "wf_f8587833-143",
  "date": "2026-11-17",
  "assessments": [
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "tension",
    "confidence": "medium"
   },
   {
    "assessor": "claude-sonnet-5-5",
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
  "agreement_with_assessment": "2/3",
  "summary_zh": "盲評 3 位：complementary×2、tension×1；與整理者判斷一致 2/3",
  "note_zh": "盲評看到的奧古斯丁主張仍含「（忍耐與善意）」；這幾個字已因複核刪除，整理者也因此改判。"
 }
}
```

## Outstanding items (11) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "rationale_zh 首句「兩者都把重點從外在回報移向內在」與 dimension 1「重點在內在而非外在行為：方向相近」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "奧古斯丁的主張確實是內在態度重於外在行為。朱熹那一側不是這樣。主張 A 的核心是「愛憎取捨」一以至公，目的是讓「怨德之報皆得其平」、「二者之報各得其所」，談的正是如何公正地回報，也就是外在的回應。朱熹的文字沒有把內在與外在對立，也沒有把重點從回報移開。「直」雖帶有至公無私的心態意味，但摘錄與主張都沒有「內在而非外在」的對比。把這個框架套到朱熹身上，是整理者自己加進去的，在修訂後的主張和來源裡都找不到依據。",
  "suggested_fix_zh": "刪去「從外在回報移向內在」和 dimension 1 的「方向相近」。改成：奧古斯丁處理的是內在與外在行為的對立；朱熹處理的是如何公正回報，沒有這組對立。或者把 dimension 1 改成「是否有內在／外在的對比：奧古斯丁有，朱熹摘錄未談」。"
 },
 {
  "item": "R2",
  "element": "evidence（int.an1436.zhuxi.zhi 的引文「一以至公而無私，所謂直也」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這句引文支持「直＝至公無私」，但不支持 dimension 1 所說的「朱熹偏重內在而非外在」。朱熹這一側沒有證據能支撐「方向相近」。證據與該維度脫節，只有奧古斯丁那一側的引文與其維度對得上。",
  "suggested_fix_zh": "保留引文，但不要拿它支持「內在重於外在」。可另列證據「怨德之報皆不得其平／各得其所」，來說明朱熹關心的是回報是否公平。"
 },
 {
  "item": "R3",
  "element": "dimension 3「對冒犯者應有的內在態度」",
  "problem_type": "other",
  "explanation_zh": "這個維度的一邊是朱熹的「公正無私」，另一邊是奧古斯丁的「摘錄未說明」，其實是在比一邊有內容、一邊沒有內容。這在邏輯上支持「互補或無法對齊」，但把「至公無私」稱為「內在態度」，同樣隱含了上面那個未獲支持的內在化框架。",
  "suggested_fix_zh": "改寫為「奧古斯丁摘錄未給出內心態度的內容，無法與朱熹的『至公無私』對照」，並避免把朱熹的「直」預設為與奧古斯丁同類的內在態度。"
 },
 {
  "item": "R4",
  "element": "rationale_zh 末句「同一對文本換用不同詮釋社群的讀法，比較結果會從『張力』變成別的關係」",
  "problem_type": "other",
  "explanation_zh": "這句話依賴本檔案沒有提供的另一筆比較（文本層的判斷）。在這份材料中無法核對，也不是支持本關係類型的理由，只是整理者的後設說明。",
  "suggested_fix_zh": "刪去，或移到備註並註明所指的比較記錄 id。"
 },
 {
  "item": "R5",
  "element": "assessment.type = complementary",
  "problem_type": "classification",
  "explanation_zh": "兩個主張的核心規範確實不同。朱熹談對怨與德應如何公正回報，奧古斯丁談誡命約束的是內心還是行為。奧古斯丁的摘錄也沒有說明內心態度的內容。把兩者判為互補有道理。不過兩者都面對「如何回應冤屈」這個問題，朱熹明確反對「以德報怨」，而奧古斯丁讀的是「不抵抗」的經文，所以也可以讀成有張力（盲評有 1 位判張力），或因資料不足而判為無法對齊。去掉不當的內在化框架後，互補的主要理由只剩「問題不同、無共享核心」，這個結論勉強成立，但信心應維持低。",
  "suggested_fix_zh": "維持 complementary、confidence 低可以接受。建議在理由中說明這個判斷主要靠「摘錄資訊不足以判定是否衝突」，並承認有人可能讀成張力，同時修正上述關於朱熹的內在化敘述。"
 },
 {
  "item": "R6",
  "element": "assessment.rationale_zh 首句／dimensions[0]「重點在內在而非外在行為：方向相近」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "說朱熹「把重點從外在回報移向內在」，主張 A 與朱注都撐不起來。朱熹的「直」講的是對所怨之人「愛憎取捨」要至公無私，「取捨」本身就是外在的處置；他談的仍然是「報」該怎麼做（「二者之報各得其所」「德無不報」），並沒有把外在行為和內心對立起來，更沒有說重點不在行為。朱注唯一碰到內心的地方，是批評以德報怨「出於有意之私」，那是在診斷動機，不是把規範從行為移到內心。「方向相近」這個維度其實是整理者自己的框架，套到了朱熹身上。",
  "suggested_fix_zh": "把首句改成「奧古斯丁把誡命的重點放在內心態度；朱熹的『直』兼指愛憎（內）與取捨、回報（外），重點在公平」。這一維度改判為「不同」或「無法對齊」，不要寫「方向相近」。"
 },
 {
  "item": "R7",
  "element": "assessment.rationale_zh 末句「比較結果會從『張力』變成別的關係」",
  "problem_type": "other",
  "explanation_zh": "這句是拿本紀錄以外的另一組比較（應該是原文層的判斷）作對照，本檔沒有給那組的內容。而且三位盲評中有一位在同一個詮釋層就判為張力，所以「換讀法後就脫離張力」這個示範意義其實不穩。",
  "suggested_fix_zh": "刪去這句，或改成較保守的說法：「詮釋層的判斷較原文層分歧，盲評中仍有一位判為張力」，並註明對照的是哪一筆關係 id。"
 },
 {
  "item": "R8",
  "element": "independent_check.agreement_with_assessment「2/3」",
  "problem_type": "status_overclaim",
  "explanation_zh": "盲評者看到的奧古斯丁主張還含有已刪除的「（忍耐與善意）」，所以 2/3 的一致率是針對舊版主張算出來的，不能當作修訂後判斷的獨立佐證。note_zh 雖然有說明，但 summary 和 agreement 欄位仍把它呈現成一致率。",
  "suggested_fix_zh": "在 agreement_with_assessment 或 summary_zh 直接標明「針對修訂前版本」；最好用修訂後的主張重新盲評，再更新一致率。"
 },
 {
  "item": "R9",
  "element": "assessment.evidence 兩條引文",
  "problem_type": "other",
  "explanation_zh": "兩條引文都截短了，而截掉的部分正好是判斷所依據的內容。朱熹那條省略了「於其所怨者，愛憎取捨」，可是 rationale 和 dimensions[2] 都靠這半句才能說「對所怨之人」。奧古斯丁那條省略了「than to the actions which are done in the sight of men」，可是 dimensions[0]「內在而非外在」的對比就在這半句。另外，語氣更強的《駁福斯德》摘錄（not a bodily action, but an inward disposition）沒有列入。",
  "suggested_fix_zh": "兩條都改用完整句：「於其所怨者，愛憎取捨，一以至公而無私，所謂直也。」以及「these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men」。可再補上 int.mt0538.augustine.faustum 一條。"
 },
 {
  "item": "R10",
  "element": "dimensions[2]「對冒犯者應有的內在態度」",
  "problem_type": "wrong_scope",
  "explanation_zh": "奧古斯丁的摘錄完全沒有提到冒犯者或惡人（只說 these precepts），主張 B 也沒有寫出內心態度的內容。用「對冒犯者」來設這個維度，是預設兩邊談的是同一個對象；朱熹的「所怨者」也不完全等於「冒犯者」。",
  "suggested_fix_zh": "維度名稱改成「對所怨／所遇之人應有的態度」。奧古斯丁一欄註明「摘錄未及對象與內容，無法比較」。"
 },
 {
  "item": "R11",
  "element": "assessment.type = complementary",
  "problem_type": "classification",
  "explanation_zh": "rationale 自己承認奧古斯丁摘錄「沒有說這個內心態度的內容」，兩者回答的也不是同一個問題。共享的關切（怎樣回應冒犯）在奧古斯丁摘錄裡並沒有明說，只能靠經文脈絡推出來，而唯一的相似維度（內在取向）又像前面說的那樣有問題。所以這組也可以合理判為「無法判定（undetermined）」。另一方面，朱熹明確反對以德報怨，奧古斯丁則保留了不抵抗誡命、只是把它移到內心，有人會讀成張力（盲評中也有一位這樣判）。判為互補不算明顯錯誤，但另外兩種判法都講得通。",
  "suggested_fix_zh": "保留 complementary、信心維持 low 也可以，但要在 rationale 裡明說 undetermined 與 tension 都是可行的替代判斷，並說明為何不採用。也可以考慮直接改判 undetermined。"
 }
]
```

## Claim A (current)
```json
{
 "id": "clm.an1436.b",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：「直」＝對所怨之人的愛憎取捨全出於公心、不帶私意",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an1436.zhuxi.zhi"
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
   "statement_zh": "若對所怨之人已經以德回報，那麼對有恩於我的人，就再也沒有什麼可以回報了。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？"
     }
    ],
    "note_zh": "朱注此句是在解說孔子的反問「何以報德？」。"
   },
   "kind": "other"
  },
  {
   "statement_zh": "以德報怨固然可說厚道，但從聖人的話來看，它出於有意之私，使怨與德的回報都失去公平。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "或人之言，可謂厚矣。"
     },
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
   "note_zh": "原文與朱注都沒有說明這條規範由誰施行、是否限於特定身分或情境。「所怨者」「所德者」是原則本身的內容，已寫在原則陳述中，不另列為適用範圍。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an1436.a"
 ],
 "known_issues_zh": [
  "理由與後果的部分引文直接取自本章集注全文（analects.14.36 commentary），沒有對應的 int.* 條目，所以 reading.interpretation_ids 只列 int.an1436.zhuxi.zhi；內容都出自朱熹集注。",
  "〔整理者推論〕整理紀錄說「怨有不讎」說明「直」不等於報復，這是整理者的讀法；集注原話只說「怨有不讎，而德無不報，則又未嘗不厚也」，論證的是直道不失厚。provenance 鎖定不改，在此註明。",
  "claim_type 歸為 virtue_or_character 還是行為規範類，屬分類政策問題，留待專案負責人決定。"
 ]
}
```

## Claim B (current)
```json
{
 "id": "clm.mt0538.augustine",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "virtue_or_character",
 "title_zh": "奧古斯丁：這些誡命主要關乎內心的態度",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.augustine.letter138",
   "int.mt0538.augustine.faustum"
  ],
  "community": "ic-augustinian",
  "label_zh": "奧古斯丁"
 },
 "principle": {
  "statement_zh": "這些誡命與其說關乎人前的外在行為，不如說關乎內心的態度；《駁福斯德》更說，這裡要求的不是身體的行動，而是內在的心態。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.augustine.letter138",
     "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"
    },
    {
     "interpretation_id": "int.mt0538.augustine.faustum",
     "quote": "what is here required is not a bodily action, but an inward disposition"
    }
   ],
   "note_zh": "兩處語氣強弱不同：書信 138 是比較（rather … than），《駁福斯德》是二選一的否定（not … but）。"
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
  "clm.mt0538.a",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "〔整理者推論〕摘錄中的 these precepts／what is here required 指本段經文，是整理者依詮釋紀錄歸屬本段而做的對應。摘錄本身沒有寫出經節，紀錄所附的出處也只是整頁網址，沒有章節或經節；單憑現有材料，無法查核它們指的是本段哪一部分（轉臉、讓外衣、同走二里、借貸）。",
  "現有材料沒有書信 138 的章節、《駁福斯德》的段落，也沒有摘錄的上下文，所以 evidence 未補更細的位置。要補，需先在詮釋紀錄加上章節或上下文。"
 ]
}
```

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

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。

### int.mt0538.aquinas  (interpreter: 多瑪斯・阿奎那（1225–1274）; community: ic-thomist; location: https://www.newadvent.org/summa/3040.htm)
should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense. Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting.

### int.mt0538.augustine.faustum  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/140622.htm)
what is here required is not a bodily action, but an inward disposition

### int.mt0538.augustine.letter138  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/1102138.htm)
these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men

### int.mt0538.ccc2262  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Christ asks his disciples to turn the other cheek, to love their enemies

### int.mt0538.ccc2265  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Legitimate defense can be not only a right but a grave duty for someone responsible for another's life

### int.mt0538.luther  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law

### int.mt0538.luther.counsels  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
not as precepts binding on all Christians alike but as mere counsels for the perfect

### int.mt0538.mennonite  (interpreter: 《門諾觀點信綱》第 22 條; community: ic-mennonite-church-usa; location: https://www.mennoniteusa.org/who-are-mennonites/what-we-believe/confession-of-faith/peace-justice-and-nonresistance/)
we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare

### int.mt0538.schleitheim  (interpreter: Schleitheim 信條（1527；J. C. Wenger 英譯）; community: ic-swiss-brethren-1527; location: https://courses.washington.edu/hist112/SCHLEITHEIM%20CONFESSION%20OF%20FAITH.htm)
The sword is ordained of God outside the perfection of Christ

### int.mt0538.tolstoy  (interpreter: 托爾斯泰（1828–1910）《My Religion》; community: ic-tolstoyan; location: https://en.wikisource.org/wiki/My_Religion/Chapter_I)
Jesus meant neither more nor less than what he said
