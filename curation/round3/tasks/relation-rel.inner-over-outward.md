# Round-3 fix task: rel.inner-over-outward

## Current comparison record (data/relations.json, exactly as stored)
```json
{
 "id": "rel.inner-over-outward",
 "a": "clm.an0207.a",
 "b": "clm.mt0601.a",
 "question_zh": "「孝不止於能養，必須有敬」與「行善不要為了給人看」有什麼關係？",
 "assessment": {
  "type": "complementary",
  "rationale_zh": "兩者都主張：外在行為本身不足以構成德行，內在狀態才是關鍵。但它們處理的是不同面向：論語談的是對受奉養者的態度（要有敬，而且據 2.8 要表現在臉色上）；馬太談的是行義（第 2–4 節為施捨）的動機與觀眾（不要為了得人的榮耀，所以要在暗中）。兩者沒有共享同一條規範內容，但彼此相容、可以互相補充，所以歸為互補。",
  "evidence": [
   {
    "segment_id": "analects.02.07",
    "role": "original",
    "quote": "不敬，何以別乎？"
   },
   {
    "segment_id": "matthew.06.01-04",
    "role": "original",
    "quote": "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "外在行為是否足夠",
    "verdict_zh": "兩者都說不夠"
   },
   {
    "dimension_zh": "關注的內在面向",
    "verdict_zh": "不同：對人的態度（敬）vs 行義的動機（不求人見）"
   },
   {
    "dimension_zh": "可見性",
    "verdict_zh": "相反但不衝突：論語的敬要表現在臉色上；馬太要求施捨不讓人看見——兩者的「觀眾」不同"
   }
  ],
  "interpretation_dependent": false,
  "context_dependent": true,
  "confidence": "low",
  "assessed_by": "agent:claude-opus-5-5",
  "date": "2026-11-17"
 },
 "independent_check": {
  "method_zh": "盲評：評估者只看到兩筆主張的內容（含引文），看不到整理者的判斷；Claude Sonnet 5.5 一位、Claude Opus 5.5 兩位。",
  "workflow_run_id": "wf_f8587833-143",
  "date": "2026-11-17",
  "assessments": [
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "complementary",
    "confidence": "medium"
   }
  ],
  "verdict_type": "complementary",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：complementary×3；與整理者判斷一致 3/3",
  "note_zh": null
 }
}
```

