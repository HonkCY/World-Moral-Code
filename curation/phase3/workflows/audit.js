export const meta = {
  name: 'wmc-audit',
  description: 'World Moral Code phase 3: stratified random sample of claims re-checked by a third model to estimate error rates',
  phases: [{ title: 'Audit', detail: 'each agent checks ~10 sampled claims against their source segments' }],
}
// args: { date, model?, outdir?, groups: [{ id, claims: ['clm…', …] }] }   (model default 'fable'; pass e.g. 'claude-sonnet-5-6')   (sample drawn by curation/phase3/audit_sample.py)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const GROUPS = (args && args.groups) || []
const MODEL = (args && args.model) || 'fable'
const OUTDIR = (args && args.outdir) || 'audit'   // a re-audit of the same sample: e.g. 'audit2'
const S = { type: 'object', properties: { id: { type: 'string' }, checked: { type: 'integer' }, correct: { type: 'integer' },
  minor: { type: 'integer' }, major: { type: 'integer' }, written: { type: 'boolean' } }, required: ['id', 'checked', 'correct', 'minor', 'major', 'written'] }
phase('Audit')
const res = await parallel(GROUPS.map(g => () => agent(
`You are an AUDITOR for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
These claims were extracted by one model and verified by another; you are a third, independent check used to ESTIMATE ERROR RATES. Be strict and fair; do not assume the claims are right or wrong.
Read ${REPO}/prompts/v3/extract-guide.md (what a correct claim is). For each claim id below: python3 -m cekb q --id <id> --full ; then read its source segment(s) (python3 -c "import json,sys; sys.path.insert(0,'.'); from cekb.kb import load; from cekb.corpus3 import segment_display; kb=load(); print(segment_display(kb.segments['<segment id>']))"). Judge only against the source text and the rules.
Verdicts: "correct" (faithful; any flaw is cosmetic), "minor" (imprecise wording, a debatable tag, a small omission — a reader would not be misled about what the text says), "major" (misstates the text: wrong meaning or direction, wrong speaker/addressee, commentary or translation presented as the original, invented reason/consequence/exception, narrative turned into a universal rule, wrong layer).
Error categories (for minor/major): meaning, direction, scope_addressee, layer, invented_element, narrative_as_rule, tags_concept_stance, strength_type, chinese_wording, other.
Claims: ${g.claims.join(' ')}
Write ${REPO}/runs/phase3/${OUTDIR}/${g.id}.json : {"group": "${g.id}", "auditor_model": "<your model id>", "date": "${DATE}", "claims": [{"claim_id": "...", "verdict": "correct|minor|major", "categories": [...], "explanation_zh": "具體說明（引原文）"}]}
Return JSON: id ("${g.id}"), checked, correct, minor, major, written.`,
  { label: `audit:${g.id}`, phase: 'Audit', schema: S, model: MODEL })))
const ok = res.filter(Boolean)
const tot = ok.reduce((a, r) => ({ checked: a.checked + r.checked, correct: a.correct + r.correct, minor: a.minor + r.minor, major: a.major + r.major }), { checked: 0, correct: 0, minor: 0, major: 0 })
log(`audited ${tot.checked} claims: correct ${tot.correct}, minor ${tot.minor}, major ${tot.major}`)
return { totals: tot, groups: ok.length }
