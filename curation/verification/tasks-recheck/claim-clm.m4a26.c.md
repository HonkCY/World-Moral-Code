# Re-check of revised claim: clm.m4a26.c

## The REVISED claim
```json
{
 "id": "clm.m4a26.c",
 "segment_ids": [
  "mencius.4A.26"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "朱熹／范氏：不告是權，權非體道者不能用",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.m4a26.zhuxi.quan",
   "int.m4a26.fanshi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹（含所引范氏）"
 },
 "principle": {
  "statement_zh": "稟告是禮，不稟告是權（朱熹）；常道人人可守，權只有體道者能用，而且出於不得已（范氏）。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhuxi.quan",
     "quote": "告者禮也。不告者權也。"
    },
    {
     "interpretation_id": "int.m4a26.fanshi",
     "quote": "常道人皆可守，權非體道者不能用也。蓋權出於不得已者也"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "范氏：道有正有權；正是萬世之常，權是一時之用。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "天下之道，有正有權。正者萬世之常，權者一時之用。"
     }
    ]
   },
   "kind": "conceptual_definition"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "范氏：若父非瞽瞍、子非大舜，而想不告而娶，就是天下的罪人。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。"
     }
    ]
   },
   "outcome_type": "moral_evaluation",
   "direction": "if_violated"
  }
 ],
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
 "exceptions": [
  {
   "statement_zh": "范氏以舜的處境（父為瞽瞍、子為大舜）作為「不告」可以成立的情形；處境不同而想不告而娶，就不成立。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "若父非瞽瞍，子非大舜"
     }
    ]
   }
  }
 ],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m4a26.a",
  "clm.m4a26.b"
 ],
 "known_issues_zh": [],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "合併候選 c3（朱熹）與 c4（范氏，集注所引，同一社群）。這筆把原文的例外收窄——詮釋改變了例外的範圍。第二輪（獨立複核後）修訂：原則補上范氏「權非體道者不能用」「出於不得已」的引文；「正／權」改標為范氏語；刪去「援引此例」「常人」「極端處境」等整理者用語。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh（「權只屬於不得已且能體道的人」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的引文只有「告者禮也。不告者權也。」和「若父非瞽瞍…則天下之罪人也。」，這兩句都沒有說到「權只屬於不得已且能體道的人」。這個限定出自范氏同段的另外兩句：「權非體道者不能用也」和「蓋權出於不得已者也」。int.m4a26.fanshi 的逐字摘錄沒有收這兩句，所以該陳述有文本依據，但引文沒有對應到它。",
  "suggested_fix_zh": "在 principle 的 evidence 裡補上「權非體道者不能用也」和「蓋權出於不得已者也」，並標明出自范氏，或把這部分拆成另一個有獨立引文的子主張。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "justifications[0].support.evidence（segment_id 與 role）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "「天下之道，有正有權…」實際是范氏的話，由朱熹《集注》轉引。這條證據卻只標 segment_id=mencius.4A.26 加 role=commentary，沒有指向 int.m4a26.fanshi。其他證據都用 interpretation_id，只有這一條標註方式不同，讀者看不出是誰的話，也容易誤當成朱熹自己的論述或孟子本文。layer 標 tradition_commentary 沒錯，但歸屬不清楚。",
  "suggested_fix_zh": "改用 interpretation_id=int.m4a26.fanshi。若 int.fanshi 沒收這句，就補進摘錄，或在 note 裡註明這是范氏語，經朱熹引用。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "exceptions[0].statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "陳述用引號寫「父如瞽瞍、子如大舜」，但原文是反面的「父非瞽瞍，子非大舜」，引號內是改寫，不是逐字引文。「極端處境」和「例外只在…才成立」也是策展者加上的詮釋。范氏只說「權出於不得已」，並說非體道者不能用，沒有說只限舜這種處境。此外，這條例外漏了范氏同時要求的「體道者」條件。",
  "suggested_fix_zh": "改成貼近原文的寫法：范氏認為，不是瞽瞍之父、大舜之子卻欲不告而娶者是罪人，權只限不得已且體道者。去掉引號，並刪除「極端處境」和「只在」這類加強語氣的詞。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "claimed_consequences[0].statement_zh（「援引此例」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "范氏原文是「若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」，條件是處境不同卻想不告而娶，沒有提到「援引此例」。「援引」是策展者加的行為描述，標題的「常人不可援引」也是同一處改寫。",
  "suggested_fix_zh": "改成「若非瞽瞍之子與大舜而欲不告而娶，則為天下之罪人」。標題的「援引」可改成較貼近原文的說法，或在 note 裡註明這是策展者的概括。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "scope（status=undetermined，note「原文未說明」）",
  "problem_type": "status_underclaim",
  "explanation_zh": "注疏其實有說明適用對象與條件。范氏說「常道人皆可守，權非體道者不能用」，所以常道對所有人，權只對體道且不得已者。這項主張自己的後果欄也把對象寫成「常人」，與 scope 的 addressees=null 互相矛盾。「原文未說明」的說法太弱，也沒有區分孟子本文與注疏。",
  "suggested_fix_zh": "把 scope 改成 interpretive，layer 為 tradition_commentary，addressees 填「人皆（常道）／體道者（權）」，並引「常道人皆可守，權非體道者不能用也」。note 可註明孟子本文本身確實沒有說明範圍。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "justifications 整體（遺漏朱熹自己的理由）",
  "problem_type": "missing_reading",
  "explanation_zh": "此主張標示讀者為「朱熹（含所引范氏）」，justifications 卻只有范氏的正／權定義。朱熹自己給的理由沒有收入：「舜告焉則不得娶，而終於無後矣」是不告為權的具體原因，「蓋權而得中，則不離於正矣」說明權仍不離正，「猶告，言與告同也」解釋「猶告」。因此這項主張偏重范氏對常人的禁止，朱熹對舜行為的辯護被省略。",
  "suggested_fix_zh": "補上朱熹自己的理由，例如「告則不得娶而無後」和「權而得中則不離於正」，各自附 int.m4a26.zhuxi.quan 或原注的引文。若這些屬於另一個主張，就在 known_issues 註明本主張只涵蓋範圍較窄的一面。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 7,
  "element": "known_issues_zh（空）／reading.label_zh",
  "problem_type": "other",
  "explanation_zh": "int.m4a26.fanshi 的標頭註明「范氏（集注所引；身分本輪未考定）」，可見范氏身分尚未確定。此主張卻把范氏合併在「朱熹（含所引范氏）」之下，known_issues 為空，沒有交代這個不確定性。另外，朱熹引范氏只代表他認可其說，不等於這是朱熹自己的主張。",
  "suggested_fix_zh": "在 known_issues_zh 補一句：范氏身分未考定，內容經朱熹《集注》引用，是否等同朱熹自己的立場並未明說。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh（「權只屬於不得已且能體道的人」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這半句來自范氏「常道人皆可守，權非體道者不能用也。蓋權出於不得已者也」，原文確實有，但 principle 的 evidence 只引了朱熹「告者禮也。不告者權也。」和范氏最後一句，沒有引到支持這半句的文字。另外，范氏說的是「權出於不得已」，指的是處境不得已，不是說「不得已的人」；把「不得已」和「體道者」並列成同一種人的資格，稍微改動了原意。",
  "suggested_fix_zh": "在 evidence 裡補上「常道人皆可守，權非體道者不能用也。蓋權出於不得已者也」（標成范氏、集注所引），並把敘述改成「權只能由體道的人在不得已的情況下使用」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh（「若不是舜那樣的處境」）",
  "problem_type": "other",
  "explanation_zh": "范氏的條件有兩個：「父非瞽瞍」（處境）和「子非大舜」（當事人的德性）。principle 只寫「舜那樣的處境」，省掉了當事人必須是大舜那樣的人這個條件。exceptions 有保留兩個條件，所以 principle 和 exceptions 的寫法前後不一致。",
  "suggested_fix_zh": "改成「若父親不是瞽瞍那樣、自己也不是大舜那樣的人，卻要不告而娶，就是天下的罪人」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications[0].support.evidence（「天下之道，有正有權…」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "這句是集注引用的范氏，不是朱熹本人說的。evidence 只寫了 segment_id mencius.4A.26 / role commentary，沒有標出說話的人，容易被讀成朱熹自己的話。而且 int.m4a26.fanshi 這筆摘錄只收了最後一句，這段話沒有對應的 interpretation_id。",
  "suggested_fix_zh": "把出處明確標成「范氏（集注所引）」；可以擴充 int.m4a26.fanshi 的摘錄，讓它包含這句，再用 interpretation_id 引用。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "claimed_consequences[0].statement_zh（「常人援引此例」）",
  "problem_type": "invented_content",
  "explanation_zh": "范氏原文是「若父非瞽瞍，子非大舜，而欲不告而娶」，沒有「援引此例」（拿舜的例子當藉口）這層意思。「常人」也是整理者的概括：范氏的條件是父非瞽瞍、子非大舜，不是籠統的「常人」。",
  "suggested_fix_zh": "改成「若父非瞽瞍、子非大舜，而想不告而娶，即為天下之罪人」，貼近原文，不要加上「援引此例」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "exceptions[0].statement_zh（「父如瞽瞍、子如大舜」「極端處境」）",
  "problem_type": "other",
  "explanation_zh": "范氏用的是專名「瞽瞍」「大舜」，沒有說「如」。這可以讀成只限舜這個歷史個案，也可以讀成凡是類似處境都適用。把「非」改寫成「如」，等於選了類推的讀法，卻沒有說明。「極端處境」也是整理者自己加的形容詞。",
  "suggested_fix_zh": "保留原文措辭「父為瞽瞍、子為大舜」，並在 note 裡註明：這個例外是只限舜本人，還是可以類推到相似處境，原文沒有定論。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "scope（status: undetermined, note「原文未說明」）",
  "problem_type": "status_underclaim",
  "explanation_zh": "這筆主張是依朱熹／范氏的讀法立的，而范氏明白說了適用對象：「常道人皆可守」（守禮、要稟告，是對所有人的要求），「權非體道者不能用」（只有體道的人能用權）。只因為《孟子》原文沒說，就把 scope 標成 undetermined，混淆了 primary_text 和 tradition_commentary 兩個層級。",
  "suggested_fix_zh": "把 addressees_zh 寫成「一般人（須守常道、稟告而娶）；能用權者限於體道者」，status 改成 interpretive、layer 改成 tradition_commentary，並引用范氏的原句。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 7,
  "element": "assumptions（空）",
  "problem_type": "missing_reading",
  "explanation_zh": "這個讀法有幾個前提，提供的文本裡都寫明了，卻沒有列出來：(1) 趙氏說「三者之中，無後為大」，也就是無後是最大的不孝；(2) 朱熹說「舜告焉則不得娶，而終於無後矣」，也就是稟告就娶不成，所以才有不得已的處境。這兩點正是「不告」可以算作權的理由。",
  "suggested_fix_zh": "在 assumptions 補上這兩個前提，分別標出趙氏和朱熹，layer 都是 tradition_commentary。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 8,
  "element": "principle / justifications（遺漏朱熹「權而得中，則不離於正」「猶告，言與告同也」）",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹沒有把「權」當成離開禮，而是說「權而得中，則不離於正」，並把「猶告」解成「與告同」。principle 只寫「稟告是禮，不稟告是權」，容易讓人以為禮和權互相對立，漏掉朱熹認為得中的權仍合於正這個關鍵限定。而且標題寫「朱熹／范氏」，把兩人的話合在一起，沒有分清哪一句是誰說的。",
  "suggested_fix_zh": "在 justifications 補上「蓋權而得中，則不離於正矣」（朱熹），並在敘述裡分別標出朱熹和范氏各自說的話。"
 }
]
```

## Curator's stated resolution
原則補上范氏「權非體道者不能用」「出於不得已」的引文；「正／權」改標為范氏語；刪去「援引此例」「常人」「極端處境」等整理者用語。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### mencius.4A.26/original
孟子曰：「不孝有三，無後為大。舜不告而娶，為無後也，君子以為猶告也。」

### mencius.4A.26/translation
Mencius said, 'There are three things which are unfilial, and to have no posterity is the greatest of them. Shun married without informing his parents because of this, lest he should have no posterity. Superior men consider that his doing so was the same as if he had informed them.'

### mencius.4A.26/commentary
趙氏曰：「於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。三者之中，無後為大。」
為無之為，去聲》。舜告焉則不得娶，而終於無後矣。告者禮也。不告者權也。猶告，言與告同也。蓋權而得中，則不離於正矣。范氏曰：「天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。」

### int.m4a26.fanshi  (interpreter: 范氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。

### int.m4a26.zhaoqi  (interpreter: 趙岐（東漢）——本輪只經朱熹集注轉引; community: ic-zhaoqi-zhangju; location: mencius.4A.26)
於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。

### int.m4a26.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
告者禮也。不告者權也。
