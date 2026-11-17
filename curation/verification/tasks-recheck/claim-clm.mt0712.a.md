# Re-check of revised claim: clm.mt0712.a

## The REVISED claim
```json
{
 "id": "clm.mt0712.a",
 "segment_ids": [
  "matthew.07.12"
 ],
 "tradition": "christianity",
 "claim_type": "action_obligation",
 "title_zh": "金律：你們願意人怎樣待你們，也要怎樣待人",
 "reading": {
  "basis": "primary_text",
  "interpretation_ids": [],
  "community": null
 },
 "principle": {
  "statement_zh": "凡你們希望別人怎樣對待你們，你們也要照樣對待他們。",
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "translation",
     "quote": "whatever you desire for men to do to you, you shall also do to them"
    }
   ],
   "note_zh": "（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
  }
 },
 "justifications": [
  {
   "statement_zh": "因為這就是律法和先知。",
   "support": {
    "status": "explicit",
    "layer": "primary_text",
    "evidence": [
     {
      "segment_id": "matthew.07.12",
      "role": "original",
      "quote": "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"
     }
    ],
    "note_zh": "γάρ 讓這句成為理由。它可以讀成訴諸經典權威，也可以讀成「這條原則等同或總結律法與先知」；分類由整理者保留未定。"
   },
   "kind": "other"
  }
 ],
 "claimed_consequences": [],
 "scope": {
  "addressees_zh": "受話者「你們」（第二人稱；本段沒有界定其身分）；對待的對象是「人」",
  "conditions_zh": null,
  "support": {
   "status": "explicit",
   "layer": "primary_text",
   "evidence": [
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "ὅσα ἐὰν θέλητε"
    },
    {
     "segment_id": "matthew.07.12",
     "role": "original",
     "quote": "οἱ ἄνθρωποι"
    }
   ]
  }
 },
 "exceptions": [],
 "assumptions": [],
 "interpretation_status": "direct_textual_claim",
 "alternatives": [],
 "known_issues_zh": [
  "句首 οὖν（所以）表示承接前文；本段只收 7:12，承接的內容沒有收錄。"
 ],
 "_file": "data/claims/matthew.json",
 "curation_notes_zh": "候選 c1。第二輪（獨立複核後）修訂：原文證據補上命令主句 οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς；理由刪去「概括」並改為未定分類；受話者改為「你們」。"
}
```

