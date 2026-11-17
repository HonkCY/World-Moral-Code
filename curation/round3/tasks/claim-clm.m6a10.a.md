# Round-3 fix task: clm.m6a10.a

## Current claim (data/claims, exactly as stored)
```json
{
 "id": "clm.m6a10.a",
 "segment_ids": [
  "mencius.6A.10"
 ],
 "tradition": "confucianism",
 "claim_type": "value_ranking",
 "title_zh": "舍生取義",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "生與義都是我想要的；兩者不能兼得時，捨生而取義。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。"
    }
   ],
   "note_zh": "原文是第一人稱的偏好宣示，再以「人皆有之」推廣（見前提與適用範圍）。"
  }
 },
 "justifications": [
  {
   "statement_zh": "魚與熊掌：兩者不可兼得時，捨魚取熊掌。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"
     }
    ]
   },
   "kind": "analogy"
  },
  {
   "statement_zh": "反事實：若人最想要的莫過於生，就會用盡一切求生的手段；但人確有不用的手段，可見有比生更想要的東西。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "如使人之所欲莫甚於生，則凡可以得生者，何不用也？"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "由是則生而有不用也"
     }
    ]
   },
   "kind": "thought_experiment"
  },
  {
   "statement_zh": "一簞食、一豆羹，得之則生、不得則死；但被呼喝著給，路人不受；被踐踏著給，乞丐也不屑。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "一簞食，一豆羹，得之則生，弗得則死。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。"
     }
    ],
    "note_zh": "朱注說這是「猶惡無禮」；「無禮」是朱注的概括，原文只描述呼喝、踐踏的給法。"
   },
   "kind": "exemplar"
  }
 ],
 "claimed_consequences": [
  {
   "statement_zh": "為了宮室之美、妻妾之奉、讓所認識的窮乏者得到我的接濟，就不分辨禮義而接受萬鐘，這叫做「失其本心」。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "萬鐘則不辨禮義而受之。"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為宮室之美為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為妻妾之奉為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "今為所識窮乏者得我而為之"
     },
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "此之謂失其本心。"
     }
    ],
    "note_zh": "朱注把「所識窮乏者得我」解為「感我之惠」（受惠者的感恩）；本筆依原文字面。"
   },
   "outcome_type": "character",
   "direction": "if_violated"
  }
 ],
 "scope": {
  "addressees_zh": "原文以第一人稱「我」宣示，再以「人皆有之」推廣到所有人",
  "conditions_zh": "生與義不可兼得時",
  "support": {
   "status": "interpretive",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "非獨賢者有是心也，人皆有之"
    },
    {
     "segment_id": "mencius.6A.10",
     "role": "original",
     "quote": "二者不可得兼"
    }
   ],
   "note_zh": "「人皆有之」說的是人人都有此心（描述）；「人人都應如此行」是由此推出的。"
  }
 },
 "exceptions": [],
 "assumptions": [
  {
   "statement_zh": "「所欲有甚於生」之心人人皆有，賢者只是能不喪失。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "mencius.6A.10",
      "role": "original",
      "quote": "非獨賢者有是心也，人皆有之，賢者能勿喪耳。"
     }
    ]
   },
   "kind": "anthropological"
  },
  {
   "statement_zh": "朱熹注：此心是「秉彝義理之良心」。",
   "support": {
    "status": "interpretive",
    "layer": "tradition_commentary",
    "evidence": [
     {
      "interpretation_id": "int.m6a10.zhuxi.liangxin",
      "quote": "乃秉彝義理之良心"
     }
    ]
   },
   "kind": "metaphysical"
  }
 ],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [],
 "provenance": {
  "extraction": {
   "run_id": "2026-11-17-sonnet-v1",
   "unit_id": "mencius.6A.10",
   "candidate_ids": [
    "c1",
    "c2",
    "c3"
   ],
   "relation_to_candidates": "merged"
  },
  "curation": {
   "by": "agent:claude-opus-5-5",
   "date": "2026-11-17",
   "notes_zh": "合併候選 c1（舍生取義）、c2（不受無禮義之萬鐘）、c3（本心）。c2 的「不受萬鐘」在原文中是同一論證的延伸，改寫成本筆的「宣稱後果」。第二輪（獨立複核後）修訂：刪去「感恩」與「無禮」兩處朱注用語；補上「得之則生，弗得則死」；後果補齊引文；適用範圍分開描述與推論；刪去「理學」定性。"
  }
 }
}
```

