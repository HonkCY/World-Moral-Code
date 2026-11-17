# Content review: topic topic.moral-source

Topics are ethical QUESTIONS used as entry points. A claim is a member only if one of its own evidence quotes shows it addresses the question; `quote` is that fragment, `reason_zh` says how. Membership asserts nothing about how members relate to each other.

## Topic under review
```json
{
 "id": "topic.moral-source",
 "title_zh": "道德從哪裡來：人心本有，還是像天父那樣",
 "short_zh": "道德的根據",
 "concept_category_zh": [
  "自我修養"
 ],
 "question_zh": "我們為什麼會、也為什麼應該向善？根據在人本有的心裡，還是在天父的作為裡？",
 "description_zh": "孟子認為人人都有不忍人之心與「所欲有甚於生」之心；登山寶訓要人愛仇敵，以成為天父的兒子，又說「你們要（或：將會）完全，如同天父完全」。這裡只並列各自給出的根據，不判斷哪個對。",
 "members": [
  {
   "claim_id": "clm.m2a6.a",
   "reason_zh": "孟子：人人都有不忍人之心（以孺子將入於井為證）。",
   "quote": "所以謂人皆有不忍人之心者"
  },
  {
   "claim_id": "clm.m2a6.b",
   "reason_zh": "朱熹：天地以生物為心，人得之以為心，所以人皆有不忍人之心；四端是情，仁義禮智是性（理學框架，原文沒有這些用語）。",
   "quote": "天地以生物為心"
  },
  {
   "claim_id": "clm.m6a10.a",
   "reason_zh": "孟子：比生命更想要的那顆心，人人都有。",
   "quote": "非獨賢者有是心也，人皆有之，賢者能勿喪耳。"
  },
  {
   "claim_id": "clm.mt0543.a",
   "reason_zh": "愛仇敵是為了／以致於成為天父的兒子。",
   "quote": "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν"
  },
  {
   "claim_id": "clm.mt0548.a",
   "reason_zh": "「你們要（或：將會）完全，如同天上的父是完全的」：以天父作比較（是否為命令有爭議）。",
   "quote": "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
  }
 ]
}
```

