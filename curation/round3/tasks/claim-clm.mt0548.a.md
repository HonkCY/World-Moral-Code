# Round-3 fix task: clm.mt0548.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.mt0548.a",
 "segment_ids": [
  "matthew.05.43-48"
 ],
 "tradition": "christianity",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "你們要完全，像天父完全一樣",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "你們要完全（或：你們將會完全），如同你們天上的父是完全的。",
  "support": {
   "status": "contested",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
    },
    {
     "segment_id": "matthew.05.43-48",
     "role": "translation",
     "quote": "Therefore you shall be perfect, just as your Father in heaven is perfect."
    }
   ],
   "note_zh": "Ἔσεσθε 是未來式直陳語氣，可讀成命令（你們要），也可讀成應許或預言（你們將會）；英譯 shall be 同樣兩可。"
  }
 },
 "justifications": [
  {
   "statement_zh": "完全的標準是天父自己（「如同你們天上的父」）。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
     }
    ]
   },
   "kind": "imitation_of_god"
  },
  {
   "statement_zh": "第 48 節以 οὖν（所以）承接上文：第 45 節天父不分善惡施予日頭和雨，第 46–47 節只愛愛你們的人、只問候弟兄，與稅吏、外邦人無異。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐπὶ πονηροὺς καὶ ἀγαθοὺς"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "τί περισσὸν ποιεῖτε"
     }
    ],
    "note_zh": "照這個語境，「完全」可以讀成把愛擴及仇敵，也就是限定在愛這方面的完全；也可以讀成一般性的完全。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分），即第 43–44 節「我告訴你們」的聽者",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "Ἔσεσθε οὖν ὑμεῖς"
    },
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "ἐγὼ δὲ λέγω ὑμῖν"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "天父是完全的。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
     }
    ]
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "contested",
 "alternatives": [],
 "known_issues_zh": [
  "爭議點：(1) Ἔσεσθε 是命令還是應許；(2) τέλειος 是限於愛的面向，還是一般性的完全。本輪沒有收錄相關的傳統詮釋。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.43-48",
   "candidate_ids": [
    "c3"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c3。第二輪（獨立複核後）修訂：改引希臘文；標出 Ἔσεσθε 的語氣兩可；理由補上第 46–47 節的語境；前提刪去重複的「可作效法的標準」；受話者改為「你們」。"
  }
 }
}
```

## Outstanding items (7)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-1",
  "first_round_finding": {
   "element": "interpretation_status / known_issues_zh",
   "problem_type": "other",
   "explanation_zh": "整筆主張標為 contested，但 reading.basis 是 primary_text、interpretation_ids 為空、known_issues_zh 為空，principle 本身又標 explicit。檔案裡看不到任何紀錄說明到底哪裡有爭議。從原文確實找得到兩個爭議點：(1) Ἔσεσθε 是未來直說式，可以讀成命令（「你們要」），也可以讀成應許或預言（「你們將會」）；(2) τέλειοι 可以指絕對的道德完美，也可以指完整、成熟。但這兩點都沒有寫出來，contested 這個標記沒有根據可查。",
   "suggested_fix_zh": "在 known_issues_zh 寫明爭議點：Ἔσεσθε 未來式的語氣是命令還是應許，τέλειος 是完美還是完整、成熟。如果無法寫出具體爭議，就把 interpretation_status 降為 interpretive。"
  },
  "recheck": [
   {
    "status": "fixed",
    "comment_zh": "known_issues_zh 已寫出具體爭議點。其中 Ἔσεσθε 的語氣與評審所列相同。評審另列的「完美還是成熟」沒有寫進去，換成「限於愛還是一般性完全」。後者有 v.44–47 的原文語境支持，所以 contested 現在查得到依據。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "Ἔσεσθε 命令／應許的爭議已記錄。不過 known_issues 第 (2) 點記的是 τέλειος「限於愛的面向」或「一般性的完全」，屬於適用範圍的爭議；原意見要求記錄的 τέλειος 詞義爭議（道德上完美，或完整、成熟）沒有寫入。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "justifications[1]（statement_zh 與 evidence）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "statement 說第 46–47 節「只愛愛你們的人、只問候弟兄，與稅吏、外邦人無異」。evidence 卻只引了 τί περισσὸν ποιεῖτε，也就是 v.47 的半句問話。v.46 的 ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς、v.47 的 ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον，以及 τελῶναι、ἐθνικοί 都沒有引。主張的內容比引文多出一截。",
   "suggested_fix_zh": "在 evidence 補上 v.46 的 ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς 與 οἱ τελῶναι，以及 v.47 的 ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον 與 οἱ ἐθνικοί。或者把 statement 縮減到引文已涵蓋的範圍。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "justifications[1].support.note_zh（layer=primary_text）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "note 說「照這個語境，『完全』可以讀成把愛擴及仇敵，也就是限定在愛這方面的完全」。這是整理者或模型從語境推出的讀法。提供的材料沒有任何注疏者這樣說，原文也沒有直接寫出。這句仍掛在 layer=primary_text 下，容易被當成原文層證據。",
   "suggested_fix_zh": "在 note 裡明說這是由 v.44–47 語境推得的讀法，並非原文直述，也沒有注疏來源。或者把這個讀法移到 model_inference 層。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.addressees_zh 與 justifications[0]（內部一致性）",
   "problem_type": "other",
   "explanation_zh": "(a) addressees 寫「第 43–44 節『我告訴你們』的聽者」，但「我告訴你們」（ἐγὼ δὲ λέγω ὑμῖν）只在 v.44。v.43 是 Ἠκούσατε（你們聽見），scope 也沒有引它。(b) justification[0] 把「標準是天父」標 explicit。principle 與 note 卻承認 Ἔσεσθε 可讀成應許，在應許讀法下 ὡς 子句並不構成「標準」。explicit 的強度略高於整筆 contested 的讀法。",
   "suggested_fix_zh": "(a) 改寫成「v.44『我告訴你們』的聽者（v.43 為『你們聽見』）」，或補引 Ἠκούσατε。(b) 在 justification[0] 的 statement 或 note 註明「標準」指命令讀法下的意義，或把措辭改成中性的「比較對象是天父」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "justifications[1].statement_zh / evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "statement 說了三件事：第 45 節天父「施予日頭和雨」、第 46 節「只愛愛你們的人」、第 46–47 節「與稅吏、外邦人無異」。evidence 只引了 ἐπὶ πονηροὺς καὶ ἀγαθοὺς（日頭部分）和第 47 節的 τί περισσὸν ποιεῖτε。降雨（βρέχει ἐπὶ δικαίους καὶ ἀδίκους）、第 46 節的 ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς，以及與稅吏、外邦人的比較（οὐχὶ καὶ οἱ τελῶναι／οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν）都沒有引。另外，「只」（μόνον）只出現在第 47 節，第 46 節原文沒有「只愛」的字眼。",
   "suggested_fix_zh": "補引 βρέχει ἐπὶ δικαίους καὶ ἀδίκους、ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς，以及 οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν／οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν。第 46 節改寫為「愛那愛你們的人」，「只」留給第 47 節的問候。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "title_zh（「你們要完全，像天父完全一樣」）",
   "problem_type": "other",
   "explanation_zh": "修訂版在 principle.statement_zh 並列了「你們要／你們將會」兩種讀法，status 也標 contested。title_zh 卻沒有更新，仍只用命令讀法「你們要完全」，與 principle 和 known_issues 第 (1) 點的兩可處理不一致。claim_type=ideal_or_exhortation 同樣預設了命令讀法，卻沒有加以說明。",
   "suggested_fix_zh": "title_zh 改成中性寫法，例如「完全，如同天父完全」，或加上「（或：將會完全）」。也可以在 known_issues 註明，claim_type 是依命令讀法歸類的。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "justifications[1].support.note_zh",
   "problem_type": "layer_mislabel",
   "explanation_zh": "note 寫「照這個語境，『完全』可以讀成把愛擴及仇敵……也可以讀成一般性的完全」。這是整理者（或模型）從上下文推出的讀法，原文沒有這樣說，本輪也沒有收錄任何注疏支持。它放在 layer=primary_text 的 support 底下，又沒有標明出處，容易被誤認為原文層的內容。",
   "suggested_fix_zh": "在 note 註明這是整理者依上下文提出的推論（model_inference／curator），不是原文的陳述，也不是傳統注疏的讀法；或把兩種讀法移到 alternatives 或 known_issues，並標明層級。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.
