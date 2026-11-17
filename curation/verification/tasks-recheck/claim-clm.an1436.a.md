# Re-check of revised claim: clm.an1436.a

## The REVISED claim
```json
{
 "id": "clm.an1436.a",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "以直報怨，以德報德",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "用「直」回報怨，用「德」回報德。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.14.36",
     "role": "original",
     "quote": "以直報怨，以德報德。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "對「以德報怨」的提議，孔子先反問「何以報德？」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "或曰：「以德報怨，何如？」"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？"
     }
    ]
   },
   "kind": "rhetorical_question"
  },
  {
   "statement_zh": "朱熹：若對所怨的人已經以德回報，那麼有恩於我的人又拿什麼回報？",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "發問者是不具名的「或」；原文未限定身分",
  "conditions_zh": "「直」的內容原文未定義",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.14.36",
     "role": "original",
     "quote": "或曰"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1436.b"
 ],
 "known_issues_zh": [
  "「怨」譯作 injury（傷害）依 Legge；「德」解為恩惠依朱注「德，謂恩惠也」；兩者都不屬原文層，本筆因此保留原字。",
  "「直」的意義依詮釋而定：Legge 譯為 justice，朱熹解為至公無私（見 clm.an1436.b）。",
  "朱熹指出「以德報怨」今見《老子》（int.an1436.zhuxi.laozi）。"
 ],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c1。第二輪（獨立複核後）修訂：原則只保留原文明說的兩句；「對怨不用德」的否定面由反問推出，改放在理由；朱熹對反問的解釋另列一條詮釋層理由。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "justifications[0]",
  "problem_type": "layer_mislabel",
  "explanation_zh": "理由的內容是「以德報怨會使報德失去分別」。這個推論並不在原文裡，原文只有反問「何以報德？」。最接近的依據是朱熹注：「則人之有德於我者，又將何以報之乎？」以及「怨德之報皆不得其平」。但這個理由的 layer 標成 primary_text，evidence 只引了原文那句反問，沒有引朱注。這等於把注疏或策展人的解讀掛到原文層上。status 標 interpretive 是對的，但 layer 不對。",
  "suggested_fix_zh": "layer 改為 tradition_commentary，並加入朱熹注作為 evidence。或者保留 primary_text 層，只寫原文字面的「反問：那麼拿什麼報答恩德？」，把「失去分別」另列為 tradition_commentary 或 model_inference。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.statement_zh",
  "problem_type": "status_overclaim",
  "explanation_zh": "原文明說的只有「以直報怨，以德報德」。陳述裡的「不以恩德回應」（對怨不用德）是從或人的提問和孔子的反問「何以報德」推出來的。朱熹注也是這樣讀：「必如夫子之言」。整句標 explicit 稍強。另外，「直」是什麼，原文沒有定義，要靠朱熹的「至公無私」才有內容。",
  "suggested_fix_zh": "把原句「以直報怨，以德報德」標為 explicit。把「不以恩德回應」這個否定面拆開，標為 interpretive，或在 statement 裡說明這是由上下文得出的。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "reading / interpretation_ids / known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "claim 的 reading.basis 是 primary_text，interpretation_ids 為空。但提供的材料裡有朱熹對「直」的明確解釋：「愛憎取捨，一以至公而無私，所謂直也」。朱熹還說「怨有不讎，而德無不報」，並說或人之言「出於有意之私」。known_issues 只提到朱熹的「至公無私」，沒有把它納入 claim 的解讀。朱熹關於「怨有不讎」（對怨不一定要報復）的說法，和 Legge 的 justice 譯法也有差異，同樣沒有交代。",
  "suggested_fix_zh": "另建一個 tradition_commentary 層的朱熹解讀，並填入 interpretation_ids，說明「直」= 至公無私、「怨有不讎而德無不報」。主 claim 則明確標示「直」的內容原文未定義。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "interpretation_status",
  "problem_type": "classification",
  "explanation_zh": "整體標為 direct_textual_claim，但 justifications 和 scope 都標了 interpretive，「直」的內涵也要靠注疏補充。直接標為 direct_textual_claim 會讓人以為整筆 claim 都有原文直接支持。",
  "suggested_fix_zh": "保留 direct_textual_claim 只用於「以直報怨，以德報德」這個核心表述。或者把整體狀態改為較保守的標示，並說明附屬的理由和範圍是 interpretive。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "scope.addressees_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "「一般性提問，未限定身分」是對原文沒有交代發問者身分的推論，是缺席論證。引用的「或曰」只能支持發問者不具名，不能直接支持「一般性」。朱熹注倒是補了一點：「或人所稱，今見老子書」，也就是這個說法出自《老子》，但 claim 沒有提到。",
  "suggested_fix_zh": "改寫為「發問者為不具名的『或』，原文未限定身分」。若要提到《老子》出處，必須標為 tradition_commentary 層。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh（「不以恩德回應」）",
  "problem_type": "status_overclaim",
  "explanation_zh": "原文明文只有「以直報怨，以德報德」。「對怨不以德回應」是從反問「何以報德？」推出的否定，孔子沒有直接說「不可以德報怨」。所引證據「以直報怨，以德報德。」也不含這個否定。把推論出的部分和明文放在同一句、同標 explicit，等於把推論說成明文。",
  "suggested_fix_zh": "把 principle 限縮為原文明說的「以直報怨，以德報德」，維持 explicit。「否定以德報怨」另列成 interpretive，以「何以報德？」為證據；或在 evidence 補上完整的「何以報德？以直報怨，以德報德。」並註明否定是由反問推出。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh（「怨」作「傷害」、「德」作「恩德」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "把「怨」說成「傷害」，對應的是 Legge 譯文的 injury（translation 層）。原字「怨」是怨恨、嫌隙，朱注只寫「於其所怨」。把「德」說成「恩德」，來自朱注「德，謂恩惠也」（tradition_commentary 層）。這兩個詞義都不是原文自己給的，卻在 primary_text 層的陳述裡直接採用，沒有標出來源。",
  "suggested_fix_zh": "陳述保留原字「怨」「德」，或在 known_issues 註明：「怨」譯作傷害依 Legge 的 injury，「德」作恩惠依朱注「德，謂恩惠也」，兩者都不屬於 primary_text 層。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications[0].statement_zh（「會使報德失去分別」）",
  "problem_type": "commentary_as_primary",
  "explanation_zh": "原文只有反問「何以報德？」。這條理由的改寫「若以德報怨，那要用什麼報答真正的恩德？」幾乎就是朱注「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」。「失去分別」的論證則對應朱注的「怨德之報皆不得其平」「二者之報各得其所」。status 標 interpretive 可以接受，但 layer 標 primary_text，又只引原文，掩蓋了這個解釋其實取自朱注。",
  "suggested_fix_zh": "evidence 加入 zhuxi-commentary 的相關句子（role 標為 commentary），並註明「報德失去分別／不得其平」的說明出自朱熹；或把 layer 改為 tradition_commentary，原文反問只當作依據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "reading / interpretation_ids（朱注對「直」的定義與「怨有不讎」）",
  "problem_type": "missing_reading",
  "explanation_zh": "資料裡的朱注提出一套完整讀法，claim 只在 known_issues 帶過一句。這套讀法包括：(1)「直」是「愛憎取捨，一以至公而無私」；(2)「怨有不讎，而德無不報」，也就是以直報怨不等於報復，整體仍然「未嘗不厚」；(3)或人的說法「出於有意之私」。第 (2) 點直接影響怎麼理解 principle：「不以恩德回應」容易被讀成可以報復，朱注明確排除這種讀法。interpretation_ids 卻是空的。",
  "suggested_fix_zh": "新增一筆朱熹的 interpretation（basis 為 tradition_commentary）。內容記錄「直＝至公無私」，以及「怨有不讎、德無不報」對「以直報怨」的限定（不含報復）。主 claim 的 interpretation_ids 也要連到這一筆。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope / known_issues_zh（或人之說的出處）",
  "problem_type": "other",
  "explanation_zh": "朱注指出「或人所稱，今見老子書」，也就是被否定的「以德報怨」是老子書裡的主張。這對比較倫理知識庫是有用的跨傳統脈絡，claim 沒有記錄。不過這是注疏層的說法，不是原文。",
  "suggested_fix_zh": "在 known_issues_zh 或朱熹 interpretation 中補一句：朱熹認為或人所說見於《老子》（tradition_commentary 層）。"
 }
]
```

## Curator's stated resolution
原則只保留原文明說的兩句；「對怨不用德」的否定面由反問推出，改放在理由；朱熹對反問的解釋另列一條詮釋層理由。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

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

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。
