export const meta = {
  name: 'wmc-analyze',
  description: 'World Moral Code phase 3: per concept — cluster claims, compare traditions, find and type conflicts; independent check; revision',
  phases: [
    { title: 'Analyze', detail: 'clusters + cross-system comparison + conflicts for one concept' },
    { title: 'Check', detail: 'independent verifier reads the claims and the analysis', model: 'sonnet' },
    { title: 'Revise', detail: 'resolve findings; check-concept must pass' },
  ],
}
// args: { date, concepts: ['consumption.alcohol', ...] }
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const CONCEPTS = (args && args.concepts) || []
const MODEL = args && args.model          // optional override, e.g. 'fable'
const CMODEL = (args && (args.checkModel || args.model)) || 'sonnet'
const mopt = m => (m ? { model: m } : {})
const A = { type: 'object', properties: { concept: { type: 'string' }, clusters: { type: 'integer' }, conflicts: { type: 'integer' },
  systems: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'clusters', 'conflicts', 'check'] }
const V = { type: 'object', properties: { concept: { type: 'string' }, major: { type: 'integer' }, minor: { type: 'integer' }, written: { type: 'boolean' } },
  required: ['concept', 'major', 'minor', 'written'] }
const R = { type: 'object', properties: { concept: { type: 'string' }, fixed: { type: 'integer' }, rejected: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'fixed', 'rejected', 'check'] }
const P = c => ({ out: `runs/phase3/analysis/concepts/${c}.json`, ver: `runs/phase3/analysis/verify/${c}.json`, rev: `runs/phase3/analysis/revise/${c}.json` })

const analyze = c => agent(
`You are an analysis agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則", B, C and D are your contract) and ${REPO}/prompts/v3/ontology-list.md (for the concept's neighbours). Do not browse other repository files; use the query tool.
Concept: ${c}. List every claim with a stance on it:  python3 -m cekb q --concept ${c} --fields id,system,stance,title,principle,pop,cond,who --limit 5000
(use --id <id> --full or --fields reasons,consequences,exceptions,quote for details you need).
Write ONE JSON file ${REPO}/${P(c).out} (create directories):
{"concept": "${c}", "model": "<your model id>", "clusters": [...], "comparison": {...} or null (null only if all claims belong to one system), "conflicts": [...], "notes_zh": "..."}
Every claim with a stance on ${c} must be in at least one cluster. Cluster ids clu.${c}.01…; comparison id cmp.${c}; conflict ids conf.${c}.<short-slug>. Look for conflicts both across systems and within one system; type each one carefully (most opposite stances turn out to be contextual — different people or conditions). Evidence quotes: copy them from the claims' evidence (python3 -m cekb q --id <id> --fields quote).
Run: python3 -m cekb check-concept ${P(c).out}  until OK.
Return JSON: concept, clusters (count), conflicts (count), systems (count), check.`,
  { label: `a:${c}`, phase: 'Analyze', schema: A, ...mopt(MODEL) })

const verify = (a, c) => (!a || a.check !== 'OK') ? null : agent(
`You are an INDEPENDENT CHECKER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (rules) and the analysis ${REPO}/${P(c).out} for concept ${c}. Check it against the claims themselves (python3 -m cekb q --concept ${c} --fields id,system,stance,title,principle,pop,cond,who --limit 5000; details with --id <id> --full).
Look for: positions that misstate what a tradition's claims say; agreements that hide real differences; "complementary" without positive evidence; conflicts that are mistyped (especially "logical" where population/conditions differ) or invented; missed conflicts; clusters that lump different norms; cannot_claim items that are missing or wrong; non-neutral wording.
Write findings to ${REPO}/${P(c).ver}: {"concept": "${c}", "checker_model": "<your model id>", "summary_zh": "...", "issues": [{"where": "comparison.positions[theravada] | clusters[clu...] | conflicts[conf...] | ...", "severity": "major|minor", "problem_zh": "...", "suggestion_zh": "..."}]}.
Return JSON: concept, major, minor, written.`,
  { label: `v:${c}`, phase: 'Check', schema: V, model: CMODEL })

const revise = (v, c) => {
  if (!v || !v.written) return null
  if ((v.major || 0) + (v.minor || 0) === 0) return { concept: c, fixed: 0, rejected: 0, check: 'OK', skipped: true }
  return agent(
`You are a revision agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md, the analysis ${REPO}/${P(c).out} (do not modify it) and the findings ${REPO}/${P(c).ver}.
Resolve every finding against the claims (python3 -m cekb q ...): fix it if right, reject with a reason if wrong. Write the full revised analysis to ${REPO}/${P(c).rev} (same format, add "revised_by": "<your model id>" and "resolutions": [{"issue": <index>, "action": "fixed|rejected|partly_fixed", "note_zh": "..."}]).
Run: python3 -m cekb check-concept ${P(c).rev} until OK.
Return JSON: concept, fixed, rejected, check.`,
    { label: `r:${c}`, phase: 'Revise', schema: R, ...mopt(MODEL) })
}

const res = await pipeline(CONCEPTS, c => analyze(c), (a, c) => verify(a, c), (v, c) => revise(v, c))
const failed = CONCEPTS.filter((c, i) => !res[i] || res[i].check !== 'OK')
log(`${CONCEPTS.length - failed.length}/${CONCEPTS.length} concepts analysed`)
return { done: res.filter(Boolean).map(r => r.concept), failed }
