# Re-check of revised claim: clm.m4a17.b

## The REVISED claim
```json
{
 "id": "clm.m4a17.b",
 "segment_ids": [
  "mencius.4A.17"
 ],
 "tradition": "confucianism",
 "claim_type": "constitutive_rule",
 "title_zh": "朱熹：權而得中，是乃禮也",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.m4a17.zhuxi.quan"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹"
 },
 "principle": {
  "statement_zh": "「權」是秤錘，稱量輕重、往來移動以取中；權衡得中，本身就是禮。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a17.zhuxi.quan",
     "quote": "權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。"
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
   "note_zh": "原文未說明"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m4a17.a"
 ],
 "known_issues_zh": [
  "〔整理者推論〕把這句套到嫂溺，得出「援嫂不是違禮」；朱注在這一句沒有提到嫂，是依注文位置推得。",
  "本章後半「天下溺，援之以道」的政治論點（候選 c3、c4）本輪未收錄。"
 ],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "從候選 c2 的朱熹理由拆出：朱熹把「權」界定為禮本身，這是一條構成性的詮釋（什麼算作禮）。第二輪（獨立複核後）修訂：刪去「更高層次的禮」；秤錘的訓釋併入原則。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh（「而是更高層次的禮」）",
  "problem_type": "invented_content",
  "explanation_zh": "朱熹提供的引文只有「權而得中，是乃禮也」，是說權衡得中就是禮。文中沒有「更高層次」或「高於一般禮」的說法，這個層級區分是策展者加上去的。此外，「所以援嫂不是違禮」把朱熹對「權」的一般定義套到嫂溺的情境。這個應用只是推論，注疏引文並沒有明講。而且孟子原文把「禮也」和「權也」對舉，譯文也作 general rule 與 peculiar exigency。「更高層次的禮」等於把這組對舉改寫成上下層級，原文沒有這個意思。",
  "suggested_fix_zh": "刪去「更高層次的」，改寫為「權衡得中即是禮，故援嫂亦合於禮（朱熹之意）」。「援嫂不違禮」若保留，應標明是由朱注推出的應用，不是朱熹的原話。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "scope（status=undetermined, note_zh=「原文未說明」, conditions_zh=null）",
  "problem_type": "wrong_scope",
  "explanation_zh": "原文明確給出適用條件：「嫂溺則援之以手」，也就是情況危急、需要救人。譯文對應 peculiar exigency。朱注也有「援，救之也」。因此說原文未說明條件並不準確，條件至少可以寫成「嫂溺」這類危急救援的情境。另一方面，朱注第二、三段分辨了權的界限：天下溺要靠「道」，不能「枉道求合」。這其實界定了權不能擴及什麼。目前 scope 空白、exceptions 為空，都沒有反映這一點。known_issues 只說 c3、c4 未收錄，並沒有說明這個界限。",
  "suggested_fix_zh": "把 conditions_zh 改為「嫂溺（危急救援）之類的情境」，support 改為 primary_text 或 translation 層，狀態為 explicit。朱熹對權的界限（不可枉道求合）若不在本主張收錄，就在 known_issues 裡明說，不要寫成「原文未說明」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "justifications[0].kind=analogy",
  "problem_type": "classification",
  "explanation_zh": "所引朱注「權，稱錘也，稱物輕重而往來以取中者也」是對「權」字的詞義訓詁，不是類比推理。注文沒有以秤錘去論證援嫂合禮。把它標為 analogy，會讓人誤以為朱熹在作類比論證。另外陳述中的「取得平衡」是對「取中」的意譯，「取中」是取其中、取其適當，與「平衡」略有差異，但差異不大。",
  "suggested_fix_zh": "把 kind 改為 definition 或 lexical_gloss（若 schema 有此類）。陳述改為貼近原文的「秤量輕重、往來以取其中」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "claim_type=constitutive_rule 與 principle 的層級標示",
  "problem_type": "other",
  "explanation_zh": "principle 本身標為 tradition_commentary、interpretive，這個層級大致站得住腳。但陳述把朱注原句、對「援嫂」的應用推論、以及「更高層次」三者合成一句，讀者無法分辨哪些是朱熹說的，哪些是策展者推出來的。constitutive_rule 作為分類勉強可接受，因為「權而得中」被定義為「禮」，但這是朱熹對權的看法，不是孟子原文的看法。",
  "suggested_fix_zh": "把 principle 拆成兩層。第一層只放朱熹原句的忠實轉述（commentary 層）。第二層放對嫂溺的應用，標為 model_inference 或 curator。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "「所以援嫂不是違禮，而是更高層次的禮」中的「更高層次的禮」在所有提供文本中都找不到。朱熹只說「權而得中，是乃禮也」，意思是權衡得中本身就是禮，並沒有把禮分成高低層次，也沒有說權所成的禮高過「男女授受不親」這條常禮。這是策展者自己加的詮釋，卻放在 tradition_commentary 層，看起來像朱熹的說法。",
  "suggested_fix_zh": "刪掉「更高層次的禮」，改為貼近原文的說法：「權衡而得中，本身即是禮；故援嫂並非違禮。」如果要保留層級化的解讀，應另立一條 layer 為 model_inference 或 curator 的條目，並且不得以朱熹引文作為依據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle（與原文的張力）",
  "problem_type": "other",
  "explanation_zh": "孟子原文是把兩者並列對照：「男女授受不親，禮也；嫂溺援之以手者，權也」，字面上把「禮」和「權」當成兩回事。英譯也照這個區分譯成 general rule 和 peculiar exigency。朱熹的「權而得中，是乃禮也」則把權收進禮之中，和原文字面的對比有落差。目前條目只標 interpretive，known_issues 也沒有提到這層張力，讀者可能以為原文本身就主張「權即禮」。",
  "suggested_fix_zh": "在 known_issues_zh 加註：原文字面把禮與權對立並舉，朱熹把權重新納入禮，屬於注疏層的調和解讀，和原文的直接讀法不同，並且應和以原文為本的讀法（例如候選 a）交叉參照。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」，與原文不符。原文明白給出適用情境「嫂溺」，也就是急難、性命攸關、常禮與救人衝突的時刻；適用對象也很清楚，是男女授受之際，特指叔對嫂。朱熹注第三段又以「直己守道」「枉道殉人，徒為失己」為權設下界限：權不可枉道，也不可擴及以手援天下。這些都是能從文本得到的範圍與條件。",
  "suggested_fix_zh": "conditions_zh 填入「常禮（男女授受不親）與救急（嫂溺）衝突之時」，addressees_zh 填入「男子對嫂（男女之間）」，以原文「嫂溺援之以手者，權也」為證據，status 改為 explicit 或 interpretive。另外可加一條 exception 或 assumption，引朱熹「直己守道……枉道殉人，徒為失己」，說明權不得枉道（tradition_commentary 層）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "justifications[0].support.status",
  "problem_type": "status_underclaim",
  "explanation_zh": "「權，稱錘也，稱物輕重而往來以取中者也」是朱熹逐字寫出的訓詁，在 tradition_commentary 層屬於明文，不需要推論。標為 interpretive 偏弱。同理，主張前半「權是衡量輕重而取中，權衡得中即是禮」在注疏層也是明文。",
  "suggested_fix_zh": "把 justifications[0] 的 status 改為 explicit（layer 仍為 tradition_commentary）。主張部分若刪掉「更高層次的禮」，也可改為 explicit；若保留「援嫂不是違禮」這個應用推論，則維持 interpretive。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "justifications[0].statement_zh / kind",
  "problem_type": "other",
  "explanation_zh": "把「取中」改寫成「取得平衡」，意思有偏移。朱熹的「中」是「中道、恰當」，下一句「權而得中」正是以「中」連到禮，換成「平衡」會淡化這個關鍵詞，削弱和主張之間的連結。另外這段比較像對「權」字的訓詁（定義），kind 標成 analogy 勉強說得通，但它其實是先用秤錘比喻、再引申為權衡。",
  "suggested_fix_zh": "改為「權的本義是秤錘：秤物之輕重，往來移動以求得其中」，保留「中」字。kind 可維持 analogy，但建議在說明中註明這是字義訓詁兼比喻。"
 }
]
```

