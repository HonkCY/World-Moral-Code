# Round-3 fix task: clm.mt0538.ccc

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.38-42",
   "candidate_ids": [
    "c4"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c4 被模型歸為 other；改為理想／勸勉。第二輪（獨立複核後）修訂：原則只保留 CCC 2262；正當防衛移到例外並改標整理者分析；適用範圍填入兩段教理各自說明的對象。"
  }
 }
}
```

## Outstanding items (2)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "N1",
  "new_issue": {
   "element": "scope.support（layer 與證據）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope 以 tradition_commentary 的 interpretive 引用 CCC 2265 的「for someone responsible for another's life」，並把「正當防衛的義務主體」寫進 addressees_zh。但 2265 的內容在這筆主張裡已被降為 curator 層的例外，也就是整理者推論，不是 CCC 對轉臉要求的限定。這樣一來，轉臉要求的適用範圍，用注疏層的標籤掛上了 2265 的對象，讀者可能以為 CCC 自己把兩者連在一起，這與例外那條的整理者標記不一致。差別很小，因為文字有分開寫成「CCC 2262 的說法」和「CCC 2265」。",
   "suggested_fix_zh": "scope.support 只用 2262 的引文支持「基督的門徒」。2265 的義務主體可以移到 exceptions 的 note_zh，或另外註明「此為整理者並置的範圍」，讓 scope 的 layer 與例外一致。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.addressees_zh / scope.support",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope 把 CCC 2265 的義務主體「對他人生命負有責任者」也列進這筆主張的適用對象，並標成 tradition_commentary／interpretive。但同一筆主張的 exceptions[0] note_zh 已承認，2265 和本段經文（5:38–42）或轉臉要求有關聯，是整理者把兩段連起來的推論，摘錄本身沒有這個連結。2265 說的對象是誰，屬於注疏層沒錯；可是把這個對象放進「本段經文／本主張的適用範圍」，靠的就是整理者的那個連結。scope 這樣標，跟 exceptions 的層級說明不一致。",
   "suggested_fix_zh": "addressees_zh 只保留「基督的門徒（CCC 2262）」。「對他人生命負有責任者」只留在 exceptions[0] 的陳述裡，不必放進 scope。如果要保留在 scope，就加 note_zh 說明這一項來自整理者把 2265 連到本段的推論，或者把這部分標成 curator 層。"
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
