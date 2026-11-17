# Content review: comparison rel.zhi-inward

## The comparison record under review (relation model v2)
```json
{
 "id": "rel.zhi-inward",
 "a": "clm.an1436.b",
 "b": "clm.mt0538.augustine",
 "question_zh": "換成詮釋層再比一次：朱熹的「直＝至公無私」與奧古斯丁的「內在心態」讀法，關係有沒有改變？",
 "schema_version": 2,
 "status": "assessed",
 "current": {
  "shared_question_zh": "（相關問題）怎樣回應冒犯者：朱熹談回報要依什麼標準；奧古斯丁談（整理者歸屬於馬太 5:38–42 的）這些誡命約束的是心還是行為。",
  "dimensions": {
   "comparability": {
    "value": "related_question",
    "basis_zh": "朱熹回答「以直報怨」的「直」是什麼；奧古斯丁回答某些誡命約束的是內心態度還是人前的行為。若接受整理者把奧古斯丁摘錄中的 these precepts 歸屬於馬太 5:38–42（摘錄本身沒有寫出經節），他的問題預設了「怎樣回應惡者」的情境，與朱熹的問題相關。",
    "status": "contested",
    "alternatives": [
     {
      "value": "thematic_only",
      "basis_zh": "不依賴整理者的經節歸屬時，奧古斯丁摘錄只說「某些誡命主要關乎內心」，與朱熹的「直」只共享「重內在」這個整理者抽象的主題。",
      "source": "盲評兩位（wf_dd89edd8-0af）都把它列為合理的另一判斷"
     }
    ],
    "evidence": [
     {
      "interpretation_id": "int.an1436.zhuxi.zhi",
      "quote": "所謂直也",
      "side": "a"
     },
     {
      "interpretation_id": "int.mt0538.augustine.letter138",
      "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men",
      "side": "b"
     }
    ]
   },
   "normative_overlap": {
    "value": "undetermined",
    "basis_zh": "奧古斯丁的摘錄只說誡命關乎「內心的態度」，沒有說這個態度的內容；無法與朱熹的「至公無私」逐項比對。",
    "alternatives": [
     {
      "value": "none",
      "basis_zh": "朱熹談回報的公正標準，奧古斯丁談誡命約束的層次，兩者沒有共同的規範內容。",
      "source": "盲評 claude-sonnet-5-5（wf_dd89edd8-0af）"
     }
    ]
   },
   "compatibility": {
    "value": "undetermined",
    "basis_zh": "要檢查相容性，需要知道奧古斯丁要求的內心態度是什麼；摘錄沒有說，無法建構共同情境。",
    "alternatives": [
     {
      "value": "compatible",
      "basis_zh": "一個人可以對所怨之人愛憎取捨一以公心，同時把這些誡命理解為約束內心；看不出互相否定。",
      "source": "盲評 claude-sonnet-5-5（wf_dd89edd8-0af）"
     }
    ]
   },
   "complementarity": {
    "value": "not_supported",
    "basis_zh": "相容性未確立；也找不到原文說明一方補足另一方哪一部分。"
   },
   "justification_relation": {
    "value": "undetermined",
    "basis_zh": "朱熹的理由是怨與德的回報要各得其平；奧古斯丁的摘錄沒有給理由。"
   }
  },
  "dependence": {
   "interpretation_dependent": true,
   "context_dependent": false,
   "notes_zh": "結論同時受限於奧古斯丁摘錄太短，以及「these precepts」指哪些誡命。"
  },
  "summary": {
   "label": null,
   "status": "contested",
   "candidates": [
    {
     "label": "insufficient_evidence",
     "basis_zh": "接受整理者的經節歸屬：兩者回答相關問題，但重疊與相容性都無法判定。",
     "source": "整理者"
    },
    {
     "label": "thematic_only",
     "basis_zh": "不依賴經節歸屬：兩者只共享「重內在」這個整理者抽象的主題。",
     "source": "盲評兩位（wf_dd89edd8-0af）列為合理的另一判斷",
     "dimensions": {
      "comparability": "thematic_only",
      "normative_overlap": "not_applicable",
      "compatibility": "not_applicable",
      "complementarity": "not_applicable",
      "justification_relation": "not_applicable"
     }
    },
    {
     "label": "complementary",
     "basis_zh": "第一版最終判為互補（信心低），主要依據是摘錄中找不到互相否定之處；較早的草稿曾用「都把重點移向內在」，在第一階段第三輪已刪。依第二版定義，「沒有衝突」不足以成立互補。",
     "source": "第一版整理者判斷",
     "dimensions": {
      "normative_overlap": "none",
      "compatibility": "compatible",
      "complementarity": "supported"
     },
     "historical": true
    }
   ]
  },
  "reading": {
   "side_questions": {
    "a_zh": "「以直報怨」的「直」是什麼意思？",
    "b_zh": "（整理者依詮釋紀錄歸屬於馬太 5:38–42）這些誡命約束的是人前的行為，還是內心的態度？"
   },
   "shared_content": [],
   "surface_similarities": [
    {
     "statement_zh": "兩者都可以被說成「重點在內在，不在外在的回報行為」。",
     "why_zh": "朱熹說的是回報要依公心、不依私意；奧古斯丁說的是某些誡命主要約束內心。這個共同點是整理者的抽象。"
    }
   ],
   "differences": [
    {
     "aspect": "form",
     "a_zh": "給出一個回報的標準：對所怨之人愛憎取捨一以至公無私；對有恩者必報。",
     "b_zh": "說明誡命約束的層次：主要是內心態度，而不是人前的行為。",
     "evidence": [
      {
       "interpretation_id": "int.an1436.zhuxi.zhi",
       "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。",
       "side": "a"
      },
      {
       "interpretation_id": "int.mt0538.augustine.faustum",
       "quote": "what is here required is not a bodily action, but an inward disposition",
       "side": "b"
      }
     ]
    },
    {
     "aspect": "justification",
     "a_zh": "依朱注，以德報怨出於有意之私，使怨德之報都失去公平。",
     "b_zh": "摘錄沒有給理由。",
     "evidence": [
      {
       "segment_id": "analects.14.36",
       "role": "commentary",
       "quote": "則見其出於有意之私，而怨德之報皆不得其平也。",
       "side": "a"
      }
     ]
    }
   ],
   "interpretive_variation": [
    {
     "side": "b",
     "reading_zh": "these precepts 是否指馬太 5:38–42 的不抵抗誡命",
     "effect_zh": "接受此歸屬，兩者回答相關問題（證據不足）；不接受，只剩主題相近。"
    },
    {
     "side": "b",
     "reading_zh": "奧古斯丁所說的內在態度，讀成對加害者主動施恩",
     "effect_zh": "會碰上朱熹對以德報怨「出於有意之私」的批評，可能形成張力。"
    },
    {
     "side": "b",
     "reading_zh": "內在態度讀成不懷恨的寬忍",
     "effect_zh": "較可能與朱熹的「至公無私」並存。"
    }
   ],
   "cannot_claim": [
    {
     "statement_zh": "朱熹的「直」與奧古斯丁的「內在心態」是同一種態度。",
     "why_zh": "奧古斯丁的摘錄沒有說內在心態的內容。"
    },
    {
     "statement_zh": "兩者互補。",
     "why_zh": "互補需要先確立相容，並有引文說明各自補足什麼；這兩點都沒有。"
    },
    {
     "statement_zh": "奧古斯丁在這裡點名談「不要抵抗惡人」。",
     "why_zh": "摘錄只說 these precepts、what is here required，沒有寫出經節；歸屬於 5:38–42 是整理者依詮釋紀錄所做的。"
    },
    {
     "statement_zh": "奧古斯丁要求「忍耐與善意」。",
     "why_zh": "這四個字是第一版整理者補寫的，摘錄中沒有，已被獨立複核指出並刪除。"
    }
   ]
  },
  "rationale_zh": "奧古斯丁的摘錄只說某些誡命關乎內心，沒有說內心應有什麼態度，也沒有寫出是哪些誡命。若接受整理者把它歸屬於馬太 5:38–42，兩者回答相關問題，但規範內容與相容性都無法判定（證據不足）；若不接受，只剩「重內在」這個整理者抽象的主題。兩種判斷都合理，並列。第一版的互補判斷依據的是「找不到衝突」，第二版定義不接受。補上奧古斯丁較長的原文後值得重新評估。",
  "evidence": [
   {
    "interpretation_id": "int.an1436.zhuxi.zhi",
    "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。",
    "side": "a"
   },
   {
    "interpretation_id": "int.mt0538.augustine.letter138",
    "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men",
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
    "assessor": "claude-sonnet-5-5",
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
  "agreement_with_assessment": "2/3",
  "summary_zh": "盲評 3 位：complementary×2、tension×1；與整理者判斷一致 2/3",
  "note_zh": "盲評看到的奧古斯丁主張仍含「（忍耐與善意）」；這幾個字已因複核刪除，整理者也因此改判。"
 },
 "independent_checks_v2": [
  {
   "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
   "workflow_run_id": "wf_dd89edd8-0af",
   "date": "2026-11-17",
   "assessments": [
    {
     "assessor": "claude-opus-5-5",
     "agent_id": "a2de1c410d0ebeba2",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "undetermined",
      "compatibility": "undetermined",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "insufficient_evidence",
     "summary_zh": "朱熹把「直」解為：對所怨之人，愛憎取捨一以至公無私；對有恩者，必以德報。奧古斯丁則說馬太 5:38-42 的誡命主要關乎內心態度，而非外在或身體的行為。兩者回答的問題不同。奧古斯丁的後設問題預設了「如何回應作惡者」，可勉強歸為相關問題；也有合理讀法認為兩者只靠整理者「內在 vs 外在」的抽象主題相連（thematic_only）。奧古斯丁的摘錄沒有說明心態的內容，所以規範重疊與相容性都無法判定：心態讀成寬忍不報復則相容，讀成對加害者主動施恩，就會碰上朱熹對以德報怨「出於有意之私」的批評，形成張力。互補不成立，奧古斯丁一方也沒有可比較的理由。依推導規則，主判斷導出 insufficient_evidence；改判 thematic_only 時則導出 thematic_only。換到詮釋層後，不能宣稱兩者因為都「向內」而趨同。"
    },
    {
     "assessor": "claude-sonnet-5-5",
     "agent_id": "ad38c586b1b931194",
     "dimensions": {
      "comparability": "related_question",
      "normative_overlap": "none",
      "compatibility": "compatible",
      "complementarity": "not_supported",
      "justification_relation": "undetermined"
     },
     "derived_label": "insufficient_evidence",
     "summary_zh": "在詮釋層，兩筆主張回答的問題不同：朱熹回答「以什麼回報怨與德」（直＝愛憎取捨出於至公無私），奧古斯丁回答「這些誡命的重點在內心還是外在行為」（inward disposition）。後者預設了前者那類「回應加害者」的誡命，所以評為 related_question；但這個關聯很薄弱，「thematic_only」是合理的另一種判斷。雙方沒有共同明說的規範內容（overlap 為 none），在「內在態度不與公正回報衝突」的讀法下相容，但奧古斯丁摘錄沒有說明那個態度是什麼，若讀成善意不抵抗，則與朱熹批評的「以德報怨」有張力。互補需要補上雙方未寫的內容，所以不成立；理由關係因 B 沒有理由而無法判斷。依推導規則，這組合是「證據不足」，不是互補或等價。結論明顯依賴 B 的態度內容、「these precepts」的對應，以及 A 的「直」偏內在還是偏外在。"
    }
   ]
  }
 ],
 "history": [
  {
   "version": 1,
   "superseded_on": "2026-11-17",
   "reason_zh": "第二版重新評估：互補缺乏正面證據；證據不足與只有主題相近並列（取決於奧古斯丁摘錄的經節歸屬）。",
   "assessment": {
    "type": "complementary",
    "rationale_zh": "兩筆主張回答的不是同一個問題。朱熹集注談的是怎樣回報才公平：對所怨之人，「愛憎取捨，一以至公而無私」就是「直」；以德報怨「出於有意之私」，使「怨德之報皆不得其平」。集注沒有把內心和外在行為對立起來。奧古斯丁談的是這些誡命約束什麼：書信 138 說它們「與其說」關乎人前的行為，「不如說」關乎內心態度，《駁福斯德》更說要求的不是身體的行動，而是內在心態；但摘錄沒有提到對象，也沒有寫出這個內心態度的內容。兩邊沒有共享的核心規範，摘錄中也找不到互相否定的地方，所以判為互補，信心低。這個判斷主要靠「摘錄資訊不足以判定衝突」，不是靠找到正面的相合之處。另有兩種讀法也說得通：一是張力，因為朱熹明確不採以德報怨，而奧古斯丁的主張被歸到「不要與惡人作對」那段經文〔整理者推論：這個歸屬是整理者依詮釋紀錄所作，摘錄本身沒寫經節〕，盲評中也有一位判張力；但奧古斯丁摘錄沒有說要以善回報，不能直接等同於朱熹反對的「以德報怨」。二是無法判定，因為奧古斯丁一側缺乏可比的內容。〔整理者註〕就現有摘錄而言，「無法判定」與互補至少同樣站得住；類型由專案負責人鎖定，此處不改。",
    "evidence": [
     {
      "interpretation_id": "int.an1436.zhuxi.zhi",
      "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "必如夫子之言，然後二者之報各得其所。"
     },
     {
      "interpretation_id": "int.mt0538.augustine.letter138",
      "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"
     },
     {
      "interpretation_id": "int.mt0538.augustine.faustum",
      "quote": "what is here required is not a bodily action, but an inward disposition"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "μὴ ἀντιστῆναι τῷ πονηρῷ"
     }
    ],
    "dimensions": [
     {
      "dimension_zh": "回答的問題",
      "verdict_zh": "不同：朱熹談對所怨、所德之人怎樣回報才公平；奧古斯丁談這些誡命約束的是內心還是行為"
     },
     {
      "dimension_zh": "是否把內心與外在行為對立",
      "verdict_zh": "不對應：奧古斯丁有（書信 138 為 rather … than，《駁福斯德》為 not … but）；朱熹集注沒有這組對立，重點在回報是否公平"
     },
     {
      "dimension_zh": "對所怨／所遇之人應有的態度",
      "verdict_zh": "無法比較：朱熹為「愛憎取捨，一以至公而無私」；奧古斯丁摘錄未提對象，也沒有寫出內心態度的內容"
     },
     {
      "dimension_zh": "對以德報怨或不抵抗的立場",
      "verdict_zh": "無法從摘錄判定：朱熹明確不採以德報怨；奧古斯丁摘錄沒有直接談，只因整理者把它歸到「不要與惡人作對」那段經文，才可能讀出張力"
     }
    ],
    "interpretation_dependent": true,
    "context_dependent": false,
    "confidence": "low",
    "assessed_by": "agent:claude-opus-5-5",
    "date": "2026-11-17",
    "revision_note_zh": "原判為部分重疊，理由之一是奧古斯丁要求「忍耐與善意」；獨立複核指出這四個字不在奧古斯丁摘錄中（整理者補寫）。去掉這個依據後，部分重疊不再成立，改判互補、信心低。三位盲評者分別判為張力、互補、互補。第三輪修訂（2026-11-17）：刪去「兩者都把重點從外在回報移向內在」與「方向相近」的維度，因為朱熹集注談的是回報是否公平，沒有內外對立，這個框架是整理者加上去的；維度改為「無法比較／不對應」，並把「對冒犯者」改為「對所怨／所遇之人」。兩條證據改用完整句，另補《駁福斯德》摘錄、朱注論以德報怨與「各得其所」兩句，以及經文原文。刪去末句「同一對文本換讀法，結果會從張力變成別的關係」：本檔無法核對，而且文本層的比較 rel.injury-kindness 用的是馬太福音 5:43-48（愛仇敵），不是本筆的 5:38-42，並非同一對文本。理由中明列張力與無法判定兩種替代讀法。另須注意：independent_check 中的 2/3 一致率是盲評者對修訂前主張（仍含「忍耐與善意」）所作，不能當作本版判斷的獨立佐證；該欄位鎖定不改，待以修訂後主張重新盲評。"
   }
  }
 ]
}
```

