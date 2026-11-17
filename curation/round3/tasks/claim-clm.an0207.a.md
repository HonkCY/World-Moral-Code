# Round-3 fix task: clm.an0207.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0207.a",
 "segment_ids": [
  "analects.02.07"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "孝不止於能養，必須有敬",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "今之孝者，是謂能養。"
    },
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "不敬，何以別乎？"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "犬馬也有「養」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "至於犬馬，皆能有養"
     }
    ],
    "note_zh": "「養」的方向（犬馬被人養，還是犬馬養人）原文沒有決定，所以這個比喻怎麼支持「必須有敬」，依讀法而不同（見下兩條）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.zhuxi",
      "quote": "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法乙（包咸第一說）：犬守禦、馬代勞，都是在「養人」。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "犬以守禦馬以代勞皆養人者"
     }
    ],
    "note_zh": "包咸此說只解釋了犬馬養人；由此推出「子女只供養而不敬，與犬馬無別」，是整理者依原文「不敬，何以別乎」補上的推論。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "Legge 英譯採與讀法乙相同的方向：犬馬也能做某種「供養」。",
   "support": {
    "status": "contested",
    "layer": "translation",
    "evidence": [
     {
      "interpretation_id": "int.an0207.legge",
      "quote": "dogs and horses likewise are able to do something in the way of support"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "不敬，何以別乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子游（問者）；孝的對象（父母）原文未寫出",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0207.hushi",
     "quote": "世俗事親，能養足矣。"
    },
    {
     "interpretation_id": "int.an0207.hushi",
     "quote": "子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。"
    }
   ],
   "note_zh": "胡氏把「能養就夠了」看成世俗的一般毛病，並說孔子是怕子游愛多於敬而特別提醒（子游未必已如此）。這段話是否是對所有人的普遍要求，原文與胡氏都沒有直說。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "邢昺疏明說此譬「其說有二」（int.an0207.xingbing）。〔整理者判斷〕兩說結論相同（孝必須敬），只是理由的結構不同。",
  "reading.basis 標「依原文」只描述規範原則；理由與適用範圍另引注疏，各自標了層級。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.07",
   "candidate_ids": [
    "c1",
    "c2",
    "c3"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "主體採候選 c1，但修正它的一個錯誤：c1 把「犬馬也能得到『養』」標成原文明確，等於把朱熹的讀法當成原文。見 fail.extract.an0207。第二輪（獨立複核後）修訂：把原文明確的部分（犬馬皆能有養）和方向未定的部分拆開；包咸說縮到他實際說的內容；Legge 英譯另立一條譯文層理由；胡氏的意思改為貼近原文，不再寫成「未必普遍」。"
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
   "element": "justifications[2]（讀法乙，包咸）",
   "problem_type": "missing_reading",
   "explanation_zh": "包咸注其實並列兩說：「犬以守禦馬以代勞皆養人者」是第一說；「一曰人之所養乃至於犬馬不敬則無以别」是第二說，方向和朱熹相同（人養犬馬）。主張只把包咸列為讀法乙的出處，讀法甲只列朱熹，沒有提到朱熹的讀法在包咸注裡早就以「一曰」的形式出現。這會讓人以為兩說分屬漢、宋兩代。",
   "suggested_fix_zh": "讀法甲的證據加上 int.an0207.baoxian 的「一曰人之所養乃至於犬馬不敬則無以别」，並註明包咸已並存兩說，朱熹採用其中的第二說。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "讀法甲的證據仍然只有朱熹。整份主張沒有任何地方提到包咸注的「一曰人之所養乃至於犬馬不敬則無以别」與朱熹同向。「包咸第一說」這個標籤舊版就有，不算修正。讀者仍會以為兩種讀法分屬漢、宋。整理者沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "讀法甲的證據仍只有朱熹，讀法乙仍只標「包咸第一說」。int.an0207.baoxian 的「一曰人之所養乃至於犬馬不敬則無以别」（方向與朱熹相同，且直接含「不敬則無以別」）完全沒有出現在主張裡。「第一說」的標籤暗示還有第二說，卻從未交代。策展說明和 known_issues 都沒有講不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "assumptions / claimed_consequences（胡氏）",
   "problem_type": "missing_reading",
   "explanation_zh": "胡氏注提出一個因果前提：「狎恩恃愛，而不知其漸流於不敬，則非小失也」，也就是親近、恃愛會逐漸變成不敬。這是注疏層提供的前提，也是後果。主張的 assumptions 和 claimed_consequences 都是空的，漏了這個讀法。",
   "suggested_fix_zh": "在 assumptions（或 claimed_consequences）加一條，layer 為 tradition_commentary，status 為 interpretive，引胡氏「狎恩恃愛，而不知其漸流於不敬，則非小失也」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 和 claimed_consequences 仍是空的。胡氏「狎恩恃愛，而不知其漸流於不敬，則非小失也」這個因果說法，在 scope 的證據和 note 裡都沒有收，也沒有說明理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 和 claimed_consequences 仍然是空陣列。胡氏「狎恩恃愛，而不知其漸流於不敬，則非小失也」這個漸變因果完全沒有收進來，scope 的兩條引文也恰好跳過了這句。修訂說明和政策都沒有提到不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-6",
  "first_round_finding": {
   "element": "justifications[3]（反問「不敬，何以別乎？」）",
   "problem_type": "classification",
   "explanation_zh": "這條和 principle 引的是同一句原文，內容也重複。反問是表達原則的語氣形式，本身不是另一個理由，列為 justification 有點重複計算。另外，「區分孝與一般供養」中，和什麼「別」本來就取決於犬馬比喻怎麼讀（與養犬馬別，或與犬馬之養別），「一般供養」把這個分歧抹平了。",
   "suggested_fix_zh": "可以刪掉這條，或併入 principle。若保留，note 中應說明「別」的比較對象隨讀法甲、乙而不同。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "反問那一條（現在是 justifications[4]）仍是獨立理由，證據和 principle 用同一句。statement 仍寫「區分孝與一般供養」，沒有說明「別」的比較對象隨讀法甲、乙而不同：甲是「與養犬馬」別，乙是「與犬馬之養」別。justifications[0] 的 note 只說比喻怎麼支持主張要看讀法，沒有處理這一條。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "這條仍以同一句「不敬，何以別乎？」重複 principle 的證據，但 statement 已改寫成對修辭形式的描述，kind 改為 rhetorical_question，不再像獨立理由。可是「別」的比較對象隨讀法甲、乙而不同這一點仍未說明，principle 和這條仍用「一般的養」把分歧抹平。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "justifications（讀法甲與讀法乙的對應）／known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "int.an0207.baoxian 的原文有兩段：先是「犬以守禦馬以代勞皆養人者」，再是「一曰人之所養乃至於犬馬不敬則無以别」。包咸的「一曰」方向和朱熹相同，都是人養犬馬。claim 只收了包咸第一說，把朱熹當成另一方向的代表，漏掉包咸自己的第二說。邢昺「其說有二」最自然的對應，就是包咸這兩說（朱熹是邢昺之後的人），但 known_issues 把這句話掛在朱熹與包咸第一說的對照上，容易讓人誤會。",
   "suggested_fix_zh": "明講包咸本身就列兩說，一曰（人養犬馬）與朱熹同向，並補上這段證據。known_issues 要說明邢昺的「二說」指的是包咸這兩說，朱熹是後來的同向解釋。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "包咸的「一曰」仍未收錄。known_issues 只寫「兩說結論相同」，沒有說明邢昺疏是《論語集解》的疏，「其說有二」最自然指包咸並列的兩說，而不是朱熹和包咸第一說。依現在的排列（讀法甲＝朱熹、讀法乙＝包咸第一說），讀者仍會把邢昺的「二說」對到甲、乙兩條。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "包咸的「一曰」仍未收錄，也沒有說明邢昺「其說有二」指的是包咸的兩說。known_issues 仍把邢昺的二說放在甲（朱熹）乙（包咸第一說）的格局旁，讀者容易以為邢昺的二說就是這兩條。朱熹晚於邢昺，這樣的對應不可能成立。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-7",
  "first_round_finding": {
   "element": "justifications[3] 與 principle 的證據重複",
   "problem_type": "other",
   "explanation_zh": "justification 的證據「不敬，何以別乎？」和 principle 的證據是同一句，等於用結論自己證明自己，並沒有提供獨立的理由。另外原文「今之孝者」有今昔對比，principle 沒有交代這是針對「今」之孝的批評。",
   "suggested_fix_zh": "把這條標成對 principle 修辭手法的說明，不要當成獨立的 justification。或者補充「今之孝者」的對比。另外，是否仍用 explicit，可考慮改成「explicit（修辭問句的字面含義）」並註明這是反問句的隱含結論。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "反問那一條仍以同一句原文當獨立理由，沒有改成修辭說明。principle 也沒有交代「今之孝者」的今昔對比，整理者沒有說明理由。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "該條已改成對反問修辭的描述，principle 的證據也補上「今之孝者，是謂能養」。但 justification 仍與 principle 引同一句，仍標 explicit，也沒有說明這是反問句的隱含結論。principle 的 statement 也沒有交代這是對「今」的批評。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-8",
  "first_round_finding": {
   "element": "justifications（遺漏的注疏資訊）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹注說「甚言不敬之罪，所以深警之也」，指這個比喻是誇張的警告。邢昺說「此爲不敬之人作譬也」，指比喻是對不敬之人說的。這兩點都是來源明確提供的，claim 都沒有收。",
   "suggested_fix_zh": "在 justifications 或 scope 補上這兩項，標為 tradition_commentary 層。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱熹「甚言不敬之罪，所以深警之也」在 analects.02.07/commentary 中，邢昺「此爲不敬之人作譬也」在 int.an0207.xingbing 中，兩者都還沒收入 justifications 或 scope。邢昺的話只在 known_issues 引了「其說有二」。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "朱熹「甚言不敬之罪，所以深警之也」和邢昺「此爲不敬之人作譬也」都沒有收進 justifications 或 scope。邢昺只在 known_issues 引了「其說有二」。這兩項來源明確提供的資訊仍然遺漏，政策也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "justifications[2].support.note_zh（讀法乙，包咸）",
   "problem_type": "other",
   "explanation_zh": "note 說「由此推出『子女只供養而不敬，與犬馬無別』，是整理者依原文補上的推論」，但修訂後的 statement 已經不含這個推論。現在的 note 是在說明一個主張中已經不存在的結論，讀起來沒有著落。此外，包咸注裡確實有「不敬則無以别」，只是屬於「一曰」那一說（人養犬馬）。只說「整理者補上」而不提這一點，會讓讀者以為注疏裡完全沒有這個結論。",
   "suggested_fix_zh": "二選一。（一）在 statement 後面明寫推論，標成〔整理者推論〕：依讀法乙，子女只供養而不敬，就和犬馬之養無別。（二）把 note 改成：包咸第一說只解釋犬馬養人，沒有直接說到不敬；「不敬則無以别」出現在包咸的「一曰」，而那一說的方向與朱熹相同。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.support.note_zh 末句 與 principle",
   "problem_type": "other",
   "explanation_zh": "principle 以 explicit／primary_text 寫成普遍規範：「孝不能只是供養」。scope note 卻說「是否是對所有人的普遍要求，原文與胡氏都沒有直說」。這句是整理者自己的評估，卻放在 tradition_commentary 層的 note 裡，沒有標成整理者判斷。它和 principle 的普遍寫法也有張力。原文以「今之孝者」泛論當時的人，胡氏也以「世俗事親」泛指一般人，兩者都偏向普遍，不像是對此沒有表態。",
   "suggested_fix_zh": "末句加上〔整理者判斷〕；或改成：原文以「今之孝者」泛論時人，胡氏也以「世俗」泛說；孔子是否另有專對子游的用意，胡氏只說是「深警」。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.support（layer 與 addressees_zh）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "addressees_zh 的「子游（問者）」直接出自原文「子游問孝」，「孝的對象原文未寫出」也是對原文的描述。但整個 scope.support 標成 tradition_commentary／interpretive，證據只有胡氏。問者是誰是原文明說的，層級和證據對不上。",
   "suggested_fix_zh": "addressees 補上原文證據「子游問孝」（primary_text），胡氏的兩句只留給 note 中「深警子游」的詮釋。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.statement_zh（explicit / primary_text）",
   "problem_type": "status_overclaim",
   "explanation_zh": "principle 寫成「沒有敬，就無法把孝和一般的「養」區別開來」，並標 explicit、primary_text。原文只是反問「不敬，何以別乎？」，沒有寫出「別」的雙方。朱熹讀法是「養親」與「養犬馬」之別，包咸第一說根本沒有講不敬。「一般的養」是整理者的概括，把這個因讀法而異的比較對象在 primary_text 層固定了。這與第二輪才承認的「方向未定」相矛盾：justifications[0] 的 note 說方向未定，principle 卻已經選定「孝 vs 一般的養」。",
   "suggested_fix_zh": "principle 貼近原文，寫成「若不敬，（供養）憑什麼有分別？」並保留比較對象未定。或在 principle 的 support 下加 note，說明「別」的對象依讀法甲、乙而不同，「一般的養」是整理者的概括。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "justifications[3]（Legge 條）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "statement 說 Legge「採與讀法乙相同的方向」，這是整理者對譯文方向的判斷。證據只有英文一句，沒有 Legge 自己的注釋。英文 \"dogs and horses likewise are able to do something in the way of support\" 的主詞確實是犬馬，與乙相近。但全句後半「the one support given from the other」仍可讀成雙方都是被給予的供養，所以方向並不完全確定。這條也沒有 note 說明這是對譯文的推讀。",
   "suggested_fix_zh": "改為「Legge 英譯以犬馬為主詞（able to do something in the way of support），字面上較接近讀法乙」，並加 note 說明這是對譯文字面的判讀，Legge 未另行注解方向。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "justifications[0].support.note_zh（「見下兩條」）",
   "problem_type": "other",
   "explanation_zh": "note 說依讀法而不同「見下兩條」，但其後有三條（朱熹、包咸、Legge）。另外 known_issues 的邢昺「其說有二」沒有說明是哪兩說，與這裡的「兩條」容易被讀成同一組，造成對應混淆。",
   "suggested_fix_zh": "改成「見下列讀法」，並在 known_issues 說明邢昺的二說指包咸注的兩說，不是這裡的甲、乙。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### analects.02.07/commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0207.baoxian  (interpreter: 包咸（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
犬以守禦馬以代勞皆養人者一曰人之所養乃至於犬馬不敬則無以别

### int.an0207.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.07)
世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0207.legge  (interpreter: James Legge（1815–1897）; community: ic-legge-sinology; location: analects.02.07)
But dogs and horses likewise are able to do something in the way of support

### int.an0207.xingbing  (interpreter: 邢昺（932–1010）; community: ic-xingbing-shu; location: ws-lunyu-zhushu-2)
此爲不敬之人作譬也其說有二

### int.an0207.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.07)
犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。
