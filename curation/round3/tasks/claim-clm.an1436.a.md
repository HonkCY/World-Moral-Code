# Round-3 fix task: clm.an1436.a

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.14.36",
   "candidate_ids": [
    "c1"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c1。第二輪（獨立複核後）修訂：原則只保留原文明說的兩句；「對怨不用德」的否定面由反問推出，改放在理由；朱熹對反問的解釋另列一條詮釋層理由。"
  }
 }
}
```

## Outstanding items (6)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "reading / interpretation_ids（朱注對「直」的定義與「怨有不讎」）",
   "problem_type": "missing_reading",
   "explanation_zh": "資料裡的朱注提出一套完整讀法，claim 只在 known_issues 帶過一句。這套讀法包括：(1)「直」是「愛憎取捨，一以至公而無私」；(2)「怨有不讎，而德無不報」，也就是以直報怨不等於報復，整體仍然「未嘗不厚」；(3)或人的說法「出於有意之私」。第 (2) 點直接影響怎麼理解 principle：「不以恩德回應」容易被讀成可以報復，朱注明確排除這種讀法。interpretation_ids 卻是空的。",
   "suggested_fix_zh": "新增一筆朱熹的 interpretation（basis 為 tradition_commentary）。內容記錄「直＝至公無私」，以及「怨有不讎、德無不報」對「以直報怨」的限定（不含報復）。主 claim 的 interpretation_ids 也要連到這一筆。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "interpretation_ids 仍是空的，「怨有不讎、德無不報」的限定，以及「以直報怨不等於報復」的排除，在本 claim 裡都沒有交代。「直＝至公無私」只用 known_issues 指向 clm.an1436.b。因為否定面已不在 principle，原先擔心的「被讀成可以報復」風險降低了。不過這種跨 claim 的對應能否成立，取決於 clm.an1436.b，我無法在材料裡核對。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "「直＝至公無私」已經透過 known_issues 和 alternatives 指向 clm.an1436.b。但本筆完全沒有記錄朱注「怨有不讎，而德無不報，則又未嘗不厚也」對「以直報怨」的限定（不含報復），也沒有記錄「出於有意之私」。原則裡已經沒有「不以恩德回應」，被誤讀成報復的風險比較低，可是這套讀法在本筆仍然不可見。clm.an1436.b 無法核對。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "reading / interpretation_ids / known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "claim 的 reading.basis 是 primary_text，interpretation_ids 為空。但提供的材料裡有朱熹對「直」的明確解釋：「愛憎取捨，一以至公而無私，所謂直也」。朱熹還說「怨有不讎，而德無不報」，並說或人之言「出於有意之私」。known_issues 只提到朱熹的「至公無私」，沒有把它納入 claim 的解讀。朱熹關於「怨有不讎」（對怨不一定要報復）的說法，和 Legge 的 justice 譯法也有差異，同樣沒有交代。",
   "suggested_fix_zh": "另建一個 tradition_commentary 層的朱熹解讀，並填入 interpretation_ids，說明「直」= 至公無私、「怨有不讎而德無不報」。主 claim 則明確標示「直」的內容原文未定義。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "主 claim 保持 primary_text 基礎，並說明「直」原文未定義。known_issues 和 alternatives 把朱熹「至公無私」的讀法指向 clm.an1436.b，這大致符合建議。但本 claim 沒有提到「怨有不讎，而德無不報」和「出於有意之私」，也沒有說明這兩點與 Legge 的 justice 譯法有何差異。clm.an1436.b 的內容我在提供的材料裡看不到，無法確認它是否涵蓋這些點。這種拆分是合理的設計，只是交代不完整。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "本筆 reading.basis 是 primary_text，interpretation_ids 留空，就原文層主張來說說得通。朱熹「至公無私」的「直」解，known_issues 指向另一筆 clm.an1436.b，也列在 alternatives 裡，算是有所交代。不過本筆的任何元素都沒有提到朱注的「怨有不讎，而德無不報」和「出於有意之私」，也沒有交代朱注和 Legge 的 justice 在「是否含報復」上的差異。clm.an1436.b 不在提供的材料裡，無法確認那一筆有沒有記錄這兩點。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "curation_notes_zh 與 justifications 的一致性",
   "problem_type": "other",
   "explanation_zh": "curation_notes_zh 說「「對怨不用德」的否定面由反問推出，改放在理由」。但修訂後的 justifications[0] 只陳述「孔子先反問何以報德」，並沒有把「對怨不用德」這個否定面寫出來。justifications[1] 的朱注也只談「有德於我者又將何以報之」。這個否定面在整個 claim 裡已完全消失，紀錄卻說它被搬進理由了。這是紀錄和內容的不一致，不是原文層問題。",
   "suggested_fix_zh": "二選一。一是把紀錄改成「否定面已從原則刪除，不另立」。二是在理由裡補一條 model_inference 或 interpretive 的條目，明說「由反問推出：不以德報怨」，並以「何以報德？」為證據。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.conditions_zh（support 的證據範圍）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "scope 的 support 標為 explicit、primary_text，但只引了「或曰」。「或曰」只能支持發問者不具名。「「直」的內容原文未定義」和「原文未限定身分」都是缺席論證，引文本身無法證明。把它們掛在 explicit 之下，略強於證據。",
   "suggested_fix_zh": "把 conditions_zh 的「直」未定義另設一條 support，改標 model_inference 或 curator。或在 statement 加註「此為對原文沒有交代的觀察」。evidence 的引文也應該涵蓋「直」所在的句子。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "curation_notes_zh 與 justifications[0]",
   "problem_type": "other",
   "explanation_zh": "整理紀錄說「『對怨不用德』的否定面由反問推出，改放在理由」。可是修訂後的 justifications[0] 只寫「對『以德報怨』的提議，孔子先反問『何以報德？』」，沒有任何地方寫出這個否定面（孔子不贊成以德報怨），也沒有寫出反問的論證作用（德要留給有德於我的人）。結果整理紀錄和實際內容對不上，而且本筆主張已經不記錄孔子對或人提議的態度；作為 justification，這條也只是記述文本，沒有說出理由的內容。",
   "suggested_fix_zh": "做法一：在 justifications 新增一條 model_inference 或 curator 層、status 為 interpretive 的元素，寫明「由反問推出：孔子不贊成以德報怨，因為德應用來回報德」，以原文「何以報德？」為證據。做法二：不打算記錄這個否定面的話，就把 curation_notes_zh 改成實際做法（只記述反問本身）。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope.conditions_zh（「『直』的內容原文未定義」）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope.support 整體標 explicit／primary_text，唯一的 evidence 是「或曰」。「或曰」只能支持 addressees_zh 裡「發問者不具名」這一點。「『直』的內容原文未定義」以及「原文未限定身分」都是整理者對原文沒寫什麼的觀察，屬於缺席判斷，「或曰」支持不了，標成原文層的 explicit 並不恰當。此外，「直」沒有定義是詮釋上的問題，不是適用條件，放在 conditions_zh 也有欄位用錯的疑慮。",
   "suggested_fix_zh": "把「『直』的內容原文未定義」移到 known_issues_zh（那裡已經有一條關於「直」的說明，可以合併）。conditions_zh 改填實際的適用條件，或留空。關於「未限定身分」的缺席判斷，可以註明這是 curator 層的觀察。"
  }
 }
]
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

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。
