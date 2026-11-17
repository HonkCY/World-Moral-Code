# Content review: comparison rel.marong-jiushuo

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.marong-jiushuo",
 "a": "clm.an0206.b",
 "b": "clm.an0206.c",
 "question_zh": "（傳統內部、跨詮釋社群）馬融說與朱熹所記「舊說」是同一個讀法嗎？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": "「父母唯其疾之憂」所說的孝，是要子女怎樣？",
  "dimensions": {
   "comparability": {
    "value": "same_question",
    "basis_zh": "兩邊都在注解同一句經文，都把「其」讀成子女，直接回答同一個問題。",
    "evidence": [
     {
      "segment_id": "analects.02.06",
      "role": "original",
      "quote": "父母唯其疾之憂",
      "side": "a"
     },
     {
      "segment_id": "analects.02.06",
      "role": "original",
      "quote": "父母唯其疾之憂",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "partial",
    "basis_zh": "行為或態度、對象、條件、強度四項中，對象（子女）、條件（無附加條件）、方向（使父母擔憂的只剩疾病）相同。唯一可能的實質差異在範圍：馬融說「不妄爲非」，若「妄」是限定語（任意、輕率），排除的只是任意妄為的過失；舊說說「不以其陷於不義為憂」，不限於出於輕率。描述句與判準句的語式差異，本身不足以排除「相同」。",
    "status": "contested",
    "alternatives": [
     {
      "value": "same",
      "basis_zh": "若把「不妄爲非」當成「不為非」的慣用說法，「非」與「不義」同義，範圍就沒有差異，四項都相同。第一版整理者與第一版三位盲評都採此讀；第二版兩位盲評也承認這是可辯護的判斷。",
      "source": "第一版整理者判斷；第一版盲評（wf_f8587833-143）"
     }
    ],
    "evidence": [
     {
      "interpretation_id": "int.an0206.marong",
      "quote": "言孝子不妄爲非唯疾病然後使父母憂",
      "side": "a"
     },
     {
      "interpretation_id": "int.an0206.jiushuo",
      "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。",
      "side": "b"
     }
    ]
   },
   "compatibility": {
    "value": "compatible",
    "basis_zh": "兩邊要求的方向一致，任何情境下遵行一方都不妨礙另一方。"
   },
   "complementarity": {
    "value": "not_supported",
    "basis_zh": "兩邊處理同一個面向；不論差異算實質或措辭，都沒有一方補上另一方沒談的內容。"
   },
   "justification_relation": {
    "value": "undetermined",
    "basis_zh": "兩邊都沒有給理由。"
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": false,
   "notes_zh": "取決於「妄」字是否構成限定。"
  },
  "summary": {
   "label": null,
   "status": "contested",
   "candidates": [
    {
     "label": "partial_overlap",
     "basis_zh": "把「妄」讀成限定語：馬融只排除任意妄為的過失，範圍可能比舊說的「陷於不義」窄。",
     "source": "整理者（第二版）；盲評（wf_dd89edd8-0af）"
    },
    {
     "label": "equivalent",
     "basis_zh": "把「不妄爲非」讀成「不為非」的慣用說法：範圍相同，差異只是措辭。",
     "source": "第一版整理者判斷；第一版盲評（wf_f8587833-143）",
     "dimensions": {
      "normative_overlap": "same"
     }
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "孟武伯問孝，孔子說「父母唯其疾之憂」：這句話要孝子怎樣？（馬融注）",
    "b_zh": "同一句話：怎樣才算孝？（朱熹所記的舊說）"
   },
   "shared_content": [
    {
     "statement_zh": "兩邊都以子女「不做或不陷於不好的事」作為父母不必為此擔憂的條件；「妄爲非」與「陷於不義」是否同範圍，見差異。",
     "evidence": [
      {
       "interpretation_id": "int.an0206.marong",
       "quote": "言孝子不妄爲非",
       "side": "a"
      },
      {
       "interpretation_id": "int.an0206.jiushuo",
       "quote": "人子能使父母不以其陷於不義為憂",
       "side": "b"
      }
     ]
    },
    {
     "statement_zh": "能讓父母擔憂的，只剩子女的疾病。",
     "evidence": [
      {
       "interpretation_id": "int.an0206.marong",
       "quote": "唯疾病然後使父母憂",
       "side": "a"
      },
      {
       "interpretation_id": "int.an0206.jiushuo",
       "quote": "而獨以其疾為憂",
       "side": "b"
      }
     ]
    }
   ],
   "surface_similarities": [],
   "differences": [
    {
     "aspect": "scope",
     "a_zh": "「不妄爲非」：若「妄」是限定語（任意、輕率），只排除任意妄為的過失。",
     "b_zh": "「不以其陷於不義為憂」：不限於出於輕率。",
     "evidence": [
      {
       "interpretation_id": "int.an0206.marong",
       "quote": "不妄爲非",
       "side": "a"
      },
      {
       "interpretation_id": "int.an0206.jiushuo",
       "quote": "陷於不義",
       "side": "b"
      }
     ],
     "note_zh": "「妄」「陷」的字義是整理者的訓解，注文本身沒有解釋；這個差異是否改變範圍，正是本筆的爭點。"
    },
    {
     "aspect": "form",
     "a_zh": "描述孝子的樣子（「言孝子……」）。",
     "b_zh": "給出孝的判準（「乃可謂孝」）。",
     "evidence": [
      {
       "interpretation_id": "int.an0206.marong",
       "quote": "言孝子",
       "side": "a"
      },
      {
       "interpretation_id": "int.an0206.jiushuo",
       "quote": "乃可謂孝",
       "side": "b"
      }
     ],
     "note_zh": "語式差異本身不足以排除「相同」，列出供讀者參考。"
    }
   ],
   "interpretive_variation": [
    {
     "side": "a",
     "reading_zh": "「妄」只是慣用語，不構成限定",
     "effect_zh": "兩邊的行為範圍相同，重疊升為「相同」，摘要變成真正等價。",
     "claim_id": "clm.an0206.b"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "朱熹所記的「舊說」就是馬融注，或出自馬融。",
     "why_zh": "舊說未具名，材料中看不到兩者的傳承關係。"
    },
    {
     "statement_zh": "朱熹認為舊說比他的主說好。",
     "why_zh": "朱熹只評「亦通」，並把自己的讀法放在前面。"
    },
    {
     "statement_zh": "這個讀法就是經文的本意。",
     "why_zh": "經文沒有「不義」或「非」，是兩種注各自補入的。"
    }
   ]
  },
  "rationale_zh": "兩條同一傳統內、不同來源的讀法，核心內容一致：子女不做或不陷於不好的事，使父母擔憂的只剩疾病。是否「真正等價」只取決於一點：馬融「不妄爲非」的「妄」是否構成限定。是的話，範圍可能較窄，是部分重疊；不是的話，差異只是措辭，是真正等價。兩者都保留。",
  "evidence": [
   {
    "interpretation_id": "int.an0206.marong",
    "quote": "言孝子不妄爲非唯疾病然後使父母憂",
    "side": "a"
   },
   {
    "interpretation_id": "int.an0206.jiushuo",
    "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。",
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
    "type": "equivalent",
    "confidence": "medium"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "equivalent",
    "confidence": "high"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "equivalent",
    "confidence": "medium"
   }
  ],
  "verdict_type": "equivalent",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：equivalent×3；與整理者判斷一致 3/3",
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
     "agent_id": "a1a605c620f428d56",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "兩筆注釋回答同一個問題：子女要怎樣在父母的憂慮上盡孝。它們的核心要求相同：子女不為非、不陷於不義，讓父母只為子女的疾病擔憂。兩者可以同時遵行。差異在三處：A 規範子女自己的行為，有「妄」字限定，用描述句；B 規範父母的心理狀態，寫成「乃可謂孝」的判準。所以在主要讀法下判為部分重疊（partial_overlap）。如果把「不妄爲非」讀成等同「不陷於不義」，可以升為等價（equivalent）。兩者處理同一個面向，沒有互補的正面證據。兩邊都沒有寫出理由，理由關係無法判定。就整理者的問題（是不是同一個讀法）來說：兩者在訓詁方向和規範要點上大致一致，但材料不足以說明舊說出自馬融，文字也不相同。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "a1d8d333a8a9b8fb2",
     "dimensions": {
      "comparability": "same_question",
      "normative_overlap": "partial",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "partial_overlap",
     "summary_zh": "兩邊都在解〈為政〉2.6，回答「孝是否要求子女使父母所憂只剩疾病」，所以屬 same_question。共同的規範內容很明確：子女不做不當之事，使父母擔憂的只剩疾病（馬融：「不妄爲非唯疾病然後使父母憂」；舊說：「不以其陷於不義為憂，而獨以其疾為憂」）。但「妄爲非」與「陷於不義」的範圍和強度不能確定相同，語式也一邊是描述、一邊是判準，所以重疊判為 partial（same 是可辯護的另一種判斷）。兩者可以同時遵行，相容；但兩者內容大致重疊、沒有各補一面的證據，互補不成立；理由兩邊都未記載，無法比較。依推導順序，標籤是 partial_overlap。對原問題「是同一個讀法嗎」：內容高度相近，但只能說是平行、相近的讀法，不能說是同一個讀法，更不能說舊說就是馬融說。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：「相同」的排除條件下有可指認的差異，等價與部分重疊並列為候選。",
   "assessment": {
    "type": "equivalent",
    "rationale_zh": "兩段注文注的是同一句經文「父母唯其疾之憂」，核心結構相同：子女不做不義之事，父母對子女的擔憂就只剩疾病。對應處是馬融「唯疾病然後使父母憂」與舊說「獨以其疾為憂」。規範主體一致（馬融說「孝子」，舊說說「人子」），規範方向一致，兩者都沒有附帶條件。差別有三：一、表述角度不同，馬融從子女的行為說（「不妄爲非」），舊說從父母的憂慮說（「不以其陷於不義為憂」）；二、用語不同，馬融有「妄」字修飾，舊說用「陷於」；三、語氣不同，馬融是描述句（「言孝子……」），舊說多了「乃可謂孝」的判準語氣。〔整理者推論〕從材料看，「爲非」與「不義」在此處沒有可辨的實質範圍差別，而且兩者都把父母之憂縮到只剩疾病，所以判為同一規範；這個判斷依賴對用語的這種讀法，若認為「爲非」比「陷於不義」寬，或把「乃可謂孝」的判準語氣看成內容差異，就可能改判為 partial_overlap，這是本判斷最弱的一環。兩筆主張的 scope.addressees 欄位記法不同（A 依原文記問者「孟武伯」，B 依舊說記「人子」），這是紀錄層級的差異，不影響注文內容的比較。舊說是朱熹轉述、未具名的前人說法，朱熹只評為「亦通」，不是朱熹自己的主說。〔整理者作業說明〕兩筆紀錄各自保存，不合併：等價是兩筆紀錄之間的關係，不是刪去其中一筆的理由。",
    "evidence": [
     {
      "segment_id": "analects.02.06",
      "role": "original",
      "quote": "父母唯其疾之憂"
     },
     {
      "interpretation_id": "int.an0206.marong",
      "quote": "言孝子不妄爲非唯疾病然後使父母憂"
     },
     {
      "interpretation_id": "int.an0206.jiushuo",
      "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
     },
     {
      "segment_id": "analects.02.06",
      "role": "commentary",
      "quote": "舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "規範內容",
      "verdict_zh": "相同：子女不做不義之事，父母之憂只剩疾病（馬融「唯疾病然後使父母憂」／舊說「獨以其疾為憂」）"
     },
     {
      "dimension_zh": "規範主體與條件",
      "verdict_zh": "相同：馬融「孝子」、舊說「人子」；兩者都無附帶條件。scope.addressees 欄位記法不同（A 記問者孟武伯，B 記人子），屬紀錄層級差異"
     },
     {
      "dimension_zh": "措辭與表述角度",
      "verdict_zh": "不同：馬融從子女行為說「不妄爲非」，舊說從父母憂慮說「不以其陷於不義為憂」；〔整理者推論〕「爲非」與「不義」在此看不出實質範圍差別"
     },
     {
      "dimension_zh": "語氣",
      "verdict_zh": "不同：馬融是描述句（「言孝子……」），舊說有「乃可謂孝」的判準語氣"
     },
     {
      "dimension_zh": "類型標示",
      "verdict_zh": "不同（action_prohibition vs virtue_or_character）：反映兩段注文的語氣與表述角度，不是規範內容的差異；分類方式是待決的政策問題"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": false,
    "confidence": "medium",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "2026-11-17 第三輪修訂：刪去對本 pilot 其他配對判定結果的統計式說明（無法由本組材料核對，也不是本組判斷的依據）；把「對象一致」改為「規範主體一致」，並註明兩筆 scope.addressees 欄位記法不同（B 目前記為「人子」，不是 null）；措辭一項不再說「不妄為非」較廣，改為用語與表述角度不同、看不出實質範圍差別，並標為整理者推論；補上「乃可謂孝」的判準語氣與兩邊「只剩疾病」的對應；指出最可能被改判為 partial_overlap 的地方；因判斷依賴對「爲非」與「不義」的讀法，interpretation_dependent 改為 true；證據補上經文原句與集注中舊說的出處。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.an0206.b",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "馬融：不妄為非，只以疾病使父母憂",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.marong"
  ],
  "community": "ic-hanwei-jijie",
  "label_zh": "馬融（經何晏《集解》）（讀法乙）"
 },
 "principle": {
  "statement_zh": "孝子不任意做不當的事；只有生病這件事才讓父母擔憂。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.marong",
     "quote": "言孝子不妄爲非唯疾病然後使父母憂"
    }
   ],
   "note_zh": "「不任意做不當的事」對應注文「不妄爲非」，「妄」取任意、輕率義。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "孟武伯（問者）",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.06",
     "role": "original",
     "quote": "孟武伯問孝。"
    }
   ],
   "note_zh": "原文只記為對此問者的回答；是否另有適用範圍，原文未說。馬融注以「孝子」為主語（「言孝子不妄爲非」），把答語講成對孝子的描述；這是注家讀法，所以不取代原文記載的問者。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.c"
 ],
 "known_issues_zh": [
  "引文依四庫本用字（爲），與通行字不同；逐字核對時不做異體字歸併。",
  "歸屬依據：四庫本《論語注疏》此注前有「注馬曰」標記（「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」），可在快照 ws-lunyu-zhushu-2 中查到。",
  "目前的 int.an0206.marong 摘錄只有「言孝子不妄爲非唯疾病然後使父母憂」，不含「馬曰」標記，歸屬只能靠該條目記錄的詮釋者和上一條的快照說明核對；要在條目中補完整摘錄，須另行修改詮釋紀錄，本輪未做。",
  "〔整理者推論〕馬融注是描述句（「言孝子……」），沒有「不可」一類禁令語。歸為 action_prohibition 是整理者的規範化讀法：禁止的部分只有「不妄爲非」，「唯疾病然後使父母憂」是結果描述。是否改用描述孝之判準的類型，屬分類體系問題，留給專案負責人決定。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.an0206.c",
 "segment_ids": [
  "analects.02.06"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0206.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說"
 },
 "principle": {
  "statement_zh": "子女能使父母不以他陷於不義為憂，只以他生病為憂，才可說是孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "人子（為人子女者）",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0206.jiushuo",
     "quote": "人子能使父母不以其陷於不義為憂"
    }
   ],
   "note_zh": "舊說以「人子」為主詞。經文本身是孔子答孟武伯問孝（朱注：「武伯，懿子之子，名彘。」）；是否泛指所有人子，材料沒有說明。適用條件材料未說明。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0206.a",
  "clm.an0206.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹轉述的前人說法，未具名；本輪材料中這段文字只見於朱熹集注。朱熹是記錄者，並評為「亦通」。詮釋社群標為 ic-zhuxi-jizhu，是本庫依傳述出處所作的標記〔整理者作業說明〕。",
  "contested 指並存讀法，不是有人反駁舊說：集注先陳朱熹主說（clm.an0206.a）——父母「惟恐其有疾病」，人子體此而「守其身者，自不容於不謹」；再錄舊說並評「亦通」。兩者差在主說著重子女謹守己身，舊說著重使父母不必為子女的「不義」憂慮。",
  "內容相近的馬融注另見 clm.an0206.b；兩者分屬不同的傳述與詮釋社群，是平行紀錄而非對立讀法，各自保留、互不覆寫。",
  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"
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
馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非唯疾病然後使父母憂

### int.an0206.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.06)
言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "current.dimensions.normative_overlap.basis_zh；summary.candidates[0].basis_zh",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "定義 2.2 中 `same` 的排除條件只看「行為或態度、對象、條件、強度」四項有沒有實質差異，而且明說「只是措辭不同」仍算相同。紀錄卻用「馬融描述孝子的作為，舊說給出『乃可謂孝』的判準」這個語式差異，以及「自身作為／父母心理」這個表述角度差異，作為「依『相同』的排除條件不能判等價」的理由。語式（描述句或判準句）不屬於這四項。第一版的理由也明白把語氣與表述角度歸為非內容差異。真正可能構成實質差異、能排除 same 的只有範圍一項，也就是「妄爲非」和「陷於不義」的涵蓋範圍是否相同。現在的寫法把三個差異並列為排除理由，比定義允許的範圍更廣。",
  "suggested_fix_zh": "把 partial 的依據收斂到「範圍可能不同」（「妄」是否構成限定、「爲非」和「陷於不義」的範圍是否一致），並說明這屬於四項中的哪一項。語式差異（描述句或判準句）可以留在 differences 供讀者參考，但要註明它本身不足以排除 same。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.complementarity.basis_zh",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "互補維度的依據寫「差異在措辭與語式」。照定義 2.2，差異如果只在措辭，正好符合 `same`，這和同一筆紀錄中重疊維度主值為 partial（認為有可指認的實質差異）互相矛盾。讀者會看到同一筆紀錄對差異性質有兩種說法。",
  "suggested_fix_zh": "改成例如「兩邊處理同一面向；差異（「妄」的可能限定、語式）不構成各補一面的內容」，不要說差異「只」在措辭，免得和 partial 的主值衝突。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.differences[0]（aspect: scope）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "這一條是 partial 最主要的依據，但 a_zh 和 b_zh 只各自解釋了一個字（「妄」是任意、輕率；「陷」是落入某種處境），沒有說出範圍到底哪裡不同：哪一邊比較寬，涵蓋了哪些對方沒有涵蓋的情形。一般讀者看不出這兩個字義解釋怎麼構成範圍差異。另外，「陷」作「落入某種處境」這個字義，在來源中找不到依據，是整理者的訓詁，卻以事實語氣寫出。",
  "suggested_fix_zh": "直接寫出可能的範圍差異，例如：「若『妄』是限定語，馬融只排除任意妄為的過失，範圍可能較窄；舊說的『陷於不義』指子女處於不義的處境，不限於出於輕率。」兩個字義都標為〔整理者推論〕或「一種讀法」。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.differences（缺項）；current.dimensions.normative_overlap.basis_zh「而且著眼於父母的心理狀態」",
  "problem_type": "missing_member",
  "severity": "low",
  "explanation_zh": "重疊維度的依據和 dependence.notes_zh 都把「舊說著眼於父母心理、馬融著眼於子女作為」列為差異之一，differences 卻沒有這一項，也沒有引文。而且馬融注本身也寫了「唯疾病然後使父母憂」，同樣談到父母的憂慮。說只有舊說「著眼於父母的心理狀態」，對馬融注並不完全公平。",
  "suggested_fix_zh": "這項差異如果要保留，就在 differences 加一條並附引文，同時承認馬融注也以父母之憂作結。若判斷這只是表述角度，就從 partial 的依據中拿掉。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.interpretive_variation[0].effect_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "effect_zh 說「妄」如果不構成限定，「重疊升為『相同』，摘要變成真正等價」。可是紀錄自己的 partial 依據還列了「乃可謂孝」的判準語式和父母心理兩項差異。按紀錄自己的邏輯，單靠排除「妄」的限定，還不足以升為 same。要讓這條推論成立，必須先承認其他兩項不是內容差異。",
  "suggested_fix_zh": "改寫為「若『妄』不構成限定，且『爲非』和『陷於不義』範圍相同，其餘差異只屬語式，重疊可升為 same」，或者先依第一條建議收斂 partial 的依據。"
 },
 {
  "reviewer": "opus",
  "where": "current.reading.interpretive_variation[1].reading_zh",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "「讓父母在心理上安心、信任子女」中的「信任子女」，舊說原文（「使父母不以其陷於不義為憂」）沒有這層意思，是整理者另外添加的要求。雖然放在「另一種讀法」底下，但它加入了來源沒有的概念。另外，馬融注的「唯疾病然後使父母憂」也是用結果來描述，所以「舊說比馬融多一層以結果為準的要求」的對比並不明顯。",
  "suggested_fix_zh": "刪掉「信任子女」，寫成「使父母不必為子女陷於不義而憂」。effect_zh 說明這只是可能的強調差異，也承認馬融注同樣以父母之憂的結果作結。"
 },
 {
  "reviewer": "opus",
  "where": "docs/relation-taxonomy.md §6 正反案例表第一列 vs current.summary",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "定義文件的正反案例表把「馬融注 vs 朱熹所記舊說（論語 2.6）」列為「等價」的正面範例，理由是「規範內容、對象、條件相同，措辭不同」。本筆紀錄的維度主值卻是 partial，摘要是 contested。這個範例和紀錄不一致，讀者會拿到兩個互相衝突的說法。範例本身也是在示範定義怎麼用，等於定義文件把現在有爭議的判斷當成已定的典型。",
  "suggested_fix_zh": "修改定義文件的範例表，把這一列改為「有爭議（等價／部分重疊）」並簡要說明爭點，或者換一個沒有爭議的等價範例。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.normative_overlap.basis_zh「「妄」限定為任意、輕率」；differences[0].a_zh",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "「妄」解作任意、輕率，而且構成限定，這是整理者的訓詁（Claim A 的 note_zh 寫的是「取任意、輕率義」）。紀錄卻以陳述事實的語氣寫出。同一筆紀錄的 interpretive_variation 又把「『妄』不構成限定」列為合理讀法，所以這裡不應寫成定論。",
  "suggested_fix_zh": "改為「若『妄』取任意、輕率義並構成限定……」，或者標註〔整理者推論〕。"
 },
 {
  "reviewer": "opus",
  "where": "current.rationale_zh「兩條同一傳統內、不同來源的讀法」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「不同來源」可以理解成不同的傳述出處（《集解》對《集注》），也可以理解成不同的原始作者。cannot_claim 已經指出材料看不出舊說和馬融的關係，既不能說舊說出自馬融，也不能說它不出自馬融。一般讀者容易把「不同來源」讀成已確認兩者出處不同。cannot_claim[2] 的「兩種注各自補入」也有同樣的暗示。",
  "suggested_fix_zh": "改為「分別經何晏《集解》與朱熹《集注》傳述的兩條讀法（兩者的淵源材料未說明）」；cannot_claim[2] 的「各自補入」改為「是注文補入的」。"
 },
 {
  "reviewer": "opus",
  "where": "current.dimensions.compatibility.basis_zh",
  "problem_type": "definition_misapplied",
  "severity": "low",
  "explanation_zh": "定義 2.3 的排除條件是「只是『沒看到衝突』而沒有實際檢查共同情境」。現在的依據只寫了一句「任何情境下遵行一方都不妨礙另一方」，沒有建構具體的共同情境。結論大概沒錯，但依據的寫法不符合定義要求的檢查方式。",
  "suggested_fix_zh": "補一句具體情境，例如：「子女避免為非、不陷於不義，同時滿足馬融的『不妄爲非』和舊說『使父母不以其陷於不義為憂』，兩邊都不否定對方的要求。」"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.normative_overlap.basis_zh；differences（form）；independent_checks_v2 的 Opus 摘要",
  "problem_type": "definition_misapplied",
  "severity": "medium",
  "explanation_zh": "依據說「依『相同』的排除條件不能判等價」，理由之一是「馬融描述孝子的作為，舊說……著眼於父母的心理狀態」。但「相同」的條件只列行為或態度、對象、條件、強度四項。「描述句／判準句」屬於語式，不屬於這四項。「自身作為 vs 父母心理」在原文裡也站不住：馬融說「唯疾病然後使父母憂」，同樣以父母的憂為內容；舊說「能使父母不……憂」的主語也是子女，同樣是子女要做到什麼。把這項對比當成實質差異，是在放大差異。partial 的必要條件雖提到「形式」不同，但與「相同」的排除條件之間的關係沒有交代清楚。",
  "suggested_fix_zh": "明說「描述／判準」是語式差異，並說明它為何（或為何不）算「相同」的排除條件。刪去「自身作為 vs 父母心理」這個對比，或改成兩邊都有的事實：兩邊都以「使父母憂」為內容，都由子女來達成。真正站得住的差異只有「妄爲非」與「陷於不義」的用語，要直接說這一點。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.differences[0]（aspect: scope）",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "標為 scope，卻沒有說哪一邊範圍較寬或較窄。a 側只講「妄」是任意、輕率（這是 claim A 整理者的訓解，原文沒有）。b 側只講「陷」有落入某種處境的意思，也是整理者的語義說明。兩邊都沒有指出「非」與「不義」的範圍差別，「陷」是否縮小或擴大範圍也沒有證據。這條差異的實際內容是用詞不同，不是已證明的範圍差異。v1 紀錄也曾明確說「看不出實質範圍差別」，現在沒有新證據就改標為 scope。",
  "suggested_fix_zh": "aspect 改為 wording／用詞，並註明「妄」、「陷」的義項是整理者訓解，不是注文自己說的。或把兩邊都補成一句「這個差異是否改變範圍，材料無法確定」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[1]（side b）與 dependence.notes_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "b 側的變異讀法是「讓父母在心理上安心、信任子女」，並說舊說因此「比馬融多一層以結果為準的要求」。舊說原文只有「能使父母不以其陷於不義為憂」，沒有「信任」、「安心」。馬融「唯疾病然後使父母憂」同樣是以父母之憂（結果）為準，所以「多一層」也站不住。這個讀法是整理者新加的，沒有標明，讀者容易當成舊說的一種已有讀法。",
  "suggested_fix_zh": "刪去，或明標為「整理者設想的讀法，注文無此字」。effect 也不要說「比馬融多一層」，因為兩邊都以父母之憂為準。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.interpretive_variation[0]（side a）及 effect_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "effect 說，只要「妄」不構成限定，重疊就升為「相同」、摘要變成真正等價。但依 alternatives 與 basis 自己的說法，要升為 same，還得同時成立「非」與「不義」同義、「陷於」與「為」差異只是措辭；這兩個條件沒有列為變異條件。「妄只是慣用語」本身也是整理者的假設，材料裡沒有關於「妄」用法的證據。",
  "suggested_fix_zh": "把變異條件寫完整：「妄」不限定，且「非」≈「不義」。註明「慣用語」讀法沒有材料佐證，只是使 same 成立的一個前提。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.complementarity.basis_zh 與 normative_overlap.basis_zh",
  "problem_type": "label_inconsistent",
  "severity": "medium",
  "explanation_zh": "complementarity 說「差異在措辭與語式」，意思是差異只是表面。但 normative_overlap 的依據說有「可指認的實質差異」，用它來排除「相同」，並列為 partial 的理由。同一筆紀錄對同一組差異，一處說是實質、一處說只是措辭，讀者看了不知道差異算不算實質。",
  "suggested_fix_zh": "統一說法：差異是否實質，正是本筆有爭議之處。complementarity 改寫為「兩邊差異無一方補上另一方沒談的內容（不論差異算實質或措辭），故不成立」，不要把差異定性。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.shared_content[0]",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "statement 寫成「子女不做不當之事，使父母不必為此擔憂」，把馬融「不妄爲非」與舊說「不以其陷於不義為憂」合併成一句中性的抽象說法。「妄」是否限定、「非」與「不義」是否同義，正是本筆標為有爭議的地方。這句摘要預設了這些問題的答案，partial 的排除條件也提到不能只在整理者的抽象層次共享。a 側引文「不妄爲非」本身沒有「使父母不必擔憂」，那部分要靠後面的句子。",
  "suggested_fix_zh": "改寫為保留差異的說法：「兩邊都以『不陷於（或不做）不好的事』為使父母不憂的條件；『妄爲非』與『陷於不義』是否同範圍，見差異。」並把「使父母不必擔憂」的引文改為包含後半句的片段。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.compatibility.basis_zh",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "寫「任何情境下遵行一方都不妨礙另一方」，比定義要求的強（「至少一組合理讀法下可同時遵行」）。依據裡也沒有實際檢查共同情境，只是說方向一致。若「妄」有限定，舊說要求較嚴，也有可能出現馬融允許而舊說不允許的情況，所謂「任何情境」沒有證據。",
  "suggested_fix_zh": "改為「在合理讀法下，遵行一方不會使另一方無法遵行；兩邊沒有一方否定另一方」，不寫「任何情境」。"
 },
 {
  "reviewer": "sonnet",
  "where": "rationale_zh 開頭「不同來源的讀法」；與 cannot_claim[0]",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "rationale 說兩條是「不同來源」，claim B 也說「分屬不同的傳述與詮釋社群……平行紀錄」。但 cannot_claim 第一項承認「舊說未具名，材料中看不到兩者的傳承關係」。舊說是否獨立於馬融，材料無法確定；ic-zhuxi-jizhu 只是本庫依傳述出處標的社群標記，不代表來源不同。",
  "suggested_fix_zh": "改為「兩條由不同文獻保存（《集解》與《集注》）」，不說「不同來源」。或註明「是否獨立，材料不能確定」。"
 },
 {
  "reviewer": "sonnet",
  "where": "dimensions.comparability.basis_zh",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "依據說「都把『其』讀成子女」。兩邊注文都沒有直接解「其」：馬融只說「孝子不妄為非，唯疾病然後使父母憂」，舊說只說「人子……以其疾為憂」。「其＝子女」是從注文語意推出來的，卻寫成注文明示的讀法。",
  "suggested_fix_zh": "改為「兩邊注文的主語都是子女（孝子／人子），由此可推知把『其』理解為子女」，標明是推論。"
 },
 {
  "reviewer": "sonnet",
  "where": "summary.candidates（partial_overlap 與 equivalent 兩項）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "equivalent 候選附有 dimensions（normative_overlap: same），partial_overlap 候選沒有，兩者格式不對稱，與 §4 要求「列出會導出該標籤的維度判斷」不合。另外，equivalent 的 source 只寫第一版盲評，沒有註明第二版兩位評估者也承認 same 是可辯護的另一種判斷（Opus：可升為等價；Sonnet：same 是可辯護的另一種判斷）。這樣會讓讀者以為 equivalent 只剩舊版支持。",
  "suggested_fix_zh": "替 partial_overlap 補上 dimensions: {normative_overlap: partial}。equivalent 的 source 補一句「第二版兩位盲評亦視為可辯護的另一讀法」。"
 },
 {
  "reviewer": "sonnet",
  "where": "reading.cannot_claim[2]；以及 claim A 的 known_issues_zh 第三條",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "(a) 「這個讀法就是經文的本意」中的「這個讀法」指的是哪一邊不明確，容易被誤讀成只針對其中一種。(b) claim A 的 known_issues 說 int.an0206.marong 摘錄「不含『馬曰』標記」，但來源材料中的摘錄開頭就是「馬曰武伯懿子之子……」，與這句說明不符。這是關聯紀錄的錯誤，但影響歸屬依據的可信度。",
  "suggested_fix_zh": "(a) 改為「兩邊任一方的讀法都不能直接當作經文本意」。(b) 更正 claim A 的 known_issues，改為說明摘錄已含「馬曰」，只是未含「注」字。"
 },
 {
  "reviewer": "sonnet",
  "where": "independent_check 與 independent_checks_v2 的 method_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "兩輪「盲評」的評估者都是 Claude 系列模型（Opus 5.5 與 Sonnet 5.5），沒有人工或其他模型家族。summary_zh 寫「與整理者判斷一致 3/3」，且整理者也是 Claude Opus，讀者容易把一致率當成獨立驗證。定義文件 §4 已說多數意見不是正確答案，但紀錄裡沒有註明評估者同源。",
  "suggested_fix_zh": "在 method_zh 或 note_zh 註明「評估者與整理者均為同一模型家族，一致性不代表獨立確認」。"
 },
 {
  "reviewer": "sonnet",
  "where": "定義文件 §6 正反案例表（馬融注 vs 舊說：等價）",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "定義文件仍把本對列為「等價」的正面案例，理由是「規範內容、對象、條件相同，措辭不同」。但本筆紀錄現在標為 contested，partial_overlap 與 equivalent 並列。教學範例與實際紀錄互相矛盾，會讓讀者誤以為已是定論。",
  "suggested_fix_zh": "在 §6 把這一列改為「有爭議（等價或部分重疊）」，或換成另一對沒有爭議的等價案例。"
 }
]
```
