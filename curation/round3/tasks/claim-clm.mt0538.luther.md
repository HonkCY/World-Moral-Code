# Round-3 fix task: clm.mt0538.luther

## Current claim (data/claims, exactly as stored)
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
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "matthew.05.38-42",
   "candidate_ids": [
    "c5"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "候選 c5 誠實地判為「摘錄太短、無法確定」；整理者同意，不用研究筆記的轉述補上內容。第二輪（獨立複核後）修訂：原則改引完整句子並標為需詮釋（路德確實這樣說）；無法判定的部分（與本段經文的關係）移到適用範圍；修正主詞（是兩類人有兩種法，不是兩個國度）。"
  }
 }
}
```

## Outstanding items (8)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "known_issues_zh",
   "problem_type": "unsupported_statement",
   "explanation_zh": "known_issues 說「給完全者的勸諭」這個讀法是「路德轉述並批評」的。但提供的 int.mt0538.luther.counsels 只有「not as precepts binding on all Christians alike but as mere counsels for the perfect」一句，看不出是誰的說法，也看不出路德在批評它。「轉述並批評」這個說法無法從提供的文本核實。",
   "suggested_fix_zh": "改成「int.mt0538.luther.counsels 摘錄提到『給完全者的勸諭』讀法；就本輪摘錄而言，無法確認原持論者是誰，也無法確認路德的評價」。或者補上能顯示路德批評立場的原文摘錄。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues 仍寫「這是路德轉述並批評的對方讀法」，只是在前面加了「依 notes/05a」。審查者要求的是改成只說明摘錄內容、無法確認原持論者和路德的評價。修訂版沒有這樣改。所附摘錄只有「not as precepts binding on all Christians alike but as mere counsels for the perfect」一句，不足以支持「轉述」和「批評」。notes/05a 不在提供的材料裡，無法核對。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "和 sonnet n1 相同。現在註明「依 notes/05a」，但仍把「轉述並批評」寫成事實。所附殘句看不出是誰的說法，也看不出路德的評價。整理者沒有補上能顯示批評立場的原文摘錄，也沒有改成「無法確認」。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-1",
  "first_round_finding": {
   "element": "known_issues_zh（路德「轉述並批評」「論戰性轉述」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "所附 int.mt0538.luther.counsels 只有一句殘句：「not as precepts binding on all Christians alike but as mere counsels for the perfect」。這段文字沒有顯示路德在轉述他人，也沒有顯示他在批評，更看不出語氣是論戰性的。「路德轉述並批評」和「論戰性轉述」這兩個定性，提供的原文都沒有支持。這句殘句也可能是路德自己的主張，或是他對某種讀法的描述。另外，「沒有找到持此說者的一手文獻」說的是搜尋過程，不是原文內容，這裡沒有任何材料可以核對。",
   "suggested_fix_zh": "改成只描述殘句本身，例如「int.mt0538.luther.counsels 的殘句把這些勸諭描述為給完全者的勸告，而不是對所有基督徒同樣有約束力的誡命；它的語境（路德是自己主張，還是轉述他人）在現有摘錄中無法確定」。刪去「批評」「論戰性」等語境判斷，或標明這是 curator 的推測。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "「論戰性」已刪除，並註明依據是 notes/05a。但修訂版仍斷言這是「路德轉述並批評的對方讀法」。所附 int.mt0538.luther.counsels 只有一句殘句，看不出誰在說、路德是否批評。notes/05a 不在提供的材料裡，無法核對。「沒有找到持此說者的一手文獻」仍是搜尋過程的描述，不是原文內容。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "「論戰性轉述」已刪除。但 known_issues_zh 第二條仍說「這是路德轉述並批評的對方讀法」，只是把來源改標為「依 notes/05a」。標出出處，讓讀者知道這不是摘錄內容，算是改進。問題是所附 int.mt0538.luther.counsels 只有一句殘句，「轉述」「批評」這兩個定性仍然無法從提供的文本核對，也沒有按建議寫明「就現有摘錄無法確定是誰的說法」。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "principle.statement_zh 與 support.status / interpretation_status",
   "problem_type": "status_underclaim",
   "explanation_zh": "statement 的核心部分（兩類亞當子孫、一類在基督之下的上帝國、一類在政權之下的世界國、有兩種法）與引文逐字對應，在「路德說了什麼」這個層面其實是 explicit。status 整體標 undetermined，是把「這句話如何應用到 Mt 5:38-42」的不確定性，壓到整個命題上。另外，principle 的 status 寫 undetermined，而 interpretation_status 寫 undeterminable，兩個詞不一致，意思也不同（尚未確定與無法確定）。statement 還把括號裡的策展說明混進正文，使得命題與 curator 註記沒有分開。",
   "suggested_fix_zh": "把命題拆成兩部分。「路德主張兩國度、兩種法」可標為 explicit，layer 為 tradition_commentary。「它如何適用於不抵抗、適用於誰」另列為 undetermined，放進 note 或單獨欄位。括號內的說明移出 statement_zh。統一 interpretation_status 與 status 的詞彙。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "已拆開：statement_zh 不再夾帶括號說明，「與本段經文的關係」移到 scope 並標為 undetermined（curator 層）。把 principle 標為 explicit 的建議，整理者依 explicit 專屬原文層的慣例婉拒，理由正當，改標 interpretive 也符合慣例。但「統一詞彙」沒有做：scope.support.status 寫 undetermined，interpretation_status 寫 undeterminable，兩者仍不同。"
   },
   {
    "status": "fixed",
    "comment_zh": "命題已經拆開：路德說了什麼，放在 principle，標 interpretive／tradition_commentary；和經文的關係放在 scope，標 undetermined／curator。括號說明已移出 statement_zh。建議標 explicit 的部分沒有採用，理由是本庫把 explicit 保留給原文層，這個理由成立。principle 已不再用 undetermined，原本的用詞不一致也一併消除。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "known_issues_zh 第二條（依 notes/05a 的「路德轉述並批評的對方讀法」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "這句斷言路德在轉述並批評他人的讀法，唯一的依據是一份研究筆記。提供的原文只有一句殘句 int.mt0538.luther.counsels，看不出這是路德自己的主張、轉述，還是批評。同一份紀錄的 curation_notes_zh 又說「不用研究筆記的轉述補上內容」，兩處做法互相矛盾：principle 不採用筆記，known_issues 卻用筆記替路德的立場定性。此外，這個欄位沒有標示層級，讀者無法分辨它是原文、注疏還是 curator 的轉述。",
   "suggested_fix_zh": "改成只描述摘錄：「int.mt0538.luther.counsels 的殘句把這些勸諭描述為給完全者的勸告，而不是對所有基督徒同樣有約束力的誡命；摘錄不足以確定路德是自己主張還是轉述他人，也不足以確定他的評價。」如果要保留筆記的說法，要標明它是 curator／研究筆記的推斷，不是原文所示。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "interpretation_status = \"undeterminable\"",
   "problem_type": "status_overclaim",
   "explanation_zh": "scope 的 note_zh 說「需要更長的原文才能確定」，這表示問題在現有摘錄不足，換更長的原文就可能確定。「undeterminable」的字面意思是原則上無法確定，比 note_zh 更強。scope.support.status 用的是 undetermined，兩個欄位詞彙不一致，語義也不同。這一點在第一輪 Sonnet 第 3 點已提過，修訂版沒有處理。若資料模型的列舉值就是 undeterminable，則應在 note 中說明它指的是「就目前摘錄而言」。",
   "suggested_fix_zh": "統一用 undetermined（或資料模型中相當的值），並註明是「就目前摘錄而言」。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "segment_ids 與 principle 的連結（matthew.05.38-42）",
   "problem_type": "wrong_scope",
   "explanation_zh": "principle 與唯一的證據引文都沒有提到 5:38–42、不抵抗或任何一節經文。scope 的 note_zh 雖承認關係不明，但它放在 scope 欄位，沒有說明這個主張掛在本段經文下，只是因為 int.mt0538.luther 的歸屬，不是引文內容。以現狀看，這個主張實際上沒有說出路德如何解讀這段經文，只是路德整體神學的一句話。",
   "suggested_fix_zh": "在 note_zh 或 known_issues_zh 明說：此引文本身未提及 5:38–42，掛在本段下依據的是 int.mt0538.luther 的歸屬；它與本段經文的關係有待更長的原文確認。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "known_issues_zh 第二條 vs curation_notes_zh",
   "problem_type": "other",
   "explanation_zh": "curation_notes_zh 說整理者「不用研究筆記的轉述補上內容」，但 known_issues_zh 第二條正是依研究筆記 notes/05a，把 int.mt0538.luther.counsels 定性為「路德轉述並批評的對方讀法」。所附殘句「not as precepts binding on all Christians alike but as mere counsels for the perfect」本身看不出這個定性。這兩處說法互相矛盾，研究筆記的判斷也實際進入了資料。",
   "suggested_fix_zh": "二選一：(a) 把第二條改為「int.mt0538.luther.counsels 只有一句，提到『給完全者的勸諭』讀法；就本摘錄無法確認是誰持此說，也無法確認路德的評價（研究筆記 notes/05a 認為是路德轉述並批評的對方讀法，待補原文核對）」，把筆記的看法明確標成待核的整理者註記；(b) 補上能顯示路德批評立場的原文摘錄。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "scope.support.note_zh",
   "problem_type": "wrong_scope",
   "explanation_zh": "scope 欄位是用來記適用對象和條件的。note_zh 除了「適用於誰」，還放了「不抵抗屬於哪一種法」。後者問的是這條主張和經文怎麼對應，屬於詮釋歸屬問題，不是適用範圍。放在 scope 裡容易讓人以為 scope 只是未定，而不是整條主張和本段經文的連結本身無法判定（interpretation_status=undeterminable 才是在說這件事）。這是輕微的欄位錯置。",
   "suggested_fix_zh": "scope.note_zh 只保留「適用對象與條件所附摘錄沒有說明」。「不抵抗屬於哪一種法、這句話和 5:38–42 的關係無法從摘錄確定」移到 known_issues_zh，或寫成 interpretation_status 的說明。"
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
