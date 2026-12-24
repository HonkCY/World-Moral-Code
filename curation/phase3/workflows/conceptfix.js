export const meta = {
  name: 'wmc-conceptfix',
  description: 'World Moral Code phase 3: review the concept tags added by the 2026-12-11 tag-completion pass (keep / remove / restance)',
  phases: [{ title: 'Concepts', detail: 'one agent per group of ~80 claims; conceptfix.py check must print OK' }],
}
// args: { date, model?, groups: [{ id }] }   groups from work/phase3/conceptfix-groups.json (python3 curation/phase3/conceptfix.py candidates)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const GROUPS = (args && args.groups) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { group: { type: 'string' }, decisions: { type: 'integer' }, removes: { type: 'integer' },
  restances: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } },
  required: ['group', 'decisions', 'removes', 'restances', 'check'] }

const one = g => agent(
`You are a CONCEPT-TAG REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Each claim carries stances[] = {concept, stance}. The extraction rule: 1–3 concepts that the claim ITSELF directly talks about,
with a literal basis in what it says; a concept that is only "possibly also relevant", inferred, or from a commentary must not
be tagged. Per-concept pages list every claim tagged with a concept, so a wrong tag puts the claim on the wrong page.
On 2026-12-11 a tag-completion pass ADDED secondary concepts to many claims (marked 補標 below, with that pass's basis). An
independent audit found these added tags often do not fit. Decide every 補標 stance: keep / remove / restance.

KEEP when the claim's principle (or its scope: who, when) itself states something about the concept's subject — the norm
forbids / requires / praises / defines that very thing, or it is an explicit element of the act or virtue the claim is about.
E.g. Quran 4:43 "do not approach prayer while intoxicated" + consumption.alcohol: keep (intoxication is part of the norm);
"被逼迫時忍受" + courage.persecution praise: keep; a Vinaya rule on how a monk receives alms food + monastic.alms: keep.
REMOVE when the concept is only in a reason or a consequence, only an example or illustration, only the narrative setting or a
presupposition, an inference or a broader neighbouring theme the principle does not state, or outside the concept's
boundary note (▸ in the concept list). Audit examples (all 補標, all wrong):
- 荀子「欲多而物寡，寡則必爭」(premise for 明分使群) + mind.temperance recommend — the passage does not urge restraint.
- Enchiridion 52 ranks three parts of philosophy; 不說謊 is only the example + speech.lying prohibit.
- 四分律「不得與反抄衣不恭敬人說法」+ community.proselytizing prohibit — a rule of deportment, not about proselytizing.
- Quran 47 (deeds of unbelievers made void) + knowledge.learning recommend — nothing about learning.
- Sefer HaMitzvot: which parts of a sin-offering are eaten + consumption.dietary_laws require — sacrificial procedure.
- 墨子「亂起於不相愛」(diagnosis only) + meta.universality require — no demand stated here.
- 功過格「欠人財物…因而謀害，其過加倍」+ mind.intention condemn — that concept is the moral weight of a mere thought.
RESTANCE when the concept fits but the stance misstates the text's attitude toward the concept's subject: define for a mere
description (define = the text says what a virtue or duty IS); require where the text only describes a procedure or a fact;
a rule forbidding a BREACH of a standard (etiquette, deportment, purity…) tagged prohibit → require. Stance ids: require,
recommend, permit, praise, discourage, prohibit, condemn, exempt, rank, define.
Judge on the claim's own text printed by the items command (principle, scope, reasons, consequences — already checked against
the source). Only if that leaves you unsure, read the source segment (its id is printed after 段 on the claim's heading):
python3 -c "import sys; sys.path.insert(0,'.'); from cekb.kb import load; from cekb.corpus3 import segment_display; kb=load(); print(segment_display(kb.segments['<segment id>']))"
Never open data/corpus or any English translation file directly; do not browse other repository files.
Do not decide the 原有 (original) stances; if one of them is clearly wrong, you may note it in "orig_doubts".
Your items: python3 curation/phase3/conceptfix.py items ${g.id}
Write ${REPO}/runs/phase3/conceptfix/${g.id}.json (create the directory):
{"group": "${g.id}", "model": "<your model id>", "date": "${DATE}", "decisions": [{"claim_id", "concept", "action": "keep" |
 "remove" | "restance", "new_stance": "<restance only>", "basis_zh": "<remove/restance: 一句話，原則談的是什麼、為何此概念不合或立場應改>"}],
 "orig_doubts": [{"claim_id", "concept", "doubt_zh"}]}  — exactly one decision per 補標 stance (keep needs no basis_zh).
Then run: python3 curation/phase3/conceptfix.py check runs/phase3/conceptfix/${g.id}.json  until it prints OK.
Return JSON: group ("${g.id}"), decisions, removes, restances (counts), check ("OK" only if the last check printed OK).`,
  { label: `cc:${g.id}`, phase: 'Concepts', schema: S, ...MOPT })

const res = await pipeline(GROUPS, g => one(g))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${GROUPS.length} groups; ${ok.reduce((a, r) => a + r.removes, 0)} removes, ${ok.reduce((a, r) => a + r.restances, 0)} restances of ${ok.reduce((a, r) => a + r.decisions, 0)}`)
return { done: ok.map(r => ({ id: r.group, removes: r.removes, restances: r.restances })), failed: GROUPS.filter((g, i) => !res[i] || res[i].check !== 'OK').map(g => g.id) }
