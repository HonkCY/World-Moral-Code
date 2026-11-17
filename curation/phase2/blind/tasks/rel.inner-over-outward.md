# Blind comparison task: rel.inner-over-outward

Comparison question as originally posed by the curator (it may itself be badly posed): 「孝不止於能養，必須有敬」與「行善不要為了給人看」有什麼關係？

## Definitions you must apply
## 2. 模型：先回答幾個獨立的問題，再推導摘要標籤

每筆已評估的比較，分別回答下面五個維度。每個維度都要寫依據（`basis_zh`），能引文時附逐字引文。

### 2.1 可比性 `comparability`：兩筆主張在回答同一個問題嗎？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same_question` 同一問題 | 兩筆主張的規範原則都直接回答同一個可以寫成一句話的倫理問題（寫在 `shared_question_zh`），而且這個問題能在兩邊的原則或其明示的範圍中找到文字依據 | 問題只能在比兩邊都抽象的層次上才成立 |
| `related_question` 相關問題 | 兩邊回答的問題不同，但有一方的問題明確包含或預設另一方的問題（例如「該怎樣回應冒犯者」與「誡命約束的是心還是行為」） | 關聯只來自整理者另加的抽象主題 |
| `thematic_only` 只有主題相近 | 兩邊屬於同一個寬主題（例如「內在與外在」），但這個主題是整理者的抽象，任何一方的原則都沒有回答另一方的問題 | — |
| `unrelated` 無關 | 找不到共同的問題或主題 | — |
| `undetermined` 無法判定 | 現有原文或摘錄不足以判斷兩邊在回答什麼問題（例如摘錄太短、概念未對齊） | 只是還沒評估（那是 `not_assessed`） |

只有 `same_question` 和 `related_question` 會繼續評估下面的維度；其餘維度填 `not_applicable`。

### 2.2 規範內容重疊 `normative_overlap`

比較的是「要求什麼」：行為或態度、對象、條件、強度。理由不算在這裡。

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `same` 相同 | 行為或態度、對象、條件、強度都相同，只是措辭不同 | 任何一項有實質差異 |
| `partial` 部分 | 有一個可以明說的共同規範內容（寫在 `shared_content`，雙方各有引文），但在範圍、條件、強度或形式上不同 | 共同點只在字面相似、或只在整理者的抽象層次 |
| `none` 沒有 | 雙方的規範內容沒有交集 | — |
| `undetermined` | 需要的概念對齊或讀法無法確定 | — |

### 2.3 相容性 `compatibility`：在同樣的條件下，能不能同時遵行？

| 值 | 必要條件 | 排除條件 |
|---|---|---|
| `compatible` 相容 | 在至少一組合理讀法下，雙方的要求可以在同一情境同時遵行，而且沒有一方否定另一方的要求 | 只是「沒看到衝突」而沒有實際檢查共同情境 |
| `tension` 張力 | 在同一個問題上拉往不同方向：至少一組合理讀法下，遵行一方會使另一方難以遵行或被一方明確否定的做法正是另一方的要求；但不是在所有讀法下都衝突 | — |
| `contradiction` 矛盾 | 在相同條件下，一方要求的正是另一方禁止的，而且在所有合理讀法下都如此 | 只有部分讀法下衝突（那是張力） |
| `undetermined` | 無法建構可檢查的共同情境，或關鍵內容未說明 | — |

### 2.4 互補 `complementarity`：是否有正面證據顯示兩者互相補足？

| 值 | 必要條件 |
|---|---|
| `supported` 有正面證據 | 同時滿足：(1) 可比性是 `same_question` 或 `related_question`；(2) 相容性是 `compatible`；(3) 雙方處理這個問題的不同面向，而且能指出每一方說了什麼、對方沒說的（寫在 `differences`，有引文）；(4) 兩者合起來不需要改寫任何一方就說得通 |
| `not_supported` | 檢查過，上述條件至少一項不成立 |
| `undetermined` | 條件 (3) 或 (4) 無法確認 |

**排除：** 「兩者相容、沒有衝突」本身不足以成立互補。

### 2.5 理由關係 `justification_relation`

`same`（理由相同）／`partly_shared`（部分相同）／`different`（不同）／`undetermined`。理由不同、規範相近，是最常見也最有意思的情況，必須單獨呈現，不併入重疊程度。

### 2.6 依賴性 `dependence`

- `interpretation_dependent`：換用另一個合理讀法，結論是否改變。若為真，要在 `interpretive_variation` 說明是哪個讀法、會怎樣改變。
- `context_dependent`：結論是否只在特定情境、對象下成立。

## 3. 摘要標籤（由維度推導，不另外判斷）

摘要標籤只是讓人快速瀏覽，由 `cekb/relations.py` 的 `derive_label()` 依下列順序推導；資料中記錄的標籤必須與推導結果一致（驗證器會檢查）。

| 順序 | 條件 | 標籤 |
|---|---|---|
| 0 | 尚未評估 | `not_assessed` 尚未評估 |
| 1 | 可比性 `undetermined` | `insufficient_evidence` 證據不足，無法判定 |
| 2 | 可比性 `unrelated` | `not_comparable` 無法形成有意義的比較 |
| 3 | 可比性 `thematic_only` | `thematic_only` 只有主題相近 |
| 4 | 相容性 `contradiction` | `contradiction` 矛盾 |
| 5 | 相容性 `tension` | `tension` 張力（若同時有部分重疊，會在維度中顯示） |
| 6 | 重疊 `same` 且相容 | `equivalent` 真正等價 |
| 7 | 重疊 `partial` 且相容性不是張力或矛盾 | `partial_overlap` 部分重疊 |
| 8 | 重疊 `none`、相容、互補 `supported` | `complementary` 互補 |
| 9 | 其他情況 | `insufficient_evidence` 證據不足，無法判定 |

第 9 條是關鍵：相容、沒有重疊、但沒有互補的正面證據，結果是「證據不足」，不是「互補」。

## 4. 有爭議時

如果合理的維度判斷不只一種（例如重疊是 `partial` 還是 `none`，取決於如何讀馬太 5:10 的祝福），不強選一個：

- `summary.status` 設為 `contested`，`summary.label` 為 `null`；
- `summary.candidates` 列出每個候選標籤、會導出它的維度判斷、依據、以及誰提出（整理者、盲評、修訂代理）。
- 有爭議的維度本身也要標成 `contested`，並列出各候選值。

`provisional`（暫定）表示整理者有判斷，但已知有反對意見或證據薄弱；`settled` 表示目前沒有已知的合理反對意見——它仍然只是 AI 整理的結果，不等於人工確認。

**盲評的多數意見不是正確答案。** 盲評結果記錄在 `independent_check`，作為候選標籤的來源之一；改判必須來自維度定義與證據，而不是為了提高一致率。

## Claim A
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
}
```

## Claim B
```json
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
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.07/original
子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」

### analects.02.07/translation
Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

### analects.02.07/commentary
養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。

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
