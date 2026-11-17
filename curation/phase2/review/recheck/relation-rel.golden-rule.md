# Content review: comparison rel.golden-rule

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.golden-rule",
 "a": "clm.an1523.a",
 "b": "clm.mt0712.a",
 "question_zh": "「己所不欲，勿施於人」與「你們願意人怎樣待你們，也要怎樣待人」是同一條規範嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": "決定怎樣對待別人時，能不能以自己想要或不想要的事作為標準？",
  "dimensions": {
   "comparability": {
    "value": "same_question",
    "basis_zh": "兩邊的規範原則都在回答怎樣待人，而且都以行為者自己的意願為準：A「己所不欲，勿施於人」；B「你們希望人怎樣待你們」（ὅσα ἐὰν θέλητε）。這個共同問題是整理者對兩邊問題的概括：A 的字面比它窄（只說「己所不欲」，見共同內容的說明），但仍在原則層直接回答。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "若把 A 讀成回答子貢「有沒有一句可以終身奉行的話」，A 的問題比 B 高一層，只預設了「怎樣待人」。",
      "source": "整理者"
     }
    ],
    "evidence": [
     {
      "segment_id": "analects.15.23",
      "role": "original",
      "quote": "己所不欲，勿施於人",
      "side": "a"
     },
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "partial",
    "basis_zh": "共同的規範內容是「以自己的意願（不欲／所欲）作為決定怎樣待人的標準」。這是規範本身的判準，不只是句型：它決定了什麼行為被要求或禁止。差異在形式與範圍：A 是禁止（勿施），只管自己不想要的；B 是要求（ποιεῖτε），只管自己希望的。",
    "status": "contested",
    "alternatives": [
     {
      "value": "none",
      "basis_zh": "嚴格照字面，A 只管「不欲」的事、B 只管「所欲」的事，兩組行為不相交；若認為「以己意為準」只是衡量方法而不是共同的規範內容，重疊為 none。",
      "source": "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）"
     }
    ]
   },
   "compatibility": {
    "value": "compatible",
    "basis_zh": "可以檢查一個共同情境：同一個人既不把自己不想要的加給別人，又把自己希望得到的對待給別人。兩邊沒有一方否定另一方的要求。"
   },
   "complementarity": {
    "value": "undetermined",
    "basis_zh": "A 有禁止、B 有要求，字面上各說了對方沒說的一半；但「正負兩種形式」算不算同一問題的不同面向，以及 B 的「希望」是否已涵蓋「希望別人不要對我做 X」，原文都沒有決定。",
    "alternatives": [
     {
      "value": "supported",
      "basis_zh": "把禁止與要求看成同一標準的兩個面向，合起來不需改寫任何一方。",
      "source": "盲評 claude-opus-5-5（wf_dd89edd8-0af）"
     },
     {
      "value": "not_supported",
      "basis_zh": "兩者是同一標準的正負表述，不是處理不同面向；原文也沒有把自己定位為對方的補足。",
      "source": "盲評 claude-sonnet-5-5（wf_dd89edd8-0af）"
     }
    ]
   },
   "justification_relation": {
    "value": "undetermined",
    "basis_zh": "A 在原文層沒有給理由（朱熹集注的「推己及物」說明的是為什麼可以終身行之，尹氏的「求仁之方」是對這個回答的定性，兩者都屬注疏層）；B 以「這就是律法和先知」（γάρ）作理由。一方原文無理由，無從比較理由是否相同。",
    "alternatives": [
     {
      "value": "different",
      "basis_zh": "若把注疏層的說明當作 A 的理由，兩邊理由不同；但那是原文層無理由與注疏層說明之間的差別。",
      "source": "整理者"
     }
    ],
    "evidence": [
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται",
      "side": "b"
     }
    ]
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": false,
   "notes_zh": null
  },
  "summary": {
   "label": null,
   "status": "contested",
   "candidates": [
    {
     "label": "partial_overlap",
     "basis_zh": "把「以己意為準」看成共同的規範內容（重疊為部分）。",
     "source": "整理者"
    },
    {
     "label": "complementary",
     "basis_zh": "重疊為 none，且承認禁止與要求是同一問題的兩個面向（互補有正面證據）。",
     "source": "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）",
     "dimensions": {
      "normative_overlap": "none",
      "complementarity": "supported"
     }
    },
    {
     "label": "insufficient_evidence",
     "basis_zh": "重疊為 none，但不承認互補（互補沒有正面證據）。",
     "source": "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）",
     "dimensions": {
      "normative_overlap": "none",
      "complementarity": "not_supported"
     }
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "子貢問：有沒有一句話可以終身奉行？孔子答「其恕乎！」，接著說「己所不欲，勿施於人」。",
    "b_zh": "應當怎樣對待別人？（句首「所以」承接前文，前文未收錄。）"
   },
   "shared_content": [
    {
     "statement_zh": "以自己想要或不想要的事，作為對待別人（「人」）的標準。",
     "why_zh": "論語原文只說「己所不欲」；把它限定為「不希望別人對我做的事」，是通行讀法與 Legge 譯文（done to yourself）的補足。",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "original",
       "quote": "己所不欲，勿施於人",
       "side": "a"
      },
      {
       "segment_id": "matthew.07.12",
       "role": "original",
       "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς",
       "side": "b"
      }
     ]
    }
   ],
   "surface_similarities": [
    {
     "statement_zh": "兩者常被並稱為「金律」。",
     "why_zh": "這是後世的歸類名稱，兩邊原文都沒有這個說法，也不表示兩條規範相同。"
    },
    {
     "statement_zh": "兩者都被抬到很高的地位：A 是子貢所問「可以終身行之」的一言，B「就是律法和先知」。",
     "why_zh": "A 的地位來自子貢的提問與孔子委婉的回答（「其……乎」可讀為推度或反問），B 的地位是用 γάρ 引出的理由，功能不同。",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "original",
       "quote": "有一言而可以終身行之者乎？",
       "side": "a"
      },
      {
       "segment_id": "matthew.07.12",
       "role": "original",
       "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "Legge 把「恕」譯為 reciprocity（相互）。",
     "why_zh": "這是譯文層的用詞，不能據此說「恕」與 B 同義。",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "translation",
       "quote": "Is not reciprocity such a word?",
       "side": "a"
      }
     ]
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "禁止：不要把自己不想要的加給別人（勿施）。",
     "b_zh": "要求：把自己希望得到的對待給別人（ποιεῖτε，命令式）。",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "original",
       "quote": "勿施於人",
       "side": "a"
      },
      {
       "segment_id": "matthew.07.12",
       "role": "original",
       "quote": "οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "scope",
     "a_zh": "只管自己「不欲」的事。",
     "b_zh": "只管自己「希望」的事。",
     "note_zh": "〔整理者推論〕依字面，兩邊各管一邊，遵守一方不保證遵守另一方；但若把 θέλητε 讀成也含「希望別人不要對我做 X」，B 就涵蓋 A。實際的行為也可能重疊（例如不辱人與尊重人）。"
    },
    {
     "aspect": "addressee",
     "a_zh": "回答子貢；規範措辭沒有點名行為者。",
     "b_zh": "第二人稱「你們」；本段沒有界定身分。",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "original",
       "quote": "子貢問曰",
       "side": "a"
      },
      {
       "segment_id": "matthew.07.12",
       "role": "original",
       "quote": "ὑμεῖς",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "原文沒有給理由（朱熹集注以「推己及物」說明可終身行之；集注所引尹氏說這是「求仁之方」，均為注疏層）。",
     "b_zh": "「因為這就是律法和先知」。",
     "evidence": [
      {
       "interpretation_id": "int.an1523.yinshi",
       "quote": "孔子告以求仁之方也。",
       "side": "a"
      },
      {
       "segment_id": "matthew.07.12",
       "role": "original",
       "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται",
       "side": "b"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "a",
     "reading_zh": "依字面讀「己所不欲」為凡自己不想要的事（不限於「別人怎樣對我」）",
     "effect_zh": "A 的範圍比 Legge 與通行讀法寬，共同問題要說得更寬，重疊是否成立更依賴「以己意為準」算不算共同內容。"
    },
    {
     "side": "b",
     "reading_zh": "把「希望（θέλητε）」讀成也包括「希望別人不要對我做 X」",
     "effect_zh": "B 就涵蓋了 A 的禁止；重疊仍是部分（形式不同），但「互補」對 A 一方不成立。"
    },
    {
     "side": "a",
     "reading_zh": "把「其恕乎」讀成提出一個德目（恕），「己所不欲，勿施於人」只是對恕的說明",
     "effect_zh": "比較的對象會從一條禁令轉為「恕」這個德性，與 B 的命令式規則形式更遠。",
     "claim_id": "clm.an1523.b"
    },
    {
     "side": null,
     "reading_zh": "嚴格照字面，把兩邊管的行為看成不相交",
     "effect_zh": "重疊變成 none；摘要變成互補或證據不足，取決於是否承認禁止與要求互補（見候選）。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "兩者是同一條規範（真正等價）。",
     "why_zh": "一禁一令，形式與範圍不同。"
    },
    {
     "statement_zh": "積極版要求更高，所以比消極版更好。",
     "why_zh": "兩邊原文沒有這種比較；而且依字面，兩者管的是不同的行為，不是同一範圍的大小之別（整理者推論）。"
    },
    {
     "statement_zh": "兩者的理由相同。",
     "why_zh": "A 原文沒有理由；B 的理由是「律法和先知」。"
    },
    {
     "statement_zh": "兩者有歷史影響或共同來源。",
     "why_zh": "來源文本沒有任何這方面的證據。"
    }
   ]
  },
  "rationale_zh": "兩邊都以自己的意願為準來決定怎樣待人，但一禁一令。關鍵爭點是：「以己意為準」算不算兩邊共同的規範內容。算的話是部分重疊；若嚴格照字面，兩邊管的行為不相交，摘要就變成互補或證據不足，取決於是否承認禁止與要求是同一問題的兩個面向。依關係模型第 4 節，這種合理分歧不強選一個，三個候選並列。",
  "evidence": [
   {
    "segment_id": "analects.15.23",
    "role": "original",
    "quote": "己所不欲，勿施於人",
    "side": "a"
   },
   {
    "segment_id": "matthew.07.12",
    "role": "original",
    "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς",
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
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "partial_overlap",
    "confidence": "high"
   }
  ],
  "verdict_type": "partial_overlap",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：partial_overlap×3；與整理者判斷一致 3/3",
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
     "agent_id": "a1f15a176f43ced31",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "兩邊回答同一個問題：待人時以什麼為準。兩邊都以自己希望或不希望被怎樣對待為標準，對象都是「人」，這是可以明說的共同規範內容。但 A 是禁止（「己所不欲，勿施於人」），B 是積極命令（「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」），範圍分別是「不欲」與「希望」，所以重疊是 partial，不是 same。兩者可以在同一情境同時遵行，屬相容。字面上一方禁止、一方命令，各補對方沒說的面向，互補有正面證據；但如果把 B 的「θέλητε」讀成涵蓋「希望不被做」，A 就不再提供 B 沒說的內容。理由關係無法判定：A 原文沒有理由，注疏層的「求仁之方」又和 B 的「律法和先知」不同。由維度推導，摘要標籤為 partial_overlap。如果採嚴格字面讀法把重疊判為 none，標籤會變成 complementary 或 insufficient_evidence，因此這組比較屬可爭議的判斷。原問題「是同一條規範嗎」的答案是：不是同一條規範，但共享同一個以己度人的標準。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "a98096baff8146875",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "兩條原則回答同一個問題（以自己對被對待方式的意願，作為對待他人的標準），所以可比性是 same_question。共同的規範內容只有這個標準與以「人」為對象；形式上 A 是禁止（勿施於人），B 是積極義務（也要怎樣待人），因此規範重疊是 partial，不是 same。兩者可在同一個行為者身上同時遵行，相容。互補沒有正面證據：相容不足以成立互補，而正負形式的差異不是兩邊原文所說的互補面向。理由關係無法比較（A 在原文層沒有理由）。依推導規則，標籤會是 partial_overlap。結論依賴 B 的「律法和先知」怎麼讀，以及 A 的「恕」是禁令還是德目。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：「以己意為準」算不算共同規範內容有合理分歧，部分重疊、互補、證據不足三個候選並列。",
   "assessment": {
    "type": "partial_overlap",
    "rationale_zh": "兩者結構相近：都以行為者自己的意願來衡量怎樣對待他人。馬太原文明說「你們希望人怎樣對待你們」（ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι）；論語原文只有「己所不欲」，把它理解為「自己不希望被施加的事」是通行讀法（Legge 譯文補出 done to yourself），原文沒有明說，也可讀成較寬的「自己所不欲的事」。方向不同：論語是禁止（勿施於人），馬太是要求（ποιεῖτε）。〔整理者推論〕禁止與要求的義務內容和滿足條件不同：守住禁止不等於做到要求，做到要求在邏輯上也不保證守住禁止，所以兩者不等價，也不宜說成一方的範圍包含另一方。地位的來源也不同：論語是子貢問「有一言而可以終身行之者乎」，孔子以「其……乎」的委婉語氣（可讀為推度，Legge 讀為反問）答「恕」並接上此句，是問答框架下的認可，不是孔子直接宣稱；「推己及物……故可以終身行之」是朱熹集注的說明，不是原文。馬太以 γάρ 引出「這就是律法和先知」作為理由，這是指總綱、等同還是訴諸權威，屬詮釋。",
    "evidence": [
     {
      "segment_id": "analects.15.23",
      "role": "original",
      "quote": "有一言而可以終身行之者乎？"
     },
     {
      "segment_id": "analects.15.23",
      "role": "original",
      "quote": "其恕乎！己所不欲，勿施於人。"
     },
     {
      "segment_id": "analects.15.23",
      "role": "translation",
      "quote": "What you do not want done to yourself, do not do to others."
     },
     {
      "interpretation_id": "int.an1523.zhuxi",
      "quote": "推己及物，其施不窮，故可以終身行之。"
     },
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
     },
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "核心結構",
      "verdict_zh": "相近：都以自己的意欲／不欲衡量如何對待他人。馬太明說「希望人怎樣對待你們」；論語只說「己所不欲」，「被施加於己」是通行理解（Legge 譯文亦如此補出），原文未明說"
     },
     {
      "dimension_zh": "規範方向",
      "verdict_zh": "不同：論語是禁止（勿施於人），馬太是要求（ποιεῖτε）；〔整理者推論〕兩者的義務內容與滿足條件不同，遵守其一不必然滿足另一"
     },
     {
      "dimension_zh": "受話者",
      "verdict_zh": "相近：論語是回答子貢，規範措辭未點名行為者；馬太是第二人稱「你們」，本段未界定其身分"
     },
     {
      "dimension_zh": "行為對象",
      "verdict_zh": "相近：論語是「人」；馬太是 αὐτοῖς（他們），回指條件子句中「對你們做事的人」（οἱ ἄνθρωποι）。〔整理者推論〕兩者都指一般他人"
     },
     {
      "dimension_zh": "原文給的地位",
      "verdict_zh": "不同：論語是子貢問「可以終身行之」的一言，孔子以委婉語氣「其恕乎」作答並接上此句（問答框架，非直接宣稱）；馬太以 γάρ 引出「這就是律法和先知」作為理由"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": false,
    "confidence": "medium",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "第三輪修訂（2026-11-17）：論語「可以終身行之」改寫為子貢問句、孔子以委婉語氣作答的問答框架；刪去「積極版範圍較大」的說法，改為整理者推論的「義務內容與滿足條件不同」；核心結構改為「意欲／不欲」，並註明「被施加於己」是通行理解與 Legge 譯文的補足；「適用對象」拆成受話者與行為對象；證據補入論語問句、馬太完整條件子句、Legge 譯文與朱熹集注。類型未變。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.an1523.a",
 "segment_ids": [
  "analects.15.23"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "己所不欲，勿施於人（恕）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "子貢問有沒有一句話可以終身奉行；孔子以「其恕乎」作答（不是直接斷言的語氣），並說：自己不想要的，不要加在別人身上。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "有一言而可以終身行之者乎？"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "其恕乎！己所不欲，勿施於人。"
    },
    {
     "segment_id": "analects.15.23",
     "role": "translation",
     "quote": "Is not reciprocity such a word?"
    }
   ],
   "note_zh": "「其……乎」語氣委婉，可讀為推度（大概是恕吧）；Legge 作反問「Is not reciprocity such a word?」（translation 層）。兩種讀法都不是直接斷言，本條不在兩者間取捨。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子貢（問者）；行為的對象是「人」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "子貢問曰"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "勿施於人"
    },
    {
     "segment_id": "analects.15.23",
     "role": "original",
     "quote": "可以終身行之"
    }
   ],
   "note_zh": "原文沒有寫明適用條件，故 conditions_zh 留空。「可以終身行之」出自子貢的問句，孔子以「其恕乎」作答，等於隱含認可；這是奉行的時間長度，不是適用條件。規範措辭是否泛指任何行為者，屬整理者推論，見 known_issues_zh。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1523.b"
 ],
 "known_issues_zh": [
  "〔整理者推論〕「己所不欲，勿施於人」沒有點名行為者，可讀為泛指任何行為者、不限身分；這是從原文沒有限定推出的，原文沒有明說。",
  "原文的施行對象是「人」；集注作「推己及物」，用字為「物」。這是注疏層的讀法，本條（原文層）不收；集注讀法屬 clm.an1523.b 的範圍。",
  "分類：本條歸為 action_prohibition。但孔子的回答以「恕」為主，「己所不欲，勿施於人」是對恕的說明，本章也把恕當作可終身奉行的一言；集注所引尹氏稱之為「求仁之方」（注疏層）。是否另立德目或總綱原則類型，屬專案分類政策，留待專案負責人決定。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.mt0712.a",
 "segment_ids": [
  "matthew.07.12"
 ],
 "tradition": "christianity",
 "claim_type": "action_obligation",
 "title_zh": "金律：你們願意人怎樣待你們，也要怎樣待人",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "凡你們希望別人怎樣對待你們，你們也要照樣對待他們。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "translation",
     "quote": "whatever you desire for men to do to you, you shall also do to them"
    }
   ],
   "note_zh": "（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "因為這就是律法和先知。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
     }
    ],
    "note_zh": "γάρ 讓這句成為理由。它可以讀成訴諸經典權威，也可以讀成「這條原則等同或總結律法與先知」；分類由整理者保留未定。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）；對待的對象是「人」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "ὅσα ἐὰν θέλητε"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "οἱ ἄνθρωποι"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "句首 οὖν（所以）表示承接前文；本段只收 7:12，承接的內容沒有收錄。"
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

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### matthew.07.12/original
[12] Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς· οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται.

