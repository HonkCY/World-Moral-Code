export const meta = {
  name: 'wmc-concepttouch',
  description: 'World Moral Code phase 3: bring per-concept comparison texts in line after the concept-choice pass removed claims from the concept',
  phases: [{ title: 'Touch', detail: 'one agent per concept; conceptfix.py touch-apply must print OK' }],
}
// args: { date, model?, concepts: ["<concept id>", ...] }   from work/phase3/conceptfix-touch.json (conceptfix.py touch-todo)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const CONCEPTS = (args && args.concepts) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { concept: { type: 'string' }, edited: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'edited', 'check'] }
const safe = c => c.replace(/[^A-Za-z0-9._-]/g, '_')

const one = con => agent(
`You maintain one cross-tradition comparison of World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
A review pass removed the concept ${con} from claims that did not themselves talk about it (the concept appeared only in a
reason, an example or the setting). The comparison's texts were written when those claims still counted. See it:
python3 curation/phase3/conceptfix.py touch-items ${con}
For every position, compare its texts with the claims it now cites and with the REMOVED claims listed under it. Edit a text
only where it states something that rests on removed claims alone (a removed example, a reason, a scope, a count) or names
a dropped position; keep everything that the remaining claims support, keep the style, do not add new content. Update the
summary_zh, agreements, differences and cannot_claim the same way (an agreement or difference may cite only remaining
systems). Counts of claims in the summary may stay approximate ("約"). If nothing rests on removed claims, change nothing.
Write in Traditional Chinese. Do not browse other repository files; never open data/corpus or any English translation file.
Write ${REPO}/runs/phase3/conceptfix-touch/${safe(con)}.json (create the directory): {"concept": "${con}", "model": "<your model id>",
 "date": "${DATE}", "no_change": true}  OR  {"concept", "model", "date", "summary_zh"?: "<full new text>",
 "positions"?: [{"system", "<field>": "<full new text>"} — only the fields you change: position_zh, scope_zh, reasons_zh,
 consequences_zh, internal_variation_zh], "agreements"?: [<full new list, same objects: statement_zh, systems, claims?, kind?>],
 "differences"?: [<full new list: aspect, statement_zh, claims?>], "cannot_claim"?: [<full new list of strings>]}
Then run: python3 curation/phase3/conceptfix.py touch-apply runs/phase3/conceptfix-touch/${safe(con)}.json  until it prints OK.
Return JSON: concept, edited (number of texts you changed; 0 for no_change), check ("OK" only if the last touch-apply printed OK).`,
  { label: `touch:${con}`, phase: 'Touch', schema: S, ...MOPT })

const res = await pipeline(CONCEPTS, c => one(c))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${CONCEPTS.length} concepts; ${ok.reduce((a, r) => a + r.edited, 0)} texts edited`)
return { done: ok.map(r => ({ concept: r.concept, edited: r.edited })), failed: CONCEPTS.filter((c, i) => !res[i] || res[i].check !== 'OK') }
