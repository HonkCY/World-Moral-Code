# Re-check of comparison: rel.righteousness-over-life

## The comparison record (curator's assessment + blind-check summary)
```json
{
 "id": "rel.righteousness-over-life",
 "a": "clm.m6a10.a",
 "b": "clm.mt0510.a",
 "question_zh": "「舍生取義」與「為義受逼迫的人有福」是同一種立場嗎？",
 "assessment": {
  "type": "partial_overlap",
  "rationale_zh": "共同的核心是：義的分量可以重於自身的安全乃至生命。但規範形式、理由與宣稱後果都不同：孟子給的是價值排序（生與義不可兼得時捨生），理由是人人皆有「所欲有甚於生」之心，不訴諸任何來世賞報；馬太給的是對受逼迫者的祝福與「要歡喜」的勸勉，理由是天上的大賞賜與先知的前例。這正是原始構想要區分的「規範相近但理由不同」。",
  "evidence": [
   {
    "segment_id": "mencius.6A.10",
    "role": "original",
    "quote": "二者不可得兼，舍生而取義者也。"
   },
   {
    "segment_id": "mencius.6A.10",
    "role": "original",
    "quote": "非獨賢者有是心也，人皆有之"
   },
   {
    "segment_id": "matthew.05.10-12",
    "role": "original",
    "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
   },
   {
    "segment_id": "matthew.05.10-12",
    "role": "original",
    "quote": "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "核心立場",
    "verdict_zh": "重疊：義重於自身安全／生命"
   },
   {
    "dimension_zh": "規範形式",
    "verdict_zh": "不同：價值排序 vs 祝福與勸勉"
   },
   {
    "dimension_zh": "理由",
    "verdict_zh": "不同：人性中的本心 vs 天上的賞賜與先知前例"
   },
   {
    "dimension_zh": "宣稱後果",
    "verdict_zh": "不同：失其本心（品格）vs 天國與賞賜（超自然）"
   }
  ],
  "interpretation_dependent": false,
  "context_dependent": false,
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
    "assessor": "claude-sonnet-5-5",
    "type": "complementary",
    "confidence": "medium"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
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
  "agreement_with_assessment": "0/3",
  "summary_zh": "盲評 3 位：complementary×3；與整理者判斷一致 0/3",
  "note_zh": "分歧：盲評一致判互補（認為兩者沒有共享的核心規範），整理者判部分重疊（以「義重於自身安全」為共同核心）。差別在「共享核心」要求多嚴格——這是待使用者決定的比較標準，整理者不自行改判。"
 }
}
```

## Claim A
```json
{
 "id": "clm.m6a10.a",
 "segment_ids": [
  "mencius.6A.10"
 ],
 "tradition": "confucianism",
 "claim_type": "value_ranking",
 "title_zh": "舍生取義",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "生與義都是我想要的；兩者不能兼得時，捨生而取義。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。"
    }
   ],
   "note_zh": "原文是第一人稱的偏好宣示，再以「人皆有之」推廣（見前提與適用範圍）。"
  }
 },
 "justifications": [
  {
   "statement_zh": "魚與熊掌：兩者不可兼得時，捨魚取熊掌。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "反事實：若人最想要的莫過於生，就會用盡一切求生的手段；但人確有不用的手段，可見有比生更想要的東西。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "由是則生而有不用也"
     }
    ]
   },
   "kind": "thought_experiment"
  },
  {
   "statement_zh": "一簞食、一豆羹，得之則生、不得則死；但被呼喝著給，路人不受；被踐踏著給，乞丐也不屑。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "一簞食，一豆羹，得之則生，弗得則死。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。"
     }
    ],
    "note_zh": "朱注說這是「猶惡無禮」；「無禮」是朱注的概括，原文只描述呼喝、踐踏的給法。"
   },
   "kind": "exemplar"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "為了宮室之美、妻妾之奉、讓所認識的窮乏者得到我的接濟，就不分辨禮義而接受萬鐘，這叫做「失其本心」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "萬鐘則不辨禮義而受之。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為宮室之美為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為妻妾之奉為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為所識窮乏者得我而為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "此之謂失其本心。"
     }
    ],
    "note_zh": "朱注把「所識窮乏者得我」解為「感我之惠」（受惠者的感恩）；本筆依原文字面。"
   },
   "outcome_type": "character",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "原文以第一人稱「我」宣示，再以「人皆有之」推廣到所有人",
  "conditions_zh": "生與義不可兼得時",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "非獨賢者有是心也，人皆有之"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "二者不可得兼"
    }
   ],
   "note_zh": "「人皆有之」說的是人人都有此心（描述）；「人人都應如此行」是由此推出的。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "「所欲有甚於生」之心人人皆有，賢者只是能不喪失。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "非獨賢者有是心也，人皆有之，賢者能勿喪耳。"
     }
    ]
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "朱熹注：此心是「秉彝義理之良心」。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m6a10.zhuxi.liangxin",
      "quote": "乃秉彝義理之良心"
     }
    ]
   },
   "kind": "metaphysical"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [],
 "_file": "data/claims/mencius.json"
}
```

