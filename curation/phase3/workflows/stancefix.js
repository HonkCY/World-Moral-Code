export const meta = {
  name: 'wmc-stancefix',
  description: 'World Moral Code phase 3: check suspicious stance directions (text condemns the absence of a good, tagged good + condemn) and propose corrections',
  phases: [{ title: 'Stances', detail: 'one agent per group of ~25 stances; stancefix.py check must print OK' }],
}
// args: { date, model?, groups: [{ id, system?, items?: [{ claim_id, concept, stance }] }] }  — without items the agent reads them itself
// groups from work/phase3/stancefix-groups.json (python3 curation/phase3/stancefix.py candidates); apply with stancefix.py apply
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-23'
const GROUPS = (args && args.groups) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { group: { type: 'string' }, decisions: { type: 'integer' }, changes: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['group', 'decisions', 'changes', 'check'] }

const one = g => agent(
`You are a STANCE-DIRECTION REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Each claim carries stances[] = {concept, stance}; the stance must state the TEXT'S ATTITUDE TOWARD THE CONCEPT'S SUBJECT ITSELF.
An independent audit found stances pointing the wrong way, e.g. 功過格 「良朋勝友不交，設為一過」 (failing to befriend good people
counts as a fault) tagged relationships.friendship: condemn — which reads as "the text condemns friendship". Correct is
relationships.friendship: recommend (or require). Likewise 「若見偷盜，不勸為一過」 → speech.admonish: require, not condemn; and praise
of NOT being greedy → mind.greed: condemn/discourage, not praise.
But many opposite-looking stances are RIGHT and must be kept: the Daodejing or Zhuangzi rejecting 仁義, Han Feizi condemning a ruler's
benevolence, a Vinaya rule forbidding a monk to teach in certain circumstances (knowledge.teaching: prohibit, conditional), a text
condemning excessive or misplaced loyalty, etc. Change a stance ONLY when it misrepresents what the text says about that concept.
Concepts that name a good standard or practice (social.etiquette, monastic.deportment, social.ritual_propriety, worship.holy_days,
worship.purity, worship.scripture, worship.divine_name, sexuality.modesty, work.livelihood, …): a rule that forbids a BREACH of the
standard ("坐不中席", "a monk should not laugh loudly in a house", "do not take the divine name in vain") requires the standard → use
require (recommend for light or advisory rules), not prohibit; keep prohibit/condemn only when the text rejects the standard itself.
Stance ids: require, recommend, permit, praise, discourage, prohibit, condemn, exempt, rank, define (see the stance section of
${REPO}/prompts/v3/extract-guide.md; concept scope notes in ${REPO}/prompts/v3/ontology-list.md — grep the concept id).
Do not browse other repository files; never open data/corpus or any English translation file directly.
For each item: python3 -m cekb q --id <claim_id> --full ; read its source segment:
python3 -c "import sys; sys.path.insert(0,'.'); from cekb.kb import load; from cekb.corpus3 import segment_display; kb=load(); print(segment_display(kb.segments['<segment id>']))"
(several claims share a segment — read each segment once).
${g.items ? `Items (${g.system}): claim_id | concept | current stance
${g.items.map(i => `${i.claim_id} | ${i.concept} | ${i.stance}`).join('\n')}` : `Your items: python3 curation/phase3/stancefix.py items ${g.id}`}
Write ${REPO}/runs/phase3/stancefix/${g.id}.json (create the directory):
{"group": "${g.id}", "model": "<your model id>", "date": "${DATE}", "decisions": [{"claim_id", "concept", "old_stance",
 "action": "keep" | "change", "new_stance": "<only for change>", "basis_zh": "<短說明：原文哪一句、文本對這個概念本身的態度>"}]}
— exactly one decision per item. If the CONCEPT itself does not fit the claim (e.g. prophecy tagged worship.divination), do not
change the stance for that reason: keep it and add "concept_doubt_zh": "<why, and which concept would fit>" to that decision. Then run: python3 curation/phase3/stancefix.py check runs/phase3/stancefix/${g.id}.json  until it prints OK.
Return JSON: group ("${g.id}"), decisions (count), changes (count), check ("OK" only if the last check printed OK).`,
  { label: `sf:${g.id}`, phase: 'Stances', schema: S, ...MOPT })

const res = await pipeline(GROUPS, g => one(g))
const ok = res.filter(r => r && r.check === 'OK')
const failed = GROUPS.filter((g, i) => !res[i] || res[i].check !== 'OK').map(g => g.id)
log(`${ok.length}/${GROUPS.length} groups; ${ok.reduce((a, r) => a + r.changes, 0)} changes proposed of ${ok.reduce((a, r) => a + r.decisions, 0)} stances`)
return { done: ok.map(r => ({ id: r.group, changes: r.changes })), failed }
