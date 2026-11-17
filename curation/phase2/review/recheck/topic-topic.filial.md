# Content review: topic topic.filial

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.filial",
 "title_zh": "孝：子女該怎樣對待父母",
 "short_zh": "孝親與家庭義務",
 "concept_category_zh": [
  "人際關係"
 ],
 "question_zh": "子女對父母的義務是什麼？做到哪一步才算孝？順從父母就是孝嗎？",
 "description_zh": "論語 2.5–2.8 記四個人（孟懿子、孟武伯、子游、子夏）問孝，孔子各給不同回答；孟子 4A26 談「不孝有三」。歷代注釋對同一句話常有不同讀法，這裡把各家讀法並列。",
 "members": [
  {
   "claim_id": "clm.an0205.a",
   "reason_zh": "孔子對樊遲說明「無違」：生前、死後都依禮對待（對象原文省略，依語境指父母）。",
   "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
  },
  {
   "claim_id": "clm.an0205.b",
   "reason_zh": "朱熹的讀法：孔子擔心孟懿子會錯意，把順從父母的命令當成孝。",
   "quote": "而以從親之令為孝"
  },
  {
   "claim_id": "clm.an0206.a",
   "reason_zh": "朱熹的讀法：子女體會父母擔心自己生病，因而謹慎保全自己，這可以算是孝。",
   "quote": "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"
  },
  {
   "claim_id": "clm.an0206.b",
   "reason_zh": "馬融的讀法：孝子不做壞事，只有生病才讓父母擔心。",
   "quote": "言孝子不妄爲非唯疾病然後使父母憂"
  },
  {
   "claim_id": "clm.an0206.c",
   "reason_zh": "朱熹記錄的舊說：讓父母只需擔心你生病，才可說是孝。",
   "quote": "乃可謂孝"
  },
  {
   "claim_id": "clm.an0207.a",
   "reason_zh": "孔子以反問「不敬，何以別乎？」暗示只供養而無敬就談不上孝（結論為隱含，原文未直述）。",
   "quote": "不敬，何以別乎？"
  },
  {
   "claim_id": "clm.an0208.a",
   "reason_zh": "孔子反問：有事時年輕人代長輩操勞，有酒食時奉給長輩享用，這樣就算孝嗎？",
   "quote": "曾是以為孝乎？"
  },
  {
   "claim_id": "clm.an0208.b",
   "reason_zh": "朱熹的讀法：事親最難的是「色」（朱注以孝子的和氣、愉色、婉容來說明；「色」是子女自己的，屬整理者的歸納）。",
   "quote": "色難，謂事親之際，惟色為難也。"
  },
  {
   "claim_id": "clm.an0208.c",
   "reason_zh": "舊說：難在承順父母的臉色。",
   "quote": "舊說，承順父母之色為難"
  },
  {
   "claim_id": "clm.m4a26.a",
   "reason_zh": "孟子說不孝有三種，沒有後嗣最嚴重。",
   "quote": "不孝有三，無後為大。"
  },
  {
   "claim_id": "clm.m4a26.b",
   "reason_zh": "趙岐列出的三不孝，第一項是迎合父母、使父母陷於不義。",
   "quote": "阿意曲從，陷親不義"
  },
  {
   "claim_id": "clm.m4a26.c",
   "reason_zh": "朱熹與范氏討論：舜為了避免無後而不先稟告父母就娶妻，這在什麼條件下才正當。",
   "quote": "舜告焉則不得娶，而終於無後矣。"
  }
 ]
}
```

## Member claims
```json
[
 {
  "id": "clm.an0205.a",
  "segment_ids": [
   "analects.02.05"
  ],
  "tradition": "confucianism",
  "claim_type": "action_obligation",
  "title_zh": "孝＝生事、死葬、祭皆以禮",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "孝就是「無違」；孔子向樊遲說明：生時依禮事奉，死後依禮安葬、依禮祭祀。（「事、葬、祭」的對象原文省略，依問孝的語境指父母。）",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "子曰：「無違。」"
     },
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
     },
     {
      "segment_id": "analects.02.05",
      "role": "translation",
      "quote": "That parents, when alive, be served according to propriety"
     }
    ],
    "note_zh": "賓語「父母」是補足的：原文三個「之」沒有寫出對象。Legge 英譯補為 parents。朱注「生事葬祭，事親之始終具矣」是對全句的概括，不是對「之」的逐字釋義。"
   }
  },
  "justifications": [],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "孟懿子（問者，孔子只答以「無違」）；「生，事之以禮……」的說明是孔子在樊遲問「何謂也」後對樊遲說的",
   "conditions_zh": "生時事奉；死後安葬、祭祀。皆以禮為準；「禮」的內容原文未說",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "孟懿子問孝"
     },
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "樊遲曰：「何謂也？」"
     },
     {
      "segment_id": "analects.02.05",
      "role": "original",
      "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
     }
    ],
    "note_zh": "原文沒有記載樊遲把這段說明轉告孟懿子。是否普遍適用於所有為人子者，原文未說；注疏的讀法見 known_issues_zh。"
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [
   "clm.an0205.b"
  ],
  "known_issues_zh": [
   "「無違」沒有寫出不違的是什麼；原文只在樊遲問「何謂也」後，以「生，事之以禮……」說明。Legge 作 not being disobedient，也沒寫對象，〔整理者推論〕英文字面容易被讀成不違逆父母。朱注：「無違，謂不背於理」，又說夫子「恐其失指，而以從親之令為孝」，即排除「順從父母之命就是孝」的讀法。本主張只依原文對話把「無違」連到「以禮」，不採任何一方的補足。",
   "「禮」的內容原文未說。朱注：「禮，即理之節文也」；集注引胡氏：「得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣」，把「以禮」讀成守住身分的分寸，過與不及都算不孝。這是朱注社群（ic-zhuxi-jizhu）的讀法，依「一主張一社群」，不列入本主張的 scope 或 exceptions。",
   "原文沒有給理由。朱注：「人之事親，自始至終，一於禮而不苟，其尊親也至矣」，是注疏層的理由；理由同上，不列入本主張的 justifications。",
   "適用範圍：朱注「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」，同時給出針對三家僭禮、和不專指三家兩種讀法。集注另引程子「各因其材之高下，與其所失而告之，故不同也」，此語記在 analects.02.08 的位置，是對數章問孝答語不同的總評。〔整理者推論〕依這兩條，把本章普遍化為對所有子女的規範需要詮釋。"
  ]
 },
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
 },
 {
  "id": "clm.an0206.a",
  "segment_ids": [
   "analects.02.06"
  ],
  "tradition": "confucianism",
  "claim_type": "virtue_or_character",
  "title_zh": "朱熹主解：體會父母憂子之疾而謹慎守身，可以為孝",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.an0206.zhuxi.main"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹主解（讀法甲）"
  },
  "principle": {
   "statement_zh": "父母愛子，常擔心子女生病；為人子者體會這份心、以父母之心為心，守身自然謹慎。朱熹以反問認為這樣可以算是孝。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0206.zhuxi.main",
      "quote": "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。"
     },
     {
      "interpretation_id": "int.an0206.zhuxi.main",
      "quote": "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"
     },
     {
      "segment_id": "analects.02.06",
      "role": "commentary",
      "quote": "豈不可以為孝乎"
     }
    ],
    "note_zh": "朱注以「豈不可以為孝乎」反問作結，把守身之謹連回孟武伯所問的孝。"
   }
  },
  "justifications": [
   {
    "statement_zh": "父母愛子之心無所不至，常擔心子女生病。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.an0206.zhuxi.main",
       "quote": "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。"
      }
     ]
    },
    "kind": "appeal_to_human_nature"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "為人子者（朱注「人子」）",
   "conditions_zh": null,
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0206.zhuxi.main",
      "quote": "人子體此"
     }
    ]
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.an0206.b",
   "clm.an0206.c"
  ],
  "known_issues_zh": [
   "朱熹在同段並列「舊說」（int.an0206.jiushuo：「人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝」）並評為「亦通」；《論語集解》引馬融（int.an0206.marong）作「言孝子不妄爲非唯疾病然後使父母憂」。這兩說把孝放在子女不作不義、讓父母只剩疾病可憂；朱熹主解則放在子女體會父母憂疾之心而謹慎守身〔整理者推論〕。所以整筆的詮釋狀態標為存在爭議；元素層的「需詮釋」只表示這是朱熹對經文的讀法。alternatives 列了 clm.an0206.b、c，各自承載哪一說以該筆為準。",
   "「其疾」屬子女，並不是本讀法與他說的分界：朱注「惟恐其有疾病」承「父母愛子之心」，舊說「獨以其疾為憂」、馬融「唯疾病然後使父母憂」也都指子女的疾病，Legge 譯文作 \"lest their children should be sick\"〔整理者推論〕。",
   "原文「孟武伯問孝。子曰：『父母唯其疾之憂。』」是答孟武伯之問；程子對 2.5–2.8 的總評（int.an0205-08.chengzi，位於 analects.02.08）說孔子「各因其材之高下，與其所失而告之」，朱熹則以「人子」泛稱。這句答語是只針對問者，還是可推及所有人子，集注沒有調和；程子語是四章總評，用來限制 2.6 屬推論〔整理者推論〕。",
   "朱注「凡所以守其身者」只說「守其身」，沒有說明是保養身體還是守住操行，本筆不作限定。"
  ]
 },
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
 },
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
 },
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
 },
 {
  "id": "clm.an0208.a",
  "segment_ids": [
   "analects.02.08"
  ],
  "tradition": "confucianism",
  "claim_type": "virtue_or_character",
  "title_zh": "弟子服勞、先生饌，就算孝嗎？（反問）",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "孔子反問：有事時「弟子服其勞」，有酒食時「先生饌」，這樣就算孝了嗎？",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "original",
      "quote": "有事弟子服其勞，有酒食先生饌，曾是以為孝乎？"
     },
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "先生，父兄也。饌，飲食之也。"
     },
     {
      "segment_id": "analects.02.08",
      "role": "translation",
      "quote": "the young take the toil of them, and if, when the young have wine and food, they set them before their elders"
     }
    ],
    "note_zh": "原文在這句之前先答「色難」，本筆只記其後的反問。詞義依注疏與譯文：朱注「先生，父兄也」「饌，飲食之也」，即「先生」是名詞、「饌」作動詞；Legge 把「弟子」譯作 the young、「先生」譯作 elders，「先生饌」譯作 set them before their elders。「先生」一詞，朱注作父兄，Legge 作泛稱的年長者，兩說並存。"
   }
  },
  "justifications": [
   {
    "statement_zh": "朱注認為，事親時難在臉色（深愛者自然有和氣、愉色、婉容），所以只是服勞、奉養還不足以算孝。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.an0208.zhuxi.main",
       "quote": "故事親之際，惟色為難耳，服勞奉養未足為孝也。"
      },
      {
       "segment_id": "analects.02.08",
       "role": "commentary",
       "quote": "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容"
      }
     ],
     "note_zh": "原文本身只有反問，沒有說明理由；這條理由是朱熹的讀法。"
    },
    "kind": "conceptual_definition"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "回答子夏「問孝」；原文說「弟子」對「先生」，朱注解「先生」為父兄",
   "conditions_zh": "程子認為孔子各依發問者的資質與缺失作答，此答針對子夏「能直義而或少溫潤之色」。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "original",
      "quote": "子夏問孝"
     },
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "先生，父兄也。"
     },
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "子夏能直義而或少溫潤之色"
     },
     {
      "interpretation_id": "int.an0205-08.chengzi",
      "quote": "各因其材之高下，與其所失而告之，故不同也。"
     }
    ],
    "note_zh": "「子夏問孝」「弟子」「先生」是原文用字；「父兄」一義出自朱注；conditions 出自集注所引程子。"
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [
   "clm.an0208.b",
   "clm.an0208.c"
  ],
  "known_issues_zh": [
   "分類分歧：模型判為構成性規則，整理者判為德性類；待人工決定分類政策。",
   "本章孔子先答「色難」，本筆只記其後服勞、饌食的反問。「色難」本身及其兩種讀法（朱注：事親之際惟色為難；舊說：承順父母之色為難，亦通）不在本筆處理。〔整理者推論〕alternatives 所列 clm.an0208.b、clm.an0208.c 可能處理「色難」，本輪材料無法核對。",
   "原文未明言服勞、饌食為何不足以為孝；justifications 所收理由出自朱注，不是原文。",
   "reading.basis 為 primary_text，但 justifications 與 scope 取自集注（朱熹、程子），已分別標為 tradition_commentary。"
  ]
 },
 {
  "id": "clm.an0208.b",
  "segment_ids": [
   "analects.02.08"
  ],
  "tradition": "confucianism",
  "claim_type": "virtue_or_character",
  "title_zh": "朱熹：事親惟色為難（孝子的愉色婉容）",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.an0208.zhuxi.main"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹主解（色＝子女之色）"
  },
  "principle": {
   "statement_zh": "「色難」指事親時最難的是「色」；光是代勞、奉養還不足以為孝。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "色難，謂事親之際，惟色為難也。"
     },
     {
      "interpretation_id": "int.an0208.zhuxi.main",
      "quote": "故事親之際，惟色為難耳，服勞奉養未足為孝也。"
     }
    ]
   }
  },
  "justifications": [
   {
    "statement_zh": "孝子有深愛，必有和氣；有和氣，必有愉色；有愉色，必有婉容。所以事親時惟色為難，代勞、奉養還不足以為孝。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "analects.02.08",
       "role": "commentary",
       "quote": "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容；故事親之際，惟色為難耳，服勞奉養未足為孝也。"
      }
     ]
    },
    "kind": "appeal_to_human_nature"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "子夏（程子：子夏「能直義而或少溫潤之色」，孔子依其所失而告之）",
   "conditions_zh": "事親之際（朱注語）",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "子夏能直義而或少溫潤之色"
     },
     {
      "interpretation_id": "int.an0205-08.chengzi",
      "quote": "各因其材之高下，與其所失而告之，故不同也。"
     },
     {
      "segment_id": "analects.02.08",
      "role": "commentary",
      "quote": "色難，謂事親之際，惟色為難也。"
     }
    ]
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.an0208.a",
   "clm.an0208.c"
  ],
  "known_issues_zh": [
   "朱熹在主解之後自注「舊說，承順父母之色為難，亦通」（int.an0208.jiushuo），即承認以「色」為父母之色的讀法也說得通，並未排斥舊說。其他讀法另立主張，見 alternatives。",
   "〔整理者推論〕朱注沒有明說「色」是誰的色。本主張以「色」為子女自己的容色，是根據朱注以孝子的和氣、愉色、婉容來說明「惟色為難」，並對照舊說的「承順父母之色」歸納而來；朱注這串推論的結論是「惟色為難」，不是「色指子女之色」。",
   "〔整理者推論〕程子說孔子此答是針對子夏「或少溫潤之色」的個別提點（因材施教）；朱熹「事親之際，惟色為難」的斷語則沒有限定對象。把「色難」推廣為所有事親子女的通則，是詮釋上的延伸，文本沒有明說。",
   "〔整理者推論〕理由的 kind 歸為 appeal_to_human_nature 是整理者的歸類：朱注把「有深愛者必有和氣……必有婉容」當作孝子情感必然外顯的一般規律。其 status 依本知識庫約定維持 interpretive（explicit 只用於原文層）。"
  ]
 },
 {
  "id": "clm.an0208.c",
  "segment_ids": [
   "analects.02.08"
  ],
  "tradition": "confucianism",
  "claim_type": "action_obligation",
  "title_zh": "舊說：難在承順父母的臉色",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.an0208.jiushuo"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹所記舊說（色＝父母之色）"
  },
  "principle": {
   "statement_zh": "「色難」指承順父母的臉色是難事。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0208.jiushuo",
      "quote": "舊說，承順父母之色為難，亦通。"
     }
    ]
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
    "evidence": [
     {
      "segment_id": "analects.02.08",
      "role": "original",
      "quote": "子夏問孝"
     },
     {
      "interpretation_id": "int.an0205-08.chengzi",
      "quote": "各因其材之高下，與其所失而告之，故不同也。"
     }
    ],
    "note_zh": "原文是孔子回答子夏問孝。集注引程子：「各因其材之高下，與其所失而告之」，說明孔子對懿子、武伯、子游、子夏的回答各有針對。舊說本身沒有說明適用對象與條件，因此兩欄留空。"
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.an0208.a",
   "clm.an0208.b"
  ],
  "known_issues_zh": [
   "「舊說」是朱熹集注轉述的未具名前人說法，原出處不詳；這個讀法僅見於集注的轉述，所以詮釋社群標為朱熹集注。",
   "朱熹主解以「色」為孝子（事親者）自己的臉色：「孝子之有深愛者，必有和氣；有和氣者，必有愉色」，故「事親之際，惟色為難耳」。舊說排在主解之後，評為「亦通」，是朱熹並列的次要讀法，不是他的主張。",
   "集注引程子：「子夏能直義而或少溫潤之色」，以子夏本人缺少溫潤之色說明孔子為何這樣回答。〔整理者推論〕這與朱熹主解（色＝行孝者之色）方向一致，與舊說（色＝父母之色）對立；但程子沒有直接解釋「色難」二字。",
   "interpretation_status 標 contested，指集注中對「色」屬於誰有兩種互斥讀法並存：舊說（本條）與朱熹主解（見 alternatives 中的 clm.an0208.b）；不是指有人明文駁斥舊說，朱熹對舊說的評語是「亦通」。",
   "〔整理者推論〕claim_type 標 action_obligation，是整理者對舊說隱含規範的歸類：孔子以「色難」答「問孝」，依舊說可推出事親者應承順父母之色。舊說原文只說此事「為難」，沒有明言義務。是否改用描述性類型屬分類法問題，留待專案負責人決定。"
  ]
 },
 {
  "id": "clm.m4a26.a",
  "segment_ids": [
   "mencius.4A.26"
  ],
  "tradition": "confucianism",
  "claim_type": "value_ranking",
  "title_zh": "不孝有三，無後為大；舜不告而娶",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "不孝有三種，其中以沒有後嗣最為嚴重。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.26",
      "role": "original",
      "quote": "不孝有三，無後為大。"
     }
    ]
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
    "note_zh": "原文未限定對象；「不孝」一詞隱含子女身分，這是整理者推論。"
   }
  },
  "exceptions": [
   {
    "statement_zh": "舜沒有稟告就娶妻，原文說這是「為無後也」；君子認為這等同已經稟告。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.4A.26",
       "role": "original",
       "quote": "舜不告而娶，為無後也，君子以為猶告也。"
      },
      {
       "segment_id": "mencius.4A.26",
       "role": "translation",
       "quote": "lest he should have no posterity"
      }
     ],
     "note_zh": "「為」讀去聲（為了、因為）依朱注「為無之為，去聲」。讀成「為了避免無後」，可對照朱注「舜告焉則不得娶，而終於無後矣」與 Legge 作 lest he should have no posterity。這筆針對的是 assumptions[0] 的「娶前稟告」，不是 principle；對「無後為大」而言，舜的事是應用。朱注把它定為「權」（「告者禮也。不告者權也」，見 clm.m4a26.c），「例外」是整理者對「權」的概括。朱注又說「蓋權而得中，則不離於正矣」；范氏限定「若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也」。原文沒有「權」字，也沒有這些限定。"
    }
   }
  ],
  "assumptions": [
   {
    "statement_zh": "娶妻前稟告，屬於禮。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.4A.26",
       "role": "commentary",
       "quote": "告者禮也。"
      }
     ],
     "note_zh": "朱注：「告者禮也。不告者權也。」原文只以「君子以為猶告也」暗示稟告是常規。候選 c2 原為模型推論，改引朱注。"
    },
    "kind": "social_order"
   }
  ],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [
   "clm.m4a26.b",
   "clm.m4a26.c"
  ],
  "known_issues_zh": [
   "「三」的具體內容不在原文。趙岐（經朱注轉引）列為「阿意曲從，陷親不義」「家貧親老，不為祿仕」「不娶無子，絕先祖祀」三事；這是趙岐的讀法，見 clm.m4a26.b，本主張不把它寫進 justifications。",
   "「為」讀去聲、舜的做法是「權」、「權而得中」，以及范氏「若父非瞽瞍，子非大舜……則天下之罪人也」的限定，都出自朱熹集注，屬 clm.m4a26.c 的讀法；原文只記述舜的行為和君子的評語。本輪材料無法確認 c 是否已收范氏的限定。",
   "〔整理者推論〕舜的事放在 exceptions，是相對於 assumptions[0] 的「娶前稟告」，不是 principle 的例外。由此可推出：在原文脈絡裡，避免無後的分量重於娶前稟告；原文沒有直接寫出這個比較，所以 principle 不寫。exceptions 欄能否對應 assumptions 而非 principle，屬欄位定義，留給專案負責人。"
  ]
 },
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
 },
 {
  "id": "clm.m4a26.c",
  "segment_ids": [
   "mencius.4A.26"
  ],
  "tradition": "confucianism",
  "claim_type": "action_prohibition",
  "title_zh": "朱熹／范氏：不告是權，權非體道者不能用",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.m4a26.zhuxi.quan",
    "int.m4a26.fanshi"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹（含所引范氏）"
  },
  "principle": {
   "statement_zh": "朱熹：稟告是禮，不稟告是權；權而得中，就不離於正。范氏：常道人人可守，權只有體道者能用；權本是出於不得已的。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhuxi.quan",
      "quote": "告者禮也。不告者權也。"
     },
     {
      "segment_id": "mencius.4A.26",
      "role": "commentary",
      "quote": "蓋權而得中，則不離於正矣。"
     },
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "常道人皆可守，權非體道者不能用也。蓋權出於不得已者也"
     }
    ],
    "note_zh": "朱注把權說成得中則不離於正，並不是把禮與權對立。范氏「蓋權出於不得已者也」是在說明權的性質，不是另加一個並列條件。"
   }
  },
  "justifications": [
   {
    "statement_zh": "朱熹：舜如果稟告，就娶不成，最後會沒有後代。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.4A.26",
       "role": "commentary",
       "quote": "舜告焉則不得娶，而終於無後矣。"
      }
     ]
    },
    "kind": "other"
   },
   {
    "statement_zh": "范氏：道有正有權；正是萬世之常，權是一時之用。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.m4a26.fanshi",
       "quote": "天下之道，有正有權。正者萬世之常，權者一時之用。"
      }
     ]
    },
    "kind": "conceptual_definition"
   }
  ],
  "claimed_consequences": [
   {
    "statement_zh": "范氏：若父非瞽瞍、子非大舜，而想不告而娶，就是天下的罪人。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.m4a26.fanshi",
       "quote": "若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。"
      }
     ]
    },
    "outcome_type": "moral_evaluation",
    "direction": "if_violated"
   }
  ],
  "scope": {
   "addressees_zh": "常道：人人可守；權：只限體道者（范氏）",
   "conditions_zh": "權出於不得已（范氏）",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "常道人皆可守，權非體道者不能用也。"
     },
     {
      "interpretation_id": "int.m4a26.fanshi",
      "quote": "蓋權出於不得已者也"
     }
    ],
    "note_zh": "《孟子》本文沒有說明適用範圍；這裡的範圍是范氏注語所說。"
   }
  },
  "exceptions": [
   {
    "statement_zh": "朱熹：舜不告而娶是權，「猶告」是說與告同。范氏：權只有體道者能用；父非瞽瞍、子非大舜，而想不告而娶，是天下的罪人。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.m4a26.zhuxi.quan",
       "quote": "不告者權也。"
      },
      {
       "segment_id": "mencius.4A.26",
       "role": "commentary",
       "quote": "猶告，言與告同也。"
      },
      {
       "interpretation_id": "int.m4a26.fanshi",
       "quote": "權非體道者不能用也。"
      },
      {
       "interpretation_id": "int.m4a26.fanshi",
       "quote": "若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。"
      }
     ],
     "note_zh": "正面認可舜不告的是朱熹；范氏只用反面條件句表述，沒有正面說舜的情形成立。「父非瞽瞍」講父親，「子非大舜」講當事人本人，兩者不同。"
    }
   }
  ],
  "assumptions": [
   {
    "statement_zh": "孟子原文：不孝有三，以無後為最大。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.4A.26",
       "role": "original",
       "quote": "不孝有三，無後為大。"
      },
      {
       "segment_id": "mencius.4A.26",
       "role": "translation",
       "quote": "to have no posterity is the greatest of them"
      }
     ]
    },
    "kind": "other"
   }
  ],
  "interpretation_status": "reasonable_interpretation",
  "alternatives": [
   "clm.m4a26.a",
   "clm.m4a26.b"
  ],
  "known_issues_zh": [
   "范氏身分未考定（int.m4a26.fanshi 標頭：「身分本輪未考定」）。范氏的話是朱熹《集注》所引，文本沒有明說朱熹是否完全同意，不能直接當成朱熹自己的話；本主張各句已分別標出朱熹或范氏。",
   "范氏的限定「若父非瞽瞍，子非大舜」是只限舜本人，還是可以類推到處境相近的人，文本沒有定論。〔整理者推論〕「舜的情形不在『天下之罪人』之列」是從這句反面條件推出的，范氏沒有正面說。",
   "本主張同時含有許可（朱熹：舜不告是權）與禁止（范氏：父非瞽瞍、子非大舜而不告而娶，是天下的罪人）兩面，禁止的部分只見於 claimed_consequences 與 exceptions。claim_type 標 action_prohibition 是否合適屬分類政策，留給專案負責人決定，本輪未改。",
   "provenance 的整理說明「這筆把原文的例外收窄」是整理者的判斷：孟子原文只記舜一事，沒有陳述一般性的例外，范氏是另外加上「父非瞽瞍，子非大舜」的限定。provenance 鎖定，本輪不改其文字。",
   "趙氏「三者之中，無後為大」屬另一詮釋社群（ic-zhaoqi-zhangju），本主張不引；「無後為大」改引孟子原文。"
  ]
 }
]
```

## All other claims (titles and principles only, to check for clear omissions)
```json
[
 {
  "id": "clm.an1436.a",
  "title_zh": "以直報怨，以德報德",
  "principle": "用「直」回報怨，用「德」回報德。"
 },
 {
  "id": "clm.an1436.b",
  "title_zh": "朱熹：「直」＝對所怨之人的愛憎取捨全出於公心、不帶私意",
  "principle": "對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必以德回報，不可忘。"
 },
 {
  "id": "clm.an1523.a",
  "title_zh": "己所不欲，勿施於人（恕）",
  "principle": "子貢問有沒有一句話可以終身奉行；孔子以「其恕乎」作答（不是直接斷言的語氣），並說：自己不想要的，不要加在別人身上。"
 },
 {
  "id": "clm.an1523.b",
  "title_zh": "朱熹集注（含所引尹氏）：推己及物；求仁之方",
  "principle": "朱熹以「推己及物」注此章；尹氏說孔子這是告訴子貢「求仁之方」。"
 },
 {
  "id": "clm.mt0510.a",
  "title_zh": "為義受逼迫的人有福，要歡喜",
  "principle": "為義受逼迫的人有福；你們因「我」的緣故被人辱罵、逼迫、捏造各樣壞話攻擊時，也是有福的；要歡喜快樂。"
 },
 {
  "id": "clm.mt0538.a",
  "title_zh": "不要與惡人作對；轉過另一邊臉（經文層）",
  "principle": "不要抵抗惡人；有人打你的右臉，連另一邊也轉給他；有人想告你、要拿你的裡衣，連外衣也讓給他；有人強迫你走一里，就陪他走二里；求你的就給他，想向你借貸的不要拒絕。"
 },
 {
  "id": "clm.mt0538.augustine",
  "title_zh": "奧古斯丁：這些誡命主要關乎內心的態度",
  "principle": "這些誡命與其說關乎人前的外在行為，不如說關乎內心的態度；《駁福斯德》更說，這裡要求的不是身體的行動，而是內在的心態。"
 },
 {
  "id": "clm.mt0538.aquinas",
  "title_zh": "阿奎那：心志上常備遵行；為公共善有時須另行行動",
  "principle": "這些誡命（摘錄沒有寫出所指）應當隨時存於心志的預備中：準備好遵行，必要時不抵抗、不自衛。"
 },
 {
  "id": "clm.mt0538.ccc",
  "title_zh": "天主教教理：門徒要轉臉、愛仇敵（另見正當防衛）",
  "principle": "基督要求門徒轉過另一邊臉、愛他們的仇敵。"
 },
 {
  "id": "clm.mt0538.luther",
  "title_zh": "路德：兩類人、兩種法",
  "principle": "亞當的子孫分為兩類——在基督之下屬上帝國的人，與在政權之下屬世界國的人；這兩類人有兩種法。"
 },
 {
  "id": "clm.mt0538.mennonite",
  "title_zh": "門諾會：即使面對暴力與戰爭也不抵抗",
  "principle": "跟隨基督走和平之路：行公義、促成和好，即使面對暴力與戰爭也實踐不抵抗。"
 },
 {
  "id": "clm.mt0538.tolstoy",
  "title_zh": "托爾斯泰：耶穌的意思就是祂所說的，不多也不少",
  "principle": "耶穌的意思不多也不少，就是祂所說的。"
 },
 {
  "id": "clm.mt0543.a",
  "title_zh": "要愛仇敵，為逼迫你們的人禱告",
  "principle": "要愛你們的仇敵，為逼迫你們的人禱告。"
 },
 {
  "id": "clm.mt0548.a",
  "title_zh": "你們要（或：將會）完全，如同天父完全",
  "principle": "你們要完全（或：你們將會完全），如同你們天上的父是完全的。"
 },
 {
  "id": "clm.mt0601.a",
  "title_zh": "行義不要為了給人看；施捨要在暗中",
  "principle": "要小心，不要為了讓人看見而在人前行你們的義；施捨時不要在自己面前吹號張揚，要在暗中，連左手也不讓知道右手所做的。"
 },
 {
  "id": "clm.mt0712.a",
  "title_zh": "金律：你們願意人怎樣待你們，也要怎樣待人",
  "principle": "凡你們希望別人怎樣對待你們，你們也要照樣對待他們。"
 },
 {
  "id": "clm.m2a6.a",
  "title_zh": "擴充四端",
  "principle": "凡是自身有四端的人，知道把它們全都擴而充之，就會像火剛燃起、泉剛湧出。"
 },
 {
  "id": "clm.m2a6.b",
  "title_zh": "朱熹（含所引程子、謝氏）：反求默識而擴充；四端是情、仁義禮智是性",
  "principle": "學者應就此章所論的性情、心之體用反求默識，並加以擴充（朱熹注）；人人都有此心，只有君子能擴而充之，不能的人是自棄，但充與不充在於自己（程子）。"
 },
 {
  "id": "clm.m4a17.a",
  "title_zh": "男女授受不親；嫂溺援之以手（權）",
  "principle": "男女之間授受不親，這是禮。"
 },
 {
  "id": "clm.m4a17.b",
  "title_zh": "朱熹：權而得中，是乃禮也",
  "principle": "「權」是秤錘，稱量輕重、往來移動以取中；權衡得中，本身就是禮。"
 },
 {
  "id": "clm.m6a10.a",
  "title_zh": "舍生取義",
  "principle": "生與義都是我想要的；兩者不能兼得時，捨生而取義。生是我想要的，但有比生更想要的，所以不苟且求得；死是我厭惡的，但有比死更厭惡的，所以有些禍患不躲避。"
 }
]
```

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

### analects.02.06/original
孟武伯問孝。子曰：「父母唯其疾之憂。」

### analects.02.06/translation
Chapter VI. Mang Wu asked what filial piety was. The Master said, "Parents are anxious lest their children should be sick."

### analects.02.06/commentary
武伯，懿子之子，名彘。言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣，豈不可以為孝乎？舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### analects.02.07/commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### analects.02.08/original
子夏問孝。子曰：「色難。有事弟子服其勞，有酒食先生饌，曾是以為孝乎？」

### analects.02.08/translation
Chapter VIII. Tsze-hsia asked what filial piety was. The Master said, "The difficulty is with the countenance. If, when their elders have any troublesome affairs, the young take the toil of them, and if, when the young have wine and food, they set them before their elders, is this to be considered filial piety?"

### analects.02.08/commentary
食，音嗣。◯ 色難，謂事親之際，惟色為難也。食，飯也。先生，父兄也。饌，飲食之也。曾，猶嘗也。蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容；故事親之際，惟色為難耳，服勞奉養未足為孝也。舊說，承順父母之色為難，亦通。◯ 程子曰：「告懿子，告眾人者也。告武伯者，以其人多可憂之事。子游能養而或失於敬，子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之，故不同也。」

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

### int.an0206.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.06)
舊說，人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。亦通。

### int.an0206.marong  (interpreter: 馬融（經《論語集解》）; community: ic-hanwei-jijie; location: ws-lunyu-zhushu-2)
馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非唯疾病然後使父母憂

### int.an0206.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.06)
言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣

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

### int.an0208.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.08)
舊說，承順父母之色為難，亦通。

### int.an0208.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.08)
故事親之際，惟色為難耳，服勞奉養未足為孝也。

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
  "where": "topic.description_zh「論語 2.5–2.8 是四位學生問孝」",
  "problem_type": "misattribution",
  "severity": "high",
  "explanation_zh": "依所附來源，2.5 問孝的孟懿子是「魯大夫仲孫氏」（朱注），2.6 的孟武伯是「懿子之子」，兩人都不是孔子學生；只有子游、子夏是弟子（朱注「子游，孔子弟子」）。程子也把「告懿子」與告子游、子夏分開說。「四位學生」與來源不符。",
  "suggested_fix_zh": "改為「論語 2.5–2.8 記四個人（孟懿子、孟武伯、子游、子夏）問孝，孔子各給不同回答」，或寫「四人問孝」，不要稱為學生。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0208.a].reason_zh「讓長輩先吃」",
  "problem_type": "mistranslation",
  "severity": "medium",
  "explanation_zh": "該主張依朱注把「先生」當名詞（「先生，父兄也」）、「饌」當動詞（「飲食之也」），Legge 也譯作 set them before their elders。「讓長輩先吃」把「先」讀成副詞「先」，是本主張和所附注釋、譯文都沒有採用的讀法，等於把另一種讀法塞進 reason。",
  "suggested_fix_zh": "改為「孔子反問：有事時年輕人代長輩操勞，有酒食時奉給長輩吃，這樣就算孝嗎？」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0206.a].quote「人子體此」",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "引文片段只有「人子體此」四字，看不出它在講孝，也看不出「體」的是什麼。主張證據裡朱熹把這件事連回孝的句子是「豈不可以為孝乎」，而「守其身者，自不容於不謹」才是內容所在。",
  "suggested_fix_zh": "quote 改用「人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣」或「豈不可以為孝乎」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0206.a].reason_zh「因而謹慎保全自己」",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "該主張的 known_issues 明說朱注「守其身」沒有分清是保養身體還是守住操行，本筆不作限定。「保全自己」偏向保護身體，收窄了朱注原意。",
  "suggested_fix_zh": "改為「因而謹慎守身，朱熹認為這可以算是孝」，保留「守身」原詞。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0206.c].reason_zh 與 quote",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "舊說的關鍵是「使父母不以其陷於不義為憂」，reason 寫成「讓父母只需擔心你生病」，沒有寫出「不擔心你陷於不義」這一半，和朱熹主解的差別就看不出來。quote「乃可謂孝」只有結語，看不出內容。",
  "suggested_fix_zh": "reason 改為「朱熹記錄的舊說：子女能讓父母不必擔心自己陷於不義，只擔心自己生病，才可說是孝」；quote 改用「人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0207.a].reason_zh「孔子說只有供養不夠，必須有敬」",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "主張的 note_zh 說「孝須有敬」是反問句「不敬，何以別乎？」的隱含結論，原文沒有直接這樣說。reason 用「孔子說……必須有敬」，把推論寫成了原文的直述。",
  "suggested_fix_zh": "改為「孔子反問：當時的孝只是能養，不敬，憑什麼分別？意思是孝不能只有供養」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0208.b].reason_zh「子女自己的和顏悅色」",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "主張的 known_issues 標了〔整理者推論〕：朱注沒有明說「色」是誰的色，「色＝子女之色」是整理者從「孝子……必有愉色……必有婉容」歸納出來的。reason 把它直接寫成「朱熹的讀法」，quote「色難，謂事親之際，惟色為難也」也看不出是子女的色。",
  "suggested_fix_zh": "改為「朱熹的讀法：事親最難在『色』，他以孝子有深愛必有愉色、婉容來說明（色指子女之色是整理者的歸納）」，或把 quote 換成「有愉色者，必有婉容；故事親之際，惟色為難耳」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.m4a26.c].reason_zh「朱熹與范氏討論……何時可以成立」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "范氏的話是朱熹集注引用的，兩人沒有「討論」。而且朱熹只把不告定為「權」、說「權而得中，則不離於正」，沒有討論「何時成立」；限定條件（體道者、父非瞽瞍子非大舜）是范氏說的。",
  "suggested_fix_zh": "改為「朱熹把舜不先稟告父母就娶妻定為『權』；集注所引范氏限定只有體道者能用權，否則是天下的罪人」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0205.b].reason_zh「孔子擔心有人把順從父母的命令當成孝」",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "朱注「恐其失指，而以從親之令為孝」的「其」指孟懿子（「夫子以懿子未達而不能問」），不是泛指「有人」。",
  "suggested_fix_zh": "改為「朱熹的讀法：孔子擔心孟懿子誤會，把順從父母的命令當成孝，所以向樊遲說明」。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「論語 2.5–2.8 是四位學生問孝」",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "2.5 的孟懿子、2.6 的孟武伯並非孔子弟子。同一檔案收錄的朱注寫孟懿子是「魯大夫仲孫氏」，孟武伯是「懿子之子」。只有 2.7 的子游和 2.8 的子夏是弟子。「四位學生」與來源文字不符。",
  "suggested_fix_zh": "改成「四位問孝者（孟懿子、孟武伯、子游、子夏）」，或寫「四人問孝」，不要用「學生」。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.m4a26.c 的 quote「告者禮也。不告者權也。」與 reason_zh",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "這句 quote 只講稟告屬禮、不稟告屬權。它沒有出現孝、父母或子女義務，單看無法說明這則主張在回答「子女對父母的義務是什麼」。要靠孟子原文的「不孝有三，無後為大」和舜的脈絡才能連到孝。reason_zh 也沒有交代這個連結，只寫「何時可以成立」，讀者看不出「成立」指什麼。",
  "suggested_fix_zh": "quote 改取能顯示孝與父母的片段，例如「舜告焉則不得娶，而終於無後矣」或「若父非瞽瞍，子非大舜」。reason_zh 補明這是在討論為避免無後而不稟告父母的行為是否正當。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.m4a26.c 的 reason_zh：「朱熹與范氏討論……」",
  "problem_type": "misattribution",
  "severity": "low",
  "explanation_zh": "所附 quote 是朱熹的話（int.m4a26.zhuxi.quan），不是范氏的話。范氏的限定是另一段文字。reason_zh 把兩人並列，卻只用朱熹的 quote 支撐。",
  "suggested_fix_zh": "reason_zh 改成「朱熹把舜不稟告而娶定為『權』（范氏另有限定）」，或再補一條范氏的 quote。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0207.a 的 reason_zh：「孔子說只有供養不夠，必須有敬。」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "quote 是反問句「不敬，何以別乎？」。主張自己的 note_zh 寫明「孝須有敬」是隱含結論，原文沒有直述，「別」的雙方也未寫出。reason_zh 卻把這個結論寫成「孔子說」，等於把推論當成原文。",
  "suggested_fix_zh": "改成「孔子以反問『不敬，何以別乎？』暗示，只供養而無敬就談不上孝（結論為隱含，原文未直述）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0208.b 的 reason_zh：「……最難的是子女自己的和顏悅色。」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "quote 只說「惟色為難」，沒有說這個「色」是誰的。主張的 known_issues 明說「色＝子女自己的容色」是整理者推論，朱注並未明言。reason_zh 把「子女自己的」放進對朱熹的轉述。",
  "suggested_fix_zh": "改成「朱熹的讀法：事親最難的是『色』（朱注以孝子的和氣、愉色、婉容來說明）」，並註明「色」屬誰為整理者的歸納。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0206.a 的 quote「人子體此」與 reason_zh「謹慎保全自己」",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "quote 只有四個字，單看不出在回答孝。「孝」要靠同筆另一條證據「豈不可以為孝乎」才顯示。reason_zh 的「保全自己」偏向保養身體，但主張的 known_issues 說朱注「守其身」是保養身體還是守住操行，本筆不作限定。",
  "suggested_fix_zh": "quote 改取「豈不可以為孝乎」，或取「人子體此，而以父母之心為心」整句。reason_zh 把「保全自己」改成「謹慎守身」。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0206.c 的 reason_zh：「讓父母只需擔心你生病，才可說是孝。」",
  "problem_type": "underclaim",
  "severity": "low",
  "explanation_zh": "舊說的特點是「不以其陷於不義為憂，而獨以其疾為憂」。reason_zh 只留下「只擔心生病」，漏掉「不陷於不義」這個關鍵條件，讀起來像只管保養身體。quote「乃可謂孝」也很短。",
  "suggested_fix_zh": "reason_zh 補上「使父母不必擔心子女陷於不義」。quote 可改成較完整的「人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝」。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0208.c 的 reason_zh：「舊說：難在承順父母的臉色。」",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "clm.an0206.c 的 reason_zh 寫「朱熹記錄的舊說」，這裡只寫「舊說」，沒有交代這是朱熹集注轉述的未具名說法。同為「舊說」的標示不一致。這句 quote 也截掉了朱熹的評語「亦通」。",
  "suggested_fix_zh": "改成「朱熹所記舊說：難在承順父母的臉色（朱熹評為亦通）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "clm.an0205.a 的 reason_zh：「孔子把孝說成生前、死後都依禮對待父母。」",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "quote「生，事之以禮……」的賓語原文省略。主張的 note_zh 說「父母」是補足的，並說 Legge 補成 parents。reason_zh 把「父母」寫成孔子所說。孔子對孟懿子答的是「無違」，這個核心詞也沒出現在 reason_zh 裡，而「無違」正是 clm.an0205.b 與本主張的分歧所在。",
  "suggested_fix_zh": "改成「孔子對樊遲解釋『無違』：生時、死後都以禮事奉、安葬、祭祀（對象依問孝語境補為父母）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「歷代注釋對同一句話常有不同讀法，這裡把各家讀法並列」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "成員之間的關係並不一致。clm.an0206.b 與 clm.an0206.c 的 known_issues 說這兩條是平行紀錄而非對立讀法。clm.an0205.a 與 clm.an0205.b 也不是競爭讀法，b 本身就引用經文。clm.an0208.b 與 clm.an0208.c 才是互斥的兩種讀法。一律說成「不同讀法並列」，會讓讀者以為每組都在爭同一句的意思。",
  "suggested_fix_zh": "改成「部分章節（如 2.8『色難』）有互斥的讀法，其餘多是注家補充或轉述」，並提醒成員不代表彼此一致。"
 }
]
```
