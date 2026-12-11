export const meta = {
  name: 'wmc-xrevise',
  description: 'World Moral Code phase 3: second review round on revised batches (optional second verifier → second revision)',
  phases: [
    { title: 'Verify2', detail: 'second independent verifier (Sonnet) reads sources + revised batch', model: 'sonnet' },
    { title: 'Revise2', detail: 'revision agent resolves the second-round findings on top of the first revision' },
  ],
}

// args: { date, round?: 2|3, model?, verifyModel?, sets: [{ findings: 'xverify' | 'verify2', works: { work: [n, ...] } }] }
//  round 2 (default): base <b>.r1.json, writes <b>.x.patch.json / <b>.x.resolutions.json
//  round 3: base <b>.r2.json (coordinator copies the second revision there), writes <b>.y.patch.json / <b>.y.resolutions.json;
//           a 'verify2' check of round 3 is written to runs/phase3/verify3
//  model / verifyModel: optional model overrides (e.g. 'fable'); default: session model, verifier 'sonnet'
//  findings 'xverify': Codex cross-verification already in runs/phase3/xverify (no verify stage)
//  findings 'verify2': run a Sonnet second verification first, written to runs/phase3/verify2
// Before launching, the coordinator copies runs/phase3/revise/<w>/<b>.json to <b>.r1.json (the first revision, kept as is).
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-03'
const OUT = 'runs/phase3'
const pad = n => String(n).padStart(3, '0')
const ROUND = (args && args.round) || 2
const BASE = ROUND === 2 ? 'r1' : `r${ROUND - 1}`
const TAG = ROUND === 2 ? 'x' : 'y'
const VDIR = ROUND === 2 ? 'verify2' : 'verify3'
const MODEL = args && args.model
const VMODEL = (args && (args.verifyModel || args.model)) || 'sonnet'
const mopt = m => (m ? { model: m } : {})
const ITEMS = ((args && args.sets) || []).flatMap(st => Object.entries(st.works).flatMap(([w, ns]) =>
  ns.map(n => ({ work: w, batch_id: `${w}.b${pad(n)}`, findings: st.findings }))))

const V_SCHEMA = { type: 'object', properties: {
  batch_id: { type: 'string' }, ok: { type: 'integer' }, minor: { type: 'integer' }, major: { type: 'integer' },
  missing: { type: 'integer' }, screening_issues: { type: 'integer' }, written: { type: 'boolean' } },
  required: ['batch_id', 'ok', 'minor', 'major', 'missing', 'written'] }
const R_SCHEMA = { type: 'object', properties: {
  batch_id: { type: 'string' }, fixed: { type: 'integer' }, rejected: { type: 'integer' }, added: { type: 'integer' },
  removed: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] }, skipped: { type: 'boolean' } },
  required: ['batch_id', 'fixed', 'rejected', 'check'] }

const paths = b => ({
  bjson: `work/phase3/batches/${b.work}/${b.batch_id}.json`,
  bmd: `work/phase3/batches/${b.work}/${b.batch_id}.md`,
  r1: `${OUT}/revise/${b.work}/${b.batch_id}.${BASE}.json`,
  rout: `${OUT}/revise/${b.work}/${b.batch_id}.json`,
  res1: ROUND === 2 ? `${OUT}/revise/${b.work}/${b.batch_id}.resolutions.json`
                    : `${OUT}/revise/${b.work}/${b.batch_id}.resolutions.json and ${OUT}/revise/${b.work}/${b.batch_id}.x.resolutions.json`,
  f: b.findings === 'xverify' ? `${OUT}/xverify/${b.work}/${b.batch_id}.json` : `${OUT}/${VDIR}/${b.work}/${b.batch_id}.json`,
  patch: `${OUT}/revise/${b.work}/${b.batch_id}.${TAG}.patch.json`,
  res2: `${OUT}/revise/${b.work}/${b.batch_id}.${TAG}.resolutions.json`,
})