## Outstanding items (13)
P-* = a first-round finding that a re-checker judged not (fully) fixed, with the re-checkers' comments. N* = a new issue raised by a re-checker. Items may duplicate each other.
```json
[
 {
  "item": "P-opus-5-5-3",
  "first_round_finding": {
   "element": "scope.conditions_zh",
   "problem_type": "wrong_scope",
   "explanation_zh": "條件只寫「生與義不可兼得時」，但原文後半段把論證延伸到沒有生死危機的情境：接受萬鐘這種日常利祿的時候，也應該拒絕（「是亦不可以已乎」）。朱注也點出這一點：「或能決死生於危迫之際，而不免計豐約於宴安之時」。只寫生死關頭，會讓範圍比原文窄。",
   "suggested_fix_zh": "在 scope 或另一條陳述中補上：原文也要求在非生死的利祿取捨中，同樣不可不辨禮義（引「萬鐘則不辨禮義而受之……是亦不可以已乎」）。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "conditions_zh 還是只有「生與義不可兼得時」，沒有補上原文延伸到非生死情境（萬鐘、「是亦不可以已乎」）的要求。結果 claimed_consequences 描述的萬鐘情境落在 scope 條件之外，兩者不一致。沒有說明理由。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "scope.conditions_zh 仍只寫「生與義不可兼得時」，沒有擴充，也沒有在 known_issues 說明。claimed_consequences 現在確實呈現了「非生死情境下受萬鐘而不辨禮義＝失本心」，算是補了一部分內容。但它沒有引「是亦不可以已乎」，也沒有引「鄉為身死而不受」的對比，範圍比原文窄的問題沒有在 scope 層處理。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-4",
  "first_round_finding": {
   "element": "principle / 整體",
   "problem_type": "missing_reading",
   "explanation_zh": "原文同時提出兩組對稱的主張：「所欲有甚於生者，故不為苟得」，以及「所惡有甚於死者，故患有所不辟」。後一組是「有比死更厭惡的東西，所以有些禍患不迴避」，屬於明文內容，但 claim 完全沒有呈現，反事實論證也只引了「欲」的一半，略過「使人之所惡莫甚於死者……何不為也」。",
   "suggested_fix_zh": "在 principle 或 justifications 中補上「惡有甚於死、患有所不辟」和「不為苟得」，並在證據中引出這兩句原文。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "原文明文的「所惡有甚於死者，故患有所不辟」「故不為苟得也」，以及「使人之所惡莫甚於死者…何不為也」的平行論證，修訂後的 claim 都沒有呈現，也沒有在 notes 或 known_issues 說明只取「欲生」一支的理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "原文「所惡有甚於死、患有所不辟」和「不為苟得」的平行主張，在 principle 和 justifications 裡仍然都沒有。反事實論證仍只有「欲生」一支，也沒有任何 note 說明這是刻意取捨。resolution 和 policy 都沒有談這一條。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-5",
  "first_round_finding": {
   "element": "justifications[1].evidence",
   "problem_type": "other",
   "explanation_zh": "陳述包含結論「但人確有不用的手段，可見有比生更重的東西」，可是證據只引了假設前件「如使人之所欲莫甚於生，則凡可以得生者，何不用也？」。真正支持結論的「由是則生而有不用也……是故所欲有甚於生者」沒有引出來。",
   "suggested_fix_zh": "把證據引文擴充到「由是則生而有不用也，由是則可以辟患而有不為也。是故所欲有甚於生者，所惡有甚於死者」。"
  },
  "recheck": [
   {
    "status": "partially_fixed",
    "comment_zh": "已補「由是則生而有不用也」，但陳述的結論「可見有比生更想要的東西」直接對應的「是故所欲有甚於生者」仍沒有引出來，結論只靠前提間接支持。"
   },
   {
    "status": "partially_fixed",
    "comment_zh": "已補上「由是則生而有不用也」，事實前提有了引文支持。但陳述裡的「可見有比生更想要的東西」，對應原文「是故所欲有甚於生者」，這句沒有引。陳述仍標 explicit，結論部分少了直接引文。"
   }
  ]
 },
 {
  "item": "P-opus-5-5-7",
  "first_round_finding": {
   "element": "assumptions（朱熹詮釋）",
   "problem_type": "missing_reading",
   "explanation_zh": "朱注明確把本章的「本心」和「是心」定為「羞惡之心」：「本心，謂羞惡之心」「此章言羞惡之心，人所固有」。他也解釋眾人為什麼會喪失這顆心：「眾人汨於利欲而忘之」「物慾之蔽」。claim 只收了「秉彝義理之良心」，沒有收朱熹把本章歸入四端中羞惡之心的這個核心讀法。",
   "suggested_fix_zh": "另立一條 tradition_commentary／interpretive 的 assumption：朱熹以「羞惡之心」解釋本心，並把喪失本心歸因於利欲、物慾之蔽。標明這是注疏層，不在原文。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "朱熹以「羞惡之心」解本心和是心、並歸因於「汨於利欲」「物慾之蔽」，這組讀法仍沒有收進 assumptions。已有的 int.m6a10.zhuxi.benxin 也沒有用上，且沒有說明理由。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "assumptions 仍只有「秉彝義理之良心」。朱注把本心和是心定為羞惡之心，以及歸因於利欲、物慾之蔽的讀法，仍然沒有收進來。resolution 沒有處理，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-3",
  "first_round_finding": {
   "element": "claimed_consequences[0]：direction=if_violated 與 principle 的關係",
   "problem_type": "wrong_scope",
   "explanation_zh": "principle 的條件是「生與義不可兼得」。「失其本心」說的是另一種情況：萬鐘並非維生所必需，卻不辨禮義而受之。這是從「寧死不受嘑蹴之食」推到「卻為宮室妻妾受萬鐘」的對比論證，並不是「違反舍生取義」的後果。把它掛在「if_violated」下，是把兩個不同層次的情形混在一起。原文也沒有說「若捨義取生就會失本心」。",
   "suggested_fix_zh": "把這條後果拆成獨立主張（例如「不辨禮義受萬鐘即失本心」），或在 known_issues / 陳述中說明它是以輕對重的類推，不是生義衝突時的直接後果。同時重新檢查 direction 與 outcome_type 的標法。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "這條後果仍標 direction=if_violated、outcome_type=character，掛在「生義不可兼得時捨生取義」底下。known_issues 是空的，curation_notes 也沒交代為什麼不改。原文的萬鐘一段沒有生死危機，是「鄉為身死而不受，今為…為之」的以輕對重對比，不是違反 principle 的直接後果。這條意見成立，但沒有處理。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "direction 仍是 if_violated，outcome_type 仍是 character。原則的條件是生義不可兼得，這條講的是以萬鐘換宮室妻妾，兩者層次不同。修訂沒有拆成獨立主張，也沒有在 known_issues 或陳述裡說明這是以輕對重的類推。resolution 和 policy 都沒有談這一條，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-6",
  "first_round_finding": {
   "element": "reading.interpretation_ids / interpretation_status 與 assumptions[1]",
   "problem_type": "other",
   "explanation_zh": "reading.interpretation_ids 是空陣列，basis 是 primary_text，interpretation_status 是 direct_textual_claim。但 assumptions 裡又引用 int.m6a10.zhuxi.liangxin（朱熹，tradition_commentary）。同一筆主張內部不一致：整體聲稱不依賴詮釋，卻放進了一條注疏詮釋當前提。朱熹的「良心」是在解釋所欲所惡「有甚於生死者」是什麼，並不是原文的前提。",
   "suggested_fix_zh": "把這條朱熹詮釋移到單獨的 interpretation 主張，或把 int.m6a10.zhuxi.liangxin 加進 reading.interpretation_ids。同時說明主張的 primary_text 部分和注疏部分是分開處理的。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "reading.interpretation_ids 還是空陣列，interpretation_status 還是 direct_textual_claim，assumptions[1] 卻引用 int.m6a10.zhuxi.liangxin（tradition_commentary）。內部不一致沒有處理，修訂說明也沒提理由。一般政策只講 explicit/interpretive 的約定，和這個問題無關。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "reading.interpretation_ids 仍是 []，basis 仍是 primary_text，interpretation_status 仍是 direct_textual_claim，assumptions[1] 卻仍引用 int.m6a10.zhuxi.liangxin。assumptions[1] 本身標了 tradition_commentary 和「朱熹注」，歸屬是清楚的。但 reading 區塊與這個元素仍然互相矛盾，resolution 沒有處理，也沒有說明為何保留。"
   }
  ]
 },
 {
  "item": "P-sonnet-5-5-8",
  "first_round_finding": {
   "element": "claimed_consequences[0]：「本心」的讀法",
   "problem_type": "missing_reading",
   "explanation_zh": "提供的朱熹注明確把「本心」解為「羞惡之心」（「本心，謂羞惡之心」「羞惡之本心」），並說明「喪」是眾人被物慾所蔽。這是原文以外注疏提供的具體讀法，但主張只用「失其本心」，沒有交代本心指什麼，也沒有標出這個讀法。",
   "suggested_fix_zh": "在 known_issues_zh 或獨立的 interpretation 中註明：朱熹把本心解為羞惡之心；原文只說「本心」，其內涵不能當成已解決的事實。"
  },
  "recheck": [
   {
    "status": "not_fixed",
    "comment_zh": "知識庫裡已有 int.m6a10.zhuxi.benxin（「本心，謂羞惡之心」），但主張完全沒有引用。known_issues 是空的，也沒有說明為什麼不收。"
   },
   {
    "status": "not_fixed",
    "comment_zh": "known_issues_zh 仍是空陣列，也沒有收 int.m6a10.zhuxi.benxin（本心＝羞惡之心）。「失其本心」仍只是原文字面，沒有交代朱注讀法。resolution 和 policy 都沒有處理這條，也沒有說明不採納的理由。"
   }
  ]
 },
 {
  "item": "N1",
  "new_issue": {
   "element": "claimed_consequences[0].statement_zh 與 evidence（截去「鄉為身死而不受」）",
   "problem_type": "unsupported_statement",
   "explanation_zh": "原文「此之謂失其本心」指的是一組對比：「鄉為身死而不受，今為宮室之美為之……是亦不可以已乎？」從前寧死不受嘑蹴之食，現在卻為身外之物接受萬鐘。修訂後的引文只截取「今為…為之」，把「鄉為身死而不受」和「是亦不可以已乎」都切掉了，陳述因此變成一般規則：「為了這三者不辨禮義受萬鐘＝失本心」。原文論證的關鍵在前後不一致，這樣寫遺漏了，也讓這條後果看起來比原文更獨立、更普遍。",
   "suggested_fix_zh": "引文改用完整句，例如「鄉為身死而不受，今為宮室之美為之」等三句，並加上「是亦不可以已乎？」。陳述改為「從前寧死不受（嘑蹴之食），如今卻為宮室、妻妾、所識窮乏者而不辨禮義受萬鐘，這叫失其本心」。"
  }
 },
 {
  "item": "N2",
  "new_issue": {
   "element": "scope.support（layer=primary_text，status=interpretive）與 note「「人人都應如此行」是由此推出的」",
   "problem_type": "layer_mislabel",
   "explanation_zh": "note 自己承認「人人都應如此行」不在原文，是推論出來的；原文只說「人皆有之」（有此心）。這個規範性推論是整理者或模型做的，卻仍標成 primary_text 層。按本庫的層級約定，原文沒說、由整理者推出的內容應該歸 model_inference 或 curator 層；放在 primary_text 層會讓讀者以為是原文本身的詮釋空間。addressees_zh 的「推廣到所有人」也有同樣的含糊：原文推廣到所有人的是「有是心」，不是第一人稱的「舍生取義」宣示。",
   "suggested_fix_zh": "把 addressees 的規範性推論改標為 model_inference（或 curator）層。conditions_zh 和「人皆有是心」仍可保留在 primary_text。addressees_zh 改成「原文以第一人稱宣示；原文說『是心』人皆有之，由此推論適用於所有人（推論）」。"
  }
 },
 {
  "item": "N3",
  "new_issue": {
   "element": "assumptions[0].statement_zh：「「所欲有甚於生」之心人人皆有」",
   "problem_type": "unsupported_statement",
   "explanation_zh": "原文「是心」承接的是「是故所欲有甚於生者，所惡有甚於死者」，同時包含欲與惡兩面。陳述只寫「所欲有甚於生」，省略了「所惡有甚於死」。而且引文「非獨賢者有是心也，人皆有之，賢者能勿喪耳。」沒有包含界定「是心」的前文，陳述裡「是心＝所欲有甚於生之心」這個等同沒有被引文直接支持。",
   "suggested_fix_zh": "引文擴充為「是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。」陳述改為「所欲有甚於生、所惡有甚於死之心人人皆有，賢者只是能不喪失」。"
  }
 },
 {
  "item": "N4",
  "new_issue": {
   "element": "scope（addressees_zh、note_zh）與 principle.support.note_zh",
   "problem_type": "layer_mislabel",
   "explanation_zh": "scope 的 layer 標 primary_text，status 標 interpretive，但 note_zh 自己承認「人人都應如此行」是推出來的，不是原文所說。addressees_zh 卻寫「再以「人皆有之」推廣到所有人」，principle 的 note 也寫「再以「人皆有之」推廣」，把推廣這個動作寫成原文做的事。原文「人皆有之」只說人人都有「所欲有甚於生、所惡有甚於死」的心，並沒有把「舍生取義」這個行動規範推廣到所有人。推廣是策展者的推論，不該用 primary_text 層描述成原文的行為。",
   "suggested_fix_zh": "addressees_zh 改成「原文是第一人稱的宣示；「人皆有之」說人人皆有此心；適用於所有人是由此推出」。推論部分單獨標為 model_inference 層。principle 的 note 也把「推廣」改成「可由人皆有之推廣」。"
  }
 },
 {
  "item": "N5",
  "new_issue": {
   "element": "claimed_consequences[0].statement_zh 與 evidence",
   "problem_type": "unsupported_statement",
   "explanation_zh": "陳述寫成「為了宮室…就不分辨禮義而接受萬鐘，這叫做失其本心」，好像為這些目的受萬鐘本身就是失本心。原文的論證結構是對比：「鄉為身死而不受，今為宮室之美為之」（先前寧死不受，現在卻為這些而受），再以「是亦不可以已乎」收尾，然後才說「此之謂失其本心」。evidence 引了三句「今為…為之」，但沒有引「鄉為身死而不受」，也沒有引「是亦不可以已乎」。失其本心的根據正是先前寧死不受與現在受之之間的落差，陳述和引文都漏了這個，連同 direction=if_violated 一起，讓後果看起來像是違反「舍生取義」的直接結果。",
   "suggested_fix_zh": "陳述加上對比：「先前寧死不受嘑蹴之食，如今為宮室、妻妾、所識窮乏者卻受萬鐘而不辨禮義，是亦不可以已乎；此之謂失其本心」。evidence 補上「鄉為身死而不受」和「是亦不可以已乎」。direction 與 outcome_type 的標法一併重新檢查。"
  }
 },
 {
  "item": "N6",
  "new_issue": {
   "element": "assumptions[0].statement_zh",
   "problem_type": "wrong_scope",
   "explanation_zh": "陳述只寫「「所欲有甚於生」之心人人皆有」。evidence 的「是心」在原文上承「所欲有甚於生者，所惡有甚於死者」，兩者並提。陳述只留了「欲」一半，和 principle、justifications 一樣漏掉「惡」的那一半。",
   "suggested_fix_zh": "改成「所欲有甚於生、所惡有甚於死之心，人人皆有，賢者只是能不喪失」，或在 note 說明本筆有意只記「欲」一支。"
  }
 }
]
```

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### mencius.6A.10/original
孟子曰：「魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？由是則生而有不用也，由是則可以辟患而有不為也。是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。一簞食，一豆羹，得之則生，弗得則死。嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。萬鐘則不辨禮義而受之。萬鐘於我何加焉？為宮室之美、妻妾之奉、所識窮乏者得我與？鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？此之謂失其本心。」

