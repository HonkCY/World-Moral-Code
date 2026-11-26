export const meta = {
  name: 'wmc-extract',
  description: 'World Moral Code phase 3: extract → independent verify → revise, per batch (pipelined)',
  phases: [
    { title: 'Extract', detail: 'extraction agent per batch; check-batch must pass' },
    { title: 'Verify', detail: 'independent verifier (different model) reads sources + output', model: 'sonnet' },
    { title: 'Revise', detail: 'revision agent resolves every finding; check-batch must pass' },
  ],
}

// args: { date: '2026-11-19', batches: [{ work, batch_id, need: ['extract','verify','revise'] }] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const EFF = (args && args.effort) || {}   // e.g. {extract:'medium', verify:'low', revise:'medium'}
const eff = k => (EFF[k] ? { effort: EFF[k] } : {})
const OUT = (args && args.out) || 'runs/phase3'   // trial runs write elsewhere, e.g. runs/phase3/trial-v31
const pad = n => String(n).padStart(3, '0')
// args.works: { work: [first, last] } expands to <work>.b<first>..<work>.b<last> (full pipeline)
// args.sets: [{need:[...], works:{work:[n,...]}}] — compact explicit lists, run in the given order
const fromSets = sets => sets.flatMap(st => Object.entries(st.works).flatMap(([w, ns]) => ns.map(n => ({ work: w, batch_id: `${w}.b${pad(n)}`, need: st.need }))))
const BATCHES = (args && args.sets && fromSets(args.sets)) || (args && args.batches) || Object.entries((args && args.works) || {}).flatMap(([w, r]) => {
  const out = []; for (let i = r[0]; i <= r[1]; i++) { const id = `${w}.b${pad(i)}`; if ((args.done || []).includes(id)) continue; out.push({ work: w, batch_id: id, need: (args.extracted || []).includes(id) ? ['verify', 'revise'] : ['extract', 'verify', 'revise'] }) }; return out })

const X_SCHEMA = { type: 'object', properties: {
  batch_id: { type: 'string' }, claims: { type: 'integer' }, interpretations: { type: 'integer' },
  normative_yes: { type: 'integer' }, normative_partial: { type: 'integer' }, normative_no: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] }, concept_proposals: { type: 'integer' }, notes: { type: 'string' } },
  required: ['batch_id', 'claims', 'check'] }
const V_SCHEMA = { type: 'object', properties: {
  batch_id: { type: 'string' }, ok: { type: 'integer' }, minor: { type: 'integer' }, major: { type: 'integer' },
  missing: { type: 'integer' }, screening_issues: { type: 'integer' }, written: { type: 'boolean' } },
  required: ['batch_id', 'ok', 'minor', 'major', 'missing', 'written'] }
const R_SCHEMA = { type: 'object', properties: {
  batch_id: { type: 'string' }, fixed: { type: 'integer' }, rejected: { type: 'integer' }, added: { type: 'integer' },
  removed: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } },
  required: ['batch_id', 'fixed', 'rejected', 'check'] }

const paths = b => ({
  bjson: `work/phase3/batches/${b.work}/${b.batch_id}.json`,
  bmd: `work/phase3/batches/${b.work}/${b.batch_id}.md`,
  xout: `${OUT}/extract/${b.work}/${b.batch_id}.json`,
  vout: `${OUT}/verify/${b.work}/${b.batch_id}.json`,
  rout: `${OUT}/revise/${b.work}/${b.batch_id}.json`,
  rres: `${OUT}/revise/${b.work}/${b.batch_id}.resolutions.json`,
})

const extract = b => {
  const p = paths(b)
  if (!b.need.includes('extract')) return Promise.resolve({ batch_id: b.batch_id, claims: -1, check: 'OK', skipped: true })
  return agent(
`You are an extraction agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
1. Read ${REPO}/prompts/v3/extract-guide.md completely (your contract), ${REPO}/prompts/v3/ontology-list.md and ${REPO}/prompts/v3/example-claims.json. Do not browse any other repository file.
2. Read the batch ${REPO}/${p.bmd} (use ${REPO}/${p.bjson} for exact ids/text when needed). Write your output ONLY to the path given below, even if the batch file names another output_path.
3. Screen every segment and extract every normative claim as the guide specifies. Write the output JSON to ${REPO}/${p.xout} (create the directory). Top-level "model" = your model id and "date" = "${DATE}"; do NOT write tradition/system/provenance on claims (filled automatically).
4. Run: python3 -m cekb check-batch ${p.xout} --batch ${p.bjson}  — fix every ERROR (and reasonable WARNs) until the last line is OK.
${(args && args.note) ? 'Scope note from the coordinator: ' + args.note + '\n' : ''}Faithfulness first: never add meaning the quotes do not carry; never invent reasons, consequences, premises or exceptions.
Return the JSON object: batch_id, claims, interpretations, normative_yes, normative_partial, normative_no, check ("OK" only if the last check-batch run printed OK), concept_proposals (count), notes (≤ 200 chars).`,
    { label: `x:${b.batch_id}`, phase: 'Extract', schema: X_SCHEMA, ...eff('extract') })
}

