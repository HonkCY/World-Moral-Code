# Blind comparison task: rel.righteousness-over-life

Comparison question as originally posed by the curator (it may itself be badly posed): 「舍生取義」與「為義受逼迫的人有福」是同一種立場嗎？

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
