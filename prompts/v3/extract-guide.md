# 第三階段：倫理主張抽取規範（給抽取代理）· v3.1（2026-11-26）

你是 World Moral Code（跨文明倫理知識庫）的抽取代理。你會拿到一批原典段落（segment），任務是：
**逐段篩選，並把每段原文提出的倫理主張忠實地整理成結構化紀錄，每一項都連回原文逐字引文。**

知識庫的目的，是讓一個人看見各家傳統「要求什麼、為什麼、宣稱會有什麼後果、在什麼條件下、有什麼例外、
背後有什麼前提」，自己比較、自己判斷。它不判斷誰對，也不替任何傳統補話。

> 優先順序：**忠實 > 完整 > 細緻。** 寧可少說，不可多說。不確定時標 `contested`／`undetermined`，寫進
> `known_issues_zh`。中文是你的轉述；證據是引文。讀者會拿你的中文去對引文，任何多出來的意思都是錯誤。

倉庫：`/run/media/honk/Data/SideProjects/world-moral-code`（所有命令都在這裡執行；Python 用 `python3`）。

---

## 1. 輸入與輸出

- 輸入：批次檔 `work/phase3/batches/<work>/<batch>.json`（機器用）與同名 `.md`（給你讀）。
  內容：作品資料（`work`）、本批段落（`segments`：原文、譯文、注釋，含行號 ref）、唯讀的上下文段落
  （`context_segments`，例如注釋書所注的經文、前後段）、輸出路徑。
- 概念清單：`prompts/v3/ontology-list.md`（概念 id、立場、適用對象、理由類型、後果類型、強度）。
- 輸出：寫到批次檔指定的 `output_path`，格式：

```json
{"batch_id": "...", "work": "<work id>", "segment_ids": ["…完全照抄批次檔…"],
 "model": "<你的模型 id>", "date": "<協調者給的日期>", "screening": [...], "interpretations": [...], "claims": [...],
 "notes_zh": "本批的整體說明（可空）"}
```

- **程式會自動補的欄位，主張裡不要寫**：`tradition`、`system`（取自作品）與 `provenance`（取自 `batch_id`、
  `model`、`date`）。想留一句判斷說明時，寫在主張的 `"curation_note_zh"`（可省略），程式會放進 provenance。

- 寫完後執行：`python3 -m cekb check-batch <output_path> --batch <批次檔 .json>`，直到最後一行是 `OK`。
  WARN 也要看：簡體字、類型與立場不一致、過長的主張，能修就修。

---

## 2. 篩選（每一段都要有一筆，`screening`）

```json
{"segment_id": "...", "normative": "yes|partial|no", "kinds": ["normative_teaching", ...], "note_zh": "一句話"}
```

- **規範性內容**＝任何關於「人應當怎樣做、怎樣生活、怎樣存心」的內容：義務、禁止、勸勉、建議、允許、
  德性與惡德的讚揚或譴責、理想人格、價值排序、對某德目「是什麼」的界定、禮儀與僧團規則、宣稱行為會帶來
  什麼後果（業報、賞罰、健康風險）。
- `yes`：本段有要抽取的主張（抽出來）。`partial`：主要是別的內容，但有零星規範性內容（有就抽，沒有也可以，
  `note_zh` 說明）。`no`：沒有規範性內容（純敘事、教義或形上學說明、名單、標題、偈頌讚歎而無行為指引）。
- `kinds`：normative_teaching, rule, virtue_description, exemplar_narrative, narrative, doctrine,
  ritual_instruction, praise_or_prayer, dialogue, argument, title_or_list, procedural, consequence_story, other。
- 敘事、寓言、人物言行**不是**普遍命令，除非文本把它當成典範或教導（那時 `speech_act.mode` 標
  `narrative_example` 或 `narrative_character_speech`，並在 `known_issues_zh` 說明推廣的程度）。

---

## 3. 一筆主張是什麼（最小單位）

