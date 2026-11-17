# Round-3 fix task: rel.righteousness-over-life

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.righteousness-over-life",
 "a": "clm.m6a10.a",
 "b": "clm.mt0510.a",
 "question_zh": "「舍生取義」與「為義受逼迫的人有福」是同一種立場嗎？",
 "assessment": {
  "type": "partial_overlap",
  "rationale_zh": "共同的核心是：義的分量可以重於自身的安全乃至生命。但規範形式、理由與宣稱後果都不同：孟子給的是價值排序（生與義不可兼得時捨生），理由是人人皆有「所欲有甚於生」之心，不訴諸任何來世賞報；馬太給的是對受逼迫者的祝福與「要歡喜」的勸勉，理由是天上的大賞賜與先知的前例。這正是原始構想要區分的「規範相近但理由不同」。",
  "evidence": [
   {
    "segment_id": "mencius.6A.10",
    "role": "original",
    "quote": "二者不可得兼，舍生而取義者也。"
   },
   {
    "segment_id": "mencius.6A.10",
    "role": "original",
    "quote": "非獨賢者有是心也，人皆有之"
   },
   {
    "segment_id": "matthew.05.10-12",
    "role": "original",
    "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
   },
   {
    "segment_id": "matthew.05.10-12",
    "role": "original",
    "quote": "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "核心立場",
    "verdict_zh": "重疊：義重於自身安全／生命"
   },
   {
    "dimension_zh": "規範形式",
    "verdict_zh": "不同：價值排序 vs 祝福與勸勉"
   },
   {
    "dimension_zh": "理由",
    "verdict_zh": "不同：人性中的本心 vs 天上的賞賜與先知前例"
   },
   {
    "dimension_zh": "宣稱後果",
    "verdict_zh": "不同：失其本心（品格）vs 天國與賞賜（超自然）"
   }
  ],
  "interpretation_dependent": false,
  "context_dependent": false,
  "confidence": "medium",
  "assessed_by": "agent:claude-opus-5-5",
  "date": "2026-11-17"
 },
 "independent_check": {
  "method_zh": "盲評：評估者只看到兩筆主張的內容（含引文），看不到整理者的判斷；Claude Sonnet 5.5 一位、Claude Opus 5.5 兩位。",
  "workflow_run_id": "wf_f8587833-143",
  "date": "2026-11-17",
  "assessments": [
   {
    "assessor": "claude-sonnet-5-5",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   }
  ],
  "verdict_type": "complementary",
  "agreement_with_assessment": "0/3",
  "summary_zh": "盲評 3 位：complementary×3；與整理者判斷一致 0/3",
  "note_zh": "分歧：盲評一致判互補（認為兩者沒有共享的核心規範），整理者判部分重疊（以「義重於自身安全」為共同核心）。差別在「共享核心」要求多嚴格——這是待使用者決定的比較標準，整理者不自行改判。"
 }
}
```

## Outstanding items (12) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "dimension「核心立場」與 rationale 的「共同核心」：義重於自身安全乃至生命",
  "problem_type": "unsupported_statement",
  "explanation_zh": "孟子明文有生與義的價值排序（舍生取義）。馬太 5:10-12 只說為義、為我受辱罵、逼迫、被造謠的人有福並要歡喜。經文沒有出現生與義的取捨，也沒有說義重於生命，「受逼迫」也未必包含死亡。「義重於自身安全／生命」對孟子是原文，對馬太只是整理者的推論，卻被當成兩邊共同的核心。整筆「partial_overlap」就建立在這個推論上。依第 10 節的 δεδιωγμένοι 與第 11 節的 διώξωσιν，經文能支持的最多是「為義承受代價是有福的」，這比「義重於生命」弱。",
  "suggested_fix_zh": "把共同核心改寫成馬太原文撐得住的程度，例如「為義甘受損失或敵意」，並註明孟子是排序到寧死、馬太只到受逼迫。或者承認這個核心很薄，把 confidence 降為 low，並把 interpretation_dependent 標為 true。"
 },
 {
  "item": "R2",
  "element": "dimension「理由」與 rationale：馬太的理由是「天上的大賞賜與先知的前例」",
  "problem_type": "status_overclaim",
  "explanation_zh": "B 主張自己的 note 指出，οὕτως γὰρ ἐδίωξαν τοὺς προφήτας 裡的 γάρ 支持的是「要歡喜」、「賞賜大」，還是只說明逼迫不稀奇，經文沒有決定，該 justification 標為 interpretive。rationale 與 dimension 卻把先知前例直接當成馬太的「理由」，等於把未定的讀法寫成定論。同樣，B 把「天國是他們的」標為「福的內容還是將來賞報未定」，dimension「理由」卻把賞賜當成與孟子對照的理由。",
  "suggested_fix_zh": "把先知前例改成「提到先知先例，其論證作用經文未定」。賞賜只寫成「要歡喜的理由」，不要寫成整段規範的根據。"
 },
 {
  "item": "R3",
  "element": "dimension「宣稱後果」：失其本心（品格）vs 天國與賞賜（超自然）",
  "problem_type": "other",
  "explanation_zh": "兩邊的後果方向不同，這一點沒有講明。A 的「失其本心」是 if_violated，是違反時的後果。B 的後果方向標為 unspecified，是處境本身帶來的福。把它們當成同一軸上的「不同後果」來比，會模糊這個結構差異。這比較接近「兩種不同的論證結構」，而不是「同一規範配上不同後果」。",
  "suggested_fix_zh": "在 verdict 中註明 A 是違反時的品格後果、B 是未指定方向的福與賞賜，並說明這支持「不是同一個規範的不同理由」的判斷。"
 },
 {
  "item": "R4",
  "element": "rationale：「這正是原始構想要區分的『規範相近但理由不同』」",
  "problem_type": "other",
  "explanation_zh": "這句引用專案的設計目的，不在兩個主張或原文之中，也不是證據。它還預設了「規範相近」，而這正是有爭議的地方（盲評 3/3 認為沒有共享核心）。這是用預期的結論來支持結論。",
  "suggested_fix_zh": "刪除這句，或改成中性的描述，不用「規範相近」當前提。"
 },
 {
  "item": "R5",
  "element": "evidence 清單",
  "problem_type": "missing_reading",
  "explanation_zh": "證據只涵蓋孟子的排序與「人皆有之」，以及馬太的福與賞賜，沒有任何一條支持 rationale 的關鍵主張。第一，沒有證據顯示馬太有「義重於生命」。第二，沒有引用先知前例（οὕτως γὰρ ἐδίωξαν…）與「要歡喜」（χαίρετε）。第三，沒有引用「失其本心」（此之謂失其本心）來支持「宣稱後果」那一維。另外，孟子的情境是拒絕不義的施予或俸祿，馬太的情境是被動承受逼迫，這個情境差異（一個是主動拒絕、一個是被動承受）沒有出現在任何維度。",
  "suggested_fix_zh": "補上缺漏的引文（「此之謂失其本心」、χαίρετε、先知句），並新增一個「情境／行動者角色」維度：孟子是主動拒絕不義之得，馬太是被動受逼迫。這個維度支持降級為 complementary，或至少說明重疊很薄。"
 },
 {
  "item": "R6",
  "element": "assessment.type = partial_overlap 及 interpretation_dependent=false",
  "problem_type": "classification",
  "explanation_zh": "盲評 3 位一致判 complementary，這與整理者歧異，原因是「共享核心」的門檻。若核心只取「為義願付代價」，兩者算 partial_overlap。若核心要求同一個規範內容（義與生命的取捨），馬太沒有這項，應判 complementary。這個分類取決於比較標準，不是純文本事實，所以 interpretation_dependent=false 不太站得住。type 兩邊都有理，不到「明顯錯誤」，但 confidence 與 flag 該反映這點。",
  "suggested_fix_zh": "保留 partial_overlap 或改為 complementary 均可，最好把 interpretation_dependent 改為 true，並在 rationale 中明說「核心」採什麼門檻。若採嚴格門檻，建議改 complementary。"
 },
 {
  "item": "R7",
  "element": "rationale_zh／dimensions「核心立場」：「義的分量可以重於自身的安全乃至生命」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "孟子確實明文給出價值排序：「二者不可得兼，舍生而取義」。馬太 5:10–12 只祝福「為義受逼迫的人」，沒有作任何排序，也沒有說受逼迫者是主動選擇了義、放棄了安全，更沒有提到生命或死亡（只說辱罵、逼迫、捏造壞話）。所以「乃至生命」在 B 的經文裡找不到依據；「重於自身安全」也是整理者從「為義而受逼迫」推出來的，不是經文的規範內容。整筆 partial_overlap 的判斷就靠這個共同核心撐著，它在 B 這一側卻只是推論。",
  "suggested_fix_zh": "把共同核心改成能分別落在兩段文字上的說法，例如：「兩者都肯定為義承受代價（孟子：必要時捨生；馬太：為義受逼迫者有福）」。刪去「乃至生命」，或註明它只適用於 A；並註明 B 的部分是推論，不是明文排序。"
 },
 {
  "item": "R8",
  "element": "rationale_zh 把「義」與 δικαιοσύνη 視為同一概念",
  "problem_type": "mistranslation",
  "explanation_zh": "共同核心靠的是中文把兩邊都寫成「義」。但 δικαιοσύνη（righteousness／公義）和孟子的「義」（與禮義、羞惡之心相連）的概念範圍未必相同，字面相同只是翻譯造成的。比較記錄沒有交代這一點，就把字面相同當成了內容相同。",
  "suggested_fix_zh": "在 rationale 中註明兩邊的「義」分別是孟子的「義」和希臘文的 δικαιοσύνη，二者能否對齊本身需要詮釋；並據此考慮把 interpretation_dependent 改為 true。"
 },
 {
  "item": "R9",
  "element": "rationale_zh／dimensions「理由」：馬太的理由是「天上的大賞賜與先知的前例」",
  "problem_type": "status_overclaim",
  "explanation_zh": "Claim B 的「先知也是這樣被逼迫」這一筆 justification，status 是 interpretive，note 還明說：γάρ 支持的是「要歡喜」、「賞賜是大的」，還是只說明逼迫並不稀奇，經文沒有說。比較記錄卻直接把它寫成馬太的理由，把不確定的部分講成了確定。此外，「天上的賞賜」在 Claim B 裡列在 claimed_consequences，不在 justifications；比較記錄又把它同時放進「理由」和「宣稱後果」兩個維度，重複計算。",
  "suggested_fix_zh": "「理由」維度改寫為：「ὅτι 引出賞賜作為要歡喜的理由；先知前例的論證角色不確定（見 B 的 note）」。「天國與賞賜」只放在一個維度，或者說明它在經文裡同時是 ὅτι 子句（理由）和宣稱的後果。"
 },
 {
  "item": "R10",
  "element": "rationale_zh／dimensions「理由」：孟子的理由是人人皆有「所欲有甚於生」之心（「人性中的本心」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "Claim A 把「人皆有之」列為 assumption（anthropological），不是 justification。A 的 justifications 是魚與熊掌的類比、反事實推論和一簞食的例子。比較記錄把前提當成了「理由」。另外，維度裡用「本心」來指「所欲有甚於生」之心：原文的「本心」只出現在「失其本心」這個後果裡，把它和「是心」直接等同，主要靠朱注（「是其羞惡之本心，欲惡有甚於生死者」），帶有注疏層的色彩。",
  "suggested_fix_zh": "「理由」維度改寫為原文的論證（類比、反事實、一簞食之例），把「人皆有此心」標為前提。避免用「本心」指稱此心，或註明這個等同出自朱注。"
 },
 {
  "item": "R11",
  "element": "rationale_zh：「這正是原始構想要區分的『規範相近但理由不同』」與 evidence 清單",
  "problem_type": "other",
  "explanation_zh": "rationale 用到了「要歡喜」的勸勉和先知前例，但 evidence 沒有引 χαίρετε καὶ ἀγαλλιᾶσθε，也沒有引 οὕτως γὰρ ἐδίωξαν τοὺς προφήτας。evidence 也完全沒有 B 這一側支持「義重於安全」的引文（本來就沒有這樣的文字）。另外，第 11 節「為我的緣故」（ἕνεκεν ἐμοῦ）這個並列條件，比較時完全沒有處理，而 B 的祝福有一半是繫在這個條件上，不是繫在義上。整體來說，已引的四條 evidence 本身是恰當的，但不完整。",
  "suggested_fix_zh": "evidence 補上「要歡喜」和先知前例的原文；在 dimensions 增加一項「條件」：A 是生與義不可兼得時；B 是為義（v10）或為我（v11）受逼迫，並說明後者與孟子沒有對應。"
 },
 {
  "item": "R12",
  "element": "interpretation_dependent: false",
  "problem_type": "status_underclaim",
  "explanation_zh": "能不能說兩者「共享核心」，取決於兩點：一是能否把馬太的祝福讀成隱含的價值排序，二是能否把 δικαιοσύνη 和「義」對齊。兩點都要靠詮釋。盲評 0/3 一致，也顯示這個判斷高度依賴解讀。",
  "suggested_fix_zh": "interpretation_dependent 改為 true，並在 note 中說明依賴的是哪些詮釋。"
 }
]
```

