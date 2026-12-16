export const meta = {
  name: 'wmc-retag',
  description: 'World Moral Code phase 3: concept-tag completion (missing secondary concept stances) for revised batches',
  phases: [
    { title: 'Retag', detail: 'propose missing secondary concept stances (additions only); retag_check must print OK' },
  ],
}
// Claude counterpart of curation/phase3/codex/retag_one.sh (same prompt and output). Apply with curation/phase3/apply_retag.py.
// args: { date, model?, batches: ['zhuangzi.b001', ...] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-16'
const MODEL = args && args.model
const BATCHES = (args && args.batches) || []
const S = { type: 'object', properties: { batch_id: { type: 'string' }, additions: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['batch_id', 'additions', 'check'] }

const retag = b => {
  const w = b.split('.b')[0]
  const rout = `runs/phase3/revise/${w}/${b}.json`, bmd = `work/phase3/batches/${w}/${b}.md`, rt = `runs/phase3/retag/${w}/${b}.json`
  return agent(
`You are a CONCEPT-TAG REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Each claim carries stances[] = {concept, stance}. Extractors usually tagged only the main concept, so claims are missing from the
per-concept comparisons (e.g. a verse forbidding prayer while intoxicated was tagged worship.prayer but not consumption.alcohol).
1. Read ${REPO}/prompts/v3/ontology-list.md completely (concept ids and scope notes, especially the ▸ boundary notes) and the stance
   section of ${REPO}/prompts/v3/extract-guide.md. The stance ids are: require, recommend, permit, praise, discourage, prohibit, condemn,
   exempt, rank, define. Do not browse or search other repository files (never open data/corpus or any English translation).
2. Read the revised batch ${REPO}/${rout} (DO NOT modify it) and, where a claim's wording is unclear, the source batch ${REPO}/${bmd}.
3. For every claim, ask: does the claim itself (its principle, conditions, exceptions, stated reasons or quoted evidence)
   directly regulate, praise, condemn, define or rank something that a listed concept covers but its stances[] do not include?
   Propose ONLY such additions, with the stance the text takes toward THAT concept. Do not add a concept for a mere mention, a
   metaphor, a narrative detail or a remote implication; respect the scope notes; keep a claim at no more than 4 stances in total.
   Do not change or remove existing stances; if an existing stance looks wrong, list it under doubts instead.
4. Write ONLY this JSON to ${REPO}/${rt} (create the directory):
   {"batch_id": "${b}", "model": "<your model id>", "date": "${DATE}", "target": "${rout}",
    "additions": [{"claim_id": ..., "concept": ..., "stance": ..., "basis_zh": "<短說明：原文哪一句、為何屬此概念>"}],
    "doubts": [{"claim_id": ..., "concept": ..., "note_zh": ...}]}
   (empty lists are fine). Then run: python3 curation/phase3/codex/retag_check.py ${rt}  and fix until it prints OK.
Return JSON: batch_id, additions (count), check ("OK" only if the last check printed OK).`,
    { label: `t:${b}`, phase: 'Retag', schema: S, ...(MODEL ? { model: MODEL } : {}) })
}

const res = await pipeline(BATCHES, b => retag(b))
const failed = BATCHES.filter((b, i) => !res[i] || res[i].check !== 'OK')
log(`${BATCHES.length - failed.length}/${BATCHES.length} batches retagged`)
return { done: res.filter(Boolean).map(r => ({ id: r.batch_id, additions: r.additions })), failed }
