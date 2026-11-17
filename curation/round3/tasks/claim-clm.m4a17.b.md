# Round-3 fix task: clm.m4a17.b

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.4A.17",
   "candidate_ids": [
    "c2"
   ],
   "relation_to_candidates": "split"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "從候選 c2 的朱熹理由拆出：朱熹把「權」界定為禮本身，這是一條構成性的詮釋（什麼算作禮）。第二輪（獨立複核後）修訂：刪去「更高層次的禮」；秤錘的訓釋併入原則。"
  }
 }
}
```

## Outstanding items (7)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "principle（與原文的張力）",
   "problem_type": "other",
   "explanation_zh": "孟子原文是把兩者並列對照：「男女授受不親，禮也；嫂溺援之以手者，權也」，字面上把「禮」和「權」當成兩回事。英譯也照這個區分譯成 general rule 和 peculiar exigency。朱熹的「權而得中，是乃禮也」則把權收進禮之中，和原文字面的對比有落差。目前條目只標 interpretive，known_issues 也沒有提到這層張力，讀者可能以為原文本身就主張「權即禮」。",
   "suggested_fix_zh": "在 known_issues_zh 加註：原文字面把禮與權對立並舉，朱熹把權重新納入禮，屬於注疏層的調和解讀，和原文的直接讀法不同，並且應和以原文為本的讀法（例如候選 a）交叉參照。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "alternatives 已列 clm.m4a17.a，提供交叉參照。但 known_issues_zh 仍沒有說明孟子原文把「禮」與「權」對舉（「禮也」/「權也」），朱熹則把權納入禮。整理者的解決說明沒有處理這點，所以只做到一半。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "alternatives 有列 clm.m4a17.a，可以和以原文為本的讀法交叉參照。但 known_issues_zh 沒有加註這層張力：原文「禮也……權也」把兩者對舉（譯文作 general rule / peculiar exigency），朱熹則用「權而得中，是乃禮也」把權收進禮。讀者仍可能以為原文本身就主張權即禮。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」，與原文不符。原文明白給出適用情境「嫂溺」，也就是急難、性命攸關、常禮與救人衝突的時刻；適用對象也很清楚，是男女授受之際，特指叔對嫂。朱熹注第三段又以「直己守道」「枉道殉人，徒為失己」為權設下界限：權不可枉道，也不可擴及以手援天下。這些都是能從文本得到的範圍與條件。",
   "suggested_fix_zh": "conditions_zh 填入「常禮（男女授受不親）與救急（嫂溺）衝突之時」，addressees_zh 填入「男子對嫂（男女之間）」，以原文「嫂溺援之以手者，權也」為證據，status 改為 explicit 或 interpretive。另外可加一條 exception 或 assumption，引朱熹「直己守道……枉道殉人，徒為失己」，說明權不得枉道（tradition_commentary 層）。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet n=2 相同。scope 仍標「原文未說明」，addressees_zh 和 conditions_zh 仍為 null，exceptions 仍為空。原文有「嫂溺」這個情境，朱注有「枉道殉人，徒為失己」的界限，二者都沒有收進來。也沒有任何已述理由說明為什麼不收。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 沒有修改，仍寫「原文未說明」。原文的「嫂溺」情境和朱注「枉道求合」「直己守道」的界限都還沒反映，exceptions 也仍是空的。原則改成一般定義後，addressees 留空或許說得過去，但 note 說「原文未說明」仍然不實，朱熹自己設的界限也沒有交代。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "scope（status=undetermined, note_zh=「原文未說明」, conditions_zh=null）",
   "problem_type": "wrong_scope",
   "explanation_zh": "原文明確給出適用條件：「嫂溺則援之以手」，也就是情況危急、需要救人。譯文對應 peculiar exigency。朱注也有「援，救之也」。因此說原文未說明條件並不準確，條件至少可以寫成「嫂溺」這類危急救援的情境。另一方面，朱注第二、三段分辨了權的界限：天下溺要靠「道」，不能「枉道求合」。這其實界定了權不能擴及什麼。目前 scope 空白、exceptions 為空，都沒有反映這一點。known_issues 只說 c3、c4 未收錄，並沒有說明這個界限。",
   "suggested_fix_zh": "把 conditions_zh 改為「嫂溺（危急救援）之類的情境」，support 改為 primary_text 或 translation 層，狀態為 explicit。朱熹對權的界限（不可枉道求合）若不在本主張收錄，就在 known_issues 裡明說，不要寫成「原文未說明」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined、conditions_zh 為 null，note 仍寫「原文未說明」。但原文有「嫂溺則援之以手」，朱注也有「援，救之也」。整理者的解決說明沒有提到 scope，策展說明和 known_issues 也沒有說明不處理的理由。朱注「枉道殉人，徒為失己」對權的界限同樣沒有反映，exceptions 仍為空。known_issues 只說 c3、c4 未收錄，沒有交代這個界限。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 conditions_zh=null、status=undetermined、note_zh「原文未說明」，與上一版相同。原文明有「嫂溺」的情境；朱注第三段「今子欲援天下，乃欲使我枉道求合」「直己守道……枉道殉人，徒為失己」也給了權的界限。現在的 known_issues 只說 c3、c4 的政治論點沒有收錄，沒有說明枉道這個界限。修訂沒有處理這一條，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "scope（status=undetermined, note_zh=「原文未說明」）",
   "problem_type": "wrong_scope",
   "explanation_zh": "這是第一輪就指出、至今未改的問題。note 說「原文未說明」，但原文有「嫂溺則援之以手」，朱注有「援，救之也」。朱注末段也把權的界限說出來：「枉道求合」「直己守道……枉道殉人，徒為失己」。此外 scope.support 的 layer 標為 curator，note 卻寫「原文未說明」，說的是原文而不是整理者的判斷，層級與內容不一致。",
   "suggested_fix_zh": "把 conditions_zh 寫成「嫂溺（危急救援）之類的情境」，或在 note 改為「此主張只錄朱注對『權』的一般定義，嫂溺情境與朱注對權的界限（不可枉道）由其他主張或 known_issues 處理」。若不收錄，要在 known_issues 明說。不要再寫「原文未說明」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "known_issues 沒有交代孟子原文把「禮也」與「權也」並列對舉，也沒有說明朱熹「權而得中，是乃禮也」是把權納入禮的調和讀法，與原文字面的對比有落差。目前只有 alternatives 的 clm.m4a17.a 作交叉參照，讀者看不出兩者的張力。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：「孟子原文字面把禮與權對舉（譯文作 general rule 與 peculiar exigency）；朱熹把權納入禮，是注疏層的調和讀法，與原文直接讀法有別，可對照 clm.m4a17.a。」"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "curation_notes_zh（「朱熹把「權」界定為禮本身」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "朱注原文是「權而得中，是乃禮也」，條件是「得中」，意思是權衡而得其中才是禮，不是把「權」本身界定為禮。整理紀錄省略了「得中」這個限定，比引文說得更強，也和 principle 的正確轉述（「權衡得中，本身就是禮」）不一致。",
   "suggested_fix_zh": "改為「朱熹以為權衡而得中即是禮（權而得中，是乃禮也）」，保留「得中」的限定。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "known_issues_zh[0] 與 principle 之間",
   "problem_type": "other",
   "explanation_zh": "修訂後 principle 已經不提援嫂，但 known_issues 第一條寫「把這句套到嫂溺，得出「援嫂不是違禮」」，像是在說明本條主張做了這個推論。實際上主張的任何元素都沒有這個應用，讀者不清楚這條推論掛在哪裡，是被刪掉了、要另立條目，還是只是背景說明。",
   "suggested_fix_zh": "改寫成明確的說明，例如「本條不含對嫂溺的應用；若把此句套到嫂溺而得『援嫂不違禮』，屬整理者依注文位置所作的推論，朱注此句未提到嫂」。也可以把這個應用另立為 model_inference 或 curator 層的元素。"
  }
 }
]
```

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
