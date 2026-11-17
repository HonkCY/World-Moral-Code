# Re-check of revised claim: clm.mt0538.augustine

## The REVISED claim
```json
{
 "id": "clm.mt0538.augustine",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "virtue_or_character",
 "title_zh": "奧古斯丁：這些誡命主要關乎內心的態度",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.augustine.letter138",
   "int.mt0538.augustine.faustum"
  ],
  "community": "ic-augustinian",
  "label_zh": "奧古斯丁"
 },
 "principle": {
  "statement_zh": "這些誡命與其說關乎人前的外在行為，不如說關乎內心的態度；《駁福斯德》更說，這裡要求的不是身體的行動，而是內在的心態。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.augustine.letter138",
     "quote": "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"
    },
    {
     "interpretation_id": "int.mt0538.augustine.faustum",
     "quote": "what is here required is not a bodily action, but an inward disposition"
    }
   ],
   "note_zh": "兩處語氣強弱不同：書信 138 是比較（rather … than），《駁福斯德》是二選一的否定（not … but）。"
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
  "clm.mt0538.a",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "摘錄中的 these precepts／what is here required 指的是本段經文，依據是詮釋紀錄所記的出處位置；摘錄本身沒有寫出經節。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c3 合併了奧古斯丁與阿奎那；兩者屬不同詮釋社群，拆成兩筆。第二輪（獨立複核後）修訂：刪去「（忍耐與善意）」；標題改為比較語氣；分別標出兩處引文的語氣。"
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
  "explanation_zh": "主張文字寫「內心的態度（忍耐與善意）」。兩段奧古斯丁引文只說 \"inward disposition of the heart\" 和 \"an inward disposition\"，完全沒有說這個心態是「忍耐」或「善意」。括號內的內容不在任何提供的文本裡，是策展者自己補上的具體化，卻放在 tradition_commentary 層的陳述中。",
  "suggested_fix_zh": "刪除「（忍耐與善意）」，或改寫成只忠於引文的「內心的傾向／心態」。若要保留「忍耐、善意」，必須附上奧古斯丁原文的引文，或標成 curator／model_inference 層。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "title_zh 與 principle.statement_zh",
  "problem_type": "status_overclaim",
  "explanation_zh": "標題「要求的是內在心態，不是外在行為」是排他的「不是…而是」，這只對應 Contra Faustum 的 \"not a bodily action, but an inward disposition\"。Letter 138 的原句是 \"pertain rather to … than to\"，語氣較溫和，也只說「人前所做的行為」，並不是否定一切外在行為。principle 內寫「主要…而不是」，把兩條措辭強度不同的引文合併成同一個說法。",
  "suggested_fix_zh": "標題與陳述改成較弱的對比，例如「這些誡命更關乎內心傾向，而非人前所行的事」。或分成兩個解讀，說明 Faustum 的措辭更強，Letter 138 較緩。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "known_issues_zh / interpretation_status",
  "problem_type": "missing_reading",
  "explanation_zh": "interpretation_status 標為 contested，但 known_issues_zh 是空陣列，沒有說明爭議在哪裡。提供的文本裡有明顯相對的讀法：Tolstoy 的 \"neither more nor less than what he said\"、Mennonite 與 Schleitheim 主張實際不抵抗、Luther 的「勸告／兩個國度」。這些與「重點在內心而非外在行為」緊張。另外兩段奧古斯丁引文只是片段，\"these precepts\" 指哪些誡命，要靠策展者對應到 Mt 5:38-42，文本本身沒有交代。",
  "suggested_fix_zh": "在 known_issues_zh 寫明爭議點：Tolstoy 與重洗派的字面讀法，以及 Luther 的區分。並註明引文片段需靠策展者對應到 Mt 5:38-42。若這個 claim 只代表奧古斯丁的單一解讀，也可考慮把 interpretation_status 改成 interpretive，並把爭議放在 known_issues。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "陳述中的括號「（忍耐與善意）」在兩段奧古斯丁摘錄裡都找不到。letter138 只說 \"inward disposition of the heart\"，faustum 只說 \"an inward disposition\"，都沒有說明這種內在心態的內容是忍耐或善意。這是策展人自己補上的詮釋，卻放在 tradition_commentary 層的證據底下，看起來像是奧古斯丁的原話。",
  "suggested_fix_zh": "刪去「（忍耐與善意）」，改成「這些誡命主要關乎內心的態度，而不是人前的外在行為」。如果要保留對內在心態內容的說明，就另外標為 curator 或 model_inference 層，並註明摘錄裡沒有這個說法。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "title_zh / principle.statement_zh",
  "problem_type": "other",
  "explanation_zh": "兩段摘錄的語氣強弱不同。letter138 用 \"rather ... than\"，是比較性說法（「與其說…不如說」），陳述用「主要」來對應是合理的。faustum 用 \"not a bodily action, but an inward disposition\"，是二選一的否定。標題「要求的是內在心態，不是外在行為」採用 faustum 的絕對說法，陳述卻採用 letter138 較緩和的「主要…而不是」。兩者合併後，標題和陳述的強度不一致，讀者看不出兩段原文的語氣差別。",
  "suggested_fix_zh": "讓標題和陳述的強度一致，例如標題也改成「主要」。或在 known_issues_zh 註明：〈致馬切利努斯書〉(Letter 138) 是比較性說法，《駁浮士德》是二選一的否定說法。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.status",
  "problem_type": "status_underclaim",
  "explanation_zh": "這筆主張的 reading.basis 是 interpretation，陳述的是「奧古斯丁的讀法」，layer 標為 tradition_commentary。在這個層級上，兩段摘錄都直接、逐字說出「內在心態而非外在行為」，所以就評論層而言，這是明說的內容，不需要再推論。標成 interpretive，容易被讀成「奧古斯丁本人也只是暗示」。至於「這是不是馬太福音原文的意思」才有爭議，而這一點已由 interpretation_status: contested 表達。",
  "suggested_fix_zh": "把 principle.support.status 改為 explicit（層級維持 tradition_commentary），表示奧古斯丁明確這樣說。原文本身的讀法有爭議，仍由 interpretation_status: contested 表示。如果專案規則要求凡是 interpretation 基礎都標 interpretive，就在 note_zh 說明這個慣例。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "interpretation_status 標為 contested，known_issues_zh 卻是空的。提供的材料裡就有直接相對的讀法：Tolstoy 說 \"Jesus meant neither more nor less than what he said\"（照字面），Mennonite 說 \"practicing nonresistance even in the face of violence and warfare\"（實際外在行為）。這兩種讀法都直接否定「只關乎內心、不關乎外在行為」。沒有列出這些讀法，contested 這個標記就缺乏可以查核的依據。",
  "suggested_fix_zh": "在 known_issues_zh 註明：此讀法與托爾斯泰的字面讀法（int.mt0538.tolstoy）、門諾會的實踐不抵抗讀法（int.mt0538.mennonite）直接衝突，所以標為 contested。但不要把這些讀法併入本主張。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "principle.support.evidence",
  "problem_type": "other",
  "explanation_zh": "兩段摘錄都只是片段。letter138 的 \"these precepts\" 在提供的文字裡，沒有明確指出是哪些誡命；faustum 的 \"what is here required\" 也沒有標明是指太 5:38-42 的哪一部分。單憑提供的材料，無法驗證這兩句確實是針對本段（轉臉、讓外衣、同走二里、借貸），而不是針對登山寶訓的其他部分。",
  "suggested_fix_zh": "在 evidence 補上摘錄所在的出處位置（書信編號與章節、《駁浮士德》卷次），或附上包含指涉對象的上下文，讓「these precepts」指的是太 5:38-42 這一點可以查核。"
 }
]
```

