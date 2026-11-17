# Round-3 fix task: clm.an1436.b

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an1436.b",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：「直」＝對所怨之人好惡取捨一以至公無私",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an1436.zhuxi.zhi",
   "int.an1436.zhuxi.laozi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹"
 },
 "principle": {
  "statement_zh": "對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必以德回報，不可忘。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"
    },
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所德者，則必以德報之，不可忘也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "以德報怨看似厚道，其實出於有意之私，使怨與德的回報都失去公平。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。"
     }
    ]
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "照孔子的話做，怨與德的回報各得其所；而且「怨有不讎」，仍不失寬厚。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "必如夫子之言，然後二者之報各得其所。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然怨有不讎，而德無不報，則又未嘗不厚也。"
     }
    ]
   },
   "outcome_type": "relational",
   "direction": "if_followed"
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
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an1436.a"
 ],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.14.36",
   "candidate_ids": [
    "c2"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c2；補上朱熹「怨有不讎」一句——它說明「直」不等於報復，這是比較時的關鍵。第二輪（獨立複核後）修訂：原則與後果都補足引文。"
  }
 }
}
```

## Outstanding items (12)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "justifications",
   "problem_type": "missing_reading",
   "explanation_zh": "原文本身有一個明確的理由：孔子反問「何以報德？」，朱注解為「於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，意思是以德報怨會讓報德無以為繼。這是 primary_text 層就有的論證，claim 卻只收了朱熹「出於有意之私」那一條。",
   "suggested_fix_zh": "新增一條 justification：以德報怨，則無以報有德之人。evidence 引原文「何以報德？」（primary_text，status explicit），再引朱注「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」作 tradition_commentary 佐證。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "沒有新增「以德報怨，則無以報有德之人」這條 justification。朱注「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」仍未收錄。這條 claim 屬於朱熹讀法，至少應以 tradition_commentary 層補入；要不要另引原文「何以報德？」可以斟酌。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "沒有新增以原文「何以報德？」為依據的 justification。孔子反問本身就是原文層的理由，claim 仍只收朱熹「有意之私」這條評價。整理紀錄沒有回應。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」。不過原文的情境就是如何回報別人的怨或德，朱注也明說適用於「於其所怨者」和「於其所德者」。適用對象（自己所怨的人、對自己有恩的人）其實找得到依據。",
   "suggested_fix_zh": "addressees 或 conditions 填入「回應自己所怨之人，以及對自己有恩之人」，引「於其所怨者」「於其所德者」，layer 標 tradition_commentary。若要維持 undetermined，note 應寫清楚未說明的是哪一項（例如施行者的身分），不要整體寫成原文未說明。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined，note 仍寫「原文未說明」。朱注明確以「於其所怨者」「於其所德者」劃出適用對象，這條 claim 正是朱熹讀法。整體寫「原文未說明」不準確，curator 也沒有回應。"
   },
   {
    "status": "finding_was_wrong",
    "comment_zh": "scope 指規範適用的對象或條件。原文和集注都沒有說明這點，例如施行者是誰、是否限於某類人，所以 undetermined 並無不當。「所怨者」「所德者」其實已是原則陳述的內容，並非 scope。不過 note「原文未說明」寫得籠統，可以再具體些，但這不是實質錯誤。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "reading.interpretation_ids",
   "problem_type": "other",
   "explanation_zh": "interpretation_ids 列了 int.an1436.zhuxi.laozi（「或人所稱，今見老子書」），但 claim 的各項內容都沒有用到這段。這段只考證「以德報怨」出自老子書，和「直」的定義或理由無關。",
   "suggested_fix_zh": "從 interpretation_ids 移除 int.an1436.zhuxi.laozi。若要保留出處考證，可放在 known_issues_zh 或背景欄位。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "同 sonnet #3：int.an1436.zhuxi.laozi 仍留在 interpretation_ids，各元素都沒用到，也沒有說明。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "與 sonnet 第 3 條相同，int.an1436.zhuxi.laozi 仍保留，沒有說明理由。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-6",
  "first_round_finding": {
   "element": "claim_type",
   "problem_type": "classification",
   "explanation_zh": "原文「以直報怨，以德報德」是在規定該怎麼回報；朱熹對「直」的界定也是回報時取捨的方式（「愛憎取捨，一以至公而無私」），不是在描述一種持久的品格。標成 virtue_or_character 說得通，但標成行為規範類可能更貼切。",
   "suggested_fix_zh": "考慮改用行為規範類的 claim_type（例如 norm／prescription），或在 known_issues_zh 說明為何歸為 virtue_or_character。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 virtue_or_character，known_issues_zh 也沒有說明歸類理由。原發現只是建議斟酌，問題輕微，但 curator 沒有處理也沒有回應。"
   },
   {
    "status": "finding_was_wrong",
    "comment_zh": "本 claim 的重點是朱熹如何界定「直」這個德目（以至公無私為內容），歸為 virtue_or_character 說得通。原審查者也承認「說得通」，只是偏好另一類，所以不算錯誤。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "reading.interpretation_ids（int.an1436.zhuxi.laozi）",
   "problem_type": "other",
   "explanation_zh": "reading 列了 int.an1436.zhuxi.laozi（「或人所稱，今見老子書」，講「以德報怨」出自老子），但 principle、justifications、consequences 的陳述和引文都沒用到它，也沒有任何元素說明這條出處怎麼影響主張。這條 ID 在此沒有支撐作用，容易讓人以為主張涵蓋了「出自老子」這個論點。",
   "suggested_fix_zh": "移除這條 interpretation_id，或把「以德報怨之說出自老子（朱熹注）」另寫成帶引文的背景陳述。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "reading.interpretation_ids 仍列著 int.an1436.zhuxi.laozi（「或人所稱，今見老子書」），但 principle、justifications、consequences 都沒用到它。curator 的處理說明和一般政策也沒有交代保留的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "reading.interpretation_ids 仍列 int.an1436.zhuxi.laozi（只考證「以德報怨」見於老子書）。claim 的各陳述與引文都沒用到它，整理紀錄和 known_issues 也沒說明保留的理由，所以不能算有正當理由的拒絕。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "justifications[0]（朱熹的論證結構）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹注的推理有兩層。第一層是反問：「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，也就是孔子「何以報德」的邏輯。第二層是評價：或人之言「可謂厚矣」，但「出於有意之私」。主張的 justification 只記了第二層，漏掉第一層，也就是「怨與德的回報無法區分」這個結構性理由。",
   "suggested_fix_zh": "補一條 justification，引「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」，並標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍只有「出於有意之私」這一條。朱注裡「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」這層推理沒有補進來，這是孔子「何以報德」在朱熹讀法中的直接解說。curator 沒說明為何不採納。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍只有「出於有意之私」一條。集注「言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？」這層推理（以德報怨使報德無以為繼）沒有收進來。整理紀錄沒有提到這條意見。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "known_issues_zh / assumptions",
   "problem_type": "other",
   "explanation_zh": "主張把「直」定義為「愛憎取捨，一以至公而無私」，這是朱熹的詮釋，不是原文字義。原文只說「以直報怨」。主張已標 interpretive、basis 為 interpretation，這部分沒問題。不過 known_issues_zh 為空，沒有註明「直」的內容是朱熹所加，也沒說明提供的材料裡沒有其他讀法可比較。譯文把「直」譯成 justice，與朱熹的「至公」大致吻合，但譯文層本身並未支撐「無私」這層意思。",
   "suggested_fix_zh": "在 known_issues_zh 註明「直＝至公無私」是朱熹的詮釋，原文僅作「以直報怨」。"
  },
  "recheck": [
   {
    "status": "declined_justified",
    "comment_zh": "known_issues_zh 仍是空的。不過 reading.basis=interpretation、label_zh=朱熹，標題也寫明「朱熹：」，support 全標 tradition_commentary / interpretive。依本庫約定，這已表明「直＝至公無私」是朱熹的讀法，不是經文字義。另立 known_issue 只是重複說明，不補不構成錯誤。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍為空。不過 title_zh 和 label_zh 都已標明這是朱熹的讀法，support 也是 interpretive 加 tradition_commentary，所以「直＝至公無私」被誤當成原文字義的風險很低。這條只是建議補註記，沒補也不算嚴重缺漏。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "justifications[0].statement_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "陳述開頭「以德報怨看似厚道」對應的是朱注「或人之言，可謂厚矣」，但 evidence 只引了「然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也」，沒有收「可謂厚矣」。另外朱熹原話是「可謂厚矣」（可以說是厚道了），先承認它確實厚道再轉折。「看似」帶有「其實不厚」的意味，語氣比原注更強。",
   "suggested_fix_zh": "在 evidence 補上「或人之言，可謂厚矣。」，並把「看似厚道」改成「固可謂厚道」或「雖可說厚道」，以貼合朱注的讓步語氣。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "title_zh",
   "problem_type": "other",
   "explanation_zh": "標題寫「好惡取捨一以至公無私」，用了朱注的「一以至公」句式，看起來像引文，但把原注的「愛憎取捨」換成了「好惡取捨」，又省掉「而」字。這是半引半改的寫法，容易被誤當成朱注原文。",
   "suggested_fix_zh": "改成貼合原注的「愛憎取捨，一以至公而無私」，或改用明顯是轉述的措辭，例如「直＝對所怨之人的愛憎取捨完全出於公心」。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "justifications[0].statement_zh「以德報怨看似厚道」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "引文只有「然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。」，沒有「看似厚道」的依據。「厚」的來源是前一句「或人之言，可謂厚矣」，但這句沒有引。朱熹是先承認這話「可謂厚矣」，再說它「出於有意之私」。把它寫成「看似厚道」，帶有「只是表面厚道」的意思，比注文的讓步語氣更強。",
   "suggested_fix_zh": "在 evidence 補上「或人之言，可謂厚矣。」，或把陳述改成「朱熹承認以德報怨可謂厚，但以聖人之言看，它出於有意之私」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "curation_notes_zh「它說明『直』不等於報復」",
   "problem_type": "commentary_as_primary",
   "explanation_zh": "整理紀錄說「怨有不讎」說明「直」不等於報復，並稱這是比較的關鍵。集注只說「怨有不讎，而德無不報，則又未嘗不厚也」，是在論證直道不失厚，沒有直接說「直」不等於報復。「不等於報復」是整理者的推論，卻寫得像注文本身的話。",
   "suggested_fix_zh": "改寫為「整理者讀為：此句使直道不致淪為報復」，或明確標示為整理者的推論。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "justifications / claimed_consequences 的 evidence 來源與 reading.interpretation_ids",
   "problem_type": "other",
   "explanation_zh": "reading 只列了 int.an1436.zhuxi.zhi 和 laozi，這兩段都止於「不可忘也」。justification 和 consequence 的引文則引自 analects.14.36 的 commentary（segment 層），沒有對應的 int.* 條目，因此 reading 宣稱涵蓋的詮釋範圍，比實際引用的集注範圍窄。內容確實出自朱熹，這只是引用標記不一致，不是內容錯誤。",
   "suggested_fix_zh": "為「或人之言，可謂厚矣……」「必如夫子之言……」等句建立對應的 int.* 詮釋條目並列入 reading，或在備註說明這些引文取自集注全文。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.14.36/original
或曰：「以德報怨，何如？」子曰：「何以報德？以直報怨，以德報德。」

### analects.14.36/translation
Chapter XXXVI. 1. Some one said, "What do you say concerning the principle that injury should be recompensed with kindness?" 2. The Master said, "With what then will you recompense kindness? 3. "Recompense injury with justice, and recompense kindness with kindness."

### analects.14.36/commentary
或人所稱，今見老子書。德，謂恩惠也。
言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。或人之言，可謂厚矣。然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。必如夫子之言，然後二者之報各得其所。然怨有不讎，而德無不報，則又未嘗不厚也。此章之言，明白簡約，而其指意曲折反覆。如造化之簡易易知，而微妙無窮，學者所宜詳玩也。

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。
