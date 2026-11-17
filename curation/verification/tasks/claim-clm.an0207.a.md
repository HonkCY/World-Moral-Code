# Claim to audit: clm.an0207.a

## The claim (as recorded by a curator)
```json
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
  "statement_zh": "孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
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
   ]
  }
 },
 "justifications": [
  {
   "statement_zh": "犬馬的比喻：連犬馬也有「養」，所以光是能養不足以構成孝。比喻的方向有兩種讀法（見下兩條）。",
   "support": {
    "status": "contested",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "至於犬馬，皆能有養"
     }
    ],
    "note_zh": "「養」的主詞是犬馬（犬馬養人）還是人（人養犬馬），原文沒有決定。"
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.zhuxi",
      "quote": "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "讀法乙（包咸第一說；Legge 英譯同方向）：犬守禦、馬代勞，都是在「養人」；子女只供養而不敬，和犬馬沒有分別。",
   "support": {
    "status": "contested",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0207.baoxian",
      "quote": "犬以守禦馬以代勞皆養人者"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "analects.02.07",
      "role": "original",
      "quote": "不敬，何以別乎？"
     }
    ]
   },
   "kind": "rhetorical_question"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "子游所問；對象是父母（由「孝」與注疏可知，原文未寫出）",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0207.hushi",
     "quote": "聖人直恐其愛踰於敬，故以是深警發之也。"
    }
   ],
   "note_zh": "胡氏認為這是針對子游「愛踰於敬」的警示，未必是對所有人的普遍要求。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "known_issues_zh": [
  "邢昺疏明說此譬「其說有二」（int.an0207.xingbing）；兩說結論相同（孝必須敬），只是理由的結構不同。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text; `<segment>/translation` = translation; `<segment>/zhuxi-commentary` = Zhu Xi's commentary printed with the edition; `int.*` = verbatim commentary excerpts.

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/zhuxi-commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### int.an0207.baoxian
犬以守禦馬以代勞皆養人者一曰人之所養乃至於犬馬不敬則無以别

### int.an0207.xingbing
此爲不敬之人作譬也其說有二

### int.an0207.hushi (胡氏（集注所引；身分本輪未考定）)
聖人直恐其愛踰於敬，故以是深警發之也。

### int.an0207.zhuxi (朱熹（1130–1200）)
犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。

