export const meta = {
  name: 'wmc-overviews',
  description: 'World Moral Code phase 3: one grounded overview per tradition (what it asks, why, for whom, what this corpus covers)',
  phases: [{ title: 'Overview', detail: 'one agent per tradition; every point cites claims' }],
}
// args: { date, model?, systems: [...] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const SYSTEMS = (args && args.systems) || []
const MOPT = (args && args.model) ? { model: args.model } : {}   // e.g. 'claude-sonnet-5-6' (the 'sonnet' alias is 5.5)
const S = { type: 'object', properties: { system: { type: 'string' }, points: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['system', 'points', 'check'] }
phase('Overview')
const res = await parallel(SYSTEMS.map(s => () => {
  const f = `runs/phase3/analysis/overviews/${s}.json`
  return agent(
`You are an overview writer for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md ("共同規則" and section G are your contract). Use the query tool: python3 -m cekb q --system ${s} --count / --fields id,work,title,principle,stance --limit 3000 / --fields reasons,consequences / --id <id> --full. Also read data/analysis/comparisons.json and data/analysis/stats.json if present, and data/corpus/works/*.json for the works of this tradition.
Write the overview of tradition ${s} as {"system": "${s}", "model": "<your model id>", "overview": {...}} to ${REPO}/${f} (id ov.${s}). Ground every point in claim ids; say plainly what the corpus does not cover.
Check: python3 -c "import json,sys; sys.path.insert(0,'.'); from cekb import analysis as A; from cekb.kb import load; kb=load(); d=json.load(open('${f}')); an={k:{} for k in A.FILES}; an['overviews']={d['overview']['id']: d['overview']}; e=A.check(kb, an); print('\\n'.join(e) or 'OK')"  until OK.
Return JSON: system, points (count), check.`,
    { label: `ov:${s}`, phase: 'Overview', schema: S, ...MOPT })
}))
return { done: res.filter(Boolean) }
