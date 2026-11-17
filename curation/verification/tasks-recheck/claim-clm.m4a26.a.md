# Re-check of revised claim: clm.m4a26.a

## The REVISED claim
```json
{
 "id": "clm.m4a26.a",
 "segment_ids": [
  "mencius.4A.26"
 ],
 "tradition": "confucianism",
 "claim_type": "value_ranking",
 "title_zh": "不孝有三，無後為大；舜不告而娶",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "不孝有三種，其中以沒有後嗣最為嚴重。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.4A.26",
     "role": "original",
     "quote": "不孝有三，無後為大。"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": null,
  "support": {
   "status": "undetermined",
   "layer": "curator",
   "evidence": [],
   "note_zh": "原文未限定對象；「不孝」一詞隱含子女身分，這是整理者推論。"
  }
 },
 "exceptions": [
  {
   "statement_zh": "舜沒有先稟告父母就娶妻，為的是避免無後；君子認為這等於稟告了。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.26",
      "role": "original",
      "quote": "舜不告而娶，為無後也，君子以為猶告也。"
     },
     {
      "segment_id": "mencius.4A.26",
      "role": "commentary",
      "quote": "為無之為，去聲"
     }
    ],
    "note_zh": "「為無後也」讀作「為了（避免）無後」，依朱注的讀音；把舜的做法看成「娶妻應告父母」的例外，是朱注「告者禮也。不告者權也」的框架（見 clm.m4a26.c），原文沒有用「例外」或「權」字。"
   }
  }
 ],
 "assumptions": [
  {
   "statement_zh": "娶妻前通常應稟告父母，所以「不告」才需要辯護。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "mencius.4A.26",
      "role": "commentary",
      "quote": "告者禮也。"
     },
     {
      "segment_id": "mencius.4A.26",
      "role": "commentary",
      "quote": "舜告焉則不得娶"
     }
    ],
    "note_zh": "原文只以「猶告」暗示。候選 c2 由模型推論並自標為模型推論；朱注有直接相關的話，所以改引朱注。"
   },
   "kind": "social_order"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.m4a26.b",
  "clm.m4a26.c"
 ],
 "known_issues_zh": [
  "「三」的具體內容不在原文：這是原文與詮釋層界線的典型例子。"
 ],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "合併候選 c1、c2。原文說「三」，卻沒有列出是哪三項；列舉出自趙岐（見 clm.m4a26.b），不得寫進原文層。第二輪（獨立複核後）修訂：例外的「為了避免」讀法與「例外」框架都註明出自朱注；前提改引朱注；適用對象清空。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.addressees_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "scope 的 addressees_zh 填了「為人子者」，但同一欄的 support 標為 undetermined、layer 為 curator、evidence 為空，備註還寫「原文未限定對象」。這個對象是策展者補上的，但欄位看起來像已確定的內容。「不孝」一詞雖然隱含子女身分，但提供的文本沒有明說適用對象。",
  "suggested_fix_zh": "把 addressees_zh 清空（null），或在 statement 中註明是策展者從「不孝」一詞推得的，status 維持 undetermined。若保留「為人子者」，應改成 interpretive / curator 並說明推導理由。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "exceptions[0]",
  "problem_type": "status_overclaim",
  "explanation_zh": "證據引文「舜不告而娶，為無後也，君子以為猶告也」確實在原文中，敘事內容也是 explicit。但「例外」這個框架，也就是舜的做法是對「娶妻應告父母」這條規範的例外，原文並沒有說。把它當成例外，其實來自注疏的「告者禮也，不告者權也」。整條標為 explicit / primary_text，等於把注疏的 禮／權 框架算進原文。",
  "suggested_fix_zh": "保留 explicit 只給敘事事實（舜不告而娶、為無後、君子以為猶告）。「構成例外」的判斷另列為 interpretive，並引用 zhuxi-commentary 的「告者禮也。不告者權也」，layer 標為 tradition_commentary。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "exceptions[0] (conditions omitted)",
  "problem_type": "missing_reading",
  "explanation_zh": "提供的注疏中，范氏曰明確限定這個例外的適用範圍：「權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。這條例外沒有記錄任何限制條件，讀者可能誤以為「為無後」就可以不告而娶。注疏明確提供的限定讀法被省略了。",
  "suggested_fix_zh": "在例外中補上條件說明，或另立 tradition_commentary 層的主張，註明范氏的限定：只有不得已、且像舜那樣的特殊處境才適用，否則為罪人。同時註明這是注疏的詮釋，不是《孟子》原文。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "assumptions[0].support",
  "problem_type": "layer_mislabel",
  "explanation_zh": "這條假設（娶妻前通常應稟告父母）標為 model_inference，evidence 為空。但提供的文本裡，朱熹注有直接相關的陳述「告者禮也」，「舜告焉則不得娶」也隱含同樣的前提。這個前提其實有注疏依據，卻被標成模型自己的推論，層級偏低。備註說原文「只以『猶告』暗示」，這點是準確的。",
  "suggested_fix_zh": "把 layer 改為 tradition_commentary，並在 evidence 中引用「告者禮也」（以及「舜告焉則不得娶」）。備註保留「原文僅以『猶告』暗示」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "interpretation_ids / justifications (omitted reading)",
  "problem_type": "missing_reading",
  "explanation_zh": "提供的文本中，趙氏注清楚給出「三」的內容（阿意曲從陷親不義、家貧親老不為祿仕、不娶無子絕先祖祀），也點出「無後」的理由是「絕先祖祀」。known_issues 只說「三的內容不在原文」，interpretation_ids 為空，justifications 也為空，這個注疏讀法在本主張裡完全沒有登記。這樣做對原文層本身沒有錯，但讀者看不到有現成的注疏讀法可對照。若別的主張已涵蓋，這裡也沒有交叉引用。",
  "suggested_fix_zh": "在 known_issues 中指出趙氏注提供了具體的三項，並連結對應的 interpretation 或另一條 tradition_commentary 層主張。「絕先祖祀」這個理由不要放進原文層的 justifications，應放在注疏層。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "exceptions[0]",
  "problem_type": "classification",
  "explanation_zh": "原文沒有把舜的事當成「無後為大」的例外。舜不告而娶「為無後也」，其實是在應用這條原則：避免無後比稟告父母更重要。它是「娶必告父母」這條規範的例外，可是 principle 沒有寫這條規範，只在 assumptions 以 model_inference 帶過。現在的寫法讓例外對不上它所屬的原則。再者，原文只記述舜的行為和君子的評價，把它定為「例外」或「權」是朱注的框架（「告者禮也。不告者權也」），卻被標成 explicit／primary_text。",
  "suggested_fix_zh": "改成「娶妻應告父母」這條規範的例外，或在 principle／value_ranking 中明寫比較對象：無後的嚴重性高於不告。原文的事實（舜不告而娶、君子以為猶告）維持 explicit／primary_text；「這是例外／權」的定性另列一筆，標 tradition_commentary（朱熹），引「告者禮也。不告者權也」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "exceptions[0]（例外的限制條件）",
  "problem_type": "missing_reading",
  "explanation_zh": "注疏明確限縮了這個例外，claim 卻完全沒有提。朱注說「蓋權而得中，則不離於正矣」；范氏說「權非體道者不能用也……若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。照注疏的讀法，例外只適用於父如瞽瞍、子如大舜的極端情況，一般人比照辦理就是罪人。少了這一點，讀者會以為原文支持「為了有後就可以不告而娶」這種一般性的許可。",
  "suggested_fix_zh": "在 exceptions[0] 加 conditions，或另立一筆 interpretation，標 tradition_commentary（朱熹引范氏），引「若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」，說明例外只限於極端情況、須是體道者才能用權。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "assumptions[0]",
  "problem_type": "status_underclaim",
  "explanation_zh": "「娶妻前通常應稟告父母」被標成 interpretive／model_inference，沒有附證據。但朱注明說「告者禮也」，還說「舜告焉則不得娶」，在注疏層有直接文字支持，不是模型自己推出來的。原文本身仍只是以「猶告」暗示。",
  "suggested_fix_zh": "layer 改為 tradition_commentary，evidence 加上 zhuxi-commentary 的「告者禮也」。如果要保留原文層的判斷，可以另註明：在 primary_text 層這仍是 interpretive，只以「猶告」暗示。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "known_issues_zh／reading.interpretation_ids",
  "problem_type": "missing_reading",
  "explanation_zh": "known_issues 指出「三」的內容不在原文，這一點正確。但提供的材料裡有趙岐的具體讀法（朱注引）：阿意曲從、陷親不義；家貧親老、不為祿仕；不娶無子、絕先祖祀。這條讀法也解釋了無後為何最重：「絕先祖祀」。claim 的 interpretation_ids 是空的，justifications 也是空的，等於漏掉注疏明確提供的讀法和理由。",
  "suggested_fix_zh": "新增一筆趙岐讀法的 interpretation，標 tradition_commentary。可在 justifications 加「無後則絕先祖祀」，標 tradition_commentary、status interpretive，並註明原文沒有給理由。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "exceptions[0].statement_zh（「為了避免無後」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "把「為無後也」讀成「為了避免無後」，是根據朱注「為無之為，去聲」的讀音判定（英譯也作 lest he should have no posterity）。原文字面也可以有別的讀法，這個解讀來自注疏與翻譯，卻整句標成 primary_text。",
  "suggested_fix_zh": "在 note_zh 註明「為」讀去聲（目的、原因）是依朱注，英譯亦同，並把 zhuxi-commentary 或 translation 列為輔助 evidence。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "scope",
  "problem_type": "other",
  "explanation_zh": "scope 的 status 是 undetermined，note 也說「原文未限定對象」，卻又填了 addressees_zh「為人子者」，前後不一致。「不孝」本身就預設對象是子女，可以算合理推論。另外，趙岐的讀法「不娶無子」以娶妻生子為內容，實際對象偏向男性子嗣，這一點也沒有交代。",
  "suggested_fix_zh": "status 改為 interpretive，layer 用 curator 或 model_inference，說明「為人子者」是從「不孝」的語義推出來的。可以加註：依趙岐的讀法，「無後」指不娶無子，對象偏向男性後嗣。"
 }
]
```

## Curator's stated resolution
例外的「為了避免」讀法與「例外」框架都註明出自朱注；前提改引朱注；適用對象清空。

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