## Claim B
```json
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
   "note_zh": "第 10 節「為義」與第 11 節「為我」是兩個並列的條件，經文沒有說兩者是否同一群人。「我」在本段沒有點名，依福音書上下文是耶穌。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "先前的先知也是這樣被逼迫。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.10-12",
      "role": "original",
      "quote": "οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν."
     }
    ],
    "note_zh": "這句話本身是明文；但 γάρ 支持的是「要歡喜」、「賞賜是大的」（你們與先知同列），還是只說明逼迫並不稀奇，經文沒有說。"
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
    "note_zh": "用 ὅτι 說明「為何有福」；ἐστιν 是現在式，「天國是他們的」是福的內容還是將來的賞報，經文沒有決定（本輪候選 c1 已指出）。"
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
    "note_zh": "用 ὅτι 引出「要歡喜」的理由；賞賜繫於受逼迫的處境，不是繫於「遵行歡喜的命令」，所以方向標為未指定。"
   },
   "outcome_type": "supernatural_reward",
   "direction": "unspecified"
  }
 ],
 "scope": {
  "addressees_zh": "第 10 節：為義受逼迫的人；第 11–12 節：受話者「你們」（第二人稱；本段沒有界定其身分）",
  "conditions_zh": "被人辱罵、逼迫、虛謊地說各樣壞話時；第 10 節限定「為義」，第 11 節限定「為我的緣故」",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "ἕνεκεν δικαιοσύνης"
    },
    {
     "segment_id": "matthew.05.10-12",
     "role": "original",
     "quote": "ψευδόμενοι ἕνεκεν ἐμοῦ"
    },
    {
     "segment_id": "matthew.05.10-12",
     "role": "translation",
     "quote": "falsely, for my sake"
    }
   ]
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
 "known_issues_zh": [],
 "_file": "data/claims/matthew.json"
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.10-12/original
[10] μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης, ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν. [11] μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ. [12] χαίρετε καὶ ἀγαλλιᾶσθε, ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς· οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν.

### matthew.05.10-12/translation
[10] Blessed are those who have been persecuted for righteousness’ sake,

for theirs is the Kingdom of Heaven. [11] “Blessed are you when people reproach you, persecute you, and say all kinds of evil against you falsely, for my sake. [12] Rejoice, and be exceedingly glad, for great is your reward in heaven. For that is how they persecuted the prophets who were before you.

### mencius.6A.10/original
孟子曰：「魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？由是則生而有不用也，由是則可以辟患而有不為也。是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。一簞食，一豆羹，得之則生，弗得則死。嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。萬鐘則不辨禮義而受之。萬鐘於我何加焉？為宮室之美、妻妾之奉、所識窮乏者得我與？鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？此之謂失其本心。」

### mencius.6A.10/translation
Mencius said, 'I like fish, and I also like bear's paws. If I cannot have the two together, I will let the fish go, and take the bear's paws. So, I like life, and I also like righteousness. If I cannot keep the two together, I will let life go, and choose righteousness. I like life indeed, but there is that which I like more than life, and therefore, I will not seek to possess it by any improper ways. I dislike death indeed, but there is that which I dislike more than death, and therefore there are occasions when I will not avoid danger. If among the things which man likes there were nothing which he liked more than life, why should he not use every means by which he could preserve it? If among the things which man dislikes there were nothing which he disliked more than death, why should he not do everything by which he could avoid danger? There are cases when men by a certain course might preserve life, and they do not employ it; when by certain things they might avoid danger, and they will not do them. Therefore, men have that which they like more than life, and that which they dislike more than death. They are not men of distinguished talents and virtue only who have this mental nature. All men have it; what belongs to such men is simply that they do not lose it. Here are a small basket of rice and a platter of soup, and the case is one in which the getting them will preserve life, and the want of them will be death; if they are offered with an insulting voice, even a tramper will not receive them, or if you first tread upon them, even a beggar will not stoop to take them. And yet a man will accept of ten thousand zhong, without any consideration of propriety or righteousness. What can the ten thousand chung add to him? When he takes them, is it not that he may obtain beautiful mansions, that he may secure the services of wives and concubines, or that the poor and needy of his acquaintance may be helped by him? In the former case the offered bounty was not received, though it would have saved from death, and now the emolument is taken for the sake of beautiful mansions. The bounty that would have preserved from death was not received, and the emolument is taken to get the service of wives and concubines. The bounty that would have saved from death was not received, and the emolument is taken that one's poor and needy acquaintance may be helped by him. Was it then not possible likewise to decline this? This is a case of what is called "Losing the proper nature of one's mind."'

### mencius.6A.10/commentary
舍，上聲。魚與熊掌皆美味，而熊掌尤美也。
惡、辟，皆去聲，下同。釋所以舍生取義之意。得，得生也。欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心，是以欲生而不為苟得，惡死而有所不避也。
設使人無秉彝之良心，而但有利害之私情，則凡可以偷生免死者，皆將不顧禮義而為之矣。
由其必有秉彝之良心，是以其能舍生取義如此。
喪，去聲。羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳。
食，音嗣。嘑，呼故反。蹴，子六反。豆，木器也。嘑，咄啐之貌。行道之人，路中凡人也。蹴，踐踏也。乞人，丐乞之人也。不屑，不以為潔也。言雖欲食之急而猶惡無禮，有寧死而不食者。是其羞惡之本心，欲惡有甚於生死者，人皆有之也。
為，去聲。與，平聲。萬鐘於我何加，言於我身無所增益也。所識窮乏者得我，謂所知識之窮乏者感我之惠也。上言人皆有羞惡之心，此言眾人所以喪之。由此三者，蓋理義之心雖曰固有，而物慾之蔽，亦人所易昏也。
鄉、為，並去聲。為之之為，並如字。言三者身外之物，其得失比生死為甚輕。鄉為身死猶不肯受嘑蹴之食，今乃為此三者而受無禮義之萬鐘，是豈不可以止乎？本心，謂羞惡之心。此章言羞惡之心，人所固有。或能決死生於危迫之際，而不免計豐約於宴安之時，是以君子不可頃刻而不省察於斯焉。

### int.m6a10.zhuxi.benxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
本心，謂羞惡之心。

### int.m6a10.zhuxi.liangxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心
