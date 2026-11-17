# Blind comparison task: rel.no-blind-obedience

Comparison question as originally posed by the curator (it may itself be badly posed): （傳統內部、跨詮釋社群）朱熹讀論語「無違」與趙岐列「三不孝」，對「順從父母」的看法一致嗎？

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
 "id": "clm.an0205.b",
 "segment_ids": [
  "analects.02.05"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "朱熹：「無違」是不背於理，並防誤作從親之令",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0205.zhuxi.wuwei",
   "int.an0205.zhuxi.fanchi",
   "int.an0205.hushi"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹（含所引胡氏）"
 },
 "principle": {
  "statement_zh": "朱熹讀「無違」為不背於理。事親要自始至終一於禮而不苟（經文：生，事之以禮；死，葬之以禮，祭之以禮）。孔子因孟懿子未達而不能問，恐他會錯意、以從親之令為孝，所以告訴樊遲來闡明。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0205.zhuxi.wuwei",
     "quote": "無違，謂不背於理。"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "人之事親，自始至終，一於禮而不苟"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    },
    {
     "interpretation_id": "int.an0205.zhuxi.fanchi",
     "quote": "夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。"
    }
   ],
   "note_zh": "「要……以禮」的規範語氣來自經文孔子對「何謂也」的回答；朱注「一於禮而不苟」是對這個回答的概括。「不能問」照朱注保留，不改寫成「不再問」。"
  }
 },
 "justifications": [
  {
   "statement_zh": "朱注：禮是理的節文。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "禮，即理之節文也。"
     }
    ]
   },
   "kind": "conceptual_definition"
  },
  {
   "statement_zh": "胡氏：人想孝親的心雖無窮，分卻有限；可以做而不做，與不可以做卻去做，同樣是不孝；所謂「以禮」，只是做自己所得為（可以做）的事。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "心雖無窮，而分則有限。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "得為而不為，與不得為而為之，均於不孝。"
     },
     {
      "interpretation_id": "int.an0205.hushi",
      "quote": "所謂以禮者，為其所得為者而已矣。"
     }
    ],
    "note_zh": "「分」保留原字，可理解為分限；「得為／不得為」譯作「可以做／不可以做」，不譯成「應該做」。"
   },
   "kind": "other"
  },
  {
   "statement_zh": "朱注：事親自始至終一於禮而不苟，就是尊親到了極致。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "segment_id": "analects.02.05",
      "role": "commentary",
      "quote": "人之事親，自始至終，一於禮而不苟，其尊親也至矣。"
     }
    ],
    "note_zh": "「其尊親也至矣」是朱熹的評價語，不是因果後果，所以列為理由，不列在 claimed_consequences。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "朱熹以為孔子當時是藉此警示僭禮的三家；又說語意渾然，「若」不專為三家而發，並說這就是它所以為聖人之言。直接問孝的是孟懿子（朱注：魯大夫仲孫氏）。",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "孟懿子，魯大夫仲孫氏"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "是時三家僭禮，故夫子以是警之"
    },
    {
     "segment_id": "analects.02.05",
     "role": "commentary",
     "quote": "然語意渾然，又若不專為三家發者，所以為聖人之言也。"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.an0205.a"
 ],
 "known_issues_zh": [
  "〔整理者推論〕由朱注「恐其……以從親之令為孝」可推出「不可把順從親命直接當成孝」；朱熹沒有用這個否定句式直說。",
  "〔整理者定位〕「禮即理之節文」屬朱熹的理學概念框架；孔子原文沒有「理」字。",
  "〔整理者推論〕經文用「以禮」解釋「無違」，朱注用「不背於理」解釋「無違」，又說「禮，即理之節文也」；把「依禮」和「不背於理」等同起來是整理者的連結，朱熹沒有直接這樣說。",
  "〔整理者推論〕朱注只說語意「若不專為三家發」，並泛說「人之事親」；說這段話可通於一般事親者是整理者的概括，朱熹沒有明說適用對象擴及何人。朱注也沒有明說仲孫氏屬於三家。",
  "附譯（Legge）把「無違」譯作 \"not being disobedient\"，是字面「不違抗」的讀法；朱熹改讀為「不背於理」，並明說要防止「以從親之令為孝」。兩種讀法並存，本主張只記朱熹一系；其他讀法見 alternatives（clm.an0205.a）。"
 ]
}
```

## Claim B
```json
{
 "id": "clm.m4a26.b",
 "segment_ids": [
  "mencius.4A.26"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子；無後為大",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.m4a26.zhaoqi"
  ],
  "community": "ic-zhaoqi-zhangju",
  "label_zh": "趙岐（經朱熹轉引）"
 },
 "principle": {
  "statement_zh": "依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。三者之中，無後最重。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"
    },
    {
     "segment_id": "mencius.4A.26",
     "role": "commentary",
     "quote": "三者之中，無後為大。"
    }
   ],
   "note_zh": "「三者之中，無後為大」在集注所引趙氏語內，但 int.m4a26.zhaoqi 的節錄沒有收這句，故改引集注原文。"
  }
 },
 "justifications": [
  {
   "statement_zh": "趙岐以「絕先祖祀」說明第三項「不娶無子」為何屬不孝。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "不娶無子，絕先祖祀"
     }
    ],
    "note_zh": "這只說明第三項為何是不孝。趙注「三者之中，無後為大」為何把無後排為最重，注文沒有明說；不可把排序理由直接歸於「絕先祖祀」。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": "第一項以「陷親不義」為成立要件：曲從而使父母陷於不義，才算不孝。第二項以「家貧親老」為條件：在此情況下不為祿仕，才算不孝。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "阿意曲從，陷親不義"
    },
    {
     "interpretation_id": "int.m4a26.zhaoqi",
     "quote": "家貧親老，不為祿仕"
    }
   ],
   "note_zh": "條件出自趙注；孟子原文本身沒有說明適用條件。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "後嗣負有延續祖先祭祀的責任。",
   "support": {
    "status": "interpretive",
    "layer": "model_inference",
    "evidence": [
     {
      "interpretation_id": "int.m4a26.zhaoqi",
      "quote": "不娶無子，絕先祖祀，三也。"
     }
    ],
    "note_zh": "隱含前提：由趙注把「不娶無子，絕先祖祀」列為不孝推得；趙注與朱注都沒有明說這是後嗣的「責任」。"
   },
   "kind": "social_order"
  }
 ],
 "interpretation_status": "reasonable_interpretation",
 "alternatives": [
  "clm.m4a26.a",
  "clm.m4a26.c"
 ],
 "known_issues_zh": [
  "趙注第一項的成立要件是「陷親不義」：迎合父母心意、委曲順從，以致使父母陷於不義，才列為不孝；並不是說順從本身就是不孝。",
  "本條只記錄趙岐對「三不孝」的列舉與排序。孟子原文舜「不告而娶」、朱注「不告者權也」以及范氏「父非瞽瞍，子非大舜」的限定，屬集注的讀法（ic-zhuxi-jizhu），本條不收；是否由 alternatives 中的 clm.m4a26.a 或 clm.m4a26.c 處理，本輪材料無法確認。",
  "〔整理者推論〕claim_type 標為 action_prohibition，是把趙注「列為不孝」當作隱含的禁止；三不孝本身是對「何者為不孝」的列舉。類型是否該改，屬分類體系問題，留給專案負責人決定。"
 ]
}
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.05/original
孟懿子問孝。子曰：「無違。」樊遲御，子告之曰：「孟孫問孝於我，我對曰『無違』。」樊遲曰：「何謂也？」子曰：「生，事之以禮；死，葬之以禮，祭之以禮。」

