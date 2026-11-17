# Round-3 fix task: clm.mt0538.aquinas

## Current claim (data/claims, exactly as stored)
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
   "notes_zh": "由候選 c3 拆出。第二輪（獨立複核後）修訂：詮釋紀錄改存經即時核對的完整句子，例外因此有了引文支持（先前只有前半句）；原則不再重複例外內容。"
  }
 }
}
```

## Outstanding items (7)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "principle.statement_zh（「這類誡命」）",
   "problem_type": "wrong_scope",
   "explanation_zh": "收錄的引文沒有主詞，「should always be borne...」沒說是什麼東西。陳述直接寫「這類誡命」，等於認定它指的就是馬太福音 5:38-42 這幾條。從提供的片段看不出這一點，是策展人自己補上的連結。",
   "suggested_fix_zh": "收錄含主詞的較長引文，或在 note_zh 說明「這類誡命」對應 5:39-42，是根據上下文推斷，屬於 curator 或 model_inference 層級。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已承認主詞是摘錄之外補的，也標示這是依出處所知。但「指 5:39 這類誡命」在提供的材料裡無法核對，note 沒有標明這是整理者的補充，只說「依出處」。這比原先好，但沒有完全按建議處理，因為這個連結仍然沒有放進能核對的引文。"
   },
   {
    "status": "fixed",
    "comment_zh": "沒有收含主詞的較長引文，但 note_zh 明說主詞在摘錄之前、是依出處上下文判斷指 5:39 這類誡命、摘錄本身沒有寫出。這等於採用了建議中的第二個做法，把補上的連結標清楚了。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "principle.statement_zh「這類誡命」「隨時準備遵行」",
   "problem_type": "other",
   "explanation_zh": "引文是被動語態且沒有主詞，「這類誡命」要靠上下文補。「readiness of mind」是心志的預備，「遵行」略微把它推向行為層。提供的材料沒有說明這句指的是哪些誡命，或是否指向馬太5:38-42。",
   "suggested_fix_zh": "在 note 中說明主詞是整理者依上下文補的。把「隨時準備遵行」改成較貼近原文的「心志上隨時預備」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "note_zh 已說明引文主詞在摘錄之前，這一點補上了。但 note 又斷言「依出處指的是 5:39 這類誡命」，提供的材料只有網址和引文本身，沒有任何內容可核對這個指涉。「遵行」則可以接受，因為引文有「ready to obey them」。"
   },
   {
    "status": "fixed",
    "comment_zh": "note_zh 已說明主詞在摘錄之前、摘錄本身沒有寫出，是依出處上下文補的。陳述改成「存於心志的預備中：準備好遵行」，「遵行」對應原文的 ready to obey them，沒有超出原文。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "interpretation_status: contested 與 claim_type: virtue_or_character",
   "problem_type": "classification",
   "explanation_zh": "這筆主張只含阿奎那一條注疏，提供的材料沒有顯示阿奎那這個讀法本身有彼此衝突的解釋。「contested」比較像是整個經段在不同傳統間有分歧（奧古斯丁、路德、托爾斯泰等），不是這筆主張的屬性。此外，例外部分談的是行動的許可，不是品格，單用 virtue_or_character 無法涵蓋，這點與上面的合併問題相關。",
   "suggested_fix_zh": "說明 contested 指的是經段層級的詮釋分歧，或改為 interpretive。若保留例外，考慮把它拆成獨立主張，另標 claim_type。"
  },
  "recheck": [
   {
    "status": "declined_justified",
    "comment_zh": "contested 與 virtue_or_character 都沒有改。但 known_issues_zh 說明了：爭點是經段層級的詮釋分歧（alternatives 也列出其他傳統），而 claim_type 單一類型無法同時涵蓋原則與例外。理由寫明了，也沒有誤導。也可以視為只部分處理，因為沒有把例外拆成獨立主張。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues 第一條說明了 contested 指的是經段層級的三條爭點，並連到其他讀法，這部分解決了。claim_type 的問題只在 known_issues 第二條承認「單一類型無法同時表達」，例外沒有拆成獨立主張，也沒說明為什麼不拆。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "principle.support.note_zh（「依出處（《神學大全》論戰爭一節）指的是 5:39 這類誡命」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "提供的材料裡，int.mt0538.aquinas 只有網址和引文。引文本身沒有提到馬太 5:39，也沒有提到這是《神學大全》哪一節。note 把這兩點當作出處已知的事實來陳述，在可核對材料中沒有根據。它又位於 tradition_commentary 層，讀者會以為是注疏本身所說。這個指涉由整理者依出處補上，不是引文內容。",
   "suggested_fix_zh": "note 改為說明這是整理者依出處上下文推定的指涉，可標為 curator 補充。更好的做法是把含主詞的前一句，即指涉 5:39 的那句，一併收進 int.mt0538.aquinas 的引文，讓指涉能核對。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.conditions_zh（「外在行動可依公共善調整」）與 scope.support.evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "scope 的證據只有「should always be borne in readiness of mind」，只支持「心志上常備」。後半「外在行動可依公共善調整」靠的是例外那句引文，不是 scope 所附的證據。「心志／外在行動」這組對比是整理者的概括，引文沒有明說。此外，這個後半又重複了 exceptions 的內容，剛好是本次修訂想從原則中去掉的重複。它也漏掉「交戰對象的益處」。",
   "suggested_fix_zh": "conditions_zh 只保留引文能支持的「心志上常備」。若要保留後半，就把例外那句引文也列入 scope 的 evidence，並說明「外在行動」是整理者的概括。或者直接刪掉，改在 exceptions 中表達。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.conditions_zh 後半「外在行動可依公共善調整」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "scope.support.evidence 只引了「should always be borne in readiness of mind」。這句只支持前半「心志上常備」。後半談外在行動依公共善改變，依據是第二句（Nevertheless... act otherwise for the common good），但 scope 的 evidence 沒有收這句。此外，這裡只寫公共善，漏了原文另一個理由：交戰對象的益處。",
   "suggested_fix_zh": "在 scope.support.evidence 加上「Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting.」，或把後半刪掉，只留給 exceptions 表達。若保留後半，補上「或交戰對象的益處」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope.conditions_zh「可依公共善調整」與 known_issues_zh 第二條「例外談的是行動的許可」",
   "problem_type": "mistranslation",
   "explanation_zh": "原文是「it is necessary sometimes for a man to act otherwise」，講的是有時「必須」另行行動，不是只「可以」或「被允許」。exceptions[0] 和 title_zh 都正確寫成「必須／須」，但 scope 寫「可…調整」，known_issues 寫「行動的許可」，都把必要性降成了許可。同一筆主張的元素之間因此不一致。",
   "suggested_fix_zh": "scope.conditions_zh 改成「外在行動有時須依公共善（或交戰對象的益處）另行」。known_issues 第二條把「行動的許可」改成「何時須採取不同的外在行動」之類的說法，與原文的 necessary 一致。"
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
