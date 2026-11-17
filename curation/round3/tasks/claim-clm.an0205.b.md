# Round-3 fix task: clm.an0205.b

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0205.b",
 "segment_ids": [
  "analects.02.05"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "朱熹：「無違」是不背於理，並防誤作從親之令",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0205.zhuxi.wuwei",
   "int.an0205.zhuxi.fanchi",
   "int.an0205.hushi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹（含所引胡氏）"
 },
 "principle": {
  "statement_zh": "「無違」指不背於理（以禮為準）；孔子因孟懿子未能理解、又不再發問，擔心他誤以「從親之令」為孝，所以告訴樊遲，藉此闡明。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0205.zhuxi.wuwei",
     "quote": "無違，謂不背於理。"
    },
    {
     "interpretation_id": "int.an0205.zhuxi.fanchi",
     "quote": "夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "禮是理的節文，依禮就是不背於理。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "禮，即理之節文也。"
     }
    ]
   },
   "kind": "conceptual_definition"
  },
  {
   "statement_zh": "胡氏：孝親之心雖無窮，名分卻有限；該做而不做、不該做而做，同樣是不孝；所謂「以禮」，就是只做名分上可以做的事。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "心雖無窮，而分則有限。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "得為而不為，與不得為而為之，均於不孝。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "所謂以禮者，為其所得為者而已矣。"
     }
    ]
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "事親自始至終一於禮而不苟，是尊親的極致。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "人之事親，自始至終，一於禮而不苟，其尊親也至矣。"
     }
    ]
   },
   "outcome_type": "character",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": "朱熹以為孔子當時主要是警示僭禮的三家（孟懿子即仲孫氏），但又說語意渾然，「若」不專為三家而發，所以也可通於一般為人子者",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "孟懿子，魯大夫仲孫氏"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "是時三家僭禮，故夫子以是警之"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "然語意渾然，又若不專為三家發者"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an0205.a"
 ],
 "known_issues_zh": [
  "〔整理者推論〕由朱注「恐其……以從親之令為孝」可推出「不可把順從親命直接當成孝」；朱熹沒有用這個否定句式直說。",
  "〔整理者定位〕「禮即理之節文」屬朱熹的理學概念框架；孔子原文沒有「理」字。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.05",
   "candidate_ids": [
    "c2",
    "c3"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c2（朱熹）與 c3（胡氏）：胡氏為集注所引，屬同一詮釋社群。第二輪（獨立複核後）修訂：刪去「刻意讓樊遲追問」（朱注說的是孔子主動告訴樊遲）；適用範圍保留朱注「若」的推測語氣與主次；把「理學前提」的定位移到已知問題，標為整理者判斷。"
  }
 }
}
```

## Outstanding items (13)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "claimed_consequences[0]",
   "problem_type": "classification",
   "explanation_zh": "朱注「其尊親也至矣」是對「一於禮而不苟」的評價，意思是這樣做就是尊親的極致，說的是對父母的尊敬達到最高，並不是行為者品格上的後果。outcome_type 標成 character，根據不足。",
   "suggested_fix_zh": "改用表示關係／評價的 outcome_type（例如 relational 或 evaluative），或在說明中註明這是朱熹的評價語，不是因果後果。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "outcome_type 仍是 character，沒有改成評價／關係類，也沒有註明這是評價語而不是因果後果。解決說明沒有提到這條，也沒有給理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet 第 4 點相同：outcome_type 仍標 character，沒有改為評價類，也沒有加註這是評價語。修訂版未處理，也沒有說明理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "justifications[1]（胡氏：孝心雖無窮，名分卻有限）",
   "problem_type": "other",
   "explanation_zh": "statement 的前半（「孝心雖無窮，名分卻有限」）沒有出現在所引的 evidence 裡。引文只有 int.an0205.hushi 的「得為而不為，與不得為而為之，均於不孝」。前半句只在 zhuxi-commentary 的整段文字中才有。另外，「分」譯成「名分」略有加字。胡氏「所謂以禮者，為其所得為者而已矣」這句最直接扣回「以禮」，卻沒被引用。",
   "suggested_fix_zh": "evidence 補上「心雖無窮，而分則有限」和「所謂以禮者，為其所得為者而已矣」，或把 statement 縮小到只涵蓋已引的那一句。「名分」改成「本分／分限」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "evidence 已補上「心雖無窮，而分則有限」和「所謂以禮者，為其所得為者而已矣」，statement 前後兩半現在都有引文支持。不過「分」仍譯作「名分」，沒有照建議改成「本分／分限」，也沒有註明這是詮釋性加字。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "evidence 已補上「心雖無窮，而分則有限」和「所謂以禮者，為其所得為者而已矣」，主要問題已解決。但「分」仍譯為「名分」，沒有改成「本分／分限」，也沒有說明理由。另外，「該做而不做」把「得為」譯成了「該」，是新的偏差（見新問題）。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "claimed_consequences[0]",
   "problem_type": "classification",
   "explanation_zh": "「自始至終一於禮而不苟，其尊親也至矣」是朱熹對孝行的評價，也就是這樣做就算達到尊親的極致。它不是行為後果（outcome）。outcome_type 標 character、direction 標 if_followed，會讓人以為文本主張了某種結果。此外，這與 principle 的核心是同一件事（依禮事親），算是重複計入。",
   "suggested_fix_zh": "改成 conceptual_definition 或 evaluative 類的 justification，或在 outcome_type 加註「評價而非因果後果」。若文本沒有真正的後果，可把 claimed_consequences 留空。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claimed_consequences[0] 完全沒改，outcome_type 仍是 character，direction 仍是 if_followed。整理者的解決說明和一般政策都沒有交代為什麼不改。原意見有道理：「其尊親也至矣」是朱熹的評價語，不是因果後果。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claimed_consequences[0] 沒有改動，仍是 outcome_type=character、direction=if_followed。「其尊親也至矣」是朱熹的評價語，不是行為後果。修訂說明、已知問題和通則都沒有處理這條，也沒有說明為何保留。它與 principle 的內容重複這一點也沒有處理。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-6",
  "first_round_finding": {
   "element": "scope.addressees_zh / scope.support",
   "problem_type": "missing_reading",
   "explanation_zh": "「為人子者」是策展者加的概括，朱熹沒有這樣界定受話者。所引 evidence 只有「是時三家僭禮，故夫子以是警之」，沒有涵蓋後半句「然語意渾然，又若不專為三家發者」，而 statement 的「語意不專為三家而發」正是來自這後半句。另外，孟懿子本人屬三家之一（仲孫氏），scope 沒有交代他是直接對話者。",
   "suggested_fix_zh": "evidence 補上「然語意渾然，又若不專為三家發者」。addressees 註明直接對象是孟懿子（三家之一），「為人子者」標為從「人之事親」概括而來。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "evidence 已補上「孟懿子，魯大夫仲孫氏」和「然語意渾然，又若不專為三家發者」，addressees 也交代了孟懿子就是仲孫氏。但「為人子者」仍是整理者的概括，句子結構卻把它寫成朱熹推出的結論（「所以也可通於一般為人子者」），沒有照建議標明它是從「人之事親」概括出來的。見新問題。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "evidence 已補上「然語意渾然，又若不專為三家發者」，並註明孟懿子即仲孫氏，保留「若」的推測語氣和主次。但「所以也可通於一般為人子者」中的「為人子者」仍是整理者的概括，朱注只說「人之事親」和「不專為三家」，修訂版沒有標明這是概括而來。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-7",
  "first_round_finding": {
   "element": "known_issues_zh / interpretation_status",
   "problem_type": "missing_reading",
   "explanation_zh": "所附翻譯把「無違」譯成 “not being disobedient”，這是最直接的「不違抗」讀法，和朱熹「不背於理」的讀法有張力。孔子原文也只明說「生事、葬、祭以禮」。known_issues_zh 是空陣列，沒有提到直白讀法（不違親命）與朱熹讀法並存。朱熹把「無違」解成「不背於理」，已經是一層詮釋。",
   "suggested_fix_zh": "在 known_issues_zh 註明：「無違」字面（含所附英譯）可讀為不違抗，朱熹改讀為「不背於理」，這是理學式的詮釋，與字面讀法並存。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 第二條已註明「理」屬朱熹理學框架、孔子原文沒有「理」字，alternatives 也連到 clm.an0205.a。但沒有明說所附英譯 \"not being disobedient\"（字面的「不違抗」讀法）和朱熹「不背於理」讀法之間有張力。alternatives 指向的主張內容不在本檔，無法確認是否已經涵蓋這一點。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍只有兩條，都沒有提到「無違」字面可讀為「不違抗」（附譯 not being disobedient），而朱熹改讀為「不背於理」。curator 沒有說明不採納的理由。alternatives 指向 clm.an0205.a，可能就是承載字面讀法的主張，但本次材料中看不到它的內容，無法確認，也不能代替已知問題的說明。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "scope.addressees_zh（「所以也可通於一般為人子者」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "朱注原文是「然語意渾然，又若不專為三家發者，所以為聖人之言也」。「所以」帶出的是「這就是它之所以成為聖人之言的原因」，不是「所以也可通於一般為人子者」。修訂後的句子用「朱熹以為……但又說……所以也可通於一般為人子者」一氣串下，讀者會以為「通於一般為人子者」是朱熹自己的結論，其實這是整理者的概括（可從「人之事親」推得），朱注沒有這樣說。這一句仍掛在 layer=tradition_commentary 下。",
   "suggested_fix_zh": "改成「朱熹以為孔子當時主要是警示僭禮的三家（孟懿子即仲孫氏），但又說語意渾然，『若』不專為三家而發，並稱此所以為聖人之言」。「可通於一般為人子者」另標〔整理者推論〕，可以放進 known_issues_zh 或 conditions，不要寫成朱熹的話。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "claim_type: action_obligation / principle.statement_zh",
   "problem_type": "classification",
   "explanation_zh": "修訂後的 principle 由兩部分組成：一是「無違」的語義界定（不背於理），二是孔子為什麼告訴樊遲的敘事性說明（因懿子未達，恐其誤以從親之令為孝）。兩部分都不是行為義務的陳述。原來帶有規範性的「而不是順從父母的命令」已刪掉，主張類型卻仍標 action_obligation。真正的行為要求（事親生死皆以禮、只做分所得為者）散在 justifications 和 consequences 裡，principle 本身沒有明寫。",
   "suggested_fix_zh": "principle 補上規範性的核心句，例如「事親（生、葬、祭）都應依禮，不背於理」，可引經文「生，事之以禮……」以及注文「禮，即理之節文也」。動機說明可以改放到 justifications 或 notes。否則就重新考慮 claim_type 是否合適。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "principle.statement_zh（「又不再發問」）",
   "problem_type": "mistranslation",
   "explanation_zh": "朱注「未達而不能問」的「不能問」，意思是懿子沒能（不懂得）追問。「不再發問」只說他沒有接著問，把「不能」這層能力或領會上的不足淡化了。和前面的「未達」合起來看，朱熹的意思是懿子既沒聽懂，也沒有能力追問，所以孔子才轉告樊遲。這是輕微的語氣偏移。",
   "suggested_fix_zh": "改為「孔子因孟懿子沒有理解、也不能再追問」，或直接寫作「未達而不能問」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.statement_zh（「（以禮為準）」）與 principle.support.evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "principle 用括號把「不背於理」等同於「以禮為準」，但所附 evidence 只有「無違，謂不背於理」和樊遲那句，沒有任何引文把理和禮連起來。這個連結出自注文「禮，即理之節文也」，只列在 justifications[0] 的證據裡。principle 本身的證據支持不了這個括號。",
   "suggested_fix_zh": "principle.support.evidence 補上「禮，即理之節文也」，或刪去括號，改由 justifications[0] 負責交代理和禮的關係。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "justifications[1].statement_zh（胡氏：「該做而不做、不該做而做」）",
   "problem_type": "mistranslation",
   "explanation_zh": "胡氏原文是「得為而不為，與不得為而為之」。「得為」是「可以做／被允許做」，「不得為」是「不可以做／不被允許做」。修訂版譯成「該做而不做、不該做而做」，把「允許」改成了「應當」，帶有義務的意思。同一條 statement 末句「只做名分上可以做的事」譯對了「所得為」，所以前後用詞不一致。這也影響 claim_type（action_obligation）下對胡氏的義務性解讀。",
   "suggested_fix_zh": "改成「可以做卻不做，與不可以做卻去做，同樣算不孝」，與末句「只做所得為（可以做）的事」一致。另可把「名分」改成較中性的「分限」。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "principle.statement_zh（「不再發問」）",
   "problem_type": "mistranslation",
   "explanation_zh": "朱注是「懿子未達而不能問」。「不能問」說的是他沒有能力或條件追問。修訂版改成「不再發問」，變成對行為的描述，意思略有不同。按原文，孟懿子先問了孝，聽到「無違」後沒有再追問，「不再」大致可以解釋，但已經是整理者改寫，不是貼近原文的轉述。",
   "suggested_fix_zh": "改回貼近原文的「未能理解、又不能（進一步）發問」。"
  }
 },
 {
  "item": "N7",
  "new_issue": {
   "element": "principle.statement_zh（「以禮為準」）與 justifications[0].statement_zh（「依禮就是不背於理」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "principle 的括號「（以禮為準）」和 justifications[0] 後半「依禮就是不背於理」，是把朱注「無違，謂不背於理」、「禮，即理之節文也」和經文「以禮」三處連接起來的推論。引用的 evidence 只能支持「禮是理的節文」和「無違是不背於理」，沒有一句朱熹直接說「依禮就是不背於理」。這個連接放在 tradition_commentary 層，寫法好像是朱熹的話，但實際是整理者的橋接。",
   "suggested_fix_zh": "principle 去掉括號，或標明「整理者由『禮即理之節文』連結」。justifications[0] 的 statement 縮小到「禮是理的節文」，橋接推論放進 known_issues 並標〔整理者推論〕。"
  }
 },
 {
  "item": "N8",
  "new_issue": {
   "element": "scope.addressees_zh（「所以也可通於一般為人子者」「孟懿子即仲孫氏」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "「為人子者」不在朱注裡，朱注只說「人之事親」和「語意渾然，又若不專為三家發者」，而「所以」把朱熹的推測連到整理者自己的概括。另外，提供的文本只說孟懿子是仲孫氏，並單獨說「是時三家僭禮」，沒有明說仲孫氏屬於三家。括號放在「三家」之後，讀起來好像文本已經建立這個連結。這些問題不嚴重，但修訂版原本要保留朱注的語氣。",
   "suggested_fix_zh": "把「為人子者」註明為整理者從「人之事親」概括，或改成「可通於一般事親者」。把括號改成「（孟懿子，魯大夫仲孫氏）」，不暗示他屬於三家。"
  }
 }
]
```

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