## Curator's stated resolution
刪去「更高層次的禮」；秤錘的訓釋併入原則。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### mencius.4A.17/original
淳于髡曰：「男女授受不親，禮與？」孟子曰：「禮也。」曰：「嫂溺則援之以手乎？」曰：「嫂溺不援，是豺狼也。男女授受不親，禮也；嫂溺援之以手者，權也。」曰：「今天下溺矣，夫子之不援，何也？」曰：「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」

### mencius.4A.17/translation
Chun Yu Kun said, 'Is it the rule that males and females shall not allow their hands to touch in giving or receiving anything?' Mencius replied, 'It is the rule.' Kun asked, 'If a man's sister-in-law be drowning, shall he rescue her with his hand?' Mencius said, 'He who would not so rescue the drowning woman is a wolf. For males and females not to allow their hands to touch in giving and receiving is the general rule; when a sister-in-law is drowning, to rescue her with the hand is a peculiar exigency.' Kun said, 'The whole kingdom is drowning. How strange it is that you will not rescue it!' Mencius answered, 'A drowning kingdom must be rescued with right principles, as a drowning sister-in-law has to be rescued with the hand. Do you wish me to rescue the kingdom with my hand?'

### mencius.4A.17/commentary
與，平聲。援，音爰。淳於，姓；髡，名；齊之辯士。授，與也。受，取也。古禮，男女不親授受，以遠別也。援，救之也。權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。
言今天下大亂，民遭陷溺，亦當從權以援之，不可守先王之正道也。
言天下溺，惟道可以捄之，非若嫂溺可手援也。今子欲援天下，乃欲使我枉道求合，則先失其所以援之之具矣。是欲使我以手援天下乎？此章言直己守道，所以濟時；枉道殉人，徒為失己。

### int.m4a17.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.17)
權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。
