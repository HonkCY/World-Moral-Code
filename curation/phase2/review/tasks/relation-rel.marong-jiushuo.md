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
