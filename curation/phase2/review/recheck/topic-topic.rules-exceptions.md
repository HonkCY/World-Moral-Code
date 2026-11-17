# Content review: topic topic.rules-exceptions

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.rules-exceptions",
 "title_zh": "規則與例外：什麼時候可以不照常規",
 "short_zh": "規則與例外（經與權）",
 "concept_category_zh": [
  "社會秩序",
  "公義與責任"
 ],
 "question_zh": "一般規則在什麼情況下可以有例外？由誰、依什麼判斷？",
 "description_zh": "孟子用「權」說明嫂溺援之以手；舜不先稟告就娶妻，孟子記「君子以為猶告」，朱熹注把它稱為「權」。朱熹把權衡得中視為禮本身；朱注所引范氏則限定權只有體道者能用、出於不得已。基督宗教方面，阿奎那說為公共善有時須不同於不抵抗而行。",
 "members": [
  {
   "claim_id": "clm.m4a17.a",
   "reason_zh": "男女授受不親是禮，嫂子溺水用手救是權。",
   "quote": "嫂溺援之以手者，權也。"
  },
  {
   "claim_id": "clm.m4a17.b",
   "reason_zh": "朱熹：權衡得中本身就是禮。",
   "quote": "權而得中，是乃禮也。"
  },
  {
   "claim_id": "clm.m4a26.a",
   "reason_zh": "原文只記舜為了避免無後而不先稟告，君子認為等同稟告；「稟告屬禮」與「這是權」來自朱注。",
   "quote": "舜不告而娶，為無後也，君子以為猶告也。"
  },
  {
   "claim_id": "clm.m4a26.c",
   "reason_zh": "范氏（朱注所引）：權只有體道的人能用。",
   "quote": "權非體道者不能用也"
  },
  {
   "claim_id": "clm.mt0538.aquinas",
   "reason_zh": "阿奎那：為了公共善，有時必須採取不同的行動。",
   "quote": "act otherwise for the common good"
  }
 ]
}
```

## Member claims
```json
[
 {
  "id": "clm.m4a17.a",
  "segment_ids": [
   "mencius.4A.17"
  ],
  "tradition": "confucianism",
  "claim_type": "action_prohibition",
  "title_zh": "男女授受不親；嫂溺援之以手（權）",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "男女之間授受不親，這是禮。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "男女授受不親，禮也；"
     }
    ],
    "note_zh": "朱注只訓「授」「受」二字：「授，與也。受，取也」。Legge 作 'shall not allow their hands to touch in giving or receiving anything'。原文本身只說「授受不親」，沒有說明「親」具體指什麼。"
   }
  },
  "justifications": [],
  "claimed_consequences": [
   {
    "statement_zh": "嫂子溺水而不救援，是豺狼。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.4A.17",
       "role": "original",
       "quote": "嫂溺不援，是豺狼也。"
      }
     ],
     "note_zh": "被評為豺狼的，是嫂子溺水時仍不伸手救援的人，不是違反「授受不親」的人。"
    },
    "outcome_type": "moral_evaluation",
    "direction": "unspecified"
   }
  ],
  "scope": {
   "addressees_zh": "男女之間",
   "conditions_zh": "授受時",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "男女授受不親"
     }
    ],
    "note_zh": "朱注：「授，與也。受，取也」，即給與、接取；原文本身未作訓釋。"
   }
  },
  "exceptions": [
   {
    "statement_zh": "嫂子溺水時，用手救她；孟子稱之為「權」。孟子又說：天下溺，以道救；嫂溺，以手救，並反問「子欲手援天下乎？」。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.4A.17",
       "role": "original",
       "quote": "嫂溺援之以手者，權也。"
      },
      {
       "segment_id": "mencius.4A.17",
       "role": "original",
       "quote": "天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？"
      }
     ],
     "note_zh": "朱注：「言天下溺，惟道可以捄之，非若嫂溺可手援也」，並說不可「枉道求合」。"
    }
   }
  ],
  "assumptions": [],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [
   "clm.m4a17.b"
  ],
  "known_issues_zh": [
   "例外與一般規則的優先關係，原文只用「權」字表達，沒有說「救人重於禮」；這個排序屬於推論。",
   "〔整理者推論〕原文後半段「天下溺，援之以道……子欲手援天下乎？」可讀為限定「權」只適用於嫂溺這類可以手援的急難，不能比照用到救天下；原文沒有直接這樣說。",
   "本條把「權」當作「禮」的例外，依據是原文「禮也」「權也」對舉。朱注另有讀法：「權而得中，是乃禮也」，即行權得當本身就是禮，不是禮的例外。這是朱熹集注的讀法（int.m4a17.zhuxi.quan），本條依原文，不採入；clm.m4a17.b 是否收錄此讀法，本條無法確認。",
   "原文沒有說明「男女授受不親」的理由，所以 justifications 留空。朱注給了理由：「古禮，男女不親授受，以遠別也」；這屬注疏層，本條依原文，不列為 justification。",
   "「嫂溺不援，是豺狼也」評價的是不救溺嫂的人，不是違反授受不親的人，所以 direction 不用 if_violated；目前的 direction 值只有 if_followed / if_violated / unspecified，沒有「應行例外而未行」，暫標 unspecified。是否增設此值，以及本條（禁令＋例外下的救援＋對不救者的評價）是否需要複合 claim_type，屬分類政策，留待專案負責人決定。"
  ]
 },
 {
  "id": "clm.m4a17.b",
  "segment_ids": [
   "mencius.4A.17"
  ],
  "tradition": "confucianism",
  "claim_type": "constitutive_rule",
  "title_zh": "朱熹：權而得中，是乃禮也",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.m4a17.zhuxi.quan"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹"
  },
  "principle": {
   "statement_zh": "「權」是秤錘，稱量輕重、往來移動以取中；權衡得中，本身就是禮。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a17.zhuxi.quan",
      "quote": "權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。"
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
    "note_zh": "本條只錄朱注對「權」的一般訓釋；注文這一句沒有限定適用對象或條件，所以兩欄留空。原文的情境是「嫂溺」（「嫂溺援之以手者，權也」），本條不把它寫成朱熹定義的適用條件。朱注對權的界限見 known_issues_zh。"
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "reasonable_interpretation",
  "alternatives": [
   "clm.m4a17.a"
  ],
  "known_issues_zh": [
   "孟子原文字面把禮與權對舉：「男女授受不親，禮也；嫂溺援之以手者，權也」（Legge 分別作 the general rule 與 a peculiar exigency）。朱熹「權而得中，是乃禮也」把得中的權收進禮，是注疏層的調和讀法，不是原文字面的主張。另一讀法見 clm.m4a17.a。",
   "本條不含對嫂溺的應用。〔整理者推論〕這句注接在嫂溺問答之後，若套到嫂溺，可得「援嫂不違禮」；但朱注這一句本身沒有提到嫂。",
   "朱注第二、三段處理「天下溺」：先解釋淳于髡之問「亦當從權以援之，不可守先王之正道也」，再說「惟道可以捄之」「今子欲援天下，乃欲使我枉道求合」，章旨為「直己守道，所以濟時；枉道殉人，徒為失己」。〔整理者推論〕這可讀成朱熹給權設的界限（不可枉道），但注文沒有直接說「權不可枉道」，所以本條未收進 exceptions。",
   "本章後半「天下溺，援之以道」的政治論點（候選 c3、c4）本輪未收錄。",
   "provenance 的整理紀錄寫「朱熹把「權」界定為禮本身」，少了「得中」的限定；該欄鎖定未改，應以 principle 為準：朱注是「權而得中，是乃禮也」。"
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
 },
 {
  "id": "clm.mt0538.aquinas",
  "segment_ids": [
   "matthew.05.38-42"
  ],
  "tradition": "christianity",
  "claim_type": "virtue_or_character",
  "title_zh": "阿奎那：心志上常備遵行；為公共善有時須另行行動",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.mt0538.aquinas"
   ],
   "community": "ic-thomist",
   "label_zh": "阿奎那"
  },
  "principle": {
   "statement_zh": "這些誡命（摘錄沒有寫出所指）應當隨時存於心志的預備中：準備好遵行，必要時不抵抗、不自衛。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.aquinas",
      "quote": "should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense"
     }
    ],
    "note_zh": "引文的主詞在摘錄之前，摘錄本身沒有寫出；由 ready to obey them 只看得出是要遵行的誡命。它是否就指本段的誡命，是整理者的推論，見 known_issues_zh。"
   }
  },
  "justifications": [],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": null,
   "conditions_zh": "心志上隨時預備",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.aquinas",
      "quote": "should always be borne in readiness of mind"
     }
    ]
   }
  },
  "exceptions": [
   {
    "statement_zh": "為了公共善，或為了交戰對象的益處，有時必須採取不同的行動。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.mt0538.aquinas",
       "quote": "Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting."
      }
     ]
    }
   }
  ],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.mt0538.a",
   "clm.mt0538.augustine",
   "clm.mt0538.ccc",
   "clm.mt0538.luther",
   "clm.mt0538.mennonite",
   "clm.mt0538.tolstoy"
  ],
  "known_issues_zh": [
   "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。interpretation_status 標 contested 指的是這種經段層級的分歧，不是說阿奎那這條讀法本身有互相衝突的解釋。",
   "〔整理者推論〕阿奎那引文所說的誡命，指的是本段 5:39 一類（不抵抗惡人、轉過另一邊臉）的誡命。依據只有詮釋紀錄所附的出處網址（New Advent 的 summa 頁面）和引文中的 refrain from resistance or self-defense；含主詞的前一句沒有收進詮釋紀錄，現有材料無法核對這個指涉。",
   "類型標為德性／態度只涵蓋原則；例外講的是何時必須採取不同的行動（原文 it is necessary sometimes … to act otherwise），單一類型無法同時表達。是否把例外拆成獨立主張、另標類型，涉及類型分類和新增主張，留給專案擁有者決定，本輪沒有拆。"
  ]
 }
]
```

## All other claims (titles and principles only, to check for clear omissions)
```json
[
 {
  "id": "clm.an0205.a",
  "title_zh": "孝＝生事、死葬、祭皆以禮",
  "principle": "孝就是「無違」；孔子向樊遲說明：生時依禮事奉，死後依禮安葬、依禮祭祀。（「事、葬、祭」的對象原文省略，依問孝的語境指父母。）"
 },
 {
  "id": "clm.an0205.b",
  "title_zh": "朱熹：「無違」是不背於理，並防誤作從親之令",
  "principle": "朱熹讀「無違」為不背於理。事親要自始至終一於禮而不苟（經文：生，事之以禮；死，葬之以禮，祭之以禮）。孔子因孟懿子未達而不能問，恐他會錯意、以從親之令為孝，所以告訴樊遲來闡明。"
 },
 {
  "id": "clm.an0206.a",
  "title_zh": "朱熹主解：體會父母憂子之疾而謹慎守身，可以為孝",
  "principle": "父母愛子，常擔心子女生病；為人子者體會這份心、以父母之心為心，守身自然謹慎。朱熹以反問認為這樣可以算是孝。"
 },
 {
  "id": "clm.an0206.b",
  "title_zh": "馬融：不妄為非，只以疾病使父母憂",
  "principle": "孝子不任意做不當的事；只有生病這件事才讓父母擔憂。"
 },
 {
  "id": "clm.an0206.c",
  "title_zh": "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
  "principle": "子女能使父母不以他陷於不義為憂，只以他生病為憂，才可說是孝。"
 },
 {
  "id": "clm.an0207.a",
  "title_zh": "孝不止於能養，必須有敬",
  "principle": "孔子說，當時所謂的孝，只是「能養」；又反問：不敬，憑什麼分別？意思是孝不能只有供養，還必須有敬。"
 },
 {
  "id": "clm.an0208.a",
  "title_zh": "弟子服勞、先生饌，就算孝嗎？（反問）",
  "principle": "孔子反問：有事時「弟子服其勞」，有酒食時「先生饌」，這樣就算孝了嗎？"
 },
 {
  "id": "clm.an0208.b",
  "title_zh": "朱熹：事親惟色為難（孝子的愉色婉容）",
  "principle": "「色難」指事親時最難的是「色」；光是代勞、奉養還不足以為孝。"
 },
 {
  "id": "clm.an0208.c",
  "title_zh": "舊說：難在承順父母的臉色",
  "principle": "「色難」指承順父母的臉色是難事。"
 },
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
  "id": "clm.m4a26.b",
  "title_zh": "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子；無後為大",
  "principle": "依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。三者之中，無後最重。"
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

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

### mencius.4A.17/original
淳于髡曰：「男女授受不親，禮與？」孟子曰：「禮也。」曰：「嫂溺則援之以手乎？」曰：「嫂溺不援，是豺狼也。男女授受不親，禮也；嫂溺援之以手者，權也。」曰：「今天下溺矣，夫子之不援，何也？」曰：「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」

### mencius.4A.17/translation
Chun Yu Kun said, 'Is it the rule that males and females shall not allow their hands to touch in giving or receiving anything?' Mencius replied, 'It is the rule.' Kun asked, 'If a man's sister-in-law be drowning, shall he rescue her with his hand?' Mencius said, 'He who would not so rescue the drowning woman is a wolf. For males and females not to allow their hands to touch in giving and receiving is the general rule; when a sister-in-law is drowning, to rescue her with the hand is a peculiar exigency.' Kun said, 'The whole kingdom is drowning. How strange it is that you will not rescue it!' Mencius answered, 'A drowning kingdom must be rescued with right principles, as a drowning sister-in-law has to be rescued with the hand. Do you wish me to rescue the kingdom with my hand?'

### mencius.4A.17/commentary
與，平聲。援，音爰。淳於，姓；髡，名；齊之辯士。授，與也。受，取也。古禮，男女不親授受，以遠別也。援，救之也。權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。
言今天下大亂，民遭陷溺，亦當從權以援之，不可守先王之正道也。
言天下溺，惟道可以捄之，非若嫂溺可手援也。今子欲援天下，乃欲使我枉道求合，則先失其所以援之之具矣。是欲使我以手援天下乎？此章言直己守道，所以濟時；枉道殉人，徒為失己。

### mencius.4A.26/original
孟子曰：「不孝有三，無後為大。舜不告而娶，為無後也，君子以為猶告也。」

### mencius.4A.26/translation
Mencius said, 'There are three things which are unfilial, and to have no posterity is the greatest of them. Shun married without informing his parents because of this, lest he should have no posterity. Superior men consider that his doing so was the same as if he had informed them.'

### mencius.4A.26/commentary
趙氏曰：「於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。三者之中，無後為大。」
為無之為，去聲》。舜告焉則不得娶，而終於無後矣。告者禮也。不告者權也。猶告，言與告同也。蓋權而得中，則不離於正矣。范氏曰：「天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。」

### int.m4a17.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.17)
權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。

### int.m4a26.fanshi  (interpreter: 范氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。

### int.m4a26.zhaoqi  (interpreter: 趙岐（東漢）——本輪只經朱熹集注轉引; community: ic-zhaoqi-zhangju; location: mencius.4A.26)
於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。

### int.m4a26.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
告者禮也。不告者權也。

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


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "description_zh：「孟子用「權」說明……舜不告而娶」",
  "problem_type": "layer_confusion",
  "severity": "high",
  "explanation_zh": "mencius.4A.26 原文只有「舜不告而娶，為無後也，君子以為猶告也」，沒有「權」字。把舜不告而娶定為「權」的是朱熹集注（「告者禮也。不告者權也」）。clm.m4a26.a 的 note_zh 也明說「原文沒有「權」字」。description 把注疏層的說法當成孟子原文。",
  "suggested_fix_zh": "改為：「孟子用「權」說明嫂溺援之以手；舜不告而娶，孟子記君子以為猶告，朱熹集注稱之為權。」"
 },
 {
  "reviewer": "opus",
  "where": "description_zh：「基督宗教的讀法中，阿奎那與天主教教理也為不抵抗加上限定」（天主教教理部分）",
  "problem_type": "inference_as_original",
  "severity": "high",
  "explanation_zh": "clm.mt0538.ccc 的 exceptions 標為 curator 層，note_zh 說「兩段摘錄各自獨立；摘錄本身沒有說 2265 是在限定 5:39」。把 CCC 2265 看成對轉臉要求的限定，是整理者的推論。description 卻寫成天主教教理自己「為不抵抗加上限定」。成員 reason_zh 有交代這是整理者的連結，description 沒有。",
  "suggested_fix_zh": "改為：「……阿奎那說為公共善有時須另行行動；天主教教理另說正當防衛可能是嚴重的義務（把它連到不抵抗是整理者的推論）。」"
 },
 {
  "reviewer": "opus",
  "where": "description_zh：「朱熹與范氏限定權的使用」",
  "problem_type": "misattribution",
  "severity": "medium",
  "explanation_zh": "成員中屬於朱熹的引文是 clm.m4a17.b 的「權而得中，是乃禮也」。這句是把得中的權收進禮，是在重新界定權，不是在限定誰能用權、何時能用。clm.m4a17.b 的 known_issues_zh 也說，把朱注讀成給權設界限（不可枉道）是整理者推論，所以沒有收進 exceptions。成員中真正限定權的是范氏（「權非體道者不能用也」）。",
  "suggested_fix_zh": "改為：「朱熹把得中的權視為禮本身；朱注所引范氏則限定權只有體道者能用。」"
 },
 {
  "reviewer": "opus",
  "where": "description_zh 中「……限定權的使用。……阿奎那與天主教教理也為不抵抗加上限定」的「也」",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "范氏限定的是「權」，也就是收窄例外；阿奎那（另行行動）與 CCC 2265（正當防衛的義務）限定的是不抵抗這條規則本身，也就是開出例外。兩者方向相反，用「也」並列，會讓人以為儒家注家與基督宗教讀法在做同一件事、彼此呼應。這違反「成員資格不表示成員之間有任何關係」的原則。",
  "suggested_fix_zh": "刪去「也」，各傳統分句陳述，不寫成平行關係。例如：「范氏限定誰能行權；阿奎那說為公共善有時須不同於不抵抗而行。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0538.ccc]：quote「grave duty」",
  "problem_type": "wrong_member",
  "severity": "medium",
  "explanation_zh": "依成員規則，必須由成員自己的證據引文顯示它回應了題目。「grave duty」這個片段本身看不出它是哪條規則的例外，也看不出由誰判斷。整句 CCC 2265 講的是正當防衛可能是義務，並沒有提到轉臉或不抵抗；「例外」的框架完全來自整理者層（exceptions 的 layer 是 curator）。成員資格靠的是整理者推論，不是引文本身。",
  "suggested_fix_zh": "至少把 quote 改成較完整的「not only a right but a grave duty for someone responsible for another's life」，以顯示義務主體（回應「由誰」）。也應考慮這條是否只在明確註記為整理者連結的前提下保留，或改列為延伸參考。"
 },
 {
  "reviewer": "opus",
  "where": "short_zh：「規則與例外（經與權）」",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "所附來源文本沒有「經」字。孟子用「禮／權」對舉，范氏用「正／權」「常道／權」。「經與權」是後世的概括用語，套到本題又會讓基督宗教成員看起來也落在經權框架裡。",
  "suggested_fix_zh": "改為「規則與例外（禮與權、常與權）」，或直接用「規則與例外」，不加括號。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0538.aquinas]：reason_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "阿奎那原句是「for the common good, or for the good of those with whom he is fighting」，reason_zh 只寫公共善，漏了另一個理由。另外，這段所說的誡命是否指 5:39 的不抵抗，是整理者推論（摘錄沒有主詞），reason_zh 與 description 都沒有提示。",
  "suggested_fix_zh": "改為：「阿奎那：這些誡命（摘錄未寫出所指，整理者讀為不抵抗一類）要在心志上隨時準備遵行，但為了公共善或交戰對象的益處，有時必須另行行動。」"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「孟子用「權」說明嫂溺援之以手、舜不告而娶」",
  "problem_type": "misattribution",
  "severity": "high",
  "explanation_zh": "《孟子》4A.17 原文確有「權也」，但 4A.26 原文只記「舜不告而娶，為無後也，君子以為猶告也」，沒有「權」字。把舜不告而娶定為「權」的是朱熹集注（「告者禮也。不告者權也」，int.m4a26.zhuxi.quan）。clm.m4a26.a 的 note_zh 也明說「原文沒有「權」字」。描述把注疏層的概括寫成孟子本人所用，層次混淆。",
  "suggested_fix_zh": "改成：「孟子用「權」說明嫂溺援之以手；舜不告而娶，原文只記君子以為猶告，朱熹注把它定為「權」。朱熹與范氏另就權的使用加以限定。」"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.mt0538.ccc（quote「grave duty」）及其 reason_zh",
  "problem_type": "unsupported_inference",
  "severity": "high",
  "explanation_zh": "成員資格的規則要求 claim 自己的證據引文要顯示它回應這個問題。「grave duty」只有兩個詞，看不出和「一般規則的例外」有關。CCC 2265 的摘錄沒有提到轉臉誡命，也沒有說自己在限定 5:39；claim 的 exceptions 證據層是 curator，note_zh 也明說「摘錄本身沒有說 2265 是在限定 5:39」。這個成員關係完全來自整理者連結。reason_zh 括號雖有提示，但引文本身撐不起成員資格，而且 CCC 在該段沒有把正當防衛說成某條規則的例外。",
  "suggested_fix_zh": "二擇一：(a) 移出成員，或改列為以 curator 連結標明的「相關但非直接回應」項；(b) 保留成員，但把 quote 換成完整句「Legitimate defense can be not only a right but a grave duty for someone responsible for another's life」，並在 reason_zh 前段明說「CCC 原文只論正當防衛的義務，與 5:39 的連結為整理者推論」。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「阿奎那與天主教教理也為不抵抗加上限定」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "描述把兩者並列為已為「不抵抗」設限。但 (1) 阿奎那引文的主詞在摘錄之前，指涉 5:39 是整理者推論（clm.mt0538.aquinas known_issues）；(2) CCC 把正當防衛當成轉臉的限定，更是整理者把 2262 與 2265 連起來的結果（clm.mt0538.ccc exceptions 的 layer 為 curator）。描述以事實口吻陳述，沒有標出這個推論層。",
  "suggested_fix_zh": "改成較保守的說法，例如：「阿奎那（引文所指的誡命，整理者推定為 5:39 一類）說為公共善有時須另行行動；天主教教理論正當防衛可為嚴重義務，整理者將它與轉臉要求並列對照。」"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「朱熹與范氏限定權的使用」與成員 clm.m4a17.b",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "clm.m4a17.b 收錄的朱注「權而得中，是乃禮也」是對權的一般訓釋，known_issues 明說朱注對「天下溺」的「不可枉道」界限「注文沒有直接說」，所以未收入。這句也把權收進禮，與 clm.m4a17.a 把權當禮的例外並不一致，不是另一個「限定」。描述一句話帶過，讀者會以為兩人同向限定權，並把朱熹的調和讀法看成和孟子原文同一主張。限定權使用的明確文本，只有范氏的「權非體道者不能用」與「權出於不得已」。",
  "suggested_fix_zh": "在描述中分開寫：范氏明說權只限體道者、出於不得已；朱熹則把得中的權納入禮，與孟子「禮也／權也」對舉的字面讀法不同（前者是注疏層的調和讀法，不是限定權的條款）。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.m4a26.a（quote 與 reason_zh）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "quote 本身（舜不告而娶……君子以為猶告也）沒有出現規則、例外或權的字眼，要靠「稟告是禮」（朱注）才看得出這是在處理規則的例外。reason_zh 只複述事件，沒有說明規則是什麼，也略去「為無後也」這個舜不稟告的理由。該 claim 的主命題是「無後為大」，舜的事只是 exceptions，且是相對於 assumptions[0] 的「娶前稟告」。「例外」是整理者對朱注「權」的概括（note_zh 已寫明），reason_zh 卻沒有交代，讀者看不出為何放在這個主題下。",
  "suggested_fix_zh": "reason_zh 改為：「原文只記舜為了避免無後而不先稟告，君子認為等同稟告；『稟告屬禮』與『這是例外／權』來自朱注，是注疏與整理者的概括，非原文所說。」並在 quote 加上「為無後也」所在的完整句（現有 quote 已含，可在 reason 中點明）。"
 },
 {
  "reviewer": "sonnet",
  "where": "short_zh：「規則與例外（經與權）」",
  "problem_type": "label_inconsistent",
  "severity": "low",
  "explanation_zh": "成員材料裡用的對舉詞是「禮／權」（孟子）和「正（常道）／權」（范氏），沒有任何一條出現「經」字，基督宗教成員也不用這組概念。「經與權」是後世常見的詞對，來源材料並沒有。把它放進短標題，會讓人以為成員共用這組概念。",
  "suggested_fix_zh": "改成「規則與例外（禮與權）」，或去掉括號。"
 },
 {
  "reviewer": "sonnet",
  "where": "title_zh 與 question_zh：「由誰、依什麼判斷」",
  "problem_type": "underclaim",
  "severity": "low",
  "explanation_zh": "題目問「由誰、依什麼判斷」，但成員裡明確回答「由誰」的只有范氏（體道者）。回答「依什麼」的是朱注的「得中」、阿奎那的「公共善」、孟子的「嫂溺不援是豺狼」，其餘成員（CCC、舜的原文）沒有直接回答判斷者。標題「什麼時候可以不照常規」也偏向許可，孟子原文對嫂溺是「不援是豺狼」，近乎義務。這只是範圍與框架的提醒，沒有明顯錯誤。",
  "suggested_fix_zh": "描述補一句：多數成員談的是何時可以或必須有例外，明確回答由誰判斷的主要是范氏；不必改成員。"
 }
]
```