## Claim A (current)
```json
{
 "id": "clm.m6a10.a",
 "segment_ids": [
  "mencius.6A.10"
 ],
 "tradition": "confucianism",
 "claim_type": "value_ranking",
 "title_zh": "舍生取義",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "生與義都是我想要的；兩者不能兼得時，捨生而取義。生是我想要的，但有比生更想要的，所以不苟且求得；死是我厭惡的，但有比死更厭惡的，所以有些禍患不躲避。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。"
    }
   ],
   "note_zh": "「苟得」的「得」，朱注：「得，得生也」。原文是第一人稱的宣示；後文「人皆有之」說的是人人都有此心（見前提），並未明說舍生取義是人人的規範。"
  }
 },
 "justifications": [
  {
   "statement_zh": "魚與熊掌：兩者不可兼得時，捨魚取熊掌。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "反事實：若人最想要的莫過於生、最厭惡的莫過於死，就會用盡一切求生、避患的手段；但確有能求生而不用、能避患而不做的情形，所以人有比生更想要的、比死更厭惡的東西。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "由是則生而有不用也，由是則可以辟患而有不為也。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "是故所欲有甚於生者，所惡有甚於死者"
     }
    ]
   },
   "kind": "thought_experiment"
  },
  {
   "statement_zh": "一簞食、一豆羹，得之則生、不得則死；但被呼喝著給，路人不受；被踐踏著給，乞丐也不屑。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "一簞食，一豆羹，得之則生，弗得則死。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。"
     }
    ],
    "note_zh": "朱注說這是「猶惡無禮」；「無禮」是朱注的概括，原文只描述呼喝、踐踏的給法。"
   },
   "kind": "exemplar"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "從前寧可身死也不接受，如今卻為了宮室之美、妻妾之奉、讓所認識的窮乏者得到我的接濟，不分辨禮義就接受萬鐘；原文反問這難道不能停止，並說這叫做「失其本心」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "萬鐘則不辨禮義而受之。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "此之謂失其本心。"
     }
    ],
    "note_zh": "「鄉為身死而不受」所不受的東西原文沒有明說，朱注作「鄉為身死猶不肯受嘑蹴之食」。「得我」Legge 作 \"may be helped by him\"，本筆依此；朱注解為「所知識之窮乏者感我之惠」。「本心」原文未界定，朱注：「本心，謂羞惡之心」，並以「物慾之蔽」說明眾人所以喪失。"
   },
   "outcome_type": "character",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "原文以第一人稱「我」宣示；「人皆有之」說的是人人都有此心，不是明說人人都應舍生取義",
  "conditions_zh": "生與義不可兼得時；原文後段又以不涉生死的受萬鐘作對照，反問「是亦不可以已乎」",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "非獨賢者有是心也，人皆有之"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "二者不可得兼"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "萬鐘則不辨禮義而受之。"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "是亦不可以已乎？"
    }
   ],
   "note_zh": "「是亦不可以已乎」Legge 作 \"Was it then not possible likewise to decline this?\"。朱注點出兩種情境之別：「或能決死生於危迫之際，而不免計豐約於宴安之時」。由「人皆有之」推到人人都應如此行，見待解問題。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "所欲有甚於生、所惡有甚於死之心，不只賢者有，人人皆有，賢者只是能不喪失。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。"
     }
    ],
    "note_zh": "朱注以此心為「秉彝義理之良心」，又說「羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳」。原文只說「是心」。"
   },
   "kind": "anthropological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "〔整理者推論〕原文以第一人稱宣示舍生取義，「人皆有之」只說人人都有此心；把舍生取義當成人人都應遵守的規範，是由此推出，原文沒有明說。",
  "〔整理者推論〕「失其本心」一段是對比：從前寧死不受，如今卻為身外之物受萬鐘。本筆把它列為 if_violated 的後果，指的是在不涉生死的利祿取捨中不辨禮義；原文並沒有說「捨義取生就會失本心」。",
  "朱熹集注的讀法（此心為「秉彝義理之良心」、本心為「羞惡之心」、眾人因「物慾之蔽」而喪失）只以注記方式附在相關元素，不作為本筆的結構化前提，因為本筆是原文層的主張；若要收錄為前提，應另立朱注社群（ic-zhuxi-jizhu）的主張。"
 ]
}
```

