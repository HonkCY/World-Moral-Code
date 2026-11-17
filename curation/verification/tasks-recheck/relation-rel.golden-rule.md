# Re-check of comparison: rel.golden-rule

## The comparison record (curator's assessment + blind-check summary)
```json
{
 "id": "rel.golden-rule",
 "a": "clm.an1523.a",
 "b": "clm.mt0712.a",
 "question_zh": "「己所不欲，勿施於人」與「你們願意人怎樣待你們，也要怎樣待人」是同一條規範嗎？",
 "assessment": {
  "type": "partial_overlap",
  "rationale_zh": "兩者共享同一個核心結構：以「自己希望／不希望被怎樣對待」作為對待他人的標準。但方向不同：論語是消極的禁止（不要做自己不願受的事），馬太是積極的要求（要做自己希望別人做的事）。積極版要求的行為範圍比消極版大，所以不算真正等價。理由的層次也不同：論語原文只說它可「終身行之」，「推己及物」是朱熹的詮釋；馬太原文說「這就是律法和先知」——是總綱、等同還是訴諸權威，屬詮釋。",
  "evidence": [
   {
    "segment_id": "analects.15.23",
    "role": "original",
    "quote": "己所不欲，勿施於人。"
   },
   {
    "segment_id": "matthew.07.12",
    "role": "original",
    "quote": "οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
   },
   {
    "segment_id": "matthew.07.12",
    "role": "original",
    "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
   }
  ],
  "dimensions": [
   {
    "dimension_zh": "核心結構",
    "verdict_zh": "相同：以自我期望為對待他人的標準"
   },
   {
    "dimension_zh": "規範方向",
    "verdict_zh": "不同：禁止（消極）vs 要求（積極）"
   },
   {
    "dimension_zh": "適用對象",
    "verdict_zh": "相近：兩者都以「人」泛稱"
   },
   {
    "dimension_zh": "原文給的地位",
    "verdict_zh": "不同：可終身行之的「一言」vs「這就是律法和先知」"
   }
  ],
  "interpretation_dependent": true,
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
    "assessor": "claude-opus-5-5 (session default)",
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-opus-5-5 (session default)",
    "type": "partial_overlap",
    "confidence": "high"
   },
   {
    "assessor": "claude-sonnet-5-5",
    "type": "partial_overlap",
    "confidence": "high"
   }
  ],
  "verdict_type": "partial_overlap",
  "agreement_with_assessment": "3/3",
  "summary_zh": "盲評 3 位：partial_overlap×3；與整理者判斷一致 3/3",
  "note_zh": null
 }
}
```

## Claim A
```json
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
  "statement_zh": "子貢問有沒有一句話可以終身奉行；孔子答：大概是「恕」吧！自己不想要的，不要加在別人身上。",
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
    }
   ],
   "note_zh": "「其恕乎」帶推度語氣（Legge 譯為反問 Is not reciprocity such a word?）。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子貢（問者）；規範措辭泛指行為者，未限定身分；行為的對象是「人」（他人）",
  "conditions_zh": "終身",
  "support": {
   "status": "interpretive",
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
   "note_zh": "「終身」是原文明說的；「適用於任何人」是由措辭未限定身分推出的。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an1523.b"
 ],
 "known_issues_zh": [],
 "_file": "data/claims/analects.json"
}
```

## Claim B
```json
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
 ],
 "_file": "data/claims/matthew.json"
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.15.23/original
子貢問曰：「有一言而可以終身行之者乎？」子曰：「其恕乎！己所不欲，勿施於人。」

### analects.15.23/translation
Chapter XXIII. Tsze-kung asked, saying, "Is there one word which may serve as a rule of practice for all one's life?" The Master said, "Is not reciprocity such a word? What you do not want done to yourself, do not do to others."

### analects.15.23/commentary
推己及物，其施不窮，故可以終身行之。尹氏曰：「學貴於知要。子貢之問，可謂知要矣。孔子告以求仁之方也。推而極之，雖聖人之無我，不出乎此。終身行之，不亦宜乎？」

### matthew.07.12/original
[12] Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς· οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται.

### matthew.07.12/translation
[12] Therefore whatever you desire for men to do to you, you shall also do to them; for this is the law and the prophets.

### int.an1523.yinshi  (interpreter: 尹氏（集注所引；一般認為是尹焞，本輪未考定）; community: ic-zhuxi-jizhu; location: analects.15.23)
孔子告以求仁之方也。

### int.an1523.zhuxi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.15.23)
推己及物，其施不窮，故可以終身行之。
