# Content review: topic topic.righteousness-cost

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.righteousness-cost",
 "title_zh": "為了義，可以付出多少代價",
 "short_zh": "為義受苦",
 "concept_category_zh": [
  "公義與責任",
  "苦、幸福與安寧"
 ],
 "question_zh": "當為了義會讓自己受苦、受逼迫甚至喪命時，應該怎麼看？",
 "description_zh": "孟子用「魚與熊掌」說明生與義不可兼得時捨生取義；登山寶訓說為義受逼迫的人有福。兩者都談為義承受代價，但回答的問題不同（取捨的規則／受害後的處境與態度），「義」與 δικαιοσύνη 也未必是同一概念。",
 "members": [
  {
   "claim_id": "clm.m6a10.a",
   "reason_zh": "生與義不可兼得時，捨生取義。",
   "quote": "二者不可得兼，舍生而取義者也。"
  },
  {
   "claim_id": "clm.mt0510.a",
   "reason_zh": "為義受逼迫的人有福。",
   "quote": "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"
  }
 ]
}
```

## Member claims
```json
[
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
   "statement_zh": "生與義都是我想要的；兩者不能兼得時，捨生而取義。生是我想要的，但有比生更想要的，所以不苟且求得；死是我厭惡的，但有比死更厭惡的，所以有些禍患不躲避。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。"
     }
    ],
    "note_zh": "「苟得」的「得」，朱注：「得，得生也」。原文是第一人稱的宣示；後文「人皆有之」說的是人人都有此心（見前提），並未明說舍生取義是人人的規範。"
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
    "statement_zh": "反事實：若人最想要的莫過於生、最厭惡的莫過於死，就會用盡一切求生、避患的手段；但確有能求生而不用、能避患而不做的情形，所以人有比生更想要的、比死更厭惡的東西。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？"
      },
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "由是則生而有不用也，由是則可以辟患而有不為也。"
      },
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "是故所欲有甚於生者，所惡有甚於死者"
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
    "statement_zh": "從前寧可身死也不接受，如今卻為了宮室之美、妻妾之奉、讓所認識的窮乏者得到我的接濟，不分辨禮義就接受萬鐘；原文反問這難道不能停止，並說這叫做「失其本心」。",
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
       "quote": "鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？"
      },
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "此之謂失其本心。"
      }
     ],
     "note_zh": "「鄉為身死而不受」所不受的東西原文沒有明說，朱注作「鄉為身死猶不肯受嘑蹴之食」。「得我」Legge 作 \"may be helped by him\"，本筆依此；朱注解為「所知識之窮乏者感我之惠」。「本心」原文未界定，朱注：「本心，謂羞惡之心」，並以「物慾之蔽」說明眾人所以喪失。"
    },
    "outcome_type": "character",
    "direction": "if_violated"
   }
  ],
  "scope": {
   "addressees_zh": "原文以第一人稱「我」宣示；「人皆有之」說的是人人都有此心，不是明說人人都應舍生取義",
   "conditions_zh": "生與義不可兼得時；原文後段又以不涉生死的受萬鐘作對照，反問「是亦不可以已乎」",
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
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "萬鐘則不辨禮義而受之。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "是亦不可以已乎？"
     }
    ],
    "note_zh": "「是亦不可以已乎」Legge 作 \"Was it then not possible likewise to decline this?\"。朱注點出兩種情境之別：「或能決死生於危迫之際，而不免計豐約於宴安之時」。由「人皆有之」推到人人都應如此行，見待解問題。"
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "所欲有甚於生、所惡有甚於死之心，不只賢者有，人人皆有，賢者只是能不喪失。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.6A.10",
       "role": "original",
       "quote": "是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。"
      }
     ],
     "note_zh": "朱注以此心為「秉彝義理之良心」，又說「羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳」。原文只說「是心」。"
    },
    "kind": "anthropological"
   }
  ],
  "interpretation_status": "direct_textual_claim",
  "alternatives": [],
  "known_issues_zh": [
   "〔整理者推論〕原文以第一人稱宣示舍生取義，「人皆有之」只說人人都有此心；把舍生取義當成人人都應遵守的規範，是由此推出，原文沒有明說。",
   "〔整理者推論〕「失其本心」一段是對比：從前寧死不受，如今卻為身外之物受萬鐘。本筆把它列為 if_violated 的後果，指的是在不涉生死的利祿取捨中不辨禮義；原文並沒有說「捨義取生就會失本心」。",
   "朱熹集注的讀法（此心為「秉彝義理之良心」、本心為「羞惡之心」、眾人因「物慾之蔽」而喪失）只以注記方式附在相關元素，不作為本筆的結構化前提，因為本筆是原文層的主張；若要收錄為前提，應另立朱注社群（ic-zhuxi-jizhu）的主張。"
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
 }
]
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


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "sonnet",
  "where": "members[1] clm.mt0510.a 的 quote「ἕνεκεν δικαιοσύνης」",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "這個片段只有「為了義／因義的緣故」，沒有 δεδιωγμένοι（受逼迫）或 μακάριοι（有福）。主題問的是堅持正義會受苦、受迫害，這個片段本身看不出經文談到受逼迫，也看不出談到代價。同一詞組在 clm.mt0510.a 的 scope 證據裡以「οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」出現，代表有更能支持成員資格的片段可用。reason_zh 的內容（為義受逼迫者有福）是準確的，問題只出在引文太短。",
  "suggested_fix_zh": "把 quote 換成 principle 已引的完整片段「μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」，或至少用「οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」。"
 },
 {
  "reviewer": "sonnet",
  "where": "title_zh「為了義，可以付出多少代價」與 question_zh「受迫害甚至喪命」",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "兩段文本都沒有討論代價的「多少」或上限。孟子是在生與義不可兼得時選義；馬太是宣告受逼迫者有福，沒有談程度。「多少」暗示有一個可比較的量，容易讓人以為兩者回答的是同一個量化問題。另外，question 中的「受迫害」只對應馬太。孟子 6A.10 講的是拒絕不義之得與寧死不受嗟來之食，原文沒有迫害者出現；「喪命」則只對應孟子，馬太該段沒有談到死亡。問題框架比兩個成員各自實際談到的範圍更寬。",
  "suggested_fix_zh": "title 改為較中性的「為義而受苦或失去生命，該怎麼看」之類。question 可拆成「為義而受逼迫或寧可喪命」，不預設兩者在同一個維度上。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh「兩者都談為義付出代價」；title_zh／short_zh「正義與生命」；concept_category「公義與責任」",
  "problem_type": "false_concept_alignment",
  "severity": "low",
  "explanation_zh": "孟子的「義」（與「禮義」連用，指行為上的當然與羞惡之心）和馬太的 δικαιοσύνη（經文只作「義」，英譯 righteousness）被統一成「義／正義」。本主題的文本沒有說明這兩者所指相同。「正義」一詞在現代中文偏向公平與制度，與兩段文本的用法不完全吻合。此外，馬太該段的重心是「有福」與天上的賞賜，並未把受逼迫當作需要付出的代價，short_zh「正義與生命」也不適用於馬太。「都談為義付出代價」是對馬太的詮釋性概括，而非經文的說法。",
  "suggested_fix_zh": "description 補一句說明兩處的「義」各自的用語與脈絡可能不同，或把「付出代價」改為「為義而失去生命或受逼迫」。short_zh 改為「為義受苦與喪生」，並避免用「正義」同時概括兩者。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0510.a].quote",
  "problem_type": "other",
  "severity": "medium",
  "explanation_zh": "成員引文只截了「ἕνεκεν δικαιοσύνης」（為義的緣故），這個片段本身沒有出現「受逼迫」（δεδιωγμένοι），也沒有出現「有福」（μακάριοι）。所以單看引文，看不出這條主張回答的是「為義受苦、受迫害」這個問題。claim 自己的證據裡有完整片段可用。",
  "suggested_fix_zh": "引文改用 claim 證據裡的「μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης」。"
 },
 {
  "reviewer": "opus",
  "where": "question_zh、short_zh（「堅持正義」「正義與生命」）",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "孟子原文用的是「義」，馬太原文用的是 δικαιοσύνη（WEB 英譯作 righteousness）。title_zh 和 description_zh 都寫「義」，question_zh 和 short_zh 卻換成現代語意較窄的「正義」（justice），等於把兩個傳統的詞都對齊到「正義」，原文層撐不起這個等同。另外「堅持」是整理者加的：馬太第 10 節只說「為義的緣故已受逼迫」，沒有說是在堅持什麼；孟子講的是取捨，也沒有用「堅持」。short_zh 的「生命」只對應孟子；馬太這段沒有談到死亡或生命。",
  "suggested_fix_zh": "question_zh 改為「當為了義而會讓自己受苦、受逼迫甚至喪命時，應該怎麼看？」；short_zh 改為「為義受苦」之類，不要用「正義」，也不要只寫「生命」。"
 },
 {
  "reviewer": "opus",
  "where": "title_zh、description_zh（「可以付出多少代價」「兩者都談為義付出代價」）",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "「付出代價」暗示當事人主動選擇、拿東西去換。孟子 6A.10 確實是主動取捨（舍生取義）。馬太 5:10–12 說的卻是已經受逼迫的人有福、要歡喜，屬於被動處境加上祝福與賞賜，並沒有講主動付出或取捨。標題問「可以付出多少」，像是在問代價有沒有上限，兩段原文都沒有回答這個量的問題。description 雖然補了「形式與理由不同」，但「兩者都談為義付出代價」仍然把馬太套進了取捨的框架。",
  "suggested_fix_zh": "title_zh 改為「為義受苦甚至喪命，該怎麼看」之類。description 改寫為：「孟子以『魚與熊掌』比喻，自述生與義不可兼得時捨生取義；馬太福音 5:10–12 說為義受逼迫的人有福，要歡喜，因為天國是他們的、在天上的賞賜是大的。前者是主動取捨，後者是對已受逼迫者的祝福。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.m6a10.a].reason_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "reason_zh 寫成無主語的「生與義不可兼得時，捨生取義」，再放到「應該怎麼看」這個規範性問題底下，容易被讀成人人都應如此的通則。claim 本身的 note_zh、scope 和 known_issues_zh 都特別交代：原文是第一人稱「我」的宣示，「人皆有之」只說人人都有此心，沒有明說人人都應舍生取義。",
  "suggested_fix_zh": "改為「孟子以第一人稱宣示：生與義不可兼得時，捨生而取義」。"
 }
]
```
