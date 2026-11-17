# Content review: comparison rel.injury-kindness

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.injury-kindness",
 "a": "clm.an1436.a",
 "b": "clm.mt0543.a",
 "question_zh": "孔子拒絕「以德報怨」，耶穌要人「愛仇敵」——兩者衝突嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": "對傷害自己、與自己敵對甚至逼迫自己的人，應該怎樣回應？",
  "dimensions": {
   "comparability": {
    "value": "same_question",
    "basis_zh": "A 回應「以德報怨，何如？」這個提問；B 回應「愛鄰人、恨仇敵」的舊說。把 A 的「怨」（所怨之人，或所受的傷害）與 B 的「仇敵、逼迫者」對齊為「傷害或敵視自己的人」，是整理者的對齊；兩邊原文都沒有互相指涉。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "A 用「報」（回報）的框架，B 談的是態度（愛）與行動（禱告），沒有「報」字；較謹慎的讀法會說 B 只對 A 的情境給了答案，不是同一個問題。",
      "source": "整理者"
     }
    ],
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "或曰：「以德報怨，何如？」",
      "side": "a"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "undetermined",
    "basis_zh": "A 要求「以直報怨」，原文沒有定義「直」；B 要求愛仇敵、為逼迫者禱告，本段沒有明說愛的具體內容（第 45 節以天父施予惡人為類比）。要比對兩邊要求什麼，先得對齊「直」與「愛」，材料沒有提供。",
    "alternatives": [
     {
      "value": "none",
      "basis_zh": "把「直」讀成公正的對等回應，把愛與禱告讀成不求回報的善意，兩邊要求的內容沒有交集。",
      "source": "整理者"
     },
     {
      "value": "partial",
      "basis_zh": "依朱熹把「直」讀成至公無私、且「怨有不讎」，兩邊都排除出於私意的報復；但這個共同點是整理者合成的，兩邊都沒有明說。",
      "source": "整理者"
     }
    ]
   },
   "compatibility": {
    "value": "tension",
    "basis_zh": "孔子對「以德報怨」反問「何以報德？」，並說以直報怨、以德報德（「不採以德報怨」是整理者依反問的推論）；耶穌推翻「恨仇敵」，以天父使日頭照惡人也照好人為類比，並說只愛那愛你們的人沒有什麼賞賜。若「愛仇敵」包括具體的恩惠或善待（相當於朱注所說的「德」），孔子質疑的回應就接近耶穌要求的回應。若「愛」只是態度與禱告，兩者可以並行。所以是依讀法而定的張力，不是矛盾。",
    "alternatives": [
     {
      "value": "compatible",
      "basis_zh": "若「直」只是公正、不報私怨（朱注「怨有不讎」），愛只是態度與禱告而不是以恩惠「回報」，同一個人可以公正處理所受的傷害，同時愛對方、為對方禱告。",
      "source": "整理者（參考盲評摘要中提到的讀法）"
     },
     {
      "value": "undetermined",
      "basis_zh": "「直」與 ἀγαπάω 的具體內容都沒有定義，可以認為無法建構可檢查的共同情境。",
      "source": "整理者"
     }
    ],
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？以直報怨，以德報德。",
      "side": "a"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς",
      "side": "b"
     }
    ]
   },
   "complementarity": {
    "value": "not_supported",
    "basis_zh": "相容性不是「可以同時遵行」，互補不成立。"
   },
   "justification_relation": {
    "value": "different",
    "basis_zh": "A 的理由在原文是反問「何以報德？」：〔整理者推論〕德應留給有德於我者；朱注進一步說以德報怨會使怨德之報都失去公平（clm.an1436.b 的讀法）。B 的理由是天父對惡人好人一樣施予（連到第 48 節「如同你們的天父」才可讀為效法天父），以及只愛那愛你們的人不算過人。",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？",
      "side": "a"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;",
      "side": "b"
     }
    ]
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": false,
   "notes_zh": "張力的強弱取決於「直」與「愛」怎麼讀，見「換一種讀法會怎樣」。"
  },
  "summary": {
   "label": "tension",
   "status": "provisional",
   "candidates": [
    {
     "label": "insufficient_evidence",
     "basis_zh": "若認為「直」與「愛」的內容都未定義，無法建構可檢查的共同情境，相容性只能判為無法判定。",
     "source": "整理者",
     "dimensions": {
      "compatibility": "undetermined",
      "complementarity": "undetermined"
     }
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "有人提議「以德報怨」——用「德」（朱注：恩惠）回報令你生怨、傷害你的人，這樣好嗎？",
    "b_zh": "舊說「愛你的鄰人、恨你的仇敵」；那麼對仇敵和逼迫你的人，該持什麼態度？"
   },
   "shared_content": [],
   "surface_similarities": [
    {
     "statement_zh": "兩段都在回應一個先前的說法：「或曰」與「你們聽見有話說」。",
     "why_zh": "形式相似；孔子對提議提出反問，耶穌對舊說提出新的要求，方向不同。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "original",
       "quote": "或曰",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "Ἠκούσατε ὅτι ἐρρέθη",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "兩段都拿「對善待我的人怎樣回應」作對照：以德報德／愛那愛你們的人。",
     "why_zh": "孔子把以德報德當作應有的回應；耶穌把愛那愛你們的人當作稅吏也做得到的基本做法，沒有否定它，只說它不算過人。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "original",
       "quote": "以德報德",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "WEB 英譯第 44 節的 do good to those who hate you，字面很像「以德報怨」。",
     "why_zh": "SBLGNT 希臘文沒有這一句；本比較不採用。",
     "evidence": [
      {
       "segment_id": "matthew.05.43-48",
       "role": "translation",
       "quote": "do good to those who hate you",
       "side": "b"
      }
     ]
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "以「報」（回報）的框架回答：怨與德分開回報。",
     "b_zh": "以態度與行動回答：愛、為對方禱告；沒有「回報」的說法。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "original",
       "quote": "以直報怨",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "原文以反問「何以報德？」作答（〔整理者推論〕德應留給有德於我者）；朱注另說以德報怨使怨德之報都失去公平。",
     "b_zh": "第 45 節天父使日頭照惡人也照好人（連到第 48 節才可讀為效法天父；ὅτι 句承接哪一句，本段未定）；第 46–47 節反問只愛那愛你們的人不算過人。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "original",
       "quote": "何以報德？",
       "side": "a"
      },
      {
       "segment_id": "analects.14.36",
       "role": "commentary",
       "quote": "必如夫子之言，然後二者之報各得其所。",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς",
       "side": "b"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "premise",
     "a_zh": "回應應依對方的作為而有區別（以德報德）。",
     "b_zh": "只對善待我的人好，與稅吏、外邦人無異；愛不應以對方的作為為條件。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "original",
       "quote": "以德報德",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "worldview",
     "a_zh": "本章原文沒有訴諸神或來世。",
     "b_zh": "以「成為你們天上之父的兒子」連結（ὅπως 子句），並以天父作比較。",
     "evidence": [
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς",
       "side": "b"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "a",
     "reading_zh": "「直」讀為對等相稱的回報（整理者設想的讀法；Legge 譯為 justice，譯文本身沒有說明是否含對等回報）",
     "effect_zh": "張力最強。"
    },
    {
     "side": "a",
     "reading_zh": "「直」依朱熹讀為對所怨之人愛憎取捨一以至公無私，並且「怨有不讎」",
     "effect_zh": "減弱「以直報怨即報復」這一路的張力；但朱注同時把以德報怨判為「有意之私」，若「愛」含具體恩惠，這一路的張力不變。是否接近相容，要看「愛」的讀法。",
     "claim_id": "clm.an1436.b"
    },
    {
     "side": "b",
     "reading_zh": "「愛」包含具體的恩惠或善待（整理者推論：SBLGNT 本段沒有明說，可由第 45 節天父施予的類比推得）",
     "effect_zh": "愛仇敵接近孔子質疑的「以德報怨」，張力增強。"
    },
    {
     "side": "b",
     "reading_zh": "「愛」只是態度與禱告",
     "effect_zh": "較容易與「以直報怨」並行。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "孔子主張報復或敵視傷害自己的人。",
     "why_zh": "原文沒有定義「直」，朱注還說「怨有不讎」。"
    },
    {
     "statement_zh": "孔子明文禁止「以德報怨」。",
     "why_zh": "原文只有反問「何以報德？」；「不採以德報怨」是依反問的推論。"
    },
    {
     "statement_zh": "孔子質疑的「以德報怨」就是耶穌命令的「愛仇敵」。",
     "why_zh": "孔子以反問回應的是用德回報怨；SBLGNT 本段只說愛與禱告。兩者內容沒有對齊。"
    },
    {
     "statement_zh": "兩者矛盾。",
     "why_zh": "只在特定讀法下衝突；「直」與「愛」都有可以並存的讀法。"
    },
    {
     "statement_zh": "兩者都主張公正無私。",
     "why_zh": "「至公而無私」是朱熹的注，不是原文；天父普照是不分善惡的施予，與依公道分辨不同。"
    }
   ]
  },
  "rationale_zh": "兩邊回答同一個問題。若「愛仇敵」包括以具體恩惠回應敵意，孔子以反問質疑的「以德報怨」就接近耶穌要求的回應，兩者拉往不同方向；若「愛」只是態度與禱告、「直」只是不報私怨的公正，兩者可以並行。「直」與「愛」都沒有定義，所以是依讀法而定的張力，不是矛盾，也找不到兩邊都明說的共同規範內容。",
  "evidence": [
   {
    "segment_id": "analects.14.36",
    "role": "original",
    "quote": "何以報德？以直報怨，以德報德。",
    "side": "a"
   },
   {
    "segment_id": "matthew.05.43-48",
    "role": "original",
    "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς",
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
    "assessor": "claude-opus-5-5 (session default)",
    "type": "tension",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "tension",
    "confidence": "medium"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "tension",
    "confidence": "medium"
   }
  ],
  "verdict_type": "tension",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：tension×3；與整理者判斷一致 3/3",
  "note_zh": "盲評時馬太一側仍含 WEB 的異文（善待恨你們的人等），整理後已移除；判斷方向不受影響。（第二階段補註：盲評時馬太一側含 WEB 異文「善待恨你們的人」等，這可能強化張力判斷；整理後已移除，這次盲評對現行版本的參考價值有限。）"
 },
 "independent_checks_v2": [
  {
   "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
   "workflow_run_id": "wf_dd89edd8-0af",
   "date": "2026-11-17",
   "assessments": [
    {
     "assessor": "claude-opus-5-5",
     "agent_id": "a81b887bbe890710f",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "undetermined",
      "compatibility": "tension",
      "complementarity": "not_supported",
      "justification_relation": "different"
     },
     "derived_label": "tension",
     "summary_zh": "兩筆回答的是同一個問題：對傷害或敵視自己的人，應該怎樣回應。孔子以反問「何以報德？」主張回應怨與德要有分別（以直報怨、以德報德）；馬太 5:43-48 則以天父普照善惡為範，要求愛仇敵、為逼迫者禱告，並認為只愛愛我者並不足夠。兩邊在「回應要不要依對方的善惡而區分」上拉往相反方向，所以相容性判為張力，不判為矛盾。理由在於原文沒有定義「直」，ἀγαπάω 也不一定等於以恩惠回報；如果把直讀成公正對待、把愛讀成態度與禱告，兩者可以並存。規範重疊無法判定，沒有雙方都陳述的共同內容；理由不同，一邊是對等相稱，一邊是效法天父、超越對等。結論高度依賴怎麼讀「直」與「愛」。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "a68d1ed841deac65b",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "undetermined",
      "compatibility": "tension",
      "complementarity": "not_supported",
      "justification_relation": "different"
     },
     "derived_label": "tension",
     "summary_zh": "兩邊都在回答「怎樣回應傷害或敵視自己的人」，可比性可成立，但各自的框架不同：A 是「報」的對等回報，B 是愛與禱告。「直」與「愛」的內容原文都沒有定義，規範重疊無法判定，兩邊也沒有共同明說的要求。孔子明確否定「以德報怨」，而耶穌的「愛仇敵」在把愛讀成善待的讀法下正是這種做法，所以有條件的張力；在朱熹式的「直」加上「愛只是態度與禱告」的讀法下則可並行，因此不是矛盾。相容性不成立，故互補不成立。兩邊的理由不同：A 靠回報的衡平，B 靠效法天父。結論高度依賴「直」與「愛」如何解讀。依 derive_label 的順序，相容性為 tension 會導出 `tension`。但維度判斷有合理分歧（規範重疊與相容性），可考慮標為 contested。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：類型不變；重疊改為無法判定，張力依讀法而定。",
   "assessment": {
    "type": "tension",
    "rationale_zh": "兩段文字處理同一個問題：如何回應與自己有怨、敵對的人。《論語》裡，對「以德報怨，何如？」孔子反問「何以報德？」，接著說「以直報怨，以德報德」；〔整理者推論〕由此可知他不採以德報怨。馬太 5:44 則命令「愛你們的仇敵，為逼迫你們的人禱告」；〔整理者推論〕這比較接近孔子不採的那種回應，所以兩者拉往不同方向。但這不是邏輯矛盾，張力大小依詮釋而定。一、原文沒有定義「直」。朱熹注為「愛憎取捨，一以至公而無私」，又說「怨有不讎」：依朱熹的讀法，「直」不必然是報復，但朱注也沒有說一律不報（其中仍有「憎」與「捨」）。二、〔整理者推論〕馬太 5:43-48 只命令愛與禱告，沒有說明對傷害行為的具體外在處置（例如是否追究），也沒有明文說不報復。因此「愛仇敵」與「直」能相容到什麼程度，要看兩邊怎麼讀。",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "以德報怨，何如？"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "以直報怨，以德報德。"
     },
     {
      "interpretation_id": "int.an1436.zhuxi.zhi",
      "quote": "愛憎取捨，一以至公而無私，所謂直也。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然怨有不讎，而德無不報"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "二者之報各得其所"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους."
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "τί περισσὸν ποιεῖτε;"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "對有怨、敵對者的回應",
      "verdict_zh": "不同方向：以直報怨（原文未定義「直」）vs 愛仇敵、為逼迫者禱告"
     },
     {
      "dimension_zh": "回應是否必含報復",
      "verdict_zh": "依詮釋：兩側原文都沒有明說。朱熹讀法下「直」是愛憎取捨一以至公無私、「怨有不讎」，不必然是報復，但也沒說一律不報；馬太 5:43-48 沒有明文說不報復，〔整理者推論〕只能從「愛仇敵」推出不以惡相報。"
     },
     {
      "dimension_zh": "理由",
      "verdict_zh": "不同：論語以反問「何以報德？」回應以德報怨（朱熹引申為「二者之報各得其所」）；馬太說為了／以致於成為天父的兒子，因天父使日頭照惡人也照好人、降雨給義人也給不義的人，並反問只愛愛你們的人有什麼賞賜、只問候弟兄做了什麼過人的事（把這歸為「效法天父」要連第 48 節，見 clm.mt0548.a）。"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": false,
    "confidence": "medium",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "2026-11-17 第三輪修訂：刪去來源中沒有依據的「基督宗教各傳統有不同讀法」一句，改為只依經文說明；朱熹讀法由「不是報復」改為「不必然是報復」；維度二改名，並標出馬太一側「不報復」屬推論；維度三把論語原文與朱注分開，馬太一側改列經文明文理由，效法天父的歸類註明需連第 48 節；證據補入「何以報德？」、朱注與第 45–47 節原文。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.an1436.a",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "以直報怨，以德報德",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "用「直」回報怨，用「德」回報德。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.14.36",
     "role": "original",
     "quote": "以直報怨，以德報德。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "對「以德報怨」的提議，孔子先反問「何以報德？」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "或曰：「以德報怨，何如？」"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？"
     }
    ]
   },
   "kind": "rhetorical_question"
  },
  {
   "statement_zh": "〔整理者推論〕孔子以反問「何以報德？」回應「以德報怨」，隨即改說「以直報怨，以德報德」，可推知他不採用以德報怨，理由是德要用來回報德。",
   "support": {
    "status": "interpretive",
    "layer": "curator",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？以直報怨，以德報德。"
     }
    ]
   },
   "kind": "rhetorical_question"
  },
  {
   "statement_zh": "朱熹：若對所怨的人已經以德回報，那麼有恩於我的人又拿什麼回報？",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "發問者是不具名的「或」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.14.36",
     "role": "original",
     "quote": "或曰"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1436.b"
 ],
 "known_issues_zh": [
  "「怨」譯作 injury（傷害）依 Legge；「德」解為恩惠依朱注「德，謂恩惠也」；兩者都不屬原文層，本筆因此保留原字。",
  "〔整理者推論〕原文沒有定義「直」的內容。其意義依詮釋而定：Legge 譯為 justice，朱熹解為「愛憎取捨，一以至公而無私」（見 clm.an1436.b）。",
  "〔整理者推論〕原文沒有限定這兩句適用於什麼身分的人；scope 只記錄原文可見的「或曰」。",
  "朱注另說「然怨有不讎，而德無不報，則又未嘗不厚也」，即以直報怨不等於必定報復；又評或人之言「出於有意之私」。這屬朱熹的讀法，本筆以原文層為基礎，不併入，只在此註記；朱熹讀法另見 clm.an1436.b。Legge 的 justice 譯文本身沒有說到是否包含報復。",
  "朱熹指出「以德報怨」今見《老子》（int.an1436.zhuxi.laozi）。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.mt0543.a",
 "segment_ids": [
  "matthew.05.43-48"
 ],
 "tradition": "christianity",
 "claim_type": "action_obligation",
 "title_zh": "要愛仇敵，為逼迫你們的人禱告",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "要愛你們的仇敵，為逼迫你們的人禱告。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς"
    },
    {
     "segment_id": "matthew.05.43-48",
     "role": "translation",
     "quote": "love your enemies"
    }
   ],
   "note_zh": "WEB 第 44 節作「love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you」，比 SBLGNT 多出 bless those who curse you、do good to those who hate you 兩項，禱告對象也多了 mistreat you。SBLGNT 沒有這些，本筆以 SBLGNT 為準，不收；兩者為何不同，所提供的材料沒有說明。（中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "天父使日頭照惡人也照好人，降雨給義人也給不義的人。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους."
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
     }
    ],
    "note_zh": "statement_zh 本身是第 45 節 ὅτι 句的直述。標 interpretive 的是「把它歸為效法天父的理由」這層判斷：這要連到第 48 節「如同你們的天父」（ὡς ὁ πατὴρ ὑμῶν）才明確，故一併引第 48 節。ὅτι 句承接的是前面的 ὅπως 子句，還是第 44 節的命令，本筆不作取捨。"
   },
   "kind": "imitation_of_god"
  },
  {
   "statement_zh": "你們若愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;"
     }
    ]
   },
   "kind": "rhetorical_question"
  },
  {
   "statement_zh": "你們若只問候你們的弟兄，做了什麼過人的事？外邦人不也這樣做嗎？",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν;"
     }
    ],
    "note_zh": "WEB 第 47 節作 friends／what more do you do than others／tax collectors，和希臘文 ἀδελφοὺς（弟兄）／τί περισσὸν ποιεῖτε（做了什麼過人的事，沒有「比別人」）／ἐθνικοὶ（外邦人）不同，本筆依希臘文。"
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "（愛仇敵、為逼迫者禱告）為了／以致於成為你們天上之父的兒子。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"
     }
    ],
    "note_zh": "ὅπως 子句表目的還是結果，本筆不作取捨。direction 標 if_followed 只表示「成為兒子」接在遵行命令之後，不代表選了條件式讀法。γένησθε 是「成為」；υἱοί 是「兒子」，WEB 作 children。"
   },
   "outcome_type": "supernatural_status",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.43-48",
     "role": "original",
     "quote": "ἐγὼ δὲ λέγω ὑμῖν"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "受話者「你們」有一位在天上的父。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"
     }
    ],
    "note_zh": "原文作「父」（πατήρ），本段沒有出現「神」一詞。第 45 節日頭、降雨的內容已列在 justifications[0]，這裡不重複。"
   },
   "kind": "theological"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "第 48 節（要完全）另立為 clm.mt0548.a；兩筆屬同一段論證。本筆 justifications[0] 引第 48 節只為支撐「效法天父」的歸類。"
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

