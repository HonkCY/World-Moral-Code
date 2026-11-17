# Round-3 fix task: clm.an0208.c

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0208.c",
 "segment_ids": [
  "analects.02.08"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "舊說：難在承順父母的臉色",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0208.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說（色＝父母之色）"
 },
 "principle": {
  "statement_zh": "「色難」指承順父母的臉色是難事。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0208.jiushuo",
     "quote": "舊說，承順父母之色為難，亦通。"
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
  "clm.an0208.a",
  "clm.an0208.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹記錄的未具名前人讀法，朱熹以自己的讀法為主、評舊說「亦通」；詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.08",
   "candidate_ids": [
    "c3"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c3。兩種讀法裡的「色」指不同的人，規範類型也隨之不同（態度 vs 行為）。第二輪（獨立複核後）修訂：刪去「察覺」與「（心意）」兩處引申。"
  }
 }
}
```

## Outstanding items (9)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "principle.statement_zh / reading",
   "problem_type": "other",
   "explanation_zh": "朱注先把「色難」解為孝子自己的臉色（「孝子之有深愛者，必有和氣……必有愉色」），這才是他採用的主解；舊說只排在後面，評為「亦通」，是可以接受的備選。陳述只寫「朱熹記此說並評『亦通』」，沒交代朱熹以另一解為主，讀者可能誤以為朱熹認可這個讀法，甚至以它為主。",
   "suggested_fix_zh": "在陳述或 known_issues_zh 註明：朱熹主解以「色」為孝子（事親者）之色，舊說只是他並列的次要讀法，評為「亦通」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 已說明朱熹以自己的讀法為主、舊說「亦通」，核心誤導風險已消除。但沒有點出朱熹主解的具體內容，也就是「色」指孝子（事親者）自己的和氣愉色。集注原文「孝子之有深愛者，必有和氣……必有愉色」可以支持這句。目前只靠 alternatives 欄位間接指向，讀者要去看另兩條主張才知道。"
   },
   {
    "status": "fixed",
    "comment_zh": "known_issues_zh 已寫明朱熹以自己的讀法為主、舊說只是「亦通」，已處理「誤以為朱熹以此為主」的風險。但沒有點明朱熹主解的「色」是孝子（事親者）自己的臉色。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 標 undetermined，附註「原文未說明」。但這筆主張依據的舊說引文明講「承順父母之色」，對象是事奉父母的子女，這一點在 tradition_commentary 層有文本根據，不算完全未定。另外，原文是孔子回答子夏問孝；程子也說孔子「各因其材之高下……而告之」，這些都是和適用範圍有關的線索，卻沒有記錄。",
   "suggested_fix_zh": "addressees_zh 填「事奉父母的子女」，layer 標 tradition_commentary，以舊說引文為證據。在 note_zh 或 known_issues_zh 註明：原文是針對子夏的回答；程子認為這個回答因材而發，未必是普遍規範。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined，note 仍寫「原文未說明」。修訂沒有處理，也沒有說明不採納的理由。這項 finding 有一半站得住腳：原文開頭就是「子夏問孝」，說「原文未說明」不準確；程子「各因其材之高下……而告之」也是和適用範圍相關的線索，但沒有記錄。另一半較弱：只靠「承順父母之色」就把 addressees 填成「事奉父母的子女」，依據偏薄。至少 note 應改成「回答對象為子夏，程子謂因材而發」。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope 仍是 undetermined，note 仍是「原文未說明」，整理者也沒有說明為何不採納。這則 note 不精確：原文明說是「子夏問孝」，舊說引文「承順父母之色」也已點出對象是事親的子女。程子「各因其材之高下……而告之」這條適用範圍的線索，同樣沒有記錄。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "known_issues_zh 是空的。但提供的注疏中，程子說「子夏能直義而或少溫潤之色」，把「色」理解為子夏自己（行孝者）的臉色，支持朱熹主解，和舊說「色＝父母之色」正好衝突。既然本筆標為 contested，卻沒記錄這個對立讀法，也沒交代程子的旁證。",
   "suggested_fix_zh": "在 known_issues_zh 加註：朱熹主解和程子的說法都以「色」為行孝者自己的臉色，與舊說對立；舊說出處未具名。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 現在交代「舊說」是未具名前人的讀法，朱熹以自己的讀法為主，這部分補上了。但完全沒提程子「子夏能直義而或少溫潤之色」，而這句把「色」理解為行孝者子夏自己的臉色，正好與舊說對立，並旁證朱熹主解。既然標為 contested，這個對立的文本依據仍欠記錄。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 不再是空的，也交代了朱熹以己說為主。但沒有記錄朱熹主解（「孝子之有深愛者……必有愉色」）和程子「子夏……或少溫潤之色」都把「色」讀成行孝者自己的臉色，與舊說直接對立，也沒提到程子這條旁證。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "principle.support.status / interpretation_status",
   "problem_type": "status_overclaim",
   "explanation_zh": "「contested」表示有人實際反對或爭論這個讀法。提供的文本裡，朱熹只說「亦通」，是把它當成可接受的另一說。文中沒有任何人駁斥舊說。這裡只有兩種讀法並存（朱熹自己的「子女須有和氣愉色」與舊說「父母之色」），且朱熹明確把舊說放在次位。標成 contested 稍強，更像 interpretive。",
   "suggested_fix_zh": "把 status 改為 interpretive，並在 note 裡寫明「朱熹以子女和色為主說，舊說為被認可的備選（亦通）」。如果要保留 contested，就要有爭議的文本依據，並把「多讀法並存」和「有人反對」分開寫。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "principle.support.status 是 interpretive，這部分沒問題。known_issues_zh 現在寫明朱熹以自己的讀法為主、評舊說「亦通」，已把「多讀法並存」和「有人反對」分開。但頂層 interpretation_status 仍是 contested，沒有說明依據。文本中只有朱熹自己的主說（和程子旁證）與舊說並存，沒有人駁斥舊說。若 contested 在 schema 中表示「存在多種競爭讀法」，這樣標還說得通，但應在 known_issues 或 notes 中說明這個定義。"
   },
   {
    "status": "finding_was_wrong",
    "comment_zh": "principle.support.status 本來就是 interpretive，不是 contested。interpretation_status 標 contested，在本庫中表示同一經文有互斥的讀法並存（alternatives 列了 a、b）。集注中，朱熹主說把「色」讀成孝子自己的愉色，舊說讀成父母之色，兩者對「色」屬於誰的理解互斥，所以標 contested 有文本根據，不需要有人明文駁斥。修訂版 known_issues 也已寫明朱熹以己說為主、評舊說「亦通」。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "claim_type",
   "problem_type": "classification",
   "explanation_zh": "claim_type 標為 action_obligation，但這條主張是在解釋「色難」二字的意思，也就是「難點在哪裡」。它沒有明確說誰該做什麼。「承順父母之色」只是對「難」的內容的描述，不是規範性命令。這個分類不夠穩，可能被讀成一條行為義務。",
   "suggested_fix_zh": "改用較貼近詮釋性的類型（例如 interpretive_gloss、virtue_description），或在 known_issues_zh 註明這個分類是勉強的。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_obligation。陳述「承順父母的臉色是難事」是在解釋「難」的內容，沒有明確的義務命令。curation_notes 提到「規範類型（態度 vs 行為）」，但沒有說明為何這條要歸為 action_obligation，known_issues_zh 也沒有註明分類勉強。修訂沒有處理這項，也沒有說明不採納的理由。"
   },
   {
    "status": "declined_justified",
    "comment_zh": "claim_type 沒改。curation_notes 有說明理由：兩讀法的「色」指不同的人，規範類型也不同（態度 vs 行為）。孔子以「色難」回答「問孝」，依舊說可推出「事親者應承順父母之色」這項行為要求，所以 action_obligation 說得過去。不過陳述只寫「是難事」，沒有點出義務的一面，分類和陳述之間仍有些落差。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "known_issues_zh（「本輪唯一可見的傳述出自集注」）",
   "problem_type": "other",
   "explanation_zh": "這句解釋 community 標記的理由時，用的是「本輪」這個過程性說法，指向的是整理流程，不是文本事實。讀者沒有辦法從資料本身核對「唯一可見」。集注原文確實只在朱熹注中記有「舊說」，所以內容不算錯，只是表述把流程限制寫進了主張的正式欄位。",
   "suggested_fix_zh": "改成可直接在文本核對的表述，例如「『舊說』僅見於朱熹集注的轉述，原出處未具名」，不要用「本輪」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "claim_type / curation_notes_zh（「規範類型也隨之不同（態度 vs 行為）」）",
   "problem_type": "classification",
   "explanation_zh": "notes 說兩種讀法的規範類型不同，這條屬於「行為」。但這是整理者自己的判斷，不在朱熹注、舊說引文或程子任何一句裡。而 principle 本身只說「承順父母的臉色是難事」，沒有任何要求或禁令，把它歸為 action_obligation 就是把整理者的規範化推論放進了分類，卻沒有標明是推論。",
   "suggested_fix_zh": "在 known_issues_zh 或 notes 中標明「action_obligation 是整理者對舊說隱含規範的歸類」，或改用解釋性質的 claim_type。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.support.note_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "note 寫「原文未說明」，layer 是 curator。但原文明寫「子夏問孝」，又以「弟子／先生」（集注：先生，父兄也）為例，所以這段話針對子女事奉父兄、回答特定提問者，是有文本可據的。說「原文未說明」與文本不符。",
   "suggested_fix_zh": "改寫 note，例如：「原文為孔子答子夏問孝；舊說『承順父母之色』指事親的子女；程子認為此答因子夏之材而發，未必是普遍規範。」也可以據此填 addressees_zh。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.statement_zh / claim_type",
   "problem_type": "other",
   "explanation_zh": "claim_type 是 action_obligation，但陳述只說承順父母臉色「是難事」，只描述難點，沒有寫出規範性的要求。陳述和分類對不太上，讀者看不出義務在哪裡。",
   "suggested_fix_zh": "保留 action_obligation 的話，可在陳述或 known_issues 補一句：孔子以此答「問孝」，依舊說，孝的難處在於承順父母之色（隱含事親者應承順父母臉色）。這句推論標為 model_inference 或 curator，不要放進注疏層。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.08/original
子夏問孝。子曰：「色難。有事弟子服其勞，有酒食先生饌，曾是以為孝乎？」

### analects.02.08/translation
Chapter VIII. Tsze-hsia asked what filial piety was. The Master said, "The difficulty is with the countenance. If, when their elders have any troublesome affairs, the young take the toil of them, and if, when the young have wine and food, they set them before their elders, is this to be considered filial piety?"

### analects.02.08/commentary
食，音嗣。◯ 色難，謂事親之際，惟色為難也。食，飯也。先生，父兄也。饌，飲食之也。曾，猶嘗也。蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容；故事親之際，惟色為難耳，服勞奉養未足為孝也。舊說，承順父母之色為難，亦通。◯ 程子曰：「告懿子，告眾人者也。告武伯者，以其人多可憂之事。子游能養而或失於敬，子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之，故不同也。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0208.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.08)
舊說，承順父母之色為難，亦通。

### int.an0208.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.08)
故事親之際，惟色為難耳，服勞奉養未足為孝也。
