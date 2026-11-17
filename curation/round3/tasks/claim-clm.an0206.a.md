# Round-3 fix task: clm.an0206.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0206.a",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹主解：體會父母憂子之疾而謹慎守身",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.zhuxi.main"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹主解（讀法甲）"
 },
 "principle": {
  "statement_zh": "「其」指子女：父母愛子無所不至，常擔心子女生病；子女體會這份心、以父母之心為心，就會謹慎保全自身。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.zhuxi.main",
     "quote": "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "父母愛子之心無所不至，常擔心子女生病。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0206.zhuxi.main",
      "quote": "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。"
     }
    ]
   },
   "kind": "appeal_to_human_nature"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "為人子者（朱熹語「人子」）；原文是對孟武伯之問的回答",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.zhuxi.main",
     "quote": "人子體此"
    },
    {
     "segment_id": "analects.02.06",
     "role": "original",
     "quote": "孟武伯問孝。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.b",
  "clm.an0206.c"
 ],
 "known_issues_zh": [
  "朱熹在同段並列「舊說」並評為「亦通」，所以整筆的詮釋狀態標為存在爭議；元素層的「需詮釋」只表示這是朱熹對經文的讀法。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.06",
   "candidate_ids": [
    "c2"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c2 基本照收。第二輪（獨立複核後）修訂：「最擔心」改為「常擔心」（排序意味屬舊說）；適用範圍改引朱注「人子」與原文問者。"
  }
 }
}
```

## Outstanding items (14)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-1",
  "first_round_finding": {
   "element": "principle.statement_zh（「其」指子女）",
   "problem_type": "other",
   "explanation_zh": "主張把「「其」指子女」放在開頭，看起來像是朱熹讀法和其他讀法的分界。但在提供的材料裡，朱熹所引的舊說（「獨以其疾為憂」）和馬融（「唯疾病然後使父母憂」）也都把「其疾」理解成子女的疾病。各讀法真正的分歧在於「孝」落在哪裡：朱熹認為子女體會父母的憂心而謹慎守身；舊說和馬融認為子女不做壞事，讓父母只剩疾病可擔心。所以「其指子女」不是這個讀法特有、也不是有爭議的地方，把它當成讀法的核心標記會誤導讀者，以為爭議出在代詞指誰。",
   "suggested_fix_zh": "把讀法特徵改成「孝在於子女以父母之心為心、謹慎守身」。「其指子女」可以刪掉，或註明這是各家共同的理解，不是朱熹獨有的判斷。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "principle.statement_zh 仍以「「其」指子女：」開頭，看起來像是讀法甲的區別標記。但依所附材料，舊說（「獨以其疾為憂」）和馬融（「唯疾病然後使父母憂」）也都把疾病理解為子女的疾病。known_issues_zh 沒有註明這是各家共同的理解，整理紀錄也沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "statement 開頭仍是「「其」指子女」，沒有刪除，也沒有註明這是各家共同的理解。來源中舊說（「獨以其疾為憂」）與馬融（「唯疾病然後使父母憂」）同樣把疾病歸於子女，所以這確實不是朱熹獨有的判斷。留在開頭會讓人以為它是讀法的分界。resolution、notes 與 policy 都沒有回應這一條。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "principle.support.evidence",
   "problem_type": "other",
   "explanation_zh": "主張的結論「這可以算是孝」，對應的是朱熹的「豈不可以為孝乎」。但引用的 int.an0206.zhuxi.main 摘錄到「自不容於不謹矣」就結束了，沒有包含這一句。這句只出現在 analects.02.06/zhuxi-commentary。所以主張中「算是孝」這一部分，所列的證據並沒有涵蓋。",
   "suggested_fix_zh": "在證據中加上 analects.02.06/zhuxi-commentary 的「豈不可以為孝乎」，或把 int 摘錄延長到這一句。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "做法是刪掉「算是孝」，而不是補上「豈不可以為孝乎」的證據。這樣不再有超出證據的說法，但朱熹這段注的結論，也就是這種守身之道可以算是孝，從主張中消失了。孟武伯問的正是孝，現在的 principle 沒有回答「孝是什麼」。"
   },
   {
    "status": "fixed",
    "comment_zh": "採取刪去「算是孝」的方式，statement 與證據現在一致，目的與審查建議相同。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "scope.support.evidence（程子語）",
   "problem_type": "wrong_scope",
   "explanation_zh": "scope 的主體是「為人子者」，但唯一的證據是程子對 2.5–2.8 的總評「各因其材之高下，與其所失而告之」。這句話只能支持「原文是針對孟武伯個人的回答」，不能支持把對象推廣到一般「人子」。它甚至是反方向的：程子表示孔子是依問者個人的缺失來回答，代表答案可能只適用於孟武伯。「人子」這個範圍的依據其實是朱熹的「人子體此」，卻沒有列出來。另外，「原文只是對孟武伯的回答」可以直接從原文「孟武伯問孝」看出，層級應該是 primary_text，現在一律標成 tradition_commentary。",
   "suggested_fix_zh": "為「為人子者」補上朱熹「人子體此」作為證據（tradition_commentary）。「對孟武伯的回答」改用原文作證據（primary_text）。程子語另外記成一個限定條件：孔子依問者個人情況作答，原文能不能推廣到所有人子並不確定。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "「為人子者」已補上朱注「人子體此」作證據，程子語也已移除。但仍有兩點未處理。一是原文證據「孟武伯問孝。」被放在 layer=tradition_commentary 的 support 底下，沒有分出 primary_text 層。二是程子「因材告之」所帶出的限定（答案可能只針對孟武伯個人）沒有記成 conditions 或 known_issues，conditions_zh 仍然是 null。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "已補上朱注「人子體此」作為「為人子者」的證據，也加了原文「孟武伯問孝。」，程子那條已移除。但整個 scope.support 仍是單一的 layer: tradition_commentary，原文引文（role: original）沒有拆成 primary_text 層。程子「因材告之」造成的限定（答案可能只適用於問者）也沒有記成限制條件，resolution 與 policy 都沒說為什麼不採。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹本人在注中列出舊說（「人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝」），還判定「亦通」，馬融也持類似讀法。程子更指出孔子依問者的缺失作答，這和朱熹把答案普遍化成「人子」守身之道之間有張力。這些都直接出現在提供的材料裡，known_issues_zh 卻是空的。只有 status 標 contested，看不出爭議的內容，也看不出朱熹自己承認另一種讀法也講得通。",
   "suggested_fix_zh": "在 known_issues_zh 註明：一、朱熹自己承認舊說「亦通」，另一種讀法應該另立主張（例如 clm.an0206.b）；二、程子「因材告之」的說法，讓這段話能不能推廣到所有人仍有疑問。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "第一點（朱熹承認舊說「亦通」，另立 alternatives）已處理。第二點（程子「各因其材之高下，與其所失而告之」和朱熹把答案普遍化為人子守身之道之間的張力）沒有寫進 known_issues_zh，也沒有說明不採納的理由。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "朱熹自承舊說「亦通」已寫進 known_issues_zh。但程子「因材告之」與朱熹把答案普遍化為「人子」之間的張力沒有記下，也沒說明不採納的理由。另外，這一條所引的程子語出自 2.5–2.8 的總評（位置為 analects.02.08），把它當成對 2.6 的限制有些推論，所以這一半的缺漏嚴重度不高。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "known_issues_zh / interpretation_status",
   "problem_type": "missing_reading",
   "explanation_zh": "主張標為 contested，但 known_issues_zh 是空的，沒有說明爭議在哪裡。提供的材料裡至少有兩個對立讀法。一是朱熹自己列出的「舊說」：子女能讓父母不為自己陷於不義而憂，只為疾病而憂，才算孝，朱熹說「亦通」。二是馬融：「言孝子不妄為非，唯疾病然後使父母憂」。這兩說都把「其」讀成子女，並把「憂」解成子女不作惡，與朱熹主解「體父母憂疾之心而謹身」並不相同。主張沒有記下這些，也沒有記下朱熹本人認為舊說可通。",
   "suggested_fix_zh": "在 known_issues_zh 補上：朱熹自己也列出舊說並說「亦通」；馬融讀法（int.an0206.marong）與主解的差別；並指出是否另有獨立的 claim 承載這些讀法。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 已補上朱熹並列舊說、評為「亦通」，alternatives 也列了 clm.an0206.b、c。但沒有提到馬融（int.an0206.marong）的讀法，也沒有說明舊說、馬融和主解的實質差異（不妄為非 vs. 體父母之心而謹身）。沒有明說哪一筆 alternative 承載哪一說。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 已寫明朱熹並列「舊說」並評「亦通」，這點與來源一致，也說明了 contested 的由來。但沒有提馬融讀法（int.an0206.marong）與主解的差別，也沒有明講 alternatives 的 b、c 各承載哪個讀法。alternatives 欄位有列出 b、c，所以只算部分補上。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "principle.support.evidence",
   "problem_type": "other",
   "explanation_zh": "principle 的 statement 有三個部分：「其」指子女、子女體會後謹慎守身、「這可以算是孝」。引用的 int.an0206.zhuxi.main 只涵蓋前兩個部分的後半。它在「自不容於不謹矣」處截斷，沒有包含朱熹原注的「豈不可以為孝乎」，所以「算是孝」這一點在所引片段裡沒有證據。「其」指子女也只是從上下文推出，朱熹沒有明說。",
   "suggested_fix_zh": "在 evidence 補上 analects.02.06/zhuxi-commentary 的「豈不可以為孝乎」。對「其＝子女」另加一則標為 model_inference 或 curator 的說明，或註明這是由注文推得。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "principle 已刪掉「這可以算是孝」，所以這部分不再缺證據。不過這是靠刪除內容解決的，結果反而和朱注「豈不可以為孝乎」脫鉤（見新問題）。「其」指子女仍然放在 statement 開頭，principle 的 evidence 也沒有收進「惟恐其有疾病」，所以「其＝子女」在 principle 自身的證據裡仍然沒有直接支撐，只能從 justification 的引文推得。"
   },
   {
    "status": "fixed",
    "comment_zh": "statement 已刪去「這可以算是孝」，剩下的內容（其＝子女、體會父母之心、謹慎守身）可由 int.an0206.zhuxi.main 與 justification 的引文涵蓋。「其＝子女」雖然朱熹沒有逐字注解，但「惟恐其有疾病」的上下文明顯指子，推論站得住。不過 curation_notes 沒有記錄這次刪除。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "assumptions / claimed_consequences",
   "problem_type": "missing_reading",
   "explanation_zh": "朱熹的推論有一個前提：子女必須「以父母之心為心」，也就是能設身處地，才會謹慎守身。這個前提在 assumptions 裡是空的。claimed_consequences 也是空的，但「自不容於不謹矣」其實是一個推出的結果，只塞在 principle 裡。這只是結構上的遺漏，不算曲解。",
   "suggested_fix_zh": "可以把「子女能以父母之心為心」記為朱熹注內含的前提（tradition_commentary，interpretive）。「守身謹慎」則可列為 claimed_consequence，或在 principle 裡說明它已涵蓋。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 和 claimed_consequences 仍然是空的，整理紀錄沒有說明不採納的理由。不過「以父母之心為心」和「謹慎守身」都已寫在 principle 裡，原意見本身也承認這只是結構問題，所以影響很小。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 與 claimed_consequences 仍是空的，resolution、notes 與 general policy 都沒說明為什麼不採納。不過「以父母之心為心」與「謹慎守身」已寫在 principle statement 裡，原審查者自己也說這只是結構遺漏、不算曲解，嚴重度低。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "principle.statement_zh / title_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "修訂版為了避開「算是孝」缺證據，直接把孝的結論刪掉。現在 principle 和 title 都只說「謹慎守身」，沒有說這就是對「問孝」的回答。朱注原文的結論是「豈不可以為孝乎」（analects.02.06/commentary），讀法甲的核心正是「孝在於體父母之心而守身」。刪掉以後，這筆主張和經文問題（孟武伯問孝）的關係就不見了。",
   "suggested_fix_zh": "在 principle.statement_zh 補回「朱熹認為這樣就可以算是孝」，evidence 加上 analects.02.06/commentary 的「豈不可以為孝乎」（tradition_commentary，interpretive）。或者把 int.an0206.zhuxi.main 的摘錄延長到這一句。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.support（layer 與 evidence）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "這次修訂在 scope.support 加入原文證據（segment analects.02.06，role=original，「孟武伯問孝。」），但整個 support 仍然只標 layer=tradition_commentary、status=interpretive。「原文是對孟武伯之問的回答」直接出自經文，屬於 primary_text 層；「為人子者」則來自朱注。現在兩種層級的證據放在同一個 tradition_commentary support 底下，層級標示不正確。",
   "suggested_fix_zh": "把 scope 的兩個部分分開標示：「原文是對孟武伯之問的回答」用 primary_text 層（可標 explicit），「為人子者」用 tradition_commentary 層（interpretive）。如果資料模型只容許一個 support，就在 known_issues_zh 或整理紀錄裡說明混用的情況。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "principle.support.evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "principle 有三個部分：「其」指子女、父母愛子無所不至而常擔心子女生病、子女以父母之心為心而謹慎守身。但 principle 本身的 evidence 只引了「人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣」，前兩個部分（包括「惟恐其有疾病」中的「其」）要靠 justification 的引文才有支撐。",
   "suggested_fix_zh": "在 principle 的 evidence 加上「言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也」。或者把 principle 收斂成只寫推論部分，前提交給 justification 承載。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.support.evidence",
   "problem_type": "other",
   "explanation_zh": "principle 的 statement 含有三塊內容：「其＝子女」、父母常擔心子女生病、子女體會後謹慎守身。但 principle 底下唯一的引文「人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣」只涵蓋最後兩小段。「父母愛子無所不至、常擔心子女生病」要到 justifications[0] 才有引文。刪去「算是孝」之後，principle 的證據與 statement 仍不完全對齊。",
   "suggested_fix_zh": "在 principle 的 evidence 補上「言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也」，或把 statement 縮到只剩引文所涵蓋的部分，其餘交給 justification。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "principle.statement_zh（「保全自身」）與 title_zh（「謹慎守身」）",
   "problem_type": "other",
   "explanation_zh": "朱注原文是「凡所以守其身者，自不容於不謹」，只說「守其身」，沒有指明是保養身體還是守住操行。statement 寫成「謹慎保全自身」，偏向人身安全，這是整理者加的解讀。title 用的是「謹慎守身」，兩處用詞不一致，來源裡也沒有證據限定到保身體。",
   "suggested_fix_zh": "statement 改用與朱注一致的「謹慎守身」，或在 known_issues_zh 註明「守其身」的範圍（身體或操行）朱注沒有說清楚。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "scope.support（layer 與 evidence 混用）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope.support 整體標為 tradition_commentary、interpretive，但 evidence 裡有一筆是 role: original 的原文引文「孟武伯問孝。」。addressees_zh 還寫「原文是對孟武伯之問的回答」，這屬於原文層的事實。引文只到「孟武伯問孝。」，沒有包含「子曰」與答句本身，所以只能證明他問了孝，不能證明這是對他的回答。",
   "suggested_fix_zh": "把原文那部分拆成 primary_text 層的 support，並補引「子曰：父母唯其疾之憂」，或把 addressees 的說法縮到只說「原文記載孟武伯問孝」。"
  }
 },
 {
  "item": "N7",
  "new_issue": {
   "element": "curation_notes_zh / 修訂紀錄",
   "problem_type": "other",
   "explanation_zh": "curation_notes_zh 與 resolution 只提兩項修訂：「最擔心」改「常擔心」，以及 scope 改引朱注。但 statement 已不再含「這可以算是孝」（原版本有，見第一輪 Sonnet n3、Opus n3）。這項實質刪除沒有記錄。刪掉後，主張沒有說明這個讀法如何回答「問孝」，但朱注「豈不可以為孝乎」其實是反問，用來連回「孝」。",
   "suggested_fix_zh": "在 curation_notes_zh 記錄這項刪除與原因，並考慮在 statement 或 known_issues_zh 說明朱熹是以反問把此讀法連到「孝」。"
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
