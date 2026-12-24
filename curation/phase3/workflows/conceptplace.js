export const meta = {
  name: 'wmc-conceptplace',
  description: 'World Moral Code phase 3: place claims newly tagged with a concept (concept-choice pass, round 2) into that concept\'s clusters and comparison',
  phases: [{ title: 'Place', detail: 'one agent per concept; conceptfix.py place-apply must print OK' }],
}
// args: { date, model?, concepts: ["<concept id>", ...] }   from work/phase3/conceptfix-place.json (conceptfix.py place-todo)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const CONCEPTS = (args && args.concepts) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { concept: { type: 'string' }, placed: { type: 'integer' }, new_clusters: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'placed', 'new_clusters', 'check'] }
const safe = c => c.replace(/[^A-Za-z0-9._-]/g, '_')

const one = con => agent(
`You maintain one per-concept analysis of World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
A review pass re-tagged some claims with the concept ${con}; they are not yet in its analysis. Place each into the analysis.
See the clusters, the comparison's systems and the claims to place:  python3 curation/phase3/conceptfix.py place-items ${con}
A cluster groups claims that state the same norm (label_zh, norm_zh, polarity = polarity of the norm sentence: positive /
negative / qualifier / mixed). Put a claim in the existing cluster whose norm it states (fit core), a close variant (variant)
or a loosely related one (peripheral, with a short note_zh); open a new cluster only when no cluster's norm fits.
If a claim's system has no position in the comparison, write that position (system, position_zh: what this system's claims
on ${con} say, stances: the stance ids used, scope_zh, reasons_zh, consequences_zh, internal_variation_zh (null if none),
claims: the claim ids). Claims of systems that already have a position are added to it automatically. Write the comparison
only if place-items says one is now required (same fields as the concept's other comparisons: id "cmp.${con}", concept,
systems, question_zh, summary_zh, positions, agreements, differences, cannot_claim, by, status "provisional").
Write in Traditional Chinese, from the claim texts only. Do not browse other repository files; never open data/corpus or any
English translation file.
Write ${REPO}/runs/phase3/conceptfix-place/${safe(con)}.json (create the directory):
{"concept": "${con}", "model": "<your model id>", "date": "${DATE}",
 "placements": [{"claim_id", "cluster": "<existing cluster id>" | "new:<key>", "fit": "core" | "variant" | "peripheral", "note_zh"?}],
 "new_clusters": [{"key", "label_zh", "norm_zh", "polarity", "note_zh"?}], "positions": [ ... ], "comparison"?: { ... }}
Then run: python3 curation/phase3/conceptfix.py place-apply runs/phase3/conceptfix-place/${safe(con)}.json  until it prints OK
(it writes runs/phase3/analysis/update/${con}.json). Return JSON: concept, placed (count), new_clusters (count), check
("OK" only if the last place-apply printed OK).`,
  { label: `place:${con}`, phase: 'Place', schema: S, ...MOPT })

const res = await pipeline(CONCEPTS, c => one(c))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${CONCEPTS.length} concepts; ${ok.reduce((a, r) => a + r.placed, 0)} claims placed`)
return { done: ok.map(r => r.concept), failed: CONCEPTS.filter((c, i) => !res[i] || res[i].check !== 'OK') }
