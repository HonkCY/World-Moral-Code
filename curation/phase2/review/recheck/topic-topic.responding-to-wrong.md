# Content review: topic topic.responding-to-wrong

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.responding-to-wrong",
 "title_zh": "怎樣回應傷害你、敵視你的人",
 "short_zh": "如何對待敵對者",
 "concept_category_zh": [
  "仁慈與愛人",
  "公義與責任"
 ],
 "question_zh": "有人傷害你、與你結怨、甚至迫害你時，應該怎樣回應？要回報、要公正，還是要愛？",
 "description_zh": "有人問以德報怨如何，孔子反問「何以報德？」，答以「以直報怨，以德報德」；登山寶訓要人不要抵抗（「τῷ πονηρῷ」可譯為惡人或惡，譯法有分歧）、愛仇敵。基督宗教內部對「不抵抗」有多種讀法；路德、托爾斯泰的讀法另見原典頁，因為現有摘錄沒有直接談到這個問題。",
 "members": [
  {
   "claim_id": "clm.an1436.a",
   "reason_zh": "有人問以德報怨如何，孔子反問「何以報德？」，答以「以直報怨，以德報德」。",
   "quote": "以直報怨，以德報德。"
  },
  {
   "claim_id": "clm.an1436.b",
   "reason_zh": "朱熹把「直」解為對所怨之人愛憎取捨出於公心。",
   "quote": "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"
  },
  {
   "claim_id": "clm.mt0543.a",
   "reason_zh": "要聽眾愛仇敵、為逼迫者禱告。",
   "quote": "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν"
  },
  {
   "claim_id": "clm.mt0538.a",
   "reason_zh": "要聽眾不要抵抗（惡人／惡），被打右臉連另一邊也轉過去。",
   "quote": "μὴ ἀντιστῆναι τῷ πονηρῷ"
  },
  {
   "claim_id": "clm.mt0538.augustine",
   "reason_zh": "奧古斯丁的讀法：這些誡命主要約束內心的態度（摘錄指的是本段誡命，是整理者依詮釋紀錄的歸屬）。",
   "quote": "inward disposition"
  },
  {
   "claim_id": "clm.mt0538.aquinas",
   "reason_zh": "阿奎那的讀法：心志上常備，必要時不抵抗、不自衛；為公共善或交戰對象的益處，有時須另行行動（出處是論戰爭的一節；指涉本段誡命是整理者的歸屬）。",
   "quote": "to refrain from resistance or self-defense"
  },
  {
   "claim_id": "clm.mt0538.ccc",
   "reason_zh": "天主教教理：基督要求門徒轉臉、愛仇敵。",
   "quote": "turn the other cheek"
  },
  {
   "claim_id": "clm.mt0538.mennonite",
   "reason_zh": "門諾會信綱：即使面對暴力與戰爭也實踐不抵抗。",
   "quote": "practicing nonresistance even in the face of violence and warfare"
  },
  {
   "claim_id": "clm.mt0510.a",
   "reason_zh": "為義（或因「我」）受逼迫的人有福，要歡喜。經文談的是受害者自身的態度，沒有說怎樣對待逼迫者。",
   "quote": "χαίρετε καὶ ἀγαλλιᾶσθε"
  }
 ]
}
```

## Member claims
```json
[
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
 },
 {
  "id": "clm.mt0538.a",
  "segment_ids": [
   "matthew.05.38-42"
  ],
  "tradition": "christianity",
  "claim_type": "other",
  "title_zh": "不要與惡人作對；轉過另一邊臉（經文層）",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "不要抵抗惡人；有人打你的右臉，連另一邊也轉給他；有人想告你、要拿你的裡衣，連外衣也讓給他；有人強迫你走一里，就陪他走二里；求你的就給他，想向你借貸的不要拒絕。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "μὴ ἀντιστῆναι τῷ πονηρῷ"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς"
     }
    ],
    "note_zh": "κριθῆναι 指打官司（WEB 作 sues you）。χιτών／ἱμάτιον 譯作裡衣／外衣，是整理者依希臘文詞義的理解，所附材料沒有詞典或注疏佐證；WEB 只作 coat／cloak，沒有標出內外。τῷ πονηρῷ 譯作「惡人」是一種選擇，見已知問題。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
   }
  },
  "justifications": [
   {
    "statement_zh": "以「你們聽過有話說……但我告訴你們」的對照句式，回應「以眼還眼」的舊說；經文沒有另給理由。",
    "support": {
     "status": "interpretive",
     "layer": "curator",
     "evidence": [
      {
       "segment_id": "matthew.05.38-42",
       "role": "original",
       "quote": "Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος."
      },
      {
       "segment_id": "matthew.05.38-42",
       "role": "original",
       "quote": "ἐγὼ δὲ λέγω ὑμῖν"
      }
     ],
     "note_zh": "對照句式是明文；把它歸為「訴諸說話者的權威」是整理者的分類，經文沒有說「因為我有權柄」。"
    },
    "kind": "appeal_to_authority"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）",
   "conditions_zh": "有人打你的右臉、告你要拿你的裡衣、強迫你走一里、求你、想向你借貸時",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ἐγὼ δὲ λέγω ὑμῖν"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ὅστις σε ἀγγαρεύσει μίλιον ἕν"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "τῷ αἰτοῦντί σε δός"
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι"
     }
    ],
    "note_zh": "受話者「你們」與五種情境都見於第 39–42 節經文。這些情境是規則，還是說明原則的修辭例示，經文沒有決定。詮釋層對適用範圍的爭點，另見已知問題（整理者的歸納，不屬經文層）。"
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.mt0538.augustine",
   "clm.mt0538.aquinas",
   "clm.mt0538.ccc",
   "clm.mt0538.luther",
   "clm.mt0538.mennonite",
   "clm.mt0538.tolstoy"
  ],
  "known_issues_zh": [
   "τῷ πονηρῷ 是與格，可讀作陽性（惡人；WEB 作 him who is evil）或中性（惡）。本筆標題與原則作「惡人」，採的是陽性讀法，和 WEB 一致；這只是其中一種讀法。",
   "〔整理者推論，依希臘文字形〕第 39–42 節都是指令性語句，但形態不同：第 39 節首句是 λέγω ὑμῖν 加不定式 μὴ ἀντιστῆναι 的間接命令；στρέψον、ἄφες、ὕπαγε、δός 是命令式；μὴ ἀποστραφῇς 是不定過去時假設語氣，表示禁止。它們是約束所有人的誡命還是勸勉（deontic 類型），留給詮釋層。provenance 備註裡「第 39–42 節語法上全是命令式」的說法不精確，以本條為準（provenance 依規定不改）。",
   "〔整理者推論〕詮釋層對本段的爭點至少有三條：(1) 是約束所有人的誡命，還是只給完全者的勸諭（Luther 摘錄提到 counsels for the perfect 的說法）；(2) 要求的是內心態度還是外在行為（Augustine：inward disposition；Aquinas：readiness of mind）；(3) 只限私人關係，還是也涉及公職、正當防衛與戰爭（Luther 的兩國論、Schleitheim 信條論刀劍、CCC 2265 論正當防衛、門諾信綱論面對暴力與戰爭時的不抵抗，各有說法）。各讀法見「同一段文字的其他讀法」；本筆不採其中任何一方。"
  ]
 },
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
 },
 {
  "id": "clm.mt0538.ccc",
  "segment_ids": [
   "matthew.05.38-42"
  ],
  "tradition": "christianity",
  "claim_type": "ideal_or_exhortation",
  "title_zh": "天主教教理：門徒要轉臉、愛仇敵（另見正當防衛）",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.mt0538.ccc2262",
    "int.mt0538.ccc2265"
   ],
   "community": "ic-catholic-magisterium",
   "label_zh": "天主教訓導權"
  },
  "principle": {
   "statement_zh": "基督要求門徒轉過另一邊臉、愛他們的仇敵。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.ccc2262",
      "quote": "Christ asks his disciples to turn the other cheek, to love their enemies"
     }
    ]
   }
  },
  "justifications": [],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "基督的門徒（CCC 2262 的說法）",
   "conditions_zh": null,
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.ccc2262",
      "quote": "Christ asks his disciples"
     }
    ]
   }
  },
  "exceptions": [
   {
    "statement_zh": "對他人生命負有責任的人，正當防衛不只是權利，還可能是嚴重的義務。把這一條看成轉臉要求的限定或例外，是整理者把 CCC 2262 與 2265 連起來的推論。",
    "support": {
     "status": "interpretive",
     "layer": "curator",
     "evidence": [
      {
       "interpretation_id": "int.mt0538.ccc2265",
       "quote": "Legitimate defense can be not only a right but a grave duty for someone responsible for another's life"
      }
     ],
     "note_zh": "兩段摘錄各自獨立；摘錄本身沒有說 2265 是在限定 5:39。"
    }
   }
  ],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.mt0538.a",
   "clm.mt0538.augustine",
   "clm.mt0538.aquinas",
   "clm.mt0538.luther",
   "clm.mt0538.mennonite",
   "clm.mt0538.tolstoy"
  ],
  "known_issues_zh": [
   "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
   "「愛仇敵」屬 5:43–48；CCC 2262 把它和轉臉並列，所以出現在這裡。",
   "例外部分是義務語言（grave duty），和原則的勸勉類型不同。",
   "適用範圍只列 CCC 2262 說的對象（基督的門徒）。CCC 2265 的義務主體（對他人生命負有責任者）只放在例外，因為把 2265 連到本段是整理者的推論，摘錄本身沒有這個連結。provenance 中「適用範圍填入兩段教理各自說明的對象」是第二輪的做法，第三輪已改。"
  ]
 },
 {
  "id": "clm.mt0538.mennonite",
  "segment_ids": [
   "matthew.05.38-42"
  ],
  "tradition": "christianity",
  "claim_type": "action_prohibition",
  "title_zh": "門諾會：即使面對暴力與戰爭也不抵抗",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.mt0538.mennonite"
   ],
   "community": "ic-mennonite-church-usa",
   "label_zh": "美國門諾會《門諾觀點信綱》"
  },
  "principle": {
   "statement_zh": "跟隨基督走和平之路：行公義、促成和好，即使面對暴力與戰爭也實踐不抵抗。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.mennonite",
      "quote": "we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare"
     }
    ]
   }
  },
  "justifications": [],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "信綱中的「我們」",
   "conditions_zh": "包括暴力與戰爭的情境",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.mennonite",
      "quote": "we follow Christ"
     },
     {
      "interpretation_id": "int.mt0538.mennonite",
      "quote": "even in the face of violence and warfare"
     }
    ]
   }
  },
  "exceptions": [],
  "assumptions": [],
  "interpretation_status": "contested",
  "alternatives": [
   "clm.mt0538.a",
   "clm.mt0538.augustine",
   "clm.mt0538.aquinas",
   "clm.mt0538.ccc",
   "clm.mt0538.luther",
   "clm.mt0538.tolstoy"
  ],
  "known_issues_zh": [
   "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
   "標籤中的文獻名《門諾觀點信綱》第 22 條取自詮釋紀錄的 interpreter 欄，「美國門諾會」對應社群代碼 ic-mennonite-church-usa 與來源網址 mennoniteusa.org；摘錄文字本身沒有寫出文獻名。先前標籤上的年份 1995 在摘錄、interpreter 欄與來源網址中都看不到，本輪已移除，待查證後再補。",
   "引文是正面的「實踐不抵抗」；歸為行為禁止是整理者的轉寫。陳述還包含「跟隨基督走和平之路」「行公義」「促成和好」等正面要求，action_prohibition 只對應其中的不抵抗部分。是否改用其他類型屬分類法問題，留給專案負責人決定。",
   "摘錄沒有引出 5:38–42；把它當成本段經文的詮釋，依據的是信綱該條的主題，摘錄本身沒有寫出經節。"
  ]
 },
 {
  "id": "clm.mt0510.a",
  "segment_ids": [
   "matthew.05.10-12"
  ],
  "tradition": "christianity",
  "claim_type": "ideal_or_exhortation",
  "title_zh": "為義受逼迫的人有福，要歡喜",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "為義受逼迫的人有福；你們因「我」的緣故被人辱罵、逼迫、捏造各樣壞話攻擊時，也是有福的；要歡喜快樂。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ."
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "χαίρετε καὶ ἀγαλλιᾶσθε"
     }
    ],
    "note_zh": "第 10 節「為義」與第 11 節「為我」是兩個並列的條件，經文沒有說兩者是否同一群人。「我」在本段沒有點名；〔整理者推論〕依福音書上下文指耶穌。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
   }
  },
  "justifications": [
   {
    "statement_zh": "先前的先知也是這樣被逼迫。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν."
      }
     ],
     "note_zh": "explicit 只就這句話本身（先知也曾這樣被逼迫）而言。γάρ 子句支持的是「要歡喜」、「賞賜是大的」（你們與先知同列），還是只說明逼迫並不稀奇，經文沒有說；這個推論關係屬於詮釋，見 known_issues_zh。kind 標 exemplar 只表示先知是前例，不表示已決定 γάρ 支持哪一部分。"
    },
    "kind": "exemplar"
   }
  ],
  "claimed_consequences": [
   {
    "statement_zh": "天國是他們的。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν."
      }
     ],
     "note_zh": "用 ὅτι 說明「為何有福」；ἐστιν 是現在式，「天國是他們的」是福的內容還是將來的賞報，經文沒有決定。outcome_type 標 supernatural_status 只是暫定分類，不排除「將來賞報」的讀法。"
    },
    "outcome_type": "supernatural_status",
    "direction": "unspecified"
   },
   {
    "statement_zh": "你們在天上的賞賜是大的。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
      }
     ],
     "note_zh": "經文只用 ὅτι 把這句當作「要歡喜」的理由，沒有說賞賜以受逼迫的處境或以歡喜為條件，所以方向標為未指定。"
    },
    "outcome_type": "supernatural_reward",
    "direction": "unspecified"
   }
  ],
  "scope": {
   "addressees_zh": "第 10 節：為義受逼迫的人；第 11–12 節：受話者「你們」（第二人稱；本段沒有界定其身分）",
   "conditions_zh": "第 10 節：已經為義受逼迫。第 11 節：當人因「我」的緣故辱罵、逼迫、虛謊地說各樣壞話攻擊「你們」時。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
     },
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ"
     }
    ],
    "note_zh": "第 10 節沒有 ὅταν 子句，也沒有辱罵或 ψευδόμενοι；辱罵、虛謊地說壞話只屬於第 11 節。"
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "經文預設有天國與天上的賞賜。",
    "support": {
     "status": "interpretive",
     "layer": "curator",
     "evidence": [
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ἡ βασιλεία τῶν οὐρανῶν"
      },
      {
       "segment_id": "matthew.05.10-12",
       "role": "original",
       "quote": "ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
      }
     ],
     "note_zh": "經文直接斷言天國與賞賜，把它們列為「前提」是整理者的重建。"
    },
    "kind": "theological"
   }
  ],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [],
  "known_issues_zh": [
   "第 10 節「為義」受逼迫的人和第 11 節因「我」受逼迫的「你們」是否同一群人，經文沒有說。",
   "第 10 節 ἐστιν 是現在式；「天國是他們的」是福的內容還是將來的賞報，經文沒有決定。outcome_type 的 supernatural_status 是暫定分類。",
   "第 12 節 γάρ 子句（先知也這樣被逼迫）支持的是「要歡喜」、「賞賜是大的」，還是只說明逼迫並不稀奇，經文沒有說。",
   "〔整理者推論〕第 11 節的「我」本段沒有點名，依福音書上下文指耶穌；本段原文本身沒有說明。"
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
  "id": "clm.mt0538.luther",
  "title_zh": "路德：兩類人、兩種法",
  "principle": "亞當的子孫分為兩類——在基督之下屬上帝國的人，與在政權之下屬世界國的人；這兩類人有兩種法。"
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

### matthew.05.10-12/original
[10] μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης, ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν. [11] μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ. [12] χαίρετε καὶ ἀγαλλιᾶσθε, ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς· οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν.

### matthew.05.10-12/translation
[10] Blessed are those who have been persecuted for righteousness’ sake,

for theirs is the Kingdom of Heaven. [11] “Blessed are you when people reproach you, persecute you, and say all kinds of evil against you falsely, for my sake. [12] Rejoice, and be exceedingly glad, for great is your reward in heaven. For that is how they persecuted the prophets who were before you.

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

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


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "members: clm.mt0538.luther（quote \"two kinds of law\"）",
  "problem_type": "unsupported_inference",
  "severity": "high",
  "explanation_zh": "成員資格的規則是：要有一段證據引文能顯示它回應了本題。路德摘錄只說亞當子孫分兩類、有兩種法，沒有提到不抵抗、仇敵、受害或 5:38–42。主張本身標 undeterminable，known_issues 也承認它掛在本段下只是依詮釋紀錄的歸屬，不是依引文內容。reason_zh 自己也說「它與不抵抗的關係在現有摘錄中無法判定」。所以這筆的成員資格沒有引文支持。",
  "suggested_fix_zh": "從 members 移除 clm.mt0538.luther。等詮釋紀錄補上能直接談到不抵抗或報復的路德原文，再考慮放回。"
 },
 {
  "reviewer": "opus",
  "where": "description_zh：「孔子拒絕「以德報怨」」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "原文只有反問「何以報德？」，接著說「以直報怨，以德報德」，沒有明文拒絕。clm.an1436.a 把「不採用以德報怨」標為〔整理者推論〕（layer: curator）。朱熹雖評或人之言「出於有意之私」，那屬注疏層。說明文字卻用「拒絕」一詞，當成孔子的原文立場直接陳述。",
  "suggested_fix_zh": "改成例如：「有人問以德報怨如何，孔子反問『何以報德？』，答以『以直報怨，以德報德』」。如果要保留「不取以德報怨」的意思，就標明這是推論或朱熹的讀法。"
 },
 {
  "reviewer": "opus",
  "where": "members: clm.mt0538.tolstoy（quote \"neither more nor less\"；reason_zh「耶穌的話照字面理解」）",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "托爾斯泰摘錄只是一條泛用的詮釋原則（Jesus meant neither more nor less than what he said），沒有引出 5:39，也沒有談怎樣回應加害者。主張的 known_issues 明說，把它套到 5:39 而得出「照字面不抵抗」是〔整理者推論〕。光看 quote 片段 \"neither more nor less\"，看不出它回應本題。另外 reason_zh 用「照字面理解」概括，也比摘錄多了一層詮釋：摘錄沒有 literal 一詞。",
  "suggested_fix_zh": "可以考慮移出 members。若要保留，reason_zh 應改寫為「托爾斯泰的詮釋原則：耶穌的意思不多不少就是祂所說的；用在不抵抗經文上是整理者的推論」，quote 改用完整句子。"
 },
 {
  "reviewer": "opus",
  "where": "members: clm.mt0510.a（quote \"μακάριοι οἱ δεδιωγμένοι\"；reason_zh）",
  "problem_type": "misleading_wording",
  "severity": "medium",
  "explanation_zh": "quote 截掉了 ἕνεκεν δικαιοσύνης（為義），reason_zh「受逼迫的人有福」也漏了「為義」和「因我的緣故」這兩個條件。讀者會以為凡受逼迫者都有福。此外，經文談的是受逼迫者自身的處境與歡喜，沒有說要怎樣對待逼迫者。它和題目（怎樣回應傷害你的人）只是間接相關，reason_zh 寫「面對迫害時的態度」也沒有點出這點落差。",
  "suggested_fix_zh": "quote 改為「μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」，reason_zh 補上條件，例如「為義（或因『我』）受逼迫的人有福，要歡喜；經文談的是受害者自身的態度，沒有說怎樣對待逼迫者」。也可以重新評估它是否該列為成員。"
 },
 {
  "reviewer": "opus",
  "where": "members: clm.mt0538.augustine（quote \"inward disposition\"）",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "quote 只取兩個字，看不出是在回應受害或敵人的問題。摘錄只說 these precepts／what is here required，沒有寫出經節。主張的 known_issues 也說，把它對應到 5:38–42 是整理者依詮釋紀錄所做的歸屬。reason_zh 用「主要」只合書信 138 的 rather…than；《駁福斯德》是 not…but，語氣更強，reason_zh 沒有反映兩處的差別。",
  "suggested_fix_zh": "quote 改用較完整的句子，例如「these precepts pertain rather to the inward disposition of the heart than to the actions…」。reason_zh 註明「摘錄未標經節，對應本段是整理者的歸屬」。"
 },
 {
  "reviewer": "opus",
  "where": "members: clm.mt0538.aquinas（quote \"readiness of mind\"）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "能顯示這筆回應本題的，是同一引文裡的「refrain from resistance or self-defense」，所選的「readiness of mind」本身看不出與回應加害者有關。另外，摘錄的主詞（哪些誡命）不在摘錄內，主張已註明「指 5:39 類誡命」是整理者推論，reason_zh 卻沒有提到。",
  "suggested_fix_zh": "quote 改為「if necessary, to refrain from resistance or self-defense」。reason_zh 可補一句「摘錄未寫出所指誡命」。"
 },
 {
  "reviewer": "opus",
  "where": "members: clm.mt0538.a reason_zh「被打右臉連左臉也轉過去」",
  "problem_type": "mistranslation",
  "severity": "low",
  "explanation_zh": "原文作 τὴν ἄλλην（另一邊），沒有「左」字。主張本身譯作「另一邊」，reason_zh 改成「左臉」，等於把推得的內容當成經文。另外，「惡人」只是 τῷ πονηρῷ 的陽性讀法，主張的 known_issues 已註明，reason_zh 和 description_zh 都當成確定的意思。",
  "suggested_fix_zh": "改成「連另一邊臉也轉給他」。「不要抵抗惡人」可酌加「（τῷ πονηρῷ 亦可讀作『惡』）」，或改寫成中性的說法。"
 },
 {
  "reviewer": "opus",
  "where": "title_zh / question_zh：「傷害你」「要公正」",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "把「怨」理解為「傷害」，依據的是 Legge 的 injury 譯文；把「直」對應到「公正」，依據的是 Legge 的 justice 譯文和朱熹的「至公無私」。clm.an1436.a 的 known_issues 明說，這兩者都不屬原文層，原文沒有定義「直」。題目的「回報／公正／愛」三分，暗中把孔子一方定位為「公正」，用的是譯文或注疏層的意思。",
  "suggested_fix_zh": "question_zh 可改為較中性的說法，例如「要以德報之、以『直』報之，還是愛他？」。或在 description 註明「直」的公正義來自 Legge 譯文與朱注。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0538.luther]（quote「two kinds of law」）",
  "problem_type": "false_concept_alignment",
  "severity": "high",
  "explanation_zh": "成員資格要求該主張自己的證據引文顯示它在回答本題。這條的引文只說亞當子孫分兩類、有兩種法，沒有提到傷害、仇敵、抵抗或回應。reason_zh 自己也承認「與不抵抗的關係在現有摘錄中無法判定」，known_issues_zh 也說引文沒有提到 5:38–42 或不抵抗，掛在本段是靠 int 紀錄的歸屬。所以這條不符合「quote 顯示它回答本題」的收錄標準。內容上，路德的兩種法能否用來回答「如何回應傷害」，也只是整理者的推測。",
  "suggested_fix_zh": "把這條移出成員。或者先補上能直接顯示路德談不抵抗、私人受害與公職的引文，再收錄。不要用「無法判定」當作收錄理由。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0538.tolstoy]（quote「neither more nor less」）",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "引文只是一條詮釋原則「耶穌的意思不多也不少，就是祂所說的」，沒有出現傷害、仇敵、抵抗或任何回應方式，所以引文本身看不出它在回答本題。要把它連到不抵抗，得依靠整理者的推論，known_issues_zh 也明說了。另外，reason_zh 的「照字面理解」比引文多走一步：引文說的是「不多也不少」，沒有說「字面」。",
  "suggested_fix_zh": "在 reason_zh 中標明這是詮釋原則，與本題的關係屬整理者的連結；或移出成員，等到有直接談不抵抗的托爾斯泰引文再收錄。把「照字面」改為「不增不減地照耶穌所說的理解」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0538.augustine]、[clm.mt0538.aquinas]（quote「inward disposition」「readiness of mind」）",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "兩條的引文都只有主詞不明的片段（these precepts／「should always be borne…」）。這兩段摘錄沒有指出經節，也沒有說明是在談不抵抗或傷害。known_issues_zh 承認，這些誡命指的是 5:39 一類，是整理者依紀錄歸屬所做的推論，無法核對。但 reason_zh 直接寫成「這些誡命主要約束內心的態度」「必要時不抵抗」，沒有標示這個指涉是推論。Aquinas 摘錄所附出處是《神學大全》論戰爭的部分，其中「with whom he is fighting」指戰爭情境，這一點也沒在 reason 中說出。另外，Aquinas 所選的 quote 片段「readiness of mind」本身看不出與本題的關係，真正提到不抵抗的是 refrain from resistance or self-defense。",
  "suggested_fix_zh": "在 reason_zh 中註明「依整理者對指涉的歸屬」。Aquinas 的 quote 改用含 refrain from resistance or self-defense 的片段，並註明語境是戰爭。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0510.a]（quote「μακάριοι οἱ δεδιωγμένοι」）",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "本題問的是怎樣對待傷害你的人：要回報、公正還是愛。這條說的是受逼迫者有福、要歡喜，談的是受難者自己的處境與態度，沒有說對逼迫者要做什麼，所以與題目的契合較弱。它的適用條件也比較窄：是「為義」或「為我」而受逼迫，並不涵蓋一般的「有人傷害你」。此外 reason_zh 說「要歡喜」，但 quote 只含「有福」，歡喜（χαίρετε）在第 12 節，不在這個片段內。把它對應到「仁慈與愛人」「公義與責任」兩個概念類別也不順。",
  "suggested_fix_zh": "若保留，在 reason_zh 說明它只涉及受迫害者自身的態度，不談如何對待加害者；quote 改為含 χαίρετε καὶ ἀγαλλιᾶσθε 的片段。也可以考慮移出，或改歸入受苦／忍耐一類的題目。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「孔子拒絕『以德報怨』」「登山寶訓要人不抵抗惡人」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "（1）「孔子拒絕以德報怨」在原文只是反問「何以報德？」，clm.an1436.a 自己的 justification 把「不採用以德報怨」標為〔整理者推論〕，但 description 把它當成既定事實。（2）「不抵抗惡人」把 τῷ πονηρῷ 固定為陽性「惡人」，而 clm.mt0538.a 的 known_issues_zh 說這只是其中一種讀法（也可讀為中性「惡」）。「不抵抗」的內容也是詮釋爭點。description 一句話把這兩個推論或選擇都寫成經文本身的立場。",
  "suggested_fix_zh": "description 改為「孔子對『以德報怨』反問『何以報德』，主張『以直報怨，以德報德』」，「不抵抗惡人」改為「不要抵抗（惡人／惡）」並註明譯法有分歧；或加上「依通行讀法」。"
 },
 {
  "reviewer": "sonnet",
  "where": "question_zh：「要回報、要公正，還是要愛？」及 concept_category_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "問題把「回報／公正／愛」排成三選一，容易讓人以為成員分別對應這三條路，而孔子的「直」被當成「公正」。可是原文沒有定義「直」，Legge 譯 justice，朱熹解為愛憎取捨出於至公，朱熹自己還說「怨有不讎」，也就是「直」不等於回報。這個三分框架是整理者的歸類，不是成員自己的說法。成員多為「不抵抗」的各種讀法，其中奧古斯丁、阿奎那談的是內心或心志的預備，不是回報、公正、愛三者中的哪一個。",
  "suggested_fix_zh": "question_zh 改成開放式問法，例如「有人傷害你、敵視你、迫害你時，該怎樣回應？」，不預設三選一。若保留三項，註明這是整理者的歸類。"
 }
]
```
