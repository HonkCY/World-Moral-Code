# Round-3 fix task: clm.m4a17.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.m4a17.a",
 "segment_ids": [
  "mencius.4A.17"
 ],
 "tradition": "confucianism",
 "claim_type": "action_prohibition",
 "title_zh": "男女授受不親；嫂溺援之以手（權）",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "男女之間授受不親，這是禮。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.4A.17",
     "role": "original",
     "quote": "男女授受不親，禮也；"
    }
   ],
   "note_zh": "朱注：「授，與也。受，取也」，即給與、接取東西時不親身直接交接；Legge 譯作不讓手相觸。原文本身只說「授受不親」。"
  }
 },
 "justifications": [],
 "claimed_consequences": [
  {
   "statement_zh": "（就例外而言）嫂溺而不救，是豺狼。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "嫂溺不援，是豺狼也。"
     }
    ]
   },
   "outcome_type": "moral_evaluation",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "男女之間",
  "conditions_zh": "授受（給與、接取）時",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.4A.17",
     "role": "original",
     "quote": "男女授受不親"
    }
   ]
  }
 },
 "exceptions": [
  {
   "statement_zh": "嫂子溺水時，用手救她；孟子稱之為「權」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.4A.17",
      "role": "original",
      "quote": "嫂溺援之以手者，權也。"
     }
    ]
   }
  }
 ],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [
  "clm.m4a17.b"
 ],
 "known_issues_zh": [
  "例外與一般規則的優先關係，原文只用「權」字表達，沒有說「救人重於禮」；這個排序屬於推論。"
 ],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.4A.17",
   "candidate_ids": [
    "c1",
    "c2"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c1（禮的一般規定）與 c2（嫂溺必援）：原文把兩者放在同一句「禮也……權也」中。c2 中「救人重於禮」的排序是模型推論（模型已誠實標示），這裡不寫成原文主張。第二輪（獨立複核後）修訂：原則改回原文字面，「遞物接物、手相觸」的解釋註明出自朱注與 Legge。"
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
   "element": "claimed_consequences[0].direction",
   "problem_type": "classification",
   "explanation_zh": "原文「嫂溺不援，是豺狼也」所譴責的，是嫂子溺水時死守「授受不親」、不肯伸手的人。也就是說，「豺狼」這個評價落在「固守原則、不行權」的一方，不是落在「違反男女授受不親」的一方。把 direction 標成 if_violated，等於說違反此禮的人是豺狼，方向正好相反。statement_zh 前面加的「（就例外而言）」顯示策展人知道這點，但結構化欄位仍然是錯的。",
   "suggested_fix_zh": "把這條後果移到 exceptions[0] 底下，作為「不行權」的後果；或把 direction 改成表示「應行例外而未行」的值（例如 if_exception_not_applied），並在說明裡寫明：被評為豺狼的，是在嫂溺時仍拘守此禮的人。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "direction 仍為 if_violated。「豺狼」的評價落在嫂溺時拘守授受不親、不肯伸手的人身上，結構化欄位的意思和原文正好相反。statement_zh 的括註無法改正欄位值，resolution 也沒有回應這點。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "與 Sonnet n=2 同一問題。原文「嫂溺不援，是豺狼也」所譴責的，是溺嫂時仍拘守禮而不伸手的人。修訂版的 direction 仍為 if_violated，放在以「授受不親」為主的主張下，方向沒有改。known_issues_zh 沒有補充說明，也沒有改成 if_exception_not_applied 之類的值。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-2",
  "first_round_finding": {
   "element": "exceptions / 整體範圍（遺漏原文後半段）",
   "problem_type": "missing_reading",
   "explanation_zh": "原文後半段，淳于髡把「權」推到「天下溺」，孟子回答「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」，明確限制了「權」的適用範圍：個人急難可以手援，但救天下不能用同樣的方式（朱注把這解為不可「枉道求合」，並總結「直己守道，所以濟時；枉道殉人，徒為失己」）。這段直接界定了例外的邊界，claim 卻完全沒有記錄，讀者會以為「權」可以無限延伸。",
   "suggested_fix_zh": "在 exceptions[0] 補一條限制，或另立 scope 條件：「此權限於嫂溺之類的個人急難；救天下須以道，不可比照手援（原文：天下溺，援之以道……子欲手援天下乎？）」，layer 標為 primary_text。若引用朱注「枉道」的說法，另外標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "原文後半段「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」限定了「權」的範圍，修訂版的 exceptions、scope、known_issues_zh 仍然完全沒有記錄。這是 primary_text 層明白存在的內容。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "修訂版沒有記錄原文後半段「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」，也沒有說明權的適用範圍。exceptions 與 known_issues_zh 都沒有提到。可能另有其他主張涵蓋這一段，但提供的材料沒有顯示，curator 也沒有說明是不採納還是移到別處。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "exceptions[0] 的定位（禮與權的關係）",
   "problem_type": "missing_reading",
   "explanation_zh": "claim 把「權」當成「禮」的例外。原文把「禮也」和「權也」並列對舉，這樣讀可以成立。但朱注提出另一種讀法：「權而得中，是乃禮也」，也就是行權得當本身就是禮，不是禮的例外。這兩種讀法對「規則／例外」的結構有實質差別，claim 只採一種，也沒有在 known_issues 裡提到朱注的讀法。",
   "suggested_fix_zh": "在 known_issues_zh 或另建 interpretation 中註明：朱注認為「權而得中，是乃禮也」，權並不違禮，與把權視為禮的例外的讀法不同。這個朱注讀法應標為 tradition_commentary。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "同 sonnet n3：朱注「權而得中，是乃禮也」這個與「規則／例外」結構不同的讀法，仍未出現在 known_issues_zh 或 interpretation_ids。exceptions 仍把「權」當成禮的例外，沒有任何註記。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "修訂版仍把「權」當作禮的例外（exceptions[0]），known_issues_zh 沒有記錄朱注「權而得中，是乃禮也」這個不同讀法，與 Sonnet n=3 的第一部分相同。reading.interpretation_ids 為空，也沒有 tradition_commentary 條目。這項建議並沒有要求把任何東西標為 explicit，所以通用政策的理由不適用。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "justifications",
   "problem_type": "missing_reading",
   "explanation_zh": "原文沒有說明「男女授受不親」的理由，所以在 primary_text 層留空是正確的。不過，提供的朱注明白給了一個理由：「古禮，男女不親授受，以遠別也」。claim 沒有記錄這個注疏層的理由。",
   "suggested_fix_zh": "可新增一條 justification：「以遠男女之別」，layer 標為 tradition_commentary，證據引朱注「古禮，男女不親授受，以遠別也」，status 標為 interpretive，並清楚註明原文本身沒有給理由。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍為空。朱注「古禮，男女不親授受，以遠別也」沒有以 tradition_commentary/interpretive 收錄，也沒有在任何地方註明。resolution 沒有提出不採納的理由；一般政策只談 explicit 的使用和 runs/ 引用，跟這點無關。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "justifications 仍為空陣列。朱注「古禮，男女不親授受，以遠別也」給出的理由，仍沒有以 tradition_commentary/interpretive 記錄。該建議本來就是要求標為 interpretive，通用政策針對的是「要求標 explicit」，並不適用，所以不能算有理由的不採納。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-1",
  "first_round_finding": {
   "element": "principle.statement_zh / scope.conditions_zh（「遞物、接物」「不親手相觸」）",
   "problem_type": "layer_mislabel",
   "explanation_zh": "原文只有「男女授受不親，禮也」。「授受」解為遞物、接物，出自朱注「授，與也。受，取也」。「親」解為手與手相觸，則出自英譯 'hands to touch'，以及朱注「不親授受」。這些是注疏或譯文層的詮釋，卻以 layer=primary_text、status=explicit 記錄。scope 的引文「男女授受不親」也沒有直接說出「遞物、接物時」這個條件。",
   "suggested_fix_zh": "把原文能直接支持的部分（男女授受不親＝禮）標為 primary_text/explicit。「遞物接物」「手相觸」另外標為 tradition_commentary 或 translation 的 interpretive 證據，並補上朱注與譯文的引文。scope 的 status 改為 interpretive，或把這些說明放進 known_issues_zh。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "principle.statement_zh 已改回原文字面「男女之間授受不親，這是禮」，note_zh 也註明朱注「授，與也。受，取也」和 Legge 的「手相觸」譯法，原則部分已修正。不過 scope.conditions_zh 仍寫「授受（給與、接取）時」，括號裡的「給與、接取」是朱注的訓詁，卻仍標為 primary_text/explicit，證據只引「男女授受不親」。注疏層的意思仍留在原文層，所以只算部分修正。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "principle.statement_zh 已改回「男女之間授受不親，這是禮」，與原文相符；「遞物接物」「手相觸」已移入 note_zh，並註明出自朱注（授，與也；受，取也）與 Legge（hands to touch），這部分已修正。但 scope.conditions_zh 仍寫「授受（給與、接取）時」，標為 primary_text/explicit，其引文只有「男女授受不親」。「給與、接取」是朱注對「授受」的訓釋，這個條件仍是注疏層的內容，卻保留在原文層、explicit。故只算部分修正。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-2",
  "first_round_finding": {
   "element": "claimed_consequences[0]（direction: if_violated）與 claim_type: action_prohibition",
   "problem_type": "classification",
   "explanation_zh": "「嫂溺不援，是豺狼也」評價的是見死不救，也就是違反「該救」的要求。它並不是違反「男女授受不親」這條禁令的後果。這筆後果掛在以禁令為主的主張上，direction 標 if_violated，容易讓人誤以為違反授受不親就被稱豺狼。curator 加的「（就例外而言）」括註是補充，不是原文。主張同時包含禁令、例外下的許可或義務、以及不救的負面評價，只用 action_prohibition 一個類型，涵蓋不夠。",
   "suggested_fix_zh": "把這筆後果移到例外或「救溺」那一條規範之下，或另立一個 rescue_duty 主張。若保留在這裡，要在 known_issues_zh 說明它對應的是「不履行例外情境下的救援」，而不是違反授受不親。同時檢討 claim_type 是否需要複合類型。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "claimed_consequences[0] 仍掛在 action_prohibition 主張下，direction 仍是 if_violated，只靠「（就例外而言）」括註補救，known_issues_zh 也沒有說明。claim_type 沒有檢討。原文「嫂溺不援，是豺狼也」評價的是不援救的人，不是違反授受不親的人，原指摘成立，修訂版沒有處理，resolution 也沒有說明不採納的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "claimed_consequences[0] 仍掛在此主張下，direction 仍為 if_violated，claim_type 仍為 action_prohibition。known_issues_zh 沒有任何說明，指出「豺狼」評價的是不救溺嫂，不是違反授受不親。「（就例外而言）」括註仍在，且仍放在 explicit/primary_text 的 statement_zh 裡。curator 的處理說明與通用政策（只講 explicit 的保留）都沒有回應這一點，沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "exceptions[0] 與 known_issues_zh（對「權」的處理）",
   "problem_type": "missing_reading",
   "explanation_zh": "提供的朱注把「權」解為「稱物輕重而往來以取中者」，並說「權而得中，是乃禮也」。照這個讀法，嫂溺援手不是違禮的例外，而是權衡後仍合於禮。這個讀法和「一般規則與例外並列」的讀法不同。譯文則把「權」譯為 'peculiar exigency'，把授受不親稱為 'general rule'。claim 只註記「優先關係屬於推論」，沒有記錄朱注這個關於「權」與「禮」關係的明確說法。朱注另有「以遠別也」，這是授受不親的理由，justifications 卻是空的。這不算捏造，但漏掉了來源明確提供的內容。",
   "suggested_fix_zh": "在 known_issues_zh 補一條：朱注把「權」解為取中，且「權而得中，是乃禮也」，與「例外」的讀法有差異。可另設 interpretation 或 tradition_commentary 層的條目。justifications 可加入朱注的「以遠別也」，標為 tradition_commentary/interpretive。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "修訂版 known_issues_zh 只說「優先關係屬於推論」，沒有記錄朱注「權而得中，是乃禮也」把權視為合於禮、而非禮之例外的讀法。interpretation_ids 仍是空的，雖然來源中有 int.m4a17.zhuxi.quan。justifications 也仍然空著，沒有收入朱注「以遠別也」。alternatives 列了 clm.m4a17.b，但提供的材料看不出 b 是否涵蓋朱注讀法，本 claim 本身也沒有任何指向。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍只有「優先關係屬於推論」一條，沒有記錄朱注「權而得中，是乃禮也」（權不是違禮的例外，而是取中合禮）。justifications 仍是空的，沒有收朱注「以遠別也」。alternatives 雖指向 clm.m4a17.b，但在提供的材料中無法確認 b 就是朱注的讀法，主張本身也沒有說明。此點未被 curator 回應，也不屬於通用政策所說的「不採納」類別。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "principle.support.note_zh",
   "problem_type": "other",
   "explanation_zh": "note_zh 寫「朱注：『授，與也。受，取也』，即給與、接取東西時不親身直接交接」。朱注只訓了「授」「受」，又說「男女不親授受」，並沒有把「親」解為「親身直接交接」。「不親身直接交接」是整理者自己的轉述，緊接在朱注引文後面，容易讓人以為這也是朱注的訓解，出處歸屬不清。",
   "suggested_fix_zh": "把整理者的轉述和朱注分開，例如改成：「朱注：『授，與也。受，取也』（只訓授受二字）；『親』解為親身直接交接，是整理者的理解；Legge 譯作不讓手相觸。」"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "curation_notes_zh（「遞物接物、手相觸」的解釋註明出自朱注與 Legge）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "curation_notes_zh 說「遞物接物」的解釋出自朱注，但朱注原文是「授，與也。受，取也」，沒有「遞物、接物」的字眼。修訂後的 note_zh 實際上也改用「給與、接取」。整理紀錄的描述和朱注原文、修訂內容都不一致。",
   "suggested_fix_zh": "把整理紀錄改成「『給與、接取』的訓解出自朱注（授，與也；受，取也），『手相觸』出自 Legge 譯文」。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "scope.conditions_zh 與 scope.support",
   "problem_type": "layer_mislabel",
   "explanation_zh": "principle 已改回字面，但 scope.conditions_zh「授受（給與、接取）時」仍把朱注的訓詁寫進 primary_text/explicit 欄位，和 principle.note_zh「原文本身只說『授受不親』」的處理方式不一致。",
   "suggested_fix_zh": "conditions_zh 改成「授受時」，「給與、接取」移到 scope 的 note_zh 並註明出自朱注；或另外加一筆 tradition_commentary 證據，引「授，與也。受，取也」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope.conditions_zh（「授受（給與、接取）時」）與 scope.support",
   "problem_type": "layer_mislabel",
   "explanation_zh": "修訂版把 principle 改回原文字面，但 scope 仍以 primary_text/explicit 記錄「授受（給與、接取）時」。引文只有「男女授受不親」。括號裡的「給與、接取」來自朱注「授，與也。受，取也」，是注疏層的訓釋。同一份 claim 的 principle.note_zh 已承認這是朱注的解釋，兩處標示不一致。",
   "suggested_fix_zh": "scope.conditions_zh 改為貼近原文的說法（例如「授受時」），或把 scope 改為 interpretive，並註明「給與、接取」出自朱注。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "principle.support.note_zh（「即給與、接取東西時不親身直接交接」）",
   "problem_type": "other",
   "explanation_zh": "note_zh 先引朱注「授，與也。受，取也」，再用「即……」接上「給與、接取東西時不親身直接交接」。朱注只訓釋「授」「受」二字，並說「古禮，男女不親授受，以遠別也」，沒有說「東西」，也沒有說「親身直接交接」。「不親身直接交接」是整理者對「親」的解釋，這裡寫來像是朱注本身的意思。Legge 的 'allow their hands to touch' 又是另一個層次的說法。三者混在同一句裡，來源界線不清楚，且放在 primary_text/explicit 的 note 中。",
   "suggested_fix_zh": "分開寫：朱注只訓「授、受」；「不親身直接交接」註明是整理者的理解；「手相觸」另標 Legge 譯文。或把這段說明放到 tradition_commentary 或 translation 層的證據中。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "claimed_consequences[0].statement_zh 的括註「（就例外而言）」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "括註「（就例外而言）」是整理者加入的，不在原文「嫂溺不援，是豺狼也」中，但這句話整體標為 primary_text/explicit。它又與 direction=if_violated 互相矛盾：括註說的是例外情境，direction 卻指向違反「授受不親」這條原則。",
   "suggested_fix_zh": "statement_zh 改回與原文一致的說法，去掉括註。把「這評價針對溺嫂時不救的人」寫進 known_issues_zh，並修正 direction。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### mencius.4A.17/original
淳于髡曰：「男女授受不親，禮與？」孟子曰：「禮也。」曰：「嫂溺則援之以手乎？」曰：「嫂溺不援，是豺狼也。男女授受不親，禮也；嫂溺援之以手者，權也。」曰：「今天下溺矣，夫子之不援，何也？」曰：「天下溺，援之以道；嫂溺，援之以手。子欲手援天下乎？」

### mencius.4A.17/translation
Chun Yu Kun said, 'Is it the rule that males and females shall not allow their hands to touch in giving or receiving anything?' Mencius replied, 'It is the rule.' Kun asked, 'If a man's sister-in-law be drowning, shall he rescue her with his hand?' Mencius said, 'He who would not so rescue the drowning woman is a wolf. For males and females not to allow their hands to touch in giving and receiving is the general rule; when a sister-in-law is drowning, to rescue her with the hand is a peculiar exigency.' Kun said, 'The whole kingdom is drowning. How strange it is that you will not rescue it!' Mencius answered, 'A drowning kingdom must be rescued with right principles, as a drowning sister-in-law has to be rescued with the hand. Do you wish me to rescue the kingdom with my hand?'

### mencius.4A.17/commentary
與，平聲。援，音爰。淳於，姓；髡，名；齊之辯士。授，與也。受，取也。古禮，男女不親授受，以遠別也。援，救之也。權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。
言今天下大亂，民遭陷溺，亦當從權以援之，不可守先王之正道也。
言天下溺，惟道可以捄之，非若嫂溺可手援也。今子欲援天下，乃欲使我枉道求合，則先失其所以援之之具矣。是欲使我以手援天下乎？此章言直己守道，所以濟時；枉道殉人，徒為失己。

### int.m4a17.zhuxi.quan  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.4A.17)
權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。