## Outstanding items (9) — from two re-checkers; may duplicate
```json
[
 {
  "item": "R1",
  "element": "assessment.rationale_zh（「而且據 2.8 要表現在臉色上」）",
  "problem_type": "invented_content",
  "explanation_zh": "Claim A 只依《論語》2.7，來源中沒有 2.8「色難」的原文。唯一標在 2.8 的 int.an0205-08.chengzi 只說「各因其材之高下……故不同也」，沒有提到臉色。所以「敬要表現在臉色上」的根據不在修訂後的主張和來源裡，是從外部引進的內容。",
  "suggested_fix_zh": "刪去「而且據 2.8 要表現在臉色上」。如果要談 2.8，應先把 2.8 加進 Claim A 的 segment_ids 和證據，再引用。"
 },
 {
  "item": "R2",
  "element": "dimensions[2]「可見性」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這個維度說「論語的敬要表現在臉色上」，整條判斷都建立在不在記錄中的 2.8 內容上。2.7 原文完全沒談敬是否要被人看見，也沒談觀眾，所以「相反但不衝突」的對照在現有材料裡沒有根據。",
  "suggested_fix_zh": "刪除這個維度，或改寫成「論語 2.7 未涉及可見性；馬太要求施捨在暗中」。如果保留，結論應寫成「只有一方處理此問題」，不要寫成「相反」。"
 },
 {
  "item": "R3",
  "element": "dimensions[0]「外在行為是否足夠：兩者都說不夠」與 rationale 首句「內在狀態才是關鍵」",
  "problem_type": "status_overclaim",
  "explanation_zh": "論語 2.7 明說只有「能養」不足以別於犬馬，這部分有根據。馬太 6:1–4 的禁令則針對「為了讓人看見而在人前行義」，正面要求是「在暗中」、「不吹號」、「左手不知右手」，這些都包含外在做法上的規定（隱密）。經文並沒有一般地主張「外在行為不足以構成德行」。把兩者都概括成「內在狀態才是關鍵」，誇大了馬太原文的抽象程度。",
  "suggested_fix_zh": "改寫成：論語說只有供養不足以構成孝，必須有敬；馬太說行義不可以讓人看見為目的，並要求在暗中施捨。兩者都把外在行為之外的取向納入評價，但馬太同時也規定了行為方式（隱密）。"
 },
 {
  "item": "R4",
  "element": "assessment.context_dependent: true",
  "problem_type": "other",
  "explanation_zh": "標成 context_dependent 看來是因為 rationale 用了 2.8 的上下文。刪去 2.8 之後，這個標記的理由需要重新確認；如果仍要保留，應寫明依的是哪段上下文（例如馬太第 1 節總綱與第 2–4 節施捨的關係）。",
  "suggested_fix_zh": "刪去 2.8 後重新評估 context_dependent，並在 rationale 註明依據的上下文。"
 },
 {
  "item": "R5",
  "element": "assessment.evidence",
  "problem_type": "other",
  "explanation_zh": "現有兩條引文都切題。不過 rationale 說馬太談的是「不要為了得人的榮耀」，這個說法的直接根據是第 2 節的 ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων，證據裡沒有引這句。論語方面「今之孝者，是謂能養」也能更完整地支持「外在供養不足」這個維度。",
  "suggested_fix_zh": "補上馬太第 2 節「ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων」和論語「今之孝者，是謂能養」兩條原文證據。"
 },
 {
  "item": "R6",
  "element": "rationale_zh：「據 2.8 要表現在臉色上」，以及 dimensions 第 3 項「可見性」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "「敬要表現在臉色上」出自論語 2.8（色難），但 Claim A 只涵蓋 analects.02.07，也沒有提到臉色。來源文本裡只有一則程子注（int.an0205-08.chengzi）掛在 2.8 底下，那則注文沒有講臉色或可見性。所以這段話用了修訂後主張和來源之外的內容。第 3 項「可見性」的 verdict 整個建立在這個外部內容上：「論語的敬要表現在臉色上」在 2.7 沒有依據。「相反但不衝突」的對比因此站不住。",
  "suggested_fix_zh": "刪掉 rationale 裡「據 2.8 要表現在臉色上」，並刪掉或重寫「可見性」這個維度。2.7 沒有談敬是否要讓人看見，可以改成「論語 2.7 未涉及敬是否要被人看見；馬太限制的是行義時的觀眾與目的。此維度無法比較」，或乾脆拿掉。"
 },
 {
  "item": "R7",
  "element": "dimensions 第 1 項「外在行為是否足夠：兩者都說不夠」；rationale 首句「外在行為本身不足以構成德行，內在狀態才是關鍵」",
  "problem_type": "wrong_scope",
  "explanation_zh": "論語 2.7 確實說只有供養、沒有敬，不足以算孝。但 Claim B 的原則是禁止為了被人看而行義，並要求施捨在暗中。它沒有說外在行為本身不足以構成德行，也沒有以內在狀態為德行的標準。「在暗中」本身還是對外在做法的要求，只是連著動機（πρὸς τὸ θεαθῆναι）。所以把兩者都概括成「外在不足、內在才是關鍵」，把馬太讀得比原文強，也讓雙方看起來共享一個核心。",
  "suggested_fix_zh": "把 A 和 B 分開描述。A：孝需要敬，不能只有供養。B：行義不可以以被人看見為目的，施捨要在暗中。可以把「兩者都主張內在重於外在」降級為「兩者都不只看外在行為，但各自處理的問題不同」，或標明這是整理者的概括。"
 },
 {
  "item": "R8",
  "element": "rationale_zh 內部一致性：「兩者沒有共享同一條規範內容」與首句共同主張的關係",
  "problem_type": "classification",
  "explanation_zh": "rationale 先說兩者都主張內在比外在重要，後面又說沒有共享規範內容。這兩句互相緊張。若真有共同的「內在重於外在」核心，依定義應偏向 partial_overlap；若沒有，首句就說得太強。整理者需要二選一。以文本來看，一邊是孝要有敬，一邊是行義不可為了被人看，規範內容確實不同，所以 complementary 仍可成立。但這個類型要靠修正後的理由來支撐，目前的寫法沒有做到。另外 confidence 標 low，而盲評為 medium，兩者不一致，可以順便說明。",
  "suggested_fix_zh": "保留 complementary。把理由改寫為：兩者只在「不只看外在行為」這個很寬的主題上相近，具體規範不同（A 要求對受奉養者的敬，B 禁止為了得人榮耀而行義）。明說這個共同主題太泛，不算共同核心。不然就改標 partial_overlap，並說明共同核心是什麼。"
 },
 {
  "item": "R9",
  "element": "evidence（matthew.06.01-04 的引文）",
  "problem_type": "other",
  "explanation_zh": "A 的引文「不敬，何以別乎？」切題。B 的引文是第 1 節的總綱句，對「不為給人看」這一點是合適的。但 rationale 另外講到「所以要在暗中」，這個點沒有引文支持，例如 ἐν τῷ κρυπτῷ 或 μὴ γνώτω ἡ ἀριστερά σου。論語這邊也沒有引文支持「內在狀態」或「對人的態度」的說法，只靠 2.7 這一句反問。",
  "suggested_fix_zh": "在 evidence 補上 matthew.06.01-04 的 ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ。論語那邊保留「不敬，何以別乎？」，並可補上「今之孝者，是謂能養」，用來說明只有供養是不夠的。"
 }
]
```

