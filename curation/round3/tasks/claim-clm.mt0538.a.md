# Round-3 fix task: clm.mt0538.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.mt0538.a",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "other",
 "title_zh": "不要與惡者作對；轉過另一邊臉（經文層）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "不要抵抗惡者；有人打你的右臉，連另一邊也轉給他；有人想告你、要拿你的裡衣，連外衣也讓給他；有人強迫你走一里，就陪他走二里；求你的就給他，想向你借貸的不要拒絕。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "μὴ ἀντιστῆναι τῷ πονηρῷ"
    },
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην"
    },
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον"
    },
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο"
    },
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς"
    }
   ],
   "note_zh": "χιτών 是裡衣、ἱμάτιον 是外衣（WEB 作 coat／cloak）；κριθῆναι 是打官司。τῷ πονηρῷ 譯作「惡者」是一種選擇，見已知問題。（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "以「你們聽過有話說……但我告訴你們」的對照句式，回應「以眼還眼」的舊說；經文沒有另給理由。",
   "support": {
    "status": "interpretive",
    "layer": "curator",
    "evidence": [
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος."
     },
     {
      "segment_id": "matthew.05.38-42",
      "role": "original",
      "quote": "ἐγὼ δὲ λέγω ὑμῖν"
     }
    ],
    "note_zh": "對照句式是明文；把它歸為「訴諸說話者的權威」是整理者的分類，經文沒有說「因為我有權柄」。"
   },
   "kind": "appeal_to_authority"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）",
  "conditions_zh": "被打、被告、被強徵、被求、被借時",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "ἐγὼ δὲ λέγω ὑμῖν"
    },
    {
     "segment_id": "matthew.05.38-42",
     "role": "original",
     "quote": "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα"
    }
   ],
   "note_zh": "這些例子是「規則」還是「說明原則的修辭例示」，經文沒有決定。本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "contested",
 "alternatives": [
  "clm.mt0538.augustine",
  "clm.mt0538.aquinas",
  "clm.mt0538.ccc",
  "clm.mt0538.luther",
  "clm.mt0538.mennonite",
  "clm.mt0538.tolstoy"
 ],
 "known_issues_zh": [
  "τῷ πονηρῷ 是與格，可讀作陽性（惡人；WEB 作 him who is evil）或中性（惡）；本筆的「惡者」只是其中一種譯法。",
  "語法上第 39–42 節都是命令式（στρέψον、ἄφες、ὕπαγε、δός、μὴ ἀποστραφῇς）；deontic 類型留給詮釋層。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.38-42",
   "candidate_ids": [
    "c1",
    "c2"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c1（不抵抗）與 c2（讓步多給）。第二輪（獨立複核後）修訂：類型改為「其他」：第 39–42 節語法上全是命令式，但它是約束所有人的誡命還是勸勉，正是各詮釋社群的爭點，經文層不替它定案（先前標為理想／勸勉，已經站在其中一方）。原則補齊第 40–42 節並引希臘文；分清裡衣／外衣、補上「告你」；受話者改為「你們」，不再寫「門徒」（那是 CCC 2262 的說法）；理由的分類改標整理者分析。"
  }
 }
}
```

## Outstanding items (7)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "scope.support / scope.note_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "scope.note_zh 只列出「規則 vs 修辭例示」一條分歧軸。所給材料還清楚提出另外兩條範圍上的分歧。第一，內心態度 vs 外在行為：Augustine 兩段、Aquinas 'readiness of mind'。第二，私人關係 vs 公權力／正當防衛：Luther 兩國論、Schleitheim「基督完全之外的刀劍」、CCC 2265 的正當防衛，對照 Mennonite「即使面對戰爭也不抵抗」。經文層的 scope 雖然不必採用其中哪一種，但只點出一條，會低估這段範圍爭議有多大。另外，conditions_zh 列了四種情境，evidence 卻只引第39節一句。",
   "suggested_fix_zh": "在 note_zh 補上這兩條分歧軸（內心 vs 行為、私人 vs 公權力／防衛），指向對應的 interpretation claims。evidence 補上第40–42節的引文（sues you、compels you、Give to him who asks you）。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "scope.note_zh 已補上「內心態度 vs 外在行為」和「私人關係 vs 公職／正當防衛／戰爭」兩條分歧軸，有 Augustine、Aquinas、Luther、CCC 2265、Mennonite 等材料可以支持。但 scope.support.evidence 仍只引 ἐγὼ δὲ λέγω ὑμῖν 和第 39 節的打臉句；conditions_zh 列的「被告、被強徵、被求、被借」，在 scope 本身還是沒有對應引文（只出現在 principle 的證據裡）。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "scope.note_zh 已補上三條爭點軸（規則或勸勉、內心或行為、私人或公職與防衛），並指向 alternatives。但 scope.support.evidence 仍只引 ἐγὼ δὲ λέγω ὑμῖν 與 v.39 的打臉句。conditions_zh 列了被告、被強徵、被求、被借，這些條件沒有 v.40–42 的引文。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "known_issues_zh[1] 與 curation_notes_zh（「第 39–42 節語法上全是命令式」）",
   "problem_type": "other",
   "explanation_zh": "這個語法描述不精確。第 39 節的核心句 ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ 用的是 λέγω 加不定式 ἀντιστῆναι 的間接命令，不是命令式。所列的 μὴ ἀποστραφῇς 是不定過去時假設語氣，屬於禁止用法，形態上也不是命令式。真正的命令式只有 στρέψον、ἄφες、ὕπαγε、δός。這兩句的功能都是指令，但說「全是命令式」把形態和功能混在一起了，而這個說法正是 claim_type 改動的理由。",
   "suggested_fix_zh": "改為「第 39–42 節都是指令性語句：第 39 節首句以 λέγω ὑμῖν 加不定式 μὴ ἀντιστῆναι 表達，其餘是命令式（στρέψον、ἄφες、ὕπαγε、δός）和禁止性假設語氣（μὴ ἀποστραφῇς）」。curation_notes_zh 裡同樣的說法也要一併修正。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "principle.statement_zh／title_zh 的「惡者」與 known_issues_zh[0]",
   "problem_type": "other",
   "explanation_zh": "known_issues_zh[0] 把陽性讀法對應到「惡人」，中性讀法對應到「惡」。但 statement_zh 和 title_zh 用的是「惡者」，兩個標籤都對不上，讀者看不出本筆採的是哪一種讀法。「惡者」在中文裡也可以指特定的「那惡者」，意思比「惡人」更窄。註記說「惡者只是其中一種譯法」，可是這個譯法沒有出現在列出的兩種讀法裡。",
   "suggested_fix_zh": "統一用語：在 known_issues_zh[0] 註明「本筆的『惡者』對應陽性讀法（惡人）」；或者把 statement_zh 改為「不要抵抗惡人」，和 WEB 的 him who is evil 一致。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "known_issues_zh[1]（以及 curation_notes_zh 的「第 39–42 節語法上全是命令式」）",
   "problem_type": "other",
   "explanation_zh": "「第 39–42 節都是命令式」在語法上不精確。括號列出的 μὴ ἀποστραφῇς 是 aorist 被動虛擬式（希臘文以虛擬式表示否定禁令），不是命令式。v.39 開頭的 μὴ ἀντιστῆναι 是不定式，作 λέγω ὑμῖν 的間接命令，也不是命令式。στρέψον、ἄφες、ὕπαγε、δός 才是命令式。這些語式從所附希臘文字形即可看出。此說法在初審 Opus n=1 中已出現，修訂版沿用並寫進 curation_notes，成為整理者自己的語法論述。",
   "suggested_fix_zh": "改成「第 39–42 節的指令以命令式（στρέψον、ἄφες、ὕπαγε、δός）、禁止語氣（μὴ ἀποστραφῇς，虛擬式）及間接命令的不定式（μὴ ἀντιστῆναι）表達，語氣上都是指令」。curation_notes 也同步修改。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "principle.support.note_zh（χιτών＝裡衣、ἱμάτιον＝外衣）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "所附材料（SBLGNT 原文與 WEB 譯文）只有 coat／cloak，沒有任何詞典或注疏說明 χιτών 是裡衣、ἱμάτιον 是外衣。note 把這個詞義斷言放在 explicit／primary_text 的 note 裡，並用括號並列 WEB 的 coat／cloak。讀者可能以為 WEB 支持內外之分，其實 WEB 沒有這個資訊。這是正確的常識性詞義，但不是由所附材料支撐。",
   "suggested_fix_zh": "在 note 裡註明「裡衣／外衣是整理者依希臘文詞義（詞典）的理解，WEB 僅作 coat／cloak，未標內外」，或補一個詞典出處。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "scope.support（status: interpretive；layer: primary_text）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope 整體標為 primary_text，但 note_zh 的內容主要是整理者對詮釋爭點的歸納，其中第 (2)(3) 軸分別來自 Augustine、Aquinas、Luther、CCC 2265、Schleitheim、Mennonite 等注疏。這些屬 tradition_commentary 或 curator 層的材料。同時 conditions_zh 列了五種情境，evidence 只有 v.39 一句與 ἐγὼ δὲ λέγω ὑμῖν，v.40–42 的情境沒有可追溯引文。本欄位把「經文明說的條件」和「詮釋爭點的歸納」放在同一個 primary_text 層的 support 內，層級不清。",
   "suggested_fix_zh": "為 conditions_zh 補上 v.40、41、42 的希臘文引文；把爭點軸的說明改標 curator 層（或另立一條 curator 層的 note），scope 本身只保留經文可見的受話者與情境。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "justifications[0]（statement_zh 與 kind: appeal_to_authority）",
   "problem_type": "other",
   "explanation_zh": "statement_zh 同時說明「經文沒有另給理由」，卻仍作為一條 justification 列出，並套上 kind＝appeal_to_authority。整理者在 note 中承認這個分類不是經文所說，已標為 interpretive／curator，標示上誠實。但這條記錄的內容是「對照句式」，不是理由，名稱與內容仍有落差。",
   "suggested_fix_zh": "可把 kind 改為較中性的 antithesis／contrast（視 schema 而定），或把這條改放 notes，justifications 留空，與「經文沒有另給理由」的陳述一致。此項屬輕微瑕疵，非必改。"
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
