# Round-3 fix task: clm.an1523.b

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an1523.b",
 "segment_ids": [
  "analects.15.23"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹／尹氏：推己及物；求仁之方",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an1523.zhuxi",
   "int.an1523.yinshi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹（含所引尹氏）"
 },
 "principle": {
  "statement_zh": "朱熹以「推己及物，其施不窮」解此章，所以可以終身奉行；尹氏說孔子這是告訴子貢「求仁之方」。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an1523.zhuxi",
     "quote": "推己及物，其施不窮，故可以終身行之。"
    },
    {
     "interpretation_id": "int.an1523.yinshi",
     "quote": "孔子告以求仁之方也。"
    }
   ],
   "note_zh": "朱注沒有寫成「恕者，推己及物」的定義句；說它是在解「恕」，是依注文緊接「其恕乎」的位置推得。"
  }
 },
 "justifications": [
  {
   "statement_zh": "尹氏：推到極處，連聖人的無我也不出乎此。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.15.23",
      "role": "commentary",
      "quote": "推而極之，雖聖人之無我，不出乎此。"
     }
    ]
   },
   "kind": "appeal_to_authority"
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
   "statement_zh": "仁是可以循方法去求的（尹氏「求仁之方」）；原文本章沒有提到仁。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an1523.yinshi",
      "quote": "孔子告以求仁之方也。"
     }
    ]
   },
   "kind": "other"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an1523.a"
 ],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.15.23",
   "candidate_ids": [
    "c3"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c3（尹氏）加上候選 c1 中原本放錯層的朱熹理由。第二輪（獨立複核後）修訂：朱熹與尹氏的話分開標示；刪去「最高境界」。"
  }
 }
}
```

## Outstanding items (14)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "justifications（缺漏）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹注明白給了理由：「其施不窮，故可以終身行之」，意思是推己及物的應用沒有窮盡，所以能終身奉行。這正好回答子貢「可以終身行之」的問題，是注文中最直接的論證，卻沒有列進 justifications。尹氏的「學貴於知要。子貢之問，可謂知要矣」與「終身行之，不亦宜乎」也都沒有收錄。",
   "suggested_fix_zh": "新增一條 justification：「朱熹：推己及物，其施不窮，故可以終身行之」，layer 為 tradition_commentary，status 為 explicit（就注文本身而言），evidence 引 int.an1523.zhuxi。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "朱熹「其施不窮，故可以終身行之」的因果理由已經寫進 principle 陳述，但仍沒有列為獨立的 justification；justifications 還是只有尹氏「無我」一條。尹氏的「學貴於知要」「終身行之，不亦宜乎」也沒有收錄。建議把理由標為 explicit 一點，依知識庫約定不採納是合理的。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "朱熹「所以可以終身奉行」的因果理由現在寫進 principle.statement_zh，但 justifications 仍只有尹氏「無我不出乎此」一條，沒有獨立的朱熹理由條目。尹氏的「學貴於知要…可謂知要」與「終身行之，不亦宜乎」仍未收錄，整理紀錄也沒有說明為什麼不收。建議把 status 標為 explicit 的部分，依 explicit 只留給原文層的約定，屬有理由的不採納。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "justifications[0].kind",
   "problem_type": "classification",
   "explanation_zh": "尹氏「推而極之，雖聖人之無我，不出乎此」是在說明這個原則推到極致時的涵蓋範圍或極限，屬於論證它的完備與高度，並沒有訴諸某個權威。標成 appeal_to_authority 不恰當。此外，這條 evidence 用的是 segment_id 加 role commentary，而不是 int.an1523.yinshi；但所附的 int.an1523.yinshi 摘錄只有「孔子告以求仁之方也」一句，沒有這句話，出處追溯不一致。",
   "suggested_fix_zh": "kind 改為說明原則涵蓋範圍或完備性的類別（例如 scope/completeness 或 reasoning）；evidence 註明這是集注所引的尹氏語，或擴充 int.an1523.yinshi 的摘錄，讓它包含這一句。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications[0].kind 仍標 appeal_to_authority。「推而極之，雖聖人之無我，不出乎此」是在說推恕到極處的涵蓋範圍，並沒有訴諸權威。evidence 仍用 segment_id＋role=commentary，int.an1523.yinshi 的摘錄也沒有擴充到這一句，出處標示不一致的問題還在。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "kind 仍是 appeal_to_authority，evidence 仍用 segment_id 加 role=commentary，沒有補進 int.an1523.yinshi 的摘錄。整理紀錄與政策都沒有說明不採納的理由。「推而極之，雖聖人之無我，不出乎此」說的是涵蓋範圍或極致，標成訴諸權威確實勉強。不過 statement 已寫明是「尹氏：」，歸屬已經清楚。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」，與文本不符。原文明說「可以終身行之」（時間範圍是終身），施行對象是「人」（勿施於人）。朱熹注把對象擴大成「物」（推己及物），還說「其施不窮」。原文的「人」和注文的「物」之間有範圍上的差異，值得記錄，卻被整個略過了。",
   "suggested_fix_zh": "scope 的 conditions 填「終身奉行」（primary_text，explicit）。另記一條注釋層的範圍：朱熹把對象由「人」推廣到「物」（tradition_commentary，interpretive），並在 known_issues_zh 註明這與原文「勿施於人」的差異。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined，note 仍寫「原文未說明」。但原文子貢問句明說「可以終身行之」，對象是「人」；朱注把對象推為「物」，又說「其施不窮」。這些都沒有記錄，修訂紀錄也沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 addressees 與 conditions 皆為 null，status 為 undetermined，note 仍寫「原文未說明」。但原文有子貢的問句「可以終身行之」，尹氏也寫「孔子告以」，所以「終身」與對象（子貢）並非全無依據。朱熹把「人」推廣到「物」的差異也沒有記錄。整理者沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-6",
  "first_round_finding": {
   "element": "known_issues_zh",
   "problem_type": "other",
   "explanation_zh": "原文是否定句式（己所不欲，勿施於人），朱熹的「推己及物」則是比較積極的推擴說法，兩者表述方向不同。這是比較倫理學常討論的差異（消極金律與積極推己），但 known_issues_zh 是空的，沒有提醒讀者這個解讀是在原文之上推進一步。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：原文是否定式的「勿施於人」，朱注改用「推己及物」的推擴說法，兩者不完全等同。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍是空的。原文是否定式的「勿施於人」，朱注則是推擴式的「推己及物」，這個差異沒有提醒讀者，也沒有說明為什麼不採納。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍是空的。原文是否定式的「己所不欲，勿施於人」，朱注是「推己及物，其施不窮」的推擴說法，兩者不完全等同，這一點仍沒有提醒讀者。整理者沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-1",
  "first_round_finding": {
   "element": "justifications[0]（尹氏：推到極處，聖人無我不出乎此）",
   "problem_type": "other",
   "explanation_zh": "這條的引文「推而極之，雖聖人之無我，不出乎此」不在 int.an1523.yinshi 的逐字摘錄裡。該摘錄只有「孔子告以求仁之方也」。這句只見於 analects.15.23/zhuxi-commentary，是朱熹轉引尹氏的話。本主張的 reading.interpretation_ids 列了 int.an1523.yinshi，但這條證據改用 segment_id＋role=commentary 指向集注，來源標示與同一主張的其他證據不一致。另外，這句話是在說恕的極致與涵蓋範圍，把它標成 kind=appeal_to_authority（訴諸權威）並不貼切，比較像推崇、擴大其地位。",
   "suggested_fix_zh": "把這條證據的出處標清楚，說明它是集注轉引尹氏的原話，不在 int.an1523.yinshi 摘錄內。若要保留這句，就補一個涵蓋它的 interpretation 片段。kind 改為較中性的類型，例如「說明其極致或涵蓋範圍」，不要標成訴諸權威。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "同 opus 第3條：kind 仍是 appeal_to_authority；這句話不在 int.an1523.yinshi 摘錄裡，evidence 也沒有註明是集注轉引的尹氏語，問題都沒有處理。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "與 Opus 第 3 點相同。這條證據仍用 segment_id＋commentary，沒有指向 int.an1523.yinshi，該摘錄也沒有擴充，kind 仍是 appeal_to_authority。statement 標明「尹氏：」，歸屬已經清楚，但上述問題仍在。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "justifications（遺漏朱熹自己的理由）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹的注文本身有一個明確的理由：「推己及物，其施不窮，故可以終身行之」，意思是恕之所以可終身行，是因為它的施用沒有窮盡。尹氏也另有理由：「學貴於知要，子貢之問可謂知要」，以及「終身行之，不亦宜乎」。justifications 只收了尹氏「無我不出乎此」這一條。朱熹的這個因果理由只被拿來當 principle 的證據，沒有列為理由，主張的陳述也沒有說明恕可終身行的原因，這屬於來源明確提供、卻被省略的理由。",
   "suggested_fix_zh": "新增一條 justification：因為推己及物，其施不窮，所以可終身行之（朱熹，tradition_commentary，interpretive）。尹氏的「知要」也可以視需要列為另一條。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "朱熹的因果理由只被併進 principle 陳述，沒有列成 justification；尹氏「知要」也仍然缺漏。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "與 Opus 第 2 點相同。朱熹的理由寫進了 principle.statement_zh，但沒有單獨列在 justifications，尹氏的「知要」也沒有收錄。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "scope（status=undetermined，note「原文未說明」）",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 的 evidence 是空的，並直接標為 undetermined。但在這個注疏解讀下，朱熹說「其施不窮，故可以終身行之」，尹氏說「終身行之」，已經給出時間與涵蓋面上的範圍（終身、施用無窮）。原文子貢的問句也有「終身行之」。「原文未說明」對 primary_text 層大致成立，但本主張是注疏層解讀，用「原文未說明」把範圍整個標成無資料，低估了來源。",
   "suggested_fix_zh": "把 scope 的時間或條件欄位依注疏填入「終身、施用不窮」，標為 interpretive／tradition_commentary。至於受話者，若仍沒有依據，可以單獨維持 undetermined，並把 note 改成「受話者與具體適用條件，注疏也未說明」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 沒有依注疏填入「終身、其施不窮」，note 也沒有改成「受話者與具體條件，注疏也未說明」，仍維持「原文未說明」。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 沒有改動，仍是 undetermined 並寫「原文未說明」。「終身」見於子貢的問句與朱注，對象（子貢）見於原文與尹氏注。這個 note 對本主張的詮釋層仍然是低估來源。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-6",
  "first_round_finding": {
   "element": "known_issues_zh（為空）",
   "problem_type": "other",
   "explanation_zh": "int.an1523.yinshi 的資料已註明「尹氏…一般認為是尹焞，本輪未考定」，身分並未確定。這個不確定性沒有寫進 known_issues_zh。claim 的 title 和 label 又直接把尹氏併入朱熹的解讀共同體。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：尹氏身分未考定，其說經朱熹轉引，這裡併入朱熹解讀共同體的做法只是便宜歸類。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "int.an1523.yinshi 的資料標明尹氏身分「本輪未考定」，但 known_issues_zh 仍是空的，沒有說明身分未定、其說經朱熹轉引，以及把尹氏併入 ic-zhuxi-jizhu 只是便宜歸類。label「朱熹（含所引尹氏）」只部分交代了轉引關係。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 仍是空的，尹氏身分未考定這一點沒有記錄。不過 label_zh 已改成「朱熹（含所引尹氏）」，表明尹氏是集注所引，合併歸類的問題有一部分緩解。title 仍寫「朱熹／尹氏」。本主張只稱「尹氏」，沒有把他認定為尹焞，所以這一點的影響不大。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "principle.support.note_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "note 說「解恕」是依「注文緊接『其恕乎』的位置」推得的。但依提供的資料，analects.15.23/commentary 是整章的注，原文「其恕乎」後面還有「己所不欲，勿施於人」，資料看不出朱注緊接在「其恕乎」之後。這個位置描述在提供的文本中找不到根據。",
   "suggested_fix_zh": "改成：「朱注沒有寫成『恕者，推己及物』的定義句；說它是在解『恕』，是依本章以『恕』為答、注文又呼應『可以終身行之』推得。」不要聲稱注文緊接在「其恕乎」之後。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "principle.statement_zh",
   "problem_type": "other",
   "explanation_zh": "「朱熹以『推己及物，其施不窮』解此章，所以可以終身奉行」主語不清，讀起來像是「朱熹這樣解」導致可以終身奉行。注文原意是「因為推己及物、其施不窮，所以（恕）可以終身行之」。另外，陳述本身已不提「恕」，note 卻在討論「說它是在解恕」，兩者有些脫節。",
   "suggested_fix_zh": "改成：「朱熹以『推己及物』解此章所答（即『恕』），並說因為『其施不窮』，所以可以終身行之；尹氏說孔子這是告訴子貢『求仁之方』。」"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "assumptions[0].statement_zh",
   "problem_type": "layer_mislabel",
   "explanation_zh": "「原文本章沒有提到仁」是對原文層的觀察，屬於策展者的說明，卻和尹氏的預設寫在同一個 tradition_commentary 層的陳述裡。這個觀察本身正確，但層次混在一起。",
   "suggested_fix_zh": "把「原文本章沒有提到仁」移到 note_zh，標明是整理者說明；陳述只保留「仁是可以循方法去求的（尹氏『求仁之方』所預設）」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.support.note_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "note 說「說它是在解『恕』，是依注文緊接『其恕乎』的位置推得」。但提供的來源裡，注文是附在整章之後的一整段（commentary），原文「其恕乎」後面還有「己所不欲，勿施於人」，看不出注文「緊接」在「其恕乎」之下，所以這個位置依據無法從來源核對。另外，修訂後的 statement 已經不再出現「恕」字，只說「解此章」，note 因此變成在解釋一個陳述裡已經沒有的內容，兩者脫節。",
   "suggested_fix_zh": "note 改成：朱注沒有明說所解的是「恕」還是整章，本陳述只說「解此章」，不做「恕＝推己及物」的等同。若要保留「解恕」的推論，就改述為「依注文位於『其恕乎』所在章之後推得」，並同時在 statement 裡寫出來。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "scope（與 principle.statement_zh 的內部不一致）",
   "problem_type": "other",
   "explanation_zh": "修訂後的 statement 已經寫「可以終身奉行」，並寫尹氏說孔子「告訴子貢」，所以「終身」與「子貢」兩點在本主張內部已有明確依據。但 scope 仍是 addressees_zh=null、conditions_zh=null，note 還寫「原文未說明」，與同一主張的 statement 以及原文（「子貢問曰」「可以終身行之者乎」）互相矛盾。這個不一致是修訂後才顯出來的。",
   "suggested_fix_zh": "scope 至少填入：時間範圍為終身（朱注與子貢問句）；受話者為子貢（原文與尹氏注）。note 改成「受話者與適用條件，朱注與尹氏注皆未另說明」。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "assumptions[0].statement_zh",
   "problem_type": "layer_mislabel",
   "explanation_zh": "statement 末尾的「原文本章沒有提到仁」是策展者對原文的觀察（原文確實沒有「仁」字），但整條放在 tradition_commentary 層、evidence 只有尹氏的一句，等於把策展者的說明算在注釋者頭上。「仁是可以循方法去求的」是從「求仁之方」推出來的，不是尹氏的原話。",
   "suggested_fix_zh": "把「原文本章沒有提到仁」移到 note_zh（curator 層），statement 只留「尹氏稱此為『求仁之方』，因而預設仁可循方法去求」。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。
