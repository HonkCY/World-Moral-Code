# Re-check of revised claim: clm.an0206.c

## The REVISED claim
```json
{
 "id": "clm.an0206.c",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說（讀法乙）"
 },
 "principle": {
  "statement_zh": "子女能使父母不必擔心他陷於不義，只擔心他生病，才可說是孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
    }
   ]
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
  "clm.an0206.a",
  "clm.an0206.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹以前的未具名讀法，朱熹只是記錄者，並評為「亦通」。詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。",
  "內容與馬融注（clm.an0206.b）幾乎相同；兩者分屬不同的傳述，保留為各自獨立的紀錄、互不覆寫。",
  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"
 ],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "由候選 c3 拆出（見 clm.an0206.b）。第二輪（獨立複核後）修訂：類型由行為禁止改為德性／態度（這是「怎樣才可謂孝」的判準，不是禁令）；陳述改為貼近舊說原句。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "principle 的內容是「怎樣才算孝」的定義或標準：使父母不憂其陷於不義，只憂其疾。它沒有明確禁止任何行為。標成 action_prohibition 是把「不陷於不義」這個隱含意涵當成禁令。原文與注疏都沒有寫出「不得做某事」的句式。",
  "suggested_fix_zh": "改成較貼近內容的類型，例如 definition、virtue_standard 或 filial_ideal。若 schema 沒有這類選項，就在 known_issues_zh 註明這是由定義反推出的行為約束。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "statement_zh 末句寫「朱熹記此說並評『亦通』」。evidence 引的 quote 只到「乃可謂孝」，沒有「亦通」二字。這個「朱熹評價」是由 zhuxi-commentary 與 int.an0206.jiushuo 的結尾支撐的，quote 沒有涵蓋。statement 同時放了舊說內容和朱熹的評價，卻只引了其中一半。",
  "suggested_fix_zh": "把「亦通」補進 quote，或把朱熹的評價拆到 reading 說明或 known_issues_zh。也可以另加一筆引 analects.02.06/zhuxi-commentary 的 evidence。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "support.status / interpretation_status",
  "problem_type": "status_overclaim",
  "explanation_zh": "兩處都標 contested，但提供的材料裡，這個讀法沒有被誰反對或爭論。朱熹說它「亦通」，是承認它可行，並不是否定它。材料呈現的是並存的多種讀法：朱熹正文主說是「守身不謹」，另有舊說，馬融注也近似舊說。這比較像 interpretive，而不是有人爭議的 contested。此外 known_issues_zh 為空，沒有說明爭議在哪裡，標籤與說明不一致。",
  "suggested_fix_zh": "改標 interpretive，並在 known_issues_zh 說明：此讀法在原文之外加入「不義」，朱熹以「亦通」接受它，但不作為正解。若堅持 contested，就要寫明爭議對象與依據。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle / reading.interpretation_ids",
  "problem_type": "missing_reading",
  "explanation_zh": "int.an0206.marong「言孝子不妄爲非唯疾病然後使父母憂」與舊說結構相同：不妄為非，只有疾病才使父母憂。它是這個讀法更早、更有名的同類注疏。claim 只引了朱熹轉述的無名舊說，沒有引馬融注，也沒有說明兩者相近。這樣讀者看不出這個讀法有更早的實名來源。",
  "suggested_fix_zh": "把 int.an0206.marong 加入 interpretation_ids 或 evidence，並註明它與舊說同構。若馬融注另有獨立 claim，至少在 known_issues_zh 交叉指出。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "principle.statement_zh",
  "problem_type": "other",
  "explanation_zh": "「子女的作為好到……」是意譯，把「能使父母不以其陷於不義為憂」改寫成「作為好到不必擔心」。原句的重點是子女要使父母放心，同時也暗示父母憂慮的主題轉移了，改寫略微淡化了這層意思。另外，原文《論語》「父母唯其疾之憂」中沒有「不義」，是舊說把它補進去的。claim 沒有說明這一點，讀者可能以為原文本身就有此意。",
  "suggested_fix_zh": "在 known_issues_zh 或 label 說明「不義」是舊說對經文所作的補充詮釋，不在 analects.02.06/original 中。statement 盡量貼近 quote 的措辭。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "reading / principle.support.evidence（漏列 int.an0206.marong）",
  "problem_type": "missing_reading",
  "explanation_zh": "所附材料中，馬融注「言孝子不妄爲非，唯疾病然後使父母憂」和朱熹轉述的「舊說」（人子能使父母不以其陷於不義為憂，而獨以其疾為憂）在內容上幾乎相同：都把「其」讀作子女，都認為子女品行端正，父母只剩為子女生病擔憂。主張只引用了 int.an0206.jiushuo，並強調這是「未具名」的前人說法，卻沒有把材料裡明確存在、而且同屬這一讀法的馬融注連結進來。讀者因此會以為這個讀法只見於朱熹的轉述。",
  "suggested_fix_zh": "在 interpretation_ids 與 evidence 中加入 int.an0206.marong，並附註說明：舊說與馬融注同屬一個讀法（是否就是指馬融，材料無法證實，可以寫「內容一致」，不要直接寫成同一人）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "reading.community = ic-zhuxi-jizhu",
  "problem_type": "wrong_scope",
  "explanation_zh": "朱熹自己採取的是另一種讀法（父母愛子，惟恐其有疾病；人子體此而謹守其身）。對「舊說」，他只是轉述，並評為「亦通」。把這個讀法歸給「朱熹集注」詮釋社群，會讓人以為這是朱熹一系的主張。其實從材料看，這是朱熹以前的舊注讀法（和馬融注一致），朱熹只是記錄者，而且把它放在次要的位置。",
  "suggested_fix_zh": "把 community 改成代表古注、舊注的群體（例如馬融或漢魏古注），或者另外加欄位，標明「朱熹轉述、評為亦通，非其主讀」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "claim_type = action_prohibition",
  "problem_type": "classification",
  "explanation_zh": "舊說的原句是「人子能使父母不以其陷於不義為憂……乃可謂孝」。這是在正面界定什麼樣的狀態「可謂孝」，是一種理想或判準，不是禁止某個具體行為的規範。標題「不憂其陷於不義」說的也是父母的心理狀態，不是禁令。歸類為 action_prohibition，會把一個成就性的孝的定義硬讀成禁止條款。",
  "suggested_fix_zh": "改成表示德性界定、理想狀態的類型（例如 virtue_definition 或 ideal），或者在 known_issues_zh 說明「禁止陷於不義」只是由這個界定推出的含意，原文並沒有用禁止句式。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "principle.support.status = contested（layer = tradition_commentary）",
  "problem_type": "other",
  "explanation_zh": "在 tradition_commentary 這一層，舊說原文明確寫出了「只以其疾為憂，乃可謂孝」，所以引文和陳述的對應是 explicit。「有爭議」說的是這個讀法能不能代表《論語》原文的意思，這一點已經由 interpretation_status = contested 表達。support.status 再標 contested，會把「注疏是否這樣說」和「原文是否這樣說」兩件事混在一起。至於這算不算錯，要看專案 schema 怎麼約定 support.status 的語意。",
  "suggested_fix_zh": "如果 support.status 衡量的是「證據對陳述的支持程度（在所標層級）」，就改成 explicit，爭議只留在 interpretation_status；如果專案約定 status 反映的是對原文的詮釋地位，就維持現狀，但在 note_zh 註明。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope.addressees_zh = null，note「原文未說明」",
  "problem_type": "status_underclaim",
  "explanation_zh": "在這個主張採用的讀法裡，舊說明確以「人子」為主體（人子能使父母……）。原文也交代了這是孔子回答孟武伯的問孝，朱注還說明了武伯的身分（懿子之子，名彘）。寫成「原文未說明」、狀態 undetermined，低估了材料能提供的資訊：對象至少在注疏層是明確的「人子」。",
  "suggested_fix_zh": "把 addressees_zh 填成「人子（為人子女者）」，layer 標 tradition_commentary，status 標 explicit。另外可以附註：原文的情境是答孟武伯問，是否泛指所有人子，屬於詮釋問題。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "principle.support.evidence.quote",
  "problem_type": "other",
  "explanation_zh": "陳述中寫了「朱熹記此說並評『亦通』」，但 evidence 引文只截到「乃可謂孝。」，沒有收入「亦通」二字。陳述的後半句因此在證據欄裡找不到對應的出處。",
  "suggested_fix_zh": "引文延伸到「……乃可謂孝。亦通。」，或者另外加一條 evidence，引用 zhuxi-commentary 的「亦通」。"
 }
]
```

## Curator's stated resolution
類型由行為禁止改為德性／態度（這是「怎樣才可謂孝」的判準，不是禁令）；陳述改為貼近舊說原句。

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