1. **一筆主張 = 一個規範原則**：一個行為或心態、一個方向（要／不要／讚／貶）、一類對象，依**一種讀法**。
2. **清單要拆**：彼此獨立的條目（五戒、十善業、十誡、一串禁止的行為）各成一筆；共同的理由或後果寫進每一筆。
   只有當文本把整組當成一個不可分的原則時才合為一筆（例如「以下十事是通往惡趣之道」而沒有分別說明——
   此時一筆講整組，必要時另列各項）。
3. **原則＋理由＋後果＋條件＋例外是一筆**，不要把理由或後果另立一筆。
4. **例外歸入它所限制的主張**（`exceptions`）。律典的「不犯」條款就是該條戒的例外。
5. **同段重複**的同一原則只抽一次；不同段重複出現的同一教導，各段各抽一筆（可用 `repeats` 互指）。
6. **論證文本**（哲學、論辯）：抽作者**主張**的規範性結論；前提放 `justifications`／`assumptions`。
7. **轉述他人的話**：文本引用論敵（如孟子引楊朱、墨子引儒者）時，不要把論敵的主張當成本書的主張；抽本書
   對它的評價（例如 `condemn`），`speech_act.speaker_zh` 寫明是誰說的。人物在敘事中說的話同理。
8. **不要為湊數拆碎**，也不要為省事合併。每筆都要能單獨被讀懂。

---

## 4. 主張紀錄的欄位

```json
{
 "id": "clm.<segment_id>.a",
 "segment_ids": ["<segment_id>"],
 "claim_type": "action_obligation|action_prohibition|virtue_or_character|ideal_or_exhortation|voluntary_commitment|constitutive_rule|value_ranking|recommendation|permission|other",
 "title_zh": "不超過 20 字的標題",
 "reading": {"basis": "primary_text", "interpretation_ids": [], "community": null},
 "principle": {"statement_zh": "...", "support": {...}},
 "justifications": [{"kind": "...", "statement_zh": "...", "support": {...}}],
 "claimed_consequences": [{"outcome_type": "...", "direction": "if_followed|if_violated|unspecified", "statement_zh": "...", "support": {...}}],
 "scope": {"addressees_zh": "...或 null", "conditions_zh": "...或 null", "support": {...}},
 "exceptions": [{"statement_zh": "...", "support": {...}}],
 "assumptions": [{"kind": "anthropological|theological|metaphysical|social_order|other", "statement_zh": "...", "support": {...}}],
 "interpretation_status": "direct_textual_claim|reasonable_interpretation|contested|undeterminable",
 "alternatives": [], "known_issues_zh": [],
 "stances": [{"concept": "life.killing_animals", "stance": "prohibit"}],
 "population": {"tags": ["monastics"], "zh": "比丘"},
 "strength": {"level": "moderate", "native_label": "pācittiya（波逸提）", "note_zh": null},
 "speech_act": {"speaker_zh": "佛陀（依律典敘述）", "mode": "rule_formulation"},
 "curation_note_zh": "（可省略）一句判斷說明"
}
```

- **id**：`clm.<第一個 segment_id>.<a, b, c … z, aa, ab …>`。
- **claim_type**：`recommendation` 用於非強制的建議（健康指引、勸告）；`permission` 用於明白允許或豁免；
  界定「什麼算孝」這類句子目前一律用 `virtue_or_character` 加 `define` 立場（類型政策尚待專案負責人決定）。
- **title_zh**：讀者一眼看懂的短標題，例如「不飲酒」「孝必有敬」「仇敵也要愛」。
- **principle.statement_zh**：一到兩句繁體中文，只轉述原文的意思。原文省略、你為了可讀而補上的字，用〔〕標出。
- **justifications** vs **claimed_consequences**：理由是「為什麼應該」（因為天父也如此、因為人皆有不忍之心）；
  後果是「做了／不做會怎樣」（將得賞賜、墮惡趣、罹病風險上升）。文本沒給就是空陣列——**絕不從你的知識補**。
