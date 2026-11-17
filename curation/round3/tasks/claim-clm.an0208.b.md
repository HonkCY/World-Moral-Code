# Round-3 fix task: clm.an0208.b

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0208.b",
 "segment_ids": [
  "analects.02.08"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：難在子女自己的和顏悅色",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0208.zhuxi.main"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹主解（色＝子女之色）"
 },
 "principle": {
  "statement_zh": "「色難」指事親時最難的是「色」；光是代勞、奉養還不足以為孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "commentary",
     "quote": "色難，謂事親之際，惟色為難也。"
    },
    {
     "interpretation_id": "int.an0208.zhuxi.main",
     "quote": "故事親之際，惟色為難耳，服勞奉養未足為孝也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "深愛者必有和氣，有和氣者必有愉色，有愉色者必有婉容——所以這裡的「色」是子女自己的臉色，出自深愛。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容"
     }
    ]
   },
   "kind": "appeal_to_human_nature"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "為人子者；程子認為子夏或許欠缺溫潤之色，所以孔子這樣回答",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.08",
     "role": "commentary",
     "quote": "子夏能直義而或少溫潤之色"
    },
    {
     "interpretation_id": "int.an0205-08.chengzi",
     "quote": "各因其材之高下，與其所失而告之，故不同也。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0208.a",
  "clm.an0208.c"
 ],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.08",
   "candidate_ids": [
    "c2"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c2。第二輪（獨立複核後）修訂：原則只寫朱熹的斷語，「深愛→和氣→愉色→婉容」移到理由並補引文；刪去「自然流露」；程子說補上「或」字的保留語氣。"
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
   "element": "scope.addressees_zh / conditions_zh",
   "problem_type": "wrong_scope",
   "explanation_zh": "程子的重點是因材施教：同樣問孝，孔子依各人的缺失給出不同回答（2.05–2.08）。這等於把「色難」限定為針對子夏個人缺點的指點，不一定是對所有人的通則。記錄一方面寫對象是泛稱的「為人子者」，一方面又提程子的個別針對說，兩者有張力；conditions_zh 卻是 null，沒有反映這個限定。",
   "suggested_fix_zh": "在 conditions_zh 或 known_issues_zh 註明：依程子，此答是針對子夏「或少溫潤之色」的個別提點，能不能推廣到所有為人子者，屬於詮釋上的延伸。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 仍是 null，known_issues_zh 仍是空的。addressees 一邊寫「為人子者」，一邊寫程子針對子夏的說法，兩者的張力沒有說明（因材施教的個別針對，能否推廣為通則）。curator 沒有表示拒絕，也沒有給理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 仍是 null，known_issues_zh 也是空的。addressees 把泛稱的「為人子者」和程子的因材施教（只針對子夏）並列，兩者之間的張力沒有說明，也沒有註明推廣到所有為人子者是一種詮釋延伸。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹在同一段注中明說「舊說，承順父母之色為難，亦通」，也就是說他本人承認另一種讀法（色＝父母之色）同樣成立。本記錄是朱熹主解，但 known_issues_zh 是空的，沒有提到朱熹自己對另一讀法的認可，容易讓讀者誤以為朱熹排斥舊說。",
   "suggested_fix_zh": "在 known_issues_zh 加註：朱熹本人以「亦通」接受舊說（承順父母之色為難），並指向對應的另一筆主張（例如 clm.an0208.a）。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet 第 1 點相同。known_issues_zh 沒有「亦通」的說明，也沒有引用 int.an0208.jiushuo。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "和 sonnet n=1 相同：known_issues_zh 仍是空的，沒有記下朱熹以「亦通」接受舊說（承順父母之色為難），也沒有指向對應的另一筆主張。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-1",
  "first_round_finding": {
   "element": "known_issues_zh / 未收錄的另一讀法",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹注文在主解之後明寫「舊說，承順父母之色為難，亦通」，即色＝父母之色的另一讀法，而且朱熹自己承認它說得通。本主張把整體標為 contested，卻讓 known_issues_zh 留空，也沒有說明爭議的內容。讀者看不出為什麼是 contested，也看不出朱熹本人並未排斥另一讀法。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：朱熹自注「舊說，承順父母之色為難，亦通」，並與對應的舊說主張交叉引用。principle 或 reading 的說明也要標明這是朱熹主解，不是唯一讀法。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍是空陣列。朱注「舊說，承順父母之色為難，亦通」和 int.an0208.jiushuo 都沒被引用，讀者看不出朱熹本人承認另一讀法。alternatives 有交叉引用 a、c，標籤也寫「朱熹主解」，但只能算部分緩解，沒有說明爭議內容。curator 的修訂說明沒有處理這條，也沒有說明拒絕理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "修訂版 known_issues_zh 仍然是空的，全篇沒有提到朱熹自注「舊說，承順父母之色為難，亦通」，也就是朱熹本人承認另一讀法說得通。alternatives 列了 clm.an0208.a/c，label 也寫「朱熹主解」，但讀者仍看不出爭議在哪，也看不出朱熹沒有排斥舊說。整理者的說明沒有回應這一點。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "justifications[0]（kind 與 status）",
   "problem_type": "classification",
   "explanation_zh": "justification 的引文確實出自朱注，原文準確。但 kind 標為 appeal_to_human_nature，而文本談的是孝子內在的深愛如何決定外在容色，屬於內在情感到外在表現的推論，沒有訴諸一般人性。status 標為 interpretive 也偏弱：朱熹明寫了這串必然關係，應是 explicit，只是屬於 commentary 層。",
   "suggested_fix_zh": "把 kind 改成較貼切的類別（例如內在德性決定外在表現），或在 note 說明是 curator 的歸類。status 改為 explicit，layer 維持 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "status 部分屬於公開的約定（interpretive，declined_justified）。kind 仍是 appeal_to_human_nature，沒有改動，也沒有註明這是 curator 的歸類。這一類別仍說得通，因為朱注把「凡深愛者必有和氣」當作一般心理規律。不過 curator 沒有為 kind 說明理由，所以這條不算已處理。嚴重度低。"
   },
   {
    "status": "declined_justified",
    "comment_zh": "status 維持 interpretive，符合「explicit 只用於原文層」的通則。kind 仍是 appeal_to_human_nature，整理者沒有說明理由。不過朱注「孝子之有深愛者，必有和氣……必有婉容」是一條關於孝子情感必然外顯的普遍心理規律，歸為訴諸人性勉強說得過去，所以不算嚴重的錯誤歸類。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-6",
  "first_round_finding": {
   "element": "scope.addressees_zh / scope evidence",
   "problem_type": "wrong_scope",
   "explanation_zh": "addressees 寫「為人子者；程子認為這是針對子夏『少溫潤之色』而說」。後半句有朱注中程子的原話為據（子夏能直義而或少溫潤之色），但 scope 的引文只引了「各因其材之高下，與其所失而告之，故不同也」，其中沒有子夏，也沒有「少溫潤之色」。引文與陳述不吻合。另外，這是程子的觀點，不是朱熹主解，卻放進標為「朱熹主解」的 claim 裡，沒有說明歸屬。「為人子者」在這幾份文本中沒有直接說明，是 curator 補上的。",
   "suggested_fix_zh": "把引文改成包含「子夏能直義而或少溫潤之色」的完整句。addressees 明確標示這是程子的說法，由朱熹收入《集注》，並把「為人子者」標為 curator 推斷，或改成「子夏（依程子）」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "scope 證據已補上「子夏能直義而或少溫潤之色」，addressees 也明寫「程子認為……」，歸屬清楚。「為人子者」仍是 curator 補上的泛稱，沒有標為推斷，在 tradition_commentary 層下與文本沒有直接對應。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "scope 的證據已補上「子夏能直義而或少溫潤之色」，addressees 也明寫這是程子的看法，引文和陳述已經對得上。但「為人子者」仍然沒有文本依據，也沒有標成整理者的推斷，卻和程子的話並列在 tradition_commentary 層。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "justifications[0].statement_zh（「所以這裡的『色』是子女自己的臉色」）與 title_zh、reading.label_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "justification 的唯一引文只到「必有婉容」這串條件句。朱注沒有任何一句明說「色＝子女自己的臉色」，這個指涉是 curator 從「孝子有深愛者必有和氣……愉色」，再對照舊說（父母之色）推出來的。陳述用「所以」包裝成朱熹的推論，卻放在 tradition_commentary 層，而 principle 為了貼近原文又刻意不提色的所指，結果這個讀法的核心主張只剩在 title 和 label 中出現。",
   "suggested_fix_zh": "把「所以這裡的色是子女自己的臉色」改為「朱注以孝子之和氣、愉色、婉容論色，可見其以色為子女自己的容色」，並標明是 curator 對朱注的歸納。或在 principle 中補一句「朱熹以子女的愉色婉容為色」並附上上述引文。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.addressees_zh（「為人子者」）",
   "problem_type": "invented_content",
   "explanation_zh": "「為人子者」是 curator 補的泛稱，所引的朱注和程子文字中沒有這個對象。scope 整體標為 tradition_commentary／interpretive，會讓讀者以為這個範圍也是注家的說法。程子只說這是針對子夏「或少溫潤之色」而告，朱熹也沒有明說「色難」適用於所有為人子者。",
   "suggested_fix_zh": "在 addressees_zh 或 curation 註記中註明「為人子者」是 curator 的概括，把程子的個別針對說與朱熹的一般斷語分開寫，並在 conditions_zh 或 known_issues_zh 說明是否能由子夏推廣到一般。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "兩輪都有複核者指出，朱注「舊說，承順父母之色為難，亦通」未被記錄。該條在此 claim 中仍然完全看不到，int.an0208.jiushuo 也沒有被引用，而 interpretation_status 卻是 contested。讀者只能從 alternatives 的 ID 去猜爭議是什麼，也看不出朱熹本人沒有排斥舊說。",
   "suggested_fix_zh": "在 known_issues_zh 加一條：朱熹在主解後自注「舊說，承順父母之色為難，亦通」，承認色＝父母之色的讀法也說得通；對應的另一讀法見 clm.an0208.a。並引用 int.an0208.jiushuo。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "justifications[0].statement_zh（「所以這裡的『色』是子女自己的臉色」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "朱注在「必有婉容」之後接的是「故事親之際，惟色為難耳」。這個「故」推出的是「惟色為難」：色必須出自深愛，無法勉強，所以難。朱注並沒有用這條鏈去論證「色是誰的色」。修訂版把結論改成「所以這裡的『色』是子女自己的臉色」，把整理者對指涉對象的推斷寫成朱熹推論的結論，放在 tradition_commentary 層。這樣一來，這條理由也不再支撐 principle（為何惟色為難），而變成在處理讀法上的分歧。「色＝子女之色」可以從「孝子……必有愉色」合理推出，但這是隱含的意思，不是朱熹的推論目標。",
   "suggested_fix_zh": "把 statement_zh 改成貼近朱注的推論方向，例如：「孝子有深愛必有和氣、愉色、婉容，色出自內在深愛而無法勉強，所以事親惟色為難」。「此色指子女之色」另外寫成整理者的說明（例如放在 reading.label 或 curation_notes），或標為 curator／model_inference 層。"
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
