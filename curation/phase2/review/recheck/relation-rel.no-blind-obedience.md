# Content review: comparison rel.no-blind-obedience

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.no-blind-obedience",
 "a": "clm.an0205.b",
 "b": "clm.m4a26.b",
 "question_zh": "（傳統內部、跨詮釋社群）朱熹讀論語「無違」與趙岐列「三不孝」，對「順從父母」的看法一致嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": "依從父母（命令或心意）本身，是否就算孝？",
  "dimensions": {
   "comparability": {
    "value": "same_question",
    "basis_zh": "比較限縮到一個子問題：依從父母本身算不算孝。兩邊各有一段文字直接處理它：朱熹說孔子擔心孟懿子把「從親之令」當成孝；趙岐把「阿意曲從，陷親不義」列為不孝。兩邊原則的其餘部分（無違的完整意思、三不孝的另兩項）不在比較範圍內。",
    "alternatives": [
     {
      "value": "related_question",
      "basis_zh": "看整條原則：朱熹回答「無違」是什麼，趙岐回答哪些行為算不孝；兩個問題沒有誰明確包含誰。這個案例落在定義的空隙：兩邊各有一部分回答同一個整理者挑出的子問題。",
      "source": "整理者"
     }
    ],
    "evidence": [
     {
      "interpretation_id": "int.an0205.zhuxi.fanchi",
      "quote": "而以從親之令為孝",
      "side": "a"
     },
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "阿意曲從，陷親不義",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "partial",
    "basis_zh": "兩邊都不把單純依從父母直接等同於孝：朱熹說孔子擔心孟懿子以從親之令為孝（「不可把順從當孝」是整理者由此推出的）；趙岐把導致陷親不義的曲從列為不孝。差異：朱熹談的是「親之令」（命令），標準是正面的禮與理；趙岐談的是「阿意曲從」（迎合心意、委曲遷就），以「陷親不義」為成立要件。",
    "alternatives": [
     {
      "value": "none",
      "basis_zh": "若不計整理者推出的否定句，朱熹說的只是事親一於禮的正面標準，與趙岐有條件的禁止沒有實質交集。",
      "source": "整理者（依盲評提出的顧慮推演；兩位盲評實際都判部分重疊）"
     },
     {
      "value": "undetermined",
      "basis_zh": "朱熹的「理」與趙岐的「義」是否同一標準，需要另加推論才能對齊。",
      "source": "整理者（依盲評提出的顧慮推演；兩位盲評實際都判部分重疊）"
     }
    ]
   },
   "compatibility": {
    "value": "compatible",
    "basis_zh": "整理者建構的共同情境：父母的意旨會使其陷於不義。依朱熹，事親以不背於理為準（〔整理者推論〕由此不以從親之令為孝）；依趙岐，曲從而陷親不義是不孝。在這個情境下，兩者的標準都不支持曲從，這需要先對齊「理」與「義」。父母的要求合禮的情境，兩邊文字都沒有直接處理。"
   },
   "complementarity": {
    "value": "undetermined",
    "basis_zh": "朱熹給出正面的標準（禮、理），趙岐給出不孝的一種情形；但要說兩者互相補足，需要把「不背於理」與「不陷親不義」連起來，兩位注者都沒有這樣做。重疊判為部分，這一維不影響摘要。",
    "alternatives": [
     {
      "value": "supported",
      "basis_zh": "朱熹提供判準，趙岐提供反面案例，合起來不需改寫任何一方。",
      "source": "盲評 claude-opus-5-5（wf_dd89edd8-0af）"
     },
     {
      "value": "not_supported",
      "basis_zh": "共同點是重疊，不是各補一面。",
      "source": "盲評 claude-sonnet-5-5（wf_dd89edd8-0af）"
     }
    ]
   },
   "justification_relation": {
    "value": "undetermined",
    "basis_zh": "趙岐沒有為第一項給理由（「於禮有不孝者三事」只是整份清單的框架）；朱熹的理由是禮即理之節文。",
    "alternatives": [
     {
      "value": "partly_shared",
      "basis_zh": "兩邊都以禮為框架：朱熹「禮，即理之節文也」，趙岐「於禮有不孝者三事」。",
      "source": "盲評 claude-opus-5-5（wf_dd89edd8-0af）"
     }
    ]
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": true,
   "notes_zh": "趙岐的不孝只在「陷親不義」時成立；若改用論語 2.5 的字面讀法（Legge：not being disobedient），結論需要重新檢查。"
  },
  "summary": {
   "label": "partial_overlap",
   "status": "provisional",
   "candidates": [
    {
     "label": "insufficient_evidence",
     "basis_zh": "若不計整理者從朱注推出的否定句，或認為「理」與「義」無法對齊，重疊只能判為無或無法判定，摘要變成證據不足。",
     "source": "整理者（依盲評提出的顧慮推演）",
     "dimensions": {
      "normative_overlap": "undetermined",
      "complementarity": "undetermined"
     }
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "孔子答孟懿子「無違」，是什麼意思？（朱熹的讀法）",
    "b_zh": "孟子說「不孝有三」，是哪三項？（趙岐注，經朱熹集注轉引）"
   },
   "shared_content": [
    {
     "statement_zh": "兩邊都不把單純依從父母直接等同於孝：朱熹說孔子擔心孟懿子會錯意、以從親之令為孝（「不可把順從當孝」是整理者由此推出的）；趙岐把迎合父母、使父母陷於不義的曲從列為不孝。",
     "why_zh": "「依從父母」是整理者對「從親之令」與「阿意曲從」的概括；兩者並不相同（見差異）。",
     "evidence": [
      {
       "interpretation_id": "int.an0205.zhuxi.fanchi",
       "quote": "恐其失指，而以從親之令為孝",
       "side": "a"
      },
      {
       "interpretation_id": "int.m4a26.zhaoqi",
       "quote": "阿意曲從，陷親不義，一也",
       "side": "b"
      }
     ]
    }
   ],
   "surface_similarities": [
    {
     "statement_zh": "兩邊都以「禮」為框架。",
     "why_zh": "朱熹以禮為事親的標準並說明禮與理的關係；趙岐只用「於禮」作為列舉的框架，沒有說明禮的內容。用法是否相同無法判定。",
     "evidence": [
      {
       "segment_id": "analects.02.05",
       "role": "commentary",
       "quote": "禮，即理之節文也。",
       "side": "a"
      },
      {
       "interpretation_id": "int.m4a26.zhaoqi",
       "quote": "於禮有不孝者三事",
       "side": "b"
      }
     ]
    }
   ],
   "differences": [
    {
     "aspect": "addressee",
     "a_zh": "對象是「親之令」：父母的命令。",
     "b_zh": "對象是「阿意曲從」：迎合父母心意、委曲遷就（「阿」「曲」本身帶貶義）。",
     "evidence": [
      {
       "interpretation_id": "int.an0205.zhuxi.fanchi",
       "quote": "以從親之令為孝",
       "side": "a"
      },
      {
       "interpretation_id": "int.m4a26.zhaoqi",
       "quote": "阿意曲從",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "form",
     "a_zh": "對「無違」的正面詮釋，加上說明孔子為何告訴樊遲。",
     "b_zh": "不孝清單三項中的第一項；趙注另說三者之中以無後為最重。",
     "evidence": [
      {
       "interpretation_id": "int.an0205.zhuxi.wuwei",
       "quote": "無違，謂不背於理。",
       "side": "a"
      },
      {
       "segment_id": "mencius.4A.26",
       "role": "commentary",
       "quote": "三者之中，無後為大。",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "scope",
     "a_zh": "涵蓋生、死、葬、祭整個事親過程。",
     "b_zh": "只在「陷親不義」時成立；另有不為祿仕、不娶無子兩項。",
     "evidence": [
      {
       "interpretation_id": "int.m4a26.zhaoqi",
       "quote": "家貧親老，不為祿仕，二也",
       "side": "b"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "a",
     "reading_zh": "論語 2.5 依 Legge 的字面讀法：「無違」是不違抗（not being disobedient）",
     "effect_zh": "與朱熹「防誤作從親之令」的方向不同；是否與趙岐衝突，需要另外檢查。",
     "claim_id": "clm.an0205.a"
    },
    {
     "side": "b",
     "reading_zh": "把「阿意曲從」讀成順從本身就是不孝",
     "effect_zh": "比趙岐的條件式（陷親不義）更強，與朱熹「事之以禮」的強度不同。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "朱熹與趙岐一致主張不要順從父母。",
     "why_zh": "朱熹的否定面是整理者的推論；趙岐的禁止只限「陷親不義」。"
    },
    {
     "statement_zh": "朱熹注論語時採用了趙岐的三不孝。",
     "why_zh": "兩條出自不同章節，朱熹在孟子處只引「趙氏曰」，沒有就第一項表態。"
    },
    {
     "statement_zh": "兩個詮釋社群各自獨立得出相同結論。",
     "why_zh": "趙岐的說法本輪只見於朱熹集注的轉引，兩條材料都經朱熹之手，獨立性有限。"
    }
   ]
  },
  "rationale_zh": "同一傳統內兩條不同來源的讀法，在「依從父母本身算不算孝」這個子問題上方向一致：朱熹說孔子擔心孟懿子以從親之令為孝，趙岐把曲從而陷親不義列為不孝。但兩邊說的對象不同（命令／迎合心意），趙岐有條件，朱熹的否定面是整理者推出的，而且趙岐說只經朱熹集注轉引、獨立性有限，所以標為暫定的部分重疊。",
  "evidence": [
   {
    "interpretation_id": "int.an0205.zhuxi.fanchi",
    "quote": "而以從親之令為孝",
    "side": "a"
   },
   {
    "interpretation_id": "int.m4a26.zhaoqi",
    "quote": "阿意曲從，陷親不義",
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
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "partial_overlap",
    "confidence": "medium"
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
     "agent_id": "a78ec533f0d021bbf",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "supported",
      "justification_relation": "partly_shared"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "兩條主張都回答「順從父母本身是否就算孝」。朱熹把「無違」讀為「不背於理」，並警示不可「以從親之令為孝」；趙岐把「阿意曲從，陷親不義」列為三不孝之一。兩邊有共同規範內容：背離禮義的順從不算孝，判斷以禮為準。但在對象（命令／迎合心意）、條件（不背於理／陷親不義）、形式（警示誤解／明列不孝並排序，無後為大）、範圍上都有差異，所以重疊程度為部分重疊。在檢查過的共同情境中可以同時遵行，所以相容；雙方各補上判準（理、禮）和成立要件（陷親不義），所以互補有正面證據，但這依賴「理」與「義」的概念對齊，以及朱熹否定順從這一句屬整理者推論。理由部分相同，雙方都訴諸禮。依維度推導的摘要標籤為 partial_overlap；如果把朱注那句只讀成教學情境的說明，可比性與重疊的判斷都會減弱。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "ab4b6790ff9fb2e7a",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "這一組在「順從父母的意旨是否等於孝」這個子問題上有交會：A 以朱熹讀「無違」為「不背於理」，並防「以從親之令為孝」，B 把「阿意曲從，陷親不義」列為不孝。兩者相關但不是同一問題，因為 B 整體是不孝清單，A 整體是事親的標準。共同規範內容只到「單純順從不等於孝」，B 以「陷親不義」為條件，A 無此限定，且 A 的否定面是整理者推論，所以是部分重疊；沒有被一方否定另一方的要求，故相容。但互補沒有正面證據：要把兩者連起來，需要自行對齊「理」與「不義」。理由關係因 B 第一項沒有給理由而無法判定。結論高度依賴讀法：Legge 式字面讀「不違抗」或把「阿意曲從」讀成順從本身不孝，都會改變結果。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：類型不變，可比性改為相關問題，標為暫定。",
   "assessment": {
    "type": "partial_overlap",
    "rationale_zh": "兩條詮釋在「順從親命不能直接算孝」這一點上相通，但規範強度、層級與範圍都不同。趙岐明文把「阿意曲從，陷親不義」列為三不孝的第一項，成立要件是使父母陷於不義，並不是說順從本身就是不孝。朱熹則說孔子擔心孟懿子「失指」，誤「以從親之令為孝」，所以告訴樊遲來闡明；〔整理者推論〕由此可推出朱熹不把順從親命直接等同於孝，但朱熹沒有用否定句直說，也沒有說順從是不孝。層級上，朱注以「不背於理」解「無違」，這是回答孟懿子「問孝」的總括說法；經文以生、死、祭三事「以禮」說明，朱注說「生事葬祭，事親之始終具矣」，並說孔子當時藉此警示僭禮的三家。趙岐的阿意曲從則只是並列三項不孝之一，另兩項是家貧親老而不為祿仕、不娶無子。〔整理者說明〕「順從親命」是整理者的概括，兩邊原文分別作「從親之令」與「阿意曲從」。趙岐說本輪只見於朱熹集注轉引，朱熹對這一項沒有另加評論；兩條材料都出自集注，不宜當作兩個社群各自獨立的印證，也不能推定朱熹贊同這一項。",
    "evidence": [
     {
      "interpretation_id": "int.an0205.zhuxi.fanchi",
      "quote": "恐其失指，而以從親之令為孝"
     },
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "謂阿意曲從，陷親不義，一也"
     },
     {
      "interpretation_id": "int.an0205.zhuxi.wuwei",
      "quote": "無違，謂不背於理。"
     },
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
     },
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "生事葬祭，事親之始終具矣。"
     },
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "是時三家僭禮，故夫子以是警之"
     },
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"
     },
     {
      "segment_id": "mencius.4A.26",
      "role": "commentary",
      "quote": "趙氏曰：「於禮有不孝者三事"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "順從親命（朱：「從親之令」；趙：「阿意曲從」）能否直接算孝",
      "verdict_zh": "大致一致：趙岐明文列為不孝（以「陷親不義」為要件）；朱熹說以從親之令為孝是「失指」，其否定之意屬〔整理者推論〕，朱熹未直說"
     },
     {
      "dimension_zh": "規範強度與條件",
      "verdict_zh": "不同：趙岐列為不孝，屬禁止性，條件是「陷親不義」；朱熹只指出那是對「無違」的誤讀，屬解釋性糾正，標準是「不背於理」與經文的「以禮」，沒有說順從本身是不孝"
     },
     {
      "dimension_zh": "層級",
      "verdict_zh": "不同：朱熹的「無違」是回答「問孝」的總括說法；趙岐的阿意曲從只是並列三項不孝的第一項"
     },
     {
      "dimension_zh": "情境與其餘範圍",
      "verdict_zh": "不同：朱熹說孔子當時藉此警示僭禮的三家（又說語意「若不專為三家發」），內容涵蓋生事、死葬、祭；趙岐另列「家貧親老，不為祿仕」與「不娶無子，絕先祖祀」，朱熹這一側沒有對應內容"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": true,
    "confidence": "medium",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "第三輪修訂：類型 partial_overlap 不變。理由與維度改為：朱熹一側「不以順從為孝」標為整理者推論；「盲目順從」改用原文措辭；刪去「兩個詮釋社群收斂」，改註明趙岐說只經朱熹集注轉引、獨立性有限；新增「規範強度與條件」「層級」「情境」三個維度；朱熹引文補上「恐其失指」，並加入範圍差異的證據。context_dependent 改為 true，因趙岐第一項以「陷親不義」為要件，朱注又有三家僭禮的情境。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.an0205.b",
 "segment_ids": [
  "analects.02.05"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "朱熹：「無違」是不背於理，並防誤作從親之令",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0205.zhuxi.wuwei",
   "int.an0205.zhuxi.fanchi",
   "int.an0205.hushi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹（含所引胡氏）"
 },
 "principle": {
  "statement_zh": "朱熹讀「無違」為不背於理。事親要自始至終一於禮而不苟（經文：生，事之以禮；死，葬之以禮，祭之以禮）。孔子因孟懿子未達而不能問，恐他會錯意、以從親之令為孝，所以告訴樊遲來闡明。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0205.zhuxi.wuwei",
     "quote": "無違，謂不背於理。"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "人之事親，自始至終，一於禮而不苟"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    },
    {
     "interpretation_id": "int.an0205.zhuxi.fanchi",
     "quote": "夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。"
    }
   ],
   "note_zh": "「要……以禮」的規範語氣來自經文孔子對「何謂也」的回答；朱注「一於禮而不苟」是對這個回答的概括。「不能問」照朱注保留，不改寫成「不再問」。"
  }
 },
 "justifications": [
  {
   "statement_zh": "朱注：禮是理的節文。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "禮，即理之節文也。"
     }
    ]
   },
   "kind": "conceptual_definition"
  },
  {
   "statement_zh": "胡氏：人想孝親的心雖無窮，分卻有限；可以做而不做，與不可以做卻去做，同樣是不孝；所謂「以禮」，只是做自己所得為（可以做）的事。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "心雖無窮，而分則有限。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "得為而不為，與不得為而為之，均於不孝。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "所謂以禮者，為其所得為者而已矣。"
     }
    ],
    "note_zh": "「分」保留原字，可理解為分限；「得為／不得為」譯作「可以做／不可以做」，不譯成「應該做」。"
   },
   "kind": "other"
  },
  {
   "statement_zh": "朱注：事親自始至終一於禮而不苟，就是尊親到了極致。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "人之事親，自始至終，一於禮而不苟，其尊親也至矣。"
     }
    ],
    "note_zh": "「其尊親也至矣」是朱熹的評價語，不是因果後果，所以列為理由，不列在 claimed_consequences。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "朱熹以為孔子當時是藉此警示僭禮的三家；又說語意渾然，「若」不專為三家而發，並說這就是它所以為聖人之言。直接問孝的是孟懿子（朱注：魯大夫仲孫氏）。",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "孟懿子，魯大夫仲孫氏"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "是時三家僭禮，故夫子以是警之"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "然語意渾然，又若不專為三家發者，所以為聖人之言也。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an0205.a"
 ],
 "known_issues_zh": [
  "〔整理者推論〕由朱注「恐其……以從親之令為孝」可推出「不可把順從親命直接當成孝」；朱熹沒有用這個否定句式直說。",
  "〔整理者定位〕「禮即理之節文」屬朱熹的理學概念框架；孔子原文沒有「理」字。",
  "〔整理者推論〕經文用「以禮」解釋「無違」，朱注用「不背於理」解釋「無違」，又說「禮，即理之節文也」；把「依禮」和「不背於理」等同起來是整理者的連結，朱熹沒有直接這樣說。",
  "〔整理者推論〕朱注只說語意「若不專為三家發」，並泛說「人之事親」；說這段話可通於一般事親者是整理者的概括，朱熹沒有明說適用對象擴及何人。朱注也沒有明說仲孫氏屬於三家。",
  "附譯（Legge）把「無違」譯作 \"not being disobedient\"，是字面「不違抗」的讀法；朱熹改讀為「不背於理」，並明說要防止「以從親之令為孝」。兩種讀法並存，本主張只記朱熹一系；其他讀法見 alternatives（clm.an0205.a）。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.m4a26.b",
 "segment_ids": [
  "mencius.4A.26"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子；無後為大",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.m4a26.zhaoqi"
  ],
  "community": "ic-zhaoqi-zhangju",
  "label_zh": "趙岐（經朱熹轉引）"
 },
 "principle": {
  "statement_zh": "依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。三者之中，無後最重。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"
    },
    {
     "segment_id": "mencius.4A.26",
     "role": "commentary",
     "quote": "三者之中，無後為大。"
    }
   ],
   "note_zh": "「三者之中，無後為大」在集注所引趙氏語內，但 int.m4a26.zhaoqi 的節錄沒有收這句，故改引集注原文。"
  }
 },
 "justifications": [
  {
   "statement_zh": "趙岐以「絕先祖祀」說明第三項「不娶無子」為何屬不孝。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "不娶無子，絕先祖祀"
     }
    ],
    "note_zh": "這只說明第三項為何是不孝。趙注「三者之中，無後為大」為何把無後排為最重，注文沒有明說；不可把排序理由直接歸於「絕先祖祀」。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": "第一項以「陷親不義」為成立要件：曲從而使父母陷於不義，才算不孝。第二項以「家貧親老」為條件：在此情況下不為祿仕，才算不孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "阿意曲從，陷親不義"
    },
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "家貧親老，不為祿仕"
    }
   ],
   "note_zh": "條件出自趙注；孟子原文本身沒有說明適用條件。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "後嗣負有延續祖先祭祀的責任。",
   "support": {
    "status": "interpretive",
    "layer": "model_inference",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "不娶無子，絕先祖祀，三也。"
     }
    ],
    "note_zh": "隱含前提：由趙注把「不娶無子，絕先祖祀」列為不孝推得；趙注與朱注都沒有明說這是後嗣的「責任」。"
   },
   "kind": "social_order"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m4a26.a",
  "clm.m4a26.c"
 ],
 "known_issues_zh": [
  "趙注第一項的成立要件是「陷親不義」：迎合父母心意、委曲順從，以致使父母陷於不義，才列為不孝；並不是說順從本身就是不孝。",
  "本條只記錄趙岐對「三不孝」的列舉與排序。孟子原文舜「不告而娶」、朱注「不告者權也」以及范氏「父非瞽瞍，子非大舜」的限定，屬集注的讀法（ic-zhuxi-jizhu），本條不收；是否由 alternatives 中的 clm.m4a26.a 或 clm.m4a26.c 處理，本輪材料無法確認。",
  "〔整理者推論〕claim_type 標為 action_prohibition，是把趙注「列為不孝」當作隱含的禁止；三不孝本身是對「何者為不孝」的列舉。類型是否該改，屬分類體系問題，留給專案負責人決定。"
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

### analects.02.05/original
孟懿子問孝。子曰：「無違。」樊遲御，子告之曰：「孟孫問孝於我，我對曰『無違』。」樊遲曰：「何謂也？」子曰：「生，事之以禮；死，葬之以禮，祭之以禮。」

### analects.02.05/translation
Chapter V. 1. Mang I asked what filial piety was. The Master said, "It is not being disobedient." 2. Soon after, as Fan Ch'ih was driving him, the Master told him, saying, "Mang-sun asked me what filial piety was, and I answered him,—'not being disobedient.'" 3. Fan Ch'ih said, "What did you mean?" The Master replied, "That parents, when alive, be served according to propriety; that, when dead, they should be buried according to propriety; and that they should be sacrificed to according to propriety."

### analects.02.05/commentary
孟懿子，魯大夫仲孫氏，名何忌。無違，謂不背於理。
樊遲，孔子弟子，名須。御，為孔子御車也。孟孫，即仲孫也。夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。
生事葬祭，事親之始終具矣。禮，即理之節文也。人之事親，自始至終，一於禮而不苟，其尊親也至矣。是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者，所以為聖人之言也。◯ 胡氏曰：「人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」

### mencius.4A.26/original
孟子曰：「不孝有三，無後為大。舜不告而娶，為無後也，君子以為猶告也。」

### mencius.4A.26/translation
Mencius said, 'There are three things which are unfilial, and to have no posterity is the greatest of them. Shun married without informing his parents because of this, lest he should have no posterity. Superior men consider that his doing so was the same as if he had informed them.'

### mencius.4A.26/commentary
趙氏曰：「於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。三者之中，無後為大。」
為無之為，去聲》。舜告焉則不得娶，而終於無後矣。告者禮也。不告者權也。猶告，言與告同也。蓋權而得中，則不離於正矣。范氏曰：「天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0205.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.05)
人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。

