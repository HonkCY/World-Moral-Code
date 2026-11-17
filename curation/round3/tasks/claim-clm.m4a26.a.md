# Round-3 fix task: clm.m4a26.a

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.4A.26",
   "candidate_ids": [
    "c1",
    "c2"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c1、c2。原文說「三」，卻沒有列出是哪三項；列舉出自趙岐（見 clm.m4a26.b），不得寫進原文層。第二輪（獨立複核後）修訂：例外的「為了避免」讀法與「例外」框架都註明出自朱注；前提改引朱注；適用對象清空。"
  }
 }
}
```

## Outstanding items (13)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-1",
  "first_round_finding": {
   "element": "exceptions[0]",
   "problem_type": "classification",
   "explanation_zh": "原文沒有把舜的事當成「無後為大」的例外。舜不告而娶「為無後也」，其實是在應用這條原則：避免無後比稟告父母更重要。它是「娶必告父母」這條規範的例外，可是 principle 沒有寫這條規範，只在 assumptions 以 model_inference 帶過。現在的寫法讓例外對不上它所屬的原則。再者，原文只記述舜的行為和君子的評價，把它定為「例外」或「權」是朱注的框架（「告者禮也。不告者權也」），卻被標成 explicit／primary_text。",
   "suggested_fix_zh": "改成「娶妻應告父母」這條規範的例外，或在 principle／value_ranking 中明寫比較對象：無後的嚴重性高於不告。原文的事實（舜不告而娶、君子以為猶告）維持 explicit／primary_text；「這是例外／權」的定性另列一筆，標 tradition_commentary（朱熹），引「告者禮也。不告者權也」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已明說「娶妻應告父母」的例外框架出自朱注，statement 本身中性。但 principle 仍只有「無後為大」，「例外」所對應的規範（娶必告）只在 assumptions 出現，沒有在 principle 或 value_ranking 中明寫「無後重於不告」的比較。exceptions 欄與 principle 的對應仍然錯位，且這筆仍是 explicit / primary_text，審查者建議另列 tradition_commentary 一筆，沒有做。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已說明這筆被看成「娶妻應告父母」的例外，是朱注的框架。但結構沒改：principle 只寫「無後為大」，舜的事其實是在應用這條原則（無後重於不告），不是它的例外。「娶妻應告父母」只出現在 assumptions，「無後的嚴重性高於不告」這個 value_ranking 的比較對象也沒有明寫。例外對不上所屬原則的問題還在。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "exceptions[0]（例外的限制條件）",
   "problem_type": "missing_reading",
   "explanation_zh": "注疏明確限縮了這個例外，claim 卻完全沒有提。朱注說「蓋權而得中，則不離於正矣」；范氏說「權非體道者不能用也……若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。照注疏的讀法，例外只適用於父如瞽瞍、子如大舜的極端情況，一般人比照辦理就是罪人。少了這一點，讀者會以為原文支持「為了有後就可以不告而娶」這種一般性的許可。",
   "suggested_fix_zh": "在 exceptions[0] 加 conditions，或另立一筆 interpretation，標 tradition_commentary（朱熹引范氏），引「若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」，說明例外只限於極端情況、須是體道者才能用權。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱注「蓋權而得中，則不離於正矣」與范氏「若父非瞽瞍，子非大舜……則天下之罪人也」的限縮，在修訂版中完全沒有出現，與 Sonnet 第 3 點相同。整理者沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "和 sonnet n3 相同：沒有加 conditions，也沒有引范氏「權非體道者不能用也……則天下之罪人也」或朱注「權而得中」。處理說明也沒有給不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "known_issues_zh／reading.interpretation_ids",
   "problem_type": "missing_reading",
   "explanation_zh": "known_issues 指出「三」的內容不在原文，這一點正確。但提供的材料裡有趙岐的具體讀法（朱注引）：阿意曲從、陷親不義；家貧親老、不為祿仕；不娶無子、絕先祖祀。這條讀法也解釋了無後為何最重：「絕先祖祀」。claim 的 interpretation_ids 是空的，justifications 也是空的，等於漏掉注疏明確提供的讀法和理由。",
   "suggested_fix_zh": "新增一筆趙岐讀法的 interpretation，標 tradition_commentary。可在 justifications 加「無後則絕先祖祀」，標 tradition_commentary、status interpretive，並註明原文沒有給理由。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "趙岐的具體讀法在 curation_notes 與 alternatives（clm.m4a26.b）有交叉引用，但 interpretation_ids 仍空，justifications 也仍空，「絕先祖祀」作為無後最重的理由沒有在本主張登記。本主張的 basis 是 primary_text，不登記注疏讀法尚可接受，但修訂版沒有說明為何不採納，可由 b 承接的說法只是推測。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "趙岐的讀法交給 clm.m4a26.b（列在 alternatives 和 curation_notes），不寫進原文層的 justifications，這符合本庫的分層。但本主張的 known_issues 沒有提到趙岐的三項，也沒有提到「絕先祖祀」這個理由。讀者要從 alternatives 自己找過去。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "exceptions[0].statement_zh（「為了避免無後」）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "把「為無後也」讀成「為了避免無後」，是根據朱注「為無之為，去聲」的讀音判定（英譯也作 lest he should have no posterity）。原文字面也可以有別的讀法，這個解讀來自注疏與翻譯，卻整句標成 primary_text。",
   "suggested_fix_zh": "在 note_zh 註明「為」讀去聲（目的、原因）是依朱注，英譯亦同，並把 zhuxi-commentary 或 translation 列為輔助 evidence。"
  },
  "recheck": [
   {
    "status": "fixed",
    "comment_zh": "note_zh 明說「為無後也」讀作「為了（避免）無後」是依朱注的讀音，evidence 也加入「為無之為，去聲」這條 commentary 引文。譯文 lest he should have no posterity 也與此一致。披露充分。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已註明「為」的讀法依朱注「為無之為，去聲」，evidence 也加了這句注文。但 statement_zh 仍把「為的是避免無後」整句放在 explicit／primary_text 之下。英譯「lest」也沒有列為依據。另外，朱注只給讀音，沒有給「避免」的意思（見新問題）。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "exceptions[0]",
   "problem_type": "status_overclaim",
   "explanation_zh": "證據引文「舜不告而娶，為無後也，君子以為猶告也」確實在原文中，敘事內容也是 explicit。但「例外」這個框架，也就是舜的做法是對「娶妻應告父母」這條規範的例外，原文並沒有說。把它當成例外，其實來自注疏的「告者禮也，不告者權也」。整條標為 explicit / primary_text，等於把注疏的 禮／權 框架算進原文。",
   "suggested_fix_zh": "保留 explicit 只給敘事事實（舜不告而娶、為無後、君子以為猶告）。「構成例外」的判斷另列為 interpretive，並引用 zhuxi-commentary 的「告者禮也。不告者權也」，layer 標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "exceptions[0] 的 statement 只剩敘事內容（不告而娶、為避免無後、君子以為猶告），沒有「例外」「權」字樣；note_zh 也明說「例外」框架出自朱注「告者禮也。不告者權也」。但這筆仍放在 exceptions 欄，status 仍是 explicit / primary_text，證據裡還混入一條 commentary 角色的引文。審查者建議把框架另列一筆 tradition_commentary，這一點沒做。揭露了來源，結構上沒有拆開。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已註明「例外」框架出自朱注「告者禮也。不告者權也」，原文沒有「例外」或「權」字。但這筆仍放在 exceptions 底下，整筆標 explicit／primary_text。建議的做法是敘事事實保留 explicit，「構成例外」的定性另列一筆 interpretive／tradition_commentary，這一步沒有做。現在只靠備註說明框架來自注疏，結構上的層級混淆還在。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "exceptions[0] (conditions omitted)",
   "problem_type": "missing_reading",
   "explanation_zh": "提供的注疏中，范氏曰明確限定這個例外的適用範圍：「權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。這條例外沒有記錄任何限制條件，讀者可能誤以為「為無後」就可以不告而娶。注疏明確提供的限定讀法被省略了。",
   "suggested_fix_zh": "在例外中補上條件說明，或另立 tradition_commentary 層的主張，註明范氏的限定：只有不得已、且像舜那樣的特殊處境才適用，否則為罪人。同時註明這是注疏的詮釋，不是《孟子》原文。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "修訂版沒有任何一處提到范氏的限定（「權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」）。exceptions 沒有 conditions，scope.conditions_zh 是 null，known_issues 和整理紀錄也沒提。note_zh 只說框架見 clm.m4a26.c，沒說范氏的限制是否在那裡。整理者的處理說明和一般政策都沒回應這條，也沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "修訂後的主張完全沒有提到范氏的限定（「若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」），也沒有提到朱注的「權而得中」。整理者的處理說明沒有回應這一點，也沒有說明不採納的理由。note_zh 只寫「見 clm.m4a26.c」，從提供的材料無法確認 c 是否收了范氏的限定。即使 c 有收，本主張的例外也應該交代：注疏把它限縮在極端情況。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "interpretation_ids / justifications (omitted reading)",
   "problem_type": "missing_reading",
   "explanation_zh": "提供的文本中，趙氏注清楚給出「三」的內容（阿意曲從陷親不義、家貧親老不為祿仕、不娶無子絕先祖祀），也點出「無後」的理由是「絕先祖祀」。known_issues 只說「三的內容不在原文」，interpretation_ids 為空，justifications 也為空，這個注疏讀法在本主張裡完全沒有登記。這樣做對原文層本身沒有錯，但讀者看不到有現成的注疏讀法可對照。若別的主張已涵蓋，這裡也沒有交叉引用。",
   "suggested_fix_zh": "在 known_issues 中指出趙氏注提供了具體的三項，並連結對應的 interpretation 或另一條 tradition_commentary 層主張。「絕先祖祀」這個理由不要放進原文層的 justifications，應放在注疏層。"
  },
  "recheck": [
   {
    "status": "fixed",
    "comment_zh": "本主張沒有把趙岐的三項寫進原文層。curation_notes_zh 指出列舉出自趙岐並連到 clm.m4a26.b，alternatives 也列了 b，known_issues 說明「三」的內容不在原文。known_issues 本身沒點名趙岐，但交叉引用在整理紀錄中已建立，原文層也沒被污染。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "alternatives 列了 clm.m4a26.b，curation_notes 也寫「列舉出自趙岐（見 clm.m4a26.b），不得寫進原文層」，所以交叉引用算是有了。把趙岐的讀法與「絕先祖祀」的理由留給另一條主張，不放進原文層，這個安排也合理。但讀者最先看到的 known_issues_zh 仍只寫「『三』的具體內容不在原文」，沒有點出趙岐的讀法，也沒有指向 clm.m4a26.b。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "exceptions[0].support",
   "problem_type": "layer_mislabel",
   "explanation_zh": "這一筆 status 為 explicit、layer 為 primary_text，但 evidence 裡有一條 role=commentary 的「為無之為，去聲」，statement 裡「為的是避免無後」的讀法也要靠這條注。note_zh 自己承認這個讀法和框架出自朱注。標為 explicit 的是原文層，卻依賴注疏層證據，約定上屬於混層。原文「為無後也」本身就是 explicit，「為了避免」則是朱注的讀法（Legge 譯文同此），兩者在同一筆內沒有分開。",
   "suggested_fix_zh": "把敘事事實（舜不告而娶、為無後也、君子以為猶告也）維持 explicit / primary_text，只引原文；「為」讀去聲、為了避免無後的讀法，與「例外」框架一併另列 tradition_commentary / interpretive，引朱注「為無之為，去聲」和「舜告焉則不得娶，而終於無後矣」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "exceptions[0] / principle 的對應",
   "problem_type": "classification",
   "explanation_zh": "exceptions 欄掛在「不孝有三，無後為大」這條 principle 底下，但舜的事不是這條 principle 的例外，而是它的應用：為避免無後而不告。note_zh 把它說成是「娶妻應告父母」的例外，那條規範卻只出現在 assumptions，不在 principle。整理者在 curation_notes 說「例外」框架出自朱注，但朱注用的詞是「權」（與「禮」「正」相對），「例外」是整理者自己的概括，說成出自朱注略有誇大。",
   "suggested_fix_zh": "在 note_zh 或 curation_notes 中說明「例外」是整理者對朱注「權」的概括，並寫明這筆例外針對的是 assumptions 裡的「告」規範，不是 principle 本身；或把這筆改成 principle 的應用案例，另在註記中連到 clm.m4a26.c。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "assumptions[0].statement_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "statement 寫「娶妻前通常應稟告父母，所以「不告」才需要辯護」。朱注只有「告者禮也」，「通常」和「所以不告才需要辯護」是推演，不是朱注的字面。「舜告焉則不得娶」說的是舜這一次告了會怎樣，不是一般規範的證據，卻放在同一筆證據裡支持「通常應告」。",
   "suggested_fix_zh": "statement 改為貼近朱注：「依朱注，稟告父母屬於禮。」「所以需要辯護」的部分可拿掉，或註明是整理者的推論；「舜告焉則不得娶」可移到說明舜為何不告的另一筆。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "interpretation_status / exceptions 的整體定位",
   "problem_type": "other",
   "explanation_zh": "interpretation_status 標為 direct_textual_claim，reading.basis 為 primary_text，但整個 exceptions 與 assumptions 都明確依賴朱注的讀法與框架，且 known_issues 只提「三」的內容，沒提「例外／權」框架同樣出自注疏。整體讀者只看 known_issues 時，看不出本主張有一半內容是注疏層。",
   "suggested_fix_zh": "在 known_issues_zh 增列：「舜不告而娶的『例外／權』框架與『為』的讀法出自朱注，原文只記述行為與君子的評語。」"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "exceptions[0].support.note_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "note_zh 說「為無後也」讀作「為了（避免）無後」是「依朱注的讀音」。但朱注只說「為無之為，去聲」，只定讀音（為：因為、為了），沒有說「避免」。「避免／lest」的意思來自 Legge 英譯「lest he should have no posterity」，也帶有整理者的解讀。原文和朱注都只支持「為了無後這件事（的緣故）」。把「避免」歸給朱注，是誤記出處。",
   "suggested_fix_zh": "改寫為：「為」讀去聲（因為、為了）依朱注；譯作「為了避免無後」則依英譯「lest」，是翻譯層的讀法。evidence 加上 translation 層的英譯句。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "exceptions[0].support",
   "problem_type": "layer_mislabel",
   "explanation_zh": "修訂後，這筆 support 的 layer 仍是 primary_text、status 仍是 explicit，evidence 卻放進了 role 為 commentary 的朱注「為無之為，去聲」。note_zh 自己也承認兩件事：「為了避免」的讀法依注疏，「例外」框架出自朱注。一筆標為原文層 explicit 的元素，靠注疏引文撐住關鍵讀法，等於把注疏層的內容混進原文層的 explicit 判定。這和本庫「explicit 保留給原文層」的約定在精神上衝突。",
   "suggested_fix_zh": "拆成兩筆。第一筆是原文敘事，只引原文，explicit／primary_text，statement 用中性措辭（如「舜沒有稟告就娶妻，原文說是『為無後』」）。第二筆把「為讀去聲、為了避免無後」和「此為禮之權、是例外」標為 interpretive／tradition_commentary（朱熹），引「為無之為，去聲」和「告者禮也。不告者權也」。"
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
