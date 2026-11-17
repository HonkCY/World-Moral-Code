# Round-3 fix task: clm.an1523.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an1523.a",
 "segment_ids": [
  "analects.15.23"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "己所不欲，勿施於人（恕）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "子貢問有沒有一句話可以終身奉行；孔子答：大概是「恕」吧！自己不想要的，不要加在別人身上。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "有一言而可以終身行之者乎？"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "其恕乎！己所不欲，勿施於人。"
    }
   ],
   "note_zh": "「其恕乎」帶推度語氣（Legge 譯為反問 Is not reciprocity such a word?）。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子貢（問者）；規範措辭泛指行為者，未限定身分；行為的對象是「人」（他人）",
  "conditions_zh": "終身",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "子貢問曰"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "勿施於人"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "可以終身行之"
    }
   ],
   "note_zh": "「終身」是原文明說的；「適用於任何人」是由措辭未限定身分推出的。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1523.b"
 ],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.15.23",
   "candidate_ids": [
    "c1",
    "c2"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c1（禁止規範）與 c2（恕為終身之德）：原文把兩者當成同一回答。候選 c1 裡的朱熹注理由移到 clm.an1523.b。第二輪（獨立複核後）修訂：保留「其恕乎」的推度語氣；適用範圍拆開明說與推論。"
  }
 }
}
```

## Outstanding items (11)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "scope.support.status",
   "problem_type": "status_overclaim",
   "explanation_zh": "scope 的證據只引了子貢的問句「有一言而可以終身行之者乎？」。這句只支持「終身」這個時間範圍，並不能明確支持「所有人」這個受話者範圍。整個 scope 一律標成 explicit，強度超過證據。",
   "suggested_fix_zh": "「終身」維持 explicit / primary_text；「所有人」這部分改標 interpretive，或者整個 scope 分成兩項，各自標 status。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "scope.support.status 已降為 interpretive，不再整體標 explicit，note_zh 也分開說明哪些是明說、哪些是推論。但 scope 仍是單一 support，「終身」和「泛指行為者」被合併成同一個 interpretive 狀態，並沒有像建議那樣把兩者分項標示。結構上只做到一半。"
   },
   {
    "status": "fixed",
    "comment_zh": "scope.support.status 已由 explicit 降為 interpretive。note_zh 分開寫明「終身」是原文明說、受眾範圍是推論。沒有拆成兩個 support 項，而是整體降級再加說明。這符合建議中的一個選項，可以接受。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "scope.conditions_zh",
   "problem_type": "classification",
   "explanation_zh": "「終身」是奉行的時間長度，也是孔子對「可以終身行之」的肯定，不是適用這條規範的條件。放在 conditions_zh，容易讓人誤以為這條規範有前提條件。",
   "suggested_fix_zh": "conditions_zh 改為「無明文條件」；「終身」移到時間範圍欄位或說明文字，例如「可終身奉行（時間範圍）」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 仍是「終身」，沒有改成「無明文條件」，也沒有把「終身」移到時間範圍欄位。整理紀錄、整理者政策和 known_issues 都沒有說明不採納的理由。「終身」出現在子貢的問句裡，孔子的回答並沒有重述，仍可能被讀成規範的適用條件。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 仍然是「終身」。「終身」是奉行的時間長度，不是適用規範的前提條件，放在 conditions 仍可能讓人誤以為規範有條件。resolution 沒有回應這一點，也沒有說明為什麼不改。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "scope（注疏層的範圍延伸）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱注寫的是「推己及物」，把施行對象從原文的「人」擴大到「物」。這是注疏層對範圍的不同讀法，和原文字面的「人」不一樣，claim 沒有記錄這個差異。",
   "suggested_fix_zh": "在 scope 或 known_issues_zh 註明：原文對象是「人」，朱注作「推己及物」，範圍可能更廣；這一點標 tradition_commentary，不能併入原文層。"
  },
  "recheck": [
   {
    "status": "declined_justified",
    "comment_zh": "「推己及物」把對象從「人」擴到「物」，這是朱注對範圍的讀法。本條是原文層，沒有收錄是合理的，這一點屬於 b 的範圍。但 known_issues_zh 完全是空的，加一句指向 b 的交叉說明會更好。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "本條的 scope 和 known_issues_zh 都沒有提到朱注「推己及物」把施行對象由「人」擴大到「物」。clm.an1523.b 可能有記錄，但無法核對，本條也沒有交叉註記，resolution 也沒有提到這項。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-6",
  "first_round_finding": {
   "element": "claim_type",
   "problem_type": "classification",
   "explanation_zh": "「勿施於人」字面上是禁止句，歸為 action_prohibition 說得通。但原文的主詞是「恕」這個德目或原則，孔子把它當作可以終身奉行的總綱，尹氏也稱它為「求仁之方」。只歸成單一禁止行為，會漏掉它作為德性或方法原則的性質。這不算錯，但值得標註。",
   "suggested_fix_zh": "保留 action_prohibition 也可以，但建議在 known_issues_zh 註明：本章同時把「恕」呈現為德目或總綱原則；如果 schema 允許，可以考慮 virtue 或 general_principle 類型作為補充。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition，known_issues 沒有補註。curation_notes_zh 說明了這條合併了「禁止規範」和「恕為終身之德」，原文把兩者當成同一個回答，所以兩種性質有被記錄，只是沒放在 known_issues。原審查者本來就說「不算錯」，嚴重度很低。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition，known_issues_zh 仍然空著，沒有按建議註明本章同時把「恕」呈現為德目或總綱原則。原意見本身說「不算錯，但值得標註」，所以影響輕微，但確實沒有處理，也沒有說明理由。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "scope.support（layer 與 note_zh）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "note_zh 說「適用於任何人」是由措辭未限定身分推出的。這是整理者或模型的推論，卻放在 layer=primary_text 下。status 雖是 interpretive，但按約定，interpretive 在注疏層表示「這是注釋者的讀法」，在 primary_text 層則沒有對應的原文讀法可指。另外，「未限定身分」是文本缺少什麼，引文無法證明這一點。",
   "suggested_fix_zh": "把推論的部分拆成 layer=model_inference 或 curator 的獨立 support。primary_text 層只保留明說的部分：子貢是發問者、「人」是行為對象、「可以終身行之」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.support.note_zh 與 scope.addressees_zh 的一致性",
   "problem_type": "other",
   "explanation_zh": "note_zh 說「適用於任何人」是推論，但 addressees_zh 沒有寫「適用於任何人」，只寫「規範措辭泛指行為者，未限定身分」。note 解釋的陳述在欄位裡並不存在，兩者措辭對不上。",
   "suggested_fix_zh": "在 note_zh 裡直接引用 addressees_zh 的措辭，例如「泛指行為者、未限定身分」是推自措辭，或在 addressees_zh 明寫這句推論並標示為推論。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.conditions_zh 與 scope.support.note_zh",
   "problem_type": "status_overclaim",
   "explanation_zh": "note_zh 說「終身」是原文明說的。其實「可以終身行之」是子貢問句的措辭，孔子的回答是「其恕乎」，沒有重述「終身」。孔子對「終身」只是隱含接受，不是明說。同一個 scope 又整體標為 interpretive，明說和推論的界線在 note 與 status 之間不一致。",
   "suggested_fix_zh": "note_zh 改成「『終身』出自子貢的問句，孔子的回答隱含接受」。conditions_zh 改為「無明文條件」，把「終身」放進時間範圍的說明。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope.support.layer",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope.support 整體標為 layer primary_text、status interpretive。note_zh 卻自己說「適用於任何人」是由措辭未限定身分「推出的」，也就是整理者或模型的推論，不是原文層的內容。把推論部分掛在 primary_text 層，會讓人以為原文層本身有這個範圍。這也是 opus-5-5 第 1 條原本建議標 model_inference 或 curator 的地方。",
   "suggested_fix_zh": "把 scope 拆成兩個 support：「終身」標 primary_text / explicit，證據引「可以終身行之」並註明出自子貢問句；「未限定身分、可泛指行為者」標 model_inference（或 curator）/ interpretive。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "scope.support.note_zh 與 scope.addressees_zh",
   "problem_type": "other",
   "explanation_zh": "note_zh 說「「適用於任何人」是由措辭未限定身分推出的」，但 addressees_zh 沒有「適用於任何人」這個說法，只寫「規範措辭泛指行為者，未限定身分」。note 解釋的是一個欄位裡不存在的主張，兩處用語不一致，讀者不容易對應。",
   "suggested_fix_zh": "統一用語。可以把 note 改成「「泛指行為者、未限定身分」是由措辭推出的」，或在 addressees_zh 明寫「可推及任何行為者（推論）」。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "scope.conditions_zh / scope.support.note_zh（「終身」）",
   "problem_type": "status_overclaim",
   "explanation_zh": "note_zh 說「「終身」是原文明說的」。字面上沒錯，但「可以終身行之」出自子貢的問句。孔子只答「其恕乎」，對「終身」是隱含認可，而且帶推度語氣，正是 principle.note_zh 強調的。scope 把「終身」直接當成規範條件，又稱為原文明說，沒有交代這是問句的前提，和 principle 保留推度語氣的處理前後不一致。",
   "suggested_fix_zh": "在 note_zh 補充：「終身」出自子貢的問句，孔子以「其恕乎」作答，等於隱含認可。並把「終身」從 conditions_zh 移到時間範圍說明（同 opus-5-5 第 3 條）。"
  }
 },
 {
  "item": "N7",
  "new_issue": {
   "element": "principle.support.note_zh",
   "problem_type": "other",
   "explanation_zh": "note_zh 用 Legge 的反問譯法「Is not reciprocity such a word?」佐證「其恕乎」帶推度語氣。但英文的修辭反問通常表示肯定、強調，和「大概是……吧」的推度意思不同。兩者都是「其……乎」可能的讀法，note 把它們當成同一件事，有點混淆。",
   "suggested_fix_zh": "改成「「其……乎」語氣委婉，可讀為推度（大概是恕吧），Legge 則譯為反問（Is not reciprocity such a word?），兩者都不是直接斷言」，把兩種讀法分開，並標明 Legge 的譯法屬於 translation 層。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。
