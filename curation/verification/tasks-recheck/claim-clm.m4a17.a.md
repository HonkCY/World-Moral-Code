# Re-check of revised claim: clm.m4a17.a

## The REVISED claim
```json
{
 "id": "clm.m4a17.a",
 "segment_ids": [
  "mencius.4A.17"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "男女授受不親；嫂溺援之以手（權）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "男女之間授受不親，這是禮。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.4A.17",
     "role": "original",
     "quote": "男女授受不親，禮也；"
    }
   ],
   "note_zh": "朱注：「授，與也。受，取也」，即給與、接取東西時不親身直接交接；Legge 譯作不讓手相觸。原文本身只說「授受不親」。"
  }
 },
 "justifications": [],
 "claimed_consequences": [
  {
   "statement_zh": "（就例外而言）嫂溺而不救，是豺狼。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "嫂溺不援，是豺狼也。"
     }
    ]
   },
   "outcome_type": "moral_evaluation",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "男女之間",
  "conditions_zh": "授受（給與、接取）時",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.4A.17",
     "role": "original",
     "quote": "男女授受不親"
    }
   ]
  }
 },
 "exceptions": [
  {
   "statement_zh": "嫂子溺水時，用手救她；孟子稱之為「權」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "嫂溺援之以手者，權也。"
     }
    ]
   }
  }
 ],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.m4a17.b"
 ],
 "known_issues_zh": [
  "例外與一般規則的優先關係，原文只用「權」字表達，沒有說「救人重於禮」；這個排序屬於推論。"
 ],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "合併候選 c1（禮的一般規定）與 c2（嫂溺必援）：原文把兩者放在同一句「禮也……權也」中。c2 中「救人重於禮」的排序是模型推論（模型已誠實標示），這裡不寫成原文主張。第二輪（獨立複核後）修訂：原則改回原文字面，「遞物接物、手相觸」的解釋註明出自朱注與 Legge。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh / scope.conditions_zh（「遞物、接物」「不親手相觸」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "原文只有「男女授受不親，禮也」。「授受」解為遞物、接物，出自朱注「授，與也。受，取也」。「親」解為手與手相觸，則出自英譯 'hands to touch'，以及朱注「不親授受」。這些是注疏或譯文層的詮釋，卻以 layer=primary_text、status=explicit 記錄。scope 的引文「男女授受不親」也沒有直接說出「遞物、接物時」這個條件。",
  "suggested_fix_zh": "把原文能直接支持的部分（男女授受不親＝禮）標為 primary_text/explicit。「遞物接物」「手相觸」另外標為 tradition_commentary 或 translation 的 interpretive 證據，並補上朱注與譯文的引文。scope 的 status 改為 interpretive，或把這些說明放進 known_issues_zh。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "claimed_consequences[0]（direction: if_violated）與 claim_type: action_prohibition",
  "problem_type": "classification",
  "explanation_zh": "「嫂溺不援，是豺狼也」評價的是見死不救，也就是違反「該救」的要求。它並不是違反「男女授受不親」這條禁令的後果。這筆後果掛在以禁令為主的主張上，direction 標 if_violated，容易讓人誤以為違反授受不親就被稱豺狼。curator 加的「（就例外而言）」括註是補充，不是原文。主張同時包含禁令、例外下的許可或義務、以及不救的負面評價，只用 action_prohibition 一個類型，涵蓋不夠。",
  "suggested_fix_zh": "把這筆後果移到例外或「救溺」那一條規範之下，或另立一個 rescue_duty 主張。若保留在這裡，要在 known_issues_zh 說明它對應的是「不履行例外情境下的救援」，而不是違反授受不親。同時檢討 claim_type 是否需要複合類型。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "exceptions[0] 與 known_issues_zh（對「權」的處理）",
  "problem_type": "missing_reading",
  "explanation_zh": "提供的朱注把「權」解為「稱物輕重而往來以取中者」，並說「權而得中，是乃禮也」。照這個讀法，嫂溺援手不是違禮的例外，而是權衡後仍合於禮。這個讀法和「一般規則與例外並列」的讀法不同。譯文則把「權」譯為 'peculiar exigency'，把授受不親稱為 'general rule'。claim 只註記「優先關係屬於推論」，沒有記錄朱注這個關於「權」與「禮」關係的明確說法。朱注另有「以遠別也」，這是授受不親的理由，justifications 卻是空的。這不算捏造，但漏掉了來源明確提供的內容。",
  "suggested_fix_zh": "在 known_issues_zh 補一條：朱注把「權」解為取中，且「權而得中，是乃禮也」，與「例外」的讀法有差異。可另設 interpretation 或 tradition_commentary 層的條目。justifications 可加入朱注的「以遠別也」，標為 tradition_commentary/interpretive。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "claimed_consequences[0].direction",
  "problem_type": "classification",
  "explanation_zh": "原文「嫂溺不援，是豺狼也」所譴責的，是嫂子溺水時死守「授受不親」、不肯伸手的人。也就是說，「豺狼」這個評價落在「固守原則、不行權」的一方，不是落在「違反男女授受不親」的一方。把 direction 標成 if_violated，等於說違反此禮的人是豺狼，方向正好相反。statement_zh 前面加的「（就例外而言）」顯示策展人知道這點，但結構化欄位仍然是錯的。",
  "suggested_fix_zh": "把這條後果移到 exceptions[0] 底下，作為「不行權」的後果；或把 direction 改成表示「應行例外而未行」的值（例如 if_exception_not_applied），並在說明裡寫明：被評為豺狼的，是在嫂溺時仍拘守此禮的人。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "exceptions / 整體範圍（遺漏原文後半段）",
  "problem_type": "missing_reading",
  "explanation_zh": "原文後半段，淳于髡把「權」推到「天下溺」，孟子回答「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」，明確限制了「權」的適用範圍：個人急難可以手援，但救天下不能用同樣的方式（朱注把這解為不可「枉道求合」，並總結「直己守道，所以濟時；枉道殉人，徒為失己」）。這段直接界定了例外的邊界，claim 卻完全沒有記錄，讀者會以為「權」可以無限延伸。",
  "suggested_fix_zh": "在 exceptions[0] 補一條限制，或另立 scope 條件：「此權限於嫂溺之類的個人急難；救天下須以道，不可比照手援（原文：天下溺，援之以道……子欲手援天下乎？）」，layer 標為 primary_text。若引用朱注「枉道」的說法，另外標為 tradition_commentary。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "exceptions[0] 的定位（禮與權的關係）",
  "problem_type": "missing_reading",
  "explanation_zh": "claim 把「權」當成「禮」的例外。原文把「禮也」和「權也」並列對舉，這樣讀可以成立。但朱注提出另一種讀法：「權而得中，是乃禮也」，也就是行權得當本身就是禮，不是禮的例外。這兩種讀法對「規則／例外」的結構有實質差別，claim 只採一種，也沒有在 known_issues 裡提到朱注的讀法。",
  "suggested_fix_zh": "在 known_issues_zh 或另建 interpretation 中註明：朱注認為「權而得中，是乃禮也」，權並不違禮，與把權視為禮的例外的讀法不同。這個朱注讀法應標為 tradition_commentary。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "justifications",
  "problem_type": "missing_reading",
  "explanation_zh": "原文沒有說明「男女授受不親」的理由，所以在 primary_text 層留空是正確的。不過，提供的朱注明白給了一個理由：「古禮，男女不親授受，以遠別也」。claim 沒有記錄這個注疏層的理由。",
  "suggested_fix_zh": "可新增一條 justification：「以遠男女之別」，layer 標為 tradition_commentary，證據引朱注「古禮，男女不親授受，以遠別也」，status 標為 interpretive，並清楚註明原文本身沒有給理由。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "principle.statement_zh（「不親手相觸」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "原文只說「授受不親」。把「親」具體解成「手相觸」，主要來自 Legge 譯文（not allow their hands to touch）；朱注只說「不親授受」，沒有提到手。這個解法合理，而且後文「援之以手」也支持它，但它已經帶有翻譯層的詮釋，卻整條標成 primary_text／explicit。",
  "suggested_fix_zh": "把 statement_zh 改成更貼近原文的說法，例如「男女之間授受（遞物接物）不親身直接交接，是禮」，或在證據中加上 translation 層的佐證，註明「手相觸」是依譯文和下文「援之以手」所作的解釋。"
 }
]
```

## Curator's stated resolution
原則改回原文字面，「遞物接物、手相觸」的解釋註明出自朱注與 Legge。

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
