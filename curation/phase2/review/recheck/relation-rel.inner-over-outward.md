# Content review: comparison rel.inner-over-outward

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.inner-over-outward",
 "a": "clm.an0207.a",
 "b": "clm.mt0601.a",
 "question_zh": "「孝不止於能養，必須有敬」與「行善不要為了給人看」有什麼關係？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": null,
  "dimensions": {
   "comparability": {
    "value": "thematic_only",
    "basis_zh": "論語 2.7 回答「只有供養父母算不算孝」，判準是對父母的「敬」；馬太 6:1–4 回答「行義、施捨可不可以做給人看」，判準是不為讓人看見。前者談對受養者的態度，後者談行為者面對旁觀者的動機；任何一方都沒有回答另一方的問題。「內在重於外在」是整理者的抽象。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "若把馬太第 1 節的「你們的義」讀成涵蓋一切義行（包括奉養父母）的總綱，兩邊可算相關問題；但這只表示 B 的規則可以套用在孝上，原文沒有提到孝。",
      "source": "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）"
     }
    ],
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "不敬，何以別乎？",
      "side": "a"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς",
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
   "notes_zh": "「義」取寬讀時，改變的是可比性這一維，摘要會從「只有主題相近」變成「證據不足」，但不會變成互補。δικαιοσύνη 與 WEB 的 charitable giving 是譯本差異。"
  },
  "summary": {
   "label": "thematic_only",
   "status": "provisional",
   "candidates": [
    {
     "label": "insufficient_evidence",
     "basis_zh": "把第 1 節的「義」讀成總綱（相關問題），但兩邊沒有共同規範內容、互補也沒有正面證據。",
     "source": "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "none",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "different"
     }
    },
    {
     "label": "complementary",
     "basis_zh": "第一版整理者的理由是：兩者不衝突、可以並存、互相補充，主題相近但太泛；第一版三位盲評判為互補，但沒有記錄理由。依第二版定義，「看不出衝突」不等於互補，這個判斷不成立。",
     "source": "第一版整理者判斷；第一版盲評（wf_f8587833-143）",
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
    "a_zh": "現在所謂的孝只是能供養父母；只有供養，算不算孝？",
    "b_zh": "行義、施捨時，可以為了讓人看見而做嗎？"
   },
   "shared_content": [],
   "surface_similarities": [
    {
     "statement_zh": "表面上容易讀成：兩邊都在說光做出善行還不夠。",
     "why_zh": "只有論語 2.7 明說「只有養」不足；馬太限制的是動機與觀眾（不為讓人看見），沒有說善行本身不夠。",
     "evidence": [
      {
       "segment_id": "analects.02.07",
       "role": "original",
       "quote": "今之孝者，是謂能養。",
       "side": "a"
      },
      {
       "segment_id": "matthew.06.01-04",
       "role": "original",
       "quote": "πρὸς τὸ θεαθῆναι αὐτοῖς",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "兩邊都涉及物質給予：供養父母與施捨。",
     "why_zh": "對象、關係與所防的錯誤都不同：論語胡氏說危險是太親近而失敬，馬太說危險是為了得人的榮耀。"
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "對受養者（父母）的態度：要有敬。",
     "b_zh": "行為者的動機與觀眾：不要為讓人看見而做，要在暗中。",
     "evidence": [
      {
       "segment_id": "analects.02.07",
       "role": "original",
       "quote": "不敬，何以別乎？",
       "side": "a"
      },
      {
       "segment_id": "matthew.06.01-04",
       "role": "original",
       "quote": "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "犬馬的比喻：只有養，無以區別。",
     "b_zh": "假冒為善者「已經得了他們的賞賜」（他們這樣做是為要得人的榮耀）；暗中察看的父必回報。",
     "evidence": [
      {
       "segment_id": "analects.02.07",
       "role": "original",
       "quote": "至於犬馬，皆能有養",
       "side": "a"
      },
      {
       "segment_id": "matthew.06.01-04",
       "role": "original",
       "quote": "ἀπέχουσιν τὸν μισθὸν αὐτῶν",
       "side": "b"
      },
      {
       "segment_id": "matthew.06.01-04",
       "role": "original",
       "quote": "ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων",
       "side": "b"
      },
      {
       "segment_id": "matthew.06.01-04",
       "role": "original",
       "quote": "ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι",
       "side": "b"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "b",
     "reading_zh": "把第 1 節的「你們的義」（δικαιοσύνη）讀成涵蓋一切義行（包括奉養父母）的總綱",
     "effect_zh": "可比性提高為相關問題；但重疊為無、互補沒有正面證據，摘要變成「證據不足」，不會是互補。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "論語的「敬」就是馬太的「不為人看見」。",
     "why_zh": "一個是對父母的態度，一個是面對旁觀者的動機，原文沒有把兩者對應。"
    },
    {
     "statement_zh": "孔子在這章反對為了給人看而行孝。",
     "why_zh": "論語本章與所收注疏沒有談旁觀者或名聲。"
    },
    {
     "statement_zh": "馬太說善行本身不夠。",
     "why_zh": "馬太限制的是做善行的動機與方式（不為讓人看見、在暗中）。"
    },
    {
     "statement_zh": "兩者互補，合起來構成完整的內在德行教導。",
     "why_zh": "互補需要先回答同一或相關的問題，並有正面證據；這裡都沒有。"
    },
    {
     "statement_zh": "兩者相容是經過檢查的結論。",
     "why_zh": "沒有共同情境，只能說看不出衝突。"
    }
   ]
  },
  "rationale_zh": "兩段回答不同的問題：論語問只有供養算不算孝（要有敬），馬太問行義可不可以做給人看（不可）。「內在重於外在」是整理者替兩者找的共同主題，不是任何一方原則的內容。第一版判為互補，正是把「找不到衝突」當成互補的例子。",
  "evidence": [
   {
    "segment_id": "analects.02.07",
    "role": "original",
    "quote": "不敬，何以別乎？",
    "side": "a"
   },
   {
    "segment_id": "matthew.06.01-04",
    "role": "original",
    "quote": "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς",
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
 },
 "independent_checks_v2": [
  {
   "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
   "workflow_run_id": "wf_dd89edd8-0af",
   "date": "2026-11-17",
   "assessments": [
    {
     "assessor": "claude-opus-5-5",
     "agent_id": "a4f85a3f90ccf675e",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "我的判斷是 thematic_only：兩邊只是主題相近，不構成比較，所以 shared_question 填 null，其餘維度填 not_applicable。A 回答的是「孝只有供養夠不夠」，要求的是對親有「敬」，理由是犬馬之養的比喻。B 回答的是「行義或施捨時的目的與方式」，禁止為了讓人看見而行、要求在暗中，理由是天父的賞賜。兩邊沒有一方回答另一方的問題，要防的失誤方向也不同（A 是恃愛而失敬，B 是求人的榮耀）。「內在重於外在」是整理者另加的抽象。如果把 B 的「義」讀得很寬，有人可以主張 related_question，但即使這樣，重疊是 none、相容、理由不同，標籤也只會是證據不足，不會是互補。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "a6a7e840b08405d2c",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     },
     "derived_label": "thematic_only",
     "summary_zh": "兩筆主張在回答不同的問題：A 問孝除了供養還需要什麼（對父母的敬），B 問行義與施捨時能不能為了被人看見。雙方都能放進「內在重於外在」這個寬主題，但這個主題是整理者的抽象，任何一方的文字都沒有回答另一方的問題，也沒有明確包含或預設對方，所以可比性是 thematic_only，其餘維度都不適用，摘要標籤依序推導為 thematic_only。不能由此說兩者相容、互補或理由相同；A 的原文與注疏中也沒有談到旁人的觀看或偽善。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：只有主題相近；第一版的互補是把「沒有衝突」當成互補。",
   "assessment": {
    "type": "complementary",
    "rationale_zh": "論語 2.7 說當時所謂的孝只是「能養」，又反問「不敬，何以別乎？」；隱含的結論是孝不能只有供養，還必須有敬（原文用反問，沒有直述）。馬太 6:1 要人小心，不要為了讓人看見（πρὸς τὸ θεαθῆναι αὐτοῖς）而在人前行義；第 2–4 節把這條總綱用到施捨：不要像為要得人榮耀（ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων）的假冒為善者那樣張揚，施捨要在暗中。兩者的具體規範不同：論語要求孝在供養之外有敬；馬太限制行義的目的與觀眾，並規定隱密的做法。〔整理者推論〕兩者只在一個很寬的主題上相近：評價一件事都不只看做了什麼（供養、施捨）本身。這個主題太泛，不算共同核心；而且馬太並沒有一般地主張外在行為不足以構成德行，它的「在暗中」本身就是對做法的規定。論語 2.7 沒有談敬是否要讓人看見，馬太這段也沒有談孝或對父母的態度，兩者不衝突，可以並存、互相補充，所以歸為互補。比較依賴上下文：馬太第 1 節的總綱（行義）與第 2–4 節的施捨要分開看；若只取施捨，與論語的交集更少。",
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
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων"
     },
     {
      "segment_id": "matthew.06.01-04",
      "role": "original",
      "quote": "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "只有外在行為是否足夠",
      "verdict_zh": "只有論語明說：只有「能養」不足以為孝，還須有敬。馬太沒有一般地談這點；它禁止以被人看見為目的而行義，並規定施捨要在暗中。"
     },
     {
      "dimension_zh": "規範針對的問題",
      "verdict_zh": "不同：論語談孝（供養之外須有敬）；馬太談行義、特別是施捨的目的與觀眾（不為給人看）。"
     },
     {
      "dimension_zh": "可見性／觀眾",
      "verdict_zh": "只有馬太處理：要求施捨在暗中。論語 2.7 沒有談敬是否要讓人看見，此維度無法比較。"
     },
     {
      "dimension_zh": "所給的理由",
      "verdict_zh": "不同：論語以犬馬之「養」作比（方向依讀法而不同）；馬太以天父的賞賜為理由（為給人看就得不到）。"
     }
    ],
    "interpretation_dependent": false,
    "context_dependent": true,
    "confidence": "medium",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "第三輪修訂：刪去不在主張與來源中的論語 2.8「色難」內容及據此寫的「可見性相反」判斷；不再把兩者概括為「外在不足、內在才是關鍵」，改為分別描述，並註明共同主題太泛、不算共同核心（整理者推論）；補上「今之孝者，是謂能養」、ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων、ἐν τῷ κρυπτῷ 三條原文證據；context_dependent 改以馬太第 1 節總綱與第 2–4 節施捨的關係為依據；理由改寫後類型的支持較清楚，信心由 low 調為 medium，與盲評一致。"
   }
  }
 ]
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


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "current.summary.candidates（complementary 候選）及其與 comparability.alternatives 的關係",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "定義第 4 節要求 candidates「列出每個候選標籤、會導出它的維度判斷、依據」。這裡列的 complementary 沒有附任何能導出它的維度組合；它自己的 basis_zh 也承認依第二版定義不成立。依推導表，可比性是 thematic_only 時不可能導出 complementary。記錄裡唯一列出的合理替代判斷是 comparability.alternatives 的 related_question，它導出的是 insufficient_evidence（basis 原文也這樣寫），但候選清單沒有列出 insufficient_evidence。結果是：候選清單放了一個在現行模型下推不出來的標籤，真正有依據的替代標籤卻漏掉了，讀者會誤以為目前的爭點是「主題相近或互補」。",
  "suggested_fix_zh": "把候選改為 insufficient_evidence，寫明導出它的維度：comparability=related_question（把第 1 節「你們的義」讀成總綱，涵蓋奉養父母）、normative_overlap=none、complementarity 沒有正面證據。第一版的 complementary 留在 history 和 independent_check，當作歷史判斷；如果要保留它，就註明它在第二版定義下推不出來，不算現行的候選。"
 },
 {
  "reviewer": "opus",
  "where": "current.dependence.interpretation_dependent = false 與 notes_zh",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "comparability.alternatives 明說：如果把馬太第 1 節的「義」讀得很寬，可比性就成為 related_question，摘要也從 thematic_only 變成「證據不足」。這正是「換用另一個合理讀法，結論改變」，與 interpretation_dependent=false、interpretive_variation 為空互相矛盾。另外，notes_zh 把 δικαιοσύνη 與 charitable giving 的差別稱為「讀法分歧」，但 Claim B 的 known_issues 把它記為譯本與原文底本的差異，屬於文本或譯文層，不是詮釋讀法。",
  "suggested_fix_zh": "二選一：把 interpretation_dependent 改為 true，並在 interpretive_variation 說明「義」的寬窄讀法會讓可比性和摘要怎樣改變；或者說明為什麼寬讀不算合理讀法，並把 alternatives 一併刪除。notes_zh 中的 δικαιοσύνη／charitable giving 改稱「譯本與底本差異」。"
 },
 {
  "reviewer": "opus",
  "where": "current.summary.candidates[0].basis_zh",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "basis_zh 把「兩者都主張外在行為不足、內在狀態關鍵，處理不同面向」說成第一版整理者和第一版三位盲評的判斷。但 history 中第一版整理者的 rationale 在第三輪修訂已明確刪去這個概括（revision_note：「不再把兩者概括為『外在不足、內在才是關鍵』」），還寫明「馬太並沒有一般地主張外在行為不足以構成德行」。第一版盲評（independent_check.assessments）只記錄了類型和信心，沒有記錄理由，檔案裡找不到他們依據這個理由的證據。",
  "suggested_fix_zh": "依第一版整理者實際寫下的理由改寫：兩者不衝突、可以並存、互相補充，主題相近但太泛。盲評部分只寫「三位判為 complementary，未記錄理由」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[1]（justification）.b_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "b_zh 寫「假冒為善者已經得了人的榮耀」，看起來像經文原話。但第 2 節原文只說 ἀπέχουσιN τὸν μισθὸν αὐτῶν（已經得了他們的賞賜）；Claim B 的 note 和 known_issues 都標明「經文沒有說這份賞賜是什麼」，把它解為人的榮耀是〔整理者推論〕。所附證據只引第 4 節，不支持這半句。",
  "suggested_fix_zh": "改為「假冒為善者『已經得了他們的賞賜』（他們這樣做是為要得人的榮耀）；暗中察看的父必回報」，並附第 2 節的 ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων 與 ἀπέχουσιν τὸν μισθὸν αὐτῶν；或者把「賞賜即人的榮耀」明確標為整理者推論。"
 },
 {
  "reviewer": "opus",
  "where": "reading.surface_similarities[0].statement_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「兩邊都說外在的善行本身不夠」用「都說」，容易讓一般讀者以為雙方原文都直接表達了這一點。實際上論語只用反問句隱含「不敬就無以區別」，馬太則是禁止以被看見為目的、規定施捨要在暗中。第一版整理者也已指出馬太沒有一般地主張外在行為不足。這項雖然放在「表面相似」，措辭本身仍把整理者的抽象寫成了雙方的陳述。",
  "suggested_fix_zh": "改為「乍看之下，兩邊似乎都在說外在的善行本身不夠」，或「兩段都可以被概括為『只做出行為還不夠』（整理者的抽象）」，再由 why_zh 說明差別。"
 },
 {
  "reviewer": "opus",
  "where": "reading.surface_similarities[1].why_zh",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "「論語胡氏說危險是太親近而失敬」把集注所引胡氏的話寫成「論語胡氏」，一般讀者可能以為這是論語本文的說法。「太親近而失敬」來自注疏層（狎恩恃愛，漸流於不敬），不是 2.7 原文。這一項也沒有附任何引文。另外，ἐλεημοσύνη 在原文中是否限於物質給予並未說明，「物質給予」主要靠朱注的「飲食供奉」來支撐。",
  "suggested_fix_zh": "改為「朱熹集注所引胡氏認為，危險在於狎恩恃愛而漸流於不敬」，並附 int.an0207.hushi 的引文；「兩邊都涉及物質給予」也註明：養作飲食供奉是朱注的解釋，施捨的具體內容原文沒有說明。"
 },
 {
  "reviewer": "opus",
  "where": "reading.differences[0].a_zh；comparability.basis_zh；side_questions.a_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "幾處把孝的對象直接寫成「父母」，又說「對受養者（父母）的態度」，像是原文所說。Claim A 的 scope 已註明「孝的對象原文未寫出」，作「親」或 one's parents 是朱注與 Legge 補出的。在比較頁直接寫「父母」，會抹掉這個層級標記。",
  "suggested_fix_zh": "第一次出現時註明「（對象依朱注、Legge 作父母，原文未寫出）」，或改用「所養之人」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.cannot_claim[2].why_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "「互補需要先回答同一或相關的問題，這裡沒有」寫得斬釘截鐵，與記錄本身不一致：comparability.alternatives 承認寬讀「義」時可算 related_question，summary.status 也是 provisional。不過即使採寬讀，互補仍然缺乏正面證據，所以結論本身不受影響，問題只在理由寫得過滿。",
  "suggested_fix_zh": "改為「互補需要先回答同一或相關的問題；依主判斷這裡沒有。即使把『義』寬讀成相關問題，也找不到兩者互相補足的正面證據。」"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[1]（aspect=justification）b_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "b_zh 寫「假冒為善者已經得了人的榮耀」。經文只說 ἀπέχουσιν τὸν μισθὸν αὐτῶν（他們已得了自己的賞賜），沒有說賞賜是什麼。把賞賜等同「人的榮耀」，是 clm.mt0601.a 的 known_issues_zh 明標的〔整理者推論〕，依據是第 2 節的目的子句 ὅπως δοξασθῶσιν。這裡卻當成經文直述，也沒有標推論。該條附的 B 側引文只有 ἀποδώσει σοι 一句，撐不起「已得人的榮耀」。",
  "suggested_fix_zh": "改成貼近原文的寫法：「假冒為善者『已經得了他們的賞賜』（他們的目的是要得人的榮耀）；暗中察看的父必回報」。若保留「人的榮耀」之說，要標明是整理者依目的子句的推論。另外補上 ἀπέχουσιν τὸν μισθὸν αὐτῶν 這條引文。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[0].statement_zh",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "「兩邊都說外在的善行本身不夠」是以兩邊的陳述口吻寫的，普通讀者會當成事實。但 B 並沒有說外在善行不夠。它禁止以被看見為目的，並說這樣做就沒有天父的賞賜；「在暗中」本身就是對做法的規定。第一版 history 也寫了「馬太並沒有一般地主張外在行為不足以構成德行」。why_zh 說「兩個『不夠』指的是不同的東西」，等於承認 B 有一個「不夠」，這也沒有文字依據。B 側引文 πρὸς τὸ θεαθῆναι αὐτοῖς 只支持「求人看見」，不支持「外在不夠」。",
  "suggested_fix_zh": "改成「表面上容易讀成：兩邊都在說光做出善行還不夠」，並在 why_zh 說明：只有論語 2.7 明說「只有養」不足；馬太是限制動機與觀眾，沒有說善行本身不夠。刪掉「兩個『不夠』」的說法。"
 },
 {
  "reviewer": "sonnet",
  "where": "dependence.notes_zh 與 comparability.alternatives[0] 之間",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "dependence 把 interpretation_dependent 與 context_dependent 都填 false，notes 還說「δικαιοσύνη 與 charitable giving 的讀法分歧……都不改變這個結論」。但同一筆紀錄的 comparability.alternatives 明說：把第 1 節「你們的義」讀成涵蓋一切義行的總綱，可比性就可能從 thematic_only 變成 related_question。這是依讀法而改變維度值，與「不改變」互相牴觸。第一版也曾以第 1 節總綱與第 2–4 節施捨的關係標 context_dependent=true。若「結論」只指「不是互補」，notes 沒有說清楚。interpretive_variation 也是空的，讀者看不到這個讀法分歧。",
  "suggested_fix_zh": "在 notes_zh 寫明：改變的是可比性這一維（thematic_only 或 related_question），而不是「不是互補／證據不足」這個摘要結論。同時考慮把 interpretation_dependent 改為 true，並在 interpretive_variation 加一條「第 1 節 δικαιοσύνη 取寬讀（總綱）或窄讀（WEB 的 charitable giving）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates 與 comparability.alternatives",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "summary.candidates 只列了 complementary，但紀錄自己說依第二版定義這個標籤沒有任何路徑能推出。而維度上承認的 alternative（related_question）依自己的說法會導出 insufficient_evidence，卻沒有進候選清單。結果是：候選清單裡有一個已被定義排除的標籤，卻漏掉一個由已承認的維度分歧導出的標籤。這既可能製造不必要的疑慮，也沒有誠實呈現真正的備選。按定義第 4 節，維度有合理的分歧時，候選要對應各維度判斷。",
  "suggested_fix_zh": "在 candidates 補上 insufficient_evidence，寫明它由 related_question 加上 none、compatible、not_supported 導出。把 complementary 改為「歷史判斷」，在 basis_zh 明說它不符合第二版定義。或者，若認為 related_question 這條讀法不合理，就把它移出 alternatives。"
 },
 {
  "reviewer": "sonnet",
  "where": "comparability.alternatives[0].basis_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "這條 alternative 先承認「B 的規則可以套用在孝上」，又斷言「即使採用，重疊為無、互補無正面證據，摘要也只會是證據不足，不會是互補」。可是在 related_question 的前提下，互補條件 (3)(4) 並沒有被實際檢查過。照這個前提，A 規定供養須有敬，B 規定行義不為給人看，兩者是對同一行為的不同要求，不能不加檢查就排除互補。另一方面，related_question 的必要條件是「明確包含或預設」，原文沒有提到孝，這條 alternative 本身也未必成立。目前的寫法是對一個未評估的分支預先下結論。",
  "suggested_fix_zh": "把斷言改成較保守的寫法，例如：「若採此讀法，仍需另外檢查互補條件；目前原文沒有提到孝，故不能直接得出互補」。並說明這個讀法與「明確包含」這個必要條件的緊張關係。"
 },
 {
  "reviewer": "sonnet",
  "where": "cannot_claim[2].why_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "「互補需要先回答同一或相關的問題，這裡沒有」寫得斬釘截鐵，但同一紀錄的 alternatives 承認有 related_question 的合理讀法。這句話把仍有爭議、狀態只是 provisional 的可比性判斷當成已定。",
  "suggested_fix_zh": "改為「依本紀錄的判斷，兩邊沒有回答同一或相關的問題；即使採寬讀，原文也沒有提供互補的正面證據」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.side_questions.a_zh、comparability.basis_zh、differences[0].a_zh",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "紀錄把 A 的問題寫成「只有供養父母，算不算孝」，把判準寫成「對父母的敬」。但原文是「子游問孝」，問的是什麼是孝；「不敬，何以別乎」是反問，敬的結論是隱含的。孝的對象「父母」原文沒寫出，來自朱注作「親」與 Legge 譯 one's parents，clm.an0207.a 的 scope 也這樣註明。基本判斷的核心對照是「對受養者的態度」與「對旁觀者的動機」，這個對照依賴「敬的對象是父母」，卻用整理者的重述當作原文本身的問題。",
  "suggested_fix_zh": "側問題與 basis_zh 補一句「問題為整理者重述；原文為『子游問孝』；對象『親』見朱注與 Legge」。「敬」的說法註明是由反問推得，原文沒有直述。"
 },
 {
  "reviewer": "sonnet",
  "where": "independent_check（第一版盲評區塊）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "independent_check 仍寫 verdict_type=complementary、agreement_with_assessment=\"3/3\"、summary_zh「與整理者判斷一致 3/3」，note_zh 為 null。現行判斷已改為 thematic_only，第一版盲評是依舊定義做的。若前端只顯示這一塊，讀者會以為盲評全票支持互補，而且與現行判斷一致。",
  "suggested_fix_zh": "在 note_zh 寫明：這是第一版（舊定義）的盲評，與現行第二版判斷不一致，現行判斷見 independent_checks_v2；或在顯示時把它標為歷史資料。"
 },
 {
  "reviewer": "sonnet",
  "where": "question_zh",
  "problem_type": "mistranslation",
  "severity": "low",
  "explanation_zh": "問題把 B 寫成「行善不要為了給人看」，但 B 的 claim 標題與原文是「行義」（δικαιοσύνη）與施捨。「善」比「義」寬且較貼近日常意思，使兩邊看起來都在談「做好事」，讓兩者更像同一類問題。這與本紀錄「兩者只有主題相近」的結論有些緊張。",
  "suggested_fix_zh": "改為「行義（特別是施捨）不要為了給人看」，或在 question_zh 保留與 claim 標題一致的用詞。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[1]",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "「兩邊都涉及物質給予：供養父母與施捨」這一條沒有附任何引文，與其他條不同。論語「養」依集注是飲食供奉，馬太 ἐλεημοσύνη 的受益者與給予內容原文沒有寫（WEB 譯作 merciful deeds）。「物質給予」是整理者的詮釋。why_zh 又把胡氏的評語（commentary 層）和馬太原文並排，沒有標示層級。",
  "suggested_fix_zh": "補上引文：A 側「能養」「皆能有養」，B 側 ἐλεημοσύνη。在 why_zh 說明胡氏的話屬注疏層，並註明馬太原文沒有寫受施者與施予的內容。"
 }
]
```
