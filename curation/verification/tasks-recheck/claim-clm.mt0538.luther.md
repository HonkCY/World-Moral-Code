# Re-check of revised claim: clm.mt0538.luther

## The REVISED claim
```json
{
 "id": "clm.mt0538.luther",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "other",
 "title_zh": "路德：兩類人、兩種法",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.luther"
  ],
  "community": "ic-luther-two-kingdoms",
  "label_zh": "路德"
 },
 "principle": {
  "statement_zh": "亞當的子孫分為兩類——在基督之下屬上帝國的人，與在政權之下屬世界國的人；這兩類人有兩種法。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.luther",
     "quote": "the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law"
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
   "note_zh": "這段話和 5:38–42「不抵抗」的關係——不抵抗屬於哪一種法、適用於誰——所附摘錄沒有說明，需要更長的原文才能確定。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "undeterminable",
 "alternatives": [
  "clm.mt0538.a",
  "clm.mt0538.augustine",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "路德文中提到的「給完全者的勸諭」讀法（int.mt0538.luther.counsels）沒有建立為主張：本摘錄只有一句；依 notes/05a，這是路德轉述並批評的對方讀法，但本輪沒有找到持此說者的一手文獻。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c5 誠實地判為「摘錄太短、無法確定」；整理者同意，不用研究筆記的轉述補上內容。第二輪（獨立複核後）修訂：原則改引完整句子並標為需詮釋（路德確實這樣說）；無法判定的部分（與本段經文的關係）移到適用範圍；修正主詞（是兩類人有兩種法，不是兩個國度）。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "known_issues_zh（路德「轉述並批評」「論戰性轉述」）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "所附 int.mt0538.luther.counsels 只有一句殘句：「not as precepts binding on all Christians alike but as mere counsels for the perfect」。這段文字沒有顯示路德在轉述他人，也沒有顯示他在批評，更看不出語氣是論戰性的。「路德轉述並批評」和「論戰性轉述」這兩個定性，提供的原文都沒有支持。這句殘句也可能是路德自己的主張，或是他對某種讀法的描述。另外，「沒有找到持此說者的一手文獻」說的是搜尋過程，不是原文內容，這裡沒有任何材料可以核對。",
  "suggested_fix_zh": "改成只描述殘句本身，例如「int.mt0538.luther.counsels 的殘句把這些勸諭描述為給完全者的勸告，而不是對所有基督徒同樣有約束力的誡命；它的語境（路德是自己主張，還是轉述他人）在現有摘錄中無法確定」。刪去「批評」「論戰性」等語境判斷，或標明這是 curator 的推測。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "segment_ids 與 principle.support.evidence 的對應",
  "problem_type": "wrong_scope",
  "explanation_zh": "主張掛在 matthew.05.38-42 之下，但唯一的證據引文（「have two kinds of law」）完全沒有提到馬太福音 5:38-42、不抵抗、「不要抵抗惡人」或任何一節經文。從提供的原文看不出這句話是路德對此段經文的詮釋。這個連結只靠 interpretation_id 和策展設定，引文本身沒有支持。principle 的括號雖然承認「不抵抗屬於哪一種……無法確定」，但這等於承認本主張並沒有回答該段經文，只是路德整體神學的一句話。",
  "suggested_fix_zh": "在 note_zh 或 known_issues_zh 明說：這句引文本身沒有提到馬太 5:38-42，它與該段的關聯來自 int.mt0538.luther 的歸屬，而不是引文內容。或者把主張改述為「路德另一處的兩種法說法」，不要放進這段經文的詮釋主張。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle.statement_zh 與 support.status / interpretation_status",
  "problem_type": "status_underclaim",
  "explanation_zh": "statement 的核心部分（兩類亞當子孫、一類在基督之下的上帝國、一類在政權之下的世界國、有兩種法）與引文逐字對應，在「路德說了什麼」這個層面其實是 explicit。status 整體標 undetermined，是把「這句話如何應用到 Mt 5:38-42」的不確定性，壓到整個命題上。另外，principle 的 status 寫 undetermined，而 interpretation_status 寫 undeterminable，兩個詞不一致，意思也不同（尚未確定與無法確定）。statement 還把括號裡的策展說明混進正文，使得命題與 curator 註記沒有分開。",
  "suggested_fix_zh": "把命題拆成兩部分。「路德主張兩國度、兩種法」可標為 explicit，layer 為 tradition_commentary。「它如何適用於不抵抗、適用於誰」另列為 undetermined，放進 note 或單獨欄位。括號內的說明移出 statement_zh。統一 interpretation_status 與 status 的詞彙。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "scope.support（note_zh「原文未說明」）",
  "problem_type": "other",
  "explanation_zh": "scope 標為 layer=curator、evidence 為空，只寫「原文未說明」。實際上提供的只是路德的一句殘句，並非完整文本，所以只能說「所附摘錄未說明」，不能說「原文未說明」，後者暗示整段原文都沒有交代。這是輕微的措辭過度，不影響結論。",
  "suggested_fix_zh": "把 note_zh 改為「所附摘錄未說明適用對象與條件」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "principle.support.evidence",
  "problem_type": "other",
  "explanation_zh": "引用的證據只有片段「have two kinds of law」，但主張內容還包括「亞當的子孫分兩類」「基督之下的上帝國」「政權之下的世界國」。這些內容都出自 int.mt0538.luther 的完整句子，不在被引用的片段裡。只看 evidence 欄位，無法核對主張的大部分內容。",
  "suggested_fix_zh": "把 quote 改成完整句子：「the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh",
  "problem_type": "other",
  "explanation_zh": "原文的主詞是「the two classes of Adam's children」，也就是這兩類人有兩種法。中文寫成「分屬……上帝國與……世界國，兩者有兩種法」，「兩者」緊接在兩個國度後面，容易被讀成兩個國度各有一種法。這樣主詞就從兩類人變成了兩個國度，和原文有細微出入。",
  "suggested_fix_zh": "改成「亞當的子孫分為兩類：在基督之下屬上帝國的，以及在政權之下屬世界國的；這兩類人有兩種法。」"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.status",
  "problem_type": "status_underclaim",
  "explanation_zh": "主張第一句（兩類人、兩個國度、兩種法）在 int.mt0538.luther 中逐字可見，在 tradition_commentary 層級屬於明確內容。真正無法判定的，是這段話和太 5:38-42「不抵抗」的關係。這段摘錄完全沒有提到該經文，也沒有說明不抵抗屬於哪一種法。現在整條標成 undetermined，把「路德說了什麼」（明確）和「這句話如何解讀本段經文」（無法判定）混成一件事。",
  "suggested_fix_zh": "保留 undetermined 也可以，但要在 note_zh 寫明：第一句是路德明文，在注疏層級屬 explicit；不確定的只是它和太 5:39 的關聯，以及不抵抗屬於哪一國度的法。另一個做法是把兩者拆開標示。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "known_issues_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "known_issues 說「給完全者的勸諭」這個讀法是「路德轉述並批評」的。但提供的 int.mt0538.luther.counsels 只有「not as precepts binding on all Christians alike but as mere counsels for the perfect」一句，看不出是誰的說法，也看不出路德在批評它。「轉述並批評」這個說法無法從提供的文本核實。",
  "suggested_fix_zh": "改成「int.mt0538.luther.counsels 摘錄提到『給完全者的勸諭』讀法；就本輪摘錄而言，無法確認原持論者是誰，也無法確認路德的評價」。或者補上能顯示路德批評立場的原文摘錄。"
 }
]
```

## Curator's stated resolution
原則改引完整句子並標為需詮釋（路德確實這樣說）；無法判定的部分（與本段經文的關係）移到適用範圍；修正主詞（是兩類人有兩種法，不是兩個國度）。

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