## Claim A
```json
{
 "id": "clm.an1436.b",
 "segment_ids": [
  "analects.14.36"
 ],
 "tradition": "confucianism",
 "claim_type": "virtue_or_character",
 "title_zh": "朱熹：「直」＝對所怨之人的愛憎取捨全出於公心、不帶私意",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an1436.zhuxi.zhi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹"
 },
 "principle": {
  "statement_zh": "對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必以德回報，不可忘。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"
    },
    {
     "interpretation_id": "int.an1436.zhuxi.zhi",
     "quote": "於其所德者，則必以德報之，不可忘也。"
    }
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "若對所怨之人已經以德回報，那麼對有恩於我的人，就再也沒有什麼可以回報了。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？"
     },
     {
      "segment_id": "analects.14.36",
      "role": "original",
      "quote": "何以報德？"
     }
    ],
    "note_zh": "朱注此句是在解說孔子的反問「何以報德？」。"
   },
   "kind": "other"
  },
  {
   "statement_zh": "以德報怨固然可說厚道，但從聖人的話來看，它出於有意之私，使怨與德的回報都失去公平。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "或人之言，可謂厚矣。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。"
     }
    ]
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "照孔子的話做，怨與德的回報各得其所；而且「怨有不讎」，仍不失寬厚。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "必如夫子之言，然後二者之報各得其所。"
     },
     {
      "segment_id": "analects.14.36",
      "role": "commentary",
      "quote": "然怨有不讎，而德無不報，則又未嘗不厚也。"
     }
    ]
   },
   "outcome_type": "relational",
   "direction": "if_followed"
  }
 ],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": null,
  "support": {
   "status": "undetermined",
   "layer": "curator",
   "evidence": [],
   "note_zh": "原文與朱注都沒有說明這條規範由誰施行、是否限於特定身分或情境。「所怨者」「所德者」是原則本身的內容，已寫在原則陳述中，不另列為適用範圍。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an1436.a"
 ],
 "known_issues_zh": [
  "理由與後果的部分引文直接取自本章集注全文（analects.14.36 commentary），沒有對應的 int.* 條目，所以 reading.interpretation_ids 只列 int.an1436.zhuxi.zhi；內容都出自朱熹集注。",
  "〔整理者推論〕整理紀錄說「怨有不讎」說明「直」不等於報復，這是整理者的讀法；集注原話只說「怨有不讎，而德無不報，則又未嘗不厚也」，論證的是直道不失厚。provenance 鎖定不改，在此註明。",
  "claim_type 歸為 virtue_or_character 還是行為規範類，屬分類政策問題，留待專案負責人決定。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.mt0538.augustine",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "virtue_or_character",
 "title_zh": "奧古斯丁：這些誡命主要關乎內心的態度",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.augustine.letter138",
   "int.mt0538.augustine.faustum"
  ],
  "community": "ic-augustinian",
  "label_zh": "奧古斯丁"
 },
 "principle": {
  "statement_zh": "這些誡命與其說關乎人前的外在行為，不如說關乎內心的態度；《駁福斯德》更說，這裡要求的不是身體的行動，而是內在的心態。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.augustine.letter138",
     "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"
    },
    {
     "interpretation_id": "int.mt0538.augustine.faustum",
     "quote": "what is here required is not a bodily action, but an inward disposition"
    }
   ],
   "note_zh": "兩處語氣強弱不同：書信 138 是比較（rather … than），《駁福斯德》是二選一的否定（not … but）。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": null,
  "support": {
   "status": "undetermined",
   "layer": "curator",
   "evidence": [],
   "note_zh": "原文未說明"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.mt0538.a",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "〔整理者推論〕摘錄中的 these precepts／what is here required 指本段經文，是整理者依詮釋紀錄歸屬本段而做的對應。摘錄本身沒有寫出經節，紀錄所附的出處也只是整頁網址，沒有章節或經節；單憑現有材料，無法查核它們指的是本段哪一部分（轉臉、讓外衣、同走二里、借貸）。",
  "現有材料沒有書信 138 的章節、《駁福斯德》的段落，也沒有摘錄的上下文，所以 evidence 未補更細的位置。要補，需先在詮釋紀錄加上章節或上下文。"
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

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。

### int.mt0538.aquinas  (interpreter: 多瑪斯・阿奎那（1225–1274）; community: ic-thomist; location: https://www.newadvent.org/summa/3040.htm)
should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense. Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting.

### int.mt0538.augustine.faustum  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/140622.htm)
what is here required is not a bodily action, but an inward disposition

### int.mt0538.augustine.letter138  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/1102138.htm)
these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men

### int.mt0538.ccc2262  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Christ asks his disciples to turn the other cheek, to love their enemies

### int.mt0538.ccc2265  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Legitimate defense can be not only a right but a grave duty for someone responsible for another's life

### int.mt0538.luther  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law

### int.mt0538.luther.counsels  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
not as precepts binding on all Christians alike but as mere counsels for the perfect

### int.mt0538.mennonite  (interpreter: 《門諾觀點信綱》第 22 條; community: ic-mennonite-church-usa; location: https://www.mennoniteusa.org/who-are-mennonites/what-we-believe/confession-of-faith/peace-justice-and-nonresistance/)
we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare

### int.mt0538.schleitheim  (interpreter: Schleitheim 信條（1527；J. C. Wenger 英譯）; community: ic-swiss-brethren-1527; location: https://courses.washington.edu/hist112/SCHLEITHEIM%20CONFESSION%20OF%20FAITH.htm)
The sword is ordained of God outside the perfection of Christ

### int.mt0538.tolstoy  (interpreter: 托爾斯泰（1828–1910）《My Religion》; community: ic-tolstoyan; location: https://en.wikisource.org/wiki/My_Religion/Chapter_I)
Jesus meant neither more nor less than what he said
