export const meta = {
  name: 'wmc-topics',
  description: 'World Moral Code phase 3: question-shaped entry points (倫理問題) and resource-burden scenarios',
  phases: [
    { title: 'Topics', detail: 'one agent per group of questions; members must quote their claim evidence' },
    { title: 'Burden', detail: 'time/resource scenarios with explicit assumptions' },
  ],
}
// args: { date, model?, groups: [{id, questions: ["…", …]}], burden: [{id, brief}] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const GROUPS = (args && args.groups) || []
const BURDEN = (args && args.burden) || []
const MOPT = (args && args.model) ? { model: args.model } : {}   // e.g. 'claude-sonnet-5-6' (the 'sonnet' alias is 5.5)
const S = { type: 'object', properties: { id: { type: 'string' }, items: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['id', 'items', 'check'] }
const CHECK = f => `python3 -c "import json,sys; sys.path.insert(0,'.'); from cekb import analysis as A; from cekb.kb import load; kb=load(); d=json.load(open('${f}')); an={k:{} for k in A.FILES}; an['topics']={t['id']:t for t in d.get('topics',[])}; an['burden']={b['id']:b for b in d.get('scenarios',[])}; e=A.check(kb, an); print('\\n'.join(e) or 'OK')"`

phase('Topics')
const t = await parallel(GROUPS.map(g => () => {
  const f = `runs/phase3/analysis/topics/${g.id}.json`
  return agent(
`You are a topics agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則" and F are your contract), ${REPO}/prompts/v3/ontology-list.md and, if it exists, ${REPO}/data/analysis/comparisons.json (cross-tradition comparisons per concept). Use the query tool (python3 -m cekb q ...).
Write one topic per question below (ids topic.q.<ascii-slug>), each with members from as many traditions as actually answer it (1–8 per tradition; most direct claims only), a 2–3 sentence description of where the traditions differ, concepts, and reading notes. Every member quote must be a substring of one of that claim's evidence quotes (copy it from python3 -m cekb q --id <id> --fields quote or --full).
Questions:
${g.questions.map((q, i) => `${i + 1}. ${q}`).join('\n')}
Write ${REPO}/${f} : {"group": "${g.id}", "model": "<your model id>", "topics": [...]}.
Check: ${CHECK(f)}  until OK.
Return JSON: id ("${g.id}"), items (topics written), check.`,
    { label: `topics:${g.id}`, phase: 'Topics', schema: S, ...MOPT })
}))

phase('Burden')
const b = await parallel(BURDEN.map(x => () => {
  const f = `runs/phase3/analysis/burden/${x.id}.json`
  return agent(
`You are a resource-burden agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則" and E are your contract). Use the query tool (python3 -m cekb q ...) to find the claims that state time, frequency or money requirements.
Scenario family: ${x.id} — ${x.brief}
Write 1–4 scenarios (ids burden.${x.id}.<n>) in ${REPO}/${f} : {"family": "${x.id}", "model": "<your model id>", "scenarios": [...]}. Numbers come from the claims' wording; where a claim gives no duration, state your estimate as an assumption with a wide range. Mark fixed-time constraints (before sunrise, Sabbath, rainy season…). Do not present the totals as advice.
Check: ${CHECK(f)}  until OK.
Return JSON: id ("${x.id}"), items (scenarios written), check.`,
    { label: `burden:${x.id}`, phase: 'Burden', schema: S, ...MOPT })
}))
return { topics: t.filter(Boolean), burden: b.filter(Boolean) }