## Claim A (current)
```json
{
 "id": "clm.an0207.a",
 "segment_ids": [
  "analects.02.07"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "孝不止於能養，必須有敬",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "孔子說，當時所謂的孝，只是「能養」；又反問：不敬，憑什麼分別？意思是孝不能只有供養，還必須有敬。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "今之孝者，是謂能養。"
    },
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "不敬，何以別乎？"
    }
   ],
   "note_zh": "「孝須有敬」是反問句「不敬，何以別乎？」的隱含結論，原文沒有直述。「別」的雙方原文也沒有寫出：朱注作養親與「養犬馬」之別；Legge 作 \"the one support given from the other\"。比較對象隨讀法而不同（見 justifications 各條）。"
  }
 },
 "justifications": [
  {
   "statement_zh": "犬馬也有「養」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "至於犬馬，皆能有養"
     }
    ],
    "note_zh": "「養」的方向（犬馬被人養，還是犬馬養人）原文沒有決定，所以這個比喻怎麼支持「必須有敬」，依讀法而不同（見下列讀法）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。朱熹說這是極言不敬之罪，用來深切警誡。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.zhuxi",
      "quote": "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"
     },
     {
      "segment_id": "analects.02.07",
      "role": "commentary",
      "quote": "甚言不敬之罪，所以深警之也。"
     }
    ],
    "note_zh": "這個方向（人養犬馬）不是朱熹才有：包咸注的「一曰」也是同一方向（見下條）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "包咸注並列兩說。第一說（讀法乙）：犬守禦、馬代勞，都是在「養人」。「一曰」：人所養的連犬馬都有，不敬就無從分別；這一說的方向與讀法甲相同。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "犬以守禦馬以代勞皆養人者"
     },
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "一曰人之所養乃至於犬馬不敬則無以别"
     }
    ],
    "note_zh": "第一說只解釋犬馬養人，沒有提到不敬；「不敬則無以别」屬於「一曰」那一說。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "邢昺疏：這個比喻是為不敬的人而設，並說此譬有兩種解釋。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.xingbing",
      "quote": "此爲不敬之人作譬也"
     },
     {
      "interpretation_id": "int.an0207.xingbing",
      "quote": "其說有二"
     }
    ],
    "note_zh": "所收邢昺疏文沒有說明二說各是什麼（見 known_issues）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "Legge 英譯以犬馬為主詞：犬馬也能做某種「供養」。",
   "support": {
    "status": "contested",
    "layer": "translation",
    "evidence": [
     {
      "interpretation_id": "int.an0207.legge",
      "quote": "dogs and horses likewise are able to do something in the way of support"
     }
    ],
    "note_zh": "本庫所收只有 Legge 譯文，沒有他對方向的說明。"
   },
   "kind": "analogy"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子游（問者）；孝的對象原文未寫出",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "子游問孝。"
    },
    {
     "segment_id": "analects.02.07",
     "role": "original",
     "quote": "今之孝者，是謂能養。"
    }
   ],
   "note_zh": "問者是子游，但孔子的回答以「今之孝者」泛論當時的人。孝的對象，朱注作「親」，Legge 作 one's parents。胡氏也泛說「世俗事親，能養足矣」，又說子游「未必至此」，孔子是「恐其愛踰於敬」，所以「深警發之」。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "胡氏：世俗以能養為足；親近、恃愛，會不知不覺漸漸流於不敬，這不是小過失。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.hushi",
      "quote": "世俗事親，能養足矣。"
     },
     {
      "interpretation_id": "int.an0207.hushi",
      "quote": "狎恩恃愛，而不知其漸流於不敬，則非小失也。"
     }
    ]
   },
   "kind": "anthropological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "邢昺疏說此譬「其說有二」（int.an0207.xingbing），所收疏文沒有說明是哪兩說。〔整理者推論〕邢昺疏與包咸注同在 ws-lunyu-zhushu-2，二說最可能就是包咸注並列的兩說（犬馬養人／人養犬馬）；朱熹（1130–1200）晚於邢昺（932–1010），不在其所指之內。本條的讀法甲、乙是依「養」的方向分，不等於邢昺的二說。",
  "〔整理者推論〕依讀法乙（包咸第一說），「別」大概是指子女之養與犬馬之養人：只供養而不敬，就和犬馬無別。包咸第一說本身沒有這樣講。",
  "〔整理者推論〕Legge 以犬馬為主詞，字面上較接近讀法乙；但句末 \"the one support given from the other\" 沒有交代雙方各是什麼，方向不能完全確定。",
  "reading.basis 標「依原文」只描述規範原則；理由與前提另引注疏、譯文，各自標了層級，並分屬不同詮釋群體（集注、集解、邢疏、Legge），只並列不合併。"
 ]
}
```

