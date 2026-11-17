# Re-check of revised claim: clm.mt0538.ccc

## The REVISED claim
```json
{
 "id": "clm.mt0538.ccc",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "ideal_or_exhortation",
 "title_zh": "天主教教理：門徒要轉臉、愛仇敵（另見正當防衛）",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.ccc2262",
   "int.mt0538.ccc2265"
  ],
  "community": "ic-catholic-magisterium",
  "label_zh": "天主教訓導權"
 },
 "principle": {
  "statement_zh": "基督要求門徒轉過另一邊臉、愛他們的仇敵。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.ccc2262",
     "quote": "Christ asks his disciples to turn the other cheek, to love their enemies"
    }
   ]
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "基督的門徒（CCC 2262 的說法）；正當防衛的義務主體是「對他人生命負有責任者」（CCC 2265）",
  "conditions_zh": null,
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.ccc2262",
     "quote": "Christ asks his disciples"
    },
    {
     "interpretation_id": "int.mt0538.ccc2265",
     "quote": "for someone responsible for another's life"
    }
   ]
  }
 },
 "exceptions": [
  {
   "statement_zh": "對他人生命負有責任的人，正當防衛不只是權利，還可能是嚴重的義務。把這一條看成轉臉要求的限定或例外，是整理者把 CCC 2262 與 2265 連起來的推論。",
   "support": {
    "status": "interpretive",
    "layer": "curator",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.ccc2265",
      "quote": "Legitimate defense can be not only a right but a grave duty for someone responsible for another's life"
     }
    ],
    "note_zh": "兩段摘錄各自獨立；摘錄本身沒有說 2265 是在限定 5:39。"
   }
  }
 ],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.mt0538.a",
  "clm.mt0538.augustine",
  "clm.mt0538.aquinas",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "「愛仇敵」屬 5:43–48；CCC 2262 把它和轉臉並列，所以出現在這裡。",
  "例外部分是義務語言（grave duty），和原則的勸勉類型不同。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c4 被模型歸為 other；改為理想／勸勉。第二輪（獨立複核後）修訂：原則只保留 CCC 2262；正當防衛移到例外並改標整理者分析；適用範圍填入兩段教理各自說明的對象。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "interpretation_status / known_issues_zh",
  "problem_type": "missing_reading",
  "explanation_zh": "整體標為 contested，但 known_issues_zh 是空陣列，沒有交代爭議在哪裡。提供的文本裡有明確的對立或不同讀法：奧古斯丁、阿奎那說這是內心傾向、隨時預備的心態；路德說這是給完全人的勸告，或兩個國度各有律法；施萊特海姆說劍在基督的完全之外；門諾派主張不抵抗；托爾斯泰說照字面。這些都沒有被記錄為已知爭議或替代讀法。",
  "suggested_fix_zh": "在 known_issues_zh 列出這些替代讀法，並說明本主張只代表天主教教理的讀法。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "principle.statement_zh（合併兩條教理）",
  "problem_type": "other",
  "explanation_zh": "principle 把 CCC 2262（轉臉、愛仇敵）和 CCC 2265（正當防衛可為重大義務）合成一句，用「同時」連接。兩段引文各自獨立，引文本身沒有說兩者互相限定，也沒有說 2265 是在詮釋馬太 5:38-42。這個合成是策展者的整合，卻掛在 tradition_commentary 的 interpretive 狀態下，像是教理自己的單一讀法。",
  "suggested_fix_zh": "拆成兩個主張，或註明這是策展者把兩段教理並置，不是單一引文的內容。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle.statement_zh「愛仇敵」/ segment_ids",
  "problem_type": "wrong_scope",
  "explanation_zh": "segment 是馬太 5:38-42。「愛仇敵」不在這幾節原文裡：原文講的是不抵抗惡人、轉另一邊臉、給外衣、同行二里、給予和借貸。愛仇敵屬於 5:43-44。引文只來自 CCC 的措辭，沒有說明它在對應這個 segment。主張也沒有提到原文的核心句「不要抵抗惡人」。",
  "suggested_fix_zh": "註明「愛仇敵」是 CCC 加入的鄰近經文，或補上原文的「不要抵抗惡人」，並說明 CCC 引文與此 segment 的關聯。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "exceptions[0]",
  "problem_type": "invented_content",
  "explanation_zh": "把「對他人生命負責者的正當防衛」寫成例外，但 CCC 2265 的引文沒有把它說成是馬太「轉臉」命令的例外。引文只說正當防衛可以是權利，對負責他人生命者可以是重大義務。「例外」是策展者的框架。另外，引文說正當防衛一般是權利，不限於負責者，例外的陳述把範圍縮窄了。",
  "suggested_fix_zh": "改為在 principle 或 assumptions 中標明為策展者的詮釋框架，或把狀態降為 model_inference 或 curator。如果保留，應說明正當防衛一般是權利，對負責者則加重為義務。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標為 undetermined，addressees_zh 為 null，備註「原文未說明」。但提供的文本其實有受眾線索：CCC 2262 說對象是 Christ 的 disciples；CCC 2265 說義務的主體是 someone responsible for another's life。原文是對 ὑμῖν（你們）說的。因此 addressees 並非完全無依據。",
  "suggested_fix_zh": "addressees_zh 填入「門徒」與「對他人生命負責者」，並以 tradition_commentary 引文支持；conditions 仍可標為未說明。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 6,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "claim_type 為 ideal_or_exhortation，但主張的後半是「正當防衛可為重大義務」，是義務性規範，不是勸勉或理想。整體類型只涵蓋前半。",
  "suggested_fix_zh": "拆成兩筆主張，分別標為 ideal_or_exhortation 與 duty；或改用能容納混合規範的類型，並在說明中註記。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "exceptions[0]",
  "problem_type": "layer_mislabel",
  "explanation_zh": "int.mt0538.ccc2265 的摘錄只說「正當防衛對負責他人生命者可以不只是權利，而是嚴重的義務」，完全沒有提到基督、轉臉或馬太福音 5:39，也沒有說這是不抵抗命令的例外。把它定位成「轉臉誡命的例外」，是策展者把兩段教理條文連起來所做的推論，提供的文本看不出教理本身做了這個連結。因此「例外」這層關係不能標成 tradition_commentary／interpretive，好像注疏自己這樣說。",
  "suggested_fix_zh": "把例外的 layer 改成 model_inference 或 curator，並在 note_zh 註明：CCC 2265 的摘錄本身沒有提到 Mt 5:39，『作為例外』是策展者的連結。或者在 known_issues_zh 裡記下這一點。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "principle.statement_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "principle 用「同時」把 CCC 2262（轉臉、愛仇敵）和 CCC 2265（正當防衛可為義務）合成一句，暗示訓導權把兩者當成同一條原則的兩面。但提供的兩段摘錄各自獨立，彼此之間的關係並未出現在原文裡。此外，正當防衛已經另外列在 exceptions，principle 裡再放一次，等於把例外併進原則，造成重複，也讓原則的內容超出 2262 的摘錄。",
  "suggested_fix_zh": "principle 只保留 CCC 2262 支持的部分：「基督要求門徒轉臉、愛仇敵」。正當防衛義務只放在 exceptions（並依上一條調整 layer），不要用「同時」把兩者串起來。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.statement_zh（愛仇敵）",
  "problem_type": "wrong_scope",
  "explanation_zh": "這筆主張只掛在段落 matthew.05.38-42，而這幾節的原文和譯文都只講轉臉、讓外衣、多走一里、給求的人，沒有「愛仇敵」（那屬於 5:43-48）。愛仇敵只出現在 CCC 2262 的注疏摘錄裡。寫進這段的原則雖然有注疏佐證，但會讓人以為本段經文本身包含愛仇敵。",
  "suggested_fix_zh": "在 note_zh 或 known_issues_zh 註明：「愛仇敵」來自 CCC 2262 的概括，不在本段經文（5:38-42）裡；或在 principle 中刪掉這一項，改掛到 5:43-48 的段落。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標為 undetermined，note 寫「原文未說明」，但提供的文本其實有界定對象和條件：CCC 2262 明說對象是「his disciples」（祂的門徒）；原文 v.39 的對象是「ὑμῖν／you」（聽眾）；CCC 2265 把正當防衛的義務限定在「someone responsible for another's life」。因為這筆主張的 basis 是訓導權詮釋，對象至少可以根據 2262 填成「基督的門徒」。",
  "suggested_fix_zh": "addressees_zh 填「基督的門徒」，status 設為 interpretive、layer 設為 tradition_commentary，證據引用 CCC 2262 的「Christ asks his disciples」。note_zh 改成實際情況，不要寫「原文未說明」。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "claim_type",
  "problem_type": "classification",
  "explanation_zh": "claim_type 是 ideal_or_exhortation。這對轉臉的部分站得住（「Christ asks」）。但 principle 同時納入 CCC 2265 的「grave duty」，那是明確的義務語言，不是勸勉。把兩者合併後，單一的 ideal_or_exhortation 就涵蓋不了「嚴重的義務」這個成分。",
  "suggested_fix_zh": "依第二條把正當防衛義務移出 principle，讓 principle 只剩勸勉性質的轉臉／愛仇敵。如果要保留合併，就在 known_issues_zh 註明：其中一個成分屬於義務性規範。"
 }
]
```

## Curator's stated resolution
原則只保留 CCC 2262；正當防衛移到例外並改標整理者分析；適用範圍填入兩段教理各自說明的對象。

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
