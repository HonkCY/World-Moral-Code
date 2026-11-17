# Re-check of revised claim: clm.an0207.a

## The REVISED claim
```json
{
 "id": "clm.an0207.a",
 "segment_ids": [
  "analects.02.07"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "孝不止於能養，必須有敬",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "今之孝者，是謂能養。"
    },
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "不敬，何以別乎？"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "犬馬也有「養」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "至於犬馬，皆能有養"
     }
    ],
    "note_zh": "「養」的方向（犬馬被人養，還是犬馬養人）原文沒有決定，所以這個比喻怎麼支持「必須有敬」，依讀法而不同（見下兩條）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.zhuxi",
      "quote": "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法乙（包咸第一說）：犬守禦、馬代勞，都是在「養人」。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "犬以守禦馬以代勞皆養人者"
     }
    ],
    "note_zh": "包咸此說只解釋了犬馬養人；由此推出「子女只供養而不敬，與犬馬無別」，是整理者依原文「不敬，何以別乎」補上的推論。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "Legge 英譯採與讀法乙相同的方向：犬馬也能做某種「供養」。",
   "support": {
    "status": "contested",
    "layer": "translation",
    "evidence": [
     {
      "interpretation_id": "int.an0207.legge",
      "quote": "dogs and horses likewise are able to do something in the way of support"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "不敬，何以別乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子游（問者）；孝的對象（父母）原文未寫出",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0207.hushi",
     "quote": "世俗事親，能養足矣。"
    },
    {
     "interpretation_id": "int.an0207.hushi",
     "quote": "子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。"
    }
   ],
   "note_zh": "胡氏把「能養就夠了」看成世俗的一般毛病，並說孔子是怕子游愛多於敬而特別提醒（子游未必已如此）。這段話是否是對所有人的普遍要求，原文與胡氏都沒有直說。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "邢昺疏明說此譬「其說有二」（int.an0207.xingbing）。〔整理者判斷〕兩說結論相同（孝必須敬），只是理由的結構不同。",
  "reading.basis 標「依原文」只描述規範原則；理由與適用範圍另引注疏，各自標了層級。"
 ],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "主體採候選 c1，但修正它的一個錯誤：c1 把「犬馬也能得到『養』」標成原文明確，等於把朱熹的讀法當成原文。見 fail.extract.an0207。第二輪（獨立複核後）修訂：把原文明確的部分（犬馬皆能有養）和方向未定的部分拆開；包咸說縮到他實際說的內容；Legge 英譯另立一條譯文層理由；胡氏的意思改為貼近原文，不再寫成「未必普遍」。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "scope.support.note_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "note 說胡氏認為此章「未必是對所有人的普遍要求」，但胡氏原文沒有這個意思。胡氏先說「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也」，把問題放在世俗的一般情況；接著說「子游聖門高弟，未必至此」，只表示孔子是借這個普遍問題來提醒子游。「不是普遍要求」是策展人的推論，卻寫成胡氏的看法。另外只摘錄「聖人直恐其愛踰於敬」一句，略去了「子游……未必至此」和「世俗事親」兩段，讀者會誤會胡氏的立場。",
  "suggested_fix_zh": "改成：「胡氏認為孔子說這話是怕子游愛多於敬，所以特別提醒他（並說子游未必已經如此）；胡氏同時把『能養就夠了』看成世俗的一般毛病。」如果要保留「未必是普遍要求」，應該另外標為 curator 或 model_inference 層。證據可以補上 zhuxi-commentary 中胡氏的完整段落。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "justifications[2]（讀法乙，包咸）",
  "problem_type": "missing_reading",
  "explanation_zh": "包咸注其實並列兩說：「犬以守禦馬以代勞皆養人者」是第一說；「一曰人之所養乃至於犬馬不敬則無以别」是第二說，方向和朱熹相同（人養犬馬）。主張只把包咸列為讀法乙的出處，讀法甲只列朱熹，沒有提到朱熹的讀法在包咸注裡早就以「一曰」的形式出現。這會讓人以為兩說分屬漢、宋兩代。",
  "suggested_fix_zh": "讀法甲的證據加上 int.an0207.baoxian 的「一曰人之所養乃至於犬馬不敬則無以别」，並註明包咸已並存兩說，朱熹採用其中的第二說。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications[2].statement_zh（Legge 英譯同方向；子女不敬與犬馬無別）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "敘述裡提到「Legge 英譯同方向」，但證據只有包咸注，沒有引 translation 層。Legge 的譯文「dogs and horses likewise are able to do something in the way of support」確實可以支持這個方向，只是沒有列為證據，層級也混在 tradition_commentary 裡。另外，「子女只供養而不敬，和犬馬沒有分別」這個結論不在所引的包咸第一說原句中（「不敬則無以别」屬於「一曰」那一說），是把原文的反問套到第一說上的推論。",
  "suggested_fix_zh": "另外加一條 layer 為 translation 的證據，引 Legge 原句。把讀法乙的結論改寫成依據原文「不敬，何以別乎」的推論，或在 note 中說明包咸第一說本身只解釋了犬馬養人。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "known_issues_zh（邢昺）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "可以引用的邢昺疏只有「此爲不敬之人作譬也其說有二」。後面「兩說結論相同（孝必須敬），只是理由的結構不同」是策展人的判斷，不是邢昺明白說的話，但句子的寫法容易被讀成邢疏的內容。",
  "suggested_fix_zh": "改成：「邢昺疏明說此譬『其說有二』（int.an0207.xingbing）。〔策展人判斷：〕兩說結論相同，只是理由的結構不同。」"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "assumptions / claimed_consequences（胡氏）",
  "problem_type": "missing_reading",
  "explanation_zh": "胡氏注提出一個因果前提：「狎恩恃愛，而不知其漸流於不敬，則非小失也」，也就是親近、恃愛會逐漸變成不敬。這是注疏層提供的前提，也是後果。主張的 assumptions 和 claimed_consequences 都是空的，漏了這個讀法。",
  "suggested_fix_zh": "在 assumptions（或 claimed_consequences）加一條，layer 為 tradition_commentary，status 為 interpretive，引胡氏「狎恩恃愛，而不知其漸流於不敬，則非小失也」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "justifications[3]（反問「不敬，何以別乎？」）",
  "problem_type": "classification",
  "explanation_zh": "這條和 principle 引的是同一句原文，內容也重複。反問是表達原則的語氣形式，本身不是另一個理由，列為 justification 有點重複計算。另外，「區分孝與一般供養」中，和什麼「別」本來就取決於犬馬比喻怎麼讀（與養犬馬別，或與犬馬之養別），「一般供養」把這個分歧抹平了。",
  "suggested_fix_zh": "可以刪掉這條，或併入 principle。若保留，note 中應說明「別」的比較對象隨讀法甲、乙而不同。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "justifications[2]（讀法乙，包咸第一說；Legge 英譯同方向）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "證據只引了包咸「犬以守禦馬以代勞皆養人者」，這句只說犬馬是在「養人」。陳述裡的後半「子女只供養而不敬，和犬馬沒有分別」不在包咸這段引文裡，是策展者往下推出來的結論，卻放在 tradition_commentary 層。另外「Legge 英譯同方向」沒有任何證據條目支撐，Legge 屬 translation 層，也沒有標示層級。Legge 的 \"dogs and horses likewise are able to do something in the way of support\" 大致可讀成犬馬在供養，但譯文本身較含糊。",
  "suggested_fix_zh": "把陳述縮到包咸引文實際說的內容（犬馬是在養人）。「不敬則與犬馬無別」的結論要標成策展者推論，或另用邢昺、其他注疏來支撐。「Legge 同方向」改成單獨一筆 translation 層證據，並引 analects.02.07/translation，或乾脆刪掉。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "justifications（讀法甲與讀法乙的對應）／known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "int.an0207.baoxian 的原文有兩段：先是「犬以守禦馬以代勞皆養人者」，再是「一曰人之所養乃至於犬馬不敬則無以别」。包咸的「一曰」方向和朱熹相同，都是人養犬馬。claim 只收了包咸第一說，把朱熹當成另一方向的代表，漏掉包咸自己的第二說。邢昺「其說有二」最自然的對應，就是包咸這兩說（朱熹是邢昺之後的人），但 known_issues 把這句話掛在朱熹與包咸第一說的對照上，容易讓人誤會。",
  "suggested_fix_zh": "明講包咸本身就列兩說，一曰（人養犬馬）與朱熹同向，並補上這段證據。known_issues 要說明邢昺的「二說」指的是包咸這兩說，朱熹是後來的同向解釋。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "known_issues_zh（兩說結論相同）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "邢昺疏的引文只有「此爲不敬之人作譬也其說有二」，沒有說兩說結論相同。「結論相同（孝必須敬）」是策展者自己的判斷。包咸第一說的引文也沒出現「不敬」，這個判斷在第一說上缺乏直接文本支撐。",
  "suggested_fix_zh": "把「兩說結論相同」標示成策展者判斷（curator layer）或模型推論。或者改成只引邢昺原話，只說他指出有兩說。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "scope（addressees_zh 與 note_zh）",
  "problem_type": "wrong_scope",
  "explanation_zh": "scope 的唯一證據是胡氏「聖人直恐其愛踰於敬，故以是深警發之也」。這句只支持「是針對子游的警示」，不支持「對象是父母」，後者應引朱熹「若能養其親」。note 說「未必是對所有人的普遍要求」也過頭了。胡氏前文「世俗事親，能養足矣……則非小失也」是在批評一般世俗，並非只針對子游。「子游未必至此」說的是子游未必真犯此病，不是說這句話不普遍。",
  "suggested_fix_zh": "把「對象是父母」另用朱熹「養其親」作證據。note_zh 改成：胡氏認為子游未必真有此失，孔子是預防性的深警，而且胡氏同時指出世俗普遍有此弊。刪掉或弱化「未必是普遍要求」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "reading（basis / interpretation_ids）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "reading.basis 寫 primary_text、interpretation_ids 為空，但 claim 的三個 justification 和 scope 都用了 int.* 注疏。整體的 reading 資訊與實際使用的來源不一致。principle 本身以原文為依據是可以的。",
  "suggested_fix_zh": "在 interpretation_ids 列出 zhuxi、baoxian、xingbing、hushi，或說明 basis 只管 principle，其他條目另有層級標示。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "justifications[0]（犬馬的比喻）",
  "problem_type": "status_overclaim",
  "explanation_zh": "這一條同時包含明確的部分（原文「皆能有養」，犬馬也有養）和有爭議的部分（主詞是誰）。整條標 contested 且 layer 為 primary_text，會讓人以為原文本身有爭議。其中的推論「所以光是能養不足以構成孝」又是策展者的推論。",
  "suggested_fix_zh": "拆成兩條：原文「犬馬皆能有養」標 explicit；「養的方向」標 contested，並指向注疏。「所以」的推論要標示出來。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 7,
  "element": "justifications[3] 與 principle 的證據重複",
  "problem_type": "other",
  "explanation_zh": "justification 的證據「不敬，何以別乎？」和 principle 的證據是同一句，等於用結論自己證明自己，並沒有提供獨立的理由。另外原文「今之孝者」有今昔對比，principle 沒有交代這是針對「今」之孝的批評。",
  "suggested_fix_zh": "把這條標成對 principle 修辭手法的說明，不要當成獨立的 justification。或者補充「今之孝者」的對比。另外，是否仍用 explicit，可考慮改成「explicit（修辭問句的字面含義）」並註明這是反問句的隱含結論。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 8,
  "element": "justifications（遺漏的注疏資訊）",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹注說「甚言不敬之罪，所以深警之也」，指這個比喻是誇張的警告。邢昺說「此爲不敬之人作譬也」，指比喻是對不敬之人說的。這兩點都是來源明確提供的，claim 都沒有收。",
  "suggested_fix_zh": "在 justifications 或 scope 補上這兩項，標為 tradition_commentary 層。"
 }
]
```

## Curator's stated resolution
把原文明確的部分（犬馬皆能有養）和方向未定的部分拆開；包咸說縮到他實際說的內容；Legge 英譯另立一條譯文層理由；胡氏的意思改為貼近原文，不再寫成「未必普遍」。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### analects.02.07/commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0207.baoxian  (interpreter: 包咸（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
犬以守禦馬以代勞皆養人者一曰人之所養乃至於犬馬不敬則無以别

### int.an0207.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.07)
世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0207.legge  (interpreter: James Legge（1815–1897）; community: ic-legge-sinology; location: analects.02.07)
But dogs and horses likewise are able to do something in the way of support

### int.an0207.xingbing  (interpreter: 邢昺（932–1010）; community: ic-xingbing-shu; location: ws-lunyu-zhushu-2)
此爲不敬之人作譬也其說有二

### int.an0207.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.07)
犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。
