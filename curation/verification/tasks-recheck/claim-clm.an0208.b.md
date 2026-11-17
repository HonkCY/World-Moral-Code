# Re-check of revised claim: clm.an0208.b

## The REVISED claim
```json
{
 "id": "clm.an0208.b",
 "segment_ids": [
  "analects.02.08"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：難在子女自己的和顏悅色",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0208.zhuxi.main"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹主解（色＝子女之色）"
 },
 "principle": {
  "statement_zh": "「色難」指事親時最難的是「色」；光是代勞、奉養還不足以為孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "commentary",
     "quote": "色難，謂事親之際，惟色為難也。"
    },
    {
     "interpretation_id": "int.an0208.zhuxi.main",
     "quote": "故事親之際，惟色為難耳，服勞奉養未足為孝也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "深愛者必有和氣，有和氣者必有愉色，有愉色者必有婉容——所以這裡的「色」是子女自己的臉色，出自深愛。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容"
     }
    ]
   },
   "kind": "appeal_to_human_nature"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "為人子者；程子認為子夏或許欠缺溫潤之色，所以孔子這樣回答",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "commentary",
     "quote": "子夏能直義而或少溫潤之色"
    },
    {
     "interpretation_id": "int.an0205-08.chengzi",
     "quote": "各因其材之高下，與其所失而告之，故不同也。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0208.a",
  "clm.an0208.c"
 ],
 "known_issues_zh": [],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c2。第二輪（獨立複核後）修訂：原則只寫朱熹的斷語，「深愛→和氣→愉色→婉容」移到理由並補引文；刪去「自然流露」；程子說補上「或」字的保留語氣。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "known_issues_zh / 未收錄的另一讀法",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹注文在主解之後明寫「舊說，承順父母之色為難，亦通」，即色＝父母之色的另一讀法，而且朱熹自己承認它說得通。本主張把整體標為 contested，卻讓 known_issues_zh 留空，也沒有說明爭議的內容。讀者看不出為什麼是 contested，也看不出朱熹本人並未排斥另一讀法。",
  "suggested_fix_zh": "在 known_issues_zh 加一條：朱熹自注「舊說，承順父母之色為難，亦通」，並與對應的舊說主張交叉引用。principle 或 reading 的說明也要標明這是朱熹主解，不是唯一讀法。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.statement_zh（「自然流露」「保持和氣、愉色、婉容」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的唯一引文是「惟色為難耳，服勞奉養未足為孝也」，沒有一個字談到和氣、愉色、婉容，也沒有談到「深愛的自然流露」。朱熹原文的說法是「深愛者必有和氣……必有婉容」，這是一個必然推出的條件句，沒有「自然流露」的說法，也沒有說「最難是保持」這三者。這些字出自 curator 的轉述，卻放在 principle 之下，證據不足以支撐。",
  "suggested_fix_zh": "把 principle 改成貼近原文的說法：「色難」指事親時惟「色」最難，單靠服勞奉養還不夠稱孝。「深愛→和氣→愉色→婉容」放在 justification 裡處理，並刪去「自然流露」，或標為 curator 的概括。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle 的 support.status 與 evidence 的對應",
  "problem_type": "status_overclaim",
  "explanation_zh": "principle 的證據只是朱熹自己下的斷語，朱熹明說了這句話，這一層最多是 explicit，標成 tradition_commentary 是對的。目前的 status 把「朱熹確實這麼說」和「這個讀法在學界有爭議」混成一個 contested。主解的歸屬與爭議程度應分開記，現在 principle 層級的 contested 讓人誤以為朱熹的說法本身不明確。",
  "suggested_fix_zh": "principle 的 support.status 改為 explicit（朱熹確實如此說，層級 tradition_commentary）。讀法的爭議放在 interpretation_status 和 known_issues_zh。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle 遺漏「服勞奉養未足為孝」的對比",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹主解的核心是兩個對比：事親以色為難，服勞奉養未足為孝。這與原文「有事弟子服其勞，有酒食先生饌，曾是以為孝乎」相呼應。principle 與 claimed_consequences（為空）都沒有收這個否定性的結論，只剩下色的心理機制。",
  "suggested_fix_zh": "在 principle 中加入「服勞奉養未足為孝」，或另立一條 claim，並引用 analects.02.08 原文和朱注。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "justifications[0]（kind 與 status）",
  "problem_type": "classification",
  "explanation_zh": "justification 的引文確實出自朱注，原文準確。但 kind 標為 appeal_to_human_nature，而文本談的是孝子內在的深愛如何決定外在容色，屬於內在情感到外在表現的推論，沒有訴諸一般人性。status 標為 interpretive 也偏弱：朱熹明寫了這串必然關係，應是 explicit，只是屬於 commentary 層。",
  "suggested_fix_zh": "把 kind 改成較貼切的類別（例如內在德性決定外在表現），或在 note 說明是 curator 的歸類。status 改為 explicit，layer 維持 tradition_commentary。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "scope.addressees_zh / scope evidence",
  "problem_type": "wrong_scope",
  "explanation_zh": "addressees 寫「為人子者；程子認為這是針對子夏『少溫潤之色』而說」。後半句有朱注中程子的原話為據（子夏能直義而或少溫潤之色），但 scope 的引文只引了「各因其材之高下，與其所失而告之，故不同也」，其中沒有子夏，也沒有「少溫潤之色」。引文與陳述不吻合。另外，這是程子的觀點，不是朱熹主解，卻放進標為「朱熹主解」的 claim 裡，沒有說明歸屬。「為人子者」在這幾份文本中沒有直接說明，是 curator 補上的。",
  "suggested_fix_zh": "把引文改成包含「子夏能直義而或少溫潤之色」的完整句。addressees 明確標示這是程子的說法，由朱熹收入《集注》，並把「為人子者」標為 curator 推斷，或改成「子夏（依程子）」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "scope.support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "scope 說「程子認為這是針對子夏『少溫潤之色』而說」，但所引證據只有 int.an0205-08.chengzi 的「各因其材之高下，與其所失而告之，故不同也」，這句完全沒有提到子夏或「溫潤之色」。具體內容只出現在 analects.02.08/zhuxi-commentary 所引程子語「子夏能直義而或少溫潤之色」，卻沒有被引用。另外原文是「或少」（或許欠缺），記錄中省略了「或」，語氣比原文肯定。",
  "suggested_fix_zh": "在 scope 證據中加上 zhuxi-commentary 的「子夏能直義而或少溫潤之色」，並把敘述改成「程子認為子夏或許欠缺溫潤之色，所以孔子這樣回答」，保留「或」字的保留語氣。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "scope.addressees_zh / conditions_zh",
  "problem_type": "wrong_scope",
  "explanation_zh": "程子的重點是因材施教：同樣問孝，孔子依各人的缺失給出不同回答（2.05–2.08）。這等於把「色難」限定為針對子夏個人缺點的指點，不一定是對所有人的通則。記錄一方面寫對象是泛稱的「為人子者」，一方面又提程子的個別針對說，兩者有張力；conditions_zh 卻是 null，沒有反映這個限定。",
  "suggested_fix_zh": "在 conditions_zh 或 known_issues_zh 註明：依程子，此答是針對子夏「或少溫潤之色」的個別提點，能不能推廣到所有為人子者，屬於詮釋上的延伸。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的核心內容（色指子女自己的和氣、愉色、婉容，而且是深愛的自然流露）靠的是朱注「色難，謂事親之際，惟色為難也」和「蓋孝子之有深愛者，必有和氣……必有婉容」這兩句。現在引的「故事親之際，惟色為難耳，服勞奉養未足為孝也」只能證明「惟色為難」，無法證明「色＝子女之色」，也無法證明「深愛的自然流露」。另外，朱熹把「和氣」放在內、「愉色、婉容」顯於外；principle 把三者並列為「保持」的對象，稍微混淆了朱注的層次。",
  "suggested_fix_zh": "在證據中加上「蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容」，並把敘述改成「難在子女面上的愉色婉容，因為它必須出自深愛與和氣，無法勉強裝出」，以符合朱注由內而外的推論。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "principle.support.status",
  "problem_type": "other",
  "explanation_zh": "在 tradition_commentary 層，朱熹確實明說了這個解讀，就「朱熹如何解」來說屬於 explicit。真正有爭議的是這個解讀和原文的關係，因為朱熹自己也承認舊說「承順父母之色為難，亦通」。把 support.status 標成 contested，混淆了「注疏有沒有這樣說」和「這個讀法在傳統中有沒有爭議」兩件事；後者已經由 interpretation_status: contested 表達。",
  "suggested_fix_zh": "若 support.status 是衡量證據在該層級的支持程度，可改為 explicit（tradition_commentary），爭議留給 interpretation_status 表達；若專案規範要求有歧解就一律標 contested，則可維持，但要在 known_issues_zh 說明理由。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹在同一段注中明說「舊說，承順父母之色為難，亦通」，也就是說他本人承認另一種讀法（色＝父母之色）同樣成立。本記錄是朱熹主解，但 known_issues_zh 是空的，沒有提到朱熹自己對另一讀法的認可，容易讓讀者誤以為朱熹排斥舊說。",
  "suggested_fix_zh": "在 known_issues_zh 加註：朱熹本人以「亦通」接受舊說（承順父母之色為難），並指向對應的另一筆主張（例如 clm.an0208.a）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "justifications[0].support.status",
  "problem_type": "status_underclaim",
  "explanation_zh": "這條理由幾乎逐字取自朱注「蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容」，在 tradition_commentary 層是注家明文，標 interpretive 偏弱。",
  "suggested_fix_zh": "把 status 改為 explicit（layer 維持 tradition_commentary）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 7,
  "element": "principle.statement_zh",
  "problem_type": "other",
  "explanation_zh": "原文和朱注都明確對比「服勞奉養未足為孝也」（原文是「有事弟子服其勞，有酒食先生饌，曾是以為孝乎」），這是本章主張的另一半：光是出力和奉養，還不足以算孝。principle 引了這句當證據，但敘述中沒有表達這層對比。",
  "suggested_fix_zh": "在 statement_zh 補上「僅服勞奉養尚不足為孝」，讓主張和所引證據一致。"
 }
]
```

## Curator's stated resolution
原則只寫朱熹的斷語，「深愛→和氣→愉色→婉容」移到理由並補引文；刪去「自然流露」；程子說補上「或」字的保留語氣。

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