const verify2 = b => {
  const p = paths(b)
  if (b.findings !== 'verify2') return Promise.resolve({ batch_id: b.batch_id, written: true, skipped: true })
  return agent(
`You are an INDEPENDENT SECOND VERIFIER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
This batch was already extracted, verified once and revised by other agents; you did not write it. Do not assume it is right.
1. Read ${REPO}/prompts/v3/verify-guide.md (your contract), then ${REPO}/prompts/v3/extract-guide.md (what "correct" means) and skim ${REPO}/prompts/v3/ontology-list.md. Do not browse any other repository file (never open data/corpus or any English translation).
2. Read the source batch ${REPO}/${p.bmd} and the revised extraction ${REPO}/${p.r1} (DO NOT modify it).
3. Check every claim against the source texts and every segment for missed normative content. Write your findings JSON to ${REPO}/${p.f} (create the directory) with "verifier_model" = your model id, "date": "${DATE}", "target": "${p.rout}". Every claim id must appear in "claims".
Return the JSON object: batch_id, ok, minor, major (claim counts by verdict), missing (count), screening_issues (count), written (true if the file was written and is valid JSON — check with python3 -m json.tool).`,
    { label: `v${ROUND}:${b.batch_id}`, phase: 'Verify2', schema: V_SCHEMA, model: VMODEL })
}

const revise2 = (v, b) => {
  const p = paths(b)
  if (!v || !v.written) return null
  if (!v.skipped && (v.minor || 0) + (v.major || 0) + (v.missing || 0) + (v.screening_issues || 0) === 0)
    return { batch_id: b.batch_id, fixed: 0, rejected: 0, added: 0, removed: 0, check: 'OK', skipped: true }
  const who = b.findings === 'xverify'
    ? 'a verifier from another model family (GPT, via Codex). It tends to over-split one norm into several claims and to read descriptions of custom as "require"; judge each finding strictly by the extract guide.'
    : 'a second independent verifier.'
  return agent(
`You are a revision agent for World Moral Code (phase 3), ${ROUND === 2 ? 'SECOND' : 'THIRD'} ROUND. Date: ${DATE}. Repository: ${REPO} — cd there first.
1. Read ${REPO}/prompts/v3/revise-guide.md (your contract), ${REPO}/prompts/v3/extract-guide.md, ${REPO}/prompts/v3/ontology-list.md and ${REPO}/prompts/v3/example-claims.json. Do not browse other repository files (never open data/corpus or any English translation).
2. Inputs: batch ${REPO}/${p.bmd} (+ ${p.bjson}); the CURRENT REVISION ${REPO}/${p.r1} (${ROUND === 2 ? 'first' : 'second'} revision) — this is your base, DO NOT modify it; new findings ${REPO}/${p.f}, written by ${who} The earlier rounds' resolutions are in ${REPO}/${p.res1}: you may read them so that a point already decided with a sound reason is not reopened without new evidence.
3. If the findings file holds no minor/major verdicts, no missing items and no screening items, write nothing and return check "OK" with skipped true. Otherwise resolve every finding against the source text (fix if right, reject with a reason if wrong; add missing claims that are real and distinct). Write ONLY the changes as a patch (with "model" = your model id, "date" = "${DATE}", "base": "${p.r1}") to ${REPO}/${p.patch}, apply it with python3 -m cekb apply-patch ${p.r1} ${p.patch} ${p.rout} (this replaces the revised batch; the base stays in ${p.r1}), and write the resolutions (same format as the guide, plus "findings": "${p.f}") to ${REPO}/${p.res2}.
4. Run: python3 -m cekb check-batch ${p.rout} --batch ${p.bjson} until the last line is OK (fix the patch and re-apply as needed).
Return the JSON object: batch_id, fixed, rejected, added, removed, check ("OK" only if the last run printed OK), skipped.`,
    { label: `r${ROUND}:${b.batch_id}`, phase: 'Revise2', schema: R_SCHEMA, ...mopt(MODEL) }).then(r => r && { ...r, verify: v })
}

const results = await pipeline(ITEMS, b => verify2(b), (v, b) => revise2(v, b))
const failed = ITEMS.filter((b, i) => !results[i] || results[i].check !== 'OK').map(b => b.batch_id)
log(`${results.filter(Boolean).length}/${ITEMS.length} batches finished; ${failed.length} need attention`)
return { finished: results.filter(Boolean).map(r => ({ id: r.batch_id, fixed: r.fixed, rejected: r.rejected, added: r.added,
                                                      removed: r.removed, skipped: !!r.skipped })), failed }