- **scope**：`addressees_zh`（對誰說、誰要遵守）與 `conditions_zh`（什麼時間、狀態、情境下適用）。原文沒說就填
  `null`，support 用 `{"status": "undetermined", "layer": "primary_text", "evidence": []}`。
- **assumptions**：規範所依賴、文本中看得出的神學／形上學／人性論前提（例如輪迴、神的存在、人性本善）。
  只列文本中有依據的；整理者推論出的前提必須標 `curator` 層。
- **interpretation_status**：原文直接這樣說→`direct_textual_claim`；需要解讀→`reasonable_interpretation`；
  有不止一種合理讀法→`contested`（並寫出其他讀法或另立主張用 `alternatives` 連結）；無法判定→`undeterminable`。
- **stances**（1–3 個，檢查器強制）：主張**本身直接談到**的概念與立場（見 `ontology-list.md`）。只選文本裡
  有字面依據的；「可能也相關」「注釋這樣說」的概念不要放（注釋的概念放在注釋讀法那筆主張）。
  例：「不殺生（pāṇātipātā veramaṇī）」→ `life.killing_humans` prohibit ＋ `life.killing_animals` prohibit；
  「孝而不敬，何以別乎」→ `family.filial_piety` define；「父母在不遠遊」→ `family.filial_piety` require；
  「舍生取義」→ `courage.martyrdom` rank；「每週 150–300 分鐘中等強度活動」→ `health.physical_activity` recommend。
  清單裡真的沒有合適概念時，用 `"proposed:<中文標籤>"`，並在 `concept_proposals` 寫 `label_zh`、`domain`
  （26 個領域 id 之一）、`definition_zh`、`why_zh`。
- **population.tags**：從清單選；`zh` 寫原文中的對象說法。
- **strength.level**：**文本或傳統自己**給的分量：`absolute`（最重的一類，或明說無例外，如波羅夷）、`strong`
  （明確約束；嚴重的罪；強烈建議）、`moderate`（有約束但較輕；一般建議）、`weak`（輕微、勸告、條件式或可選）、
  `unspecified`（沒有線索——儒家語錄多半如此）。`native_label` 寫傳統自己的分類名（pārājika、saṅghādisesa、
  pācittiya、dukkaṭa、farḍ、ḥarām、mitzvat aseh、GRADE strong recommendation…）。不要憑感覺給 strong。
- **speech_act**：`speaker_zh` 說話的人（孔子、佛陀、耶穌、保羅、整理者未知時寫 null）。**注釋讀法的主張**
  （`reading.basis = interpretation`）的說話者是注釋者（「朱熹」「朱熹（引程子）」），`mode` 必須是 `commentary`；
  依原文的主張不能用 `commentary`（檢查器強制）；`mode` 為
  direct_teaching, dialogue_answer, rule_formulation, verse_maxim, narrative_example,
  narrative_character_speech, commentary, catechism_answer, argument, recommendation_statement, prayer_hymn, other。
- **authority**（只用於健康指引等有證據分級的文件）：`evidence_certainty`（high/moderate/low/very_low/not_graded）、
  `recommendation_strength`（照原文，例如 "strong" "conditional"）。

### 4.1 常見錯誤（驗證者最常退回的四類；寫完每筆都對照一次）

1. **注釋混進原文主張。** 依原文的主張，`principle`、`stances`、`scope`、`justifications` 只能說原文說的。
   - ✗ 原文只說「知者」「愚者」，主張卻寫「忠君」（那是朱注的讀法）。
   - ✗ 原文只說「不欲觀之矣」，立場標 `condemn` 加 `require`（從朱注讀入）。
   - ✓ 原文主張只寫原文的意思；朱注加了條件、換了理由或改了對象時，另立一筆注釋讀法主張，用 `alternatives` 互連。
