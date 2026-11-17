# Content review: topic topic.inner-outer

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.inner-outer",
 "title_zh": "內心與外在行為：只做對的事就夠了嗎",
 "short_zh": "動機與外在行為",
 "concept_category_zh": [
  "自我修養"
 ],
 "question_zh": "一件看起來正確的行為，如果缺了某種內在態度或動機，還算數嗎？誡命要求的是內心還是行為？",
 "description_zh": "這組主張都談內在態度與外在行為的關係，但方向不同：論語 2.7 說只有供養而無敬不算孝；朱熹讀 2.8 說難在出於深愛的愉色婉容；馬太 6:1–4 說為了讓人看見而行義，就沒有天父的賞賜；奧古斯丁則說這類誡命要求的主要是內心的態度。它們回答的問題不一定相同，比較時要小心。",
 "members": [
  {
   "claim_id": "clm.an0207.a",
   "reason_zh": "孔子說現在所謂的孝只是能養，並反問不敬何以區別。",
   "quote": "今之孝者，是謂能養。"
  },
  {
   "claim_id": "clm.an0208.b",
   "reason_zh": "朱熹的讀法：服勞奉養還不足以為孝，難在事親時的愉色婉容，他說這出於深愛（和氣→愉色→婉容）。",
   "quote": "服勞奉養未足為孝也"
  },
  {
   "claim_id": "clm.mt0601.a",
   "reason_zh": "行義不要為了讓人看見。",
   "quote": "πρὸς τὸ θεαθῆναι αὐτοῖς"
  },
  {
   "claim_id": "clm.mt0538.augustine",
   "reason_zh": "奧古斯丁：這裡要求的不是身體的行動，而是內在的心態（他談的是誡命要求的對象，不是外在行為做了是否足夠）。",
   "quote": "not a bodily action, but an inward disposition"
  }
 ]
}
```

## Member claims
```json
[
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
  "id": "clm.an0208.a",
  "title_zh": "弟子服勞、先生饌，就算孝嗎？（反問）",
  "principle": "孔子反問：有事時「弟子服其勞」，有酒食時「先生饌」，這樣就算孝了嗎？"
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

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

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

### int.an0208.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.08)
舊說，承順父母之色為難，亦通。

### int.an0208.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.08)
故事親之際，惟色為難耳，服勞奉養未足為孝也。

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
  "where": "members[clm.mt0538.aquinas]",
  "problem_type": "wrong_member",
  "severity": "medium",
  "explanation_zh": "題目問的是「看起來正確的外在行為，缺了內在態度還算不算數」。阿奎那摘錄說的是另一回事：誡命應「存於心志的預備中」，準備好遵行；接著又說為了公共善，有時「必須採取不同的行動」（act otherwise）。他沒有說「只有外在行為而沒有內在預備就不夠」，談的反而是相反方向：心志上的預備可以獨立於外在行為，外在行為有時甚至可以不照誡命字面去做。所引 quote「readiness of mind」只指出內在面向，看不出它回答了題目。",
  "suggested_fix_zh": "把這條移出本題，改放到「誡命要求的是內心態度還是外在行為」或「誡命字面與例外」一類題目。如果要保留，就得把 question_zh 改寫成涵蓋「誡命主要要求內在還是外在」，並在 reason_zh 寫明他同時容許外在行為另作。"
 },
 {
  "reviewer": "opus",
  "where": "description_zh / title_zh / question_zh",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "description 說「這組主張都說外在行為本身不足」，這句不符合全部成員。(1) 阿奎那沒有說外在行為不足，見上條。(2) 奧古斯丁說的是誡命要求的「不是身體的行動，而是內在的心態」，主張的是誡命的對象在內不在外，不是「做了外在行為但缺動機就不算數」。title「只做對的事就夠了嗎」和 question 的預設是外在行為已經做了、只缺內在，跟這兩條馬太 5:38-42 詮釋的問題方向不一致。(3) clm.an0208.a 的原文只有反問，沒有指出缺的是什麼內在因素（見下條）。後半句雖然有「回答的問題不一定相同」的保留，前半句「都說」仍然讓人以為各成員有共同立場。",
  "suggested_fix_zh": "把「這組主張都說外在行為本身不足」改成較弱的說法，例如「這組主張都以某種方式區分內在與外在」，並指出奧古斯丁、阿奎那談的是誡命要求的對象，不是外在行為是否足夠。或者移除不符合的成員。"
 },
 {
  "reviewer": "opus",
  "where": "description_zh「和顏悅色」列為一種「內在」",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "「色難」的「色」是容色，本身是外顯的表情。把它當作「內在」是朱熹的讀法：他用「深愛→和氣→愉色→婉容」說明容色出自內心的深愛。朱熹自己也記下並承認「舊說，承順父母之色為難，亦通」（clm.an0208.c），依舊說，「色」是父母的臉色，與子女的內在態度無關。description 把「和顏悅色」直接列為一種「內在」，沒有標出這是朱注層的讀法，也省略了另一讀法。",
  "suggested_fix_zh": "改成「（朱熹讀法）出自深愛的和顏悅色」，或加註說明「色」作子女之色是朱注的讀法，舊說另有解釋。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0208.a].reason_zh 與 quote",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "reason_zh「代勞、奉食還不算孝」把原文的反問「曾是以為孝乎？」寫成直述斷言。這條主張自己的 title 也標了「（反問）」。另外，這條主張刻意不處理前面的「色難」，原文也沒有說明服勞、饌食為什麼不足（known_issues 已寫明理由出自朱注）。所以單看這條和它的 quote，看不出缺的是哪一種「內在態度或動機」，和題目的連結其實靠朱注（clm.an0208.b）。",
  "suggested_fix_zh": "reason_zh 改成「孔子反問：代勞、奉食就算孝了嗎？原文沒有說缺的是什麼」，保留反問語氣。並考慮這條是否需要單獨列入，或只保留 clm.an0208.b 作為本章的成員。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.an0207.a].reason_zh 與 quote",
  "problem_type": "inference_as_original",
  "severity": "low",
  "explanation_zh": "reason_zh「只有供養、沒有敬，不足以為孝」寫成原文的直述，但這條主張的 note 已經說明「孝須有敬」是從反問句「不敬，何以別乎？」推出的隱含結論，原文沒有直述。所選 quote「今之孝者，是謂能養。」只講到供養，沒有呈現「敬」這個內在要素，無法單獨證明這條主張回答了題目。description 中的「對父母的敬」，「父母」也是依朱注與 Legge 譯文補上的，原文沒有寫出孝的對象。",
  "suggested_fix_zh": "quote 改用「不敬，何以別乎？」；reason_zh 改成「孔子反問：不敬，憑什麼分別？意思是只有供養還不夠（反問句的隱含結論）」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0538.augustine].reason_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "reason_zh 只採《駁福斯德》較強的「不是…而是…」說法，沒有提書信 138 較弱的比較說法（rather … than），而這條主張的 note 已經指出兩處語氣強弱不同。「這裡」指馬太 5:38-42，是整理者依詮釋紀錄所做的對應，摘錄本身沒有寫出經節，reason_zh 沒有標出這一點。",
  "suggested_fix_zh": "改成「奧古斯丁認為這些誡命主要關乎內心態度，而不是人前的外在行為（兩處語氣強弱不同；所指經段是整理者的對應）」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0601.a].quote",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "quote「πρὸς τὸ θεαθῆναι αὐτοῖς」只顯示了錯誤的動機（為了讓人看見），沒有顯示「這樣的行為不算數」這一半。真正回答題目的是同節的「μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν」（就不能從天父那裡得賞賜）。這條主張的 evidence 裡有這段文字。",
  "suggested_fix_zh": "quote 改用或加上「εἰ δὲ μή γε, μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν」；reason_zh 補上「為了給人看而行義，就不能從天父得賞賜」。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh：「這組主張都說外在行為本身不足」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "這句把六條主張寫成同一個立場，但成員並不都是「外在行為不足」。奧古斯丁的 not a bodily action, but an inward disposition 是說經文要求的不是身體行動，這比「不足」更強，而且是另一種主張。阿奎那說誡命要存於 readiness of mind，必要時才不抵抗，另有例外（為公共善須 act otherwise）。他談的是何時需要外在行動，沒有說外在行為做了也不夠。這與《論語》「有養而無敬不算孝」、馬太福音「為給人看就失賞」是不同層次。description 後半雖然提醒「問題不一定相同」，開頭那句仍然把它們說成一致。",
  "suggested_fix_zh": "把「都說外在行為本身不足」改成較中性的說法，例如：「這組主張都談到內在態度與外在行為的關係，但方向不同：《論語》與馬太福音六章說缺了敬或動機，行為就不夠或失去賞賜；奧古斯丁與阿奎那談的是山上寶訓的誡命該被理解為內心態度或心志預備，不一定是說外在行為不足。」"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.mt0538.aquinas（reason_zh 與 quote「readiness of mind」）",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "主題問的是「看起來正確的行為缺了內在態度還算數嗎」。阿奎那這條的重點是：不抵抗的誡命要存於心志的預備，不必時時照字面行動，為公共善有時要另行行動。這回答的是誡命何時要求外在行動，與「缺了內在就不算數」不同。quote 只有 readiness of mind 三個字，看不出它處理了行為與動機的關係。reason_zh 也沒有說明此條與其他成員的問題不同。此外，這個主詞指本段誡命是整理者的推論，reason 沒有標示，known_issues 才提到。",
  "suggested_fix_zh": "quote 改用較完整的 should always be borne in readiness of mind, so that we be ready to obey them…。reason_zh 寫明「這條談的是誡命該存於心志預備、外在行動依情況而定，與前面『缺內在則不足』的問題不同」，並註明主詞為整理者對應到本段。若判斷無法證明它回答本題，應考慮移出成員。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.mt0538.augustine（reason_zh）",
  "problem_type": "definition_misapplied",
  "severity": "low",
  "explanation_zh": "奧古斯丁的主張是誡命關乎內心態度、不是身體行動，這與本題「外在行為若缺內在態度算不算數」不完全同題。reason_zh 只取 Faustum 的強語氣（not … but），沒有保留書信 138 的較弱語氣（rather … than），也沒有交代 what is here required 指本段是整理者的對應。claim 的 note_zh 與 known_issues 都已指出語氣強弱不同和指涉不明，reason_zh 卻沒有帶出。",
  "suggested_fix_zh": "reason_zh 補一句：「兩處語氣不同（rather…than／not…but）；摘錄所指經文是整理者對應」，並說明此條談的是誡命要求什麼，不是行為缺動機是否算數。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.an0208.a（reason_zh 與 quote「曾是以為孝乎？」）",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "這條的 quote 只是反問句，沒有任何內在態度或動機的字樣。該 claim 自己的 known_issues 也說：原文未明言服勞、饌食為何不足以為孝，理由出自朱注。reason_zh「代勞、奉食還不算孝」把反問句寫成肯定結論，也沒說明「內在」從何而來。它與 clm.an0208.b 是同章、同一個意思，且 b 才真正有內在／和氣的證據，所以本條作為成員的理由不足，也造成同一章重複計入。",
  "suggested_fix_zh": "二選一：(a) 移出 clm.an0208.a，只留朱熹讀法的 clm.an0208.b；(b) 保留，但 reason_zh 寫明「原文只有反問，沒有說缺什麼；內在向度來自朱注」，quote 改為同時帶出朱注對「色難」的說明。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.an0208.b（reason_zh「難在和顏悅色」）與 description_zh 的「內在」歸類",
  "problem_type": "layer_confusion",
  "severity": "medium",
  "explanation_zh": "description 把「和顏悅色」列為一種「內在」，但和顏悅色是外顯的神色。朱注的內在是「深愛」，色是深愛的外顯（有深愛→和氣→愉色→婉容）。reason_zh 與 quote 都沒有帶出深愛，只寫了色，會讓讀者以為這是內在態度。「和顏悅色」也不是朱注原詞（朱注是和氣、愉色、婉容）。另外「色」是誰的色（子女的還是父母的）是整理者推論，朱熹也承認舊說亦通，而舊說的「承順父母之色」根本不是內在態度。",
  "suggested_fix_zh": "reason_zh 改為：「朱熹：服勞奉養還不足為孝，難在事親時的愉色婉容，他說這出於深愛（和氣→愉色→婉容）；『色』是誰的色屬整理者推論」。description 改成「對父母的敬、出於深愛的愉色婉容」，不要把神色直接稱為內在。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.an0207.a（quote「今之孝者，是謂能養。」）",
  "problem_type": "unsupported_inference",
  "severity": "low",
  "explanation_zh": "reason_zh 說的是「沒有敬，不足以為孝」，但所附 quote 只有「能養」的描述，看不到「敬」。證明內在態度的是同一 claim 另一條 evidence「不敬，何以別乎？」。claim 的 note_zh 也說「孝須有敬」是反問句的隱含結論，原文沒有直述，reason_zh 卻寫成直接結論。",
  "suggested_fix_zh": "quote 改為「不敬，何以別乎？」，或兩句並列；reason_zh 補上「由反問句推得」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members：clm.mt0601.a（reason_zh 與主題問題「還算數嗎」）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "quote 的 πρὸς τὸ θεαθῆναι αὐτοῖς 確實顯示動機（為了被看見）。但經文的結論是失去天父的賞賜，沒有說這樣的義行「不算數」或不算義。reason_zh 只寫「行義不要為了讓人看見」，是禁令的轉述，沒有說明它怎麼回答「還算數嗎」。可能讓讀者把「失賞」讀成「不算數」。",
  "suggested_fix_zh": "reason_zh 改為：「為了被人看見而行義，就在天父那裡沒有賞賜（經文談的是賞賜，沒有說這義行不算義）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "title_zh、question_zh：「只做對的事就夠了嗎」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "標題與問題預設的是「外在行為是對的，缺內在是否足夠」。這個問法適合《論語》二章與馬太福音六章。對奧古斯丁和阿奎那卻不太貼合，他們談的是誡命字面上要求的外在行動是否該照做，不是對的行為缺動機。成員之間問題不完全同題，標題卻看不出來。",
  "suggested_fix_zh": "標題或 short_zh 維持較中性的說法，並在 description 明確分成兩組：「有行為而缺內在（論語、馬太六章）」和「誡命要求的是內在還是外在（奧古斯丁、阿奎那）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "concept_category_zh：僅「自我修養」",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "成員的內容涉及孝（家庭倫理）、施捨（慈善）、非抵抗（暴力與衝突），只對應「自我修養」一個類別，覆蓋面偏窄。我手上沒有類別清單，無法確認其他類別是否更合適，這條只是提醒，不是確定的錯誤。",
  "suggested_fix_zh": "對照概念類別清單，確認是否需要加上家庭孝道、慈善、非暴力等類別；若沒有對應類別則維持現狀。"
 }
]
```
