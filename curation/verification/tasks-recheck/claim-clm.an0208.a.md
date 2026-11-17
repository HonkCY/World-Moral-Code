# Re-check of revised claim: clm.an0208.a

## The REVISED claim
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
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c1 將本條歸為 constitutive_rule（界定什麼算孝）。本知識庫的「構成性規則」保留給「X 算作 Y、否則不成立」的制度性規則，所以改為德性類，並在此註明分類分歧。第二輪（獨立複核後）修訂：改正「先生饌」的語法（原誤作「先給長輩吃」）。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle / justifications（遺漏「色難」）",
  "problem_type": "missing_reading",
  "explanation_zh": "原文答「孝」的第一句是「色難」，後面的服勞、饌食是用來襯托的反問。紀錄只收了否定面（服勞、供食不足為孝），完全沒有收「色難」，也沒有收朱熹對它的解釋（深愛→和氣→愉色→婉容，所以事親難在色）。朱熹又說「舊說，承順父母之色為難，亦通」，也就是「色難」有兩種讀法，這些來源裡都有，紀錄沒有收。結果是這筆主張只剩一半的教導，也看不出對孝的正面標準是什麼。",
  "suggested_fix_zh": "另立一筆主張記「色難」。朱熹讀作「事親時難在臉色和氣」，舊說讀作「難在承順父母之色」，兩者分開記，後者可標為 contested 或 interpretive。本筆在 known_issues 註明「正面標準『色難』另見 clm.an0208.b」之類的連結。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "justifications[0]（以反問否定）",
  "problem_type": "other",
  "explanation_zh": "這條「justification」只是把原句的修辭形式（反問）再說一遍，並沒有提供否定「服勞、供食即孝」的理由。文本裡真正有理由內容的，是朱熹注的「孝子之有深愛者，必有和氣……服勞奉養未足為孝也」。把修辭形式當成理由，會讓人以為原文已經給了論證，實際上原文沒有給。",
  "suggested_fix_zh": "把 justifications 改為空陣列，或把這條改標為修辭說明而不是理由。若要記理由，另用 tradition_commentary 層引朱熹的「深愛—和氣—愉色」一段，並標為 interpretive。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle.statement_zh（「只」「還不能算」）",
  "problem_type": "wrong_scope",
  "explanation_zh": "原文是反問「曾是以為孝乎」，語氣是質疑「這樣就算孝嗎」。紀錄寫成「只替長輩代勞……還不能算是孝」，加了「只」，並把它定成「不足」這種斷言。「未足為孝」是朱熹注的說法，不是原文字面。另外「長輩」是把「先生」釋為長輩，也接近譯文的 elders。把這句標為 explicit、primary_text 稍微偏強，因為其中夾了「只」「不足」的詮釋成分。",
  "suggested_fix_zh": "可以保留 explicit，但把陳述改貼近原文，例如「僅替長輩服勞、先供酒食，這樣就稱得上孝嗎？（反問，意指不算）」。或者把「不足以」這一層標為 interpretive，並註明來自朱熹「未足為孝」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "scope.addressees_zh / reading.basis",
  "problem_type": "other",
  "explanation_zh": "scope 的 addressees 只寫了「弟子」對「先生」，沒有寫實際的提問對象是子夏（「子夏問孝」）。另外 reading.basis 標為 primary_text，但 scope 用的是朱熹注，同一筆主張裡混了兩個層，interpretation_ids 又是空的。這不算錯，但追溯起來不夠清楚。",
  "suggested_fix_zh": "在 addressees_zh 補上「對子夏的回答」。scope 的朱熹注可以另列為 interpretation，或在 known_issues 註明 scope 取自 Zhu Xi。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "原文「有酒食先生饌」中「先生」是名詞（朱注：「先生，父兄也」；譯文：set them before their elders），「饌」是動詞（朱注：「饌，飲食之也」）。主張寫成「有酒食先給長輩吃」，同時保留「先」（優先）和「長輩」，等於把「先生」拆開又重複使用，多出一個「優先、先給」的意思。原文、朱注和譯文都沒有這個意思。",
  "suggested_fix_zh": "改成「有酒食，奉給長輩（先生）享用」，拿掉「先給」的優先意味。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle（整體）/ 遺漏「色難」",
  "problem_type": "missing_reading",
  "explanation_zh": "孔子對子夏「問孝」的正面回答是「色難」，服勞、供食的反問只是陪襯。朱注明說「故事親之際，惟色為難耳，服勞奉養未足為孝也」，代勞、供食之所以不夠，原因就在「色難」。本主張只記錄否定的一半，沒有提到正面的核心；若沒有另立主張處理「色難」，讀者會誤以為本章只在否定服勞、供食。",
  "suggested_fix_zh": "若已有另一筆主張（如 clm.an0208.b）處理「色難」，就在本主張中交叉引用；若沒有，就在 principle 或 justifications 補上「色難」，並引原文「色難」為證。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "「色難」的兩種讀法",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹本人列出兩種讀法：（1）人子自己的愉色、婉容難以做到（「孝子之有深愛者，必有和氣……必有愉色」）；（2）舊說「承順父母之色為難，亦通」。這是注疏明列的解讀分歧，屬於 contested 或 interpretive，不能當成 explicit。本主張完全沒有記錄這個分歧。",
  "suggested_fix_zh": "處理「色難」時分立兩種讀法，標 layer=tradition_commentary、status=contested（或 interpretive），兩種讀法都引朱注原文為證。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "justifications[0]",
  "problem_type": "other",
  "explanation_zh": "「以反問否定『服勞、供食即孝』」描述的是修辭形式，不是理由。文本本身沒有說明為什麼服勞、供食不足以稱孝；朱注給的理由是「惟色為難」，孝要有出於深愛的和氣、愉色。把反問句記成 justification（kind=rhetorical_question），會讓理由欄看起來有內容，其實空缺。",
  "suggested_fix_zh": "把反問句改記在 principle 的證據或表述方式中。justifications 另記朱注的理由：「服勞奉養未足為孝，因事親惟色為難」，標 layer=tradition_commentary、status=interpretive。若只依原文，可標「原文未明言理由」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope",
  "problem_type": "wrong_scope",
  "explanation_zh": "同一段注疏所引程子說：「子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之。」依這個傳統解讀，本章是針對子夏個人的缺點說的（因材施教），不一定是普遍定義。scope 只記錄「弟子／先生＝父兄」，漏掉注疏明說的「針對發問者」這一限定。",
  "suggested_fix_zh": "在 scope.conditions_zh 補上：「程子認為此答是針對子夏少溫潤之色而發（因材施教）」，標 layer=tradition_commentary、status=interpretive，引程子原文。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "依目前的寫法，主張的內容是「服勞、供食不構成孝」，屬於界定孝成立條件的否定性陳述，比較接近構成性規則。若補入「色難」（愉色、婉容是內在深愛的外顯），才比較接近德性或品格。分類是否站得住，要看是否補入「色難」；known_issues 已提到這個分歧，但沒有說明這層關聯。",
  "suggested_fix_zh": "在 known_issues 註明：只保留否定半句時偏構成性規則；併入「色難」後偏德性類。依最後的主張範圍決定分類。"
 }
]
```

## Curator's stated resolution
改正「先生饌」的語法（原誤作「先給長輩吃」）。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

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
