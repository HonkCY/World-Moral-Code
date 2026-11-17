# Re-check of revised claim: clm.an0205.a

## The REVISED claim
```json
{
 "id": "clm.an0205.a",
 "segment_ids": [
  "analects.02.05"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "孝＝生事、死葬、祭皆以禮",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "孝就是「無違」；孔子向樊遲說明：生時依禮事奉，死後依禮安葬、依禮祭祀。（「事、葬、祭」的對象原文省略，依問孝的語境指父母。）",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "子曰：「無違。」"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    },
    {
     "segment_id": "analects.02.05",
     "role": "translation",
     "quote": "That parents, when alive, be served according to propriety"
    }
   ],
   "note_zh": "賓語「父母」是補足的：原文三個「之」沒有寫出對象，Legge 英譯補為 parents，朱注稱「事親」。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "孟懿子（問者）；答語經樊遲轉述",
  "conditions_zh": "生前、死後、祭祀三階段，皆以禮為準；「禮」的內容原文未說",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "孟懿子問孝"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    }
   ],
   "note_zh": "是否普遍適用於所有為人子者，原文未說。程子認為孔子依問者的資質與缺失作不同回答（int.an0205-08.chengzi），所以普遍化需要詮釋。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an0205.b"
 ],
 "known_issues_zh": [],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "採用候選 c1。第二輪（獨立複核後）修訂：把補足的賓語「父母」標明為補足；適用範圍改為原文所記的問答情境，程子的因材施教說只作為備註。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.support.note_zh",
  "problem_type": "invented_content",
  "explanation_zh": "註記說「程子認為四人問孝的回答因人而異」。提供的程子引文只有「各因其材之高下，與其所失而告之，故不同也」，沒有「四人」，也沒有指明是哪幾章。這個數字無法從任何提供的文本確認。引文所屬的 int.an0205-08 編號暗示它涵蓋 02.05 到 02.08，但這個範圍也不在給定文本內。",
  "suggested_fix_zh": "刪掉「四人」，改成「程子認為孔子依發問者的資質與缺失而作不同回答，所以各章的說法不同」。如果要保留範圍，須另附來源。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "scope.support (status/layer/evidence)",
  "problem_type": "layer_mislabel",
  "explanation_zh": "scope 的 addressees_zh 和 conditions_zh 寫的是三階段、以禮、對象省略。這些內容出自原文和英譯，卻整體標成 interpretive 加 tradition_commentary，證據只掛程子一句。程子那句只支持「回答因人而異，所以普遍化需要詮釋」這個附帶提醒，不支持對象或條件本身。另外，claim 的 reading.basis 是 primary_text 且 interpretation_ids 為空，scope 卻引用了 int.an0205-08.chengzi，兩處不一致。",
  "suggested_fix_zh": "把 scope 拆成兩層。一層是 primary_text/translation（explicit），證據用原文「生，事之以禮；死，葬之以禮，祭之以禮」和英譯的 parents。另一層是 tradition_commentary 的「普遍性」附註，才掛程子。同時把 int.an0205-08.chengzi 補進 reading.interpretation_ids。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "scope.support.note_zh（普遍適用需詮釋）",
  "problem_type": "missing_reading",
  "explanation_zh": "註記只用程子來說明「普遍適用」需要詮釋，卻漏掉提供文本中與此直接相關的朱注。朱注說「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」，同時給出針對性（警三家僭禮）和普遍性兩種讀法。程子那句並未直接討論普遍性。",
  "suggested_fix_zh": "在 scope 或 known_issues_zh 中補上朱注這個針對僭禮、但語意又不專指三家的雙重讀法，並標為 tradition_commentary。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.statement_zh（「父母」）與 principle.support",
  "problem_type": "layer_mislabel",
  "explanation_zh": "principle 標為 explicit/primary_text，但陳述裡的「父母」不在原文。原文「事之」「葬之」「祭之」的賓語省略，「parents」來自英譯，朱注則用「事親」。claim 自己的 scope 也承認「英譯補為 parents」，所以 principle 層對此沒有交代，會讓人以為原文已寫明父母。",
  "suggested_fix_zh": "在 principle 中註明賓語由譯文或朱注補足，或把「父母」改成括號補述。也可以在 evidence 中加入 translation 角色的引文。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "principle.statement_zh（無違）與 known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "陳述寫「孝就是無違」，卻沒說明「無違」違反的是什麼。原文沒有賓語。朱注解為「不背於理」，並指出孔子是怕懿子誤以為「從親之令為孝」。英譯 \"not being disobedient\" 也容易被讀成服從父母。claim 的 known_issues_zh 為空，沒有標示這個歧義。朱注對「禮」的解釋（禮，即理之節文）和胡氏的「以禮者，為其所得為者而已」，也都沒有進入 claim。因此「禮的內容原文未說」只對原文成立，對提供的注疏並不完整。",
  "suggested_fix_zh": "在 known_issues_zh 加一條，說明「無違」的賓語省略，朱注排除「從親之令」的讀法，並解為不違理或禮。胡氏的「得為／不得為」限度可另列為注疏附註，並標為 tradition_commentary。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle",
  "problem_type": "missing_reading",
  "explanation_zh": "原文中「無違」的對象沒有寫明，各來源讀法不同。英譯作 \"not being disobedient\"，傾向讀成不違背父母。朱熹作「不背於理」，還明說孔子是「恐其失指，而以從親之令為孝」，也就是擔心孟懿子誤以為順從父母的命令就是孝。principle 把「無違」直接接上「依禮」來解，在原文的對話脈絡裡說得通，但沒有交代英譯和朱注在「無違」上的明顯分歧。",
  "suggested_fix_zh": "在 principle 或 known_issues_zh 註明：「無違」有兩種讀法，一是不違父母（英譯傾向），一是不違禮或理（朱注，並明確否定「從親之令」）。原文只透過答樊遲的話把它連到「以禮」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh",
  "problem_type": "other",
  "explanation_zh": "原文「事之、葬之、祭之」的「之」沒有寫明指誰，「父母」是根據「問孝」的語境補上的。scope 已經說明「對象原文省略」，但 principle 的 statement 用 explicit／primary_text 標示，卻直接寫「父母在世時」，好像原文就有這兩個字。",
  "suggested_fix_zh": "把 statement 改成「（父母）在世時……」，或加一句註記：對象由語境補出。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "scope.support",
  "problem_type": "missing_reading",
  "explanation_zh": "scope 只引程子「各因其材之高下……故不同也」，用來說明「普遍適用」需要詮釋。朱熹集注直接談到本章的適用範圍：「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」。依朱注，本章原本是針對三家僭禮的警告，但語意也可以推及一般人。這條和本章最直接相關，卻被略去，證據只呈現了偏向限縮的一面。另外，程子的引文本身沒有提到「四人問孝」，note 裡「四人」的說法是編者根據 interpretation_id 範圍推出來的。",
  "suggested_fix_zh": "在 scope evidence 補入朱注「是時三家僭禮……又若不專為三家發者」，並區分兩種讀法：一是針對孟懿子或三家而發，二是可推及所有子女。note 改寫成編者根據程子推論，不要寫得像程子原話已經明說「四人」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "scope.conditions_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "conditions 說「禮」的內容原文未說，這點正確。但集注中的胡氏把「以禮」解為守住名分的界限：「分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」這條注把禮讀成按身分該做的分寸，該做的不做和不該做而做都算不孝。這是重要的注疏讀法，可以當作條件或例外，卻完全沒有記錄。",
  "suggested_fix_zh": "在 scope 或 exceptions 加一筆 tradition_commentary 層的條目，引胡氏語：以禮是「為其所得為者」，過與不及都是不孝。status 標為 interpretive。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "justifications",
  "problem_type": "missing_reading",
  "explanation_zh": "justifications 是空的。原文本身確實沒有給理由，但朱注提供了理由：「人之事親，自始至終，一於禮而不苟，其尊親也至矣」，意思是始終依禮，就是對父母最高的尊敬。這屬於注疏層的理由，可以記錄並標明層級。",
  "suggested_fix_zh": "新增一筆 justification，layer 用 tradition_commentary，status 用 interpretive，引朱注「一於禮而不苟，其尊親也至矣」，並註明原文沒有給理由。"
 }
]
```