### analects.14.36/original
或曰：「以德報怨，何如？」子曰：「何以報德？以直報怨，以德報德。」

### analects.14.36/translation
Chapter XXXVI. 1. Some one said, "What do you say concerning the principle that injury should be recompensed with kindness?" 2. The Master said, "With what then will you recompense kindness? 3. "Recompense injury with justice, and recompense kindness with kindness."

### analects.14.36/commentary
或人所稱，今見老子書。德，謂恩惠也。
言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。或人之言，可謂厚矣。然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。必如夫子之言，然後二者之報各得其所。然怨有不讎，而德無不報，則又未嘗不厚也。此章之言，明白簡約，而其指意曲折反覆。如造化之簡易易知，而微妙無窮，學者所宜詳玩也。

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "reading.interpretive_variation[0]（side a，reading_zh「「直」依 Legge 讀為 justice，且含對等的回報」，claim_id clm.an1436.a）",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "Legge 譯文只有「Recompense injury with justice」，沒有「對等的回報」這層意思。Claim A 的 known_issues 也明說「Legge 的 justice 譯文本身沒有說到是否包含報復」。把「含對等的回報」記在 Legge 名下，是把整理者的延伸讀法說成譯者的讀法；而且「張力最強」的結論正是建立在這個附加內容上。另外，claim_id 指向 clm.an1436.a，但這筆主張以原文層為基礎、沒有採用 Legge 讀法，掛在它名下並不恰當。",
  "suggested_fix_zh": "改成「「直」讀為對等相稱的回報（整理者讀法；Legge 譯 justice，但譯文沒有說明是否包含對等回報）」，並拿掉 claim_id，或註明這不是 clm.an1436.a 本身的讀法。"
 },
 {
  "reviewer": "opus",
  "where": "question_zh「孔子拒絕「以德報怨」」；reading.cannot_claim[1].why_zh「孔子否定的是用恩惠回報怨」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "原文中孔子只是反問「何以報德？」，接著說「以直報怨，以德報德」，沒有直接說不可以德報怨。Claim A 已經把「不採用以德報怨」標為〔整理者推論〕（status interpretive、layer curator）。比較紀錄的標題和 cannot_claim 卻把「拒絕／否定」寫成既定事實；讀者最先看到的就是標題。",
  "suggested_fix_zh": "標題改為「孔子對「以德報怨」反問「何以報德？」，耶穌要人「愛仇敵」——兩者衝突嗎？」，或保留「拒絕」並加註「（整理者依反問推論）」。cannot_claim 的 why_zh 改為「孔子以反問回應的是以德報怨……」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.side_questions.a_zh「用恩惠回報對你有怨的人」；cannot_claim[1].why_zh「用恩惠回報怨」；surface_similarities[1]「對善待我的人怎樣回應」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "把「德」解為「恩惠」出自朱注（「德，謂恩惠也」）。Claim A 的 known_issues 明說這不屬原文層，所以「本筆因此保留原字」。比較紀錄在讀者看的內容裡直接寫「恩惠」「善待我的人」，等於把注解義當成原文義，和 claim A 的處理方式不一致。",
  "suggested_fix_zh": "保留原字「德」，或寫成「用德（朱注：恩惠）回報……」，讓讀者看出這是注解層的意思。"
 },
 {
  "reviewer": "opus",
  "where": "reading.side_questions.a_zh「對你有怨的人」；shared_question_zh「與自己有怨……的人」",
  "problem_type": "mistranslation",
  "severity": "medium",
  "explanation_zh": "「以德報怨」的「怨」，Legge 譯為 injury（我所受的傷害）；朱注作「於其所怨」，指我所怨的人，也就是傷害我、讓我生怨的人。「對你有怨的人」意思是「怨恨你的人」，方向剛好反過來。shared_question_zh 的「與自己有怨」也有歧義。此外，把「怨」與 ἐχθρός（仇敵）、διώκοντες（逼迫者）視為同一對象，紀錄裡也沒有說明依據。",
  "suggested_fix_zh": "a_zh 改為「有人提議「以德報怨」——用德回報令你生怨（傷害你）的人，這樣好嗎？」。shared_question_zh 改為「對傷害自己、與自己敵對甚至逼迫自己的人，應該怎樣回應？」，並在 comparability basis 裡說明「怨」（所怨者／所受傷害）與「仇敵、逼迫者」是怎樣對齊的。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.justification_relation.basis_zh 與 evidence（commentary「怨德之報皆不得其平也」）；differences[1]（justification）a_zh",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "這筆比較的 A 是 clm.an1436.a，它以原文層為基礎，明說朱熹讀法「不併入」，另立為 clm.an1436.b。可是理由關係的依據和 differences 都用朱注「各得其平」「各得其所」來代表 A 的理由。Claim A 自己記錄的理由是原文的反問「何以報德？」，以及整理者推論「德要用來回報德」。這裡把 b 的讀法併進了 a。結果值 different 大概仍然成立，但依據的層次錯了。",
  "suggested_fix_zh": "A 側理由改用原文：「以反問『何以報德？』表示德應留給有德於我者（整理者推論）」，evidence 改引 original「何以報德？」。朱注「各得其平」可以另外作為補充，或放進 interpretive_variation，並標明出自 clm.an1436.b。"
 },
 {
  "reviewer": "opus",
  "where": "reading.interpretive_variation[2]（side b，「「愛」包含具體的善待（WEB 版本有 do good to those who hate you，但 SBLGNT 沒有）」）；dimensions.normative_overlap.basis_zh「本段沒有說這個愛包不包括具體的善待」",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "紀錄在 surface_similarities[2] 和 claim B 中都說不採用 WEB 異文，這裡卻拿 WEB 當作「愛包含善待」讀法的依據，前後不一致。另一方面，SBLGNT 第 45 節本身用天父讓日頭照惡人、降雨給不義的人來說明，紀錄在相容性 basis 和 cannot_claim[3] 中也稱之為「施予」。也就是說，希臘文本身就有支持「愛包括具體善待」的材料，但 normative_overlap 和 interpretive_variation 都沒有提到。結果「愛只是態度與禱告」這個讀法顯得比實際上更站得住，張力讀法則被說成只有 WEB 支持。",
  "suggested_fix_zh": "interpretive_variation[2] 的依據改為 SBLGNT 第 45 節「天父對惡人善人都施予」的類比（整理者推論），刪掉或降級 WEB 的括號說明。normative_overlap 的 basis 改為「本段沒有明說愛的具體內容，但第 45 節以天父施予為類比」。interpretive_variation[3] 也要說明「只是態度與禱告」這個讀法怎樣處理第 45 節。"
 },
 {
  "reviewer": "opus",
  "where": "independent_check.note_zh「盲評時馬太一側仍含 WEB 的異文（善待恨你們的人等），整理後已移除；判斷方向不受影響。」",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "第一版盲評者看到的是「do good to those who hate you」，這句幾乎就是「以德報怨」的字面對應，正是最能支持張力的材料。這種情況下的 3/3 一致，不能拿來證明移除異文後判斷不變。「判斷方向不受影響」沒有根據，還會讓讀者高估一致率的說服力。",
  "suggested_fix_zh": "改為「盲評時馬太一側含 WEB 異文（善待恨你們的人等），這可能強化張力判斷；整理後已移除，這次盲評結果對現行版本的參考價值有限。」"
 },
 {
  "reviewer": "opus",
  "where": "reading.surface_similarities[1].why_zh「孔子把它當成應有的規範，耶穌把它當成不足以稱道的基準，評價相反」",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "第 46 節只問「有什麼賞賜？稅吏不也這樣做嗎？」，意思是這樣做不夠、不過人，並沒有說愛那愛你的人是錯的。「評價相反」容易讓讀者以為耶穌否定互惠之愛。另外，「以德報德」在孔子那裡是正面答案的一部分，不是拿來對照的例子，說兩邊都在「作對照」並不精確。",
  "suggested_fix_zh": "改為「孔子把它列為應有的規範，耶穌則認為它只是人人都做到的，不足以稱道；兩邊都不否定它，但在它是否足夠上看法不同。」"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.compatibility.basis_zh「以天父不分善惡地施予為範」；differences[1].b_zh「效法天父」；justification_relation.basis_zh",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "Claim B 把「效法天父」這個歸類標為 interpretive，說要連到第 48 節的 ὡς ὁ πατὴρ 才明確；第一版的評估也特別註明了這一點。現行紀錄直接寫「為範」「效法天父」，證據只引第 45、46 節，把這個歸類的推論性質拿掉了。",
  "suggested_fix_zh": "在這幾處加註「（歸為效法天父，需連第 48 節，見 clm.mt0548.a）」，或在 evidence 補上第 48 節原文。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[2].b_zh「愛不應以對方的作為為條件」",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "原文說的是要愛仇敵，以及只愛愛你的人沒有賞賜。「愛不應以對方的作為為條件」是整理者歸納出來的一般原則，但沒有標成推論。",
  "suggested_fix_zh": "前面加〔整理者推論〕，或改寫成貼近原文的說法：「要愛仇敵；只愛愛自己的人，與稅吏無異（第 46 節）。」"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[3]（worldview）a_zh「原文沒有訴諸神或來世」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "這樣對照會讓讀者以為 B 訴諸了神或來世。可是 claim B 註明本段沒有出現「神」字，只有「天上的父」；第 46 節的 μισθός（賞賜）也沒有說是來世的。",
  "suggested_fix_zh": "a_zh 改為「原文沒有訴諸天或超越者作為標準」，或直接寫成「原文沒有超越人際的參照」，避免暗示 B 談到來世。"
 },
 {
  "reviewer": "opus",
  "where": "summary（status provisional、candidates 只列 insufficient_evidence，其 dimensions 寫 complementarity: undetermined）",
  "problem_type": "definition_misapplied",
  "severity": "low",
  "explanation_zh": "（1）候選中把 complementarity 寫成 undetermined，但依定義，相容性不是 compatible 時條件 (2) 就不成立，應該是 not_supported。undetermined 只用於條件 (3)、(4) 無法確認的情況。（2）相容性的 alternatives 裡另有 compatible，依推導規則（重疊 undetermined）也會得到 insufficient_evidence，候選說明只提到 undetermined 這一條路徑。（3）第 4 節說，有不只一種合理的維度判斷時應標 contested；紀錄把替代值列為合理讀法卻用 provisional，又沒有說明為什麼不算 contested。張力定義本身已經容許「有些讀法下可並存」，所以 provisional 說得通，但應該把這個理由寫出來。",
  "suggested_fix_zh": "候選的 complementarity 改為 not_supported。候選 basis 補上「若相容性判為 compatible，因重疊 undetermined，同樣推導為 insufficient_evidence」。在 summary 或 rationale 中說明：張力的定義已經涵蓋讀法依賴，因此 compatible 這個替代值只反映定義上的重疊，不足以改標 contested。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.comparability.evidence（side b 引第 43 節舊說）",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "same_question 的必要條件是問題要「在兩邊的原則或其明示的範圍中」有文字依據。B 側引的是第 43 節耶穌所引用的舊說，不是 B 的原則。",
  "suggested_fix_zh": "B 側證據改引第 44 節 ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς，第 43 節可以作為補充。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[0]（side a，clm.an1436.a）",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "該項寫「『直』依 Legge 讀為 justice，且含對等的回報」，並判定「張力最強」。Legge 的譯文只是 \"Recompense injury with justice\"，沒有說 justice 含「對等的回報」。clm.an1436.a 的 known_issues 也明說「Legge 的 justice 譯文本身沒有說到是否包含報復」。「含對等的回報」是整理者自己加的讀法，卻掛在 Legge 名下，又掛上 claim_id clm.an1436.a。該 claim 的 basis 是 primary_text，本身不含這個讀法。這也和同一份記錄的 cannot_claim 第 1 項（原文沒有定義「直」）互相牽扯。",
  "suggested_fix_zh": "改成「『直』依 Legge 譯為 justice（公正），內容未定」。若要保留「含對等回報」的強讀法，須標明是整理者假設的讀法，並從 claim_id 中移除，不能歸給 Legge。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.normative_overlap.alternatives[0..1]、compatibility.alternatives[0..1]、summary.candidates[0] 的 source:「盲評（wf_dd89edd8-0af）」",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "independent_checks_v2 記錄的兩位評估者，重疊都判 undetermined，相容性都判 tension，derived_label 都是 tension。兩人的摘要都沒有提出 overlap=none、overlap=partial（朱熹合成）或 compatibility=undetermined 這些備選值。Opus 那位只說到「直讀成公正、愛讀成態度與禱告則可並存」。Sonnet 那位只說「維度判斷有合理分歧」。因此這些 alternatives 和候選標籤 insufficient_evidence 標為盲評所提，在檔案內找不到對應。讀者會以為有獨立評估者支持這些備選。",
  "suggested_fix_zh": "依實際來源改標（整理者／修訂代理），或只保留盲評摘要裡確有的說法，即「相容」這一項。也可以在記錄中補上這些備選是由哪次評估產生的。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.compatibility.basis_zh、rationale_zh（「愛仇敵包括以善意回應敵意」）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "張力要成立，靠的是 B 的「愛」包含具體的善待或恩惠，這才接近朱注所說的「德＝恩惠」，也就是孔子不採的「以德報怨」。但這兩處寫成「以善意回應敵意」，「善意」可以只是態度。而記錄自己的相容備選與 interpretive_variation 最後一項，正是把「愛」讀成態度與禱告，並認為可與「以直報怨」並行。同一個「善意」一詞既當張力的條件，又當相容的條件，普通讀者容易看不出差別。",
  "suggested_fix_zh": "把條件改寫成「愛仇敵包括具體的恩惠或善待（相當於朱注的『德』）」，並與「愛只是態度與禱告」明確對照。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[2]（side b，「愛」包含具體的善待）及 compatibility.basis_zh",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "支撐「愛包含具體善待」這個讀法的理由，是 WEB 才有的 do good to those who hate you。但同一份記錄在 surface_similarities 第 3 項與 claim B 的 note 都說這句 SBLGNT 沒有、本比較不採用。這樣就用了自己宣告不採的異文，來撐張力最強的一個讀法。張力證據欄引的是第 45 節日頭降雨，它只顯示天父施予惡人，沒有顯示「愛」的內容包含善待。B 側兩個詮釋變異都沒有 claim_id，也沒有任何傳統或詮釋者來源，這是整理者設想的讀法，卻沒有標出。",
  "suggested_fix_zh": "說明這個讀法在 SBLGNT 內只能依第 45 至 47 節的施予與「不只問候弟兄」等句推得（若確實採此路），不要以 WEB 異文為依據。同時標明這是整理者設想的讀法，不是某一傳統的讀法。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[1]（以德報德／愛愛你們的人）的 why_zh",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "why_zh 寫「孔子把它當成應有的規範，耶穌把它當成不足以稱道的基準，評價相反」。馬太第 46 節的修辭問句只說「愛愛你們的人」稅吏也做，並沒有否定或禁止這種做法，只是說它不算過人。孔子說「必以德報德」是規範，耶穌說的是「不夠」。兩者不是評價相反。這會讓讀者以為馬太反對互惠。另外，「以德報德」是報答恩惠，「愛愛你的人」是愛的互應，兩者只是粗略相似。第 1 項的「回應的方向卻相反」同樣含糊：兩段都是在否定前面的說法。",
  "suggested_fix_zh": "改為「孔子把以德報德當作應有的回應；耶穌把『愛愛你們的人』當作最低的、不足以稱道的標準，沒有否定它。兩者說法的重點不同。」第 1 項的 why_zh 也應說明方向指的是什麼。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[1]（朱熹讀法）的 effect_zh：「張力減弱，可能接近相容」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "朱注也明說：或人以德報怨「出於有意之私」，且「怨德之報皆不得其平」。這一點記錄自己在 justification_relation 與 differences 中都有引用。朱熹讀法只會減弱「以直報怨＝報復」這一路的張力。孔子否定以德報怨的那一路，在朱注下反而更明確。只有再搭配「愛只是態度與禱告」，才會變成接近相容。該項把減弱歸給「直」的讀法本身，沒有交代這一限定，也沒有交代朱熹同時加強了另一路。",
  "suggested_fix_zh": "改成「減弱『以直報怨即報復』這一路的張力；但朱注同時把以德報怨判為『有意之私』，若『愛』含具體恩惠，這一路的張力不變。是否接近相容，要看『愛』的讀法。」"
 },
 {
  "reviewer": "sonnet",
  "where": "differences[1]（justification）b_zh、justification_relation.basis_zh、compatibility.basis_zh、differences[3] b_zh（「以天上的父為標準」）",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "這些地方把第 45 節日頭降雨直接寫成「效法天父」的理由或「以天父為標準」，證據只引第 45 節（或僅 υἱοί）。claim B 的 justifications[0].note_zh 明說，把它歸為效法天父的理由，要連到第 48 節 ὡς ὁ πατὴρ 才明確。ὅτι 句承接 ὅπως 子句還是第 44 節命令，本筆「不作取捨」。因此比較記錄這裡比 claim 本身更肯定。證據欄也缺第 48 節。",
  "suggested_fix_zh": "在這些句子加上限定（例如「依第 45 節連同第 48 節，天父不分善惡施予被當作可效法的範例」），並補引第 48 節原文。ὅτι 的承接關係未定，也應註明。"
 },
 {
  "reviewer": "sonnet",
  "where": "compatibility.basis_zh「孔子不採的回應」、differences 與 cannot_claim[1]「孔子否定的是用恩惠回報怨」、question_zh「孔子拒絕」",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "原文只有反問「何以報德？」與「以直報怨，以德報德」。claim A 的第二條 justification 明標〔整理者推論〕：由此「可推知他不採用以德報怨」。比較記錄卻多處把「孔子否定／不採」寫成已明說，張力定義裡的「被一方明確否定」也依賴這一點。這是合理推論，但層次要標出。",
  "suggested_fix_zh": "在 compatibility.basis_zh 與 cannot_claim 處加註〔整理者推論〕或改寫成「孔子以反問回應以德報怨、改說以直報怨，可推知他不採」。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates 與 dimensions 的 contested 標記",
  "problem_type": "missing_member",
  "severity": "low",
  "explanation_zh": "候選 insufficient_evidence 的 basis 只提到「直」與「愛」內容未定義導致相容性無法判定這一條路。但記錄自己的 compatible 備選，搭配重疊 none 或 undetermined 與互補 not_supported，依 derive_label 第 9 條同樣得 insufficient_evidence，這一條沒有寫出。候選的 dimensions 把互補寫成 undetermined，但互補維度本身是 not_supported，定義中 undetermined 是留給條件 (3)(4) 無法確認的情況，這裡寫法與主判斷不一致。另外，重疊維度已列出 none 和 partial 兩個備選，相容性也列出兩個備選，但兩者都沒有依 §4 標成 contested。以結構上說這是被允許的，因為 compat 選 tension 後標籤不變，但記錄沒有說明為什麼不標。",
  "suggested_fix_zh": "補寫 compatible 備選也導出 insufficient_evidence，並修正候選中互補的值，或說明為何此處是 undetermined。簡短說明這些備選為何不使 summary 變成 contested，例如標籤由相容性決定且最強的備選仍是 tension。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[0]（form）b_zh：「沒有『回報』的說法」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "馬太同段第 46 節有 μισθός（賞賜、報酬），記錄本身在 justification_relation 把它譯為「賞賜」，所以「沒有回報的說法」對整段並不精確。該項實際想說的是：對仇敵的回應沒有用「以 X 報 Y」的框架。",
  "suggested_fix_zh": "改為「對仇敵的回應不以『回報』為框架（愛、禱告）；『賞賜』一詞出現在第 46 節，是另一層問題」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.side_questions.a_zh 與 shared_question_zh（「對你有怨的人」「與自己有怨」）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「對你有怨的人」字面像是「對你懷有怨恨的人」。朱注是「於其所怨者」，指我所怨的對象，Legge 作 injury，指我所受的傷害。方向相反，普通讀者可能誤解。shared_question 把 A 的「怨」和 B 的「敵視、逼迫」合成同一個問題，A 原文並無「敵視」。comparability 的 B 側引文又是舊說第 43 節，不是第 44 節的原則本身。「怨」＝「仇敵、逼迫者」是個概念對齊，記錄自己的 known_issues 說「怨」譯 injury 不屬原文層。",
  "suggested_fix_zh": "side_questions 改為「對傷害或怨恨你所怨的人」之類不含方向歧義的寫法，並把 B 側可比性引文換成第 44 節。在 basis 註明「怨」與「仇敵」只在『被視為傷害或敵對的對象』這一層才相當。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.complementarity.basis_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「相容性不是『可以同時遵行』，互補不成立」這句話容易誤讀。按定義，張力仍是「不是在所有讀法下都衝突」，等於有些讀法下可以同時遵行。互補不成立的實際理由是條件 (2) 要求相容性為 compatible，而這裡是 tension。",
  "suggested_fix_zh": "改寫為「互補須相容性為 compatible；本筆為 tension，條件 (2) 不成立，所以 not_supported」。"
 }
]
```