### mencius.6A.10/translation
Mencius said, 'I like fish, and I also like bear's paws. If I cannot have the two together, I will let the fish go, and take the bear's paws. So, I like life, and I also like righteousness. If I cannot keep the two together, I will let life go, and choose righteousness. I like life indeed, but there is that which I like more than life, and therefore, I will not seek to possess it by any improper ways. I dislike death indeed, but there is that which I dislike more than death, and therefore there are occasions when I will not avoid danger. If among the things which man likes there were nothing which he liked more than life, why should he not use every means by which he could preserve it? If among the things which man dislikes there were nothing which he disliked more than death, why should he not do everything by which he could avoid danger? There are cases when men by a certain course might preserve life, and they do not employ it; when by certain things they might avoid danger, and they will not do them. Therefore, men have that which they like more than life, and that which they dislike more than death. They are not men of distinguished talents and virtue only who have this mental nature. All men have it; what belongs to such men is simply that they do not lose it. Here are a small basket of rice and a platter of soup, and the case is one in which the getting them will preserve life, and the want of them will be death; if they are offered with an insulting voice, even a tramper will not receive them, or if you first tread upon them, even a beggar will not stoop to take them. And yet a man will accept of ten thousand zhong, without any consideration of propriety or righteousness. What can the ten thousand chung add to him? When he takes them, is it not that he may obtain beautiful mansions, that he may secure the services of wives and concubines, or that the poor and needy of his acquaintance may be helped by him? In the former case the offered bounty was not received, though it would have saved from death, and now the emolument is taken for the sake of beautiful mansions. The bounty that would have preserved from death was not received, and the emolument is taken to get the service of wives and concubines. The bounty that would have saved from death was not received, and the emolument is taken that one's poor and needy acquaintance may be helped by him. Was it then not possible likewise to decline this? This is a case of what is called "Losing the proper nature of one's mind."'