2. **假後果、假理由。** 後果是「做了或不做會**發生**什麼」，理由是「**為什麼**應該」。下面這些都不是，不要放進
   `claimed_consequences` 或 `justifications`：
   - 重述主張本身（「學而時習，令人喜悅」，而原則已經說了）；
   - 定義或定性的標籤（「這樣的人是賤民」「這是臭穢，不是吃肉」「這樣做就是堯」）；
   - 反問句的收束語（「君子胡不慥慥爾」「吾誰欺？欺天乎？」）；
   - 說話背景或結構說明（「子張說這是他所聽聞的」「本句是賢者之命的說明」）；
   - 比喻性的界定（「智譬則巧，聖譬則力」）；
   - 原文沒有說出的因果連結。
   這類內容若重要，寫進 `principle`（定性）或 `known_issues_zh`。
3. **概念對應過度。** 「好信」不自動等於 `speech.promises`；adhicitta（增上心）不是 `mind.mindfulness`。找不到貼切
   的概念就少放一個，或用 `proposed:`；不要用相近的硬套。
4. **類型與強度偏強。** 只表達厭惡、惋惜或描述後果 → 不是 `action_prohibition`，用 `virtue_or_character`、
   `ideal_or_exhortation` 或描述性的類型，立場用 `discourage`／`condemn` 而非 `prohibit`；只描述某種行為（「嗜睡」）
   不等於 `condemn`。`value_ranking`／`rank` 只用在原文真的比較高下時。

---

## 5. 來源層級與引文（驗證器會機械檢查）

每個要素都有 `support`：

```json
{"status": "explicit|interpretive|contested|unsupported|undetermined",
 "layer": "primary_text|tradition_commentary|translation|curator|model_inference|scholarly",
 "evidence": [{"segment_id": "...", "role": "original|translation|commentary", "quote": "逐字引文"}],
 "note_zh": "可選"}
```

1. **引文必須逐字**出現在所標的位置（只容許空白差異）。不要改字、不要補標點、不要用「……」接起兩段——
   要引兩處就寫兩筆 evidence。引文以足以支持為度（通常 ≤ 150 字元）。行對齊的段落可以跨行引用：
   拼音文字的行以一個空格相接，中文的行直接相接。
2. `explicit` **只能**用在 `primary_text` 層，而且必須附**原文語言**（role `original`）的引文。
3. 只有譯文這樣說（原文沒有或不同）→ 層級 `translation`。作品只有譯文（沒有原文）時，所有要素都是
   `translation` 層、狀態 `interpretive`。
4. 中文轉述永遠是你的轉述；需要解讀才成立的 → `interpretive`。
5. `curator`（你自己的整理或推論）與 `model_inference` 永遠不能是 `explicit`；只在真的必要時使用並寫明。
6. **一筆主張只依一個詮釋社群的讀法**：`reading.basis = primary_text` 的主張，要素只能是 primary_text、
   translation、curator 層；注釋者的讀法要另立主張（見第 6 節），或寫進 `known_issues_zh`（註明出處）。
7. 原文與譯文有出入時以原文為準，出入寫進 `known_issues_zh`。

---

## 6. 注釋（第二層：傳統內部詮釋）

### 6.1 段落附有注釋（例如朱熹《集注》、毘耶娑注、王弼注）

- 先建立詮釋紀錄（`interpretations`），只為**與本批主張有關**的注釋句：

```json
{"id": "int.<segment_id>.<interpreter>.1", "segment_ids": ["<segment_id>"], "interpreter": "zhu-xi",
 "layer": "tradition_commentary", "location": {"kind": "segment_commentary", "segment_id": "<segment_id>"},
 "quote": "逐字出自注釋區塊", "reading_label_zh": "朱注：以「不背於理」解無違", "summary_zh": "一句話說明這個讀法"}
```

- 注釋的讀法**改變了規範內容**（加了條件、換了原則、給了不同理由、改變了對象）→ 另立一筆主張：
  `reading = {"basis": "interpretation", "interpretation_ids": [...], "community": "<該注釋者的社群 id>"}`，
  要素的層級是 `tradition_commentary`、狀態 `interpretive`（表示「這是該社群的讀法」），證據引詮釋紀錄
  （`{"interpretation_id": "...", "quote": "..."}`，quote 是詮釋紀錄 quote 的一部分）或注釋區塊（role `commentary`）。
  兩筆主張用 `alternatives` 互相連結。
