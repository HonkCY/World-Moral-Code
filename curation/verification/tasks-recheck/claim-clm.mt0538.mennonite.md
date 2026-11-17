# Re-check of revised claim: clm.mt0538.mennonite

## The REVISED claim
```json
{
 "id": "clm.mt0538.mennonite",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "action_prohibition",
 "title_zh": "門諾會：即使面對暴力與戰爭也不抵抗",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.mennonite"
  ],
  "community": "ic-mennonite-church-usa",
  "label_zh": "美國門諾會（1995）"
 },
 "principle": {
  "statement_zh": "跟隨基督走和平之路：行公義、促成和好，即使面對暴力與戰爭也實踐不抵抗。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.mennonite",
     "quote": "we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "信綱中的「我們」（認信此信綱者）",
  "conditions_zh": "包括暴力與戰爭的情境",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.mennonite",
     "quote": "we follow Christ"
    },
    {
     "interpretation_id": "int.mt0538.mennonite",
     "quote": "even in the face of violence and warfare"
    }
   ]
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
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "「美國門諾會（1995）」的年份與文獻名來自登錄表與來源網址（信綱第 22 條），不在摘錄文字中。",
  "引文是正面的「實踐不抵抗」；歸為行為禁止是整理者的轉寫。",
  "摘錄沒有引出 5:38–42；把它當成本段經文的詮釋，依據的是信綱該條的主題，摘錄本身沒有寫出經節。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c7 合併了門諾會與托爾斯泰；前者是教會的正式信綱，後者是個人的讀法，拆成兩筆。Schleitheim 信條（候選 c8）本輪未另立主張。第二輪（獨立複核後）修訂：詮釋紀錄改存完整子句，「跟隨基督走和平之路」因此有了引文；受話者改為信綱的「我們」。"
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
  "explanation_zh": "陳述中的「跟隨基督走和平之路」在唯一的證據引文 'practicing nonresistance even in the face of violence and warfare' 裡找不到，提供的文本也沒有「和平之路」或「跟隨基督」的字樣。這部分是策展者補上的。引文只支持「即使面對暴力與戰爭也實踐不抵抗」。",
  "suggested_fix_zh": "把 statement_zh 縮到引文能支持的範圍，例如「即使面對暴力與戰爭也實踐不抵抗」。若要保留「跟隨基督走和平之路」，就補上含該語句的引文，或標註為策展者補充。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "scope.addressees_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "addressees_zh 寫「門諾會信徒」，並標為 interpretive、tradition_commentary，證據引文卻是 'even in the face of violence and warfare'，只涉及情境，沒有說明適用對象。「門諾會信徒」是從 community 欄位推出來的，引文並未明說。",
  "suggested_fix_zh": "把 addressees 改標為 curator 或 model_inference 層級，或補上明確說明適用對象的引文。也可以只保留 conditions_zh 的支持關係。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "interpretation_status / known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "claim 標為 contested，但 known_issues_zh 是空的，justifications 和 assumptions 也是空的。提供的材料裡有對立的讀法：奧古斯丁和阿奎那把這段讀成內在心志，不是外在行動；路德把它讀成只是給完全人的勸告，並區分兩個國度；施萊特海姆說刀劍在基督的完全之外為神所設；教理書 2265 說正當防衛可以是重大義務。這些都沒有被記錄，讀者看不出「contested」的依據。",
  "suggested_fix_zh": "在 known_issues_zh 加註：同一段經文有內在心志說（奧古斯丁、阿奎那）、勸告說（路德）、兩國說與正當防衛說（路德、教理書 2265）等對立讀法，門諾會的字面不抵抗只是其中一種。也可以改用 competing_interpretation_ids 指向這些條目。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "reading.label_zh / community",
  "problem_type": "unsupported_statement",
  "explanation_zh": "label_zh 標「美國門諾會（1995）」，提供的文本只有一句引文，沒有出現年份 1995，也沒有出現文獻或組織名稱。這個標示在本任務材料內無法核對。",
  "suggested_fix_zh": "確認 int.mt0538.mennonite 的來源後端（例如 1995 年信仰告白）是否真的有記錄。若有，在引文裡附上出處。若無法核對，就在 known_issues 註明來源待查。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.statement_zh",
  "problem_type": "invented_content",
  "explanation_zh": "陳述前半「跟隨基督走和平之路」在提供的門諾會摘錄（int.mt0538.mennonite：\"practicing nonresistance even in the face of violence and warfare\"）中找不到。摘錄沒有提到「跟隨基督」，也沒有提到「和平之路」。這半句可能來自完整的信仰告白，但本次審核材料無法證實。它實際上把一個理由（效法基督）寫進原則，而 justifications 欄又是空的，證據結構前後不一致。",
  "suggested_fix_zh": "把陳述改為只反映引文的「即使面對暴力與戰爭，也實踐不抵抗」。如果要保留「跟隨基督走和平之路」，就補上含這句話的門諾會原文，放進 justifications 並附上引文；補不到就刪掉。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "scope.addressees_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "addressees 寫成「門諾會信徒」，但引用的證據只有 \"even in the face of violence and warfare\"，這句講的是適用情境，沒有說明對象。摘錄沒有說不抵抗只約束門諾會信徒；這類告白文本通常把它當作所有基督門徒的要求。把對象限縮為門諾會信徒，是策展者自己的推論，卻標成 tradition_commentary 層級的 interpretive。",
  "suggested_fix_zh": "把 addressees 改為「門諾會傳統所理解的基督門徒（依此告白，在提供的摘錄中未明言）」，或拆成兩部分：conditions 留在 tradition_commentary，addressees 另標為 curator 或 model_inference 層級。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "known_issues_zh / interpretation_status",
  "problem_type": "missing_reading",
  "explanation_zh": "interpretation_status 標為 contested 是正確的，但 known_issues_zh 是空的。同一份材料裡就有直接衝突的讀法：CCC 2265 說正當防衛「不僅是權利，也可能是嚴重的義務」；奧古斯丁與阿奎那把這段讀成內在心態，而非外在行為；路德區分兩個國度，並反對把它當作「完全者的勸告」；Schleitheim 認為刀劍是「在基督的完全之外」由神設立的。這些讀法顯示「暴力與戰爭中也不抵抗」是有爭議的延伸，但這筆主張沒有指出爭議所在。",
  "suggested_fix_zh": "在 known_issues_zh 註明：馬太福音 5:39 原文（μὴ ἀντιστῆναι τῷ πονηρῷ）只談個人受辱、被告、被強迫、被借貸的情境，沒有提到戰爭；延伸到戰爭是門諾會的詮釋。並列出與天主教（CCC 2265）、奧古斯丁和阿奎那（內在心態說）、路德（兩國論）的對立。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "segment linkage (segment_ids ↔ int.mt0538.mennonite)",
  "problem_type": "other",
  "explanation_zh": "提供的門諾會摘錄完全沒有提到馬太福音 5:38–42 或「轉臉」等字句。從摘錄本身看不出這是在詮釋這段經文；兩者的連結來自策展者的歸類。所以這筆主張隱含「門諾會此條是 Mt 5:38–42 的詮釋」的前提，卻沒有寫明。",
  "suggested_fix_zh": "在 known_issues_zh 或 assumptions 註明：這段摘錄與 Mt 5:38–42 的連結由策展者建立；如果有引用這段經文的完整告白條文或經文索引，就補為證據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "引文的措辭是正面的「實踐不抵抗」（practicing nonresistance），比較接近要求實踐某種生活方式。列為 action_prohibition（禁止抵抗）在邏輯上說得通，但把正面的實踐轉寫成禁令，是一次輕微的重新框架。",
  "suggested_fix_zh": "可以保留 action_prohibition，但在 known_issues_zh 註明原文是正面的實踐表述；或依 schema 改用表示要求實踐或生活方式的類型。"
 }
]
```

## Curator's stated resolution
詮釋紀錄改存完整子句，「跟隨基督走和平之路」因此有了引文；受話者改為信綱的「我們」。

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