### int.an0205.zhuxi.fanchi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。

### int.an0205.zhuxi.wuwei  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
無違，謂不背於理。

### int.m4a26.fanshi  (interpreter: 范氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。

### int.m4a26.zhaoqi  (interpreter: 趙岐（東漢）——本輪只經朱熹集注轉引; community: ic-zhaoqi-zhangju; location: mencius.4A.26)
於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。

### int.m4a26.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
告者禮也。不告者權也。


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "current.dimensions.normative_overlap.alternatives（none、undetermined）與 summary.candidates[0] 的 source",
  "problem_type": "misattribution",
  "severity": "high",
  "explanation_zh": "這兩個替代值和「insufficient_evidence」候選標籤都標註來源為「盲評（wf_dd89edd8-0af）」。但 independent_checks_v2 記錄的這次盲評中，兩位評估者的 normative_overlap 都是 partial，derived_label 都是 partial_overlap。兩人的摘要只在討論互補（complementarity）時提到「理」與「義／不義」需要對齊，沒有人把重疊判為 none 或 undetermined。所以候選標籤及其依據找不到盲評來源，等於替整理者自己提出的疑慮掛上盲評的名義，看起來像是外部提出的反對意見。",
  "suggested_fix_zh": "把這兩個替代值和候選標籤的 source 改為「整理者」。如果它們是盲評摘要的延伸推論，就註明「整理者據盲評摘要中有關理／義對齊的說法延伸」。如果整理者不認為這是合理的反對意見，就刪掉候選標籤，並重新檢討 status 該維持 provisional 還是改為 settled。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.justification_relation（缺 alternatives）",
  "problem_type": "underclaim",
  "severity": "medium",
  "explanation_zh": "同一次盲評中，claude-opus-5-5 把理由關係判為 partly_shared（「雙方都訴諸禮」），但這一維沒有列任何替代值。basis 說「趙岐沒有為第一項給理由」，卻沒有處理趙注開頭「於禮有不孝者三事」把整份清單放在「禮」底下的事實。紀錄自己在 surface_similarities 中也承認趙岐「用禮引出不孝的清單」。只選擇性列出部分盲評的不同意見，候選清單就不完整。",
  "suggested_fix_zh": "新增替代值 partly_shared，source 為盲評 wf_dd89edd8-0af，依據是兩邊都以禮為框架（朱：一於禮而不苟／禮即理之節文；趙：於禮有不孝者三事）。basis 也要說明為什麼整理者認為「於禮」只是分類框架、不算第一項的理由。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.surface_similarities[0].evidence（side a）",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "這一條說「兩邊都出現『禮』字」，但 A 側引文是「無違，謂不背於理。」，裡面是「理」字，不是「禮」字。引文無法支持說法，讀者還可能把理和禮混為一談，而紀錄本身已提醒把兩者等同是整理者的連結。",
  "suggested_fix_zh": "A 側引文改用含「禮」字的句子，例如集注「人之事親，自始至終，一於禮而不苟」或「禮，即理之節文也」。如果要用經文的「生，事之以禮」，就要註明那是孔子原文，不是朱注。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.surface_similarities[0].why_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「同字不同用」把兩邊的「禮」判成只是字面相似。可是兩邊的「禮」都是規範標準：朱熹以禮衡量事親的方式；趙岐以「於禮」作為判定不孝的依據。說成純屬表面相似證據不足，和盲評（Opus）「雙方都訴諸禮」的看法也相左。",
  "suggested_fix_zh": "改寫成較中性的說法：兩邊都以禮為準，但一方用來說明怎樣做才對，另一方用來列出不孝的情形。這是否算共同理由屬於可爭議的問題，要連到 justification_relation 的替代值。如果維持「表面相似」的判斷，就要說明理由。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.differences[0].b_zh",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "「並排在『無後』之後」與原文不符。趙注列舉順序是「阿意曲從，陷親不義，一也」，阿意曲從排在第一，無後是第三項。原文只說「三者之中，無後為大」，是指輕重，不是位置。讀者會以為阿意曲從在列舉中排在無後後面。",
  "suggested_fix_zh": "改為「不孝清單三項中的第一項；趙注另說三者之中無後最重」。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.comparability.basis_zh（related_question）",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "定義中 related_question 的必要條件是「有一方的問題明確包含或預設另一方的問題」。basis 給的理由卻是「兩邊都只有一部分在回答這個問題」，也就是兩邊都碰到同一個子問題，這不是定義的條件。side_questions 列出的兩個問題（「無違」是什麼意思、哪三項不孝）也沒有誰包含或預設誰。照現有定義，這個判斷沒有成立依據。",
  "suggested_fix_zh": "在 basis 中依定義說明哪一方的問題包含或預設另一方的問題。如果說不出來，就說明這個案例落在定義的空隙（兩邊都只有部分回答同一子問題），並把 same_question 當作同樣有力的候選，或者回報定義需要補充。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.compatibility.basis_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "basis 寫「依朱熹，事親不背於理、不以從親之令為孝……兩者都要求不曲從」。但claim A 的 known_issues 已註明，「不可把順從親命當成孝」這個否定句是整理者推論，朱熹沒有直說；朱熹也沒有用「不曲從」這類措辭提出要求。這裡把推論直接寫成「依朱熹」，又說兩者都「要求不曲從」，把整理者的連結呈現成朱熹的主張，和 cannot_claim 第一條自相矛盾。",
  "suggested_fix_zh": "改為「依朱熹，事親以不背於理為準；〔整理者推論〕由此不以從親之令為孝」。「兩者都要求不曲從」改為「在此情境下，依朱熹的禮／理標準與趙岐的不孝條件，都不支持曲從」，並註明這需要對齊理與義。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.shared_content[0].statement_zh；current.rationale_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "shared_content 是給一般讀者看的內容。這裡把「順從父母的意旨，不能直接當成孝」寫成雙方共同陳述，沒有標出 A 側是整理者推論（只在維度 basis 裡提到）。另外，「朱熹說孔子擔心有人以從親之令為孝」中的「有人」，原文是「恐其失指」，「其」指孟懿子，擴大成泛指任何人，會讓讀者以為朱熹在說一般的警語。",
  "suggested_fix_zh": "在 statement_zh 裡加上〔整理者推論〕標記，例如「朱熹說孔子擔心孟懿子會錯意，以從親之令為孝（不可把順從當孝是整理者由此推出）」。「有人」改為「孟懿子」。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.shared_content[0] 與 shared_question_zh（「順從父母的意旨」）；differences",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "朱注的對象是「從親之令」（聽從父母的命令），趙注是「阿意曲從」（迎合父母心意、委曲順從，帶有阿諛的貶義）。紀錄把兩者合寫成「順從父母的意旨」，沒有說明這是整理者的概括（第一版 history 曾經標明）。差異清單也沒有列出這個對象和態度上的差異，而 Opus 盲評明確指出了「對象（命令／迎合心意）」不同。",
  "suggested_fix_zh": "在 shared_content 或 normative_overlap.basis 中註明「順從父母的意旨」是整理者對「從親之令」與「阿意曲從」的概括。differences 新增 aspect「對象」：A 是親之令，B 是阿意（迎合心意）並曲從，兩邊各附引文。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.interpretive_variation[1].effect_zh",
  "problem_type": "misattribution",
  "severity": "low",
  "explanation_zh": "「與朱熹『事之以禮』的強度不同」：「事之以禮」是論語經文中孔子的話，不是朱注，朱注的對應說法是「一於禮而不苟」。另外，effect_zh 只說「比原意更強」，沒有說這個讀法會讓哪個維度怎樣改變（定義要求說明結論怎樣改變）。「原意」也把整理者對趙注的讀法說成唯一原意。",
  "suggested_fix_zh": "改為「與經文『事之以禮』及朱注『一於禮而不苟』……」，寫明會影響哪一維，例如重疊仍為 partial，但條件差異消失或強度差異擴大。「比原意更強」改為「比趙注明文的條件（陷親不義）更強」。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.interpretive_variation[0].effect_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「與趙岐『不可曲從』至少有張力」用引號標示「不可曲從」，好像是趙岐原文，但趙注原文是「阿意曲從，陷親不義，一也」，沒有「不可曲從」這幾個字。",
  "suggested_fix_zh": "拿掉引號，或改引原文：「與趙岐把『阿意曲從，陷親不義』列為不孝至少有張力」。"
 },
 {
  "reviewer": "opus",
  "where": "question_zh（「跨詮釋社群」）、rationale_zh；cannot_claim（缺項）",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "第一版評估明確說明，趙岐說本輪只經朱熹集注轉引，兩條材料都出自集注，不宜當作兩個社群各自獨立的印證（Claim B 的 label_zh 也標「經朱熹轉引」）。現行版本的 question_zh 強調「跨詮釋社群」，rationale 說「兩條不同來源」，卻刪掉了獨立性有限這個限定，cannot_claim 也沒有對應項。讀者容易把「方向一致」理解成兩個社群獨立收斂。",
  "suggested_fix_zh": "cannot_claim 新增一條：「兩個詮釋社群各自獨立得出相同結論」，why_zh 寫「趙岐說本輪只見於朱熹集注轉引，獨立性有限」。rationale_zh 也補上這句限定。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.differences[1]（scope）",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "A 側「涵蓋生、死、葬、祭整個事親過程」沒有附引文。B 側「只在『陷親不義』時成立」也只附了「家貧親老，不為祿仕」，沒有附「陷親不義」的引文。定義要求 differences 雙方都要有引文，互補判斷的條件 (3) 也要依賴這些引文。",
  "suggested_fix_zh": "A 側補上「生事葬祭，事親之始終具矣」或經文「生，事之以禮；死，葬之以禮，祭之以禮」。B 側補上「阿意曲從，陷親不義」。"
 },
 {
  "reviewer": "opus",
  "where": "current.summary（status 與 candidates）",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "候選標籤的 basis 說重疊「只能判為無或無法判定」，但 candidates.dimensions 只列 normative_overlap: undetermined，沒有列 none 這條路徑（none＋compatible＋complementarity undetermined 依第 9 條同樣導出 insufficient_evidence）。此外，如果整理者認為 none／undetermined 是合理判斷，依第 4 節應該標 contested；如果不認為合理，就不該列為候選。現在的寫法介於兩者之間，而且來源有誤（見第一項）。",
  "suggested_fix_zh": "先釐清這些替代值的實際來源與合理性：不合理就刪掉候選，保留 provisional 或改為 settled；合理就把 normative_overlap 標為 contested，並分別列出 none 與 undetermined 兩條導出路徑。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.surface_similarities[0]（「兩邊都出現『禮』字」）",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "此項聲稱兩邊都出現「禮」字，但 a 側引文是「無違，謂不背於理。」，裡面只有「理」，沒有「禮」字，引文撐不起該陳述。另外，說「同字不同用」也沒有依據：趙岐「於禮有不孝者三事」是以禮為判準來列舉不孝，朱熹是以禮為事親的標準，形式上很接近。記錄自己又把 justification_relation 判為「無法比較」，同時卻斷言兩處用法不同，內部不一致。Opus 盲評還把這一點當成「理由部分相同」。",
  "suggested_fix_zh": "a 側改引集注原文「人之事親，自始至終，一於禮而不苟」或「禮，即理之節文也」。「同字不同用」改成有限定的說法，例如「兩邊都以禮為判準，但趙岐只用『於禮』作為列舉的框架，沒有說明禮的內容，用法是否相同無法判定」。同時考慮在 justification_relation 補上 partly_shared 作為 alternative。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[0]（aspect: form，b_zh「並排在『無後』之後」）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "趙注的順序是：阿意曲從為「一」，家貧親老不為祿仕為「二」，不娶無子為「三」，最後才說「三者之中，無後為大」。阿意曲從排在第一項，在列舉順序上先於無後，不是「之後」。若想表達的是重要性排序，「無後為大」是把無後排在最重，這一項較輕，但「排在之後」會讓人以為列舉順序。所附引文「三者之中，無後為大」只支持輕重排序，不支持「排在之後」。",
  "suggested_fix_zh": "改寫為「三項不孝並列中的第一項；趙注另說三者之中以無後為最重，阿意曲從在輕重上不及無後」，或直接刪去「排在之後」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[1]（aspect: scope）",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "a 側「涵蓋生、死、葬、祭整個事親過程」沒有附引文，只附了 b 側「家貧親老，不為祿仕，二也」。b 側的「只在『陷親不義』時成立」這句也不是附上那條引文所支持的。而且「只在……時成立」是必要條件的讀法，趙注原文「阿意曲從，陷親不義」只是兩個短語並列，沒有「只有……才」；這個條件讀法是整理者的讀法（claim B 把它寫成「條件出自趙注」，沒有標示為推論）。",
  "suggested_fix_zh": "a 側補引「生事葬祭，事親之始終具矣」；b 側把條件讀法標示為整理者對「阿意曲從，陷親不義」的讀法，並附上這句原文。dependence.notes_zh 與 cannot_claim 中的「只限／只在」也用同樣方式處理。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.shared_question_zh、reading.shared_content[0]、normative_overlap.basis_zh",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "共同問題與共同內容用「順從父母的意旨或命令」來概括兩邊。但朱注是「從親之令」（照父母命令去做），趙注是「阿意曲從」（迎合心意、委曲遷就），兩者不是同一個概念，「阿」「曲」本身已帶負面意思。趙岐沒有說一般的順從不是孝，只說阿意曲從而陷親不義是不孝。因此「順從父母的意旨，不能直接當成孝」是整理者的抽象，只在朱熹一側（且為推論）和趙岐一側（且為條件式）各自成立。第一版 history 曾註明「順從親命是整理者的概括」，第二版的 reader-facing 內容沒有保留這項提醒。依定義，partial 的排除條件是「共同點只在整理者的抽象層次」，這裡接近這個邊緣。另外朱注的對象是具體的孟懿子（懿子未達而不能問），shared_content 寫成「有人」，也把脈絡泛化。",
  "suggested_fix_zh": "在 shared_content 與共同問題旁明寫：兩邊原文分別是「從親之令」與「阿意曲從」，「順從」是整理者的概括。把共同內容改成較貼近原文的說法，例如「兩邊都不把單純依從父母（令／意）直接等同於孝；朱熹是防誤讀（整理者推論），趙岐是把導致陷親不義的曲從列為不孝」。把「有人」改成「孟懿子」。在 differences 補一項「對象與性質：令（命令）與意（迎合心意）、防誤讀與列為不孝」。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.comparability（value: related_question）",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "定義中 related_question 的必要條件是「有一方的問題明確包含或預設另一方的問題」，排除條件是「關聯只來自整理者另加的抽象主題」。basis_zh 說的卻是「兩邊都只有一部分在回答這個問題」，也就是共同問題是整理者從兩邊各抽出的子問題，並不是一方的問題包含另一方的問題。這樣既不符合 same_question 的必要條件（兩邊原則直接回答同一個問題），也不符合 related_question 的必要條件，更接近 thematic_only 或定義所說的概念尚未對齊。判定理由與定義的條件不對應。alternatives 只列了 same_question，沒有說明為何不列 thematic_only。因為可比性不是 thematic_only/undetermined 時標籤不變，所以這不影響摘要，但依據沒有照定義寫。",
  "suggested_fix_zh": "重寫 basis：說明是哪一方的問題預設了另一方，或承認兩邊是各自的子問題由整理者並置，並對照定義說明為何選 related_question 而非 same_question 或 thematic_only；視情況補上 thematic_only 作為候選，並註明對摘要沒有影響。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.compatibility.basis_zh",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "basis 寫「依朱熹，事親不背於理、不以從親之令為孝……兩者都要求不曲從」。「不以從親之令為孝」「要求不曲從」是整理者的推論，朱熹原文只說「恐其失指，而以從親之令為孝」，也沒有用「曲從」這個詞。這句在 overlap basis 裡有標示為推論，但在相容性裡被當作朱熹本人的要求直接使用。「父母的要求合禮時，兩者也不衝突」並沒有任何一邊的文字處理這個情境。",
  "suggested_fix_zh": "在 compatibility basis 中註明朱熹一側的否定面是整理者推論；把「父母要求合禮時不衝突」標示為整理者建構的情境，不是原文處理過的情境。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[0] 與 current.dependence、dimensions.compatibility、summary.candidates",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "interpretive_variation 說，改用 Legge 的字面讀法後，與趙岐「不可曲從」「至少有張力，重疊與相容性都會改變」。依定義，張力是「至少一組合理讀法下」難以同時遵行，而且 derive_label 第 5 條先於第 7 條；如果這個讀法真是合理讀法，相容性與摘要標籤應列為有爭議或補上 tension 候選。現狀卻是相容性只有 compatible，candidates 只列 insufficient_evidence，沒有 tension，內部不一致。另一方面，「張力」本身沒有檔案內的依據：這個預測沒有引文，Legge 讀法屬 clm.an0205.a，不是本次比較的主張；Legge 是翻譯用語，不是傳統內的詮釋；經文接下來仍以「事之以禮」解釋無違，因此是否真的與趙岐有張力沒有證明。「趙岐『不可曲從』」也不是趙注的原話。",
  "suggested_fix_zh": "二選一：(a) 若認為這個讀法會造成張力，就把它放進 candidates（tension）並說明依據，依定義處理 summary.status；(b) 若沒有證據，就把 effect_zh 改成較保守的說法，例如「若按字面讀為不違抗，與朱熹的『防誤作從親之令』方向不同，是否與趙岐衝突需另行檢查」。同時註明 Legge 是翻譯用語而非傳統內詮釋，並不要把「不可曲從」當成趙岐原話。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.dimensions.normative_overlap.alternatives、complementarity.alternatives、summary.candidates[0].source",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "normative_overlap 的 alternatives（none、undetermined）與 candidates 的來源都標為「盲評（wf_dd89edd8-0af）」，但這個盲評只有兩位，兩位都把 normative_overlap 判為 partial，沒有人判 none 或 undetermined。盲評者只是在 summary_zh 中提到理與義需要對齊、朱注否定句屬整理者推論這些顧慮。把整理者自己推演的備選值歸給「盲評」，讓讀者以為有評估者做了這個判斷，既製造了盲評分歧的印象，又沒有保留實際分歧的資訊：justification_relation 方面 Opus 判 partly_shared，Sonnet 判 undetermined，記錄只有 undetermined，沒有把 partly_shared 列為備選。",
  "suggested_fix_zh": "將 none／undetermined 的 source 改成「整理者依盲評提出的顧慮推演」，並註明兩位盲評者實際判為 partial；為 justification_relation 補上 partly_shared（Opus）作為備選並註明來源。"
 },
 {
  "reviewer": "sonnet",
  "where": "current.summary.status／candidates 與 rationale_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "摘要標為 provisional 並列 insufficient_evidence 候選，整體誠實度尚可：partial 一票依賴整理者推論，候選有明確的條件。但 rationale_zh 說兩條讀法「方向一致」，與同一份記錄的 cannot_claim（不能說兩人一致主張不要順從）和 question_zh「看法一致嗎」並列時，容易被普通讀者讀成肯定的「一致」。此外 question_zh 標「跨詮釋社群」、rationale 稱「兩條不同來源」，卻沒有說明趙岐說只經朱熹集注轉引，第一版 history 曾特別註明「不宜當作兩個社群各自獨立的印證」，這個提醒在 cannot_claim 與 rationale 都不見了。",
  "suggested_fix_zh": "rationale 把「方向一致」改成「有部分重疊的部分，且朱熹一側為推論」。在 cannot_claim 補一項：「不能把兩條當作兩個傳統各自獨立的印證，因為趙岐說在本輪只經朱熹集注轉引」。"
 }
]
```
