export const meta = {
  name: 'wmc-screen',
  description: 'World Moral Code phase 3: screen low-density works segment by segment (normative yes/partial/no)',
  phases: [{ title: 'Screen', detail: 'one agent per screening batch; check-screen must pass', model: 'sonnet' }],
}
// args: { date, batches: [{ work, batch_id }] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const pad = n => String(n).padStart(3, '0')
// args.works: { work: count } expands to <work>.s001..<work>.s<count>
const BATCHES = (args && args.batches) || Object.entries((args && args.works) || {}).flatMap(([w, n]) =>
  Array.from({ length: n }, (_, i) => ({ work: w, batch_id: `${w}.s${pad(i + 1)}` })))
const S = { type: 'object', properties: { batch_id: { type: 'string' }, yes: { type: 'integer' }, partial: { type: 'integer' },
  no: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['batch_id', 'yes', 'partial', 'no', 'check'] }
phase('Screen')
const res = await parallel(BATCHES.map(b => () => agent(
`You are a screening agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ONLY: ${REPO}/prompts/v3/screen-guide.md (your contract) and the batch ${REPO}/work/phase3/screen-batches/${b.work}/${b.batch_id}.md (ids are also in the .json next to it). Do not browse other files.
For every segment write one screening record. When unsure, mark "partial" — missing normative content is worse than an extra check.
Write ${REPO}/runs/phase3/screen/${b.work}/${b.batch_id}.json (create the directory), with "model" = your model id.
Run: python3 -m cekb check-screen runs/phase3/screen/${b.work}/${b.batch_id}.json --batch work/phase3/screen-batches/${b.work}/${b.batch_id}.json until OK.
Return JSON: batch_id, yes, partial, no, check.`,
  { label: `s:${b.batch_id}`, phase: 'Screen', schema: S, model: 'sonnet' })))
const ok = res.filter(Boolean)
const failed = BATCHES.filter((b, i) => !res[i] || res[i].check !== 'OK').map(b => b.batch_id)
const tot = ok.reduce((a, r) => ({ yes: a.yes + r.yes, partial: a.partial + r.partial, no: a.no + r.no }), { yes: 0, partial: 0, no: 0 })
log(`screened ${ok.length}/${BATCHES.length} batches: yes ${tot.yes}, partial ${tot.partial}, no ${tot.no}`)
return { totals: tot, failed }
