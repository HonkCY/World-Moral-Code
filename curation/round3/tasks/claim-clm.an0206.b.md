# Round-3 fix task: clm.an0206.b

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0206.b",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "馬融：不妄為非，只以疾病使父母憂",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.marong"
  ],
  "community": "ic-hanwei-jijie",
  "label_zh": "馬融（經何晏《集解》）（讀法乙）"
 },
 "principle": {
  "statement_zh": "孝子不胡作非為；只有生病這件事才讓父母擔憂。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.marong",
     "quote": "言孝子不妄爲非唯疾病然後使父母憂"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "孟武伯（問者）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.06",
     "role": "original",
     "quote": "孟武伯問孝。"
    }
   ],
   "note_zh": "原文只記為對此問者的回答；是否另有適用範圍，原文未說。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.c"
 ],
 "known_issues_zh": [
  "引文依四庫本用字（爲），與通行字不同；逐字核對時不做異體字歸併。",
  "歸屬依據：四庫本《論語注疏》此注前有「注馬曰」標記（「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」），可在快照 ws-lunyu-zhushu-2 中查到。"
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
   "notes_zh": "候選 c3 把馬融與朱熹所記「舊說」合成一筆，但兩者屬於不同詮釋社群（漢魏古注／朱熹集注），因此拆成兩筆。第二輪（獨立複核後）修訂：適用範圍改為原文記載的問者。"
  }
 }
}
```

## Outstanding items (8)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-1",
  "first_round_finding": {
   "element": "scope",
   "problem_type": "status_underclaim",
   "explanation_zh": "scope 記為 undetermined，note 寫「原文未說明」。但這條主張依據的是馬融讀法，而馬融注文明說主語是「孝子」（「言孝子不妄爲非……」）。所以在 tradition_commentary 層，適用對象其實有文本依據，不是完全無從判定。「原文未說明」只對經文本身成立，套在以注疏為基礎的讀法上並不準確。",
   "suggested_fix_zh": "addressees_zh 填「孝子（為人子者）」，support 的 layer 改為 tradition_commentary、status 改為 explicit，evidence 引 int.an0206.marong 的「言孝子」。conditions_zh 可以維持 null，並註明經文本身沒有說明。"
  },
  "recheck": [
   {
    "status": "declined_justified",
    "comment_zh": "Opus 建議把 scope 改成「孝子」並放在 tradition_commentary 層。但「孝子」是馬融注中原則的主語，不是適用範圍或對象；經文明記的對話對象是孟武伯。曲目採 Sonnet 的做法改填問者，並保留「是否另有適用範圍，原文未說」，這個取捨有理，也避免把注疏的主語當成 scope 證據。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "「原文未說明」這種絕對說法已修正。但建議的核心沒有處理：本主張採馬融讀法，而馬融注明說主語是「孝子」（「言孝子不妄爲非」），所以詮釋層的適用對象有文本依據。修訂後的 scope 只記原文的問者孟武伯，沒有反映注文的「孝子」，也沒有說明為何不採。結果 scope 和 statement_zh（以孝子為一般主語）不一致，見新問題。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "claim_type",
   "problem_type": "classification",
   "explanation_zh": "馬融注是「言孝子……」的描述句，界定孝子是什麼樣子：不妄為非，所以讓父母擔憂的只有疾病。「不妄爲非」可以看成禁止，但主張的核心（只以疾病使父母憂）是對孝行的正面描述或判準，不是單純的行為禁令。歸為 action_prohibition 勉強可以接受，但會讓人誤以為重點只在禁止。",
   "suggested_fix_zh": "考慮改用描述孝的判準或德性特徵的類型（如果 schema 有 virtue/characterization 一類）。若維持 action_prohibition，可在 known_issues_zh 註明禁止的部分只有「不妄爲非」，後半句是結果描述。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "同 Sonnet n=3。claim_type 沒改，known_issues 也沒註明「禁止的部分只有『不妄爲非』，『唯疾病然後使父母憂』是結果描述」。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition。known_issues_zh 沒有註明只有「不妄爲非」是禁止，後半句「唯疾病然後使父母憂」是結果描述。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "claim_type (action_prohibition)",
   "problem_type": "classification",
   "explanation_zh": "馬融注的語氣是描述性的：「言孝子不妄爲非」「唯疾病然後使父母憂」，說的是孝子的狀態或表現，沒有「不可…」這類禁令。把它歸為 action_prohibition，是把描述式的孝行標準轉成禁令，屬於策展者的推論。這個分類站得住腳，但不是文本明示的。",
   "suggested_fix_zh": "可改用較中性的類型，例如德性或品格理想，或規範性標準。若保留 action_prohibition，應在 known_issues_zh 註明這是由描述句推出的規範性讀法。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition，known_issues_zh 沒有註明這是由描述句「言孝子不妄爲非，唯疾病然後使父母憂」推出的規範性讀法。建議允許的兩條路（換類型，或保留並在 known_issues 註明）都沒做，整理紀錄和一般政策也沒說明為何不採納。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claim_type 仍是 action_prohibition。known_issues_zh 也沒有註明這是從描述句「言孝子不妄爲非」推出的規範性讀法。整理紀錄和整體政策都沒有交代為何不改。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "principle.statement_zh (孝子不胡作非為)",
   "problem_type": "other",
   "explanation_zh": "「妄爲非」的「妄」是輕率、任意之意。「胡作非為」是強度較高的成語，帶有恣意作惡的貶義，語氣比引文重。這是細微的措辭問題，但原文沒有那麼強的語氣。",
   "suggested_fix_zh": "改成較貼近引文的說法，例如「孝子不妄為非（不輕率、任意地做不當之事）」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "statement_zh 仍寫「孝子不胡作非為」。「胡作非為」比引文「不妄爲非」（不輕率、任意地做不當之事）語氣重，帶恣意作惡的意味。修訂沒有調整，也沒有任何說明。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "statement_zh 仍寫「孝子不胡作非為」。這個問題很小：「妄」本來就有胡亂、任意的意思，「胡作非為」和「妄爲非」意思大致相當，只是現代成語的貶義稍重。可以接受，但沒有修改，也沒有說明。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "claim_type / principle.statement_zh",
   "problem_type": "classification",
   "explanation_zh": "claim_type 仍為 action_prohibition，但 principle 的後半句「只有生病這件事才讓父母擔憂」是結果描述，不是禁令；馬融注全句為描述語氣（「言孝子……」）。known_issues_zh 沒說明這是策展者由描述句推得的規範性讀法。statement_zh 用「胡作非為」，比引文「不妄爲非」強。兩者都是前一輪已提出、本輪未處理的問題，修訂過程中也沒有說明為何不採納。",
   "suggested_fix_zh": "statement_zh 改為「孝子不輕率妄為不當之事；只有生病才讓父母擔憂」之類貼近引文的說法。claim_type 保留的話，在 known_issues_zh 加一條：只有「不妄爲非」屬禁止，後半句是結果描述，整體禁令性質由策展者推得。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "known_issues_zh（歸屬依據）",
   "problem_type": "other",
   "explanation_zh": "新增的歸屬說明引了「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」，並稱可在 ws-lunyu-zhushu-2 查到。本次提供的 int.an0206.marong 只含「言孝子不妄爲非唯疾病然後使父母憂」，其中沒有「注馬曰」或前面的人名謚號注文，所以這句歸屬證據在提供材料中無法核對。這不是已確認的錯誤，只是複核者看不到。",
   "suggested_fix_zh": "可在 int.an0206.marong 的詮釋條目中附上含「馬曰」標記的完整摘錄和頁碼，讓歸屬能不靠 known_issues 的轉述就被核對。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.addressees_zh vs principle.statement_zh",
   "problem_type": "wrong_scope",
   "explanation_zh": "這次修訂把 addressees_zh 改成「孟武伯（問者）」，但本主張是馬融讀法，principle.statement_zh 寫的是一般性的「孝子不胡作非為」，馬融注也明說「言孝子……」，把這句話普遍化成對所有孝子的判準。scope 只寫原文的問者，和 principle 的主語不一致，容易讓人以為這條規範只對孟武伯而發。在詮釋層，注文的對象有明文：「孝子」。",
   "suggested_fix_zh": "保留原文層的問者紀錄，但在 note_zh 補一句：「依馬融注，此說推及一般孝子（『言孝子』）」。也可以另列一個 tradition_commentary 層的適用對象「孝子」，引 int.an0206.marong 的「言孝子」作證據，status 依約定標 interpretive。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "known_issues_zh / claim_type",
   "problem_type": "classification",
   "explanation_zh": "第一輪兩位複核者都指出 action_prohibition 是從描述句推出來的，這次修訂沒有任何回應，known_issues_zh 也沒有相應註記。statement_zh 的後半「只有生病這件事才讓父母擔憂」是對結果的描述，不是禁令，分類和陳述內容只有部分對應。",
   "suggested_fix_zh": "在 known_issues_zh 加註：馬融注是描述句，歸為 action_prohibition 是整理者的規範化讀法，禁止的部分只有「不妄爲非」。或者改用描述孝之判準的類型。"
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
