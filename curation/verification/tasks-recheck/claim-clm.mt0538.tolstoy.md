# Re-check of revised claim: clm.mt0538.tolstoy

## The REVISED claim
```json
{
 "id": "clm.mt0538.tolstoy",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "action_prohibition",
 "title_zh": "托爾斯泰：耶穌的話照字面理解，不多也不少",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.tolstoy"
  ],
  "community": "ic-tolstoyan",
  "label_zh": "托爾斯泰"
 },
 "principle": {
  "statement_zh": "耶穌的意思不多也不少，就是祂所說的。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.tolstoy",
     "quote": "Jesus meant neither more nor less than what he said"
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
  "clm.mt0538.a",
  "clm.mt0538.augustine",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "〔整理者推論〕把這個原則套到第 39 節（μὴ ἀντιστῆναι τῷ πονηρῷ），結論是照字面不抵抗；摘錄本身沒有引出經文，也沒有說他取「惡人」還是「惡」的讀法。",
  "類型標為行為禁止，是依上述推論；摘錄本身是一條詮釋原則。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "由候選 c7 拆出。第二輪（獨立複核後）修訂：原則只保留托爾斯泰的詮釋原則，經文內容（不抵抗）不再混入；標題由「照做」改為「照字面理解」。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh / principle.support.evidence",
  "problem_type": "layer_mislabel",
  "explanation_zh": "statement_zh 把兩件事合在一起：(1) 詮釋原則「耶穌的話就是字面意思，不多也不少」，這有托爾斯泰引文支持；(2) 具體內容「不抵抗惡」，托爾斯泰的摘錄裡沒有這句，它出自原文第 39 節 μὴ ἀντιστῆναι τῷ πονηρῷ。整句只引托爾斯泰、標成 tradition_commentary，看起來像托爾斯泰親口說了「不抵抗惡」，實際上這是 curator 把托爾斯泰的釋經原則套到原文上。",
  "suggested_fix_zh": "「不抵抗惡」的證據另外引原文 matthew.05.38-42/original 第 39 節（layer: primary_text）。或在 note_zh 註明：托爾斯泰摘錄只講詮釋原則，「不抵抗惡」是把這個原則套到第 39 節得出的。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh（「不抵抗惡」的譯法）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "τῷ πονηρῷ 可以讀成陽性「惡人」，也可以讀成中性「惡」。附的譯文是 \"him who is evil\"（惡人），statement 卻寫成抽象的「不抵抗惡」，等於選了另一種讀法。托爾斯泰的摘錄沒有決定這個譯法，所以這個選擇沒有依據。",
  "suggested_fix_zh": "改成「不要抵抗惡人（τῷ πονηρῷ）」，跟附的譯文一致；或保留兩種讀法並說明取捨。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "title_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "標題說「字面上一字不差地照做」，但托爾斯泰引文 \"Jesus meant neither more nor less than what he said\" 講的是耶穌話語的意思，沒有講實踐或「照做」。「照做」是延伸推論，不是引文本身的內容。",
  "suggested_fix_zh": "改成「托爾斯泰：耶穌的意思就是他說的，不多也不少」，或把「照做」標為推論。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "scope.support.note_zh",
  "problem_type": "other",
  "explanation_zh": "note_zh 寫「原文未說明」，不夠精確。原文第 39 節有「ἐγὼ δὲ λέγω ὑμῖν（但我告訴你們）」，至少點出對象是聽眾「你們」，條件也是逐條寫的（打右臉、告你要裡衣、強迫走一里、向你求借）。另外，托爾斯泰說「neither more nor less」，可以理解成反對替這段話加上限制或條件；這屬於推論，但跟 scope／exceptions 有關，紀錄裡完全沒提。",
  "suggested_fix_zh": "note_zh 改成「原文對象為 ὑμῖν（聽眾），未進一步限定；托爾斯泰摘錄未直接談適用範圍」。可另加一條 model_inference 層級、status 為 interpretive 的註記：「neither more nor less」可能表示不接受額外例外。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "principle.statement_zh（後半「不抵抗惡」）",
  "problem_type": "layer_mislabel",
  "explanation_zh": "principle 的證據只有托爾斯泰那句「Jesus meant neither more nor less than what he said」，它只是詮釋原則（照字面理解），沒有提到「不抵抗惡」。「不抵抗惡」出自太 5:39 原文與譯文（μὴ ἀντιστῆναι τῷ πονηρῷ／don't resist him who is evil）。整句卻整體標為 tradition_commentary，把原典內容和注疏詮釋混在同一層。提供的文本中沒有任何托爾斯泰摘錄說他把這句讀成什麼具體內容。",
  "suggested_fix_zh": "把 principle 拆成兩層：「耶穌的話就是字面意思，不多也不少」標 tradition_commentary，以 int.mt0538.tolstoy 為證；「不抵抗惡」另列，引 matthew.05.38-42 的 v39 原文或譯文，標 primary_text 或 translation。也可以在句中註明這是「將托爾斯泰的字面讀法套到 v39」的推論。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "title_zh「字面上一字不差地照做」",
  "problem_type": "unsupported_statement",
  "explanation_zh": "唯一的托爾斯泰證據談的是耶穌「所說的意思」（meant … what he said），屬於詮釋原則。標題卻說「一字不差地照做」，把它推進成實踐要求（完全照辦、不留例外）。提供的文本裡沒有托爾斯泰談實踐、服從或不許例外的內容。「一字不差」也暗示對 v38–42 全部指令都照辦，但 principle 只涵蓋「不抵抗惡」，與標題範圍不一致。",
  "suggested_fix_zh": "標題改成貼近證據的說法，例如「托爾斯泰：耶穌的話按字面理解，不多不少」。若要保留「照做」，需補上能支持它的托爾斯泰原文摘錄。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "known_issues_zh（空）與 interpretation_status: contested",
  "problem_type": "missing_reading",
  "explanation_zh": "此主張標為 contested，但 known_issues_zh 是空陣列。提供的文本明確有對立讀法：Augustine（int.mt0538.augustine.letter138 與 faustum：關乎內心傾向，不是外在行動）、Aquinas（隨時預備於心）、Luther（int.mt0538.luther.counsels 的「勸告而非人人皆須遵守的誡命」，以及兩國兩種律法）、CCC 2265（正當防衛可以是重大義務）。這些讀法與「字面、不多不少」直接對立。讀者看不到為什麼是 contested，也看不到托爾斯泰讀法與這些讀法的張力。此外，該筆證據只是單一短句，這點也值得註明。",
  "suggested_fix_zh": "在 known_issues_zh 補上：本主張只代表托爾斯泰一派的字面讀法，與 Augustine／Aquinas（內在傾向）、Luther（勸告與兩國）、CCC 2265（正當防衛）等讀法對立，並註明目前證據僅為一句方法論性的短引文，沒有托爾斯泰對具體行動範圍的論述。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.statement_zh「不抵抗惡」的譯法",
  "problem_type": "other",
  "explanation_zh": "希臘文 τῷ πονηρῷ 是與格，可指「惡人」或「惡（事）」。提供的譯文取人稱讀法（him who is evil），principle 卻寫成抽象的「惡」。這是未標示的選擇，而且與提供的譯文不一致。托爾斯泰的文本中也沒有說明他取哪種讀法。",
  "suggested_fix_zh": "在 principle 或 known_issues 中說明這是翻譯上的選擇，或改成與所附譯文一致的「不要抵抗惡人／作惡者」，並註明希臘文可有兩種讀法。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "scope（addressees_zh / conditions_zh 為 null，status undetermined）",
  "problem_type": "other",
  "explanation_zh": "scope 標為 undetermined 並註明「原文未說明」，大致可以接受。但 v39 原文有複數的「ὑμῖν」（對你們說），並有具體情境（被打右臉、被告、被徵用、被求借），這些是原文本身提供的資訊，並非完全沒有。把這些情境一概寫成 null 稍嫌過度保守。另一方面，托爾斯泰是否把它延伸到國家或戰爭，提供的文本沒有，所以標 undetermined 是對的。",
  "suggested_fix_zh": "可以保留 undetermined，但在 note_zh 區分「原文給了受話者（你們）與四個具體情境」和「托爾斯泰是否延伸到一般適用，提供的文本未說明」。"
 }
]
```

## Curator's stated resolution
原則只保留托爾斯泰的詮釋原則，經文內容（不抵抗）不再混入；標題由「照做」改為「照字面理解」。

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
