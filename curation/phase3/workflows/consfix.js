export const meta = {
  name: 'wmc-consfix',
  description: 'World Moral Code phase 3: check suspicious consequence directions (if_followed / if_violated) and propose corrections',
  phases: [{ title: 'Consequences', detail: 'one agent per group of ~25 consequences; consfix.py check must print OK' }],
}
// args: { date, model?, groups: [{ id }] }   groups from work/phase3/consfix-groups.json (python3 curation/phase3/consfix.py candidates)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const GROUPS = (args && args.groups) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { group: { type: 'string' }, decisions: { type: 'integer' }, changes: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['group', 'decisions', 'changes', 'check'] }

const one = g => agent(
`You are a CONSEQUENCE-DIRECTION REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Each claim states a norm (its principle) and claimed_consequences[] with a direction: if_followed (what happens when the norm
in the claim's principle is KEPT), if_violated (what happens when it is BROKEN), unspecified. An audit found inverted ones:
the claim "察公利而不用私譽" had the consequence "國家危亂" (from 「人主不察社稷之利害，而用匹夫之私譽，索國之無危亂，不可得矣」)
marked if_followed, though danger follows when the norm is broken → if_violated. Likewise a claim CONDEMNING an act: punishment
for doing the act is if_violated (doing it breaks the claim's norm).
Many candidates are RIGHT: "whoever breaks the precept will not reach nibbāna" is liberation_salvation + if_violated (correct —
the statement is the loss of liberation); a text saying the righteous will suffer persecution can be a hardship if_followed.
Change a direction ONLY when it misstates which side of the norm the consequence attaches to.
Do not browse other repository files; never open data/corpus or any English translation file directly.
Your items: python3 curation/phase3/consfix.py items ${g.id}
For each: python3 -m cekb q --id <claim_id> --full ; its source segment:
python3 -c "import sys; sys.path.insert(0,'.'); from cekb.kb import load; from cekb.corpus3 import segment_display; kb=load(); print(segment_display(kb.segments['<segment id>']))"
Write ${REPO}/runs/phase3/consfix/${g.id}.json (create the directory):
{"group": "${g.id}", "model": "<your model id>", "date": "${DATE}", "decisions": [{"claim_id", "index" (integer, as listed),
 "statement_zh" (as listed), "old_direction", "action": "keep" | "change", "new_direction": "<only for change>",
 "basis_zh": "<短說明：原文哪一句、後果跟在遵行還是違反之後>"}]} — exactly one decision per item.
Then run: python3 curation/phase3/consfix.py check runs/phase3/consfix/${g.id}.json  until it prints OK.
Return JSON: group ("${g.id}"), decisions (count), changes (count), check ("OK" only if the last check printed OK).`,
  { label: `cf:${g.id}`, phase: 'Consequences', schema: S, ...MOPT })

const res = await pipeline(GROUPS, g => one(g))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${GROUPS.length} groups; ${ok.reduce((a, r) => a + r.changes, 0)} changes of ${ok.reduce((a, r) => a + r.decisions, 0)}`)
return { done: ok.map(r => ({ id: r.group, changes: r.changes })), failed: GROUPS.filter((g, i) => !res[i] || res[i].check !== 'OK').map(g => g.id) }
