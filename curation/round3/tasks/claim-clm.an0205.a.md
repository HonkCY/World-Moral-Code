# Round-3 fix task: clm.an0205.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.an0205.a",
 "segment_ids": [
  "analects.02.05"
 ],
 "tradition": "confucianism",
 "claim_type": "action_obligation",
 "title_zh": "孝＝生事、死葬、祭皆以禮",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "孝就是「無違」；孔子向樊遲說明：生時依禮事奉，死後依禮安葬、依禮祭祀。（「事、葬、祭」的對象原文省略，依問孝的語境指父母。）",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "子曰：「無違。」"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    },
    {
     "segment_id": "analects.02.05",
     "role": "translation",
     "quote": "That parents, when alive, be served according to propriety"
    }
   ],
   "note_zh": "賓語「父母」是補足的：原文三個「之」沒有寫出對象，Legge 英譯補為 parents，朱注稱「事親」。"
  }
 },
 "justifications": [],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "孟懿子（問者）；答語經樊遲轉述",
  "conditions_zh": "生前、死後、祭祀三階段，皆以禮為準；「禮」的內容原文未說",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "孟懿子問孝"
    },
    {
     "segment_id": "analects.02.05",
     "role": "original",
     "quote": "生，事之以禮；死，葬之以禮，祭之以禮。"
    }
   ],
   "note_zh": "是否普遍適用於所有為人子者，原文未說。程子認為孔子依問者的資質與缺失作不同回答（int.an0205-08.chengzi），所以普遍化需要詮釋。"
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.an0205.b"
 ],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "analects.02.05",
   "candidate_ids": [
    "c1"
   ],
   "relation_to_candidates": "edited"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "採用候選 c1。第二輪（獨立複核後）修訂：把補足的賓語「父母」標明為補足；適用範圍改為原文所記的問答情境，程子的因材施教說只作為備註。"
  }
 }
}
```

## Outstanding items (13)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-1",
  "first_round_finding": {
   "element": "principle",
   "problem_type": "missing_reading",
   "explanation_zh": "原文中「無違」的對象沒有寫明，各來源讀法不同。英譯作 \"not being disobedient\"，傾向讀成不違背父母。朱熹作「不背於理」，還明說孔子是「恐其失指，而以從親之令為孝」，也就是擔心孟懿子誤以為順從父母的命令就是孝。principle 把「無違」直接接上「依禮」來解，在原文的對話脈絡裡說得通，但沒有交代英譯和朱注在「無違」上的明顯分歧。",
   "suggested_fix_zh": "在 principle 或 known_issues_zh 註明：「無違」有兩種讀法，一是不違父母（英譯傾向），一是不違禮或理（朱注，並明確否定「從親之令」）。原文只透過答樊遲的話把它連到「以禮」。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet 第 5 項同一問題。principle 和 known_issues_zh 都沒有說明英譯（不違背，傾向指父母）與朱注（不背於理，明確否定從親之令）在「無違」上的分歧。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "principle 仍然直接寫「孝就是『無違』」，再接上依禮的說明，沒有交代英譯（傾向讀成不違父母）和朱注（不背於理，並明確否定從親之令）的分歧。known_issues_zh 也是空的。resolution 沒有提到這一點。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "scope.support",
   "problem_type": "missing_reading",
   "explanation_zh": "scope 只引程子「各因其材之高下……故不同也」，用來說明「普遍適用」需要詮釋。朱熹集注直接談到本章的適用範圍：「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」。依朱注，本章原本是針對三家僭禮的警告，但語意也可以推及一般人。這條和本章最直接相關，卻被略去，證據只呈現了偏向限縮的一面。另外，程子的引文本身沒有提到「四人問孝」，note 裡「四人」的說法是編者根據 interpretation_id 範圍推出來的。",
   "suggested_fix_zh": "在 scope evidence 補入朱注「是時三家僭禮……又若不專為三家發者」，並區分兩種讀法：一是針對孟懿子或三家而發，二是可推及所有子女。note 改寫成編者根據程子推論，不要寫得像程子原話已經明說「四人」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "「四人」問題已解決，note 也不再暗示程子原話涵蓋四章。但要求補入朱注「三家僭禮／不專為三家發」這一點仍未做，所以證據仍然只呈現程子的因材施教一面。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "「四人」這個說法已刪除，note 改成依程子原話的轉述，這部分已修正。但主要建議沒有採納：在 scope 的證據中補入朱注「三家僭禮……又若不專為三家發者」，並區分針對三家和推及所有子女兩種讀法。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "scope.conditions_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "conditions 說「禮」的內容原文未說，這點正確。但集注中的胡氏把「以禮」解為守住名分的界限：「分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」這條注把禮讀成按身分該做的分寸，該做的不做和不該做而做都算不孝。這是重要的注疏讀法，可以當作條件或例外，卻完全沒有記錄。",
   "suggested_fix_zh": "在 scope 或 exceptions 加一筆 tradition_commentary 層的條目，引胡氏語：以禮是「為其所得為者」，過與不及都是不孝。status 標為 interpretive。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "胡氏「分則有限，得為而不為與不得為而為之均於不孝，所謂以禮者，為其所得為者而已」沒有出現在 scope、exceptions 或其他元素中。conditions_zh 仍寫「禮的內容原文未說」，只對原文層成立，沒有交代注疏中的讀法。整理者沒有給出不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 仍然只寫「『禮』的內容原文未說」，沒有任何 tradition_commentary 層的條目記錄胡氏「得為而不為，與不得為而為之，均於不孝」。exceptions 也是空的。curator 沒有說明為什麼不採納。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "justifications",
   "problem_type": "missing_reading",
   "explanation_zh": "justifications 是空的。原文本身確實沒有給理由，但朱注提供了理由：「人之事親，自始至終，一於禮而不苟，其尊親也至矣」，意思是始終依禮，就是對父母最高的尊敬。這屬於注疏層的理由，可以記錄並標明層級。",
   "suggested_fix_zh": "新增一筆 justification，layer 用 tradition_commentary，status 用 interpretive，引朱注「一於禮而不苟，其尊親也至矣」，並註明原文沒有給理由。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍為空，朱注「自始至終，一於禮而不苟，其尊親也至矣」沒有以 tradition_commentary 層記錄。整理者沒有說明不採納的理由，一般政策也不涵蓋。若整理者的意思是本主張只限原文層、注疏理由另放在其他主張，這個理由必須明說，修訂紀錄中沒有。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍然是空的，沒有收入朱注「一於禮而不苟，其尊親也至矣」這個注疏層理由，也沒有註明原文沒有給理由。注疏讀法也許放在 alternatives 的 clm.an0205.b，但提供的材料裡看不到，curator 也沒有說明。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "scope.support (status/layer/evidence)",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope 的 addressees_zh 和 conditions_zh 寫的是三階段、以禮、對象省略。這些內容出自原文和英譯，卻整體標成 interpretive 加 tradition_commentary，證據只掛程子一句。程子那句只支持「回答因人而異，所以普遍化需要詮釋」這個附帶提醒，不支持對象或條件本身。另外，claim 的 reading.basis 是 primary_text 且 interpretation_ids 為空，scope 卻引用了 int.an0205-08.chengzi，兩處不一致。",
   "suggested_fix_zh": "把 scope 拆成兩層。一層是 primary_text/translation（explicit），證據用原文「生，事之以禮；死，葬之以禮，祭之以禮」和英譯的 parents。另一層是 tradition_commentary 的「普遍性」附註，才掛程子。同時把 int.an0205-08.chengzi 補進 reading.interpretation_ids。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "scope 已改為 explicit/primary_text，證據改掛原文「孟懿子問孝」和「生，事之以禮……」，原本把原文內容標成詮釋的錯誤已消除。但程子仍只出現在 primary_text 層的 note_zh 裡，沒有獨立的 tradition_commentary 條目或證據，reading.interpretation_ids 也仍是空陣列，卻在 note 中引用 int.an0205-08.chengzi。層級分離和欄位一致性只做了一半。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "主要問題已修正：scope.support 改為 explicit／primary_text，證據換成原文「孟懿子問孝」和「生，事之以禮……」，程子只留在 note。不過 note 仍引用 int.an0205-08.chengzi，reading.interpretation_ids 卻還是空的，原意見提到的這處不一致沒有處理。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "scope.support.note_zh（普遍適用需詮釋）",
   "problem_type": "missing_reading",
   "explanation_zh": "註記只用程子來說明「普遍適用」需要詮釋，卻漏掉提供文本中與此直接相關的朱注。朱注說「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」，同時給出針對性（警三家僭禮）和普遍性兩種讀法。程子那句並未直接討論普遍性。",
   "suggested_fix_zh": "在 scope 或 known_issues_zh 中補上朱注這個針對僭禮、但語意又不專指三家的雙重讀法，並標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱注「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」仍未進入 scope、known_issues_zh 或任何其他元素。整理紀錄和一般政策都沒有說明不採納的理由。這段朱注正是討論本章適用範圍，而修訂後的 scope 又特別強調「適用範圍」，所以缺漏更明顯。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "修訂版的 scope、note 和 known_issues_zh 都沒有收入朱注「是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者」。note 討論是否普遍適用時，仍然只引程子。curator 的 resolution 和一般政策都沒有說明為什麼不採納。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-5",
  "first_round_finding": {
   "element": "principle.statement_zh（無違）與 known_issues_zh",
   "problem_type": "missing_reading",
   "explanation_zh": "陳述寫「孝就是無違」，卻沒說明「無違」違反的是什麼。原文沒有賓語。朱注解為「不背於理」，並指出孔子是怕懿子誤以為「從親之令為孝」。英譯 \"not being disobedient\" 也容易被讀成服從父母。claim 的 known_issues_zh 為空，沒有標示這個歧義。朱注對「禮」的解釋（禮，即理之節文）和胡氏的「以禮者，為其所得為者而已」，也都沒有進入 claim。因此「禮的內容原文未說」只對原文成立，對提供的注疏並不完整。",
   "suggested_fix_zh": "在 known_issues_zh 加一條，說明「無違」的賓語省略，朱注排除「從親之令」的讀法，並解為不違理或禮。胡氏的「得為／不得為」限度可另列為注疏附註，並標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍為空。「無違」的違反對象省略、朱注「不背於理」並排除「從親之令為孝」的讀法、英譯 not being disobedient 容易被讀成服從父母，這些都沒有記錄。胡氏的「為其所得為者」限度也沒有記錄。整理紀錄沒有提到這項，一般政策（只談 explicit 標記）也不涵蓋它。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍然是空的。「無違」沒有寫出賓語，朱注「不背於理」並排除「從親之令為孝」，英譯 not being disobedient 又容易讀成服從父母，這個歧義沒有記錄。朱注「禮，即理之節文」和胡氏「為其所得為者」也都沒有收入。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "scope.addressees_zh",
   "problem_type": "invented_content",
   "explanation_zh": "addressees_zh 寫「孟懿子（問者）；答語經樊遲轉述」。原文是孔子對孟懿子只答「無違」，之後對樊遲說「孟孫問孝於我，我對曰『無違』」，樊遲再問「何謂也」，孔子才解釋「生，事之以禮……」。這段解釋的直接對象是樊遲，原文和 Legge 英譯都沒有說樊遲把話轉告孟懿子。「經樊遲轉述」是原文沒有的情節。這也和 principle.statement_zh 的「孔子向樊遲說明」互相矛盾：一處說說明對象是樊遲，另一處卻說孟懿子經樊遲收到答語。scope 的 support 標為 explicit/primary_text，所以這句不能只當作補充說明。",
   "suggested_fix_zh": "改成「問者為孟懿子；『無違』是對他的答語，『生，事之以禮……』是孔子對樊遲的解釋（樊遲問何謂也）」，刪去「經樊遲轉述」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.support.note_zh（程子與普遍化）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "note_zh 把程子的因材施教說放在 explicit/primary_text 的 scope.support 裡，再從中推出「所以普遍化需要詮釋」。這一句是編者的推論，不是程子原話。程子引文本身是記在 analects.02.08 位置（int.an0205-08.chengzi 的 location），針對的是各章問孝答語不同。說它適用於 02.05，是依 interpretation id 範圍做出的推斷，證據欄沒有列出這則引文，reading.interpretation_ids 也是空的。評審無法從該 support 的 evidence 核對這個註記。",
   "suggested_fix_zh": "把程子語列為 tradition_commentary 層的備註或另一條帶引文的附註，並標明這句引文出自 02.08 的位置；「所以普遍化需要詮釋」註明是編者推論，不當作程子的論點。同時把相關 int id 填入 interpretation_ids，或不在 note 裡引用 int id。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "principle.support.note_zh（朱注稱「事親」）",
   "problem_type": "commentary_as_primary",
   "explanation_zh": "principle.support 標為 explicit/primary_text，note_zh 卻引用「朱注稱『事親』」來說明賓語補足。朱注並沒有直接把「之」解為父母，原句是「生事葬祭，事親之始終具矣」，是對這三件事整體的概括。這個注疏性說法沒有對應的 evidence 引文，也沒有在 commentary 層標示，卻出現在 primary_text 層的註記中。",
   "suggested_fix_zh": "把朱注「生事葬祭，事親之始終具矣」列為 tradition_commentary 層的證據或另一條補充，在 note 中說明這是朱注對全句的概括，不是對「之」的逐字釋義；或者刪去朱注的提及，只保留 Legge 英譯作為補足依據。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope.addressees_zh（「答語經樊遲轉述」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "addressees_zh 寫「孟懿子（問者）；答語經樊遲轉述」，support 標為 explicit／primary_text。原文只記孔子對孟懿子說「無違」，後來樊遲駕車時，孔子主動告訴樊遲，並在樊遲追問後說「生，事之以禮……」。原文沒有記載樊遲把這段話轉告孟懿子。朱注「故語樊遲以發之」可以被讀成希望樊遲去轉達或闡發，但那是注疏層的推測。而且「生事葬祭以禮」這段說明的直接受話者是樊遲，不是孟懿子；principle 自己也寫「孔子向樊遲說明」，兩處說法不一致。",
   "suggested_fix_zh": "改成「孟懿子（問者，孔子只答以『無違』）；『以禮』的說明是孔子對樊遲說的」。如果要保留「轉述」的意思，就改成「朱注以為孔子藉樊遲以發之」，並把這部分標為 tradition_commentary／interpretive，不要放在 primary_text 的 explicit 之下。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "reading.interpretation_ids 與 scope.support.note_zh",
   "problem_type": "other",
   "explanation_zh": "scope.support.note_zh 明確引用 int.an0205-08.chengzi 來說明普遍化需要詮釋，reading.interpretation_ids 卻是空陣列。資料結構上看不出本主張用到了這條詮釋，前後不一致。這是第一輪就指出、修訂後仍然存在的問題。",
   "suggested_fix_zh": "把 int.an0205-08.chengzi 補進 reading.interpretation_ids，或在 note 中說明該 id 只作為交叉參照，不屬於本主張的讀法來源。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "scope.conditions_zh（「生前、死後、祭祀三階段」）",
   "problem_type": "other",
   "explanation_zh": "原文的結構是「生」和「死」兩種狀態：生時「事之以禮」，死後「葬之以禮，祭之以禮」。祭祀本身屬於死後。conditions_zh 把它寫成「生前、死後、祭祀」三個並列階段，「死後」和「祭祀」在範疇上重疊，也和 principle.statement_zh「死後依禮安葬、依禮祭祀」的正確分法不一致。",
   "suggested_fix_zh": "改成「生時事奉、死後安葬、死後祭祀三件事，皆以禮為準」，或寫成「生、死兩種情境（死後包括葬與祭）」。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### analects.02.05/original
孟懿子問孝。子曰：「無違。」樊遲御，子告之曰：「孟孫問孝於我，我對曰『無違』。」樊遲曰：「何謂也？」子曰：「生，事之以禮；死，葬之以禮，祭之以禮。」

### analects.02.05/translation
Chapter V. 1. Mang I asked what filial piety was. The Master said, "It is not being disobedient." 2. Soon after, as Fan Ch'ih was driving him, the Master told him, saying, "Mang-sun asked me what filial piety was, and I answered him,—'not being disobedient.'" 3. Fan Ch'ih said, "What did you mean?" The Master replied, "That parents, when alive, be served according to propriety; that, when dead, they should be buried according to propriety; and that they should be sacrificed to according to propriety."

### analects.02.05/commentary
孟懿子，魯大夫仲孫氏，名何忌。無違，謂不背於理。
樊遲，孔子弟子，名須。御，為孔子御車也。孟孫，即仲孫也。夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。
生事葬祭，事親之始終具矣。禮，即理之節文也。人之事親，自始至終，一於禮而不苟，其尊親也至矣。是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者，所以為聖人之言也。◯ 胡氏曰：「人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」

### int.an0205-08.chengzi  (interpreter: 程子（集注原文未區分程顥或程頤）; community: ic-zhuxi-jizhu; location: analects.02.08)
各因其材之高下，與其所失而告之，故不同也。

### int.an0205.hushi  (interpreter: 胡氏（集注所引；身分本輪未考定）; community: ic-zhuxi-jizhu; location: analects.02.05)
人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。

### int.an0205.zhuxi.fanchi  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。

### int.an0205.zhuxi.wuwei  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: analects.02.05)
無違，謂不背於理。
