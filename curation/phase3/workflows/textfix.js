export const meta = {
  name: 'wmc-textfix',
  description: 'World Moral Code phase 3: re-read every claim of a batch against its source and correct text errors (meaning, Chinese wording, scope, strength, invented elements)',
  phases: [{ title: 'Text', detail: 'one agent per group (one batch or part of one); textfix.py check must print OK' }],
}
// args: { date, model?, scratch, groups: ["tf0001", ...] }   groups from work/phase3/textfix-groups.json (textfix.py groups)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const GROUPS = (args && args.groups) || []
const SCR = (args && args.scratch) || '/tmp'
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { group: { type: 'string' }, reviewed: { type: 'integer' }, edits: { type: 'integer' },
  claims_edited: { type: 'integer' }, flags: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } },
  required: ['group', 'reviewed', 'edits', 'claims_edited', 'check'] }

const one = g => agent(
`You are a CLAIM-TEXT REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
The claims below were extracted from the source, verified and revised twice. An independent audit still finds a text error
in about one claim in ten. Re-read EVERY claim of your group against the source text and correct what misstates or
misleads. MOST CLAIMS ARE RIGHT: leave them alone. Do not polish style, do not rewrite a correct sentence in other words,
do not add content the text does not have; make the smallest edit that makes the claim faithful and clear.
Get your items (they can be long; read the whole file, in parts):
  mkdir -p ${SCR}/textfix && python3 curation/phase3/textfix.py items ${g} > ${SCR}/textfix/${g}.txt
It prints the source segments (as an AI may see them: some translations are withheld at the translators' request — never
look for them, on the web or in the repository, and never quote them from memory), then each claim with its field paths.
Errors the audit found (fix these kinds):
- meaning: a word misread (「翹足而陸」 陸 = 跳躍, not 行走; Manussarāmaṇeyya = 可喜之人, not 人間可喜之處); a listed item or a
  condition left out so the sentence says less or other than the text (a verse that names akhila AND padhāna, the summary
  dropping one; 「或」 alternatives merged into one); a dilemma or contrast cut to one side; a sentence that describes the
  text (「以…意象，肯定…」) instead of saying what it says; a consequence attached that belongs to another passage.
- chinese_wording: unclear, ambiguous or calqued Chinese (「不令信施墮落」 for 不糟蹋信施; 「同等報償」 for qiṣāṣ 同等報復;
  a title that reads the opposite way: 「不自輕不能成佛」 for 不可自輕、以為自己不能成佛); internal field names or editors'
  notes inside a sentence (「（呼語…，讀法見 known_issues）」); 「下列」 with no list after it; classical Chinese copied as
  the principle instead of paraphrased in modern Chinese (keep short quotations inside a paraphrase); a principle that
  only repeats its consequence; a demand phrased as an order to the reader when the author only describes or blames
  (「譴責這些…的人」 → 作者譴責…的人).
- scope_addressee: addressees / population wider or other than the text (a commentary's 聖人 tagged all_people; 魯君 added
  when 孟子 speaks to 慎子 only; a narrative character's case tagged all_people); conditions the text does not state.
- strength_type: strength.level strong / absolute / moderate without a basis in the text or tradition (the text's own
  label: pārājika, farḍ, 必…; a one-off commission to a prophet, a bare gerundive with no weight → unspecified; 儒家語錄
  mostly unspecified); a result statement rewritten as an instruction.
- invented_element: a reason, consequence, exception or negation the text does not state (「而不是加給人的義務」 not in
  the text; an abbreviation 「&c.」 filled in and then used as the claim's support); a known_issues note that contradicts
  the claim's own fields (says permit while the field says require) — fix the wrong one.
- direction: a consequence on the wrong side (if_followed vs if_violated: what follows when the claim's norm is KEPT vs
  BROKEN).
Rules (extract guide): principle = 1–2 sentences of Traditional Chinese saying only what the text means; words you
supply go in 〔〕; justifications = why one should, claimed_consequences = what happens if one does / does not; nothing
from your own knowledge; scope fields null when the text does not say; a commentary-reading claim (讀法 interpretation)
says what the commentary says, its speaker is the commentator. Population ids: all_people adherents laity householders
monastics bhikkhus bhikkhunis novices clergy renunciants rulers officials judges soldiers junzi scholars teachers students
parents children sons daughters husbands wives men women elders youth rich poor merchants physicians researchers employers
servants_slaves strangers sick travelers pregnant brahmins kshatriyas vaishyas shudras (and the health age groups).
NOT in this pass: stances / concepts, claim_type, splitting, merging or deleting claims, the interpretation records. If one
of those is wrong in a way that misleads (a claim that should not exist, a wrong claim type, a stance that reverses the
text), add a flag instead of an edit.
Write ${REPO}/runs/phase3/textfix/${g}.json (create the directory):
{"group": "${g}", "model": "<your model id>", "date": "${DATE}", "reviewed": <number of claims in the group>,
 "edits": [{"claim_id", "op": "set" | "remove" | "add" | "add_evidence", "path": "<field path as printed>", "value": <new value>,
   "category": "meaning|chinese_wording|scope_addressee|strength_type|invented_element|direction|narrative_as_rule|layer|other",
   "basis_zh": "<一句話：原文怎麼說、原寫法錯在哪>"}],
 "flags": [{"claim_id", "issue_zh"}]}
- set: replace one field with the full new value (string; null only for scope.addressees_zh / scope.conditions_zh /
  strength.native_label / strength.note_zh / speech_act.speaker_zh; population.tags a list of ids). If a fix needs a new
  known_issues_zh note, use add on known_issues_zh; replace or remove a note that your edit makes wrong.
- remove: drop one element (e.g. "claimed_consequences[1]", "known_issues_zh[0]"); indices are as printed.
- add: append to justifications / claimed_consequences / exceptions / assumptions (a full element: statement_zh, support
  {status, layer, evidence: [{segment_id, role, quote}]}, plus outcome_type + direction for a consequence, kind for a
  justification or assumption) or known_issues_zh (a string).
- add_evidence: path "<element>.support", value {segment_id, role: original, quote}. Every quote must be copied VERBATIM
  from the source text printed in your items (check-batch verifies it).
If a field's text becomes wrong because of your edit (title, scope, a known_issues note), fix it in the same file.
Then run: python3 curation/phase3/textfix.py check runs/phase3/textfix/${g}.json  until it prints OK.
Do not browse other repository files; never open data/corpus or any translation file directly.
Return JSON: group ("${g}"), reviewed, edits (count), claims_edited (count), flags (count), check ("OK" only if the last
check printed OK).`,
  { label: `tf:${g}`, phase: 'Text', schema: S, ...MOPT })

const res = await pipeline(GROUPS, g => one(g))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${GROUPS.length} groups; ${ok.reduce((a, r) => a + r.claims_edited, 0)} claims edited of ${ok.reduce((a, r) => a + r.reviewed, 0)}`)
return { done: ok.map(r => ({ id: r.group, edits: r.edits, claims_edited: r.claims_edited, flags: r.flags || 0 })),
         failed: GROUPS.filter((g, i) => !res[i] || res[i].check !== 'OK') }