## Claim B (current)
```json
{
 "id": "clm.mt0510.a",
 "segment_ids": [
  "matthew.05.10-12"
 ],
 "tradition": "christianity",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "為義受逼迫的人有福，要歡喜",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "為義受逼迫的人有福；你們因「我」的緣故被人辱罵、逼迫、捏造各樣壞話攻擊時，也是有福的；要歡喜快樂。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
    },
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ."
    },
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "χαίρετε καὶ ἀγαλλιᾶσθε"
    }
   ],
   "note_zh": "第 10 節「為義」與第 11 節「為我」是兩個並列的條件，經文沒有說兩者是否同一群人。「我」在本段沒有點名；〔整理者推論〕依福音書上下文指耶穌。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "先前的先知也是這樣被逼迫。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν."
     }
    ],
    "note_zh": "explicit 只就這句話本身（先知也曾這樣被逼迫）而言。γάρ 子句支持的是「要歡喜」、「賞賜是大的」（你們與先知同列），還是只說明逼迫並不稀奇，經文沒有說；這個推論關係屬於詮釋，見 known_issues_zh。kind 標 exemplar 只表示先知是前例，不表示已決定 γάρ 支持哪一部分。"
   },
   "kind": "exemplar"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "天國是他們的。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν."
     }
    ],
    "note_zh": "用 ὅτι 說明「為何有福」；ἐστιν 是現在式，「天國是他們的」是福的內容還是將來的賞報，經文沒有決定。outcome_type 標 supernatural_status 只是暫定分類，不排除「將來賞報」的讀法。"
   },
   "outcome_type": "supernatural_status",
   "direction": "unspecified"
  },
  {
   "statement_zh": "你們在天上的賞賜是大的。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
     }
    ],
    "note_zh": "經文只用 ὅτι 把這句當作「要歡喜」的理由，沒有說賞賜以受逼迫的處境或以歡喜為條件，所以方向標為未指定。"
   },
   "outcome_type": "supernatural_reward",
   "direction": "unspecified"
  }
 ],
 "scope": {
  "addressees_zh": "第 10 節：為義受逼迫的人；第 11–12 節：受話者「你們」（第二人稱；本段沒有界定其身分）",
  "conditions_zh": "第 10 節：已經為義受逼迫。第 11 節：當人因「我」的緣故辱罵、逼迫、虛謊地說各樣壞話攻擊「你們」時。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
    },
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ"
    }
   ],
   "note_zh": "第 10 節沒有 ὅταν 子句，也沒有辱罵或 ψευδόμενοι；辱罵、虛謊地說壞話只屬於第 11 節。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "經文預設有天國與天上的賞賜。",
   "support": {
    "status": "interpretive",
    "layer": "curator",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ἡ βασιλεία τῶν οὐρανῶν"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
     }
    ],
    "note_zh": "經文直接斷言天國與賞賜，把它們列為「前提」是整理者的重建。"
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "第 10 節「為義」受逼迫的人和第 11 節因「我」受逼迫的「你們」是否同一群人，經文沒有說。",
  "第 10 節 ἐστιν 是現在式；「天國是他們的」是福的內容還是將來的賞報，經文沒有決定。outcome_type 的 supernatural_status 是暫定分類。",
  "第 12 節 γάρ 子句（先知也這樣被逼迫）支持的是「要歡喜」、「賞賜是大的」，還是只說明逼迫並不稀奇，經文沒有說。",
  "〔整理者推論〕第 11 節的「我」本段沒有點名，依福音書上下文指耶穌；本段原文本身沒有說明。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.10-12/original
[10] μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης, ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν. [11] μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ. [12] χαίρετε καὶ ἀγαλλιᾶσθε, ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς· οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν.

### matthew.05.10-12/translation
[10] Blessed are those who have been persecuted for righteousness’ sake,

for theirs is the Kingdom of Heaven. [11] “Blessed are you when people reproach you, persecute you, and say all kinds of evil against you falsely, for my sake. [12] Rejoice, and be exceedingly glad, for great is your reward in heaven. For that is how they persecuted the prophets who were before you.

### mencius.6A.10/original
孟子曰：「魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？由是則生而有不用也，由是則可以辟患而有不為也。是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。一簞食，一豆羹，得之則生，弗得則死。嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。萬鐘則不辨禮義而受之。萬鐘於我何加焉？為宮室之美、妻妾之奉、所識窮乏者得我與？鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？此之謂失其本心。」

### mencius.6A.10/translation
Mencius said, 'I like fish, and I also like bear's paws. If I cannot have the two together, I will let the fish go, and take the bear's paws. So, I like life, and I also like righteousness. If I cannot keep the two together, I will let life go, and choose righteousness. I like life indeed, but there is that which I like more than life, and therefore, I will not seek to possess it by any improper ways. I dislike death indeed, but there is that which I dislike more than death, and therefore there are occasions when I will not avoid danger. If among the things which man likes there were nothing which he liked more than life, why should he not use every means by which he could preserve it? If among the things which man dislikes there were nothing which he disliked more than death, why should he not do everything by which he could avoid danger? There are cases when men by a certain course might preserve life, and they do not employ it; when by certain things they might avoid danger, and they will not do them. Therefore, men have that which they like more than life, and that which they dislike more than death. They are not men of distinguished talents and virtue only who have this mental nature. All men have it; what belongs to such men is simply that they do not lose it. Here are a small basket of rice and a platter of soup, and the case is one in which the getting them will preserve life, and the want of them will be death; if they are offered with an insulting voice, even a tramper will not receive them, or if you first tread upon them, even a beggar will not stoop to take them. And yet a man will accept of ten thousand zhong, without any consideration of propriety or righteousness. What can the ten thousand chung add to him? When he takes them, is it not that he may obtain beautiful mansions, that he may secure the services of wives and concubines, or that the poor and needy of his acquaintance may be helped by him? In the former case the offered bounty was not received, though it would have saved from death, and now the emolument is taken for the sake of beautiful mansions. The bounty that would have preserved from death was not received, and the emolument is taken to get the service of wives and concubines. The bounty that would have saved from death was not received, and the emolument is taken that one's poor and needy acquaintance may be helped by him. Was it then not possible likewise to decline this? This is a case of what is called "Losing the proper nature of one's mind."'

### mencius.6A.10/commentary
舍，上聲。魚與熊掌皆美味，而熊掌尤美也。
惡、辟，皆去聲，下同。釋所以舍生取義之意。得，得生也。欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心，是以欲生而不為苟得，惡死而有所不避也。
設使人無秉彝之良心，而但有利害之私情，則凡可以偷生免死者，皆將不顧禮義而為之矣。
由其必有秉彝之良心，是以其能舍生取義如此。
喪，去聲。羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳。
食，音嗣。嘑，呼故反。蹴，子六反。豆，木器也。嘑，咄啐之貌。行道之人，路中凡人也。蹴，踐踏也。乞人，丐乞之人也。不屑，不以為潔也。言雖欲食之急而猶惡無禮，有寧死而不食者。是其羞惡之本心，欲惡有甚於生死者，人皆有之也。
為，去聲。與，平聲。萬鐘於我何加，言於我身無所增益也。所識窮乏者得我，謂所知識之窮乏者感我之惠也。上言人皆有羞惡之心，此言眾人所以喪之。由此三者，蓋理義之心雖曰固有，而物慾之蔽，亦人所易昏也。
鄉、為，並去聲。為之之為，並如字。言三者身外之物，其得失比生死為甚輕。鄉為身死猶不肯受嘑蹴之食，今乃為此三者而受無禮義之萬鐘，是豈不可以止乎？本心，謂羞惡之心。此章言羞惡之心，人所固有。或能決死生於危迫之際，而不免計豐約於宴安之時，是以君子不可頃刻而不省察於斯焉。

### int.m6a10.zhuxi.benxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
本心，謂羞惡之心。

### int.m6a10.zhuxi.liangxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心
