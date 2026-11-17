# Round-3 fix task: clm.m4a26.c

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.4A.26",
   "candidate_ids": [
    "c3",
    "c4"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c3（朱熹）與 c4（范氏，集注所引，同一社群）。這筆把原文的例外收窄——詮釋改變了例外的範圍。第二輪（獨立複核後）修訂：原則補上范氏「權非體道者不能用」「出於不得已」的引文；「正／權」改標為范氏語；刪去「援引此例」「常人」「極端處境」等整理者用語。"
  }
 }
}
```

## Outstanding items (16)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "exceptions[0].statement_zh（「父如瞽瞍、子如大舜」「極端處境」）",
   "problem_type": "other",
   "explanation_zh": "范氏用的是專名「瞽瞍」「大舜」，沒有說「如」。這可以讀成只限舜這個歷史個案，也可以讀成凡是類似處境都適用。把「非」改寫成「如」，等於選了類推的讀法，卻沒有說明。「極端處境」也是整理者自己加的形容詞。",
   "suggested_fix_zh": "保留原文措辭「父為瞽瞍、子為大舜」，並在 note 裡註明：這個例外是只限舜本人，還是可以類推到相似處境，原文沒有定論。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "「如」已改回「為」，引號與「極端處境」也已刪。但建議的 note（原文是只限舜本人，還是可類推，沒有定論）沒有加。curation_notes 反而說「把原文的例外收窄」，這是策展者的判斷，沒有文本依據。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "「如」已改成「為」，「極端處境」也已刪除。不過建議的說明沒有加上：原文沒有判定例外是只限舜本人，還是可以類推到相似處境。而且新的寫法「處境不同而想不告而娶，就不成立」隱含「處境相同就可以」，還是偏向類推的讀法。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-6",
  "first_round_finding": {
   "element": "scope（status: undetermined, note「原文未說明」）",
   "problem_type": "status_underclaim",
   "explanation_zh": "這筆主張是依朱熹／范氏的讀法立的，而范氏明白說了適用對象：「常道人皆可守」（守禮、要稟告，是對所有人的要求），「權非體道者不能用」（只有體道的人能用權）。只因為《孟子》原文沒說，就把 scope 標成 undetermined，混淆了 primary_text 和 tradition_commentary 兩個層級。",
   "suggested_fix_zh": "把 addressees_zh 寫成「一般人（須守常道、稟告而娶）；能用權者限於體道者」，status 改成 interpretive、layer 改成 tradition_commentary，並引用范氏的原句。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "同 Sonnet n5：scope 仍標 undetermined／curator／原文未說明，沒有採用范氏「常道人皆可守，權非體道者不能用」作為 tradition_commentary 層的範圍。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 沒有修改，仍以《孟子》原文未說明為由標成 undetermined／curator，沒有改成依范氏「常道人皆可守，權非體道者不能用」標 interpretive／tradition_commentary，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-7",
  "first_round_finding": {
   "element": "assumptions（空）",
   "problem_type": "missing_reading",
   "explanation_zh": "這個讀法有幾個前提，提供的文本裡都寫明了，卻沒有列出來：(1) 趙氏說「三者之中，無後為大」，也就是無後是最大的不孝；(2) 朱熹說「舜告焉則不得娶，而終於無後矣」，也就是稟告就娶不成，所以才有不得已的處境。這兩點正是「不告」可以算作權的理由。",
   "suggested_fix_zh": "在 assumptions 補上這兩個前提，分別標出趙氏和朱熹，layer 都是 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 仍為空，趙氏「無後為大」和朱熹「舜告焉則不得娶，而終於無後矣」這兩個前提沒有列出。resolution 與 curation_notes 都沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 仍是空的。趙氏「三者之中，無後為大」和朱熹「舜告焉則不得娶，而終於無後矣」這兩個前提都沒有列出，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-8",
  "first_round_finding": {
   "element": "principle / justifications（遺漏朱熹「權而得中，則不離於正」「猶告，言與告同也」）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹沒有把「權」當成離開禮，而是說「權而得中，則不離於正」，並把「猶告」解成「與告同」。principle 只寫「稟告是禮，不稟告是權」，容易讓人以為禮和權互相對立，漏掉朱熹認為得中的權仍合於正這個關鍵限定。而且標題寫「朱熹／范氏」，把兩人的話合在一起，沒有分清哪一句是誰說的。",
   "suggested_fix_zh": "在 justifications 補上「蓋權而得中，則不離於正矣」（朱熹），並在敘述裡分別標出朱熹和范氏各自說的話。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱熹「蓋權而得中，則不離於正矣」「猶告，言與告同也」仍未收入。principle 仍只寫「稟告是禮，不稟告是權」，讀者可能以為禮與權對立。不過標題與 statement 現在已分別標出朱熹和范氏各自的話，這一小部分有改善。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "principle 已經分別標出「（朱熹）」和「（范氏）」，歸屬比較清楚。不過朱熹「蓋權而得中，則不離於正矣」和「猶告，言與告同也」仍沒有收入，principle 單寫「稟告是禮，不稟告是權」，還是容易讓人讀成禮與權對立。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "exceptions[0].statement_zh",
   "problem_type": "invented_content",
   "explanation_zh": "陳述用引號寫「父如瞽瞍、子如大舜」，但原文是反面的「父非瞽瞍，子非大舜」，引號內是改寫，不是逐字引文。「極端處境」和「例外只在…才成立」也是策展者加上的詮釋。范氏只說「權出於不得已」，並說非體道者不能用，沒有說只限舜這種處境。此外，這條例外漏了范氏同時要求的「體道者」條件。",
   "suggested_fix_zh": "改成貼近原文的寫法：范氏認為，不是瞽瞍之父、大舜之子卻欲不告而娶者是罪人，權只限不得已且體道者。去掉引號，並刪除「極端處境」和「只在」這類加強語氣的詞。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "引號內的改寫、「極端處境」「只在」都已刪，改為「父為瞽瞍、子為大舜」，貼近原文。但 exceptions 仍沒有「體道者」條件，而且新寫的「作為『不告』可以成立的情形」是從反面條件推出來的，范氏沒有明說。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "引號內的「如」、「極端處境」、「只在」都已刪除，改寫成「父為瞽瞍、子為大舜」。不過有兩點沒處理：一是這條例外仍沒提到范氏要求的「體道者」「不得已」條件，只在 principle 出現；二是「作為『不告』可以成立的情形」是從范氏反面條件句推回來的讀法，所引的「若父非瞽瞍，子非大舜」本身沒有說這個情形成立。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "scope（status=undetermined，note「原文未說明」）",
   "problem_type": "status_underclaim",
   "explanation_zh": "注疏其實有說明適用對象與條件。范氏說「常道人皆可守，權非體道者不能用」，所以常道對所有人，權只對體道且不得已者。這項主張自己的後果欄也把對象寫成「常人」，與 scope 的 addressees=null 互相矛盾。「原文未說明」的說法太弱，也沒有區分孟子本文與注疏。",
   "suggested_fix_zh": "把 scope 改成 interpretive，layer 為 tradition_commentary，addressees 填「人皆（常道）／體道者（權）」，並引「常道人皆可守，權非體道者不能用也」。note 可註明孟子本文本身確實沒有說明範圍。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined／curator／addressees=null／「原文未說明」。但 principle 現在已引范氏「常道人皆可守，權非體道者不能用」，等於注疏有說明對象，scope 與 principle 自相矛盾。resolution 沒提這點，也沒有說明不改的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined／curator／「原文未說明」，addressees 仍是 null。resolution 和一般政策都沒有說明為什麼不採納。修訂後 principle 已經寫出「常道人人可守，權只有體道者能用」，scope 卻仍說原文未說明，兩個元素反而更不一致。原本「常人」造成的矛盾，已隨著刪除「常人」而消失。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-6",
  "first_round_finding": {
   "element": "justifications 整體（遺漏朱熹自己的理由）",
   "problem_type": "missing_reading",
   "explanation_zh": "此主張標示讀者為「朱熹（含所引范氏）」，justifications 卻只有范氏的正／權定義。朱熹自己給的理由沒有收入：「舜告焉則不得娶，而終於無後矣」是不告為權的具體原因，「蓋權而得中，則不離於正矣」說明權仍不離正，「猶告，言與告同也」解釋「猶告」。因此這項主張偏重范氏對常人的禁止，朱熹對舜行為的辯護被省略。",
   "suggested_fix_zh": "補上朱熹自己的理由，例如「告則不得娶而無後」和「權而得中則不離於正」，各自附 int.m4a26.zhuxi.quan 或原注的引文。若這些屬於另一個主張，就在 known_issues 註明本主張只涵蓋範圍較窄的一面。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍只有范氏的正／權定義。朱熹自己的理由「舜告焉則不得娶，而終於無後矣」和「蓋權而得中，則不離於正矣」都沒收入，known_issues 也沒有說明本主張只涵蓋較窄的一面。reading 仍標示「朱熹（含所引范氏）」。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍只有范氏的正／權定義。朱熹自己的理由，例如「舜告焉則不得娶，而終於無後矣」、「蓋權而得中，則不離於正矣」，都沒有收入，known_issues 也沒有說明本主張只涵蓋其中一面，curator 也沒有提出不採納的理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-7",
  "first_round_finding": {
   "element": "known_issues_zh（空）／reading.label_zh",
   "problem_type": "other",
   "explanation_zh": "int.m4a26.fanshi 的標頭註明「范氏（集注所引；身分本輪未考定）」，可見范氏身分尚未確定。此主張卻把范氏合併在「朱熹（含所引范氏）」之下，known_issues 為空，沒有交代這個不確定性。另外，朱熹引范氏只代表他認可其說，不等於這是朱熹自己的主張。",
   "suggested_fix_zh": "在 known_issues_zh 補一句：范氏身分未考定，內容經朱熹《集注》引用，是否等同朱熹自己的立場並未明說。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍為空，label 仍是「朱熹（含所引范氏）」。int.m4a26.fanshi 標頭寫明「身分本輪未考定」，主張裡沒有任何交代，朱熹引用范氏是否等於自己的立場也沒說明。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍是空的。int.m4a26.fanshi 標明「身分本輪未考定」，這筆主張卻沒有交代。curation_notes 只寫了「集注所引，同一社群」，沒有說明范氏身分不確定，也沒有說明朱熹引用不等於他明言自己的立場。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "exceptions[0].statement_zh（「作為『不告』可以成立的情形」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "范氏原文只有「權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。他沒有說「舜的處境是不告可以成立的情形」。這是從反面條件推出來的，卻寫成范氏的主張。另外，「父為瞽瞍」是處境，「子為大舜」是當事人的德性，statement 把兩者合稱「處境」，又漏掉前面「權非體道者不能用」的體道者條件。evidence 只引了條件片段「若父非瞽瞍，子非大舜」，沒有引到「欲不告而娶」。",
   "suggested_fix_zh": "改成貼近原文的寫法：范氏說，父非瞽瞍、子非大舜而想不告而娶者，是天下之罪人；權只有體道者在不得已時才能用。若保留「舜的情形可以成立」這個意思，就標明是從反面推出的詮釋。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope（與 principle 的矛盾）",
   "problem_type": "status_underclaim",
   "explanation_zh": "principle 已引范氏「常道人皆可守，權非體道者不能用也」，這就是注疏對適用對象的說明。scope 卻仍是 addressees_zh=null、conditions_zh=null、layer=curator、status=undetermined，note 只寫「原文未說明」。同一筆主張內部互相矛盾，也沒有區分孟子本文（確實沒說）和范氏注疏（有說）。",
   "suggested_fix_zh": "scope 改成 interpretive、tradition_commentary，addressees 寫「人皆（守常道）／體道者（用權）」，conditions 寫「出於不得已」，並引范氏原句。note 註明《孟子》本文本身沒有說明範圍。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "curation_notes_zh（「這筆把原文的例外收窄」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "孟子原文（「舜不告而娶，為無後也，君子以為猶告也」）並沒有陳述一個可供「收窄」的例外，這是策展者的判斷。說「詮釋改變了例外的範圍」，等於預設原文有一般性的例外，卻沒有引文支持。",
   "suggested_fix_zh": "改成貼近文本的說法，例如：原文只記舜一事，范氏另外加上「父非瞽瞍，子非大舜」的限定。如果是策展者的推論，就標明是 model_inference 或 curator。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "claim_type（action_prohibition）與 principle／title 的對應",
   "problem_type": "classification",
   "explanation_zh": "claim_type 是 action_prohibition，但 principle 與標題講的是禮與權的分別、誰能用權，並沒有一句陳述的禁止行為。禁止的意思只在 claimed_consequences（「欲不告而娶，則天下之罪人」）裡。標題「不告是權」更像是在為不告開脫，而不是禁止。",
   "suggested_fix_zh": "在 principle 補上范氏的禁止句，使 claim_type 有對應；或把類型改成較貼近的類別，並在 known_issues 說明這筆主張同時含有許可（舜）與禁止（常人）兩面。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "known_issues_zh／reading.label_zh（「朱熹（含所引范氏）」）",
   "problem_type": "other",
   "explanation_zh": "principle 的 statement 現在把朱熹與范氏的話併成一句（以括號標出處），標題又寫「朱熹／范氏」。朱熹只是在集注引用范氏，是否同意其說，文本沒有明說；而 int 標頭註明范氏「身分本輪未考定」。這個不確定性仍沒有在 known_issues 裡交代。",
   "suggested_fix_zh": "在 known_issues_zh 補一句：范氏身分未考定，內容經朱熹集注所引，不等於朱熹自己的立場。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "claim_type / principle.statement_zh",
   "problem_type": "classification",
   "explanation_zh": "修訂後的 principle 只剩定義性的陳述：稟告是禮、不稟告是權、權只有體道者能用。原本帶有禁止意味的部分（處境不同卻不告而娶就是罪人）已經移到 claimed_consequences。claim_type 仍標 action_prohibition，可是 principle 本身沒有說要禁止什麼行為，類型和原則內容對不上。",
   "suggested_fix_zh": "在 principle 補上禁止的內容，例如依范氏寫成「非體道者、非不得已，不可不告而娶」，引文用「權非體道者不能用也」和「若父非瞽瞍…則天下之罪人也」。或者重新考慮 claim_type。"
  }
 },
 {
  "item": "N7",
  "new_issue": {
   "element": "exceptions[0].statement_zh 與 evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "陳述說范氏把舜的處境當作「『不告』可以成立的情形」，但引文只有反面條件「若父非瞽瞍，子非大舜」。范氏沒有正面說舜的情形成立，這是從反面條件句推回來的。正面認可的話其實是孟子原文「君子以為猶告也」和朱熹「不告者權也」。另外，「舜的處境（父為瞽瞍、子為大舜）」和「處境不同」把「子為大舜」這個當事人德性條件也歸成處境，和 principle 裡「權只有體道者能用」的人的條件互相脫節。",
   "suggested_fix_zh": "改成「范氏以反面條件表示：父非瞽瞍、子非大舜而欲不告而娶，則為天下之罪人；由此推知舜的情形不在此列」，並註明這是推論。用語上把「父為瞽瞍」（處境）和「子為大舜」（體道之人）分開，不要統稱為處境。"
  }
 },
 {
  "item": "N8",
  "new_issue": {
   "element": "principle.statement_zh（「而且出於不得已」）",
   "problem_type": "other",
   "explanation_zh": "范氏原文是「蓋權出於不得已者也」。「蓋」是說明性的語氣，意思是權本來就出於不得已，是在解釋權的性質。陳述寫成「而且出於不得已」，讀起來像在體道之外另加一個並列條件，語氣稍有改動。",
   "suggested_fix_zh": "改成「權只有體道者能用，因為權本是出於不得已（范氏）」，或「權是不得已時才用的，只有體道者能用」。"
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