### matthew.07.12/translation
[12] Therefore whatever you desire for men to do to you, you shall also do to them; for this is the law and the prophets.

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "current.reading.shared_content[0]；current.shared_question_zh；comparability.basis_zh",
  "problem_type": "inference_as_original",
  "severity": "high",
  "explanation_zh": "共同內容寫成「以自己對『別人怎樣對待我』的意願作為標準」，並把它當成兩邊原文都有的內容。論語原文只有「己所不欲」，沒有「被施加於己」或「別人怎樣對待我」。這層意思來自 Legge 譯文補出的 done to yourself，也是通行讀法。第一版 rationale 明確說過「原文沒有明說，也可讀成較寬的『自己所不欲的事』」，第二版在 shared_question、shared_content、comparability 依據裡都拿掉了這個保留。結果是把譯文層和通行讀法當成原文層，A 方的引文也不能支持「被對待」這一半。",
  "suggested_fix_zh": "在 shared_content 和 shared_question 註明：A 原文只說「己所不欲」，「別人怎樣對待自己」是通行讀法和 Legge 譯文補出的意思。另外在 interpretive_variation 補一條 A 方較寬的讀法（凡自己不想要的事），並說明這個讀法對 same_question 和 partial 判斷的影響。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.justification_relation",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "A 在原文層沒有理由，主張 A 的 justifications 也是空陣列，所以兩邊沒有可以互相比較的理由，判成 different 等於把「一方缺理由」當成「理由不同」。依據裡又附上朱熹集注的「推己及物」作 A 方證據，這是混用層次：A 主張的讀法是 primary_text，而且「推己及物」說明的是為什麼可以終身行之，不是規範本身的理由。另外，這一維在 wf_dd89edd8-0af 的兩位盲評都判 undetermined，紀錄卻沒有把它列為 alternative。其他維度都列了盲評的不同意見，只有這一維沒列，取捨不一致。",
  "suggested_fix_zh": "改判為 undetermined（A 原文層沒有理由，無從比較），或保留 different 但說明為什麼「一方無理由」算「不同」，並把盲評的 undetermined 列為 alternative。從 evidence 移除集注引文，或明確標為注疏層、只作對照。"
 },
 {
  "reviewer": "opus",
  "where": "current.summary.candidates；current.rationale_zh",
  "problem_type": "missing_member",
  "severity": "medium",
  "explanation_zh": "候選只列了 complementary，條件是重疊 none 加上互補 supported。但紀錄自己的互補判斷是 undetermined。照推導第 9 條，重疊改為 none、其他維度不變時，標籤應該是 insufficient_evidence，不是 complementary。來源盲評（Opus）本身也說過重疊判為 none 時「標籤會變成 complementary 或 insufficient_evidence」。rationale_zh 寫「這時有人會改判為互補」，把兩種可能縮成一種，讀者會以為嚴格字面讀法只會導向互補。",
  "suggested_fix_zh": "在 candidates 補上 insufficient_evidence（normative_overlap: none，complementarity: undetermined 或 not_supported）。rationale_zh 改成「改判為互補或證據不足，取決於互補是否成立」。"
 },
 {
  "reviewer": "opus",
  "where": "current.summary.status = provisional",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "定義 §4 明確以「重疊是 partial 還是 none」為例，說合理的維度判斷不只一種時應設為 contested、label 為 null，並把有爭議的維度標為 contested。本紀錄自己承認「嚴格照字面讀時兩者管的行為不相交」，在 differences 的 scope note 和 cannot_claim 裡也直接斷言「管的行為不同」，等於認可 none 讀法合理。這樣仍標 provisional、只把 none 放在 alternative，與定義和自身論述不一致。",
  "suggested_fix_zh": "二擇一：(a) 改為 contested，label 設為 null，normative_overlap 標為 contested，並列出 partial 和 none 兩個值；(b) 保留 provisional，但在 normative_overlap 的依據中正面論證為什麼 none 不是合理讀法，同時修正 differences 和 cannot_claim 中「管的行為不同」的絕對說法。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.normative_overlap.basis_zh 與 differences[scope].note_zh、cannot_claim[0].why_zh",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "紀錄一方面說兩邊有「可以明說的共同規範內容」，所以重疊是 partial；另一方面又斷言「兩者管的是不同的行為」「一禁一令，管的行為不同」。如果管的行為不同，共同點就只剩「以己意為準」這個衡量方法。這正好觸及 partial 的排除條件：共同點只在字面相似或整理者的抽象層次。紀錄沒有說明為什麼排除條件不成立。第一版把「義務內容與滿足條件不同」標為〔整理者推論〕，第二版把它改寫成無標記的事實。",
  "suggested_fix_zh": "在 normative_overlap 依據中說明「以己意為準」為什麼算規範內容，而不只是句型或抽象。differences 和 cannot_claim 中「管的行為不同、不相交」的說法恢復〔整理者推論〕標記，並改為「字面上各管一邊，實際行為可能重疊（例如不辱人與尊重人）」之類較精確的措辭。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.comparability.alternatives[0].source",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "related_question 這個替代值的來源標為盲評 wf_dd89edd8-0af，但檔案中這次盲評的兩位評估者都判 same_question，兩份摘要也沒有提到 related_question 讀法。從檔案中看不出有任何盲評提出這個值。",
  "suggested_fix_zh": "若是整理者自己提出的，來源改為「整理者」；若確實出自盲評的完整輸出，就附上可查的具體位置。"
 },
 {
  "reviewer": "opus",
  "where": "summary.candidates[0].source、normative_overlap.alternatives[0].source",
  "problem_type": "misattribution",
  "severity": "low",
  "explanation_zh": "重疊 none 這個替代判斷標為出自盲評，但兩位盲評在 normative_overlap 都判 partial。Opus 只是以假設語氣提到「如果採嚴格字面讀法……」。標成「盲評」會讓人以為有評估者主張 none。",
  "suggested_fix_zh": "來源改為「盲評（Opus）以假設方式提及，未採此判斷」，或改標為整理者。"
 },
 {
  "reviewer": "opus",
  "where": "dimensions.justification_relation.basis_zh",
  "problem_type": "misattribution",
  "severity": "low",
  "explanation_zh": "依據說「『推己及物』『求仁之方』是朱熹集注的說法」。「求仁之方」是集注所引尹氏的話（int.an1523.yinshi），不是朱熹本人的說法。differences 那一節的歸屬是正確的，兩處互相矛盾。",
  "suggested_fix_zh": "改為「『推己及物』是朱熹集注語，『求仁之方』是集注所引尹氏語（注疏層）」。"
 },
 {
  "reviewer": "opus",
  "where": "reading.interpretive_variation[2]",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "這條說，把「律法和先知」讀成總結全部律法（含禁令），B 就可能包含 A 的禁止面，「重疊向『相同』靠近」。但 γάρ 子句是理由，不改變主句 ποιεῖτε 的規範內容。就算 B 被視為總綱，也不會讓兩者在形式和強度上相同。依 same 的必要條件（各項都相同），這個推論欠缺依據，讀者可能以為某種讀法下兩者可視為等價。",
  "suggested_fix_zh": "改成較保守的說法：此讀法只影響 B 的地位和理由的理解，不改變 B 主句的積極命令形式；要談對重疊的影響，就標明是整理者推論，並刪去「向相同靠近」。"
 },
 {
  "reviewer": "opus",
  "where": "surface_similarities[1].why_zh；side_questions.a_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "why_zh 說孔子的回答「帶推度語氣」，但主張 A 的註記明說「其……乎」可讀為推度，也可讀為反問（Legge），「本條不在兩者間取捨」。比較紀錄單取推度，違反主張的中立處理。side_questions 寫「孔子答以『恕』」，讀起來像直接斷言，也弱化了主張 A 強調的非直接斷言語氣。",
  "suggested_fix_zh": "改為「孔子以委婉的『其恕乎』作答（可讀為推度或反問）」，與主張 A 的措辭一致。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.reading.shared_content[0] 與 shared_question_zh、normative_overlap.basis_zh",
  "problem_type": "inference_as_original",
  "severity": "high",
  "explanation_zh": "共同內容寫成「以自己對『別人怎樣對待我』的意願為標準」，並把論語 15.23 原文當作 A 側證據（role: original）。但原文只有「己所不欲，勿施於人」，沒有說「被別人對待」。A 的主張卡片自己只寫「自己不想要的，不要加在別人身上」。譯文 Legge 補出 done to yourself。這個「被施加於己」的限定來自通行理解和譯文。第一版 history 明說「原文沒有明說，也可讀成較寬的『自己所不欲的事』」，第二版把這個但書丟掉了。依 partial 的必要條件，共同內容必須雙方各有引文。A 側目前只撐得起「以自己不欲的事為準」，撐不起「別人怎樣對待我」。",
  "suggested_fix_zh": "把共同內容改寫成 A 原文撐得住的較窄說法，例如「以自己想要／不想要的事，作為決定怎樣對待別人的標準」。「被別人對待」的限定要標成通行讀法或 Legge 譯文層的補足，並說明原文未明言。shared_question_zh 也要同步修改。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.comparability.basis_zh",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "basis 說「問題在兩邊原文的字面就找得到，不必上升到更抽象的層次」。但 shared_question 的措辭（自己希望或不希望別人怎樣對待自己）和兩邊 side_questions 都不一樣。A 側的問題是子貢問「有沒有一句可終身奉行的話」，B 側是「應當怎樣對待別人」。A 原文也沒有「別人對待自己」這一層。same_question 的排除條件是「只能在更抽象層次成立」，這個說法等於否認了排除條件適用，而這正是 alternatives 裡 related_question 想指出的。",
  "suggested_fix_zh": "basis 要承認共同問題是對兩邊 side_questions 的整理。同時說明 A 的字面比 shared_question 窄，為何仍可算 same_question。或者降低「字面就找得到」的語氣。"
 },
 {
  "reviewer": "sonnet",
  "where": "differences[1] (scope) 的 note_zh、cannot_claim[0] 與 [1]、rationale_zh",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "scope 的 note 和 cannot_claim 都直接斷言「兩者管的是不同的行為」「遵守一方不保證遵守另一方」「積極版範圍比消極版大不成立」。這些是整理者推論，第一版有標〔整理者推論〕，現在沒有標。而且它們和本筆紀錄自己承認未定的地方衝突。complementarity.basis 說「B 的『希望』是否涵蓋『希望別人不要對我做 X』，原文都沒有決定」。interpretive_variation 也列出一種讀法：B 涵蓋 A 的禁止。在那種讀法下 B 的範圍就是比 A 大，和 note 的否定相反。",
  "suggested_fix_zh": "把這幾條改成條件式。例如「依字面，兩者管的行為不同；若把 θέλητε 讀成也含『希望別人不要』，則 B 涵蓋 A」。恢復〔整理者推論〕標記，並把「不成立」改成「字面上沒有根據」。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.comparability.alternatives[0]、normative_overlap.alternatives[0] 的 source 欄「盲評（wf_dd89edd8-0af）」",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "這兩個備選值標為來自盲評。但 independent_checks_v2 裡兩位評估者在 comparability 都判 same_question，在 normative_overlap 都判 partial，沒有人判 related_question 或 none。none 只出現在 Opus 摘要的假設句（「如果採嚴格字面讀法…」）。related_question 在兩份盲評摘要裡都沒有出現。標成「盲評」會讓讀者以為有評估者提出過這個判斷，使反對意見看起來比實際更有支持。",
  "suggested_fix_zh": "source 改為「整理者自行提出的另一讀法」。或註明「盲評摘要僅以假設語氣提到」。只有 complementarity 的 supported／not_supported 確實各有一位評估者，可以保留盲評標示。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates 與 rationale_zh",
  "problem_type": "missing_member",
  "severity": "medium",
  "explanation_zh": "候選清單只列 complementary。但本筆紀錄自己的 complementarity 是 undetermined，Sonnet 評估者判 not_supported。依 derive 規則，只要採「重疊 none」讀法，而互補不是 supported，結果就是第 9 條的 insufficient_evidence。Opus 的盲評摘要也明說會是「complementary 或 insufficient_evidence」。候選清單漏掉這個結果，使 strict-literal 讀法看起來只通向互補。rationale 的「有人會改判為互補」同樣只講一半。",
  "suggested_fix_zh": "補一個 insufficient_evidence 候選，維度為 normative_overlap=none 且 complementarity 為 undetermined 或 not_supported。rationale 改寫為「嚴格照字面讀時，標籤會變成互補或證據不足，視互補怎麼判」。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.justification_relation（value: different）與 differences[3]（justification）",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "判為 different 的做法，是把 A 的注疏層說法（朱熹「推己及物」、尹氏「求仁之方」）和 B 的原文理由（γάρ）並列。但 basis 自己承認 A 原文層沒有給理由。兩位盲評都判 undetermined。另外，「推己及物，其施不窮，故可以終身行之」是在說為什麼可終身奉行，不是為什麼要遵守這條規範。「求仁之方」是對答案的定性，不是理由。B 的 γάρ 才是對規範本身的理由。所以這是把不同種類的東西當成「不同的理由」。basis 還把「求仁之方」寫成朱熹集注的說法，但它是集注所引的尹氏。",
  "suggested_fix_zh": "改為 undetermined，說明 A 原文層沒有理由可比。或者保留 different，但明寫「這是原文層無理由與注疏層說明之間的差別」。把「求仁之方」改記為尹氏（集注所引）。rationale 裡「理由也不同」要同步調整。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.side_questions.a_zh 與 surface_similarities[1]、interpretive_variation[1]",
  "problem_type": "readings_merged",
  "severity": "medium",
  "explanation_zh": "side_questions 把「己所不欲，勿施於人」直接說成對「恕」的說明（「並說明為」）。surface_similarities 又把 A 說成「可以終身行之」的那一言。但依原文，被問的「一言」是「恕」。claim A 的 known_issues 把「這句是對恕的說明」當作分類爭議。interpretive_variation 又把同一個讀法列成 a 側的備選讀法。同一個讀法在基底敘述裡被當成預設，在變異裡又被當成另一種讀法，讀者無法分辨。另外，「孔子帶推度語氣的回答」只採用了「其……乎」的一種讀法，而 claim A 明說本條不在推度和 Legge 的反問之間取捨。",
  "suggested_fix_zh": "side_questions 和 surface_similarities 改成中性說法，例如「孔子答『其恕乎』，接著說『己所不欲，勿施於人』」。「語氣」改成「委婉語氣（可讀為推度或反問）」。「是對恕的說明」只留在 interpretive_variation。"
 },
 {
  "reviewer": "sonnet",
  "where": "surface_similarities[0]",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "「兩者常被並稱為『金律』」是外部常識，來源文本和檔案裡沒有任何證據。只有 B 的主張標題用了「金律」，A 的標題沒有。這句話放在「表面相似」裡，等於默認「並稱」是歷史事實。",
  "suggested_fix_zh": "改成「本資料庫把 B 稱為『金律』；後世也常把 A 與 B 相提並論（需外部來源）」。或刪除，只保留「這個名稱不是原文所有」的提醒。"
 },
 {
  "reviewer": "sonnet",
  "where": "differences[0] (form) 的 b_zh「ποιεῖτε，命令式」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "ποιεῖτε 的第二人稱複數現在式，直陳式和命令式同形。「命令式」是依上下文所作的讀法，不是詞形本身顯示的。紀錄把詞形當證據，一般讀者會以為希臘文詞形已經證明這是命令。",
  "suggested_fix_zh": "改為「ποιεῖτε（通行讀為命令；詞形同時可為直陳式）」。或只以整句的規範語氣為依據。"
 },
 {
  "reviewer": "sonnet",
  "where": "interpretive_variation[2] 與 [0] 的 effect_zh；dependence.notes_zh",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "[0] 和 [2] 都假設 B 涵蓋 A 的禁止面。[0] 說「重疊仍是部分」，[2] 說「重疊向『相同』靠近」。兩者結論不一致。就算 B 涵蓋 A，A 也只管禁止，B 還有積極要求，所以不會變成 same。dependence.interpretation_dependent 為 true，但 notes_zh 為 null。",
  "suggested_fix_zh": "統一 [0] 與 [2] 的效果說法，說明為何仍不是 same。在 notes_zh 簡述結論依賴哪幾個讀法。"
 }
]
```