## Claim B (current)
```json
{
 "id": "clm.mt0601.a",
 "segment_ids": [
  "matthew.06.01-04"
 ],
 "tradition": "christianity",
 "claim_type": "action_prohibition",
 "title_zh": "行義不要為了給人看；施捨要在暗中",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "要小心，不要為了讓人看見而在人前行你們的義；施捨時不要在自己面前吹號張揚，要在暗中，連左手也不讓知道右手所做的。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "μὴ σαλπίσῃς ἔμπροσθέν σου"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "μὴ γνώτω ἡ ἀριστερά σου τί ποιεῖ ἡ δεξιά σου"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ"
    }
   ],
   "note_zh": "第 1 節是總綱，對象是「義」（δικαιοσύνη）；第 2–4 節把它套到施捨（ἐλεημοσύνη）。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "反面榜樣：假冒為善的人在會堂和街上這樣做，為要得人的榮耀。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὥσπερ οἱ ὑποκριταὶ ποιοῦσιν ἐν ταῖς συναγωγαῖς καὶ ἐν ταῖς ῥύμαις, ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων"
     }
    ]
   },
   "kind": "exemplar"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "若為給人看而行，就不能從天父那裡得賞賜。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν τῷ ἐν τοῖς οὐρανοῖς"
     }
    ]
   },
   "outcome_type": "supernatural_reward",
   "direction": "if_violated"
  },
  {
   "statement_zh": "張揚的假冒為善者「已經得了他們的賞賜」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὥσπερ οἱ ὑποκριταὶ ποιοῦσιν"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ἀπέχουσιν τὸν μισθὸν αὐτῶν"
     }
    ],
    "note_zh": "經文沒有說這份賞賜是什麼。整理者認為它指人的榮耀，這是推論，見 known_issues_zh。"
   },
   "outcome_type": "other",
   "direction": "if_violated"
  },
  {
   "statement_zh": "在暗中察看的父必回報你。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι"
     }
    ],
    "note_zh": "WEB 作 will reward you openly；所附 SBLGNT 只作 ἀποδώσει σοι，沒有與 openly 對應的詞。"
   },
   "outcome_type": "supernatural_reward",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": "第二人稱受話者：第 1 節是複數「你們」（ὑμῶν、ἔχετε）；第 2–4 節的施捨指示轉為單數「你」（ποιῇς、σου），其中第 2 節「我實在告訴你們」（ὑμῖν）仍是複數。本段沒有界定受話者的身分。",
  "conditions_zh": "行義時；第 2–4 節特指施捨時",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "μισθὸν οὐκ ἔχετε"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "Ὅταν οὖν ποιῇς ἐλεημοσύνην"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "ἀμὴν λέγω ὑμῖν"
    },
    {
     "segment_id": "matthew.06.01-04",
     "role": "original",
     "quote": "σοῦ δὲ ποιοῦντος ἐλεημοσύνην"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "天父看見隱密中的事，並且是賞賜的來源。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὁ βλέπων ἐν τῷ κρυπτῷ"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν"
     }
    ]
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "譯本與原文底本不同：WEB 第 1 節作 charitable giving（SBLGNT 作 δικαιοσύνην，義），第 4 節多出 openly（SBLGNT 無）。這些差異可能反映不同的抄本底本；本輪沒有核對抄本證據。",
  "〔整理者推論〕第 2 節假冒為善者「已經得了他們的賞賜」（ἀπέχουσιν τὸν μισθὸν αὐτῶν），經文沒有說這份賞賜是什麼；整理者依同節的目的子句 ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων（為要得人的榮耀），推測它指人的榮耀，也就是人間的報償。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### analects.02.07/commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### matthew.06.01-04/original
[1] Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς· εἰ δὲ μή γε, μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν τῷ ἐν τοῖς οὐρανοῖς. [2] Ὅταν οὖν ποιῇς ἐλεημοσύνην, μὴ σαλπίσῃς ἔμπροσθέν σου, ὥσπερ οἱ ὑποκριταὶ ποιοῦσιν ἐν ταῖς συναγωγαῖς καὶ ἐν ταῖς ῥύμαις, ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων· ἀμὴν λέγω ὑμῖν, ἀπέχουσιν τὸν μισθὸν αὐτῶν. [3] σοῦ δὲ ποιοῦντος ἐλεημοσύνην μὴ γνώτω ἡ ἀριστερά σου τί ποιεῖ ἡ δεξιά σου, [4] ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ· καὶ ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι.

### matthew.06.01-04/translation
[1] “Be careful that you don’t do your charitable giving before men, to be seen by them, or else you have no reward from your Father who is in heaven. [2] Therefore when you do merciful deeds, don’t sound a trumpet before yourself, as the hypocrites do in the synagogues and in the streets, that they may get glory from men. Most certainly I tell you, they have received their reward. [3] But when you do merciful deeds, don’t let your left hand know what your right hand does, [4] so that your merciful deeds may be in secret, then your Father who sees in secret will reward you openly.

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0207.baoxian  (interpreter: 包咸（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
犬以守禦馬以代勞皆養人者一曰人之所養乃至於犬馬不敬則無以别

### int.an0207.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.07)
世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0207.legge  (interpreter: James Legge（1815–1897）; community: ic-legge-sinology; location: analects.02.07)
But dogs and horses likewise are able to do something in the way of support

### int.an0207.xingbing  (interpreter: 邢昺（932–1010）; community: ic-xingbing-shu; location: ws-lunyu-zhushu-2)
此爲不敬之人作譬也其說有二

### int.an0207.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.07)
犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。
