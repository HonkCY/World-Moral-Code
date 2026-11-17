# Re-check of revised claim: clm.m4a26.b

## The REVISED claim
```json
{
 "id": "clm.m4a26.b",
 "segment_ids": [
  "mencius.4A.26"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.m4a26.zhaoqi"
  ],
  "community": "ic-zhaoqi-zhangju",
  "label_zh": "趙岐（經朱熹轉引）"
 },
 "principle": {
  "statement_zh": "依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "趙岐說明第三項：不娶無子，會斷絕先祖的祭祀。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "不娶無子，絕先祖祀"
     }
    ],
    "note_zh": "趙岐沒有明說「無後最重」的理由就是斷絕祭祀；兩者的因果連結是整理者的推論。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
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
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "後嗣負有延續祖先祭祀的責任。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "絕先祖祀"
     }
    ]
   },
   "kind": "social_order"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m4a26.a",
  "clm.m4a26.c"
 ],
 "known_issues_zh": [
  "第一項「阿意曲從，陷親不義」說明：在這條詮釋裡，盲目順從本身就是不孝——可與論語 2.5「無違」的讀法對照。"
 ],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "候選 c5。注意傳遞路徑：趙岐的話是經朱熹《集注》轉引而來，本輪沒有讀到趙岐《孟子章句》原本。第二輪（獨立複核後）修訂：刪去「無後最重是因為斷絕祭祀」的因果說法。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "justifications[0]：無後所以最重，是因為會斷絕先祖的祭祀",
  "problem_type": "invented_content",
  "explanation_zh": "所附引文「不娶無子，絕先祖祀」只是在描述第三項不孝的內容與後果。提供的文本中，趙岐只說「三者之中，無後為大」，沒有說「之所以最大是因為絕祀」。朱熹注文也沒有給出這個理由。「因為」這個因果關係是策展者補上的，卻標成 tradition_commentary／interpretive，等於把推論當成注疏所說。另外，這段引文本身沒有包含「無後為大」這句，無法支持「最重」這個前提。",
  "suggested_fix_zh": "二選一：(1) 刪除此 justification；(2) 保留，但把 layer 改為 model_inference 或 curator，status 改為 unsupported 或 undetermined，並註明「趙岐只列出三項並說無後為大，未明說原因，因果為推論」。若要引用，應補上「三者之中，無後為大」作證據。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "assumptions[0]：後嗣負有延續祖先祭祀的責任",
  "problem_type": "layer_mislabel",
  "explanation_zh": "證據引文「絕先祖祀」只說明娶妻無子的後果是祭祀斷絕。「後嗣負有責任」雖然可以從「列為不孝」推出，但注疏沒有明說，是隱含前提的推論。把它標成 tradition_commentary 且 interpretive，會讓人以為趙岐或朱熹直接陳述了這項責任。",
  "suggested_fix_zh": "把 layer 改為 model_inference，並註明「由『列為不孝』推得，注疏未明言」。或者把證據換成整句三不孝，並在 note 中說明這是隱含前提。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "known_issues_zh：與論語 2.5「無違」對照，且說「盲目順從本身就是不孝」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "提供的原文、翻譯與注疏中都沒有論語 2.5 或「無違」，這個對照無法由所給材料驗證，屬於外部補充。此外，趙岐說的是「阿意曲從，陷親不義」，被列為不孝的是「順從而使親陷於不義」這個後果，不是「盲目順從本身」。「本身」二字讀得比文本寬。",
  "suggested_fix_zh": "刪掉論語 2.5 的比較，或標明這是策展者的跨文本聯想、需另附該文本。把句子改成「趙岐把『迎合父母而使其陷於不義』列為不孝，重點在使親陷不義」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "claim_type: action_prohibition 與 principle 的界定",
  "problem_type": "classification",
  "explanation_zh": "三不孝是在說明哪些行為算不孝（分類或定義），不是直接的禁令。孟子原文也是「不孝有三，無後為大」的陳述。第三項「不娶無子」更像是對未盡責任的評價，不是明確的禁止行為。這個 claim_type 勉強可以接受，但不夠貼切。",
  "suggested_fix_zh": "若 schema 有定義性或評價性的類型，改用該類型；否則在註記中說明此處把「列為不孝」當作隱含禁止。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "principle 與整體 claim：遺漏趙岐「三者之中，無後為大」",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹所引趙氏的完整注文包含「三者之中，無後為大」。這是趙岐把孟子「無後為大」落實到三項之中的關鍵一句，本 claim 的 principle 與證據都沒有收入。這句正是上面那個 justification 想表達的內容，卻沒有拿來當證據。",
  "suggested_fix_zh": "在 principle 的證據中補上「三者之中，無後為大」，或另立一個 claim 記錄趙岐把「無後」排為最重。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "justifications[0]",
  "problem_type": "layer_mislabel",
  "explanation_zh": "趙岐原句「不娶無子，絕先祖祀，三也」只是描述第三項不孝的內容，並沒有說「無後之所以最重，是因為斷絕祭祀」。排序「三者之中，無後為大」只出現在朱熹轉引的趙氏語和孟子原文中，所引證據裡並沒有這句話。把「絕祀」當作「最重」的理由，是整理者把兩句連起來推出來的，不是注文本身講的因果。標成 tradition_commentary／interpretive，會讓人以為趙岐明說了這層理由。",
  "suggested_fix_zh": "把層級改成 model_inference（或 curator），並註明這是推論。證據要補上排序的出處：朱熹集注轉引的「三者之中，無後為大」，以及原文的「無後為大」。也可以把陳述改寫成「趙岐把無後界定為斷絕先祖祭祀；至於它為什麼最重，注文沒有直接說明」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "scope",
  "problem_type": "wrong_scope",
  "explanation_zh": "scope 寫成 undetermined，並註記「原文未說明」。但趙岐的注文對第二項明確加了條件「家貧親老」，也就是只有在家貧、親老的情況下不為祿仕才算不孝。第一項的不孝也有限定，要「陷親不義」才成立。這些適用條件在注文裡說得很清楚，所以「未說明」的判斷有誤。",
  "suggested_fix_zh": "在 conditions_zh 寫明：第二項以「家貧親老」為條件；第一項以「陷親不義」為成立要件。層級設為 tradition_commentary，status 設為 explicit（就趙注而言），證據引「家貧親老，不為祿仕」和「阿意曲從，陷親不義」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "known_issues_zh[0]",
  "problem_type": "unsupported_statement",
  "explanation_zh": "註記說在這條詮釋裡，「盲目順從本身就是不孝」。趙岐的原文是「阿意曲從，陷親不義」：構成不孝的是曲從而讓父母陷於不義，並不是說順從本身就是不孝。這個說法把成立條件拿掉了，講得太強。另外，論語 2.5「無違」不在提供的材料內，這個對照屬於整理者自己的評論，沒有文本根據可以核對。",
  "suggested_fix_zh": "改成：「在此詮釋中，順從父母意志而使其陷於不義，即構成不孝。」與論語 2.5 的對照，要標明是 curator 的比較性備註，或者等引入該段原文後再寫。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "exceptions / 整體範圍",
  "problem_type": "missing_reading",
  "explanation_zh": "孟子原文和朱熹、范氏的注都處理了舜「不告而娶」的事例：為了避免無後，可以不告父母而娶，屬於「權」。范氏還明確限定，只有在「父非瞽瞍，子非大舜」這類情況以外，不告而娶才是罪。這條 claim 談的是三不孝，其中「無後為大」跟這個權變直接相關，但 claim 完全沒有提，也沒有交代這一點是否放在姊妹條目處理。",
  "suggested_fix_zh": "在 known_issues_zh 加一則說明：本條只記錄趙岐對「三不孝」的列舉；舜不告而娶的「權」以及范氏的限定，見另一條 claim（請標出 id）。如果沒有這樣的條目，就要補上。"
 }
]
```

## Curator's stated resolution
刪去「無後最重是因為斷絕祭祀」的因果說法。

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
