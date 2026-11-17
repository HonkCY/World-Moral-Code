# Content review: comparison rel.ren-agape

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.ren-agape",
 "a": "clm.m2a6.a",
 "b": "clm.mt0543.a",
 "question_zh": "孟子的「擴充惻隱之心（仁之端）」與耶穌的「要愛仇敵」可以對齊嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": null,
  "dimensions": {
   "comparability": {
    "value": "thematic_only",
    "basis_zh": "孟子 2A6 的原則句說：凡有四端的人，知道把它們擴充起來會怎樣；馬太 5:44 回答對仇敵與逼迫者該持什麼態度。就兩段現有的原則句看，沒有一方回答另一方的問題，2A6 也沒有提到仇敵或敵對者。把兩者連起來的「仁與愛能推多遠」是整理者的抽象；比較題目只取四端中的惻隱，本身也是整理者的切割。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "若依 Legge 把「足以保四海」譯成 love and protect all within the four seas，並讀成擴充後的仁及於所有人，愛仇敵可以視為其中一個特例；但這要把後果句提升為原則，且「愛」只出自英譯，原文作「保」。",
      "source": "盲評兩位（wf_dd89edd8-0af）都提及為最可辯護的另一讀法，但都未採用"
     },
     {
      "value": "undetermined",
      "basis_zh": "惻隱、仁之端與 ἀγάπη 的概念對齊在材料中沒有依據；若認為因此無法判斷兩邊在回答什麼問題，應判無法判定。",
      "source": "第一版整理者判斷"
     }
    ],
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "凡有四端於我者，知皆擴而充之矣",
      "side": "a"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν",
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
   "notes_zh": "採 Legge 對後果句的讀法時可比性可能提高；認為概念無法對齊時應判無法判定。這裡採原則句本身已可讀出的問題，不必先解決概念對齊。"
  },
  "summary": {
   "label": "thematic_only",
   "status": "provisional",
   "candidates": [
    {
     "label": "insufficient_evidence",
     "basis_zh": "第一版最終判斷：只靠 2A6 與馬太 5:43–48，無法確認擴充是否及於仇敵，所以相容與互補都無法確認，也界定不了惻隱與 ἀγάπη 的對應。這裡把它映射為「可比性無法判定」，是整理者的重建。",
     "source": "第一版整理者判斷",
     "dimensions": {
      "comparability": "undetermined"
     },
     "historical": true
    },
    {
     "label": "complementary",
     "basis_zh": "第一版三位盲評只給了「互補」這個類型，沒有逐維度判斷；這裡的維度值是整理者的機械映射。第二版兩位盲評都判只有主題相近，沒有人採用互補。",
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
    "a_zh": "人人都有惻隱、羞惡、辭讓、是非四端；知道把它們擴充起來，會怎樣？",
    "b_zh": "舊說「愛鄰人、恨仇敵」；那麼對仇敵和逼迫你的人呢？"
   },
   "shared_content": [],
   "surface_similarities": [
    {
     "statement_zh": "Legge 把「足以保四海」譯為 love and protect all within the four seas，出現了 love。",
     "why_zh": "原文是「保」，而且是擴充的後果句，不是原則；不能據此說孟子在談愛所有人。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "translation",
       "quote": "they will suffice to love and protect all within the four seas",
       "side": "a"
      }
     ]
    },
    {
     "statement_zh": "兩段都有普遍性的說法：擴充則「足以保四海」；天父使日頭照惡人也照好人。",
     "why_zh": "一個是擴充後的政治後果，一個是天父不分善惡施予的類比，不是同一種普遍性。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "苟能充之，足以保四海",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς",
       "side": "b"
      }
     ]
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "陳述或條件句：凡有四端者，知皆擴而充之，則若火始然、泉始達（勸勉讀法來自 Legge 的祈使譯法與朱注）。",
     "b_zh": "命令：愛仇敵、為逼迫者禱告。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "知皆擴而充之矣",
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
     "aspect": "addressee",
     "a_zh": "凡有四端於我者。",
     "b_zh": "第二人稱「你們」；本段未界定身分。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "凡有四端於我者",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ἐγὼ δὲ λέγω ὑμῖν",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "scope",
     "a_zh": "原則句沒有指明擴充及於何人；例子是陌生孺子將入於井，後果句說「足以保四海」「不足以事父母」。2A6 沒有說擴充是否及於仇敵。",
     "b_zh": "明指仇敵與逼迫者。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "今人乍見孺子將入於井",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "τοὺς ἐχθροὺς ὑμῶν",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "人皆有不忍人之心；人有四端，如同有四體。",
     "b_zh": "天父使日頭照惡人也照好人（連到第 48 節才可讀為效法天父，屬詮釋）；另以稅吏的反問說明只愛那愛你們的人不算過人。",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "人之有是四端也，猶其有四體也。",
       "side": "a"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "βρέχει ἐπὶ δικαίους καὶ ἀδίκους",
       "side": "b"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;",
       "side": "b"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "a",
     "reading_zh": "依 Legge 把「足以保四海」讀成擴充後的仁及於所有人",
     "effect_zh": "可比性可能提高為相關問題；這裡不採，因為那是後果句，且原文是「保」不是「愛」。"
    },
    {
     "side": null,
     "reading_zh": "惻隱、仁之端與 ἀγάπη 能否對齊",
     "effect_zh": "若認為無法對齊，可比性應判為無法判定（第一版的判斷）。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "孟子的「仁」就是耶穌的「愛」（agape）。",
     "why_zh": "兩段文本中沒有任何一句把仁、惻隱與愛連在一起。"
    },
    {
     "statement_zh": "孟子要人愛仇敵，或耶穌在談人性中的善端。",
     "why_zh": "孟子 2A6 沒有提到仇敵；馬太 5:43–48 沒有談人性的發端。"
    },
    {
     "statement_zh": "兩者互補：一個給動機、一個給對象。",
     "why_zh": "這需要改寫其中一方，原文沒有這種分工。"
    }
   ]
  },
  "rationale_zh": "孟子 2A6 談擴充自身的四端，馬太 5:44 談對仇敵的態度；就現有的原則句看，兩段回答不同的問題，連結它們的「仁與愛的擴展」是整理者的抽象。若依 Legge 把後果句讀成仁及於所有人，或認為概念無法對齊，結論會不同（見讀法）；這裡採原則句本身可讀出的問題。",
  "evidence": [
   {
    "segment_id": "mencius.2A.06",
    "role": "original",
    "quote": "凡有四端於我者，知皆擴而充之矣",
    "side": "a"
   },
   {
    "segment_id": "matthew.05.43-48",
    "role": "original",
    "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν",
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
  "note_zh": "分歧：盲評一致判互補，整理者判無法判定（認為「仁」與「愛」的概念對齊需要本輪語料之外的段落）。何時應該說「無法判定」而不是給出關係，是待使用者決定的比較標準。"
 },
 "independent_checks_v2": [
  {
   "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
   "workflow_run_id": "wf_dd89edd8-0af",
   "date": "2026-11-17",
   "assessments": [
    {
     "assessor": "claude-opus-5-5",
     "agent_id": "aa0271dfc2e9ca25b",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "只有主題相近（thematic_only）。孟子 2A.06 的原則是擴充自身四端，句末「矣」本身可讀成陳述或條件句，沒有談對象範圍，也沒有提到仇敵。馬太 5:44 則要求愛仇敵、為逼迫者禱告，回答的是怎樣對待仇敵。兩者只能在「仁與愛的擴展」這類整理者的抽象主題上相連，因此其餘維度不適用。理由也明顯不同：A 以人性四端為據，B 以效法天父及賞賜、過人的修辭問句為據。若採 Legge「love and protect all within the four seas」的讀法，可以主張 related_question，但仍找不到雙方都有引文支持的共同規範內容。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "af9944490b9dac6a4",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "兩筆主張只有「仁／愛的範圍」這個由整理者抽象出來的寬主題相近，沒有回答同一個問題，也沒有一方明文包含或預設另一方的問題。A 問的是人身上已有的四端應不應該擴而充之（對象是自己的內在傾向，理由是人性構成），B 問的是對仇敵和逼迫者該怎麼做（愛與禱告，理由是效法天父與超越稅吏）。A 全章沒有出現仇敵，B 全段沒有談內在端緒的培養。因此可比性判為 thematic_only，其餘維度不適用，依推導規則標籤為 thematic_only。最可辯護的另一讀法是把「足以保四海」讀成沒有對象限制，使它成為 related_question，但這需要補入原文沒有的「包含敵人」，即使如此也不能直接得出 partial_overlap 或 complementary，頂多是 contested。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：只有主題相近；「無法判定」一詞拆分後，原理由屬次一層問題。",
   "assessment": {
    "type": "undetermined",
    "rationale_zh": "無法判定。〔整理者註〕類型由專案負責人決定，本輪不改；三位盲評都判互補，整理者認為「互補，但相容性未確認」也有合理辯護空間。兩者怎麼取捨，取決於「何時應判無法判定」這條比較標準，仍待使用者決定。\n比較範圍：主張 A 的原則是「凡有四端於我者，知皆擴而充之矣」，擴充的是四端整體；問題只取惻隱（仁之端）一端，這是整理者的選取。問題稱「耶穌的」，但本段只寫「ἐγὼ δὲ λέγω ὑμῖν」，說話者是誰來自段外的福音書上下文。\n能比較的部分：（1）範圍：2A6 以乍見孺子將入於井為例，說擴充後「足以保四海」，沒有提到仇敵；馬太第 44 節明確要求愛仇敵、為逼迫者禱告，第 46–47 節又以稅吏、外邦人反問：只愛愛你們的人有什麼賞賜？只問候弟兄有什麼過人之處？（2）根據：孟子明文訴諸「人皆有不忍人之心」，有四端「猶其有四體」；馬太第 45 節的理由是成為天父的兒子、天父讓日頭照惡人也照好人。讀成「效法天父」要連到第 48 節，屬詮釋（主張 B 也標為 interpretive）。（3）語氣：A 的原句是陳述或條件句，勸勉的讀法來自 Legge 的祈使譯法與朱注（見主張 A 的 note）；B 的 ἀγαπᾶτε 是明文命令。\n為何不判互補：互補要求兩者側重不同、彼此相容。〔整理者推論〕兩段文本沒有衝突，但 2A6 的擴充是否推及仇敵與逼迫者，原文沒有說，而這正是馬太的重點。所以只靠這兩段，無法確認兩者相容，也界定不了惻隱之心（仁之端）與 ἀγάπη 的概念對應。孟子其他段落可能影響這個判斷，但不在本輪語料內，本紀錄不以它們為依據。\n信心標 low：範圍、根據、語氣的差異都有文本支持；low 針對的是「判無法判定而不判互補」這個類型選擇。",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "凡有四端於我者，知皆擴而充之矣"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "惻隱之心，仁之端也"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "今人乍見孺子將入於井，皆有怵惕惻隱之心。"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "苟能充之，足以保四海"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人皆有不忍人之心"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人之有是四端也，猶其有四體也。"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς"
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
      "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "比較對象的選取",
      "verdict_zh": "整理者選取：A 的原則是擴充四端整體，本比較只取惻隱（仁之端）一端"
     },
     {
      "dimension_zh": "對象範圍",
      "verdict_zh": "不同：2A6 以孺子入井為例，擴充至「保四海」，未提仇敵；馬太明確要求及於仇敵與逼迫者，並指出只愛愛你們的人不算過人"
     },
     {
      "dimension_zh": "根據",
      "verdict_zh": "不同：孟子明言人皆有不忍人之心、四端如四體；馬太第 45 節以成為天父的兒子、天父不分善惡普降日雨為理由（讀成效法天父要連到第 48 節，屬詮釋），第 46–47 節另以超越互惠的反問支撐"
     },
     {
      "dimension_zh": "規範語氣",
      "verdict_zh": "不同：A 原句是陳述／條件句，勸勉讀法來自 Legge 譯法與朱注；B 的 ἀγαπᾶτε 是明文命令"
     },
     {
      "dimension_zh": "概念對齊",
      "verdict_zh": "無法判定：只靠 2A6 與太 5:43-48，界定不了惻隱之心（仁之端）與 ἀγάπη 的對應"
     },
     {
      "dimension_zh": "相容性",
      "verdict_zh": "無法確認：文本沒有衝突，但 2A6 的擴充是否推及仇敵，原文未說（整理者推論）"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": true,
    "confidence": "low",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "第三輪修訂（2026-11-17）：類型維持無法判定（專案負責人鎖定）。刪除對「原始構想文件」與本輪語料外孟子段落的訴求，改以兩段現有文本說明為何無法確認相容；註明只取惻隱一端是整理者的選取、「耶穌」的歸屬來自段外上下文；「效法天父」改標為詮釋；新增規範語氣、相容性維度；證據改引原文並補上各維度的依據；信心由 high 降為 low，並加註互補也有合理辯護空間。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.m2a6.a",
 "segment_ids": [
  "mencius.2A.06"
 ],
 "tradition": "confucianism",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "擴充四端",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "凡是自身有四端的人，知道把它們全都擴而充之，就會像火剛燃起、泉剛湧出。",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。"
    }
   ],
   "note_zh": "原句句末「矣」是陳述語氣，也可讀成條件句（知擴充，則若火始然）。「應當擴充」的勸勉語氣來自 Legge 的祈使譯法（let them know to give them all their development and completion）、朱注「學者於此，反求默識而擴充之」，以及下文的後果句，不是原句字面。朱注：「知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣」；「日新又新」的引申不在原文。"
  }
 },
 "justifications": [
  {
   "statement_zh": "孺子將入於井：人人都會生出怵惕惻隱之心，而且不是為了結交孩子的父母、博取鄉黨朋友的稱譽，也不是因為厭惡那個「聲」——所以說人人都有不忍人之心。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "今人乍見孺子將入於井，皆有怵惕惻隱之心。"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "所以謂人皆有不忍人之心者"
     }
    ],
    "note_zh": "「聲」，朱注：「聲，名也」；Legge 作 the reputation of having been unmoved by such a thing（被認為無動於衷的名聲）。本筆保留原字。把這個例子歸為「思想實驗」是整理者的分類。"
   },
   "kind": "thought_experiment"
  },
  {
   "statement_zh": "人有四端，如同有四肢。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人之有是四端也，猶其有四體也。"
     }
    ]
   },
   "kind": "analogy"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "能擴充四端，就足以安保四海。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "苟能充之，足以保四海"
     }
    ],
    "note_zh": "「保」，Legge 作 love and protect all within the four seas；朱注：「四海雖遠，亦吾度內，無難保者」。"
   },
   "outcome_type": "social_political",
   "direction": "if_followed"
  },
  {
   "statement_zh": "不擴充四端，就不足以侍奉父母。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "苟不充之，不足以事父母。"
     }
    ],
    "note_zh": "朱注：「不能充之，則雖事之至近而不能矣」，讀成連最切近的侍奉父母都做不到。"
   },
   "outcome_type": "relational",
   "direction": "if_violated"
  },
  {
   "statement_zh": "有四端卻自稱做不到的人，是戕害自己；說自己的君主做不到的人，是戕害君主。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。"
     }
    ],
    "note_zh": "原文「不能」沒有寫出受詞：Legge 補作 cannot develop them；朱注「自謂不能者，物欲蔽之耳」說的是自稱不能的原因。「謂其君不能者」沒有重複「有是四端」，本筆依上句承前讀。原文評價的是「自謂不能」這種自我否定，不是直接說「不擴充」的後果。"
   },
   "outcome_type": "moral_evaluation",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "凡有四端於我者（四端在自己身上的人）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "凡有四端於我者"
    },
    {
     "segment_id": "mencius.2A.06",
     "role": "original",
     "quote": "人之有是四端也，猶其有四體也。"
    }
   ],
   "note_zh": "「於我」，朱注作「四端在我」，Legge 作 in themselves，指在自己身上，不是界定某一群人。原文又說「人之有是四端也，猶其有四體也」，所以適用對象可讀成所有人；這是整理者推論，原句沒有直說。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "人皆有不忍人之心。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人皆有不忍人之心。"
     }
    ]
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "缺少惻隱、羞惡、辭讓、是非任何一心，就不是人。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。"
     }
    ],
    "note_zh": "原文四句分立，缺任何一心都「非人也」。Legge 作 is essential to man。"
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "惻隱、羞惡、辭讓、是非四心，分別是仁、義、禮、智之「端」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。"
     }
    ],
    "note_zh": "「端」，朱注：「端，緒也」；Legge 作 principle。本筆保留原字。"
   },
   "kind": "anthropological"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m2a6.b"
 ],
 "known_issues_zh": [
  "候選 c3（為政者以不忍人之心行不忍人之政）是政治理想，本輪為控制範圍未收錄。",
  "分類分歧：「無四心非人也」——模型判為構成性規則，整理者判為人性前提。",
  "claim_type 標為 ideal_or_exhortation，是依章旨及 Legge 祈使譯法、朱注「學者於此，反求默識而擴充之」的讀法；原句「知皆擴而充之矣」是陳述或條件句式。是否改類屬分類體系問題，留給專案負責人。",
  "本筆是原文層讀法；勸勉讀法的來源只在 note 標出，沒有把 reading 改成集注社群，以免把不同讀者社群合併。",
  "朱注「眾人雖有不忍人之心，然物慾害之，存焉者寡」與程子「人皆有是心，惟君子為能擴而充之」都區分「人皆有」與「實際能擴充」。原文沒有這個區分，本筆不列入 exceptions。",
  "〔整理者推論〕claimed_consequences 第三項（自賊／賊其君）標 if_violated，是把「有四端而自謂不能」視為放棄擴充；原文評價的是這種自我否定，不是不擴充這個行為的後果。"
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

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

### mencius.2A.06/original
孟子曰：「人皆有不忍人之心。先王有不忍人之心，斯有不忍人之政矣。以不忍人之心，行不忍人之政，治天下可運之掌上。所以謂人皆有不忍人之心者，今人乍見孺子將入於井，皆有怵惕惻隱之心。非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。由是觀之，無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。人之有是四端也，猶其有四體也。有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。苟能充之，足以保四海；苟不充之，不足以事父母。」

### mencius.2A.06/translation
Mencius said, 'All men have a mind which cannot bear to see the sufferings of others. 'The ancient kings had this commiserating mind, and they, as a matter of course, had likewise a commiserating government. When with a commiserating mind was practised a commiserating government, to rule the kingdom was as easy a matter as to make anything go round in the palm. When I say that all men have a mind which cannot bear to see the sufferings of others, my meaning may be illustrated thus: even now-a-days, if men suddenly see a child about to fall into a well, they will without exception experience a feeling of alarm and distress. They will feel so, not as a ground on which they may gain the favour of the child's parents, nor as a ground on which they may seek the praise of their neighbours and friends, nor from a dislike to the reputation of having been unmoved by such a thing. From this case we may perceive that the feeling of commiseration is essential to man, that the feeling of shame and dislike is essential to man, that the feeling of modesty and complaisance is essential to man, and that the feeling of approving and disapproving is essential to man. The feeling of commiseration is the principle of benevolence. The feeling of shame and dislike is the principle of righteousness. The feeling of modesty and complaisance is the principle of propriety. The feeling of approving and disapproving is the principle of knowledge. Men have these four principles just as they have their four limbs. When men, having these four principles, yet say of themselves that they cannot develop them, they play the thief with themselves, and he who says of his prince that he cannot develop them plays the thief with his prince. Since all men have these four principles in themselves, let them know to give them all their development and completion, and the issue will be like that of fire which has begun to burn, or that of a spring which has begun to find vent. Let them have their complete development, and they will suffice to love and protect all within the four seas. Let them be denied that development, and they will not suffice for a man to serve his parents with.'

### mencius.2A.06/commentary
天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。
言眾人雖有不忍人之心，然物慾害之，存焉者寡，故不能察識而推之政事之閒；惟聖人全體此心，隨感而應，故其所行無非不忍人之政也。
怵，音黜。內，讀為納。要，平聲。惡，去聲，下同。乍，猶忽也。怵惕，驚動貌。惻，傷之切也。隱，痛之深也。此即所謂不忍人之心也。內，結。要，求。聲，名也。言乍見之時，便有此心，隨見而發，非由此三者而然也。程子曰：「滿腔子是惻隱之心。」謝氏曰：「人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。」
惡，去聲，下同。羞，恥己之不善也。惡，憎人之不善也。辭，解使去己也。讓，推以與人也。是，知其善而以為是也。非，知其惡而以為非也。人之所以為心，不外乎是四者，故因論惻隱而悉數之。言人若無此，則不得謂之人，所以明其必有也。
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。心，統性情者也。端，緒也。因其情之發，而性之本然可得而見，猶有物在中而緒見於外也。
四體，四支，人之所必有者也。自謂不能者，物欲蔽之耳。
擴，音廓。擴，推廣之意。充，滿也。四端在我，隨處發見。知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣。能由此而遂充之，則四海雖遠，亦吾度內，無難保者；不能充之，則雖事之至近而不能矣。此章所論人之性情，心之體用，本然全具，而各有條理如此。學者於此，反求默識而擴充之，則天之所以與我者，可以無不盡矣。程子曰：「人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。」又曰：「四端不言信者，既有誠心為四端，則信在其中矣。」愚按：四端之信，猶五行之土。無定位，無成名，無專氣。而水、火、金、木，無不待是以生者。故土於四行無不在，於四時則寄王焉，其理亦猶是也。

### int.m2a6.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。

### int.m2a6.xieshi  (interpreter: 謝氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。

### int.m2a6.zhuxi.qingxing  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "reading.differences[aspect=form].a_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "a_zh 把孟子寫成「勸勉擴充自己身上已有的四端」，再用括號補一句「矣」也可讀成陳述或條件。但主張 A 的 note 明說：原句「知皆擴而充之矣」是陳述語氣或條件句，勸勉語氣來自 Legge 的祈使譯法（let them know…）和朱注「學者於此，反求默識而擴充之」，不是原句字面。第一版的維度也寫得很清楚：「A 原句是陳述／條件句，勸勉讀法來自 Legge 譯法與朱注」。現在的寫法把譯文和注疏的讀法當成原文的主讀，原文讀法反而降成附註，而且所附引文「知皆擴而充之矣」支持的正是陳述或條件讀法。附帶一點：comparability.basis_zh 把孟子的問題寫成「四端要不要擴充」，同樣帶入了規範語氣，和 side_questions.a_zh「擴充起來，會怎樣？」的中性寫法不一致。",
  "suggested_fix_zh": "改為「陳述或條件句：凡有四端者，知皆擴而充之，則若火始然、泉始達（勸勉讀法來自 Legge 祈使譯法與朱注）」。comparability.basis_zh 的「要不要擴充」改為「知道擴充會如何」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[aspect=addressee]",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "這一項把受話者（addressee）和行為對象混在一起。馬太的受話者是「你們」（ἐγὼ δὲ λέγω ὑμῖν；主張 B 的 scope.addressees_zh 也這樣寫），仇敵和逼迫者是愛與禱告的對象，不是受話者。b_zh 寫「仇敵與逼迫者是明確的對象」，引文是 τοὺς ἐχθροὺς ὑμῶν，比的其實是對象範圍；a_zh 卻寫受話者「凡有四端於我者」。兩邊比的不是同一件事，一般讀者容易誤以為耶穌是對仇敵說話。",
  "suggested_fix_zh": "拆成兩項：(1) 受話者：A「凡有四端於我者」，B 第二人稱「你們」，本段未界定身分。(2) 對象範圍：A 未指明擴充及於何人，只有後果句「足以保四海」「事父母」；B 明文指向仇敵與逼迫者。"
 },
 {
  "reviewer": "opus",
  "where": "dependence.interpretation_dependent / reading.interpretive_variation",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "comparability.alternatives 已列出兩個會改變結論的讀法：依 Legge「love and protect all」把「保四海」讀成及於所有人，結論變成 related_question；認為概念無法對齊，結論變成 undetermined。summary.candidates 也列了不同的候選標籤。但 interpretation_dependent 卻填 false，interpretive_variation 是空的。模型 2.6 要求：換一個合理讀法、結論就會改變時，要標 true 並在 interpretive_variation 說明。如果整理者認為這些讀法不合理，就不該把它們列為 alternatives 和候選。第一版還標了 interpretation_dependent: true，現在改成 false，卻沒有說明理由。",
  "suggested_fix_zh": "二選一。(a) 標 true，在 interpretive_variation 寫明 Legge／後果句讀法會把可比性改成 related_question，並說明為何不採。(b) 維持 false，但在 notes_zh 說明為何這些替代讀法不算合理讀法，並調整 alternatives 的定位。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.comparability.alternatives[0].source、alternatives[1].source",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "undetermined 這個替代值標為出自「盲評（wf_dd89edd8-0af）」，但檔案裡 wf_dd89edd8-0af 的兩位評估者都判 thematic_only，摘要中都沒有提出 undetermined，也沒有提出「惻隱、仁之端與 ἀγάπη 概念對齊無依據」這個理由。Opus 提到「矣」可讀成陳述或條件句，是用來說明孟子沒有談對象範圍，不是主張無法判定。related_question 是兩位都提到的「另一讀法」，但兩人都沒有採用；標為盲評來源而不加說明，讀者會以為有評估者主張這個值。",
  "suggested_fix_zh": "undetermined 的來源只寫「第一版整理者判斷」，刪去 wf_dd89edd8-0af。related_question 的來源改為「盲評（wf_dd89edd8-0af）兩位均提及為最可辯護的替代讀法，但均未採用」。"
 },
 {
  "reviewer": "opus",
  "where": "summary.candidates[0]（insufficient_evidence）",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "basis_zh 說第一版整理者的理由是「概念對齊需要本輪語料之外的段落（例如孟子論愛有差等）」。但 history 裡第一版的最終紀錄（第三輪修訂）明寫已「刪除對『原始構想文件』與本輪語料外孟子段落的訴求」，rationale 也說「孟子其他段落……不在本輪語料內，本紀錄不以它們為依據」；它的主要理由是只靠兩段文本無法確認相容，也無法界定概念對應。「愛有差等」在整份檔案和來源中都沒有出現。另外，第一版其實已經比較了範圍、根據、語氣，並沒有說無法判斷兩邊在回答什麼問題，所以映射成 comparability: undetermined 也缺乏根據；若依第一版的理路，比較接近「可比、但相容性和互補無法確認」，依推導規則第 9 條得出 insufficient_evidence。",
  "suggested_fix_zh": "依 history 中第一版的最終 rationale 改寫：只靠 2A6 與太 5:43–48，無法確認擴充是否及於仇敵，因此相容與互補都無法確認，也界定不了惻隱與 ἀγάπη 的對應。刪除「愛有差等」。維度映射改為反映第一版實際的判斷，或註明這是整理者重建。"
 },
 {
  "reviewer": "opus",
  "where": "summary.candidates[1]（complementary）的 basis_zh 與 dimensions",
  "problem_type": "misattribution",
  "severity": "low",
  "explanation_zh": "independent_check（wf_f8587833-143）只記錄了三位盲評的類型（complementary）和信心，沒有記錄他們的理由，也沒有逐維度的判斷。candidates[1] 卻把「孟子提供善意的內在根源，馬太提供對象範圍」寫成盲評的判斷，還列出 related_question／none／compatible／supported／different 等維度值，這些在檔案中都找不到來源。",
  "suggested_fix_zh": "註明理由與維度值是整理者依「complementary」標籤重建的，盲評原始紀錄只有類型。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[aspect=justification].b_zh",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "b_zh 寫「效法天父對善人惡人一樣施予」，引文只有第 45 節 βρέχει ἐπὶ δικαίους καὶ ἀδίκους。主張 B 的 justifications[0] 把「歸為效法天父」標為 interpretive，因為要連到第 48 節才明確；第一版也已改標為詮釋。這裡卻當成原文直述。另外漏列第 46–47 節的反問（τίνα μισθὸν ἔχετε；τί περισσὸν ποιεῖτε）和第 45 節「成為天父的兒子」，馬太的理由顯得比原文單薄。",
  "suggested_fix_zh": "改為「第 45 節：天父使日頭照惡人也照好人、降雨給義人也給不義的人（讀成『效法天父』要連到第 48 節，屬詮釋）；第 46–47 節：只愛愛你們的人有什麼賞賜、做了什麼過人的事」，並補上相應引文。"
 },
 {
  "reviewer": "opus",
  "where": "reading.surface_similarities[1]；dependence.notes_zh；cannot_claim[0].why_zh",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "「兩者常被概括為『仁』與『愛』」是對一般用法的斷言，沒有任何引文支持。幾處 why 和 notes 反覆援引「原始構想」的提醒，但這份文件不在提供的材料內，無法查核；第一版第三輪修訂也特意刪除了對「原始構想文件」的訴求。現在又拿它當依據，等於重新引入不可查核的權威。",
  "suggested_fix_zh": "surface_similarities[1] 改為「比較題目本身以『仁之端』對『愛仇敵』，容易讓人把兩者當成同一概念」，依據是 question_zh 與 2A6「惻隱之心，仁之端也」。各處 why 改以文本理由說明：2A6 沒有界定仁的對象範圍，馬太的 ἀγαπᾶτε 沒有談內在發端。刪除對原始構想的訴求，或註明它不在本輪材料內。"
 },
 {
  "reviewer": "opus",
  "where": "question_zh；reading.cannot_claim[1]",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "題目和 cannot_claim 都直接寫「耶穌」。第一版已指出本段只寫 ἐγὼ δὲ λέγω ὑμῖν，說話者是誰來自段外的福音書上下文。現在這個提醒消失了，讀者會以為歸屬出自本段原文。",
  "suggested_fix_zh": "在 notes 或 cannot_claim 附註：說話者歸屬耶穌來自段外的福音書上下文，本段原文只有「我告訴你們」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.cannot_claim[2].why_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "why_zh 只說「這需要改寫其中一方」。依模型，互補不成立的首要原因是可比性為 thematic_only，第 2.4 節條件 (1) 就不滿足；「需要改寫」是更進一步的推論。「一個給動機、一個給對象」也不見得要改寫原文，而是需要補上原文沒說的前提：孟子的擴充及於仇敵。寫成「改寫」會讓讀者誤以為主張互補者竄改了文本。",
  "suggested_fix_zh": "改為「兩段原則回答不同問題（可比性只有主題相近），不符合互補的前提；而且說孟子提供愛仇敵的動機，要補上 2A6 沒有說的『擴充及於仇敵』」。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dependence（interpretation_dependent: false；reading.interpretive_variation: []）",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "定義 2.6 說，換用另一個合理讀法、結論會改變時，interpretation_dependent 應為真，並在 interpretive_variation 說明。本紀錄自己承認結論會隨讀法改變。comparability.alternatives 寫明：依 Legge 把「保」讀成 love and protect all，可判 related_question。盲評 Opus 說這個讀法「可以主張 related_question」，Sonnet 稱它是「最可辯護的另一讀法」。alternatives 另寫「矣」可讀成陳述或條件句，可能影響判定。既然記錄了會改變可比性的合理讀法，dependence 卻標為 false，interpretive_variation 也是空的。這與紀錄自己的 alternatives 和 provisional 狀態互相矛盾，讀者會以為結論不隨讀法而變。",
  "suggested_fix_zh": "把 interpretation_dependent 改為 true。在 interpretive_variation 寫出：依 Legge 讀「保四海」為及於所有人，可比性可能升為 related_question；依原文字面讀，則仍是 thematic_only。同時說明本紀錄為何採後者。若堅持 false，須說明為何這些讀法不算合理讀法。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dependence.notes_zh；reading.surface_similarities[1].why_zh；reading.cannot_claim[0].why_zh；summary.candidates[0].basis_zh（「孟子論愛有差等」）",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "面向讀者的內容多處拿「原始構想」當依據，例如「原始構想就提醒…」「原始構想也明確提醒…」。這份文件不在本次提供的材料裡，讀者和審查者都無法查證。history 的 revision_note_zh 明說第三輪已「刪除對原始構想文件與本輪語料外孟子段落的訴求」。v2 卻又重新引入這兩類依據，包括候選一提到的「孟子論愛有差等」，它同樣在語料之外。cannot_claim 第一項本可只憑原文成立：2A6 沒有任何 ἀγαπάω 對應詞，馬太也沒有仁、惻隱的對應詞。現在靠外部文件撐腰，使它看起來像有權威背書。",
  "suggested_fix_zh": "刪掉「原始構想」作為理由的句子，改成直接以原文說明：兩段文本中沒有任何一句把仁、惻隱與愛連到一起。「孟子論愛有差等」若保留，須標明是語料外的假設，不可作為依據。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[1]（「兩者常被概括為「仁」與「愛」」）",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "這一項沒有 evidence。「常被概括」是關於學界或一般用法的陳述，材料中沒有任何依據。why_zh 也沒有解釋為什麼這只是表面相似，只轉述「可能有交集，但不能視為同一」。表面相似項目應該是兩段文本中看得到的字面或形式相似；這一項更像整理者自己加上的標籤。",
  "suggested_fix_zh": "刪除，或改成能由文本指認的相似點。例如兩段都處理善意或關懷能推多遠，且都有「足以保四海」或「普降日雨」式的普遍性修辭，並附引文。若保留「仁／愛」的概括，須標明是整理者的抽象，不是文本中的說法。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[2]（aspect: justification，b_zh「效法天父對善人惡人一樣施予」）",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "claim B 把「天父使日頭照惡人也照好人」歸為「效法天父」的理由，標為 interpretive。note 說這要連到第 48 節 ὡς ὁ πατήρ 才明確，而且 ὅτι 句承接 ὅπως 子句還是第 44 節的命令，本筆不作取捨。這一項 difference 的 b_zh 卻直接寫成「效法天父」，沒有標示詮釋層次。引文只用第 45 節的 βρέχει 句，這句本身沒有「效法」。讀者會以為「效法天父」是第 45 節的明文。此外，B 的另一組理由（第 46–47 節的稅吏、外邦人反問與賞賜）完全沒有列入，使「理由不同」只呈現單一面。",
  "suggested_fix_zh": "b_zh 改成：「理由引天父使日頭照惡人也照好人（要連到第 48 節才能讀成效法天父，屬詮釋）；另以稅吏、外邦人的反問，說明只愛愛你的人不算過人」。evidence 補上第 48 節與第 46 節引文。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[1]（aspect: addressee）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "這一項把兩邊不同角色的東西並排。A 欄寫「凡有四端於我者」，這是行動者，也就是被勸勉擴充的人。B 欄寫「仇敵與逼迫者」，這是行動的接受者；B 的行動者「你們」並未列出。標籤「addressee」會讓讀者以為孟子的對象範圍排除仇敵，其實 2A6 沒有說擴充的接受者是誰，既沒有包括也沒有排除。此外，basis_zh 把孟子的對象概括為「自己的內在發端」，忽略 2A6 的惻隱本是對陌生孺子將入井的反應。這個說法對孟子也不夠公允。",
  "suggested_fix_zh": "拆成兩欄對照。行動者：A 為「凡有四端於我者」，B 為「你們」。行為所及的對象：A 的原則句未指明，只在例子中出現陌生孺子，後果句出現「四海」；B 明指仇敵與逼迫者。並註明 2A6 沒有說擴充是否及於仇敵。basis_zh 的「對象是自己的內在發端」改為較不偏的描述。"
 },
 {
  "reviewer": "sonnet",
  "where": "rationale_zh；summary.candidates[0].basis_zh（「即使概念能對齊，兩段原則回答的問題仍不同」）",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "紀錄一面說第一版「概念未對齊」的理由「仍然成立」，一面斷言「即使概念能對齊，這兩段也沒有在回答同一個問題」。這個反事實斷言沒有文本依據，而且與自己的 alternatives 衝突。若惻隱／仁真能對到愛，且「保四海」讀成擴及所有人，related_question 就可能成立，alternatives 第二項正是這樣寫的。定義 2.1 也把「概念未對齊」列為 undetermined 的例子，且推導順序中 undetermined 排在 thematic_only 之前。紀錄沒有說明為何這裡不適用。因此「次一層的問題」說得過滿，使 thematic_only 看起來比實際更穩固。",
  "suggested_fix_zh": "改成較節制的寫法：就兩段現有原則句看，沒有一方回答另一方的問題；但若概念能對齊且「保四海」讀成及於所有人，可比性可能變成 related_question。並說明為何仍採 thematic_only 而不採 undetermined，也就是原則句本身的問題在現有文字中已可讀出，不必先解決概念對齊。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates[1]（complementary 候選及其 dimensions）",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "這個候選的 dimensions 列了 related_question、none、compatible、supported、different 五個值，並標示來源為第一版盲評。但第一版評估者只給了單一類型 complementary，沒有給維度值，也沒有看過 v2 定義。這些維度值是整理者事後替他們填的。兩位 v2 盲評都是 thematic_only，沒有人提出 complementary。候選自己的 basis 又說它違反「不改寫任何一方」的條件，與 related_question 的前提 alternatives 也不相符。把它並列為候選，並附上看似評估者給出的完整維度，讀者會誤以為有人在 v2 定義下作過這個判斷。",
  "suggested_fix_zh": "在候選上註明：這是第一版（舊類型）盲評結論，維度值由整理者機械對映，v2 評估者無人採用。或刪去其 dimensions，只保留文字說明，並寫明為何在 v2 定義下不成立：可比性不是 related_question／same_question，故不評估互補。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[0]（aspect: form，a_zh「勸勉擴充」）",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "claim A 的 note 說，「應當擴充」的勸勉語氣來自 Legge 的祈使譯法、朱注與下文後果句，原句「矣」是陳述或條件句。這一項 a_zh 卻以「勸勉」為主語，原文層的引文「知皆擴而充之矣」並不顯示勸勉，只在括號裡補一句「也可讀為陳述」。這使「勸勉 vs 命令」的對照看起來是原文層的差異。",
  "suggested_fix_zh": "改寫為：原句是陳述或條件句（「矣」），勸勉語氣來自 Legge 與朱注；對照 B 的 ἀγαπᾶτε 是明文命令。把譯注層與原文層分開寫。"
 },
 {
  "reviewer": "sonnet",
  "where": "independent_check.agreement_with_assessment（「0/3」）與 note_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "頂層 independent_check 仍是第一版紀錄：整理者判無法判定，三位盲評判互補，「一致 0/3」。目前判定是 thematic_only，兩位 v2 盲評也都判 thematic_only，即 2/2 一致。讀者只看 independent_check 會以為目前判定與盲評全然分歧，還會讀到「待使用者決定」這類已過時的敘述。",
  "suggested_fix_zh": "在 independent_check 標明「第一版（已被取代）」。或在摘要處並列顯示 v1 的 0/3 與 v2 的 2/2，並註明 v2 盲評結果只作論證參考。"
 },
 {
  "reviewer": "sonnet",
  "where": "question_zh（「耶穌的「要愛仇敵」」）與 shared_question／reading",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "比較題目寫「耶穌的」。馬太此段原文只有 ἐγὼ δὲ λέγω ὑμῖν，說話者是誰來自段外上下文，v1 的 history 曾明確標出這點。v2 的 current 沒有再提。同樣，題目只取惻隱（仁之端），而 claim A 與 side_questions 的 a_zh 談的是四端全體，v2 basis 僅提到一次，沒有在 side_questions 處提示。另外，紀錄反覆寫 ἀγάπη 的「概念對齊」，但本段只出現動詞 ἀγαπάω 的各形，沒有名詞 ἀγάπη。",
  "suggested_fix_zh": "在 reading 或 dependence.notes 補一句：「耶穌」的歸屬來自段外上下文，本段只寫「我告訴你們」。side_questions 的 a_zh 註明本比較只取四端中的惻隱。把「ἀγάπη」改成「ἀγαπάω（愛）」，或註明本段只有動詞形。"
 }
]
```
