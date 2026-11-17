# Round-3 fix task: clm.an0206.c

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0206.c",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說（讀法乙）"
 },
 "principle": {
  "statement_zh": "子女能使父母不必擔心他陷於不義，只擔心他生病，才可說是孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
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
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹以前的未具名讀法，朱熹只是記錄者，並評為「亦通」。詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。",
  "內容與馬融注（clm.an0206.b）幾乎相同；兩者分屬不同的傳述，保留為各自獨立的紀錄、互不覆寫。",
  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.06",
   "candidate_ids": [
    "c3"
   ],
   "relation_to_candidates": "split"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "由候選 c3 拆出（見 clm.an0206.b）。第二輪（獨立複核後）修訂：類型由行為禁止改為德性／態度（這是「怎樣才可謂孝」的判準，不是禁令）；陳述改為貼近舊說原句。"
  }
 }
}
```

## Outstanding items (10)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "scope.addressees_zh = null，note「原文未說明」",
   "problem_type": "status_underclaim",
   "explanation_zh": "在這個主張採用的讀法裡，舊說明確以「人子」為主體（人子能使父母……）。原文也交代了這是孔子回答孟武伯的問孝，朱注還說明了武伯的身分（懿子之子，名彘）。寫成「原文未說明」、狀態 undetermined，低估了材料能提供的資訊：對象至少在注疏層是明確的「人子」。",
   "suggested_fix_zh": "把 addressees_zh 填成「人子（為人子女者）」，layer 標 tradition_commentary，status 標 explicit。另外可以附註：原文的情境是答孟武伯問，是否泛指所有人子，屬於詮釋問題。"
  },
  "recheck": [
   {
    "status": "declined_unjustified",
    "comment_zh": "scope.addressees_zh 仍是 null，note 仍寫「原文未說明」，也沒有說明為何不採納。舊說明確以「人子」為主體，集注也交代了武伯的身分，原文開頭「孟武伯問孝」也點出了提問者。因此「原文未說明」不夠準確。至少應補「人子」（layer 為 tradition_commentary），或把 note 改成只針對適用條件。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 完全沒改：addressees_zh 仍是 null，status 仍是 undetermined，note 仍寫「原文未說明」。但這筆主張所依的舊說明白以「人子」為主體，原文也交代了是答孟武伯問孝。依本庫的約定雖然不能標 explicit，仍可在 tradition_commentary 層填「人子」並標 interpretive。resolution 和通則都沒有說明為什麼不處理，而且「原文未說明」本身也不準確。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "support.status / interpretation_status",
   "problem_type": "status_overclaim",
   "explanation_zh": "兩處都標 contested，但提供的材料裡，這個讀法沒有被誰反對或爭論。朱熹說它「亦通」，是承認它可行，並不是否定它。材料呈現的是並存的多種讀法：朱熹正文主說是「守身不謹」，另有舊說，馬融注也近似舊說。這比較像 interpretive，而不是有人爭議的 contested。此外 known_issues_zh 為空，沒有說明爭議在哪裡，標籤與說明不一致。",
   "suggested_fix_zh": "改標 interpretive，並在 known_issues_zh 說明：此讀法在原文之外加入「不義」，朱熹以「亦通」接受它，但不作為正解。若堅持 contested，就要寫明爭議對象與依據。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "principle.support.status 已由 contested 改為 interpretive。但 interpretation_status 仍是 contested，known_issues_zh 沒有說明爭議的對象。材料裡朱熹只說「亦通」，沒有人反對這個讀法。alternatives 也把幾乎相同的 clm.an0206.b 列為替代讀法，標籤與說明仍不一致。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "principle.support.status 已由 contested 改為 interpretive，符合本庫在詮釋層的約定。interpretation_status 仍是 contested，但 alternatives 列出 a、b 兩個並存讀法。朱注正文的主讀（父母惟恐子有疾，人子體此而謹守其身）確實和舊說不同，所以保留 contested 是說得通的。known_issues_zh 現在已有三條，說明了「不義」是舊說補入、朱熹評為「亦通」等，但沒有明白寫出爭議落在哪裡（例如和朱熹主讀的差別）。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "interpretation_status / alternatives",
   "problem_type": "status_overclaim",
   "explanation_zh": "interpretation_status 標為 contested，alternatives 列出 clm.an0206.a 與 clm.an0206.b。但 known_issues_zh 第二條說 b（馬融注）與本 claim「幾乎相同」，所以 b 並不是競爭讀法，而是同一讀法的平行傳述。known_issues_zh 也沒有提到 a，也就是朱熹主說「守身不謹」。材料裡沒有任何人反對舊說，朱熹還稱其「亦通」。「contested」因此沒有說明依據，與 principle.support.status 的 interpretive 也不一致。",
   "suggested_fix_zh": "在 known_issues_zh 加一條，說明 contested 指的是朱熹主說（clm.an0206.a）與舊說並存，朱熹以舊說為次要的「亦通」。或把 interpretation_status 改為較貼近材料的值。同時說明 b 是平行傳述，不是對立讀法。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope（addressees_zh = null、note_zh「原文未說明」）",
   "problem_type": "status_underclaim",
   "explanation_zh": "原文第一句「孟武伯問孝」交代了提問者，集注說「武伯，懿子之子，名彘」，舊說更以「人子」為句子主詞。所以「原文未說明」與材料不符，undetermined 低估了材料能支持的內容。至少在注疏層，對象是「人子」，這一點是明確的。",
   "suggested_fix_zh": "addressees_zh 填「人子」（為人子女者），layer 標 tradition_commentary。note_zh 可補一句：原文情境是答孟武伯問孝，是否泛指所有人子是詮釋問題。conditions_zh 可維持 null。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "principle.statement_zh",
   "problem_type": "other",
   "explanation_zh": "statement 寫「不必擔心他陷於不義」，quote 是「不以其陷於不義為憂」。「不必」帶有「無須」的情態意味，原文只是「不把它當作憂慮」，意思有一點偏移。其餘部分與 quote 對應。這是小問題。",
   "suggested_fix_zh": "改為「不以他陷於不義為憂」或「不會為他陷於不義而擔心」，貼近原句。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "known_issues_zh 第一條",
   "problem_type": "unsupported_statement",
   "explanation_zh": "「詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注」這句話說明的是整理者的作業理由，提供的材料中沒有這方面的依據。把它寫在 known_issues_zh 裡，會讓讀者以為這是對材料的陳述。「朱熹只是記錄者」「評為亦通」則有集注原文為證。",
   "suggested_fix_zh": "把這句改為明確屬於整理者作業說明的措辭，例如「本庫依材料記錄的傳述來源標為 ic-zhuxi-jizhu」，或移到 curation_notes_zh。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "reading.label_zh",
   "problem_type": "other",
   "explanation_zh": "label_zh 標「讀法乙」，但本 claim 的其他欄位沒有說明「讀法甲」是什麼。從 alternatives 只能推測甲是 clm.an0206.a。讀者單看本 claim 無法理解這個編號。",
   "suggested_fix_zh": "在 known_issues_zh 或 label 簡短說明「讀法甲」指朱熹主說（守身不謹），或刪去甲乙編號。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "scope.support（note_zh 與 layer）／principle.statement_zh",
   "problem_type": "other",
   "explanation_zh": "principle.statement_zh 已經把主體寫成「子女」，依據是舊說的「人子能使父母……」。scope 卻說對象「原文未說明」，而且 layer 標 curator。同一筆主張裡，陳述有明確主體，範圍欄卻說未說明，前後不一致。note 也把這個層級的問題說成「原文」，這筆主張講的其實是注疏讀法。",
   "suggested_fix_zh": "把 addressees_zh 填成「人子（為人子女者）」，layer 改為 tradition_commentary，status 標 interpretive，並以 int.an0206.jiushuo 的「人子能使父母」為 evidence。另在 note_zh 註明經文本身是答孟武伯問。"
  }
 },
 {
  "item": "N7",
  "new_issue": {
   "element": "known_issues_zh[0]「本輪唯一可見的傳述出自集注」",
   "problem_type": "other",
   "explanation_zh": "第二條 known_issues 說這個讀法與馬融注幾乎相同，而馬融注本輪也看得到（int.an0206.marong，ic-hanwei-jijie）。第一條卻說「本輪唯一可見的傳述出自集注」。這句原意應該是「『舊說』這一條文字的唯一傳述出自集注」，但寫法容易讓讀者以為這個讀法本輪只有集注一個來源，和第二條互相拉扯。",
   "suggested_fix_zh": "改成「『舊說』這段文字本輪只見於朱熹集注的轉述；內容相近的馬融注另見 clm.an0206.b」。"
  }
 },
 {
  "item": "N8",
  "new_issue": {
   "element": "interpretation_status = contested／known_issues_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "interpretation_status 標 contested，但 known_issues_zh 沒有說明和哪個讀法競爭、差在哪裡。依照集注，朱熹的主讀是「父母惟恐其有疾病……人子體此……守其身者自不容於不謹」，重點在子女體察父母之心而謹守己身。舊說的重點則是子女使父母只剩疾病可憂。朱熹對舊說只評「亦通」，沒有反駁。沒有寫明差異的話，contested 的根據不清楚。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：朱熹集注的主讀（int.an0206.zhuxi.main）以「人子體父母憂疾之心而謹身」為孝，與舊說「使父母不憂其不義」並存；朱熹以舊說為「亦通」而非主說，所以列為 contested（並存讀法）。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.06/original
孟武伯問孝。子曰：「父母唯其疾之憂。」

### analects.02.06/translation
Chapter VI. Mang Wu asked what filial piety was. The Master said, "Parents are anxious lest their children should be sick."

### analects.02.06/commentary
武伯，懿子之子，名彘。言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣，豈不可以為孝乎？舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0206.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.06)
舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### int.an0206.marong  (interpreter: 馬融（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
言孝子不妄爲非唯疾病然後使父母憂

### int.an0206.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.06)
言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣
