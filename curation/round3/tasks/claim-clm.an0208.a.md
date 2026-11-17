# Round-3 fix task: clm.an0208.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0208.a",
 "segment_ids": [
  "analects.02.08"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "代勞、奉食不足以稱孝",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "有事時由弟子（年輕人）代勞，有酒食時讓先生（年長者）享用——孔子反問：這樣就算孝了嗎？",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "original",
     "quote": "有事弟子服其勞，有酒食先生饌，曾是以為孝乎？"
    }
   ],
   "note_zh": "「先生饌」：「先生」是名詞（朱注：父兄），「饌」是動詞（朱注：飲食之也），不是「先給」。"
  }
 },
 "justifications": [
  {
   "statement_zh": "以反問否定「服勞、奉食即孝」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "original",
      "quote": "曾是以為孝乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "原文稱「弟子」對「先生」；朱熹解「先生」為父兄",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "commentary",
     "quote": "先生，父兄也。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an0208.b",
  "clm.an0208.c"
 ],
 "known_issues_zh": [
  "分類分歧：模型判為構成性規則，整理者判為德性類；待人工決定分類政策。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.08",
   "candidate_ids": [
    "c1"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c1 將本條歸為 constitutive_rule（界定什麼算孝）。本知識庫的「構成性規則」保留給「X 算作 Y、否則不成立」的制度性規則，所以改為德性類，並在此註明分類分歧。第二輪（獨立複核後）修訂：改正「先生饌」的語法（原誤作「先給長輩吃」）。"
  }
 }
}
```

## Outstanding items (14)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "principle（整體）/ 遺漏「色難」",
   "problem_type": "missing_reading",
   "explanation_zh": "孔子對子夏「問孝」的正面回答是「色難」，服勞、供食的反問只是陪襯。朱注明說「故事親之際，惟色為難耳，服勞奉養未足為孝也」，代勞、供食之所以不夠，原因就在「色難」。本主張只記錄否定的一半，沒有提到正面的核心；若沒有另立主張處理「色難」，讀者會誤以為本章只在否定服勞、供食。",
   "suggested_fix_zh": "若已有另一筆主張（如 clm.an0208.b）處理「色難」，就在本主張中交叉引用；若沒有，就在 principle 或 justifications 補上「色難」，並引原文「色難」為證。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "和 sonnet n1 相同：alternatives 有 b、c，可能就是交叉引用，但本筆主張沒有明說「正面核心『色難』見 b/c」，讀者看不出本章正面教導是什麼。而且無法從來源確認 b、c 處理的是「色難」。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "與 sonnet n=1 相同。本筆沒有「色難」，只靠 alternatives 的 b、c 做隱性交叉引用。知識庫沒有明說 b、c 是處理「色難」，我無法從提供的材料確認。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "「色難」的兩種讀法",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹本人列出兩種讀法：（1）人子自己的愉色、婉容難以做到（「孝子之有深愛者，必有和氣……必有愉色」）；（2）舊說「承順父母之色為難，亦通」。這是注疏明列的解讀分歧，屬於 contested 或 interpretive，不能當成 explicit。本主張完全沒有記錄這個分歧。",
   "suggested_fix_zh": "處理「色難」時分立兩種讀法，標 layer=tradition_commentary、status=contested（或 interpretive），兩種讀法都引朱注原文為證。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "「色難」的兩種讀法（朱熹的愉色、婉容說，以及舊說「承順父母之色為難，亦通」）比較適合放在另立的主張，不必塞進本筆。alternatives 剛好列了兩筆（b、c），可能就是分別處理這兩種讀法，但本筆沒有註明，也無法從提供的材料核對。"
   },
   {
    "status": "declined_justified",
    "comment_zh": "「色難」的兩種讀法（朱熹的愉色婉容，與舊說的承順父母之色）應記在處理「色難」的主張裡，不屬於本筆「服勞、饌食」的範圍。把它們放進本筆反而會混入另一個命題。alternatives 的 b、c 看來就是用來放這兩種讀法的，只是我無法驗證。理由合理，不採納可以接受。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "justifications[0]",
   "problem_type": "other",
   "explanation_zh": "「以反問否定『服勞、供食即孝』」描述的是修辭形式，不是理由。文本本身沒有說明為什麼服勞、供食不足以稱孝；朱注給的理由是「惟色為難」，孝要有出於深愛的和氣、愉色。把反問句記成 justification（kind=rhetorical_question），會讓理由欄看起來有內容，其實空缺。",
   "suggested_fix_zh": "把反問句改記在 principle 的證據或表述方式中。justifications 另記朱注的理由：「服勞奉養未足為孝，因事親惟色為難」，標 layer=tradition_commentary、status=interpretive。若只依原文，可標「原文未明言理由」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications[0] 沒有改動，仍把反問句記成理由。朱注給的理由（「故事親之際，惟色為難耳，服勞奉養未足為孝也」）沒有以 tradition_commentary／interpretive 記入，也沒有註明「原文未明言理由」。整理者沒有說明理由。"
   },
   {
    "status": "declined_unjustified",
    "comment_zh": "與 sonnet n=2 相同。justifications 沒有改動，也沒有加入朱注的理由，或標明「原文未明言理由」。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "wrong_scope",
   "explanation_zh": "同一段注疏所引程子說：「子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之。」依這個傳統解讀，本章是針對子夏個人的缺點說的（因材施教），不一定是普遍定義。scope 只記錄「弟子／先生＝父兄」，漏掉注疏明說的「針對發問者」這一限定。",
   "suggested_fix_zh": "在 scope.conditions_zh 補上：「程子認為此答是針對子夏少溫潤之色而發（因材施教）」，標 layer=tradition_commentary、status=interpretive，引程子原文。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope.conditions_zh 仍是 null。來源中程子明說「子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之」（int.an0205-08.chengzi 也收了這句），表示傳統讀法認為此答是針對子夏的缺點而發。本筆沒有記錄這個限定，整理者也沒有回應。"
   },
   {
    "status": "declined_unjustified",
    "comment_zh": "scope.conditions_zh 仍是 null。程子「子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之」就在 commentary 和 int.an0205-08.chengzi 裡，明說這一答是針對發問者而說。整理者沒有採納，也沒有說明理由。程子的話主要針對「色難」，可以放在另一筆主張裡，但本筆既然引了朱注來定 scope，就應該註明這一點，或說明放在別處。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-1",
  "first_round_finding": {
   "element": "principle / justifications（遺漏「色難」）",
   "problem_type": "missing_reading",
   "explanation_zh": "原文答「孝」的第一句是「色難」，後面的服勞、饌食是用來襯托的反問。紀錄只收了否定面（服勞、供食不足為孝），完全沒有收「色難」，也沒有收朱熹對它的解釋（深愛→和氣→愉色→婉容，所以事親難在色）。朱熹又說「舊說，承順父母之色為難，亦通」，也就是「色難」有兩種讀法，這些來源裡都有，紀錄沒有收。結果是這筆主張只剩一半的教導，也看不出對孝的正面標準是什麼。",
   "suggested_fix_zh": "另立一筆主張記「色難」。朱熹讀作「事親時難在臉色和氣」，舊說讀作「難在承順父母之色」，兩者分開記，後者可標為 contested 或 interpretive。本筆在 known_issues 註明「正面標準『色難』另見 clm.an0208.b」之類的連結。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "修訂版 alternatives 列出 clm.an0208.b、clm.an0208.c，看起來「色難」可能另立主張處理。但本筆主張自己沒有任何地方提到「色難」：principle、notes、known_issues 都沒有說明「本章正面回答是『色難』，見 b/c」。只讀本筆的人仍會以為本章只在否定服勞、奉食。另外從提供的材料無法確認 b、c 的內容就是「色難」。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "修訂版 principle 與證據仍完全不含「色難」，也沒有朱熹的深愛、和氣、愉色、婉容一段。不過 alternatives 現在列了 clm.an0208.b 和 clm.an0208.c，推測是另立的「色難」主張。這兩筆的內容不在提供的材料中，我無法核對。known_issues 也沒有寫「正面標準另見 b/c」，所以讀者看不出這兩筆是互補的主張還是競爭的讀法。方向對，但交代不足。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "justifications[0]（以反問否定）",
   "problem_type": "other",
   "explanation_zh": "這條「justification」只是把原句的修辭形式（反問）再說一遍，並沒有提供否定「服勞、供食即孝」的理由。文本裡真正有理由內容的，是朱熹注的「孝子之有深愛者，必有和氣……服勞奉養未足為孝也」。把修辭形式當成理由，會讓人以為原文已經給了論證，實際上原文沒有給。",
   "suggested_fix_zh": "把 justifications 改為空陣列，或把這條改標為修辭說明而不是理由。若要記理由，另用 tradition_commentary 層引朱熹的「深愛—和氣—愉色」一段，並標為 interpretive。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications[0] 仍然是「以反問否定『服勞、奉食即孝』」，kind=rhetorical_question，只是把原句的修辭形式再說一次，沒有提供理由。修訂的 principle 已經寫了「孔子反問：這樣就算孝了嗎？」，這條和它重複。整理者的解決說明和一般政策都沒有回應這一點。"
   },
   {
    "status": "declined_unjustified",
    "comment_zh": "justifications 仍是同一條，內容仍是「以反問否定……」，layer 仍是 primary_text、status 仍是 explicit，也仍引同一句反問當證據。它已標 kind=rhetorical_question，算半個交代，但仍放在「理由」欄，而原文並沒有給出理由。朱注的理由（惟色為難，服勞奉養未足為孝）沒有收進來。整理者的 resolution 和政策都沒有說明為何不採納，所以判為未說明理由的不採納。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "principle.statement_zh（「只」「還不能算」）",
   "problem_type": "wrong_scope",
   "explanation_zh": "原文是反問「曾是以為孝乎」，語氣是質疑「這樣就算孝嗎」。紀錄寫成「只替長輩代勞……還不能算是孝」，加了「只」，並把它定成「不足」這種斷言。「未足為孝」是朱熹注的說法，不是原文字面。另外「長輩」是把「先生」釋為長輩，也接近譯文的 elders。把這句標為 explicit、primary_text 稍微偏強，因為其中夾了「只」「不足」的詮釋成分。",
   "suggested_fix_zh": "可以保留 explicit，但把陳述改貼近原文，例如「僅替長輩服勞、先供酒食，這樣就稱得上孝嗎？（反問，意指不算）」。或者把「不足以」這一層標為 interpretive，並註明來自朱熹「未足為孝」。"
  },
  "recheck": [
   {
    "status": "fixed",
    "comment_zh": "principle.statement_zh 已改成貼近原文的反問句（「這樣就算孝了嗎？」），刪掉了「只」和「還不能算」的斷言。「長輩」也改成「先生（年長者）」，保留了原文用字。標題仍寫「不足以稱孝」，有一點殘留，見新問題。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "principle.statement_zh 已拿掉「只」和「還不能算是孝」，改成「孔子反問：這樣就算孝了嗎？」，貼近原文，原問題在這一層已解決。但 title_zh 仍寫「代勞、奉食不足以稱孝」。這是斷言式結論，近乎朱注「未足為孝」，不是原文字面，卻沒有標層。標題與 statement 的語氣因此不一致。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "scope.addressees_zh / reading.basis",
   "problem_type": "other",
   "explanation_zh": "scope 的 addressees 只寫了「弟子」對「先生」，沒有寫實際的提問對象是子夏（「子夏問孝」）。另外 reading.basis 標為 primary_text，但 scope 用的是朱熹注，同一筆主張裡混了兩個層，interpretation_ids 又是空的。這不算錯，但追溯起來不夠清楚。",
   "suggested_fix_zh": "在 addressees_zh 補上「對子夏的回答」。scope 的朱熹注可以另列為 interpretation，或在 known_issues 註明 scope 取自 Zhu Xi。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope.addressees_zh 仍然沒有寫這是回答子夏「問孝」。scope 引朱注的做法雖然在 support 標了 tradition_commentary，但 interpretation_ids 仍是空的，known_issues 也沒有註明 scope 取自朱熹。整理者沒有說明不採納的理由。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "scope.addressees_zh 現在明寫「原文稱弟子對先生；朱熹解先生為父兄」，把朱注歸屬講清楚了，也符合 finding 建議的另一個選項（註明 scope 取自朱熹）。scope.support 也標為 tradition_commentary。但 addressees 仍沒有「子夏問孝」這個實際的提問對象，reading.basis 仍是 primary_text 而 interpretation_ids 仍為空。所以只修了一半。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "title_zh",
   "problem_type": "status_overclaim",
   "explanation_zh": "principle 已改成貼近原文的反問句，但標題仍寫成斷言「代勞、奉食不足以稱孝」。「不足以」對應的是朱注「服勞奉養未足為孝也」的說法，不是原文字面（原文是「曾是以為孝乎？」）。結果標題和 principle 的語氣、層次不一致：標題帶了注疏的措辭，掛在 primary_text 的主張上。",
   "suggested_fix_zh": "把標題改成貼近原文的寫法，例如「代勞、奉食就算孝嗎？」或「孔子反問：服勞、奉食是否為孝」。若要保留「不足以」，請註明出自朱注「未足為孝」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "justifications[0] 與 principle.statement_zh",
   "problem_type": "other",
   "explanation_zh": "修訂後 principle 已經寫出「孔子反問：這樣就算孝了嗎？」，justifications[0]「以反問否定」又引用同一句「曾是以為孝乎？」，兩個元素內容重疊。理由欄因此看起來有內容，其實沒有新資訊。這是原本的問題，但修訂後重複得更明顯。",
   "suggested_fix_zh": "刪掉這條 justification，或改成引朱注理由，標 layer=tradition_commentary、status=interpretive。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.addressees_zh",
   "problem_type": "layer_mislabel",
   "explanation_zh": "addressees_zh 同時寫了原文層的內容（「原文稱『弟子』對『先生』」）和朱熹的解讀（「先生」為父兄），整個 support 卻只標 tradition_commentary／interpretive。原文層的部分因此被一起標成注疏讀法，兩層混在同一個元素裡。",
   "suggested_fix_zh": "把 addressees 的原文部分（弟子／先生，對子夏之問）和朱注的「父兄」解讀分開記；或在 note 中註明只有「父兄」一義來自朱注。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "title_zh",
   "problem_type": "status_overclaim",
   "explanation_zh": "標題「代勞、奉食不足以稱孝」是斷言式結論。原文只有反問「曾是以為孝乎？」，「未足為孝也」是朱注（int.an0208.zhuxi.main）的話。statement 已改成忠實的反問，標題卻留著朱注式的結論，同一筆主張內部的語氣不一致。標題又沒有標層，讀者會以為這個結論是原文直接說的。",
   "suggested_fix_zh": "標題改成貼近原文的說法，例如「代勞、奉食，這樣就算孝嗎？（反問）」。或在 note 中註明「不足以稱孝」是反問的言外之意，並在詮釋層引朱注「未足為孝也」。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "principle.statement_zh（「弟子（年輕人）」「先生（年長者）」「代勞」）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "statement 標為 primary_text 且 explicit，括號裡的「年輕人」「年長者」卻來自 Legge 譯文（the young、elders），不是原文字面。「代勞」的「代」也是補上去的。原文只說「服其勞」，沒有說替誰的事。「先生」的括號詮釋也和 scope 用的朱熹「父兄」不同。「年長者」比「父兄」寬，同一筆主張裡對「先生」有兩種釋法，沒有說明取捨。",
   "suggested_fix_zh": "statement 保留原文詞「弟子」「先生」，把「年輕人」「年長者」移到 note 並註明出自 Legge 譯文。「代勞」改為「服其勞（承擔辛勞）」。「先生」的兩種釋法（泛指年長者／朱熹的父兄）在 note 裡統一說明。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "principle.support.note_zh",
   "problem_type": "commentary_as_primary",
   "explanation_zh": "note_zh 依朱注（「先生，父兄也」「饌，飲食之也」）判定「先生」為名詞、「饌」為動詞，但這些判斷放在 layer=primary_text、status=explicit 的 support 之下，而 evidence 陣列只有 role=original 的一條，沒有朱注的 commentary 條目。語法判斷靠的是朱熹的訓詁，不是原文本身，卻沒有作為詮釋層元素標出。另外「不是『先給』」這句是在回應前一版的錯誤，把修訂歷史寫進了主張的 note，讀者看不到前一版會不明白。",
   "suggested_fix_zh": "在 evidence 補一條 role=commentary 的朱注引文（饌，飲食之也；先生，父兄也），並在 note 說明語法判斷依朱注。把「不是『先給』」移到 curation_notes_zh，note_zh 只保留正面說明。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.08/original
子夏問孝。子曰：「色難。有事弟子服其勞，有酒食先生饌，曾是以為孝乎？」

### analects.02.08/translation
Chapter VIII. Tsze-hsia asked what filial piety was. The Master said, "The difficulty is with the countenance. If, when their elders have any troublesome affairs, the young take the toil of them, and if, when the young have wine and food, they set them before their elders, is this to be considered filial piety?"

### analects.02.08/commentary
食，音嗣。◯ 色難，謂事親之際，惟色為難也。食，飯也。先生，父兄也。饌，飲食之也。曾，猶嘗也。蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容；故事親之際，惟色為難耳，服勞奉養未足為孝也。舊說，承順父母之色為難，亦通。◯ 程子曰：「告懿子，告眾人者也。告武伯者，以其人多可憂之事。子游能養而或失於敬，子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之，故不同也。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0208.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.08)
舊說，承順父母之色為難，亦通。

### int.an0208.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.08)
故事親之際，惟色為難耳，服勞奉養未足為孝也。
