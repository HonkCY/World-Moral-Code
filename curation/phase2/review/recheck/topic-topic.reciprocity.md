# Content review: topic topic.reciprocity

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.reciprocity",
 "title_zh": "推己及人與回報：以自己或以對方的作為為準",
 "short_zh": "推己及人與回報",
 "concept_category_zh": [
  "人際關係",
  "仁慈與愛人"
 ],
 "question_zh": "能不能用「我自己想要／不想要什麼」來決定怎樣待人？只按對方怎樣待我來回應，夠不夠？",
 "description_zh": "這裡有兩種不同的「互惠」：一種以自己的意願為準決定怎樣待人（論語 15.23、馬太 7:12，常被並稱為「金律」，但一禁一令）；另一種按對方怎樣待我來回應（論語 14.36 的以德報德、馬太 5:46 的愛那愛你們的人）。「互惠」一詞在論語中只出現在 Legge 對「恕」的英譯（reciprocity）。",
 "members": [
  {
   "claim_id": "clm.an1523.a",
   "reason_zh": "自己不想要的，不要加在別人身上。",
   "quote": "己所不欲，勿施於人。"
  },
  {
   "claim_id": "clm.an1523.b",
   "reason_zh": "朱熹以「推己及物」解這一章。",
   "quote": "推己及物"
  },
  {
   "claim_id": "clm.mt0712.a",
   "reason_zh": "你們希望人怎樣待你們，也要怎樣待他們。",
   "quote": "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι"
  },
  {
   "claim_id": "clm.an1436.a",
   "reason_zh": "孔子說以「德」回報「德」、以「直」回報「怨」，並以反問「何以報德？」回應以德報怨（「德」作恩惠解依朱注）。",
   "quote": "以直報怨，以德報德。"
  },
  {
   "claim_id": "clm.an1436.b",
   "reason_zh": "朱熹的讀法：對有恩於我的人必以德回報、不可忘；對所怨之人則以公心取捨。",
   "quote": "於其所德者，則必以德報之"
  },
  {
   "claim_id": "clm.mt0543.a",
   "reason_zh": "第 46 節反問：你們若愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？〔整理者推論〕這是在質疑只做到對等回應是否足夠。",
   "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς"
  }
 ]
}
```

## Member claims
```json
[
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
 },
 {
  "id": "clm.an1523.b",
  "segment_ids": [
   "analects.15.23"
  ],
  "tradition": "confucianism",
  "claim_type": "virtue_or_character",
  "title_zh": "朱熹集注（含所引尹氏）：推己及物；求仁之方",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.an1523.zhuxi",
    "int.an1523.yinshi"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹（含所引尹氏）"
  },
  "principle": {
   "statement_zh": "朱熹以「推己及物」注此章；尹氏說孔子這是告訴子貢「求仁之方」。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an1523.zhuxi",
      "quote": "推己及物"
     },
     {
      "interpretation_id": "int.an1523.yinshi",
      "quote": "孔子告以求仁之方也。"
     }
    ],
    "note_zh": "朱注是附在整章之後的注，沒有寫成「恕者，推己及物」的定義句，也沒有明說「推己及物」是在解「恕」。"
   }
  },
  "justifications": [
   {
    "statement_zh": "朱熹：推己及物，其施用沒有窮盡，所以可以終身行之。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.an1523.zhuxi",
       "quote": "推己及物，其施不窮，故可以終身行之。"
      }
     ],
     "note_zh": "這是朱注對子貢「可以終身行之」之問給出的理由。"
    },
    "kind": "other"
   },
   {
    "statement_zh": "尹氏：推到極處，連聖人的無我也不出乎此；所以終身奉行是應當的。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "analects.15.23",
       "role": "commentary",
       "quote": "推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？"
      }
     ],
     "note_zh": "這句是集注所引尹氏語，不在 int.an1523.yinshi 的摘錄內，所以直接引集注注文。"
    },
    "kind": "other"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": null,
   "conditions_zh": "終身奉行",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an1523.zhuxi",
      "quote": "故可以終身行之"
     }
    ],
    "note_zh": "「終身」也見於原文子貢的問句「可以終身行之」。原文與尹氏注只表明這話是答子貢之問，沒有說適用對象是否限於子貢，所以受話者留空。"
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "尹氏稱孔子所告是「求仁之方」，預設仁可以循方法去求。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.an1523.yinshi",
       "quote": "孔子告以求仁之方也。"
      }
     ],
     "note_zh": "「仁可以循方法去求」是由「求仁之方」推出的預設，不是尹氏原話。"
    },
    "kind": "other"
   }
  ],
  "interpretation_status": "reasonable_interpretation",
  "alternatives": [
   "clm.an1523.a"
  ],
  "known_issues_zh": [
   "〔整理者推論〕把朱注「推己及物」看作對本章答語「恕」的解釋，是依本章以「恕」作答、注文又接著說「可以終身行之」推得；注文本身沒有明說。",
   "〔整理者推論〕原文是否定式的「己所不欲，勿施於人」，朱注用的是「推己及物」的推擴說法，兩者表述方向不完全相同；原文說「人」，朱注說「物」，兩者範圍是否不同，注文沒有說明。",
   "原文本章沒有「仁」字；把本章連到求仁，是尹氏的說法。",
   "尹氏的身分依資料「本輪未考定」（一般認為是尹焞）。他的話是經朱熹集注轉引，本主張依 interpretation 記錄把他歸入 ic-zhuxi-jizhu，不表示朱熹與尹氏的說法完全一致。",
   "尹氏「學貴於知要。子貢之問，可謂知要矣」是在稱許子貢的問題，不是在論證這條原則，所以沒有列為理由。"
  ]
 },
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
 },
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
 },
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
 },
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
  "id": "clm.m4a26.a",
  "title_zh": "不孝有三，無後為大；舜不告而娶",
  "principle": "不孝有三種，其中以沒有後嗣最為嚴重。"
 },
 {
  "id": "clm.m4a26.b",
  "title_zh": "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子；無後為大",
  "principle": "依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。三者之中，無後最重。"
 },
 {
  "id": "clm.m4a26.c",
  "title_zh": "朱熹／范氏：不告是權，權非體道者不能用",
  "principle": "朱熹：稟告是禮，不稟告是權；權而得中，就不離於正。范氏：常道人人可守，權只有體道者能用；權本是出於不得已的。"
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

### analects.14.36/original
或曰：「以德報怨，何如？」子曰：「何以報德？以直報怨，以德報德。」

### analects.14.36/translation
Chapter XXXVI. 1. Some one said, "What do you say concerning the principle that injury should be recompensed with kindness?" 2. The Master said, "With what then will you recompense kindness? 3. "Recompense injury with justice, and recompense kindness with kindness."

### analects.14.36/commentary
或人所稱，今見老子書。德，謂恩惠也。
言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。或人之言，可謂厚矣。然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。必如夫子之言，然後二者之報各得其所。然怨有不讎，而德無不報，則又未嘗不厚也。此章之言，明白簡約，而其指意曲折反覆。如造化之簡易易知，而微妙無窮，學者所宜詳玩也。

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

### matthew.07.12/original
[12] Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς· οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται.

### matthew.07.12/translation
[12] Therefore whatever you desire for men to do to you, you shall also do to them; for this is the law and the prophets.

### int.an1436.zhuxi.laozi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
或人所稱，今見老子書。

### int.an1436.zhuxi.zhi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.14.36)
於其所怨者，愛憎取捨，一以至公而無私，所謂直也。於其所德者，則必以德報之，不可忘也。

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "members[clm.an1436.a].reason_zh",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "reason_zh 說「對恩惠以恩惠回報」，把「德」解成「恩惠」。這是朱注「德，謂恩惠也」（analects.14.36/commentary）的讀法。這條主張的 basis 是 primary_text，它的 known_issues_zh 也明說「德解為恩惠依朱注……不屬原文層，本筆因此保留原字」。等於把注疏層的意思放進原文層主張的說明裡。另外，「是一種互惠」是整理者自己的定性，原文沒有用這個詞。",
  "suggested_fix_zh": "改成保留原字的寫法，例如：「孔子主張『以德報德』，並以反問『何以報德？』不採『以德報怨』；〔整理者推論〕這是以同類回報的對等原則。（德作恩惠解依朱注。）」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0543.a].reason_zh",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "reason_zh 寫「只愛愛你們的人，有什麼賞賜？」，但第 46 節原文 ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς 沒有「只」。μόνον（只）出現在第 47 節「只問候你們的弟兄」。主張本身的 statement_zh 也譯作「你們若愛那愛你們的人」，沒有「只」。後面的「質疑只停在互惠」是整理者的概括，卻沒有標成推論。此外，提供的經文段落沒有點名說話者，原文只寫 ἐγὼ δὲ λέγω ὑμῖν；說成「耶穌反問」超出了引文本身能支持的範圍。",
  "suggested_fix_zh": "改成：「第 46 節反問：你們若愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？〔整理者推論〕這是在質疑只做到對等回報是否足夠。」去掉第 46 節裡的「只」；說話者照原文寫「我」，或不寫說話者。"
 },
 {
  "reviewer": "opus",
  "where": "description_zh",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "「論語 15.23 與馬太 7:12 常被並稱為『金律』」說的是接受史，提供的材料裡沒有任何依據。論語原文、Legge 譯文、集注都沒有「金律」，只有 clm.mt0712.a 的整理者標題用了「金律」。這句也容易讓人以為兩者已被公認是同一條原則，和「membership 不表示成員彼此關係」的原則有些衝突。另外，「馬太 5:46–47……質疑只對愛你的人好」只對應第 46 節。第 47 節講的是只問候弟兄，而且原文是「愛」不是「對……好」。",
  "suggested_fix_zh": "刪掉或改寫「常被並稱為金律」，例如：「論語 15.23 以否定句說不要把自己不想要的加給別人；馬太 7:12 以命令句要人照自己希望被對待的方式待人。」第 5 章的部分改成「馬太 5:46–47 反問：只愛愛你們的人、只問候弟兄，有什麼特別？」"
 },
 {
  "reviewer": "opus",
  "where": "title_zh / short_zh / question_zh 與成員組成",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "標題「推己及人：用自己的感受衡量怎樣待人」只涵蓋換位思考式的原則（15.23、7:12）。clm.an1436.a 講的是怎樣回報「怨」和「德」，不是「推己」，跟標題對不上。主題實際上混了兩種意思：一種是以己度人（恕／金律），一種是回報式的對等（以德報德、愛那愛你們的人）。題目沒有把兩者分開。再者，「推己及人」這個說法不在任何來源裡；集注作「推己及物」，clm.an1523.b 也特別註記了「人」和「物」的差別。「感受」也和原文的「欲」、θέλητε（想要、希望）不完全一致。",
  "suggested_fix_zh": "標題改為更中性的寫法，例如「以己度人與對等回報：怎樣待人」，「感受」改為「希望／不希望」。description 補一句，說明本主題同時收了以己度人和回報對等兩類問題。"
 },
 {
  "reviewer": "opus",
  "where": "all other claims: clm.an1436.b",
  "problem_type": "missing_member",
  "severity": "medium",
  "explanation_zh": "clm.an1436.a 是以「以德報德＝互惠」的理由收進來的。它的注疏層對應主張 clm.an1436.b（朱熹：「於其所德者，則必以德報之，不可忘也」；對所怨之人一以至公而無私）同樣直接回答了「回報要不要對等、互惠夠不夠」。同一章的 15.23 已經把原文層（a）和朱注層（b）一起收入，14.36 卻只收原文層，前後標準不一致。",
  "suggested_fix_zh": "把 clm.an1436.b 加為成員，quote 用「於其所德者，則必以德報之」，reason_zh 寫：「朱熹讀此章：對有恩於我的人必以德回報、不可忘；對所怨之人則以公心取捨（注疏層）。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0712.a].quote",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "quote 只截了條件子句「ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι」（凡你們希望人怎樣待你們）。真正構成要求的主句「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」（你們也要照樣待他們）沒有收進去，光看這段引文看不出它是規範要求。",
  "suggested_fix_zh": "quote 改為「ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」（這仍是 evidence 原句的子字串）。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an1436.a].reason_zh（切題性）",
  "problem_type": "underclaim",
  "severity": "low",
  "explanation_zh": "這章和「互惠夠不夠」關係最大的地方，是孔子以反問「何以報德？」不採「以德報怨」，改主張「以直報怨」。這正好可以和馬太 5:44–46 的「愛仇敵」對照。reason_zh 只提「以德報德」，沒有說出這一層，quote「以德報德」也看不出這章在比較不同的回報方式。",
  "suggested_fix_zh": "quote 改為「何以報德？以直報怨，以德報德。」，reason_zh 補上「不採以德報怨」這一點（參照第一條建議）。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.an1436.a].reason_zh 與 quote「以德報德」",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "reason_zh 寫「對恩惠以恩惠回報，是一種互惠」。「德＝恩惠」出自朱注「德，謂恩惠也」，是注疏層的讀法。clm.an1436.a 自己的 known_issues 也說這不屬原文層，所以該條才保留原字「德」。「互惠」則是整理者的分類語詞，14.36 原文沒有這個詞。reason_zh 把這兩者都寫成像是原文的內容。另外，quote 只截「以德報德」，沒有「以直報怨」，也沒有「何以報德」的反問。所以這段引文只顯示「德換德」，看不出孔子在這一章是拒絕以德報怨、改用「直」，這才是和「互惠夠不夠」有關的部分。",
  "suggested_fix_zh": "reason_zh 改為只述原文：孔子說以「德」回報「德」、以「直」回報「怨」，並拒絕「以德報怨」。若要保留「恩惠」「互惠」的說法，要標明是朱注的讀法或整理者的歸類。quote 可改用「以直報怨，以德報德」。"
 },
 {
  "reviewer": "sonnet",
  "where": "topic 整體（question_zh「互惠夠不夠？」、short_zh「互惠與推己及人」）與 clm.an1436.a、clm.mt0543.a 的成員資格",
  "problem_type": "readings_merged",
  "severity": "medium",
  "explanation_zh": "「互惠」在這個專題裡指兩種不同的東西。一種是黃金律式的對稱：用自己想要或不想要的，來決定怎樣待人（15.23、7:12）。另一種是回報式的對等：別人怎樣對我，我就怎樣回報（14.36 的以德報德、5:46 的愛愛你的人）。question_zh 前半問的是前者，後半問的是後者，專題把兩者併成一條線。14.36 和 5:46 沒有一個以「我自己想要什麼」作標準。此外，論語中「互惠」一詞只出現在 Legge 對「恕」的英譯（translation 層）。專題用「互惠」作為恕與黃金律的標籤，可能讓人以為原文也這樣講。",
  "suggested_fix_zh": "把問題拆成「能不能用己欲／己不欲來決定待人」和「只按對方怎樣待我來回報夠不夠」兩個子問，或在 description 說明「互惠」有這兩種用法。short_zh 的「互惠」也改為更精確的用語。"
 },
 {
  "reviewer": "sonnet",
  "where": "「All other claims」中的 clm.an1436.b",
  "problem_type": "missing_member",
  "severity": "low",
  "explanation_zh": "clm.an1436.a 被收為成員，但同一章的朱熹讀法 clm.an1436.b 沒收。clm.an1436.b 的 principle 明寫「對有恩於我的人則必以德回報，不可忘」，這和被收的「報德」同樣屬於回報問題。此外，clm.an1523.b 這條注疏層的主張已被收入，收錄標準因此不一致。要不要收，取決於 14.36 這個成員是否保留。",
  "suggested_fix_zh": "若保留 14.36，就一併考慮收入 clm.an1436.b（標明是朱注層）。若認為 14.36 與本題的問法不合而移除 clm.an1436.a，兩條就都不收。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh「常被並稱為『金律』」及「一個是禁止、一個是要求」",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "提供的材料沒有支持「並稱金律」這件事。clm.mt0712.a 的 title 有「金律」，clm.an1523.a 沒有。「禁止／要求」對應的是兩條主張的 claim_type（action_prohibition／action_obligation）。但 clm.an1523.a 的 known_issues 說，這個分類是否適當「留待專案負責人決定」，description 卻把它當成已定的事實。此外 description 完全沒提 14.36，這個成員在專題說明中沒有位置。",
  "suggested_fix_zh": "改成較中性的說法：「15.23 以否定句式（己所不欲，勿施於人）、馬太 7:12 以肯定句式（你們希望人怎樣待你們，也要怎樣待人）表述」。「並稱金律」若保留，註明這是後世的說法。再補一句 14.36 的角色。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0543.a].reason_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "reason_zh 寫「只愛愛你們的人」。5:46 的原文是 ἐὰν ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς（若你們愛那愛你們的人），沒有「只」。μόνον（只）出現在 5:47 問候弟兄那一句。「質疑只停在互惠」中的「互惠」也是整理者的概括，原文沒有此詞。另外，5:46 在 clm.mt0543.a 裡是 justification，用來支持「愛仇敵」這條命令。reason_zh 把它當成獨立的質疑，略去它服務的主張。",
  "suggested_fix_zh": "改為：「耶穌說，若只愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？（5:46，用來支持愛仇敵的命令）」。若要用「只」，改引 5:47 的 μόνον。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh「馬太 5:46–47 另外質疑只對愛你的人好」",
  "problem_type": "readings_merged",
  "severity": "low",
  "explanation_zh": "5:46 的對象是「愛你們的人」，5:47 的對象是「你們的弟兄」（ἀδελφοὺς），做的是「問候」，不是「好」。description 把兩節概括成「只對愛你的人好」，抹掉了這個差別。這個專題的成員也只收 5:46 的引文。",
  "suggested_fix_zh": "改為「馬太 5:46 質疑只愛愛你的人有什麼賞賜；5:47 同樣質疑只問候弟兄」。或只提 5:46。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.an1523.b].reason_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "reason_zh 只寫「朱熹以『推己及物』解這一章」，沒有說這個說法怎樣回答本題的問題。讀者只能從 quote 四個字去猜。另外，這條主張自己的 known_issues 說，把「推己及物」當成對「恕」的解釋是整理者推論，注文沒有明說。reason_zh 的「解這一章」是整章層級的說法，大致安全，但沒有標明這是注疏層。「物」與原文的「人」範圍是否相同，也沒有說明。",
  "suggested_fix_zh": "改為：「朱熹在 15.23 的集注說『推己及物，其施不窮，故可以終身行之』（注疏層）：把自己的心推及他物，並以此解釋這句話為何可終身奉行。」"
 },
 {
  "reviewer": "sonnet",
  "where": "title_zh「用自己的感受衡量怎樣待人」",
  "problem_type": "mistranslation",
  "severity": "low",
  "explanation_zh": "15.23 的「欲」和 7:12 的 θέλητε 是「想要、希望」，不是「感受」。「推己及人」是現代成語，不在任何一條來源文字裡（朱注用的是「推己及物」）。title 把專題包裝成一個單一的方法，但成員 14.36 和 5:46 並不以自己的感受為標準。",
  "suggested_fix_zh": "title 改為更貼近原文的說法，例如「用自己想要或不想要的，決定怎樣待人」。「推己及人」若保留，視為專題的概括用語，與朱注的「推己及物」分開。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0712.a].quote",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "quote 只截到 ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι，是「你們希望別人怎樣待你們」這半句。後半「也要這樣待他們」（οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς）沒有在引文裡。reason_zh 卻同時說了兩半。引文單看只顯示標準，沒有顯示由此推出的行動要求。",
  "suggested_fix_zh": "quote 延伸到 οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς，才能完整支持 reason_zh 的「也要怎樣待人」。"
 }
]
```
