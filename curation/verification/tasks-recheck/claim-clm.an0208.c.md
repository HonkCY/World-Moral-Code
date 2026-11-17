# Re-check of revised claim: clm.an0208.c

## The REVISED claim
```json
{
 "id": "clm.an0208.c",
 "segment_ids": [
  "analects.02.08"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "舊說：難在承順父母的臉色",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.an0208.jiushuo"
  ],
  "community": "ic-zhuxi-jizhu",
  "label_zh": "朱熹所記舊說（色＝父母之色）"
 },
 "principle": {
  "statement_zh": "「色難」指承順父母的臉色是難事。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.an0208.jiushuo",
     "quote": "舊說，承順父母之色為難，亦通。"
    }
   ]
  }
 },
 "justifications": [],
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
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.an0208.a",
  "clm.an0208.b"
 ],
 "known_issues_zh": [
  "「舊說」是朱熹記錄的未具名前人讀法，朱熹以自己的讀法為主、評舊說「亦通」；詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。"
 ],
 "_file": "data/claims/analects.json",
 "curation_notes_zh": "候選 c3。兩種讀法裡的「色」指不同的人，規範類型也隨之不同（態度 vs 行為）。第二輪（獨立複核後）修訂：刪去「察覺」與「（心意）」兩處引申。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "引文只說「承順父母之色為難」。陳述改寫成「察覺並承順父母的臉色（心意）」，多出「察覺」這個動作，也多出把「色」等同「心意」的括號註解。這兩處在 int.an0208.jiushuo 和朱熹注中都找不到，是策展者自己的推衍，卻混在注疏轉述裡。",
  "suggested_fix_zh": "改成貼近原文的寫法：「『色難』指難在承順父母的臉色（父母之色）」。如果要保留「心意」的引申，就另標為 curator 或 model_inference，不要放進注疏層。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.support.status / interpretation_status",
  "problem_type": "status_overclaim",
  "explanation_zh": "「contested」表示有人實際反對或爭論這個讀法。提供的文本裡，朱熹只說「亦通」，是把它當成可接受的另一說。文中沒有任何人駁斥舊說。這裡只有兩種讀法並存（朱熹自己的「子女須有和氣愉色」與舊說「父母之色」），且朱熹明確把舊說放在次位。標成 contested 稍強，更像 interpretive。",
  "suggested_fix_zh": "把 status 改為 interpretive，並在 note 裡寫明「朱熹以子女和色為主說，舊說為被認可的備選（亦通）」。如果要保留 contested，就要有爭議的文本依據，並把「多讀法並存」和「有人反對」分開寫。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "claim_type 標為 action_obligation，但這條主張是在解釋「色難」二字的意思，也就是「難點在哪裡」。它沒有明確說誰該做什麼。「承順父母之色」只是對「難」的內容的描述，不是規範性命令。這個分類不夠穩，可能被讀成一條行為義務。",
  "suggested_fix_zh": "改用較貼近詮釋性的類型（例如 interpretive_gloss、virtue_description），或在 known_issues_zh 註明這個分類是勉強的。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "reading / principle（與朱熹主說的關係）",
  "problem_type": "missing_reading",
  "explanation_zh": "朱熹注的主說是「色難＝子女事親時，要有愉色婉容（出於深愛的和氣）才難」，舊說是另一個備選。本主張標註 community 為 ic-zhuxi-jizhu、label 為「朱熹所記舊說」，卻沒在 known_issues_zh 說明朱熹自己的主讀法不是這個，而是另一種。讀者可能誤以為這是朱熹一派的立場。",
  "suggested_fix_zh": "在 known_issues_zh 補一句：「朱熹注主說為子女須有和氣愉色（見另一條主張）；此條只是朱熹轉述並認可為『亦通』的舊說，非其首選」，並標明與兄弟主張的對照關係。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "引文只有「承順父母之色為難」，意思是承順父母的臉色很難。陳述加了兩樣引文裡沒有的東西：一是「察覺」，舊說只講承順，沒講要先察覺；二是括號「（心意）」，把「色」直接等同父母的心意，這是策展者的引申，舊說和朱注都沒有這樣解釋。這兩處都放在 tradition_commentary 層，看起來像是注疏原本就這樣說。",
  "suggested_fix_zh": "改成貼近引文的寫法，例如「『色難』指承順父母的臉色是難事。朱熹記此說，評為『亦通』。」如果要保留「察覺」或「心意」的引申，請拆成另一個元素，layer 標為 model_inference 或 curator。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh / reading",
  "problem_type": "other",
  "explanation_zh": "朱注先把「色難」解為孝子自己的臉色（「孝子之有深愛者，必有和氣……必有愉色」），這才是他採用的主解；舊說只排在後面，評為「亦通」，是可以接受的備選。陳述只寫「朱熹記此說並評『亦通』」，沒交代朱熹以另一解為主，讀者可能誤以為朱熹認可這個讀法，甚至以它為主。",
  "suggested_fix_zh": "在陳述或 known_issues_zh 註明：朱熹主解以「色」為孝子（事親者）之色，舊說只是他並列的次要讀法，評為「亦通」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標 undetermined，附註「原文未說明」。但這筆主張依據的舊說引文明講「承順父母之色」，對象是事奉父母的子女，這一點在 tradition_commentary 層有文本根據，不算完全未定。另外，原文是孔子回答子夏問孝；程子也說孔子「各因其材之高下……而告之」，這些都是和適用範圍有關的線索，卻沒有記錄。",
  "suggested_fix_zh": "addressees_zh 填「事奉父母的子女」，layer 標 tradition_commentary，以舊說引文為證據。在 note_zh 或 known_issues_zh 註明：原文是針對子夏的回答；程子認為這個回答因材而發，未必是普遍規範。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "known_issues_zh 是空的。但提供的注疏中，程子說「子夏能直義而或少溫潤之色」，把「色」理解為子夏自己（行孝者）的臉色，支持朱熹主解，和舊說「色＝父母之色」正好衝突。既然本筆標為 contested，卻沒記錄這個對立讀法，也沒交代程子的旁證。",
  "suggested_fix_zh": "在 known_issues_zh 加註：朱熹主解和程子的說法都以「色」為行孝者自己的臉色，與舊說對立；舊說出處未具名。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "reading.community",
  "problem_type": "layer_mislabel",
  "explanation_zh": "community 設為 ic-zhuxi-jizhu，但這個讀法是朱熹轉述的「舊說」，屬於未具名的前人，不是朱熹集注自己的主張。朱熹只是記錄者，評為「亦通」。label_zh 已寫「朱熹所記舊說」，但 community 欄位容易讓人以為這是朱熹學派的讀法。",
  "suggested_fix_zh": "如果 schema 允許，改成代表『朱熹所引前人舊說（未具名）』的社群代碼；或者保留現有代碼，並在 known_issues_zh 說明這是朱熹轉述，不是他的主解。"
 }
]
```

## Curator's stated resolution
刪去「察覺」與「（心意）」兩處引申。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.08/original
子夏問孝。子曰：「色難。有事弟子服其勞，有酒食先生饌，曾是以為孝乎？」

### analects.02.08/translation
Chapter VIII. Tsze-hsia asked what filial piety was. The Master said, "The difficulty is with the countenance. If, when their elders have any troublesome affairs, the young take the toil of them, and if, when the young have wine and food, they set them before their elders, is this to be considered filial piety?"

### analects.02.08/commentary
食，音嗣。◯ 色難，謂事親之際，惟色為難也。食，飯也。先生，父兄也。饌，飲食之也。曾，猶嘗也。蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容；故事親之際，惟色為難耳，服勞奉養未足為孝也。舊說，承順父母之色為難，亦通。◯ 程子曰：「告懿子，告眾人者也。告武伯者，以其人多可憂之事。子游能養而或失於敬，子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之，故不同也。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0208.jiushuo  (interpreter: 「舊說」（朱熹轉述的前人說法，未具名）; community: ic-zhuxi-jizhu; location: analects.02.08)
舊說，承順父母之色為難，亦通。

### int.an0208.zhuxi.main  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.08)
故事親之際，惟色為難耳，服勞奉養未足為孝也。