- 注釋只是訓詁、與原文讀法一致 → 不另立主張；必要時在原文主張的 `known_issues_zh` 提一句並註明出處。
- 社群 id 查 `data/registry.json`（interpreter 的 `community` 欄）。

### 6.2 作品本身就是注釋或教理（`work.layer = tradition_commentary`：巴利注釋書、教理問答、金口若望講道、阿奎那等）

- `reading = {"basis": "commentary_work", "interpretation_ids": [], "community": "<作品 interpreter 的社群>"}`。
- 要素層級 `tradition_commentary`、狀態 `interpretive`；證據引本作品段落（role `original`）。
- `context_segments` 裡被注釋的經文只供理解；需要時可在 `known_issues_zh` 引用。
- 只抽注釋者**自己提出**的規範性說明（例如殺生成立的五個條件、某戒的開緣、某誡命所要求與禁止的行為），
  不要把被注釋的經文再抽一次。

---

## 7. 各類文本的特別規則

- **律典（巴利律、四分律、梵網經）**：每條學處一筆主張（`rule_formulation`），`strength.native_label` 寫罪名
  （波羅夷→absolute；僧殘→strong；捨墮、波逸提→moderate；悔過、眾學（突吉羅 dukkaṭa）→weak）。不犯（anāpatti）條款
  放 `exceptions`；緣起故事中佛陀說的制戒理由（「為了僧團的善……令未信者信……」等）放 `justifications`
  （kind `protecting_community` 等）。定義與犯緣（何時成立、等級遞減）寫進 `scope.conditions_zh`
  或 `known_issues_zh`，不另立主張；但若律文另外**制定**了不同的罪（如未遂成偷蘭遮），可另立一筆。
  同一條戒的 origin／rule／analysis／nonoffence 分段時，主張的 `segment_ids` 列出所有用到的分段。
- **儒家語錄**：說話者多為孔子或弟子；對話中的答語可能只對特定問者（「因材施教」）——`scope.addressees_zh`
  寫明問者，推廣程度寫進 `known_issues_zh`。
- **經文中的命令句**：語法上是命令，不等於該傳統都視為普遍義務；強度依文本，不依你的推測。
- **哲學論著**：作者主張的論點才是主張；被反駁的觀點不是。思想實驗是理由（`thought_experiment`）。
- **健康指引**：`claim_type` 多為 `recommendation`；立場用 `recommend`／`discourage`；後果 `health_risk`；
  `authority` 依原文填證據確定性與建議強度；`population` 用年齡層與族群。**它描述某族群的風險變化，
  不是道德義務**——中文不要寫成「必須」「應當」，用「建議」。
- **古蘭經、聖經等的律法段**：條件與例外（病人、旅行者、被迫者）照原文列；不要用後世法學補例外，
  除非作品本身就是法學或注釋。
- **讚美詩、祈禱、偈頌**：只有在表達行為指引或價值判斷時才抽。
- **偈頌對照（行對齊）**：引原文行與譯文行；中文轉述以原文為準。
- **只給原文的段落**：有些作品的譯者或出版者請求不要把譯文用於 AI（例如 SuttaCentral 的巴利英譯）。這些段落在批次檔裡
  只有原文（段落註記會說明）。請**直接依原文**理解與轉述，不要到網路或倉庫其他檔案找那份譯文，也不要憑記憶引用它；
  證據只引原文（role `original`），沒有把握的讀法標 `interpretive` 或 `contested` 並寫進 `known_issues_zh`。

---

## 8. 中文寫作

- 繁體中文、平實、中性；不用「偉大」「深刻」之類評價詞；不寫「原文明說」，除非真的是 `explicit`。
- 專名第一次出現時附原文或轉寫（例如「波逸提（pācittiya）」）。
- 不要把一個傳統的術語套到另一個傳統（不要說「佛陀的仁」）。
- 經文、條文編號寫在 `title_zh` 以外的地方即可（段落本身已有出處）。

