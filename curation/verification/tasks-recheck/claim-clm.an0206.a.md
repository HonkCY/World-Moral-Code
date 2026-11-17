# Re-check of revised claim: clm.an0206.a

## The REVISED claim
```json
{
 "id": "clm.an0206.a",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹主解：體會父母憂子之疾而謹慎守身",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.zhuxi.main"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹主解（讀法甲）"
 },
 "principle": {
  "statement_zh": "「其」指子女：父母愛子無所不至，常擔心子女生病；子女體會這份心、以父母之心為心，就會謹慎保全自身。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.zhuxi.main",
     "quote": "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "父母愛子之心無所不至，常擔心子女生病。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0206.zhuxi.main",
      "quote": "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。"
     }
    ]
   },
   "kind": "appeal_to_human_nature"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "為人子者（朱熹語「人子」）；原文是對孟武伯之問的回答",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.zhuxi.main",
     "quote": "人子體此"
    },
    {
     "segment_id": "analects.02.06",
     "role": "original",
     "quote": "孟武伯問孝。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.b",
  "clm.an0206.c"
 ],
 "known_issues_zh": [
  "朱熹在同段並列「舊說」並評為「亦通」，所以整筆的詮釋狀態標為存在爭議；元素層的「需詮釋」只表示這是朱熹對經文的讀法。"
 ],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c2 基本照收。第二輪（獨立複核後）修訂：「最擔心」改為「常擔心」（排序意味屬舊說）；適用範圍改引朱注「人子」與原文問者。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.support.evidence",
  "problem_type": "unsupported_statement",
  "explanation_zh": "scope 的 addressees_zh 主張「為人子者（朱熹語『人子』）；原文只是對孟武伯的回答」。但佐證引文用的是 int.an0205-08.chengzi：「各因其材之高下，與其所失而告之，故不同也。」這句講的是孔子因材施教，並不是針對 02.06，也沒有說這章的對象是「人子」。「人子」一詞實際出自朱熹注（analects.02.06/zhuxi-commentary：「人子體此」）。「原文只是對孟武伯的回答」則出自原文「孟武伯問孝」。引文與所述內容對不上。",
  "suggested_fix_zh": "addressees 的證據改引朱熹注「人子體此」，並加原文「孟武伯問孝。子曰」。因材施教那句可以拿掉，或另立一個 curator／tradition_commentary 層的說明，講清楚它只是提供背景，不是這個 scope 的直接證據。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "known_issues_zh / interpretation_status",
  "problem_type": "missing_reading",
  "explanation_zh": "主張標為 contested，但 known_issues_zh 是空的，沒有說明爭議在哪裡。提供的材料裡至少有兩個對立讀法。一是朱熹自己列出的「舊說」：子女能讓父母不為自己陷於不義而憂，只為疾病而憂，才算孝，朱熹說「亦通」。二是馬融：「言孝子不妄為非，唯疾病然後使父母憂」。這兩說都把「其」讀成子女，並把「憂」解成子女不作惡，與朱熹主解「體父母憂疾之心而謹身」並不相同。主張沒有記下這些，也沒有記下朱熹本人認為舊說可通。",
  "suggested_fix_zh": "在 known_issues_zh 補上：朱熹自己也列出舊說並說「亦通」；馬融讀法（int.an0206.marong）與主解的差別；並指出是否另有獨立的 claim 承載這些讀法。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle.support.evidence",
  "problem_type": "other",
  "explanation_zh": "principle 的 statement 有三個部分：「其」指子女、子女體會後謹慎守身、「這可以算是孝」。引用的 int.an0206.zhuxi.main 只涵蓋前兩個部分的後半。它在「自不容於不謹矣」處截斷，沒有包含朱熹原注的「豈不可以為孝乎」，所以「算是孝」這一點在所引片段裡沒有證據。「其」指子女也只是從上下文推出，朱熹沒有明說。",
  "suggested_fix_zh": "在 evidence 補上 analects.02.06/zhuxi-commentary 的「豈不可以為孝乎」。對「其＝子女」另加一則標為 model_inference 或 curator 的說明，或註明這是由注文推得。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.support.status vs justifications[0].support.status",
  "problem_type": "classification",
  "explanation_zh": "principle 的 status 是 contested，justification 是 interpretive，兩者都引用同一位注家、同一段注文。若 contested 指的是整體解讀有爭議，principle 與 interpretation_status 重複。若 contested 只是指這是眾說之一，用 interpretive 比較合適。目前看不出 contested 與 interpretive 的區分標準。",
  "suggested_fix_zh": "統一 status 的語義。如果爭議由 known_issues_zh 具體說明，principle 可用 interpretive，由 interpretation_status 表達 contested；或者在 known_issues_zh 裡寫清楚為什麼這裡是 contested。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "assumptions / claimed_consequences",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹的推論有一個前提：子女必須「以父母之心為心」，也就是能設身處地，才會謹慎守身。這個前提在 assumptions 裡是空的。claimed_consequences 也是空的，但「自不容於不謹矣」其實是一個推出的結果，只塞在 principle 裡。這只是結構上的遺漏，不算曲解。",
  "suggested_fix_zh": "可以把「子女能以父母之心為心」記為朱熹注內含的前提（tradition_commentary，interpretive）。「守身謹慎」則可列為 claimed_consequence，或在 principle 裡說明它已涵蓋。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh（「其」指子女）",
  "problem_type": "other",
  "explanation_zh": "主張把「「其」指子女」放在開頭，看起來像是朱熹讀法和其他讀法的分界。但在提供的材料裡，朱熹所引的舊說（「獨以其疾為憂」）和馬融（「唯疾病然後使父母憂」）也都把「其疾」理解成子女的疾病。各讀法真正的分歧在於「孝」落在哪裡：朱熹認為子女體會父母的憂心而謹慎守身；舊說和馬融認為子女不做壞事，讓父母只剩疾病可擔心。所以「其指子女」不是這個讀法特有、也不是有爭議的地方，把它當成讀法的核心標記會誤導讀者，以為爭議出在代詞指誰。",
  "suggested_fix_zh": "把讀法特徵改成「孝在於子女以父母之心為心、謹慎守身」。「其指子女」可以刪掉，或註明這是各家共同的理解，不是朱熹獨有的判斷。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh（「最擔心」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "朱熹原話是「惟恐其有疾病，常以為憂」，意思是深怕、常常擔心，沒有說疾病是父母「最」擔心的事。用「唯」來排序（只擔心疾病、不擔心別的），其實是舊說「獨以其疾為憂」的讀法。主張寫「最擔心」，把舊說的排序意味混進了朱熹的讀法。",
  "suggested_fix_zh": "改成「父母愛子無所不至，常擔心子女生病」，不要用「最」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.evidence",
  "problem_type": "other",
  "explanation_zh": "主張的結論「這可以算是孝」，對應的是朱熹的「豈不可以為孝乎」。但引用的 int.an0206.zhuxi.main 摘錄到「自不容於不謹矣」就結束了，沒有包含這一句。這句只出現在 analects.02.06/zhuxi-commentary。所以主張中「算是孝」這一部分，所列的證據並沒有涵蓋。",
  "suggested_fix_zh": "在證據中加上 analects.02.06/zhuxi-commentary 的「豈不可以為孝乎」，或把 int 摘錄延長到這一句。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "scope.support.evidence（程子語）",
  "problem_type": "wrong_scope",
  "explanation_zh": "scope 的主體是「為人子者」，但唯一的證據是程子對 2.5–2.8 的總評「各因其材之高下，與其所失而告之」。這句話只能支持「原文是針對孟武伯個人的回答」，不能支持把對象推廣到一般「人子」。它甚至是反方向的：程子表示孔子是依問者個人的缺失來回答，代表答案可能只適用於孟武伯。「人子」這個範圍的依據其實是朱熹的「人子體此」，卻沒有列出來。另外，「原文只是對孟武伯的回答」可以直接從原文「孟武伯問孝」看出，層級應該是 primary_text，現在一律標成 tradition_commentary。",
  "suggested_fix_zh": "為「為人子者」補上朱熹「人子體此」作為證據（tradition_commentary）。「對孟武伯的回答」改用原文作證據（primary_text）。程子語另外記成一個限定條件：孔子依問者個人情況作答，原文能不能推廣到所有人子並不確定。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹本人在注中列出舊說（「人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝」），還判定「亦通」，馬融也持類似讀法。程子更指出孔子依問者的缺失作答，這和朱熹把答案普遍化成「人子」守身之道之間有張力。這些都直接出現在提供的材料裡，known_issues_zh 卻是空的。只有 status 標 contested，看不出爭議的內容，也看不出朱熹自己承認另一種讀法也講得通。",
  "suggested_fix_zh": "在 known_issues_zh 註明：一、朱熹自己承認舊說「亦通」，另一種讀法應該另立主張（例如 clm.an0206.b）；二、程子「因材告之」的說法，讓這段話能不能推廣到所有人仍有疑問。"
 }
]
```

## Curator's stated resolution
「最擔心」改為「常擔心」（排序意味屬舊說）；適用範圍改引朱注「人子」與原文問者。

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
