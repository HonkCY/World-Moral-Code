# Re-check of revised claim: clm.mt0538.aquinas

## The REVISED claim
```json
{
 "id": "clm.mt0538.aquinas",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "virtue_or_character",
 "title_zh": "阿奎那：心志上常備遵行；為公共善有時須另行行動",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.aquinas"
  ],
  "community": "ic-thomist",
  "label_zh": "阿奎那"
 },
 "principle": {
  "statement_zh": "這類誡命應當隨時存於心志的預備中：準備好遵行，必要時不抵抗、不自衛。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.aquinas",
     "quote": "should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense"
    }
   ],
   "note_zh": "引文的主詞在摘錄之前；依出處（《神學大全》論戰爭一節）指的是 5:39 這類誡命，摘錄本身沒有寫出。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": null,
  "conditions_zh": "心志上常備；外在行動可依公共善調整",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.aquinas",
     "quote": "should always be borne in readiness of mind"
    }
   ]
  }
 },
 "exceptions": [
  {
   "statement_zh": "為了公共善，或為了交戰對象的益處，有時必須採取不同的行動。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.mt0538.aquinas",
      "quote": "Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting."
     }
    ]
   }
  }
 ],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.mt0538.a",
  "clm.mt0538.augustine",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "類型標為德性／態度只涵蓋原則；例外談的是行動的許可，單一類型無法同時表達。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "由候選 c3 拆出。第二輪（獨立複核後）修訂：詮釋紀錄改存經即時核對的完整句子，例外因此有了引文支持（先前只有前半句）；原則不再重複例外內容。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "exceptions[0]（為公共善有時必須採取不同行動）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "此例外所附的唯一證據引文是「should always be borne in readiness of mind」。這句只談心志上的常備，完全沒有「為公共善」或「採取不同行動」的內容。提供的 int.mt0538.aquinas 摘錄也只有這一句。support 裡的 note 自承完整句在 notes/05a，不在本次可核對的材料中，所以引文與陳述不對應，狀態標為 interpretive 超出了可核對的證據。",
  "suggested_fix_zh": "把例外的 evidence 換成真正含「Nevertheless it is necessary sometimes for a man to act otherwise for the common good」的已核對引文，並補進 int.mt0538.aquinas 的摘錄。補不進去的話，就把狀態降為 unsupported 或 undetermined，並註明引文尚未入庫。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "exceptions[0].statement_zh 中的「（或交戰對象的益處）」",
  "problem_type": "invented_content",
  "explanation_zh": "提供的文本中沒有任何地方提到「交戰對象的益處」。note 裡引用的完整句也只到「for the common good」。這個括號補充在可核對材料裡沒有依據，像是從別處帶入或由整理者補寫。",
  "suggested_fix_zh": "刪除此括號補充。若確實出自阿奎那原句，須把含該語句的引文放進 evidence，再保留。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "principle.statement_zh 後半（但為了公共善，有時必須採取不同的行動）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "原則的證據只有「should always be borne in readiness of mind」，只支持前半「常存於心、隨時準備」。後半的公共善例外與 exceptions 重複，且同樣沒有引文支持。這等於把例外併入原則，又在原則層用同一句短引文背書。",
  "suggested_fix_zh": "principle 只保留前半句「這類誡命要常存於心、隨時準備」，把公共善例外放在 exceptions，各配對應引文。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.statement_zh「這類誡命」「隨時準備遵行」",
  "problem_type": "other",
  "explanation_zh": "引文是被動語態且沒有主詞，「這類誡命」要靠上下文補。「readiness of mind」是心志的預備，「遵行」略微把它推向行為層。提供的材料沒有說明這句指的是哪些誡命，或是否指向馬太5:38-42。",
  "suggested_fix_zh": "在 note 中說明主詞是整理者依上下文補的。把「隨時準備遵行」改成較貼近原文的「心志上隨時預備」。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "interpretation_status: contested 與 claim_type: virtue_or_character",
  "problem_type": "classification",
  "explanation_zh": "這筆主張只含阿奎那一條注疏，提供的材料沒有顯示阿奎那這個讀法本身有彼此衝突的解釋。「contested」比較像是整個經段在不同傳統間有分歧（奧古斯丁、路德、托爾斯泰等），不是這筆主張的屬性。此外，例外部分談的是行動的許可，不是品格，單用 virtue_or_character 無法涵蓋，這點與上面的合併問題相關。",
  "suggested_fix_zh": "說明 contested 指的是經段層級的詮釋分歧，或改為 interpretive。若保留例外，考慮把它拆成獨立主張，另標 claim_type。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "exceptions[0]",
  "problem_type": "unsupported_statement",
  "explanation_zh": "例外的內容是「為了公共善（或交戰對象的益處），有時必須採取不同的行動」，但附上的唯一證據是「should always be borne in readiness of mind」。這句只講內心要常存準備，完全沒有提到公共善、要採取不同行動，也沒有任何例外。note_zh 承認完整句子只在 notes/05a，本紀錄沒有收錄。所以照提供的材料看，這條例外沒有依據，引文和陳述也對不上。",
  "suggested_fix_zh": "把收錄的引文換成真正說到例外的那句，也就是「Nevertheless it is necessary sometimes for a man to act otherwise for the common good」，並重新逐字核對原文。如果無法收錄，就把 status 降為 unsupported 或 undetermined，不要拿一句不相干的引文標成 interpretive。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "exceptions[0].statement_zh（「或交戰對象的益處」）",
  "problem_type": "invented_content",
  "explanation_zh": "括號中的「或交戰對象的益處」，在提供的所有文本裡都找不到，連 note_zh 引的那句完整英文也沒有提到交戰對象。照現有材料看，這是多加的內容。",
  "suggested_fix_zh": "刪掉「或交戰對象的益處」。如果阿奎那原文確實這樣說，就逐字收錄那段原文作為證據，再把它加回來。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.statement_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "原則陳述把兩件事合成一句：前半「常存於心、隨時準備遵行」，有 readiness of mind 這句引文支持；後半「但為了公共善，有時必須採取不同的行動」，在提供的引文裡沒有根據，又和 exceptions 重複。這樣整句看起來都有同一條引文支持，其實後半沒有。",
  "suggested_fix_zh": "principle 只保留引文能支持的前半，例如「這類誡命應常存於心、隨時準備遵行」。公共善的部分只放在 exceptions，並附上它自己的引文。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "principle.statement_zh（「這類誡命」）",
  "problem_type": "wrong_scope",
  "explanation_zh": "收錄的引文沒有主詞，「should always be borne...」沒說是什麼東西。陳述直接寫「這類誡命」，等於認定它指的就是馬太福音 5:38-42 這幾條。從提供的片段看不出這一點，是策展人自己補上的連結。",
  "suggested_fix_zh": "收錄含主詞的較長引文，或在 note_zh 說明「這類誡命」對應 5:39-42，是根據上下文推斷，屬於 curator 或 model_inference 層級。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 5,
  "element": "scope",
  "problem_type": "status_underclaim",
  "explanation_zh": "scope 標成 undetermined，note_zh 寫「原文未說明」。但這筆主張本身就是阿奎那的詮釋，而「readiness of mind」本身就是一種範圍界定：誡命約束的是內心的準備，不是在任何情況下都要做出外在行為。這和奧古斯丁「inward disposition」那類讀法相近。只看經文本身，說「原文未說明」沒錯；但這筆主張的層級是 tradition_commentary，這樣寫等於忽略了注疏本來就限定了範圍。",
  "suggested_fix_zh": "在 scope.conditions_zh 寫明：依阿奎那，誡命主要約束內心的準備；layer 標 tradition_commentary，status 標 interpretive，證據用同一句引文。note_zh 改成說明經文本身沒有限定範圍，範圍是阿奎那的詮釋給的。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 6,
  "element": "title_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "標題「為公共善可另行行動」把主張的重點放在公共善例外上，但這一點在提供的材料裡完全沒有引文支持。標題因此誇大了已驗證的內容。",
  "suggested_fix_zh": "在例外取得可驗證的引文之前，把標題改成只反映已驗證的部分，例如「阿奎那：此類誡命應常備於心」。"
 }
]
```

## Curator's stated resolution
詮釋紀錄改存經即時核對的完整句子，例外因此有了引文支持（先前只有前半句）；原則不再重複例外內容。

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
