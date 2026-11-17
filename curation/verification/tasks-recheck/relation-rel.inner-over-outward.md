# Re-check of comparison: rel.inner-over-outward

## The comparison record (curator's assessment + blind-check summary)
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

## Claim A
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
  "statement_zh": "孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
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
   ]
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
    "note_zh": "「養」的方向（犬馬被人養，還是犬馬養人）原文沒有決定，所以這個比喻怎麼支持「必須有敬」，依讀法而不同（見下兩條）。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.zhuxi",
      "quote": "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法乙（包咸第一說）：犬守禦、馬代勞，都是在「養人」。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "犬以守禦馬以代勞皆養人者"
     }
    ],
    "note_zh": "包咸此說只解釋了犬馬養人；由此推出「子女只供養而不敬，與犬馬無別」，是整理者依原文「不敬，何以別乎」補上的推論。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "Legge 英譯採與讀法乙相同的方向：犬馬也能做某種「供養」。",
   "support": {
    "status": "contested",
    "layer": "translation",
    "evidence": [
     {
      "interpretation_id": "int.an0207.legge",
      "quote": "dogs and horses likewise are able to do something in the way of support"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "不敬，何以別乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子游（問者）；孝的對象（父母）原文未寫出",
  "conditions_zh": null,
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
     "quote": "子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。"
    }
   ],
   "note_zh": "胡氏把「能養就夠了」看成世俗的一般毛病，並說孔子是怕子游愛多於敬而特別提醒（子游未必已如此）。這段話是否是對所有人的普遍要求，原文與胡氏都沒有直說。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "邢昺疏明說此譬「其說有二」（int.an0207.xingbing）。〔整理者判斷〕兩說結論相同（孝必須敬），只是理由的結構不同。",
  "reading.basis 標「依原文」只描述規範原則；理由與適用範圍另引注疏，各自標了層級。"
 ],
 "_file": "data/claims/analects.json"
}
```

## Claim B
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
   "statement_zh": "張揚的假冒為善者「已經得了他們的賞賜」——依上文，就是得人的榮耀。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ἀπέχουσιν τὸν μισθὸν αὐτῶν"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων"
     }
    ],
    "note_zh": "經文沒有說這份賞賜是什麼；說它是人的榮耀，是依同節的 ὅπως 子句推得。"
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
    "note_zh": "WEB 作 will reward you openly；SBLGNT 沒有「公開地」（ἐν τῷ φανερῷ）。"
   },
   "outcome_type": "supernatural_reward",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）",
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
     "quote": "Ὅταν οὖν ποιῇς ἐλεημοσύνην"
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
  "譯本與原文底本不同：WEB 第 1 節作 charitable giving（SBLGNT 作 δικαιοσύνην，義），第 4 節多出 openly（SBLGNT 無）。這些差異可能反映不同的抄本底本；本輪沒有核對抄本證據。"
 ],
 "_file": "data/claims/matthew.json"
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