### mencius.6A.10/commentary
舍，上聲。魚與熊掌皆美味，而熊掌尤美也。
惡、辟，皆去聲，下同。釋所以舍生取義之意。得，得生也。欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心，是以欲生而不為苟得，惡死而有所不避也。
設使人無秉彝之良心，而但有利害之私情，則凡可以偷生免死者，皆將不顧禮義而為之矣。
由其必有秉彝之良心，是以其能舍生取義如此。
喪，去聲。羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳。
食，音嗣。嘑，呼故反。蹴，子六反。豆，木器也。嘑，咄啐之貌。行道之人，路中凡人也。蹴，踐踏也。乞人，丐乞之人也。不屑，不以為潔也。言雖欲食之急而猶惡無禮，有寧死而不食者。是其羞惡之本心，欲惡有甚於生死者，人皆有之也。
為，去聲。與，平聲。萬鐘於我何加，言於我身無所增益也。所識窮乏者得我，謂所知識之窮乏者感我之惠也。上言人皆有羞惡之心，此言眾人所以喪之。由此三者，蓋理義之心雖曰固有，而物慾之蔽，亦人所易昏也。
鄉、為，並去聲。為之之為，並如字。言三者身外之物，其得失比生死為甚輕。鄉為身死猶不肯受嘑蹴之食，今乃為此三者而受無禮義之萬鐘，是豈不可以止乎？本心，謂羞惡之心。此章言羞惡之心，人所固有。或能決死生於危迫之際，而不免計豐約於宴安之時，是以君子不可頃刻而不省察於斯焉。

### int.m6a10.zhuxi.benxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
本心，謂羞惡之心。

### int.m6a10.zhuxi.liangxin  (interpreter: 朱熹（1130–1200）; community: ic-zhuxi-jizhu; location: mencius.6A.10)
欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心