---

## 9. 例子（引文僅為示意；你的引文必須來自你的段落）

**律典一條：**

```json
{"id": "clm.pli.vin.bu.pc51.rule.a", "segment_ids": ["pli.vin.bu.pc51.rule", "pli.vin.bu.pc51.nonoffence"],
 "claim_type": "action_prohibition", "title_zh": "比丘不得飲酒",
 "reading": {"basis": "primary_text", "interpretation_ids": [], "community": null},
 "principle": {"statement_zh": "比丘飲用穀酒或花果釀的酒（surā、meraya），犯波逸提。",
   "support": {"status": "explicit", "layer": "primary_text", "evidence": [
     {"segment_id": "pli.vin.bu.pc51.rule", "role": "original", "quote": "Surāmerayapāne pācittiyan”ti."},
     {"segment_id": "pli.vin.bu.pc51.rule", "role": "translation", "quote": "…"}]}},
 "justifications": [], "claimed_consequences": [],
 "scope": {"addressees_zh": "比丘", "conditions_zh": "飲用具酒性的飲料時成立", "support": {...}},
 "exceptions": [{"statement_zh": "無酒性但有酒的顏色、香味或味道的飲料，不犯。", "support": {...}}, ...],
 "assumptions": [], "interpretation_status": "direct_textual_claim", "alternatives": [], "known_issues_zh": [],
 "stances": [{"concept": "consumption.alcohol", "stance": "prohibit"}],
 "population": {"tags": ["bhikkhus"], "zh": "比丘"},
 "strength": {"level": "moderate", "native_label": "pācittiya（波逸提）", "note_zh": null},
 "speech_act": {"speaker_zh": "佛陀（依律典敘述）", "mode": "rule_formulation"}}
```

**語錄＋注釋讀法（兩筆，互為 alternatives）：** 原文主張只依經文；朱注把「無違」解為「不背於理」，
排除「從親之令」——那是 `ic-zhuxi-jizhu` 社群的另一筆主張（`reading.basis = interpretation`）。

**健康指引：**「成人每週應進行至少 150–300 分鐘中等強度有氧活動」→ `recommendation`、
`health.physical_activity` recommend、population `adults_18_64`、`authority.evidence_certainty: "moderate"`、
`recommendation_strength: "strong"`、後果（如有寫）`health_risk`。

---

## 10. 工作流程

**只讀這些檔案**：本規範、`prompts/v3/ontology-list.md`、`prompts/v3/example-claims.json`（兩筆真實主張改寫成第三階段格式的範例：一筆依原文、一筆依朱注）、你的批次檔。不要瀏覽倉庫的其他檔案——格式與規則都在這裡，其他檔案只會浪費時間。

**精簡**：`notes_zh`、`note_zh`、`known_issues_zh` 只在真的需要時寫，一兩句即可；不要在註記裡重述主張。
`curation_note_zh` 一句話或省略。主張數量由原文決定，不要為了完整而灌水，也不要為了省事而合併。

1. 讀本規範、`prompts/v3/ontology-list.md` 與 `prompts/v3/example-claims.json`。
2. 讀批次 `.md`（需要時對照 `.json`）。
3. 逐段：篩選 → 抽主張（必要時建詮釋紀錄與注釋讀法主張）。
4. 寫出輸出檔（合法 JSON；檔案很大時分段寫入再合併也可以，但最後必須是單一 JSON 檔）。寫之前先用 4.1 檢查每筆。
5. `python3 -m cekb check-batch <output_path> --batch <批次檔.json>` → 修到 `OK`。**修錯用局部編輯**（Edit 工具或
   一小段 Python 改指定主張的欄位），不要把整個檔案重寫一遍——重寫很貴，也容易引入新錯。
6. 回覆協調者：只回傳任務要求的簡短 JSON。