## First-round audit findings (against the PREVIOUS version)
```json
[
 {
  "auditor": "claude-sonnet-5-5",
  "n": 1,
  "element": "scope.addressees_zh / scope.support",
  "problem_type": "invented_content",
  "explanation_zh": "scope 把受話者寫成「聽講的門徒」，並標為 explicit、layer=primary_text。提供的原文與譯文只有一節（太 7:12），完全沒有出現「門徒」或「聽講」。引文 \"for men to do to you\" 只能支持「對象是人」，不能支持受話者是門徒。這部分來自對上下文的外部知識，不在給定文本內。",
  "suggested_fix_zh": "刪去「聽講的門徒」，或在僅有本節文本時把受話者寫成「第二人稱複數（你們）」。若要保留「門徒」，須補上前後文 segment 作為證據，並標為 interpretive 或 curator 層。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 2,
  "element": "justifications[0].statement_zh（括號補充）",
  "problem_type": "unsupported_statement",
  "explanation_zh": "經文只說「這就是律法和先知」(οὗτος ... ἐστιν ὁ νόμος καὶ οἱ προφῆται)。括號裡的「這條原則概括了律法與先知書」是 summarize 的詮釋性說法，經文並未明說「概括」。此外，把它與經文並列且標為 explicit，會讓讀者以為「概括」也是經文所說。",
  "suggested_fix_zh": "把括號補充刪掉，或改成中性說法「這就是律法和先知」。若保留「概括」的讀法，另列為 interpretive，並引用注疏。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 3,
  "element": "justifications[0].kind = appeal_to_authority",
  "problem_type": "classification",
  "explanation_zh": "「因為這就是律法和先知」(γάρ) 是給出理由。它可以讀作訴諸經典權威，也可以讀作說明此誡命的內容或總結，文本沒有指定是哪一種。把 kind 直接定為 appeal_to_authority，是 curator 的分類，並非文本明示。",
  "suggested_fix_zh": "在 known_issues 註明 kind 是 curator 判斷；或改用更中性的類別，例如 summary_of_scripture / grounding。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 4,
  "element": "principle.support.evidence（原文引文）",
  "problem_type": "other",
  "explanation_zh": "原文引文只截到 \"Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι\"，也就是條件從句。命令主句「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」（你們也要照樣對待他們）沒有被原文引文涵蓋，只靠譯文引文支持。另外，justification 的 evidence 只有譯文引文，卻標 layer=primary_text。",
  "suggested_fix_zh": "在 principle 的證據中補上主句希臘文，並在 justification 中補上 οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται 作為 original 引文。"
 },
 {
  "auditor": "claude-sonnet-5-5",
  "n": 5,
  "element": "principle.statement_zh（連接詞 οὖν）",
  "problem_type": "missing_reading",
  "explanation_zh": "原文以 οὖν（所以）開頭，表示這條是承接前文的結論。記錄中沒有反映這個承接關係。提供的文本沒有前文，因此無法確認它承接什麼，這個限制也沒有被標明。",
  "suggested_fix_zh": "在 known_issues_zh 註明：原文以「所以」開頭，承接前文，但本任務未提供前文 segment，因此無法據此確定其語境與條件。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 1,
  "element": "scope.addressees_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "提供的原文與譯文只有第二人稱複數「你們」（θέλητε、ὑμεῖς），沒有說明聽者是誰。「聽講的門徒」需要依賴第 7 章以外的上下文（登山寶訓的聽眾），但這些上下文不在提供的材料中，卻被標為 explicit / primary_text。所引證據「for men to do to you」只支持「人」這個對象，不支持「門徒」。",
  "suggested_fix_zh": "把 addressees_zh 改成「『你們』（經文未在本節指明身分）；行為對象是『人』（οἱ ἄνθρωποι／αὐτοῖς）」。如果要保留「門徒」，就拆成獨立欄位，並把 status 標為 interpretive，引用實際提供的上下文段落作證據。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 2,
  "element": "justifications[0].statement_zh",
  "problem_type": "unsupported_statement",
  "explanation_zh": "經文只說「οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται」（這就是律法和先知）。括號裡的補述「這條原則概括了律法與先知書」用了「概括」，這是對「是」（ἐστιν）的詮釋：可以讀成概括或總綱，也可以讀成律法與先知的本質或要求本身。這層詮釋被放進一個標為 explicit / primary_text 的陳述裡，屬於把詮釋包裝成原文明說。",
  "suggested_fix_zh": "statement_zh 只保留直譯「因為這就是律法和先知」。「概括／總綱」這類讀法如需記錄，另立 interpretive 層的條目或寫進 known_issues_zh。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 3,
  "element": "principle.support.evidence[1] (original quote)",
  "problem_type": "other",
  "explanation_zh": "原文證據只截取了條件子句「Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι」，漏了真正承載義務的主句「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」（命令式 ποιεῖτε）。claim_type 是 action_obligation，但原文證據沒有包含命令本身，原文層的證據就不完整。",
  "suggested_fix_zh": "把原文引文補足到「…οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」，讓原文層證據直接包含命令式動詞。"
 },
 {
  "auditor": "claude-opus-5-5",
  "n": 4,
  "element": "justifications[0].kind",
  "problem_type": "classification",
  "explanation_zh": "「γάρ」確實讓這句成為給出理由的子句，標成 justification 沒有問題。不過經文的意思是把這條原則等同於律法和先知（οὗτος…ἐστιν），不是另外援引某個權威的命令來支持它。歸為 appeal_to_authority 雖然說得通，但會漏掉「等同或總結」這個語義。",
  "suggested_fix_zh": "考慮改成更貼切的類別，例如「與經典傳統等同或總結」（如果 schema 有這類 kind）；不然就在 known_issues_zh 註明：這是把原則等同於律法與先知，不是單純訴諸外部權威。"
 }
]
```

## Curator's stated resolution
原文證據補上命令主句 οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς；理由刪去「概括」並改為未定分類；受話者改為「你們」。

## Curator's general policy on declined findings
整理者逐條檢視複核意見，修訂寫在每筆主張的整理紀錄（curation/build_claims.py）中。沒有採納的意見主要有一類：幾位複核者建議把詮釋層裡「注疏確實這樣說」的元素標為 explicit。本知識庫把 explicit 保留給原文層，詮釋層元素的「需詮釋」表示「這是某位注釋者對經文的讀法」，不表示轉述本身不確定；這個約定寫在 docs/data-model.md。另外，複核者看不到 runs/ 中的模型候選，所以把「候選 c1 已指出」判為無法核對；這些引用保留，可在 runs/2026-11-17-sonnet-v1 查到。

## Source texts (the ONLY material you may rely on)
Labels: `<segment>/original` = primary text (Greek for Matthew = SBLGNT); `<segment>/translation` = translation (Legge / WEB); `<segment>/commentary` = commentary printed with the edition (Zhu Xi's 集注, which also quotes others); `int.*` = verbatim commentary excerpts with their recorded interpreter.

### matthew.07.12/original
[12] Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς· οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται.

### matthew.07.12/translation
[12] Therefore whatever you desire for men to do to you, you shall also do to them; for this is the law and the prophets.