## Curator's stated resolution
把補足的賓語「父母」標明為補足；適用範圍改為原文所記的問答情境，程子的因材施教說只作為備註。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.05/original
孟懿子問孝。子曰：「無違。」樊遲御，子告之曰：「孟孫問孝於我，我對曰『無違』。」樊遲曰：「何謂也？」子曰：「生，事之以禮；死，葬之以禮，祭之以禮。」

### analects.02.05/translation
Chapter V. 1. Mang I asked what filial piety was. The Master said, "It is not being disobedient." 2. Soon after, as Fan Ch'ih was driving him, the Master told him, saying, "Mang-sun asked me what filial piety was, and I answered him,—'not being disobedient.'" 3. Fan Ch'ih said, "What did you mean?" The Master replied, "That parents, when alive, be served according to propriety; that, when dead, they should be buried according to propriety; and that they should be sacrificed to according to propriety."

### analects.02.05/commentary
孟懿子，魯大夫仲孫氏，名何忌。無違，謂不背於理。
樊遲，孔子弟子，名須。御，為孔子御車也。孟孫，即仲孫也。夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。
生事葬祭，事親之始終具矣。禮，即理之節文也。人之事親，自始至終，一於禮而不苟，其尊親也至矣。是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者，所以為聖人之言也。◯ 胡氏曰：「人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0205.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.05)
人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。

### int.an0205.zhuxi.fanchi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。

### int.an0205.zhuxi.wuwei  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
無違，謂不背於理。
