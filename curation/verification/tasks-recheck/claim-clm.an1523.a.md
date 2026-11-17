# Re-check of revised claim: clm.an1523.a

## The REVISED claim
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
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "合併候選 c1（禁止規範）與 c2（恕為終身之德）：原文把兩者當成同一回答。候選 c1 裡的朱熹注理由移到 clm.an1523.b。第二輪（獨立複核後）修訂：保留「其恕乎」的推度語氣；適用範圍拆開明說與推論。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.addressees_zh / scope.support",
  "problem_type": "status_overclaim",
  "explanation_zh": "scope 把受眾寫成「所有人（原文以「人」泛稱）」，並標為 explicit、primary_text。原文「勿施於人」的「人」指行為的對象，也就是「他人」，不是這條規範所約束的人。原文只顯示子貢發問、孔子回答。「規範適用於所有人」是推論，不是文本明說。所附引文只有「有一言而可以終身行之者乎？」，沒有「人」字，所以這段引文撐不起「所有人」。translation 的 “one's life” 也只是泛指，不能證明普遍受眾。",
  "suggested_fix_zh": "受眾改成「子貢（發問者）；規範措辭泛指行為者，未限定身分」，並把這部分降為 interpretive。或者把「所有人」從 addressees 拿掉，只保留「他人」作為行為對象，另外註明規範措辭泛指。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.statement_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "statement 寫「孔子稱之為「恕」，是可以終身奉行的一言」，語氣比原文肯定。原文「其恕乎！」帶有「大概是恕吧」的推度、反問語氣（Legge 譯 “Is not reciprocity such a word?”）。「可以終身行之」是子貢提問的前提，孔子的回答是隱含認可，沒有明確斷言。另外，「自己不願意別人加在自己身上的事」補入了「別人加在自己身上」。原文「己所不欲」並沒有指明施加的主體。",
  "suggested_fix_zh": "改成較貼近原文的說法，例如「孔子被問有沒有可終身奉行的一言，答以大概是『恕』，並解為『己所不欲，勿施於人』」。把「別人加在自己身上」改成較中性的「自己不想要的事」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "known_issues_zh / reading (omitted commentary reading)",
  "problem_type": "missing_reading",
  "explanation_zh": "提供的朱熹注有「推己及物，其施不窮，故可以終身行之」，並引尹氏說「孔子告以求仁之方」，這是對「為何可終身行之」的傳統解釋。此 claim 以 primary_text 為基礎，justifications 和 known_issues 都留空，沒有說明注疏提供了理由，也沒有註明這些理由不屬於原文。translation 把「恕」譯成 reciprocity，也沒有標示這是譯者選擇。",
  "suggested_fix_zh": "若要完整，另立一條 basis 為 tradition_commentary 的 claim，記錄朱注的「推己及物」與「求仁之方」。或在 known_issues_zh 註明：原文本身未給理由，「推己及物」屬朱注，不是原文所說。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "scope.addressees_zh",
  "problem_type": "wrong_scope",
  "explanation_zh": "原文「勿施於人」的「人」指的是行為的對象（他人），不是這條規範的受話者。把「人」當成「所有人」都是受話者，混淆了「對誰行動」和「誰應奉行」。原文的語境是子貢問「有一言而可以終身行之者乎」，孔子作答；受話者在字面上是子貢，或泛指想找一句可終身奉行之言的人。推廣到「所有人」是合理推論，但原文沒有明說。",
  "suggested_fix_zh": "把 addressees_zh 改成「字面上是答子貢之問；可推及凡求一言以終身行之者」，另外註明「人」是行為對象（他人）。如果要保留「所有人」，這一項應拆開標示，status 改為 interpretive，layer 標 model_inference 或 curator。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "scope.support.status",
  "problem_type": "status_overclaim",
  "explanation_zh": "scope 的證據只引了子貢的問句「有一言而可以終身行之者乎？」。這句只支持「終身」這個時間範圍，並不能明確支持「所有人」這個受話者範圍。整個 scope 一律標成 explicit，強度超過證據。",
  "suggested_fix_zh": "「終身」維持 explicit / primary_text；「所有人」這部分改標 interpretive，或者整個 scope 分成兩項，各自標 status。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "scope.conditions_zh",
  "problem_type": "classification",
  "explanation_zh": "「終身」是奉行的時間長度，也是孔子對「可以終身行之」的肯定，不是適用這條規範的條件。放在 conditions_zh，容易讓人誤以為這條規範有前提條件。",
  "suggested_fix_zh": "conditions_zh 改為「無明文條件」；「終身」移到時間範圍欄位或說明文字，例如「可終身奉行（時間範圍）」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "justifications",
  "problem_type": "missing_reading",
  "explanation_zh": "justifications 是空的。朱熹注明確給了一個理由：「推己及物，其施不窮，故可以終身行之」，說明恕為什麼可以終身奉行。尹氏則把它定位為「求仁之方」，並說「雖聖人之無我，不出乎此」。這些是注疏層提供的理由和定位，claim 完全沒有收錄。",
  "suggested_fix_zh": "加一筆 justification，layer 標 tradition_commentary（朱熹注），引「推己及物，其施不窮，故可以終身行之」。尹氏「孔子告以求仁之方也」也可以另列為注疏層的解讀（恕是求仁的方法），並清楚標示這不是原文所說。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope（注疏層的範圍延伸）",
  "problem_type": "missing_reading",
  "explanation_zh": "朱注寫的是「推己及物」，把施行對象從原文的「人」擴大到「物」。這是注疏層對範圍的不同讀法，和原文字面的「人」不一樣，claim 沒有記錄這個差異。",
  "suggested_fix_zh": "在 scope 或 known_issues_zh 註明：原文對象是「人」，朱注作「推己及物」，範圍可能更廣；這一點標 tradition_commentary，不能併入原文層。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "「勿施於人」字面上是禁止句，歸為 action_prohibition 說得通。但原文的主詞是「恕」這個德目或原則，孔子把它當作可以終身奉行的總綱，尹氏也稱它為「求仁之方」。只歸成單一禁止行為，會漏掉它作為德性或方法原則的性質。這不算錯，但值得標註。",
  "suggested_fix_zh": "保留 action_prohibition 也可以，但建議在 known_issues_zh 註明：本章同時把「恕」呈現為德目或總綱原則；如果 schema 允許，可以考慮 virtue 或 general_principle 類型作為補充。"
 }
]
```

## Curator's stated resolution
保留「其恕乎」的推度語氣；適用範圍拆開明說與推論。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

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