## Curator's stated resolution
刪去「（忍耐與善意）」；標題改為比較語氣；分別標出兩處引文的語氣。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.05.38-42/original
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.

### matthew.05.38-42/translation
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.

### int.mt0538.aquinas  (interpreter: 多瑪斯・阿奎那（1225–1274）; community: ic-thomist; location: https://www.newadvent.org/summa/3040.htm)
should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense. Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting.

### int.mt0538.augustine.faustum  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/140622.htm)
what is here required is not a bodily action, but an inward disposition

### int.mt0538.augustine.letter138  (interpreter: 奧古斯丁（354–430）; community: ic-augustinian; location: https://www.newadvent.org/fathers/1102138.htm)
these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men

### int.mt0538.ccc2262  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Christ asks his disciples to turn the other cheek, to love their enemies

### int.mt0538.ccc2265  (interpreter: 《天主教教理》（官方文件）; community: ic-catholic-magisterium; location: https://www.vatican.va/archive/ENG0015/__P7Z.HTM)
Legitimate defense can be not only a right but a grave duty for someone responsible for another's life

### int.mt0538.luther  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law

### int.mt0538.luther.counsels  (interpreter: 馬丁・路德（1483–1546）; community: ic-luther-two-kingdoms; location: https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm)
not as precepts binding on all Christians alike but as mere counsels for the perfect

### int.mt0538.mennonite  (interpreter: 《門諾觀點信綱》第 22 條; community: ic-mennonite-church-usa; location: https://www.mennoniteusa.org/who-are-mennonites/what-we-believe/confession-of-faith/peace-justice-and-nonresistance/)
we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare

### int.mt0538.schleitheim  (interpreter: Schleitheim 信條（1527；J. C. Wenger 英譯）; community: ic-swiss-brethren-1527; location: https://courses.washington.edu/hist112/SCHLEITHEIM%20CONFESSION%20OF%20FAITH.htm)
The sword is ordained of God outside the perfection of Christ

### int.mt0538.tolstoy  (interpreter: 托爾斯泰（1828–1910）《My Religion》; community: ic-tolstoyan; location: https://en.wikisource.org/wiki/My_Religion/Chapter_I)
Jesus meant neither more nor less than what he said