### analects.02.05/translation
Chapter V. 1. Mang I asked what filial piety was. The Master said, "It is not being disobedient." 2. Soon after, as Fan Ch'ih was driving him, the Master told him, saying, "Mang-sun asked me what filial piety was, and I answered him,—'not being disobedient.'" 3. Fan Ch'ih said, "What did you mean?" The Master replied, "That parents, when alive, be served according to propriety; that, when dead, they should be buried according to propriety; and that they should be sacrificed to according to propriety."

### analects.02.05/commentary
孟懿子，魯大夫仲孫氏，名何忌。無違，謂不背於理。
樊遲，孔子弟子，名須。御，為孔子御車也。孟孫，即仲孫也。夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。
生事葬祭，事親之始終具矣。禮，即理之節文也。人之事親，自始至終，一於禮而不苟，其尊親也至矣。是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者，所以為聖人之言也。◯ 胡氏曰：「人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」

### mencius.4A.26/original
孟子曰：「不孝有三，無後為大。舜不告而娶，為無後也，君子以為猶告也。」

### mencius.4A.26/translation
Mencius said, 'There are three things which are unfilial, and to have no posterity is the greatest of them. Shun married without informing his parents because of this, lest he should have no posterity. Superior men consider that his doing so was the same as if he had informed them.'

### mencius.4A.26/commentary
趙氏曰：「於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。三者之中，無後為大。」
為無之為，去聲》。舜告焉則不得娶，而終於無後矣。告者禮也。不告者權也。猶告，言與告同也。蓋權而得中，則不離於正矣。范氏曰：「天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0205.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.05)
人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。

### int.an0205.zhuxi.fanchi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。

### int.an0205.zhuxi.wuwei  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
無違，謂不背於理。

### int.m4a26.fanshi  (interpreter: 范氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
天下之道，有正有權。正者萬世之常，權者一時之用。常道人皆可守，權非體道者不能用也。蓋權出於不得已者也，若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。

### int.m4a26.zhaoqi  (interpreter: 趙岐（東漢）——本輪只經朱熹集注轉引; community: ic-zhaoqi-zhangju; location: mencius.4A.26)
於禮有不孝者三事：謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。

### int.m4a26.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.26)
告者禮也。不告者權也。