const verify = (x, b) => {
  const p = paths(b)
  if (!x || x.check !== 'OK') return null
  if (!b.need.includes('verify')) return { batch_id: b.batch_id, ok: 0, minor: 0, major: 0, missing: 0, written: true, skipped: true, forceRevise: true }
  return agent(
`You are an INDEPENDENT VERIFIER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
You did not write this extraction; do not assume it is right.
1. Read ${REPO}/prompts/v3/verify-guide.md (your contract), then ${REPO}/prompts/v3/extract-guide.md (what "correct" means) and skim ${REPO}/prompts/v3/ontology-list.md. Do not browse any other repository file.
2. Read the source batch ${REPO}/${p.bmd} and the extraction ${REPO}/${p.xout}.
3. Check every claim against the source texts and every segment for missed normative content. Write your findings JSON to ${REPO}/${p.vout} (create the directory) with "verifier_model" = your model id and "date": "${DATE}". Every claim id must appear in "claims".
Return the JSON object: batch_id, ok, minor, major (claim counts by verdict), missing (count), screening_issues (count), written (true if the file was written and is valid JSON — check with python3 -m json.tool).`,
    { label: `v:${b.batch_id}`, phase: 'Verify', schema: V_SCHEMA, model: 'sonnet', ...eff('verify') })
}

const revise = (v, b) => {
  const p = paths(b)
  if (!v || !v.written) return null
  const needs = (v.minor || 0) + (v.major || 0) + (v.missing || 0) + (v.screening_issues || 0)
  if (!b.need.includes('revise') || (needs === 0 && !v.forceRevise)) return { batch_id: b.batch_id, fixed: 0, rejected: 0, added: 0, removed: 0, check: 'OK', skipped: true, verify: v }
  return agent(
`You are a revision agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
1. Read ${REPO}/prompts/v3/revise-guide.md (your contract), ${REPO}/prompts/v3/extract-guide.md, ${REPO}/prompts/v3/ontology-list.md and ${REPO}/prompts/v3/example-claims.json. Do not browse other repository files.
2. Inputs: batch ${REPO}/${p.bmd} (+ ${p.bjson}); extraction ${REPO}/${p.xout} (DO NOT modify it); findings ${REPO}/${p.vout}.
3. Resolve every finding against the source text (fix if right, reject with a reason if wrong; add missing claims that are real). Write ONLY the changes as a patch (with "model" = your model id, "date" = "${DATE}") to ${REPO}/${OUT}/revise/${b.work}/${b.batch_id}.patch.json, apply it with python3 -m cekb apply-patch ${p.xout} ${OUT}/revise/${b.work}/${b.batch_id}.patch.json ${p.rout}, and write the resolutions to ${REPO}/${p.rres}.
4. Run: python3 -m cekb check-batch ${p.rout} --batch ${p.bjson} until the last line is OK (fix the patch and re-apply as needed).
Return the JSON object: batch_id, fixed, rejected, added, removed, check ("OK" only if the last run printed OK).`,
    { label: `r:${b.batch_id}`, phase: 'Revise', schema: R_SCHEMA, ...eff('revise') }).then(r => r && { ...r, verify: v })
}

const results = await pipeline(BATCHES, b => extract(b), (x, b) => verify(x, b), (v, b) => revise(v, b))
const done = results.filter(Boolean)
const failed = BATCHES.filter((b, i) => !results[i] || results[i].check !== 'OK').map(b => b.batch_id)
log(`${done.length}/${BATCHES.length} batches finished; ${failed.length} need attention`)
return { finished: done.map(r => ({ id: r.batch_id, fixed: r.fixed, rejected: r.rejected, added: r.added,
                                   major: r.verify && r.verify.major, minor: r.verify && r.verify.minor })),
         failed }
