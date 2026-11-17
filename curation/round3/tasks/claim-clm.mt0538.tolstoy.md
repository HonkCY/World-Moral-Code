# Round-3 fix task: clm.mt0538.tolstoy

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.mt0538.tolstoy",
 "segment_ids": [
  "matthew.05.38-42"
 ],
 "tradition": "christianity",
 "claim_type": "action_prohibition",
 "title_zh": "托爾斯泰：耶穌的話照字面理解，不多也不少",
 "reading": {
  "basis": "interpretation",
  "interpretation_ids": [
   "int.mt0538.tolstoy"
  ],
  "community": "ic-tolstoyan",
  "label_zh": "托爾斯泰"
 },
 "principle": {
  "statement_zh": "耶穌的意思不多也不少，就是祂所說的。",
  "support": {
   "status": "interpretive",
   "layer": "tradition_commentary",
   "evidence": [
    {
     "interpretation_id": "int.mt0538.tolstoy",
     "quote": "Jesus meant neither more nor less than what he said"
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
   "note_zh": "原文未說明"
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
  "clm.mt0538.mennonite"
 ],
 "known_issues_zh": [
  "本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。",
  "〔整理者推論〕把這個原則套到第 39 節（μὴ ἀντιστῆναι τῷ πονηρῷ），結論是照字面不抵抗；摘錄本身沒有引出經文，也沒有說他取「惡人」還是「惡」的讀法。",
  "類型標為行為禁止，是依上述推論；摘錄本身是一條詮釋原則。"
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
   "notes_zh": "由候選 c7 拆出。第二輪（獨立複核後）修訂：原則只保留托爾斯泰的詮釋原則，經文內容（不抵抗）不再混入；標題由「照做」改為「照字面理解」。"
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
   "element": "scope.support.note_zh",
   "problem_type": "other",
   "explanation_zh": "note_zh 寫「原文未說明」，不夠精確。原文第 39 節有「ἐγὼ δὲ λέγω ὑμῖν（但我告訴你們）」，至少點出對象是聽眾「你們」，條件也是逐條寫的（打右臉、告你要裡衣、強迫走一里、向你求借）。另外，托爾斯泰說「neither more nor less」，可以理解成反對替這段話加上限制或條件；這屬於推論，但跟 scope／exceptions 有關，紀錄裡完全沒提。",
   "suggested_fix_zh": "note_zh 改成「原文對象為 ὑμῖν（聽眾），未進一步限定；托爾斯泰摘錄未直接談適用範圍」。可另加一條 model_inference 層級、status 為 interpretive 的註記：「neither more nor less」可能表示不接受額外例外。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope.note_zh 仍是「原文未說明」，沒有改。這句話有歧義：若指經文，v39 的 ὑμῖν 和四個具體情境其實有寫；若指托爾斯泰摘錄，則沒有說清楚。審計者建議的 model_inference 註記（「neither more nor less」可能表示不接受額外例外）也沒有加。curator 沒有為此給出明確理由。這個問題不嚴重，因為 scope 現在只對應單句詮釋原則，標 undetermined 本身可以接受，只剩措辭要精確。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "scope.support.note_zh 還是「原文未說明」，沒有改。這句話本身含糊：沒說清楚「原文」指經文還是托爾斯泰摘錄。經文其實有 ὑμῖν 和四個具體情境，托爾斯泰摘錄則完全沒談適用範圍。curator 的 resolution 和一般政策都沒有說明為什麼不採納。claim_type 仍標為 action_prohibition，known_issues 也把原則套到第 39 節，所以 scope 的精確程度仍然重要。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "scope（addressees_zh / conditions_zh 為 null，status undetermined）",
   "problem_type": "other",
   "explanation_zh": "scope 標為 undetermined 並註明「原文未說明」，大致可以接受。但 v39 原文有複數的「ὑμῖν」（對你們說），並有具體情境（被打右臉、被告、被徵用、被求借），這些是原文本身提供的資訊，並非完全沒有。把這些情境一概寫成 null 稍嫌過度保守。另一方面，托爾斯泰是否把它延伸到國家或戰爭，提供的文本沒有，所以標 undetermined 是對的。",
   "suggested_fix_zh": "可以保留 undetermined，但在 note_zh 區分「原文給了受話者（你們）與四個具體情境」和「托爾斯泰是否延伸到一般適用，提供的文本未說明」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "scope 維持 null、undetermined 和「原文未說明」，沒有區分「經文給了受話者與四個情境」和「托爾斯泰是否延伸摘錄未說明」。該審計者自己也說 undetermined 大致可接受，所以只剩措辭可以更精確，影響很小。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "note_zh 仍是「原文未說明」，沒有區分兩件事：經文給了受話者 ὑμῖν 和四個情境；托爾斯泰摘錄沒談適用範圍。curator 也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "scope.support.note_zh「原文未說明」",
   "problem_type": "other",
   "explanation_zh": "沿用第一輪的措辭，但「原文」在知識庫裡指經文（primary_text）。經文 v39 有 ἐγὼ δὲ λέγω ὑμῖν，並逐條列出情境。若這句話是指「托爾斯泰摘錄沒有談適用範圍」，應該直接這樣寫，不然讀者會以為經文也沒說。",
   "suggested_fix_zh": "改成「托爾斯泰摘錄（My Religion, Ch. I 這一句）未談適用對象與條件」，不要使用「原文」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "exceptions: [] 與 scope undetermined",
   "problem_type": "other",
   "explanation_zh": "exceptions 是空陣列，scope 卻是 undetermined。空陣列可能被讀成「托爾斯泰主張沒有例外」。摘錄既沒有說有例外，也沒有說沒有，兩者的狀態不一致。",
   "suggested_fix_zh": "在 exceptions 或 scope 註明「摘錄未談例外」，或加一條 model_inference 層註記：「neither more nor less」可能暗示不接受額外限制，這是推論。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "claim_type: action_prohibition",
   "problem_type": "classification",
   "explanation_zh": "principle 現在是一條詮釋原則，不是行為禁止。known_issues 第 3 條已承認類型是依整理者推論所標。問題是 claim_type 這個欄位本身沒有層級標示，讀者只看欄位會以為托爾斯泰的主張是禁止某行為，而摘錄沒有這個內容。此外 segment 是 v38–42，其中有許多正向要求（轉過另一邊臉、多走一里、給予），並非全是禁止。",
   "suggested_fix_zh": "claim_type 改成與詮釋原則相符的類型（例如 hermeneutic_principle 或最接近的既有類別）。若要保留 action_prohibition，就在欄位旁標明是整理者推論。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "title_zh「照字面理解」",
   "problem_type": "other",
   "explanation_zh": "引文只說「耶穌的意思不多也不少，就是祂所說的」，沒有出現 literal 或「字面」。「照字面」是整理者的轉述。這個轉述有道理，也貼近引文，但標題屬於讀者最先看到的位置，又沒有標示是整理者的概括。",
   "suggested_fix_zh": "標題可改成「耶穌的意思就是祂所說的，不多也不少」，或在 notes 註明「字面」是整理者的概括。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "claim_type（action_prohibition）與 principle.statement_zh",
   "problem_type": "classification",
   "explanation_zh": "修訂後 principle 只剩一條詮釋原則，「耶穌的意思不多也不少，就是祂所說的」，裡面沒有任何行為禁止。claim_type 卻仍標為 action_prohibition。known_issues_zh 第 3 條自己承認，這個類型是依整理者推論決定的，摘錄本身只是詮釋原則。結果是：分類欄位傳達「托爾斯泰主張一項行為禁止」，而 principle 的證據只能支持一條釋經方法。只看類型欄位的讀者會被誤導。分類依據的是 curator 推論，不是 tradition_commentary 層的內容。",
   "suggested_fix_zh": "做法一：把 claim_type 改成能表達詮釋原則或方法的類型。做法二：如果要保留 action_prohibition，就另立一個 model_inference／curator 層、status 為 interpretive 的元素，寫明「將此原則套用到 v39 μὴ ἀντιστῆναι τῷ πονηρῷ，推得不抵抗」，並另外引用 matthew.05.38-42/original 第 39 節作證據，不要只靠 known_issues 的文字說明。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "scope.support.note_zh",
   "problem_type": "other",
   "explanation_zh": "principle 修訂後變成詮釋原則，「原文未說明」更加含糊。讀者無法判斷這裡的「原文」指馬太福音 5:38-42，還是托爾斯泰的摘錄。經文其實點明了受話者 ὑμῖν 和具體情境，托爾斯泰摘錄則沒提這條原則適用的範圍，例如是否適用耶穌的所有話語。目前的寫法把兩者混在一起。",
   "suggested_fix_zh": "改成例如：「托爾斯泰摘錄未說明此詮釋原則的適用範圍；經文 v39 的受話者為 ὑμῖν，並列舉四個情境，但摘錄未引用。」"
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
