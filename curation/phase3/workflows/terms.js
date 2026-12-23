export const meta = {
  name: 'wmc-terms',
  description: 'World Moral Code phase 3: core ethical terms of each tradition aligned to reference concepts (SKOS); then cross-tradition term comparisons',
  phases: [
    { title: 'Terms', detail: 'one agent per tradition: 15–40 core terms with mappings and evidence' },
    { title: 'Compare', detail: 'term families compared across traditions' },
  ],
}
// args: { date, model?, systems: [...], families: [{id, question_zh, hint}] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const SYSTEMS = (args && args.systems) || []
const FAMILIES = (args && args.families) || []
const MOPT = (args && args.model) ? { model: args.model } : {}   // e.g. 'claude-sonnet-5-6' (the 'sonnet' alias is 5.5)
const T = { type: 'object', properties: { system: { type: 'string' }, terms: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['system', 'terms', 'check'] }
const C = { type: 'object', properties: { family: { type: 'string' }, comparisons: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['family', 'comparisons', 'check'] }

phase('Terms')
const termRes = await parallel(SYSTEMS.map(s => () => agent(
`You are a concept-alignment agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則" and A are your contract) and ${REPO}/prompts/v3/ontology-list.md. Do not browse other repository files; use the query tool (python3 -m cekb q ...).
Tradition (comparison system): ${s}. Survey its claims (python3 -m cekb q --system ${s} --count; --fields id,title,principle,quote --limit 400; --text <term>) and identify its 15–40 CORE ETHICAL TERMS in the original language — words that recur in the evidence quotes and carry normative content (virtues, vices, duties, practices, ideals). For each write a term record (gloss grounded in the claims, claims list, SKOS mappings to reference concepts with basis and verbatim evidence copied from claim evidence with segment_id/role/claim_id).
Write ${REPO}/runs/phase3/analysis/terms/${s}.json : {"system": "${s}", "model": "<your model id>", "terms": [...], "comparisons": []}. Term ids: term.${s}.<ascii-slug>.
Check: python3 -c "import json,sys; sys.path.insert(0,'.'); from cekb import analysis as A; from cekb.kb import load; kb=load(); d=json.load(open('runs/phase3/analysis/terms/${s}.json')); an={k:{} for k in A.FILES}; an['terms']={t['id']:t for t in d['terms']}; e=A.check(kb, an); print('\\n'.join(e) or 'OK')"  until it prints OK.
Return JSON: system, terms (count), check.`,
  { label: `t:${s}`, phase: 'Terms', schema: T, ...MOPT })))

phase('Compare')
const cmpRes = await parallel(FAMILIES.map(f => () => agent(
`You are a concept-comparison agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (section A, "術語比較") and the term files in ${REPO}/runs/phase3/analysis/terms/*.json (all traditions).
Family: ${f.id} — ${f.question_zh}. Hint: ${f.hint}
Pick the terms (from those files; only existing term ids) that belong to this family across traditions and write 1–3 comparison records (tcmp.${f.id}.<n>): question_zh, terms, shared_zh, differences (aspect_zh + one sentence per term in by_term), cannot_claim_zh, evidence (optional; verbatim quotes with segment_id/role/claim_id), by, status. Ground every statement in the term records and their claims (python3 -m cekb q --id <claim> --full).
Write ${REPO}/runs/phase3/analysis/term-comparisons/${f.id}.json : {"family": "${f.id}", "model": "<your model id>", "comparisons": [...]}.
Check: python3 -c "import json,sys,glob; sys.path.insert(0,'.'); from cekb import analysis as A; from cekb.kb import load; kb=load(); an={k:{} for k in A.FILES}; [an['terms'].update({t['id']:t for t in json.load(open(p))['terms']}) for p in glob.glob('runs/phase3/analysis/terms/*.json')]; an['term_comparisons']={c['id']:c for c in json.load(open('runs/phase3/analysis/term-comparisons/${f.id}.json'))['comparisons']}; e=[x for x in A.check(kb, an) if x.startswith('tcmp')]; print('\\n'.join(e) or 'OK')"  until OK.
Return JSON: family, comparisons (count), check.`,
  { label: `c:${f.id}`, phase: 'Compare', schema: C, ...MOPT })))

return { terms: termRes.filter(Boolean), comparisons: cmpRes.filter(Boolean) }
