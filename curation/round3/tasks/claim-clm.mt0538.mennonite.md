# Round-3 fix task: clm.mt0538.mennonite

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.38-42",
   "candidate_ids": [
    "c7"
   ],
   "relation_to_candidates": "split"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c7 合併了門諾會與托爾斯泰；前者是教會的正式信綱，後者是個人的讀法，拆成兩筆。Schleitheim 信條（候選 c8）本輪未另立主張。第二輪（獨立複核後）修訂：詮釋紀錄改存完整子句，「跟隨基督走和平之路」因此有了引文；受話者改為信綱的「我們」。"
  }
 }
}
```

## Outstanding items (5)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-sonnet-5-5-4",
  "first_round_finding": {
   "element": "reading.label_zh / community",
   "problem_type": "unsupported_statement",
   "explanation_zh": "label_zh 標「美國門諾會（1995）」，提供的文本只有一句引文，沒有出現年份 1995，也沒有出現文獻或組織名稱。這個標示在本任務材料內無法核對。",
   "suggested_fix_zh": "確認 int.mt0538.mennonite 的來源後端（例如 1995 年信仰告白）是否真的有記錄。若有，在引文裡附上出處。若無法核對，就在 known_issues 註明來源待查。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "known_issues_zh 已加註年份與文獻名不在摘錄中，並說明來自登錄表與來源網址，來源待查的問題算是處理了。不過所附網址（mennoniteusa.org/.../peace-justice-and-nonresistance/）本身沒有 1995 字樣，說年份「來自來源網址」在提供的材料內仍無法核對，詳見新問題。"
   },
   {
    "status": "fixed",
    "comment_zh": "known_issues_zh 第 2 條已說明：年份 1995 與文獻名來自登錄表和來源網址（信綱第 22 條），不在摘錄文字中。來源標注的 interpreter（《門諾觀點信綱》第 22 條）和網址（mennoniteusa.org）也與這個說明一致。在材料限制內，這是合理的揭露。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "known_issues_zh[1]（年份與文獻名的出處說明）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "註記說「1995」與文獻名「來自登錄表與來源網址」。提供的來源網址是 mennoniteusa.org/who-are-mennonites/what-we-believe/confession-of-faith/peace-justice-and-nonresistance/，路徑裡沒有年份。登錄表的 interpreter 欄只有《門諾觀點信綱》第 22 條，也沒有年份。所以「年份來自來源網址」在提供的材料中無法確認，這句出處說明本身略有過度宣稱。",
   "suggested_fix_zh": "改成「年份（1995）為整理者依登錄表或外部資料補入，來源網址與摘錄均未直接顯示」。如果實際上來自網頁內文，就說明是網頁哪一處。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "claim_type 與 principle.statement_zh",
   "problem_type": "classification",
   "explanation_zh": "修訂後的 statement 在「實踐不抵抗」之外，保留了引文裡正面的「行公義、促成和好」。claim_type 仍是 action_prohibition，known_issues_zh 第 3 條只就「實踐不抵抗」交代這是轉寫。陳述中有一半是積極實踐的要求，歸為「禁止」並不貼切。",
   "suggested_fix_zh": "在 known_issues_zh 補一句：陳述含積極的和平實踐（行公義、促成和好），歸為 action_prohibition 只對應其中的不抵抗部分。或改用適合要求實踐的類型。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.addressees_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "addressees_zh 在「信綱中的『我們』」後加了「（認信此信綱者）」，證據只有 'we follow Christ'。引文只證明主詞是 we，沒有說 we 就是認信此信綱的人。這是合理的讀法，卻是整理者補上的，仍掛在 tradition_commentary 的 interpretive 之下。影響不大。",
   "suggested_fix_zh": "可刪掉括號，只留「信綱中的『我們』」。或註明括號是整理者的說明。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "claim_type / principle.statement_zh / known_issues_zh[2]",
   "problem_type": "classification",
   "explanation_zh": "修訂後的 principle.statement_zh 不只有「實踐不抵抗」，還加上了「跟隨基督走和平之路」「行公義」「促成和好」，這幾項都是正面的作為要求，不是禁止。claim_type 仍是 action_prohibition。known_issues_zh 第 3 條只說明「實踐不抵抗」被轉寫成禁止，沒有交代陳述裡其他正面要求與禁止類型的落差。這是修訂擴大陳述後才出現的輕微不一致。",
   "suggested_fix_zh": "兩種改法擇一。(1) 在 known_issues_zh 第 3 條補一句：陳述也包含行公義、促成和好等正面要求，歸類只取其中的不抵抗部分。(2) 若 schema 有表示正面要求或生活方式的類型，就改用那個類型。"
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
