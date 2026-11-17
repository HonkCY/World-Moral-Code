# Re-check of revised claim: clm.an0205.b

## The REVISED claim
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
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "合併候選 c2（朱熹）與 c3（胡氏）：胡氏為集注所引，屬同一詮釋社群。第二輪（獨立複核後）修訂：刪去「刻意讓樊遲追問」（朱注說的是孔子主動告訴樊遲）；適用範圍保留朱注「若」的推測語氣與主次；把「理學前提」的定位移到已知問題，標為整理者判斷。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh（「孔子刻意讓樊遲追問」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "朱熹原文是「夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之」。意思是孔子主動把這件事告訴樊遲，用來闡發這句話。注疏沒有說孔子「刻意讓樊遲追問」。追問是樊遲自己問的（原文「何謂也」）。「刻意」和「讓…追問」是策展者加上的設計意圖，朱熹文本裡沒有。",
  "suggested_fix_zh": "改成貼近原文的說法：「孔子因懿子未能理解又不會發問，恐怕他誤以從親之令為孝，所以特地告訴樊遲，藉此把意思闡發出來」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.statement_zh（「而不是順從父母的命令」）",
  "problem_type": "status_overclaim",
  "explanation_zh": "朱熹只正面說「無違，謂不背於理」，並說孔子擔心懿子「以從親之令為孝」。他沒有明說「無違不是順從親命」，這句是從他的擔憂推出來的反面表述。標題與 principle 都把它寫成朱熹的直接主張，語氣比文本強。status 標 interpretive 大致可以，但最好標明這是推論，而不是朱熹的直接斷言。",
  "suggested_fix_zh": "在 principle 或 known_issues 裡註明「『不是順從親命』是從朱熹『恐其以從親之令為孝』推得」。標題可改成「朱熹：『無違』是不背於理，並防止誤作從親之令」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "justifications[1]（胡氏：孝心雖無窮，名分卻有限）",
  "problem_type": "other",
  "explanation_zh": "statement 的前半（「孝心雖無窮，名分卻有限」）沒有出現在所引的 evidence 裡。引文只有 int.an0205.hushi 的「得為而不為，與不得為而為之，均於不孝」。前半句只在 zhuxi-commentary 的整段文字中才有。另外，「分」譯成「名分」略有加字。胡氏「所謂以禮者，為其所得為者而已矣」這句最直接扣回「以禮」，卻沒被引用。",
  "suggested_fix_zh": "evidence 補上「心雖無窮，而分則有限」和「所謂以禮者，為其所得為者而已矣」，或把 statement 縮小到只涵蓋已引的那一句。「名分」改成「本分／分限」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "claimed_consequences[0]",
  "problem_type": "classification",
  "explanation_zh": "「自始至終一於禮而不苟，其尊親也至矣」是朱熹對孝行的評價，也就是這樣做就算達到尊親的極致。它不是行為後果（outcome）。outcome_type 標 character、direction 標 if_followed，會讓人以為文本主張了某種結果。此外，這與 principle 的核心是同一件事（依禮事親），算是重複計入。",
  "suggested_fix_zh": "改成 conceptual_definition 或 evaluative 類的 justification，或在 outcome_type 加註「評價而非因果後果」。若文本沒有真正的後果，可把 claimed_consequences 留空。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "assumptions[0]（禮與理一致——理學的前提，不在孔子原文）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "statement 裡有兩個判斷：「這是理學的前提」和「不在孔子原文」。它們是策展者或模型的後設判斷，所附 evidence 只有朱熹的「禮，即理之節文也」，無法支持。整條卻標 layer=tradition_commentary。此外，這條 assumption 和 justifications[0] 用同一句引文，等於把同一證據同時當作理由和前提。kind 標 metaphysical 也偏重，朱熹這句更像概念定義。",
  "suggested_fix_zh": "把「理學的前提／不在孔子原文」拆出來，標成 curator 或 model_inference 層。assumption 本身只保留「禮是理的節文」，並與 justifications[0] 合併或明確區分。kind 改為 conceptual 或 definitional。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "scope.addressees_zh / scope.support",
  "problem_type": "missing_reading",
  "explanation_zh": "「為人子者」是策展者加的概括，朱熹沒有這樣界定受話者。所引 evidence 只有「是時三家僭禮，故夫子以是警之」，沒有涵蓋後半句「然語意渾然，又若不專為三家發者」，而 statement 的「語意不專為三家而發」正是來自這後半句。另外，孟懿子本人屬三家之一（仲孫氏），scope 沒有交代他是直接對話者。",
  "suggested_fix_zh": "evidence 補上「然語意渾然，又若不專為三家發者」。addressees 註明直接對象是孟懿子（三家之一），「為人子者」標為從「人之事親」概括而來。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 7,
  "element": "known_issues_zh / interpretation_status",
  "problem_type": "missing_reading",
  "explanation_zh": "所附翻譯把「無違」譯成 “not being disobedient”，這是最直接的「不違抗」讀法，和朱熹「不背於理」的讀法有張力。孔子原文也只明說「生事、葬、祭以禮」。known_issues_zh 是空陣列，沒有提到直白讀法（不違親命）與朱熹讀法並存。朱熹把「無違」解成「不背於理」，已經是一層詮釋。",
  "suggested_fix_zh": "在 known_issues_zh 註明：「無違」字面（含所附英譯）可讀為不違抗，朱熹改讀為「不背於理」，這是理學式的詮釋，與字面讀法並存。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "justifications[1]（胡氏）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "陳述前半「孝心雖無窮，名分卻有限」出自集注所引胡氏全文「人之欲孝其親，心雖無窮，而分則有限」，但所附 evidence 只引了 int.an0205.hushi 的「得為而不為，與不得為而為之，均於不孝」，該摘錄並不包含「心無窮／分有限」一句。另外，胡氏把這段話和禮連起來的關鍵句「所謂以禮者，為其所得為者而已矣」也沒有收入，所以這條理由和「以禮」之間的連結在證據中看不出來。把「分」解為「名分」雖然合理，但屬於詮釋，原句只寫「分」。",
  "suggested_fix_zh": "evidence 加入 analects.02.05/zhuxi-commentary 中胡氏的完整引文，至少補上「心雖無窮，而分則有限」和「所謂以禮者，為其所得為者而已矣」；或者把陳述縮減到 int.an0205.hushi 摘錄實際能支持的範圍。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "scope.addressees_zh",
  "problem_type": "status_overclaim",
  "explanation_zh": "朱注原文是「然語意渾然，又若不專為三家發者」，用「若」表示推測、保留語氣，紀錄寫成「語意不專為三家而發」，把語氣說死了。朱注的主述是「是時三家僭禮，故夫子以是警之」，紀錄卻寫成「亦藉此警示」，主次倒了過來。此外，evidence 只引了警三家的前半句，支持「為人子者」普遍適用的後半句（語意渾然…）完全沒有引。朱注也指出孟懿子本人就是三家之一（仲孫氏），直接受話對象正是僭禮者，scope 沒有反映這一點。",
  "suggested_fix_zh": "改寫為「朱熹以為孔子當時主要是警示僭禮的三家（孟懿子即仲孫氏），但又認為語意渾然，『若』不專為三家而發，故亦可通於一般為人子者」，並在 evidence 補上「然語意渾然，又若不專為三家發者」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.statement_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "「孔子刻意讓樊遲追問」比朱注說得重。朱注是「夫子以懿子未達而不能問…故語樊遲以發之」，意思是孔子主動告訴樊遲，以便把意思闡發出來；原因同時包括懿子沒聽懂、又不能再問。紀錄省略了「未達而不能問」，又加上「刻意讓…追問」，把動機說得比原文更具體。另外，朱注說的是怕懿子「以從親之令為孝」，也就是把從親之令當成孝的全部或定義。紀錄寫成「而不是順從父母的命令」這種二分對立，排他性比原文強。",
  "suggested_fix_zh": "改為「孔子因懿子未達又不能再問，恐其誤以從親之令為孝，故告樊遲以闡發其義」；把「而不是順從父母的命令」改為「不可把順從親命當成孝」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "assumptions[0]",
  "problem_type": "layer_mislabel",
  "explanation_zh": "「理學的前提」是策展者自己的思想史定位，提供的文本裡沒有任何「理學」字樣，卻和朱注引文一起標成 tradition_commentary。「不在孔子原文」可以從原文核對，但屬於策展者的判斷。另外，這條假設和 justifications[0] 用的是同一句證據「禮，即理之節文也」，內容重複。",
  "suggested_fix_zh": "把「理學的前提」這個定位另標為 curator 層，或刪去；並考慮把 justifications[0] 和這條假設合併，或區分兩者的作用（一個是定義，一個是形上預設）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "claimed_consequences[0]",
  "problem_type": "classification",
  "explanation_zh": "朱注「其尊親也至矣」是對「一於禮而不苟」的評價，意思是這樣做就是尊親的極致，說的是對父母的尊敬達到最高，並不是行為者品格上的後果。outcome_type 標成 character，根據不足。",
  "suggested_fix_zh": "改用表示關係／評價的 outcome_type（例如 relational 或 evaluative），或在說明中註明這是朱熹的評價語，不是因果後果。"
 }
]
```

## Curator's stated resolution
刪去「刻意讓樊遲追問」（朱注說的是孔子主動告訴樊遲）；適用範圍保留朱注「若」的推測語氣與主次；把「理學前提」的定位移到已知問題，標為整理者判斷。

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