## Member claims
```json
[
 {
  "id": "clm.m2a6.a",
  "segment_ids": [
   "mencius.2A.06"
  ],
  "tradition": "confucianism",
  "claim_type": "ideal_or_exhortation",
  "title_zh": "擴充四端",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "凡是自身有四端的人，知道把它們全都擴而充之，就會像火剛燃起、泉剛湧出。",
   "support": {
    "status": "interpretive",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。"
     }
    ],
    "note_zh": "原句句末「矣」是陳述語氣，也可讀成條件句（知擴充，則若火始然）。「應當擴充」的勸勉語氣來自 Legge 的祈使譯法（let them know to give them all their development and completion）、朱注「學者於此，反求默識而擴充之」，以及下文的後果句，不是原句字面。朱注：「知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣」；「日新又新」的引申不在原文。"
   }
  },
  "justifications": [
   {
    "statement_zh": "孺子將入於井：人人都會生出怵惕惻隱之心，而且不是為了結交孩子的父母、博取鄉黨朋友的稱譽，也不是因為厭惡那個「聲」——所以說人人都有不忍人之心。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "今人乍見孺子將入於井，皆有怵惕惻隱之心。"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "所以謂人皆有不忍人之心者"
      }
     ],
     "note_zh": "「聲」，朱注：「聲，名也」；Legge 作 the reputation of having been unmoved by such a thing（被認為無動於衷的名聲）。本筆保留原字。把這個例子歸為「思想實驗」是整理者的分類。"
    },
    "kind": "thought_experiment"
   },
   {
    "statement_zh": "人有四端，如同有四肢。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "人之有是四端也，猶其有四體也。"
      }
     ]
    },
    "kind": "analogy"
   }
  ],
  "claimed_consequences": [
   {
    "statement_zh": "能擴充四端，就足以安保四海。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "苟能充之，足以保四海"
      }
     ],
     "note_zh": "「保」，Legge 作 love and protect all within the four seas；朱注：「四海雖遠，亦吾度內，無難保者」。"
    },
    "outcome_type": "social_political",
    "direction": "if_followed"
   },
   {
    "statement_zh": "不擴充四端，就不足以侍奉父母。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "苟不充之，不足以事父母。"
      }
     ],
     "note_zh": "朱注：「不能充之，則雖事之至近而不能矣」，讀成連最切近的侍奉父母都做不到。"
    },
    "outcome_type": "relational",
    "direction": "if_violated"
   },
   {
    "statement_zh": "有四端卻自稱做不到的人，是戕害自己；說自己的君主做不到的人，是戕害君主。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。"
      }
     ],
     "note_zh": "原文「不能」沒有寫出受詞：Legge 補作 cannot develop them；朱注「自謂不能者，物欲蔽之耳」說的是自稱不能的原因。「謂其君不能者」沒有重複「有是四端」，本筆依上句承前讀。原文評價的是「自謂不能」這種自我否定，不是直接說「不擴充」的後果。"
    },
    "outcome_type": "moral_evaluation",
    "direction": "if_violated"
   }
  ],
  "scope": {
   "addressees_zh": "凡有四端於我者（四端在自己身上的人）",
   "conditions_zh": null,
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "凡有四端於我者"
     },
     {
      "segment_id": "mencius.2A.06",
      "role": "original",
      "quote": "人之有是四端也，猶其有四體也。"
     }
    ],
    "note_zh": "「於我」，朱注作「四端在我」，Legge 作 in themselves，指在自己身上，不是界定某一群人。原文又說「人之有是四端也，猶其有四體也」，所以適用對象可讀成所有人；這是整理者推論，原句沒有直說。"
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "人皆有不忍人之心。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "人皆有不忍人之心。"
      }
     ]
    },
    "kind": "anthropological"
   },
   {
    "statement_zh": "缺少惻隱、羞惡、辭讓、是非任何一心，就不是人。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。"
      }
     ],
     "note_zh": "原文四句分立，缺任何一心都「非人也」。Legge 作 is essential to man。"
    },
    "kind": "anthropological"
   },
   {
    "statement_zh": "惻隱、羞惡、辭讓、是非四心，分別是仁、義、禮、智之「端」。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "original",
       "quote": "惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。"
      }
     ],
     "note_zh": "「端」，朱注：「端，緒也」；Legge 作 principle。本筆保留原字。"
    },
    "kind": "anthropological"
   }
  ],
  "interpretation_status": "reasonable_interpretation",
  "alternatives": [
   "clm.m2a6.b"
  ],
  "known_issues_zh": [
   "候選 c3（為政者以不忍人之心行不忍人之政）是政治理想，本輪為控制範圍未收錄。",
   "分類分歧：「無四心非人也」——模型判為構成性規則，整理者判為人性前提。",
   "claim_type 標為 ideal_or_exhortation，是依章旨及 Legge 祈使譯法、朱注「學者於此，反求默識而擴充之」的讀法；原句「知皆擴而充之矣」是陳述或條件句式。是否改類屬分類體系問題，留給專案負責人。",
   "本筆是原文層讀法；勸勉讀法的來源只在 note 標出，沒有把 reading 改成集注社群，以免把不同讀者社群合併。",
   "朱注「眾人雖有不忍人之心，然物慾害之，存焉者寡」與程子「人皆有是心，惟君子為能擴而充之」都區分「人皆有」與「實際能擴充」。原文沒有這個區分，本筆不列入 exceptions。",
   "〔整理者推論〕claimed_consequences 第三項（自賊／賊其君）標 if_violated，是把「有四端而自謂不能」視為放棄擴充；原文評價的是這種自我否定，不是不擴充這個行為的後果。"
  ]
 },
 {
  "id": "clm.m2a6.b",
  "segment_ids": [
   "mencius.2A.06"
  ],
  "tradition": "confucianism",
  "claim_type": "ideal_or_exhortation",
  "title_zh": "朱熹（含所引程子、謝氏）：反求默識而擴充；四端是情、仁義禮智是性",
  "reading": {
   "basis": "interpretation",
   "interpretation_ids": [
    "int.m2a6.chengzi",
    "int.m2a6.zhuxi.qingxing",
    "int.m2a6.xieshi"
   ],
   "community": "ic-zhuxi-jizhu",
   "label_zh": "朱熹（含所引程子、謝氏）"
  },
  "principle": {
   "statement_zh": "學者應就此章所論的性情、心之體用反求默識，並加以擴充（朱熹注）；人人都有此心，只有君子能擴而充之，不能的人是自棄，但充與不充在於自己（程子）。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "commentary",
      "quote": "此章所論人之性情，心之體用，本然全具，而各有條理如此。學者於此，反求默識而擴充之"
     },
     {
      "interpretation_id": "int.m2a6.chengzi",
      "quote": "人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。"
     }
    ]
   }
  },
  "justifications": [
   {
    "statement_zh": "四端是情，仁義禮智是性；「端」是緒，從情的發用可以看見性的本然。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.m2a6.zhuxi.qingxing",
       "quote": "惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "端，緒也。因其情之發，而性之本然可得而見"
      }
     ]
    },
    "kind": "conceptual_definition"
   },
   {
    "statement_zh": "擴是推廣，充是滿；擴充就是就著在我、隨處發見的四端推廣出去，充滿其本然之量。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "擴，推廣之意。充，滿也。四端在我，隨處發見。"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "知皆即此推廣，而充滿其本然之量"
      }
     ]
    },
    "kind": "conceptual_definition"
   }
  ],
  "claimed_consequences": [
   {
    "statement_zh": "朱熹：知道就四端推廣充滿，就會日新又新，到停不下來的地步。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣。"
      }
     ]
    },
    "outcome_type": "character",
    "direction": "if_followed"
   },
   {
    "statement_zh": "朱熹：能擴充，四海雖遠也在自己度量之內，不難保。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "能由此而遂充之，則四海雖遠，亦吾度內，無難保者"
      }
     ],
     "note_zh": "孟子原文相應處：「苟能充之，足以保四海」。"
    },
    "outcome_type": "social_political",
    "direction": "if_followed"
   },
   {
    "statement_zh": "朱熹：不能擴充，連最切近的事也做不到。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "不能充之，則雖事之至近而不能矣。"
      }
     ],
     "note_zh": "孟子原文相應處：「苟不充之，不足以事父母」；朱注只說「事之至近」，沒有明說父母。"
    },
    "outcome_type": "relational",
    "direction": "if_violated"
   },
   {
    "statement_zh": "朱熹：學者反求默識而擴充，天所給予我的就可以沒有不盡。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "學者於此，反求默識而擴充之，則天之所以與我者，可以無不盡矣。"
      }
     ]
    },
    "outcome_type": "character",
    "direction": "if_followed"
   }
  ],
  "scope": {
   "addressees_zh": "學者",
   "conditions_zh": null,
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "mencius.2A.06",
      "role": "commentary",
      "quote": "學者於此，反求默識而擴充之"
     }
    ],
    "note_zh": "對象依朱注「學者於此」。孟子原文本身未指明對象。程子「惟君子為能擴而充之」說的是誰做得到，不是勸勉對象；朱注另區分眾人與聖人，見 assumptions。"
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "天地以生物為心，所生之物各得天地生物之心以為心，所以人皆有不忍人之心。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。"
      }
     ]
    },
    "kind": "metaphysical"
   },
   {
    "statement_zh": "朱熹：眾人雖有不忍人之心，但被物欲所害，存下來的少；只有聖人全體此心。自稱做不到的人，是被物欲遮蔽了。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "眾人雖有不忍人之心，然物慾害之，存焉者寡"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "惟聖人全體此心"
      },
      {
       "segment_id": "mencius.2A.06",
       "role": "commentary",
       "quote": "自謂不能者，物欲蔽之耳。"
      }
     ]
    },
    "kind": "anthropological"
   },
   {
    "statement_zh": "謝氏：人須識得真心；乍見孺子入井時的怵惕之心是真心，不思而得、不勉而中，是天理之自然；出於內交、要譽、惡其聲，就是人欲之私。",
    "support": {
     "status": "interpretive",
     "layer": "tradition_commentary",
     "evidence": [
      {
       "interpretation_id": "int.m2a6.xieshi",
       "quote": "人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。"
      },
      {
       "interpretation_id": "int.m2a6.xieshi",
       "quote": "非思而得，非勉而中，天理之自然也。"
      },
      {
       "interpretation_id": "int.m2a6.xieshi",
       "quote": "內交、要譽、惡其聲而然，即人欲之私矣。"
      }
     ]
    },
    "kind": "metaphysical"
   }
  ],
  "interpretation_status": "reasonable_interpretation",
  "alternatives": [
   "clm.m2a6.a"
  ],
  "known_issues_zh": [
   "〔整理者推論〕天地生物之心、天理人欲、性情之分屬理學框架，本章孟子原文沒有這些用語。",
   "本 claim 合併集注中朱熹自注、所引程子語、所引謝氏語三家說法，同屬集注這一詮釋社群。",
   "出處：程子，集注原文未區分程顥或程頤；謝氏，集注所引，身分本輪未考定。",
   "〔整理者推論〕對「為何不能擴充」，本 claim 並列程子「自棄」與朱注「物欲蔽之」兩種說法；集注沒有說明兩者的關係。",
   "〔整理者推論〕謝氏語是對乍見之心的定性，集注沒有說它是擴充的前提；列在 assumptions 是整理者的結構安排。"
  ]
 },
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
  "id": "clm.mt0548.a",
  "segment_ids": [
   "matthew.05.43-48"
  ],
  "tradition": "christianity",
  "claim_type": "ideal_or_exhortation",
  "title_zh": "你們要（或：將會）完全，如同天父完全",
  "reading": {
   "basis": "primary_text",
   "interpretation_ids": [],
   "community": null
  },
  "principle": {
   "statement_zh": "你們要完全（或：你們將會完全），如同你們天上的父是完全的。",
   "support": {
    "status": "contested",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "translation",
      "quote": "Therefore you shall be perfect, just as your Father in heaven is perfect."
     }
    ],
    "note_zh": "Ἔσεσθε 是未來式直陳語氣，可讀成命令（你們要），也可讀成應許或預言（你們將會）；英譯 shall be 同樣兩可。"
   }
  },
  "justifications": [
   {
    "statement_zh": "完全的比較對象是天父（「如同你們天上的父是完全的」）。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
      }
     ],
     "note_zh": "原文只用 ὡς（如同）作比較。把它當成要效法的「標準」，是命令讀法下的意思；應許讀法下只是比較。"
    },
    "kind": "imitation_of_god"
   },
   {
    "statement_zh": "第 48 節以 οὖν（所以）承接上文：第 45 節天父使日頭照惡人也照好人，降雨給義人也給不義的人；第 46 節愛那愛你們的人、第 47 節只問候你們的弟兄，稅吏、外邦人不也是這樣做嗎？",
    "support": {
     "status": "interpretive",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "Ἔσεσθε οὖν"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "βρέχει ἐπὶ δικαίους καὶ ἀδίκους"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "τί περισσὸν ποιεῖτε"
      },
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν"
      }
     ],
     "note_zh": "「只」（μόνον）只出現在第 47 節。οὖν 承接的是第 43–47 節的哪一部分，原文沒有明說，所以標 interpretive。"
    },
    "kind": "other"
   }
  ],
  "claimed_consequences": [],
  "scope": {
   "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分），即第 44 節「我告訴你們」的聽者（第 43 節為「你們聽見」）",
   "conditions_zh": null,
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἔσεσθε οὖν ὑμεῖς"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "ἐγὼ δὲ λέγω ὑμῖν"
     },
     {
      "segment_id": "matthew.05.43-48",
      "role": "original",
      "quote": "Ἠκούσατε"
     }
    ]
   }
  },
  "exceptions": [],
  "assumptions": [
   {
    "statement_zh": "天父是完全的。",
    "support": {
     "status": "explicit",
     "layer": "primary_text",
     "evidence": [
      {
       "segment_id": "matthew.05.43-48",
       "role": "original",
       "quote": "ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"
      }
     ]
    },
    "kind": "theological"
   }
  ],
  "interpretation_status": "contested",
  "alternatives": [],
  "known_issues_zh": [
   "爭議點：(1) Ἔσεσθε 是命令還是應許；(2) τέλειος 是限於愛的面向，還是一般性的完全。本輪沒有收錄相關的傳統詮釋。",
   "〔整理者推論〕第 (2) 點是依第 44–47 節語境（愛仇敵、天父不分善惡施予日頭和雨、愛那愛自己的人與稅吏無異）提出的兩種讀法；原文沒有直接說「完全」指哪一方面，本輪也沒有注疏支持任何一種。",
   "審查意見另提到 τέλειος 的詞義（道德上完美，或完整、成熟）也有爭議。本輪材料只有希臘原文和英譯 perfect，沒有詞典或注疏可據，所以沒有列為爭議點，待補資料。",
   "〔整理者推論〕claim_type（ideal_or_exhortation）與 justifications[0] 的 kind（imitation_of_god）都是依命令讀法歸類；採應許讀法時，ὡς 子句只是比較，不構成要效法的標準。claim_type 是否要改屬分類政策問題，本輪未改。"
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

### matthew.05.43-48/original
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.

### matthew.05.43-48/translation
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.

### mencius.2A.06/original
孟子曰：「人皆有不忍人之心。先王有不忍人之心，斯有不忍人之政矣。以不忍人之心，行不忍人之政，治天下可運之掌上。所以謂人皆有不忍人之心者，今人乍見孺子將入於井，皆有怵惕惻隱之心。非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。由是觀之，無惻隱之心，非人也；無羞惡之心，非人也；無辭讓之心，非人也；無是非之心，非人也。惻隱之心，仁之端也；羞惡之心，義之端也；辭讓之心，禮之端也；是非之心，智之端也。人之有是四端也，猶其有四體也。有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。苟能充之，足以保四海；苟不充之，不足以事父母。」

### mencius.2A.06/translation
Mencius said, 'All men have a mind which cannot bear to see the sufferings of others. 'The ancient kings had this commiserating mind, and they, as a matter of course, had likewise a commiserating government. When with a commiserating mind was practised a commiserating government, to rule the kingdom was as easy a matter as to make anything go round in the palm. When I say that all men have a mind which cannot bear to see the sufferings of others, my meaning may be illustrated thus: even now-a-days, if men suddenly see a child about to fall into a well, they will without exception experience a feeling of alarm and distress. They will feel so, not as a ground on which they may gain the favour of the child's parents, nor as a ground on which they may seek the praise of their neighbours and friends, nor from a dislike to the reputation of having been unmoved by such a thing. From this case we may perceive that the feeling of commiseration is essential to man, that the feeling of shame and dislike is essential to man, that the feeling of modesty and complaisance is essential to man, and that the feeling of approving and disapproving is essential to man. The feeling of commiseration is the principle of benevolence. The feeling of shame and dislike is the principle of righteousness. The feeling of modesty and complaisance is the principle of propriety. The feeling of approving and disapproving is the principle of knowledge. Men have these four principles just as they have their four limbs. When men, having these four principles, yet say of themselves that they cannot develop them, they play the thief with themselves, and he who says of his prince that he cannot develop them plays the thief with his prince. Since all men have these four principles in themselves, let them know to give them all their development and completion, and the issue will be like that of fire which has begun to burn, or that of a spring which has begun to find vent. Let them have their complete development, and they will suffice to love and protect all within the four seas. Let them be denied that development, and they will not suffice for a man to serve his parents with.'

### mencius.2A.06/commentary
天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。
言眾人雖有不忍人之心，然物慾害之，存焉者寡，故不能察識而推之政事之閒；惟聖人全體此心，隨感而應，故其所行無非不忍人之政也。
怵，音黜。內，讀為納。要，平聲。惡，去聲，下同。乍，猶忽也。怵惕，驚動貌。惻，傷之切也。隱，痛之深也。此即所謂不忍人之心也。內，結。要，求。聲，名也。言乍見之時，便有此心，隨見而發，非由此三者而然也。程子曰：「滿腔子是惻隱之心。」謝氏曰：「人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。」
惡，去聲，下同。羞，恥己之不善也。惡，憎人之不善也。辭，解使去己也。讓，推以與人也。是，知其善而以為是也。非，知其惡而以為非也。人之所以為心，不外乎是四者，故因論惻隱而悉數之。言人若無此，則不得謂之人，所以明其必有也。
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。心，統性情者也。端，緒也。因其情之發，而性之本然可得而見，猶有物在中而緒見於外也。
四體，四支，人之所必有者也。自謂不能者，物欲蔽之耳。
擴，音廓。擴，推廣之意。充，滿也。四端在我，隨處發見。知皆即此推廣，而充滿其本然之量，則其日新又新，將有不能自已者矣。能由此而遂充之，則四海雖遠，亦吾度內，無難保者；不能充之，則雖事之至近而不能矣。此章所論人之性情，心之體用，本然全具，而各有條理如此。學者於此，反求默識而擴充之，則天之所以與我者，可以無不盡矣。程子曰：「人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。」又曰：「四端不言信者，既有誠心為四端，則信在其中矣。」愚按：四端之信，猶五行之土。無定位，無成名，無專氣。而水、火、金、木，無不待是以生者。故土於四行無不在，於四時則寄王焉，其理亦猶是也。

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

### int.m2a6.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。

### int.m2a6.xieshi  (interpreter: 謝氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。

### int.m2a6.zhuxi.qingxing  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。

### int.m6a10.zhuxi.benxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
本心，謂羞惡之心。

### int.m6a10.zhuxi.liangxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心


## Findings from the first phase-2 content review (against the PREVIOUS version)
```json
[
 {
  "reviewer": "opus",
  "where": "title_zh「效法神」、question_zh「在神的樣子裡」",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "馬太 5:43-48 原文只說「父」（πατήρ），clm.mt0543.a 的 note 明說「本段沒有出現『神』一詞」。「神的樣子」在中文基督教語境容易讓人想到「按著神的形像」造人（imago Dei）。那是關於人被造本性的教義，本段經文沒有講；本段講的是在行為上像天父（日頭照好人也照惡人）。此外，「效法」只是 clm.mt0548.a 命令讀法下的意思。那筆的 justifications note 寫明：「應許讀法下只是比較」。",
  "suggested_fix_zh": "改成貼近原文的用詞，例如標題作「道德從哪裡來：人心本有，還是像天父那樣」，問題作「……根據在人本有的心裡，還是在天父的作為裡？」。不要用「神的樣子／形像」。若保留「效法」，要註明這是命令讀法。"
 },
 {
  "reviewer": "opus",
  "where": "description_zh「登山寶訓以天父為標準，要人愛仇敵、要完全」",
  "problem_type": "readings_merged",
  "severity": "medium",
  "explanation_zh": "clm.mt0548.a 的 interpretation_status 是 contested。Ἔσεσθε 可讀成命令「你們要」，也可讀成應許「你們將會」；「以天父為標準」也只在命令讀法下成立。description 只寫了命令讀法，把有爭議的一種讀法當成經文本身的意思。",
  "suggested_fix_zh": "改成例如「登山寶訓要人愛仇敵，以成為天父的兒子；又說『你們要（或：將會）完全，如同天父完全』」，把兩種讀法都留著，並刪掉「以天父為標準」。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0548.a].reason_zh「要完全，如同天父完全。」",
  "problem_type": "readings_merged",
  "severity": "medium",
  "explanation_zh": "這筆 claim 的標題和 principle 都並列「要（或：將會）」，support.status 是 contested。reason_zh 只寫「要完全」，等於替使用者選了命令讀法，原文層的兩種讀法沒有交代。",
  "suggested_fix_zh": "改成「你們要（或：將會）完全，如同天上的父是完全的；以天父作比較的對象。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.m2a6.a].reason_zh「應擴充四端」",
  "problem_type": "inference_as_original",
  "severity": "medium",
  "explanation_zh": "這筆 claim 的 note 和 known_issues 都說，原句「知皆擴而充之矣」是陳述或條件句。「應當擴充」的勸勉語氣來自 Legge 的祈使譯法和朱注「學者於此，反求默識而擴充之」，不在原句字面上。reason_zh 卻用「孟子：……應擴充四端」，把譯注層的語氣歸給孟子原文。",
  "suggested_fix_zh": "改成「孟子：人人都有不忍人之心；人有四端，如同有四肢。」若要提擴充，寫成「知道擴充四端，就像火剛燃起、泉剛湧出」，或註明勸勉讀法出自 Legge 與朱注。"
 },
 {
  "reviewer": "opus",
  "where": "question_zh「我們為什麼會、也為什麼應該向善？……還是……？」與 title 的「人性……還是效法神」",
  "problem_type": "overclaim",
  "severity": "low",
  "explanation_zh": "「A 還是 B」的句式暗示兩方在回答同一個問題、互為替代。但馬太這段只說愛仇敵是為了／以致於成為天父的兒子，以及要（或將會）完全如同天父；它沒有談人「為什麼會」向善，也沒有否定人性根據。題目宣稱「只並列」，問句結構卻把兩邊設成對立選項。此外，朱熹在 clm.m2a6.b 的前提裡，把不忍人之心推源到「天地以生物為心」，也打破了「人性 vs. 神」的二分。",
  "suggested_fix_zh": "把問句改成並列、不設對立，例如「向善的根據是什麼？各傳統指向哪裡：人本有的心，還是天父的作為？」，並在 description 提一句：這兩個傳統回答的是問題的不同面向。"
 },
 {
  "reviewer": "opus",
  "where": "title_zh「人性」",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "孟子 2A6、6A10 原文只說「心」「四端」「是心」，沒有用「性」字。把四端歸為「情」、把仁義禮智歸為「性」，是朱熹的說法（int.m2a6.zhuxi.qingxing）。用「人性」概括孟子原文的根據，混入了注疏層的框架；「本心」在 6A10 原文也沒有界定，「本心＝羞惡之心」是朱注。",
  "suggested_fix_zh": "改成「人心本有」或「人皆有之的心」，或者在 description 註明「人性」是概括用語，「性情之分」出自朱注。"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.m2a6.b].quote 與 reason_zh",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "reason_zh 和 quote 用的是「四端是情，仁義禮智是性」。這是概念定義，只間接回答「道德從哪裡來」。同一筆 claim 的 assumptions 裡，「天地以生物為心……所以人皆有不忍人之心也」才是朱注直接說明此心來源的句子，更能顯示這筆 claim 回答了題目問題。另外，reason_zh 只標「朱熹」，claim 本身合併了程子、謝氏。",
  "suggested_fix_zh": "quote 改用「天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。」reason_zh 改成「朱熹集注：人得天地生物之心為心，所以人人都有不忍人之心；四端是情，仁義禮智是性。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.mt0543.a].quote",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "ὅπως 子句說的是愛仇敵的目的或結果，也就是成為天父的兒子。題目問的是「根據在天父的作為裡」，經文裡直接對應這一點的是第 45 節 ὅτι 句（天父使日頭照惡人也照好人），claim 自己的 justifications[0] 也把它歸為 imitation_of_god。只引 ὅπως 子句，不足以顯示「以天父作為為根據」這一面。",
  "suggested_fix_zh": "quote 加上或改用「ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς」。reason_zh 補一句：「理由是天父使日頭照惡人也照好人（這個 ὅτι 句承接哪一句，原文沒有說定）。」"
 },
 {
  "reviewer": "opus",
  "where": "members[clm.m2a6.a].quote「所以謂人皆有不忍人之心者」",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "這個片段是不完整的引導語（「之所以說人人都有不忍人之心」），單獨看不出主張內容。同一筆 claim 的證據裡有更完整的句子：「人皆有不忍人之心。」和「人之有是四端也，猶其有四體也。」",
  "suggested_fix_zh": "quote 改用「人之有是四端也，猶其有四體也。」或「人皆有不忍人之心。」"
 },
 {
  "reviewer": "opus",
  "where": "concept_category_zh [\"自我修養\"]",
  "problem_type": "other",
  "severity": "low",
  "explanation_zh": "題目問的是道德的根據或來源，屬於人性論或道德根據的層次。「自我修養」只對得上孟子的擴充四端，對不上馬太以天父作為（或比較對象）為根據的那一面，也對不上題目的核心問題。",
  "suggested_fix_zh": "如果分類體系裡有「人性論」「道德根據」或「宗教與道德」之類的類別，就改用或加上；只能用現有類別的話，至少不要只標「自我修養」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0548.a].reason_zh；description_zh「以天父為標準，要人愛仇敵、要完全」",
  "problem_type": "overclaim",
  "severity": "medium",
  "explanation_zh": "clm.mt0548.a 的 support 與 interpretation_status 都是 contested。Ἔσεσθε 可讀成命令，也可讀成應許，英譯 shall be 同樣兩可。claim 自己也說，只有命令讀法下 ὡς 才是「要效法的標準」，應許讀法下只是比較。成員的 reason_zh 只寫「要完全，如同天父完全」，description 也寫「以天父為標準」「要完全」，兩處都只採命令讀法，沒有保留爭議。這樣一來，這一筆看起來像是「以神為道德根據」的直接證據，但原文層只能支持「天父被拿來作比較對象」。",
  "suggested_fix_zh": "reason_zh 改成「以天父的完全作比較：『你們要（或：將會）完全，如同天父完全』；Ἔσεσθε 是命令或應許有爭議」。description 把「以天父為標準」改為「以天父作比較對象（是否為命令有爭議）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.m2a6.a].reason_zh 與 quote",
  "problem_type": "unsupported_inference",
  "severity": "medium",
  "explanation_zh": "reason_zh 寫「孟子：人人都有不忍人之心，應擴充四端」。quote「所以謂人皆有不忍人之心者」只能支持前半「人人都有」。「應擴充」這個勸勉語氣，claim 的 note_zh 已說明來自 Legge 的祈使譯法、朱注與下文後果句，原句「知皆擴而充之矣」是陳述或條件句，不是字面。known_issues 也說 claim_type 的歸類只是整理者的讀法。把「應擴充」記在孟子名下、又配上沒有顯示這一點的 quote，會把譯文與注疏的語氣當成原文。",
  "suggested_fix_zh": "reason_zh 只寫 quote 能支持的內容：「孟子：人人都有不忍人之心（以孺子入井為證）」。擴充的部分另標「原句為陳述／條件句，勸勉語氣來自譯文與注」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.m2a6.b].quote 與 reason_zh",
  "problem_type": "false_concept_alignment",
  "severity": "medium",
  "explanation_zh": "這一筆的 quote 只有「惻隱、羞惡、辭讓、是非，情也。」，reason_zh 只是複述「四端是情，仁義禮智是性」。這個斷句只在分類（情與性），沒有顯示道德的根據在哪裡。要說明道德根據在性，至少需要「因其情之發，而性之本然可得而見」。這個 claim 真正談到根源的是 assumptions 裡的「天地以生物為心……所以人皆有不忍人之心」，但成員沒有用它。照現在的 quote，讀者看不出它為什麼回答「為什麼會、為什麼應該向善」。另外，2A.06 原文沒有「性」字，標題的「人性」其實只由朱注的理學框架提供，標題沒有讓讀者看出這一層。",
  "suggested_fix_zh": "換成直接顯示根據的片段，例如「因其情之發，而性之本然可得而見」，或「天地以生物為心……所以人皆有不忍人之心也」。reason_zh 補一句：「朱熹把四端之情視為性的外顯，並以天地生物之心說明人為何有此心（理學框架，原文無此用語）」。"
 },
 {
  "reviewer": "sonnet",
  "where": "members[clm.mt0543.a].quote 與標題「效法神」",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "quote「ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν」顯示的是愛仇敵的目的或結果（成為天父的兒子），不是效法天父的樣子。claim 自己把這件事標為 supernatural_status 的後果，並說 ὅπως 是目的還是結果「不作取捨」。「效法神」這層意思要靠 justifications[0]，那一項標 interpretive，還要連到第 48 節才成立。這一筆又沒有說明「成為兒子」是愛仇敵的前提或根據，還是它的結果。放在「根據在神」這一邊，是比 reason_zh 所寫更強的歸類。",
  "suggested_fix_zh": "reason_zh 補明：「quote 只顯示目的／結果是成為天父之子；是否構成『效法天父』的根據，要連第 45、48 節，且為整理者的歸類」。"
 },
 {
  "reviewer": "sonnet",
  "where": "title_zh、question_zh",
  "problem_type": "misleading_wording",
  "severity": "low",
  "explanation_zh": "標題問「道德從哪裡來」，question 又設成「人的本性裡，還是神的樣子裡」的二選一。馬太 5:43–48 沒有說道德從神而來。它給的是動機（成為天父之子）和比較對象（如同天父），而且這一段原文沒有出現「神」字，只有「父」，claim 的 note 也指出了這點。二選一的「還是」還會讓讀者以為兩邊是互斥的對手。但成員之一朱注就以「天地以生物為心」說明人性的來源，人性和天並不互斥。description 說「只並列」，仍擋不住標題與 question 的框架效果。",
  "suggested_fix_zh": "把 question 改成較中性的說法，例如「向善的根據或理由是什麼？不同文本分別指向人心、性，或天父的榜樣」。去掉互斥的「還是」，並在 description 註明馬太段落談的是動機與比較對象，不是起源。"
 },
 {
  "reviewer": "sonnet",
  "where": "description_zh",
  "problem_type": "layer_confusion",
  "severity": "low",
  "explanation_zh": "description 只提孟子的四端與「所欲有甚於生」，以及登山寶訓。成員裡有一筆是朱熹集注層的 clm.m2a6.b，它帶有理學框架，朱注也加進了原文沒有的「性、情」「天地生物之心」，而 description 沒有提到。讀者從 description 會以為五筆都是原文層主張。",
  "suggested_fix_zh": "在 description 補一句：「其中一筆為朱熹集注（含所引程子、謝氏）的讀法，屬注疏層，不是孟子原文」。"
 }
]
```
