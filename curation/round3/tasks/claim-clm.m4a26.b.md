# Round-3 fix task: clm.m4a26.b

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.4A.26",
   "candidate_ids": [
    "c5"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c5。注意傳遞路徑：趙岐的話是經朱熹《集注》轉引而來，本輪沒有讀到趙岐《孟子章句》原本。第二輪（獨立複核後）修訂：刪去「無後最重是因為斷絕祭祀」的因果說法。"
  }
 }
}
```

## Outstanding items (12)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "wrong_scope",
   "explanation_zh": "scope 寫成 undetermined，並註記「原文未說明」。但趙岐的注文對第二項明確加了條件「家貧親老」，也就是只有在家貧、親老的情況下不為祿仕才算不孝。第一項的不孝也有限定，要「陷親不義」才成立。這些適用條件在注文裡說得很清楚，所以「未說明」的判斷有誤。",
   "suggested_fix_zh": "在 conditions_zh 寫明：第二項以「家貧親老」為條件；第一項以「陷親不義」為成立要件。層級設為 tradition_commentary，status 設為 explicit（就趙注而言），證據引「家貧親老，不為祿仕」和「阿意曲從，陷親不義」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined／curator，註記「原文未說明」，conditions_zh 為 null。但趙注明有「家貧親老」（第二項）與「陷親不義」（第一項）這些成立條件，principle 的 statement_zh 自己也已寫進這些條件。「原文未說明」與 principle 內文不一致。建議把層級設為 explicit 不符合本庫約定，這部分不必採納，但條件欄位應該填入並標為 tradition_commentary／interpretive，或至少改寫 note。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍為 undetermined／curator，註記「原文未說明」。但這條 claim 是趙岐的讀法，趙注確實給了「家貧親老」「陷親不義」等條件，「未說明」的判斷不準確。原建議裡把 status 設為 explicit 的部分，依知識庫約定（explicit 只用於原文層）不採納是有理的，應改為 interpretive。但條件本身應寫入 conditions_zh，或至少把註記改成「孟子原文未說明；趙注的條件已寫在 principle 內」。整理者沒有交代理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "known_issues_zh[0]",
   "problem_type": "unsupported_statement",
   "explanation_zh": "註記說在這條詮釋裡，「盲目順從本身就是不孝」。趙岐的原文是「阿意曲從，陷親不義」：構成不孝的是曲從而讓父母陷於不義，並不是說順從本身就是不孝。這個說法把成立條件拿掉了，講得太強。另外，論語 2.5「無違」不在提供的材料內，這個對照屬於整理者自己的評論，沒有文本根據可以核對。",
   "suggested_fix_zh": "改成：「在此詮釋中，順從父母意志而使其陷於不義，即構成不孝。」與論語 2.5 的對照，要標明是 curator 的比較性備註，或者等引入該段原文後再寫。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet #3 相同。known_issues_zh 沒有改，仍保留「盲目順從本身就是不孝」這個去掉條件的說法，以及論語 2.5 的對照。整理者沒有說明理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "exceptions / 整體範圍",
   "problem_type": "missing_reading",
   "explanation_zh": "孟子原文和朱熹、范氏的注都處理了舜「不告而娶」的事例：為了避免無後，可以不告父母而娶，屬於「權」。范氏還明確限定，只有在「父非瞽瞍，子非大舜」這類情況以外，不告而娶才是罪。這條 claim 談的是三不孝，其中「無後為大」跟這個權變直接相關，但 claim 完全沒有提，也沒有交代這一點是否放在姊妹條目處理。",
   "suggested_fix_zh": "在 known_issues_zh 加一則說明：本條只記錄趙岐對「三不孝」的列舉；舜不告而娶的「權」以及范氏的限定，見另一條 claim（請標出 id）。如果沒有這樣的條目，就要補上。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "舜不告而娶、權與范氏「父非瞽瞍，子非大舜」的限定，在本 claim 中仍沒有任何提示。alternatives 雖列出 clm.m4a26.a、clm.m4a26.c，但 known_issues_zh 沒有說明本條只記錄趙岐的三不孝，也沒有標出權變部分在哪個 claim。把範圍限定在趙岐三不孝可以接受，但這個限定應該寫明。整理者的處理說明與政策都沒有回應。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "exceptions 仍為空，known_issues 也沒有說明舜「不告而娶」的權變和范氏的限定放在哪條 claim 處理。alternatives 列了 clm.m4a26.a 和 clm.m4a26.c，可能涵蓋這部分，但本條沒有明示，所提供的材料也無法確認。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "assumptions[0]：後嗣負有延續祖先祭祀的責任",
   "problem_type": "layer_mislabel",
   "explanation_zh": "證據引文「絕先祖祀」只說明娶妻無子的後果是祭祀斷絕。「後嗣負有責任」雖然可以從「列為不孝」推出，但注疏沒有明說，是隱含前提的推論。把它標成 tradition_commentary 且 interpretive，會讓人以為趙岐或朱熹直接陳述了這項責任。",
   "suggested_fix_zh": "把 layer 改為 model_inference，並註明「由『列為不孝』推得，注疏未明言」。或者把證據換成整句三不孝，並在 note 中說明這是隱含前提。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "assumptions[0]「後嗣負有延續祖先祭祀的責任」仍標為 tradition_commentary／interpretive，證據仍只有「絕先祖祀」。趙岐、朱熹都沒有說這是後嗣的「責任」，這是由「列為不孝」推出的隱含前提。層級沒改，也沒加 note。整理者的處理說明與一般政策都沒有交代為何不改。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "assumptions[0] 沒有變動，仍標 tradition_commentary／interpretive，證據只有「絕先祖祀」，也沒有加 note 說明這是由「列為不孝」推出的隱含前提。整理紀錄與一般政策都沒有交代為何不採納。這個前提離注文很近，問題不大，但至少應註明是隱含前提。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "known_issues_zh：與論語 2.5「無違」對照，且說「盲目順從本身就是不孝」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "提供的原文、翻譯與注疏中都沒有論語 2.5 或「無違」，這個對照無法由所給材料驗證，屬於外部補充。此外，趙岐說的是「阿意曲從，陷親不義」，被列為不孝的是「順從而使親陷於不義」這個後果，不是「盲目順從本身」。「本身」二字讀得比文本寬。",
   "suggested_fix_zh": "刪掉論語 2.5 的比較，或標明這是策展者的跨文本聯想、需另附該文本。把句子改成「趙岐把『迎合父母而使其陷於不義』列為不孝，重點在使親陷不義」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 原文照舊：「盲目順從本身就是不孝——可與論語 2.5「無違」的讀法對照」。提供材料中沒有論語 2.5。趙注的不孝是「阿意曲從而使親陷不義」，「盲目」與「本身」都比文本寬。整理者沒有處理，也沒有說明理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh[0] 一字未改。仍說「盲目順從本身就是不孝」，趙岐原文是「阿意曲從，陷親不義」，構成要件是「陷親不義」，而且「盲目」也不是「阿意曲從」的意思。論語 2.5「無違」也仍然不在提供的材料內，沒有標明是整理者的跨文本聯想。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "claim_type: action_prohibition 與 principle 的界定",
   "problem_type": "classification",
   "explanation_zh": "三不孝是在說明哪些行為算不孝（分類或定義），不是直接的禁令。孟子原文也是「不孝有三，無後為大」的陳述。第三項「不娶無子」更像是對未盡責任的評價，不是明確的禁止行為。這個 claim_type 勉強可以接受，但不夠貼切。",
   "suggested_fix_zh": "若 schema 有定義性或評價性的類型，改用該類型；否則在註記中說明此處把「列為不孝」當作隱含禁止。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition，而 principle 實際上是趙岐對「何者為不孝」的列舉定義。沒有改類型，也沒有在註記說明把「列為不孝」視為隱含禁止。這點屬輕微問題，但整理者沒有回應。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍為 action_prohibition，也沒有加註說明「列為不孝」被當作隱含禁止。原意見本身也說「勉強可以接受」，嚴重性低。不過整理者沒有回應。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "principle 與整體 claim：遺漏趙岐「三者之中，無後為大」",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹所引趙氏的完整注文包含「三者之中，無後為大」。這是趙岐把孟子「無後為大」落實到三項之中的關鍵一句，本 claim 的 principle 與證據都沒有收入。這句正是上面那個 justification 想表達的內容，卻沒有拿來當證據。",
   "suggested_fix_zh": "在 principle 的證據中補上「三者之中，無後為大」，或另立一個 claim 記錄趙岐把「無後」排為最重。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱熹轉引的趙氏語含「三者之中，無後為大」，但 principle 的證據與陳述仍未收入這句。int.m4a26.zhaoqi 的記錄節錄本身也不含此句。修訂只刪掉原本的因果說法，沒有補排序，也沒有指明由哪個姊妹 claim 負責。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "朱熹集注所引趙氏語中的「三者之中，無後為大」仍未收入。principle、證據與 known_issues 都沒有提到它，也沒有指向哪條姊妹 claim 處理這句排序。int.m4a26.zhaoqi 的摘錄本身也截掉了這一句，但 commentary 原文裡有。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "justifications[0] 與其 note_zh",
   "problem_type": "other",
   "explanation_zh": "修訂後 justification 的內容只是 principle 第三項的重述（不娶無子，絕先祖祀），並沒有為任何命題提供理由，kind 又標為 other。note_zh 仍在討論「無後最重」的理由，但 statement_zh 已不再含這個主張，note 因此指向一個已被刪除的說法，讀者看不出它在說明什麼。",
   "suggested_fix_zh": "可以刪去這則 justification，因為它已重複 principle。若要保留，就把 note_zh 改成只說明這句只是趙注對第三項內容的描述，並說明其與「無後為大」的關係未被趙注明說。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "principle.support.evidence 的 quote 與 statement_zh「依禮，不孝有三」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "statement_zh 以「依禮，不孝有三」開頭，但引文從「謂阿意曲從……」才開始，沒有收入趙注的「於禮有不孝者三事」。「依禮」這個框架沒有被所引證據覆蓋。這個問題不大，因為 int.m4a26.zhaoqi 的完整節錄確實含有這句。",
   "suggested_fix_zh": "把引文改為完整的「於禮有不孝者三事：謂阿意曲從……三也。」，讓「依禮」有證據可查。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "assumptions[0] 與 known_issues_zh[0] 的處理一致性",
   "problem_type": "other",
   "explanation_zh": "整理紀錄只說明刪去了因果說法，沒有交代 assumptions 與 known_issues 為何未改。這兩項正是第一輪兩位審核者都提出的問題，且沒有任何一則被政策條文覆蓋：該政策只談「explicit 保留給原文層」與「runs/ 候選不可見」，與這兩項無關。因此它們不能算 declined_justified。",
   "suggested_fix_zh": "把 assumptions[0] 的 layer 改為 model_inference 並註明「由列為不孝推得，注疏未明言」。把 known_issues_zh 改成「在趙注中，迎合父母而使其陷於不義被列為不孝」，並刪除論語 2.5 的對照，或標為 curator 的跨文本聯想。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "justifications[0]",
   "problem_type": "other",
   "explanation_zh": "修訂後這個 justification 只是把 principle 第三項（「不娶無子，斷絕祖先祭祀」）重講一遍，已經沒有為 principle 提供額外理由。而它的 note_zh 討論的是「無後最重」的理由，這個說法陳述裡已經刪掉了。note 回應的是舊版內容，和現在的陳述對不上，讀者看了會困惑。",
   "suggested_fix_zh": "把 note 改成「注文以『絕先祖祀』說明不娶無子為何屬不孝；至於趙岐『三者之中，無後為大』的排序理由，注文沒有明說」。或者乾脆刪掉這個重複的 justification，把該說明移到 known_issues_zh。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "known_issues_zh[0]「盲目順從」",
   "problem_type": "mistranslation",
   "explanation_zh": "「阿意曲從」的意思是迎合父母的心意、委曲順從，沒有「盲目」的含義。用「盲目順從」來轉述，加上「本身就是不孝」，同時改動了詞義，也拿掉了「陷親不義」這個成立要件。這和第一輪指出的範圍問題是兩回事：這裡是詞義錯譯。",
   "suggested_fix_zh": "改成「趙岐把『迎合父母心意、委曲順從，以致陷親於不義』列為第一項不孝」，並刪除「盲目」與「本身」。"
  }
 }
]
```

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
