# Round-3 fix task: clm.mt0538.augustine

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.38-42",
   "candidate_ids": [
    "c3"
   ],
   "relation_to_candidates": "split"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c3 合併了奧古斯丁與阿奎那；兩者屬不同詮釋社群，拆成兩筆。第二輪（獨立複核後）修訂：刪去「（忍耐與善意）」；標題改為比較語氣；分別標出兩處引文的語氣。"
  }
 }
}
```

## Outstanding items (2)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "principle.support.evidence",
   "problem_type": "other",
   "explanation_zh": "兩段摘錄都只是片段。letter138 的 \"these precepts\" 在提供的文字裡，沒有明確指出是哪些誡命；faustum 的 \"what is here required\" 也沒有標明是指太 5:38-42 的哪一部分。單憑提供的材料，無法驗證這兩句確實是針對本段（轉臉、讓外衣、同走二里、借貸），而不是針對登山寶訓的其他部分。",
   "suggested_fix_zh": "在 evidence 補上摘錄所在的出處位置（書信編號與章節、《駁浮士德》卷次），或附上包含指涉對象的上下文，讓「these precepts」指的是太 5:38-42 這一點可以查核。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 已經坦白說明：摘錄沒有寫出經節，指涉對象是依詮釋紀錄的出處位置判斷。但 evidence 沒有補上更細的位置（例如書信 138 的章節、《駁福斯德》第 22 卷的段落），也沒有附上能顯示指涉對象的上下文。詮釋紀錄裡的位置只是整頁網址，單憑提供的材料仍然無法驗證 these precepts／what is here required 是指太 5:38-42 的哪一部分。問題已揭露，但還沒有讓人能夠查核。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "策展者沒有在 evidence 裡補章節或上下文，只在 known_issues_zh 說明指涉依據是詮釋紀錄的出處位置。透明度有提高。但就提供的材料看，location 只是 newadvent 網址，沒有經節資訊，所以「these precepts 指本段」仍無法從文本直接核對。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "known_issues_zh 第二條",
   "problem_type": "unsupported_statement",
   "explanation_zh": "這條說 these precepts／what is here required 指本段經文，「依據是詮釋紀錄所記的出處位置」。但提供的材料裡，兩筆詮釋的 location 只是 newadvent 網址，沒有顯示經節或章節對應 Mt 5:38-42。摘錄本身也沒有指涉對象。所以這句只是把對應關係的依據說成有出處，讀者卻查不到。",
   "suggested_fix_zh": "改寫成「摘錄的指涉對象由策展者依詮釋紀錄對應到本段，摘錄與所附網址均未明示經節」，或在詮釋紀錄補上書信與《駁福斯德》的章節編號。這是輕微問題，不影響主張本身的忠實度。"
  }
 }
]
```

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
