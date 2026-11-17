# Content review: comparison rel.righteousness-over-life

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.righteousness-over-life",
 "a": "clm.m6a10.a",
 "b": "clm.mt0510.a",
 "question_zh": "「舍生取義」與「為義受逼迫的人有福」是同一種立場嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": null,
  "dimensions": {
   "comparability": {
    "value": "thematic_only",
    "basis_zh": "孟子回答「生與義不可兼得時取哪一個」，是第一人稱的價值排序與主動取捨；馬太回答「為義受逼迫的人處境如何、應以什麼態度面對」，是對已受逼迫者的祝福與勸勉，沒有提到生死取捨。兩邊都沒有回答對方的問題，「為義付出代價」是整理者的抽象主題。另外，「義」與 δικαιοσύνη 是否同一概念，兩邊原文都沒有對齊。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "若把馬太對為義受逼迫者的祝福讀成預設了「義與自身安危衝突時取義」的立場，兩邊可算相關問題。但這是從祝福推出的，不滿足「明確包含或預設」的條件，只是讀法變體。",
      "source": "整理者（盲評在條件句中提及，兩位本身皆判只有主題相近，其一認為此讀法超出原文）"
     }
    ],
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "二者不可得兼，舍生而取義者也。",
      "side": "a"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "not_applicable",
    "basis_zh": "可比性不是同一或相關問題，依模型不評估此維度。"
   },
   "compatibility": {
    "value": "not_applicable",
    "basis_zh": "可比性不是同一或相關問題，依模型不評估此維度。"
   },
   "complementarity": {
    "value": "not_applicable",
    "basis_zh": "可比性不是同一或相關問題，依模型不評估此維度。"
   },
   "justification_relation": {
    "value": "not_applicable",
    "basis_zh": "可比性不是同一或相關問題，依模型不評估此維度。"
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": false,
   "notes_zh": "若把馬太的祝福讀成一個關於取捨的立場，可比性可能提高，但仍缺少雙方各有引文的共同內容。"
  },
  "summary": {
   "label": "thematic_only",
   "status": "provisional",
   "candidates": [
    {
     "label": "partial_overlap",
     "basis_zh": "第一版最終判斷：共同核心是「正面看待為義承受代價」（採寬門檻；馬太一側是從祝福推出的，不是明文）。依第二版定義，部分重疊需要雙方各有引文的共同規範內容，這裡沒有。",
     "source": "第一版整理者判斷",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "different"
     },
     "historical": true
    },
    {
     "label": "complementary",
     "basis_zh": "第一版三位盲評只給了「互補」這個類型，理由（見第一版紀錄）是兩者沒有共享的核心規範——這正是第二版排除的「找不到衝突＝互補」。這裡的維度值是整理者把第一版類型映射到第二版的重建；第二版盲評之一明說互補缺少正面證據。",
     "source": "第一版盲評（wf_f8587833-143）",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "none",
      "compatibility": "compatible",
      "complementarity": "supported",
      "justification_relation": "different"
     },
     "historical": true
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "生和義都是我想要的；兩者不能兼得時，取哪一個？",
    "b_zh": "為義（以及為「我」）受逼迫、受辱罵的人，處境如何？該以什麼態度面對？"
   },
   "shared_content": [],
   "surface_similarities": [
    {
     "statement_zh": "兩邊都出現「義」：孟子的「義」與馬太的 δικαιοσύνη（中文常譯為義）。",
     "why_zh": "孟子本段沒有界定「義」（下文出現「不辨禮義」；朱注以「羞惡之心」解「本心」，屬注釋層）；馬太本段也沒有說明 δικαιοσύνη 的內容。中文同字不等於同一概念。",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "義，亦我所欲也",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ἕνεκεν δικαιοσύνης",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "兩邊都談為了義而承受損失。",
     "why_zh": "孟子談的是主動取捨（可以避開的禍患也不避），馬太談的是已經發生的逼迫；馬太沒有說逼迫會致死，也沒有「不可兼得」的抉擇結構。",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "所惡有甚於死者，故患有所不辟也",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "οἱ δεδιωγμένοι",
       "side": "b"
      }
     ]
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "第一人稱的價值排序與選擇：「舍生而取義」。",
     "b_zh": "對受逼迫者的祝福（有福）與勸勉（要歡喜）。",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "舍生而取義者也",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "χαίρετε καὶ ἀγαλλιᾶσθε",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "魚與熊掌的類比、反事實推論（若人最想要的是生，為何不用盡手段求生）、一簞食之例；以「人皆有之」為前提。",
     "b_zh": "以 ὅτι 說明為何有福（天國是他們的）與為何要歡喜（天上的賞賜是大的）；先知前例在論證中的作用，經文未定。",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。",
       "side": "a"
      },
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "consequence",
     "a_zh": "「失其本心」是對照案例（為身外之物而受不辨禮義的萬鐘）的品格評價，不是捨義取生的後果。",
     "b_zh": "天國與天上的賞賜附在受逼迫的處境上；是福的內容還是將來的賞報，經文未定。",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "萬鐘則不辨禮義而受之。",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν",
       "side": "b"
      }
     ],
     "note_zh": "兩者不在同一條「後果」軸上，並列只是為了對照。"
    },
    {
     "aspect": "worldview",
     "a_zh": "本段（6A10）的論證沒有提到來世或外在報償（只就本段而言，不涉及整個傳統）。",
     "b_zh": "以天國與天上的賞賜為框架。"
    }
   ],
   "interpretive_variation": [
    {
     "side": "b",
     "reading_zh": "把「為義受逼迫的人有福」讀成隱含「不可因逼迫而放棄義」的立場",
     "effect_zh": "可比性可能提高為相關問題；但仍缺少雙方各有引文的共同規範內容（見第一版判斷）。"
    },
    {
     "side": "a",
     "reading_zh": "孟子的「舍生而取義」是第一人稱宣示，「人皆有之」只說人人有此心",
     "effect_zh": "若不把它讀成普遍規範，與馬太的勸勉更難構成同一層次的比較。"
    },
    {
     "side": null,
     "reading_zh": "「義」與 δικαιοσύνη 是否同一概念",
     "effect_zh": "若認為無法對齊，可比性甚至應判為無法判定。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "孟子與馬太都主張「義重於生命」。",
     "why_zh": "馬太本段沒有談生命，也沒有取捨；這是把孟子的立場投射到馬太上。"
    },
    {
     "statement_zh": "孟子的「義」就是馬太的 δικαιοσύνη。",
     "why_zh": "兩邊原文都沒有界定，中文同字不等於同一概念。"
    },
    {
     "statement_zh": "兩者理由相同。",
     "why_zh": "孟子以類比、反事實與事例論證（以人皆有此心為前提）；馬太以天國、賞賜與先知前例說明為何有福、為何要歡喜。"
    }
   ]
  },
  "rationale_zh": "依第二版定義，兩邊回答不同的問題：孟子給出生義衝突時的取捨，馬太說為義受逼迫者的處境與應有的態度。「為義付出代價」是整理者的抽象，所以判為只有主題相近（暫定）。第一版的部分重疊與第一版盲評的互補保留為歷史判斷：前者缺少雙方各有引文的共同內容，後者正是把「找不到衝突」當成互補。",
  "evidence": [
   {
    "segment_id": "mencius.6A.10",
    "role": "original",
    "quote": "二者不可得兼，舍生而取義者也。",
    "side": "a"
   },
   {
    "segment_id": "matthew.05.10-12",
    "role": "original",
    "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης",
    "side": "b"
   }
  ],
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
 },
 "independent_checks_v2": [
  {
   "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
   "workflow_run_id": "wf_dd89edd8-0af",
   "date": "2026-11-17",
   "assessments": [
    {
     "assessor": "claude-opus-5-5",
     "agent_id": "a8add0279ba461fe3",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "這兩則主張只有主題相近，不是同一種立場。孟子 6A.10 回答的是「生與義不可兼得時取哪一個」，答案是舍生取義，理由是類比、反事實和「人皆有之」的人性論，沒有任何報償。馬太 5:10–12 回答的是「為義（或為『我』）受逼迫的人處境如何、該怎樣面對」，答案是有福、要歡喜，理由是天國、天上的賞賜和先知前例；它沒有談生與義的取捨，也沒有談死亡。兩邊沒有能各附引文的共同規範內容；δικαιοσύνη 與「義」也沒有概念對齊。如果把 B 的祝福讀成隱含「受逼迫時不放棄義」，可比性可以升為相關問題，兩者也可判為相容，但互補缺少正面證據，理由則明顯不同。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "a9bc766763e797653",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "兩筆主張只有主題相近，不是同一種立場。孟子 6A.10 回答『生與義不可兼得時如何取捨』（「二者不可得兼，舍生而取義者也」），以人人皆有的欲惡本心為理由；馬太 5:10-12 回答『為義或為我受逼迫的人處境如何、該有何態度』（「μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」「χαίρετε」），以天國與天上賞賜為理由。B 沒有生死取捨結構，A 沒有受迫害後的福與歡喜；兩邊的問題誰也不包含誰，『為義付出代價』是整理者的抽象主題，故可比性為 thematic_only，其餘維度皆 not_applicable，沒有可雙方引文支持的共同規範內容。若有人把 B 的『逼迫』讀成包含殺身之禍且受迫者可選擇放棄義，則可升為 related_question 並可能出現部分重疊且相容，但此讀法超出原文，屬於可辯護但需整理者補入內容的替代判斷。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：兩邊回答不同問題，判為只有主題相近（暫定）；第一版的部分重疊與互補保留為歷史判斷。",
   "assessment": {
    "type": "partial_overlap",
    "rationale_zh": "兩者的重疊很薄，只在「正面看待為義承受代價」這一點：孟子明文說生與義不可兼得時「舍生而取義」；馬太只說為義受逼迫的人有福（μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης），沒有作價值排序，也沒有提到死亡。〔整理者推論〕馬太這一側「為義付代價是值得的」是從祝福推出來的，不是經文明文的排序。另外，中文兩邊都寫作「義」，但孟子的「義」與希臘文 δικαιοσύνη 是不同語言的詞，能否對齊需要詮釋，本筆不預設兩者同義。其餘方面都不同：孟子是第一人稱在不可兼得時作取捨，論證是魚與熊掌的類比、反事實推論和一簞食之例，「人皆有之」是前提而非論證；馬太是對他人所加逼迫的祝福和「要歡喜」（χαίρετε）的命令，以 ὅτι 引出天國與天上的賞賜，先知也這樣被逼迫一句的論證作用經文未定，而且第 11 節的條件是「為我」（ἕνεκεν ἐμοῦ），孟子沒有對應。後果也不在同一軸上：「失其本心」是違反時的品格後果，馬太的天國與賞賜則未指定方向。本筆判部分重疊，是採寬的門檻：只要兩者都肯定為義承受代價，就算共享核心。〔整理者註〕若要求共享同一規範內容（生與義的取捨），馬太沒有這一項，較合 complementary，與三位盲評一致；類型由專案負責人決定，本筆不改。",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "二者不可得兼，舍生而取義者也。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "非獨賢者有是心也，人皆有之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "此之謂失其本心。"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν."
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "χαίρετε καὶ ἀγαλλιᾶσθε, ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν."
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "共同點（採寬門檻）",
      "verdict_zh": "薄的重疊：兩者都正面看待為義承受代價。孟子明文排序到寧可捨生；馬太只說為義受逼迫者有福，沒有排序，也沒有提到死亡。〔整理者推論〕馬太一側的「肯定為義付代價」是從祝福推出的，不是明文。"
     },
     {
      "dimension_zh": "「義」與 δικαιοσύνη",
      "verdict_zh": "未定：中文都寫作「義」，原文是兩種語言的不同詞，能否對齊需要詮釋。"
     },
     {
      "dimension_zh": "規範形式",
      "verdict_zh": "不同：第一人稱的價值排序（舍生而取義）vs 對受逼迫者的祝福（μακάριοι）與「要歡喜」的命令（χαίρετε καὶ ἀγαλλιᾶσθε）"
     },
     {
      "dimension_zh": "情境／行動者角色",
      "verdict_zh": "不同：孟子是第一人稱「我」在生與義不可兼得時作取捨，所舉之例是行道之人、乞人不受嘑蹴之食，都是主動拒絕；馬太是他人加諸的逼迫（δεδιωγμένοι 為被動分詞；第 11 節的動詞以施加辱罵、逼迫的「他們」為主詞），經文沒有說受逼迫者作了什麼取捨。"
     },
     {
      "dimension_zh": "條件",
      "verdict_zh": "不同：孟子是生與義不可兼得時；馬太第 10 節是為義（ἕνεκεν δικαιοσύνης）受逼迫，第 11 節是為「我」（ἕνεκεν ἐμοῦ）受辱罵、逼迫、毀謗。第 11 節的條件在孟子沒有對應。"
     },
     {
      "dimension_zh": "理由",
      "verdict_zh": "不同：孟子的論證是魚與熊掌的類比、反事實推論、一簞食之例，「人皆有之」是前提；馬太以 ὅτι 引出天國（說明為何有福）和天上的賞賜（要歡喜的理由），先知也這樣被逼迫一句的論證作用經文未定。"
     },
     {
      "dimension_zh": "宣稱後果",
      "verdict_zh": "結構不同，不在同一軸上：孟子的「失其本心」是違反時的品格後果，原文用在受萬鐘的對照，並非直接說捨義取生；馬太的天國與賞賜未指定方向，是附在受逼迫處境上的福。這兩個 ὅτι 子句在 B 主張裡列為後果，上一維只說明它們在句中的理由作用，不另算一項差異。"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": false,
    "confidence": "low",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "第三輪修訂：原 rationale 以「義重於自身安全乃至生命」為兩邊共同核心，但馬太經文沒有排序，也沒有提到生命，改為較薄的「正面看待為義承受代價」並標明馬太一側是推論；刪去引用專案構想的「規範相近但理由不同」；先知句改為論證作用未定，賞賜只作要歡喜的理由；孟子的理由改為原文論證，「人皆有之」改列前提，不再用「本心」指稱「是心」；新增「義」與 δικαιοσύνη、情境／行動者角色、條件三維；補引證據；interpretation_dependent 改為 true，confidence 降為 low。類型未改（由專案負責人決定），保留意見見 rationale 的〔整理者註〕。"
   }
  }
 ]
}
```

## Claim A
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

## Claim B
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

## Relation model definitions (docs/relation-taxonomy.md)
# 倫理關係的語意模型（第二版）

日期：2026-11-17 · 適用：`data/relations.json`（`schema_version: 2`）

## 1. 為什麼改

第一版把每一筆比較歸入一個互斥類型：等價、部分重疊、互補、張力、矛盾、無法判定。檢查八筆比較後，發現三個問題：

1. **「找不到衝突」被當成「互補」。** 兩筆主張只要相容、沒有共享內容，就容易被歸為互補；但互補應該需要正面證據——兩者處理同一關切的不同面向，合起來說得通。
2. **「無法判定」一個詞承擔了三種意思。** 尚未評估、已評估但證據不足、根本無法形成有意義的比較，是三件不同的事。
3. **一個類型混合了幾個獨立的維度。** 規範內容重疊多少、能否同時遵行、是否回答同一個問題、理由是否相同、結論是否依讀法而變，是彼此獨立的問題。「部分重疊」和「張力」可以同時成立；「規範一致但理由不同」也常見。原始構想第 6 步本來就把「依情境而定」「依詮釋而定」列為關係的性質。

## 2. 模型：先回答幾個獨立的問題，再推導摘要標籤

每筆已評估的比較，分別回答下面五個維度。每個維度都要寫依據（`basis_zh`），能引文時附逐字引文。

### 2.1 可比性 `comparability`：兩筆主張在回答同一個問題嗎？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same_question` 同一問題 | 兩筆主張的規範原則都直接回答同一個可以寫成一句話的倫理問題（寫在 `shared_question_zh`），而且這個問題能在兩邊的原則或其明示的範圍中找到文字依據 | 問題只能在比兩邊都抽象的層次上才成立 |
| `related_question` 相關問題 | 兩邊回答的問題不同，但有一方的問題明確包含或預設另一方的問題（例如「該怎樣回應冒犯者」與「誡命約束的是心還是行為」） | 關聯只來自整理者另加的抽象主題 |
| `thematic_only` 只有主題相近 | 兩邊屬於同一個寬主題（例如「內在與外在」），但這個主題是整理者的抽象，任何一方的原則都沒有回答另一方的問題 | — |
| `unrelated` 無關 | 找不到共同的問題或主題 | — |
| `undetermined` 無法判定 | 現有原文或摘錄不足以判斷兩邊在回答什麼問題（例如摘錄太短、概念未對齊） | 只是還沒評估（那是 `not_assessed`） |

只有 `same_question` 和 `related_question` 會繼續評估下面的維度；其餘維度填 `not_applicable`。

### 2.2 規範內容重疊 `normative_overlap`

比較的是「要求什麼」：行為或態度、對象、條件、強度。理由不算在這裡。

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same` 相同 | 行為或態度、對象、條件、強度都相同，只是措辭不同 | 任何一項有實質差異 |
| `partial` 部分 | 有一個可以明說的共同規範內容（寫在 `shared_content`，雙方各有引文），但在範圍、條件、強度或形式上不同 | 共同點只在字面相似、或只在整理者的抽象層次 |
| `none` 沒有 | 雙方的規範內容沒有交集 | — |
| `undetermined` | 需要的概念對齊或讀法無法確定 | — |

### 2.3 相容性 `compatibility`：在同樣的條件下，能不能同時遵行？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `compatible` 相容 | 在至少一組合理讀法下，雙方的要求可以在同一情境同時遵行，而且沒有一方否定另一方的要求 | 只是「沒看到衝突」而沒有實際檢查共同情境 |
| `tension` 張力 | 在同一個問題上拉往不同方向：至少一組合理讀法下，遵行一方會使另一方難以遵行或被一方明確否定的做法正是另一方的要求；但不是在所有讀法下都衝突 | — |
| `contradiction` 矛盾 | 在相同條件下，一方要求的正是另一方禁止的，而且在所有合理讀法下都如此 | 只有部分讀法下衝突（那是張力） |
| `undetermined` | 無法建構可檢查的共同情境，或關鍵內容未說明 | — |

### 2.4 互補 `complementarity`：是否有正面證據顯示兩者互相補足？

| 值 | 必要條件 |
|---|---|
| `supported` 有正面證據 | 同時滿足：(1) 可比性是 `same_question` 或 `related_question`；(2) 相容性是 `compatible`；(3) 雙方處理這個問題的不同面向，而且能指出每一方說了什麼、對方沒說的（寫在 `differences`，有引文）；(4) 兩者合起來不需要改寫任何一方就說得通 |
| `not_supported` | 檢查過，上述條件至少一項不成立 |
| `undetermined` | 條件 (3) 或 (4) 無法確認 |

**排除：** 「兩者相容、沒有衝突」本身不足以成立互補。

### 2.5 理由關係 `justification_relation`

`same`（理由相同）／`partly_shared`（部分相同）／`different`（不同）／`undetermined`。理由不同、規範相近，是最常見也最有意思的情況，必須單獨呈現，不併入重疊程度。

### 2.6 依賴性 `dependence`

- `interpretation_dependent`：換用另一個合理讀法，結論是否改變。若為真，要在 `interpretive_variation` 說明是哪個讀法、會怎樣改變。
- `context_dependent`：結論是否只在特定情境、對象下成立。

## 3. 摘要標籤（由維度推導，不另外判斷）

摘要標籤只是讓人快速瀏覽，由 `cekb/relations.py` 的 `derive_label()` 依下列順序推導；資料中記錄的標籤必須與推導結果一致（驗證器會檢查）。

| 順序 | 條件 | 標籤 |
|---|---|---|
| 0 | 尚未評估 | `not_assessed` 尚未評估 |
| 1 | 可比性 `undetermined` | `insufficient_evidence` 證據不足，無法判定 |
| 2 | 可比性 `unrelated` | `not_comparable` 無法形成有意義的比較 |
| 3 | 可比性 `thematic_only` | `thematic_only` 只有主題相近 |
| 4 | 相容性 `contradiction` | `contradiction` 矛盾 |
| 5 | 相容性 `tension` | `tension` 張力（若同時有部分重疊，會在維度中顯示） |
| 6 | 重疊 `same` 且相容 | `equivalent` 真正等價 |
| 7 | 重疊 `partial` 且相容性不是張力或矛盾 | `partial_overlap` 部分重疊 |
| 8 | 重疊 `none`、相容、互補 `supported` | `complementary` 互補 |
| 9 | 其他情況 | `insufficient_evidence` 證據不足，無法判定 |

第 9 條是關鍵：相容、沒有重疊、但沒有互補的正面證據，結果是「證據不足」，不是「互補」。

## 4. 有爭議時

如果合理的維度判斷不只一種（例如重疊是 `partial` 還是 `none`，取決於如何讀馬太 5:10 的祝福），不強選一個：

- `summary.status` 設為 `contested`，`summary.label` 為 `null`；
- `summary.candidates` 列出每個候選標籤、會導出它的維度判斷、依據、以及誰提出（整理者、盲評、修訂代理）。
- 有爭議的維度本身也要標成 `contested`，並列出各候選值。

`provisional`（暫定）表示整理者有判斷，但已知有反對意見或證據薄弱；`settled` 表示目前沒有已知的合理反對意見——它仍然只是 AI 整理的結果，不等於人工確認。

**盲評的多數意見不是正確答案。** 盲評結果記錄在 `independent_check`，作為候選標籤的來源之一；改判必須來自維度定義與證據，而不是為了提高一致率。

## 5. 歷史與相容

- 第一版的評估（`assessment`）原樣搬進 `history[]`，標明被取代的日期與原因；不刪改。
- `cekb migrate-relations` 可以把任何第一版檔案機械轉換為第二版骨架：舊類型會映射成暫定的維度值（`status: provisional`、依據註明「由第一版機械轉換，未重新評估」），舊評估放進 `history`。
- `relation_display_type()` 仍可用：新標籤中沒有對應舊類型的（只有主題相近、無法比較、證據不足、尚未評估）回傳 `undetermined`。
- 第一階段的不可變紀錄（`runs/`、`curation/round3/`、`curation/verification/`）都不改。

## 6. 正反案例（本資料庫內）

| 案例 | 判斷 | 為什麼 |
|---|---|---|
| 論語 14.36 vs 馬太 5:44 | 張力（依讀法，暫定） | 同一問題（如何回應傷害或敵視自己的人）；若「愛仇敵」包括以具體恩惠回應敵意，孔子以反問質疑的「以德報怨」就接近耶穌要求的回應；若「愛」只是態度與禱告，兩者可以並行 |
| 朱熹「無違」vs 趙岐「阿意曲從」 | 部分重疊（暫定） | 都不把單純依從父母當成孝；但對象（命令／迎合心意）與條件不同，朱熹一側的否定是整理者推論 |
| 論語 15.23 vs 馬太 7:12 | 有爭議（部分重疊／互補／證據不足） | 「以己意為準」算不算共同的規範內容，是第 4 節所說的合理分歧 |
| 馬融注 vs 朱熹所記舊說（論語 2.6） | 有爭議（部分重疊／真正等價） | 只取決於「不妄爲非」的「妄」是否構成限定 |
| **反例**：論語 2.7 vs 馬太 6:1–4 | 只有主題相近，不是互補 | 兩邊的原則回答不同問題（什麼算孝／行義的動機），共同點「內在重於外在」是整理者的抽象 |
| **反例**：孟子 6A10 vs 馬太 5:10 | 只有主題相近，不是部分重疊或互補 | 取捨的規則與受逼迫者的處境回答不同問題；「義重於生命」不是馬太本段的內容 |
| **反例**：朱熹「直」vs 奧古斯丁「內在心態」 | 有爭議（證據不足／只有主題相近），不是互補 | 相容與否無法檢查（奧古斯丁摘錄沒說內在心態的內容），也沒有互相補足的證據 |

這些案例的完整重新評估，見 `data/relations.json` 與比較閱讀頁。這些判斷都由 AI 整理，尚無人工審閱。

## 7. 已知的定義空隙

- **兩邊各有一部分回答同一個子問題。** 例如朱熹「無違」與趙岐「三不孝」：整條原則回答的問題不同，但各有一段文字直接處理「依從父母算不算孝」。目前的做法是把比較限縮到子問題，判為同一問題，並在依據中說明；是否需要正式的「子問題」類別，留待決定。
- **候選分類的來源。** 候選必須寫明是誰的判斷。盲評者只在條件句中提到的讀法，標為整理者依盲評提示推演，不標為盲評的判斷；第一版的判斷以 `historical` 標出，不算目前的候選。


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


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "summary.candidates[1]（partial_overlap）.basis_zh",
  "problem_type": "misattribution",
  "severity": "high",
  "explanation_zh": "候選說第一版整理者的共同核心是「義的分量重於自身安全乃至生命」。但 history[0].revision_note_zh 寫明，第三輪修訂已刪掉這個說法（理由是馬太經文沒有排序，也沒有提到生命），改成較薄的「正面看待為義承受代價」，並標明馬太一側是推論。候選引用的是第一版已撤回的舊說法，不是第一版最後的判斷。這個說法也和本筆 cannot_claim[0]「孟子與馬太都主張『義重於生命』」直接矛盾：同一筆紀錄一邊說不能這樣主張，一邊拿它當候選依據。",
  "suggested_fix_zh": "改用第一版最後的說法：「共同核心是『正面看待為義承受代價』（採寬門檻；馬太一側是從祝福推出的，不是明文）」。刪去「乃至生命」。"
 },
 {
  "reviewer": "opus",
  "where": "surface_similarities[0].why_zh",
  "problem_type": "inference_as_original",
  "severity": "high",
  "explanation_zh": "「孟子的『義』由下文的受與之道可知與羞惡有關」把注疏層的內容寫成從原文就能看出來。原文沒有出現「羞惡」，只說「不辨禮義而受之」和「失其本心」。把「本心」解為「羞惡之心」的是朱注（「本心，謂羞惡之心」；int.m6a10.zhuxi.benxin）。Claim A 也特別聲明朱注讀法只當注記，不當結構化前提。而且同一句前半才說「兩邊原文都沒有界定這個概念」，前後自相矛盾。",
  "suggested_fix_zh": "改為「孟子原文沒有界定『義』；朱注把相關的『本心』解為『羞惡之心』，這是注疏層的讀法」。也可以只寫原文可見的「與『禮義』、受與不受有關」，不用「羞惡」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[aspect=justification].a_zh；cannot_claim[2].why_zh",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "這裡把孟子的理由寫成「人人都有『所欲有甚於生』之心，賢者只是能不喪失」，cannot_claim 也說「孟子訴諸人人本有的心」。但 Claim A 把這句列在 assumptions（anthropological 前提），justifications 列的是魚與熊掌的類比、反事實推論和一簞食之例。第一版修訂也明說「『人皆有之』是前提而非論證」。本筆把前提當成理由，沒有照 Claim A 的結構。另外「本有」偏向朱注的「固有」，原文只說「人皆有之」。",
  "suggested_fix_zh": "a_zh 改為「魚與熊掌的類比、反事實推論、一簞食之例（以『人皆有之』為前提）」，證據改引類比或反事實的原文。cannot_claim 改為「孟子以類比、反事實和事例論證，馬太訴諸天國、賞賜與先知前例」，「本有」改為「人皆有之」。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.comparability.alternatives[0]（related_question）",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "related_question 的必要條件是「一方的問題明確包含或預設另一方的問題」，排除條件是「關聯只來自整理者另加的抽象主題」。這個替代值的依據自己承認「這個預設是從祝福推出來的，經文沒有明說」，而且說的是馬太的「答案」隱含某種立場，不是馬太的「問題」預設了孟子的問題。依自己寫的依據，它不符合定義。來源標成「盲評（wf_dd89edd8-0af）」也有誤導：兩位第二版盲評都判 thematic_only，只是在條件句裡提到這種讀法；Sonnet 還明說「此讀法超出原文，屬於……需整理者補入內容的替代判斷」。",
  "suggested_fix_zh": "在 basis 裡註明這個值不符合定義的「明確」條件，只是讀法變體。來源改為「盲評（wf_dd89edd8-0af）在條件句中提及，兩位本身皆判 thematic_only，其一認為此讀法超出原文」。"
 },
 {
  "reviewer": "opus",
  "where": "summary.candidates[2]（complementary）的 source 與 dimensions",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "第一版盲評只給了單一類型 complementary，沒有逐維度判斷。依 independent_check.note_zh，他們判互補的理由是「兩者沒有共享的核心規範」，這正是第二版定義第 1 節說的錯誤（把「找不到衝突」當成「互補」）。這裡卻把 related_question、compatible、complementarity: supported 這組維度歸在他們名下，等於替他們補了第二版的判斷。候選也沒有提到第二版 Opus 盲評明說「互補缺少正面證據」，也沒有說明 shared_content 為空時條件 (3)「各方說了什麼、對方沒說的」要怎樣成立。",
  "suggested_fix_zh": "註明這組維度是整理者把第一版類型映射到第二版的重建，不是盲評原判。補上第二版盲評認為互補缺少正面證據，並說明第一版盲評的理由屬於第二版定義排除的情況。"
 },
 {
  "reviewer": "opus",
  "where": "summary.status = contested；rationale_zh「第一版的部分重疊與第一版盲評的互補都有其依據」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "依第二版定義，可比性判 thematic_only 證據充分，兩位第二版盲評也獨立判出同樣結果。另外兩個候選都來自第一版定義下的判斷：partial_overlap 需要 shared_content 雙方各有引文，現在為空，而且定義排除「只在整理者的抽象層次」的共同點；complementary 依據的正是第二版要排除的推理。說它們「都有其依據」，並因此標成 contested，有製造疑問之嫌。真正存在的是讀法依賴（interpretation_dependent），這已經能由 interpretive_variation 表達。",
  "suggested_fix_zh": "考慮把摘要改為 thematic_only（status provisional，說明有讀法依賴），把兩個第一版候選移到歷史或讀法變體。如果維持 contested，rationale 應明說這兩個候選在第二版定義下各缺哪個必要條件（shared_content 為空、互補沒有正面證據）。"
 },
 {
  "reviewer": "opus",
  "where": "reading.interpretive_variation[2] 與 summary.candidates",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "讀法變體說「若認為無法對齊，可比性甚至應判為無法判定」，依定義會導出 insufficient_evidence。但可比性的 alternatives 沒有 undetermined，摘要候選也沒有 insufficient_evidence，前後不一致。dependence.notes_zh 也只提到馬太一種讀法，沒涵蓋另外兩個讀法變體。",
  "suggested_fix_zh": "如果認為這個讀法合理，就補上 undetermined 替代值和 insufficient_evidence 候選；如果不認為合理，就刪去「甚至應判為無法判定」。notes_zh 也補上概念對齊的依賴。"
 },
 {
  "reviewer": "opus",
  "where": "reading.side_questions.b_zh；differences[form].b_zh；comparability.basis_zh",
  "problem_type": "readings_merged",
  "severity": "low",
  "explanation_zh": "「為義（以及為『我』）受逼迫、受辱罵的人」「對已受逼迫者的祝福與勸勉」把第 10 節與第 11–12 節合成同一群人。Claim B 的 note 和 known_issues 都說，經文沒有說「為義」受逼迫者和「為我」受辱罵的「你們」是否同一群人。「要歡喜」的勸勉是對第 11 節的「你們」說的，而且第 11 節用 ὅταν（每當……時），不一定是「已受」逼迫。",
  "suggested_fix_zh": "分開寫：「第 10 節：為義受逼迫者有福；第 11–12 節：對因『我』受辱罵、逼迫的『你們』說有福、要歡喜（經文未說兩群人是否相同）」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[aspect=consequence].a_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "在以「舍生取義」為題的比較裡，直接把「失其本心」列為孟子的後果，一般讀者容易以為這是「捨義取生」的後果。Claim A 的 known_issues 明說，這段是不涉生死的受萬鐘對照，原文沒有說「捨義取生就會失本心」。原文的三個例子也漏了「所識窮乏者得我」。另外，馬太的天國與賞賜方向未指定，和孟子的 if_violated 不在同一軸上，第一版有註明，這裡沒有。",
  "suggested_fix_zh": "補上「此指不涉生死的受萬鐘情境，原文未說捨義取生即失本心」，並註明馬太的後果方向未指定、兩者不在同一軸上。"
 },
 {
  "reviewer": "opus",
  "where": "surface_similarities[0].why_zh「中文都譯作『義』」；differences[worldview].a_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "孟子原文本來就是中文的「義」，不是譯詞，說「中文都譯作」不準確。worldview 一項「不訴諸任何來世或外在報償」沒有附證據，也沒有限定範圍，讀者可能以為這是對孟子或儒家整體的判斷。",
  "suggested_fix_zh": "改為「孟子原文用『義』，馬太的 δικαιοσύνη 在中文常譯作『義』」。worldview 改為「本段不訴諸來世或外在報償」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[0].why_zh（「義」與 δικαιοσύνη）",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "why_zh 說「孟子的『義』由下文的受與之道可知與羞惡有關」。但 6A.10 原文沒有出現「羞惡」，原文只有「不辨禮義」和「失其本心」，也沒有「受與之道」一詞。「本心，謂羞惡之心」只見於朱注（int.m6a10.zhuxi.benxin）。Claim A 自己也註明「本心」原文未界定，朱注不作結構化前提。這裡把朱熹的詮釋說成原文層的「可知」，又配上 role: original 的引文，等於把注釋層的意思當成原文。另外，「義」在下文實際是「禮義」，並非單獨的「義」。",
  "suggested_fix_zh": "刪去「由下文的受與之道可知與羞惡有關」。改成「孟子本段沒有界定『義』（下文只出現『禮義』；朱注以『羞惡之心』解『本心』，屬注釋層讀法）；馬太本段也沒有說明 δικαιοσύνη 的內容」，並標明朱注的層次。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates[1]（partial_overlap）及 independent_check.note_zh",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "候選的 basis_zh 說第一版整理者的共同核心是「義的分量重於自身安全乃至生命」。但 history 中第一版最終的 rationale 與 revision_note_zh 已明說，這個核心被撤回，改成較薄的「正面看待為義承受代價」，理由是馬太沒有排序，也沒有提到生命。independent_check.note_zh 同樣沿用被撤回的說法。這個候選描述的核心，正是本筆 cannot_claim 第一項禁止的主張（「孟子與馬太都主張『義重於生命』」），所以與本筆其他內容自相矛盾。另外，依 2.2 的必要條件，partial 需要寫在 shared_content、雙方各有引文的共同規範內容，而這筆的 shared_content 是空的，候選也沒說出能附雙方引文的共同內容。",
  "suggested_fix_zh": "依 history 第一版的最終判斷改寫候選：共同點是較薄的「正面看待為義承受代價」，馬太一側是整理者推論。並註明此候選缺少雙方都有引文的 shared_content，不滿足 partial 的必要條件，除非先補上由祝福推出的內容。同步更正 independent_check.note_zh。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates[2]（complementary）與 rationale_zh",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "候選列出 complementarity: supported，但這是第一版（舊定義）盲評的判斷。第二版定義明說，相容且沒有衝突不足以成立互補，必須有正面證據：(3) 在 differences 中指出各方說了什麼、對方沒說什麼，並附引文；(4) 合起來不需要改寫任何一方。第二版兩位盲評之一（Opus）明確寫「互補缺少正面證據」。候選的 basis_zh 還說兩者處理「同一關切」，這個「同一關切」正是整理者的抽象主題。若直接把 supported 放進維度，就等於把第一版想要糾正的「找不到衝突＝互補」帶進第二版。rationale_zh 又說「這三個候選取決於一個讀法問題」，與候選自己的說明不符：互補候選要先同時接受兩個讀法（馬太隱含持守義、孟子宣示是普遍規範），再補互補的正面證據；部分重疊則需要另補 shared_content。",
  "suggested_fix_zh": "在互補候選中註明它是第一版舊標準下的判斷，在第二版定義下 complementarity 條件 (3)(4) 目前沒有引文支持，因此最多只是「若補上這些內容才可能成立」。rationale_zh 改成：三個候選各自需要不同的額外讀法或補充內容，並不只取決於一個問題。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.comparability.alternatives[0]（related_question）與 summary.status",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "related_question 的必要條件是「有一方的問題明確包含或預設另一方的問題」，排除條件是關聯只來自整理者另加的抽象主題。這個替代值的 basis_zh 自己承認「這個預設是從祝福推出來的，經文沒有明說」，也就是沒有達到「明確」。來源標成「盲評（wf_dd89edd8-0af）」也不準確：兩位第二版盲評都判 thematic_only。Opus 只做了「如果把 B 讀成隱含…則可升為 related_question」的假設，Sonnet 則說這個讀法「超出原文」，並沒有人把它當成判斷。在字面套用定義已經得到 thematic_only 的情況下，把維度標成 contested 並讓 summary 變成 label: null，可能製造出超過證據的疑慮。更貼近實況的做法，是標 thematic_only 為 provisional（或 settled），把替代讀法留在 interpretive_variation。這是否改狀態可由專案負責人決定，但現有來源歸屬需要更正。",
  "suggested_fix_zh": "把來源改為「第二版盲評的條件式提示（非其判斷）」，並在 basis 中說明它不滿足 related_question 的「明確」要求。重新考慮 summary.status 改為 provisional，保留 thematic_only 為主判斷；若仍維持 contested，需在 rationale 說清楚為何把一個依定義不成立、需補預設的讀法也算合理的維度判斷。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[1]（aspect: justification）與 cannot_claim[2]",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "a_zh 把「人人都有『所欲有甚於生』之心，賢者只是能不喪失」當成孟子的理由。但 Claim A 把這句列為 assumptions（anthropological 前提），真正的 justifications 是魚與熊掌的類比、反事實推論和一簞食的例子。盲評和第一版也都說「人皆有之」是前提，不是論證。結果孟子最主要的論證形式（類比、反事實）在 differences 與 cannot_claim 中都沒有出現，只留下前提。b_zh 一側則把「天國是他們的」「天上的賞賜是大的」「先知也這樣被逼迫」都當成理由。Claim B 的 justifications 裡只有先知一項，天國與賞賜屬 claimed_consequences，而且 B 的 known_issues 明說先知句（γάρ 子句）支持什麼，經文沒有決定。讀者會以為兩邊都有清楚的論證結構，也會以為先知前例確實是支持有福的理由。",
  "suggested_fix_zh": "a_zh 改為「類比（魚與熊掌）、反事實推論、一簞食之例；『人皆有之』是前提」。b_zh 改為「以 ὅτι 說明為何有福（天國）和為何要歡喜（賞賜）；先知前例的論證作用經文未定」。cannot_claim 第三項的 why_zh 照此修正。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[2]（aspect: consequence）",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "這一項把孟子的「失其本心」和馬太的天國、賞賜配成同一個「後果」軸。依 Claim A 的 known_issues，「失其本心」是「不涉生死的利祿取捨中不辨禮義」的後果（if_violated），原文並沒有說捨義取生會失本心。馬太的天國與賞賜則掛在受逼迫者身上，direction 是 unspecified，而且 ἐστιν 是現在式，是福的內容還是將來賞報也未決定。兩者一個是違反後的品格評價，一個是遵守或承受者的福分，位置不同。第一版 history 也說它們「不在同一軸上」。現行 differences 的並列方式容易讓人以為孟子的取義與馬太的受逼迫各自對應一個獎懲結果。b_zh 稱為「超自然的後果」，也比 Claim B 的「暫定分類」更肯定。另外，a_zh 把萬鐘的目的只舉宮室與妻妾，漏掉「所識窮乏者」。",
  "suggested_fix_zh": "在這一項中明說兩者不在同一軸上：孟子的「失其本心」是對照案例（受萬鐘）的品格評價，不是捨義取生的後果；馬太的天國和賞賜附在受逼迫處境上，方向與時態經文未定。補上「所識窮乏者」，或改成「為身外之物而受萬鐘」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[3]（aspect: worldview）",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "a_zh 寫「不訴諸任何來世或外在報償」，沒有限定範圍，也沒有附引文。這只能說 6A.10 這一段沒有出現來世或報償，不能說孟子或儒家世界觀不涉及這些。普通讀者很容易讀成「孟子是世俗的、不談報償」。這項在 evidence 欄也是唯一缺引文的差異。",
  "suggested_fix_zh": "改為「本段（6A.10）的論證沒有提到來世或外在報償；取義的理由在於人所欲惡有甚於生死的內在傾向」，並標明這是就本段而言，不涉及整個傳統。可考慮刪除此項，或併入 justification 一項。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.comparability.basis_zh 與 reading.interpretive_variation[2]",
  "problem_type": "definition_misapplied",
  "severity": "low",
  "explanation_zh": "interpretive_variation 第三項說，若「義」與 δικαιοσύνη 無法對齊，「可比性甚至應判為無法判定」。依 2.1，undetermined 的條件是原文不足以判斷兩邊在回答什麼問題。本筆兩邊回答什麼問題其實很清楚（取捨規則 vs 受逼迫者的處境），概念未對齊並不影響這一點，而且 basis_zh 自己就據此判了 thematic_only。此外，「為義付出代價」這個共同主題本身，也預設了兩個「義」可以放在同一個詞下，而 basis_zh 又說兩者沒有對齊，這一處沒有交代。",
  "suggested_fix_zh": "刪除這項「無法判定」的效果，或改成：若不承認「義」與 δικαιοσύνη 可並列，連「為義付出代價」這個主題也失去字面依據，thematic_only 也將變得更弱；但兩邊要回答的問題仍然可判斷，因此不構成 undetermined。在 basis_zh 補上：此主題僅以中文譯詞「義」相連。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[1]（side: a）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "這一項寫的是目前基線的讀法（第一人稱宣示，不當成普遍規範），effect_zh 卻說「更難構成同一層次的比較」。但基線結論已經是 thematic_only，這個讀法並沒有改變結論，所以它不是會改變結論的詮釋變異。真正能改變結論的，是把孟子讀成普遍規範（互補候選的前提），effect 應寫在那一側。讀者會看不出到底哪個讀法改變什麼結論。",
  "suggested_fix_zh": "改寫為：把「人皆有之」推到人人都應舍生取義（Claim A 標為整理者推論）時，孟子可被讀成普遍規範，才可能與馬太的勸勉構成互補候選的前提；並說明目前的基線讀法是不作此推論。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences（缺項）",
  "problem_type": "missing_member",
  "severity": "low",
  "explanation_zh": "第一版曾列「第 11 節條件是『為我』（ἕνεκεν ἐμοῦ），孟子沒有對應」，第二版 differences 沒有這一項。但本筆 side_questions 的 b_zh 已寫「以及為『我』」，Claim B 的 known_issues 也提到第 10 節「為義」與第 11 節「為我」是否同一群人未定。比較「為義受逼迫」時，馬太的條件並不只是義，這會影響讀者以為兩邊的條件是否相同。",
  "suggested_fix_zh": "新增 condition 或 scope 一項：馬太第 11 節以「為我」為條件，孟子沒有對應；馬太的受話者是被逼迫的「你們」，孟子是自述的「我」。"
 }
]
```
