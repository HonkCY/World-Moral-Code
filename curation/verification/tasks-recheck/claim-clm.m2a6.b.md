# Re-check of revised claim: clm.m2a6.b

## The REVISED claim
```json
{
 "id": "clm.m2a6.b",
 "segment_ids": [
  "mencius.2A.06"
 ],
 "tradition": "confucianism",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "朱熹／程子：反求默識而擴充；四端是情、仁義禮智是性",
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
  "statement_zh": "學者應在此反求、默識並擴充四端（朱熹按語）；人人都有此心，只有君子能擴充，不能者是自棄，擴充與否在自己（程子）。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "segment_id": "mencius.2A.06",
     "role": "commentary",
     "quote": "學者於此，反求默識而擴充之"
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
   "statement_zh": "擴充，就是把四端推廣出去，充滿它本然的分量。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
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
   "statement_zh": "謝氏：乍見孺子入井時的怵惕之心是真心，是天理之自然；出於內交、要譽、惡其聲，就是人欲之私。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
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
  "〔整理者定位〕天地生物之心、天理人欲、性情之分屬理學框架，孟子原文沒有這些概念。"
 ],
 "_file": "data/claims/mencius.json",
 "curation_notes_zh": "候選 c5。這筆的價值在於把理學的形上學前提標在詮釋層，不混進孟子原文的主張。第二輪（獨立複核後）修訂：原則的三層意思各補引文並標明說話者；「擴充＝性之本然完全呈現」拆成朱注實際的兩句；天地生物之心補全；謝氏補上「惡其聲」與後半句。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle（證據與陳述不對應）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 陳述含三層意思：「反求、默識並擴充」、「能否擴充取決於自己」、「不能者是自棄」。唯一引文是 int.m2a6.chengzi，內容只有「人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。」。「反求默識」出自朱熹自己的按語「學者於此，反求默識而擴充之」，不是程子說的。「充與不充，亦在我而已矣」雖然也標為程子曰，但在集注原文裡，不在 int.m2a6.chengzi 這段摘錄中。所以「取決於自己」和「反求默識」兩項，沒有任何被引用的 evidence 支撐。",
  "suggested_fix_zh": "補上 zhuxi-commentary 中「學者於此，反求默識而擴充之」和「然其充與不充，亦在我而已矣」兩段引文（需要的話新增對應的 interpretation_id）。或者把原則拆成兩條：程子（自棄、在我）和朱熹（反求默識）。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle（程子與朱熹混為一條）",
  "problem_type": "other",
  "explanation_zh": "程子原話是「惟君子為能擴而充之」，限定能擴充的是君子。同一段注中朱熹又說「眾人雖有不忍人之心，然物慾害之，存焉者寡」，並且說「自謂不能者，物欲蔽之耳」。程子把不能歸為「自棄」，朱熹把不能歸為「物欲蔽之」。陳述把「人人都有此心」和「不能者是自棄」合在一起，沒有交代程子的「君子」限定，也沒有交代朱熹另一種「物欲蔽之」的解釋，兩種講法被抹平。",
  "suggested_fix_zh": "在 principle 或 known_issues_zh 中註明：程子強調「君子能擴充、不能者自棄」，朱熹另從「物欲蔽之」說明為何不能。可以拆成兩個 reading 或兩條 justification。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "justifications[0]（擴充就是讓性的本然完全呈現）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "引文只有「惻隱…情也。仁義禮智，性也。」，只支持「四端是情、仁義禮智是性」。後半句「擴充四端，就是讓性的本然完全呈現」沒有被引文支持。朱熹原文有兩處相關，但意思和此句不同。一處是「因其情之發，而性之本然可得而見」，講的是透過情「看見」性，不是擴充。另一處是「充滿其本然之量」，講的是把四端的量充滿。把兩處揉成「讓性的本然完全呈現」，是改寫過的推論，卻標成 interpretive，層級是 tradition_commentary。",
  "suggested_fix_zh": "把引文補上「因其情之發，而性之本然可得而見」和「知皆即此推廣，而充滿其本然之量」。或者把後半句降為 model_inference／curator 的綜合說明。也可以改寫成貼近原文的說法，例如「由情之發可見性之本然；擴充則充滿其本然之量」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "claimed_consequences（空陣列）",
  "problem_type": "missing_reading",
  "explanation_zh": "原文「苟能充之，足以保四海；苟不充之，不足以事父母」是明確的後果。朱熹注也明確解釋後果：「則四海雖遠，亦吾度內，無難保者；不能充之，則雖事之至近而不能矣」，又說「則天之所以與我者，可以無不盡矣」。此 claim 的 principle 正是「擴充」，但 claimed_consequences 完全留空，漏掉了被注解明確提供的後果。",
  "suggested_fix_zh": "新增 claimed_consequences：（1）能充則保四海，不充則不足事父母（原文，朱熹注釋之）；（2）朱熹：充之則天所與我者無不盡、日新又新而不能自已。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "scope（addressees_zh=null，undetermined，「原文未說明」）",
  "problem_type": "wrong_scope",
  "explanation_zh": "principle 自己寫了「學者應…」，而朱熹注有「學者於此，反求默識而擴充之」，程子有「惟君子為能擴而充之」，朱熹注另有「眾人」與「聖人」的區分（「眾人雖有…存焉者寡」；「惟聖人全體此心」）。注疏層其實給了明確的適用對象，所以「原文未說明」只對孟子原文成立，對本 claim 所標的 tradition_commentary 讀法不成立。scope 與 principle 的 addressee 也互相矛盾。",
  "suggested_fix_zh": "addressees_zh 填「學者／君子（程子）」，並附注眾人與聖人的區別。support 改為 interpretive，layer 為 tradition_commentary，並引用相關文句。或在 note 中說明：「原文未說明，但注疏指明學者／君子」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "assumptions[0]（天地以生物為心）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "引文「天地以生物為心」只涵蓋前半。陳述的後半「人得天地之心以為心」，朱熹原文是「所生之物因各得夫天地生物之心以為心」，講的是「物」，不是只講人，並不完全等同。證據用的是 segment_id 加 role: commentary，沒有用 int.* 識別碼，而 reading.interpretation_ids 也沒有列這條。如此一來，這項假設的出處在 reading 結構裡找不到對應的 interpretation 記錄。另外，「理學的宇宙論前提」這個定性不在任何提供的文本裡，是 curator 自己的標籤，卻夾在 tradition_commentary 層的陳述中。",
  "suggested_fix_zh": "引文補全為「天地以生物為心，而所生之物因各得夫天地生物之心以為心」。為朱熹這段新增 interpretation_id 並列入 reading。把「理學的宇宙論前提，孟子原文沒有」移到 note／curator 層，不要放進 tradition_commentary 的陳述。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 7,
  "element": "assumptions[1]（乍見之心是天理之自然；內交要譽是人欲之私）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "陳述分兩半。引文 int.m2a6.xieshi 只有「非思而得，非勉而中，天理之自然也」，只支持前半。後半「內交、要譽…則是人欲之私」，出自同一則謝氏語的後面「內交、要譽、惡其聲而然，即人欲之私矣」，沒有被引用。此外，這項是謝氏的獨立論斷，是否真的是「擴充」原則的前提，沒有文本顯示。把它列為 assumption，是 curator 的結構判斷，沒有標示出來。",
  "suggested_fix_zh": "補入「內交、要譽、惡其聲而然，即人欲之私矣」，並把完整的謝氏引文放進 int.m2a6.xieshi。可在 note 說明這是謝氏對乍見之心的定性，不是朱熹對擴充的直接前提。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 8,
  "element": "known_issues_zh（空陣列）",
  "problem_type": "other",
  "explanation_zh": "來源標籤明說「程子（集注原文未區分程顥或程頤）」和「謝氏（集注所引；身分本輪未考定）」，這是已知的出處不確定性，應該列入 known_issues_zh。但 known_issues_zh 是空的。另外，此 claim 沒有說明它把朱熹自己的注、程子語、謝氏語整併成一個 reading，只是用 label_zh「朱熹（含所引程子、謝氏）」帶過。",
  "suggested_fix_zh": "在 known_issues_zh 加入：程子未分程顥／程頤、謝氏身分未考定、此 claim 合併了三位注者的說法。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 的「學者應反求、默識並擴充四端」出自朱熹自己的按語「學者於此，反求默識而擴充之」，「能否擴充取決於自己」則對應程子語的後半「然其充與不充，亦在我而已矣」。兩句都在 zhuxi-commentary 裡，但唯一的 evidence 只引 int.m2a6.chengzi 的節錄「人皆有是心……皆自棄也」，沒有涵蓋這兩部分。結果是證據只支持半個陳述，而且朱熹本人的話被併進程子的引文下面，看不出誰說了什麼。",
  "suggested_fix_zh": "在 evidence 加上 mencius.2A.06 commentary 的「學者於此，反求默識而擴充之」（標明是朱熹按語）和「然其充與不充，亦在我而已矣」（標明是程子），或者把 int.m2a6.chengzi 的節錄補全到這一句。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle",
  "problem_type": "other",
  "explanation_zh": "程子原話是「人皆有是心，惟君子為能擴而充之」，強調只有君子實際做到擴充。principle 改寫成「人人都有此心，能否擴充取決於自己」，「惟君子為能」的對比就不見了。另外，朱熹在同一章解釋「自謂不能」時說「物欲蔽之耳」，前面也說「物慾害之，存焉者寡」。對於為什麼有人不能擴充，這是朱熹自己給的解釋，claim 只寫「自棄」，沒有收這一層。",
  "suggested_fix_zh": "保留「惟君子為能擴而充之」的對比；在 assumptions 或 justifications 補一條「不能擴充是因物欲蔽之」（evidence 引 zhuxi-commentary「自謂不能者，物欲蔽之耳」），標為 tradition_commentary。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "justifications[0]",
  "problem_type": "unsupported_statement",
  "explanation_zh": "前半句「四端是情、仁義禮智是性」有引文支持。後半句「擴充四端，就是讓性的本然完全呈現」在引文裡找不到。朱熹在那段說的是「因其情之發，而性之本然可得而見」，意思是從情的發用，可以看見性的本然，講的是「端」作為線索，不是擴充。把擴充和本然連起來的是另一段的「充滿其本然之量」和「天之所以與我者，可以無不盡矣」。claim 把兩段合成一句，卻只引了定義那一句。",
  "suggested_fix_zh": "把後半句拆成「端是緒，從情之發可見性之本然」和「擴充是充滿其本然之量」兩部分，分別引「因其情之發，而性之本然可得而見」和「充滿其本然之量」作證據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "claimed_consequences",
  "problem_type": "missing_reading",
  "explanation_zh": "claimed_consequences 是空的，但材料裡明明寫了擴充與否的後果。孟子原文說「苟能充之，足以保四海；苟不充之，不足以事父母」。朱熹的注也說「其日新又新，將有不能自已者矣」、「四海雖遠，亦吾度內，無難保者；不能充之，則雖事之至近而不能矣」，以及「天之所以與我者，可以無不盡矣」。這一條既然是朱熹的讀法，這些後果都該收進來。",
  "suggested_fix_zh": "新增 claimed_consequences：擴充則日新不已、可保四海、盡天之所與；不擴充則連事親這種近事都做不到。layer 標 tradition_commentary（另可註明對應的 primary_text）。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」。但這條的 reading.basis 是 interpretation，朱熹的注明確寫了對象「學者於此……」；程子也區分「人皆有是心」和「惟君子為能擴而充之」。對這個注疏讀法來說，勸勉的對象（學者）是有文字依據的，不是「未說明」。",
  "suggested_fix_zh": "addressees_zh 填「學者（為學之人）」，status 改為 interpretive 或 explicit（layer 用 tradition_commentary），evidence 引「學者於此，反求默識而擴充之」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "assumptions[1]",
  "problem_type": "unsupported_statement",
  "explanation_zh": "這條的後半「出於內交、要譽則是人欲之私」，在 int.m2a6.xieshi 的節錄（「非思而得，非勉而中，天理之自然也」）裡找不到，只出現在 zhuxi-commentary 完整的謝氏引文中。謝氏原話列的是三項：「內交、要譽、惡其聲而然」，claim 少了「惡其聲」。另外，謝氏這句的重點是「人須是識其真心」，跟 principle 的「默識」直接相關，但 claim 沒有引出來。",
  "suggested_fix_zh": "evidence 補引 commentary 的「內交、要譽、惡其聲而然，即人欲之私矣」和「人須是識其真心」，陳述裡補上「惡其聲」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 7,
  "element": "assumptions[0]",
  "problem_type": "other",
  "explanation_zh": "朱熹原文是「所生之物因各得夫天地生物之心以為心」，主語是天地所生的萬物，人只是其中之一。claim 寫成「人得天地之心以為心」，範圍變窄了。另外，朱熹在注裡是直接斷言這件事的，在注疏層是明說（explicit）；標成 interpretive 稍嫌偏弱，除非資料庫的慣例是凡注疏一律標 interpretive。",
  "suggested_fix_zh": "改為「天地以生物為心，所生之物（包括人）各得天地生物之心以為心，所以人皆有不忍人之心」。視全庫慣例考慮把 status 改為 explicit（layer 維持 tradition_commentary）。"
 }
]
```

## Curator's stated resolution
原則的三層意思各補引文並標明說話者；「擴充＝性之本然完全呈現」拆成朱注實際的兩句；天地生物之心補全；謝氏補上「惡其聲」與後半句。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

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

### int.m2a6.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。

### int.m2a6.xieshi  (interpreter: 謝氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
人須是識其真心。方乍見孺子入井之時，其心怵惕，乃真心也。非思而得，非勉而中，天理之自然也。內交、要譽、惡其聲而然，即人欲之私矣。

### int.m2a6.zhuxi.qingxing  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.2A.06)
惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。
