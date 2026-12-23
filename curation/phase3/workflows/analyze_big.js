export const meta = {
  name: 'wmc-analyze-big',
  description: 'World Moral Code phase 3: per-concept analysis for concepts too large for one agent — cluster by parts, synthesise, check, revise',
  phases: [
    { title: 'Parts', detail: 'one agent per group of works: clusters + position notes + intra-tradition conflicts' },
    { title: 'Synthesis', detail: 'merge part clusters, write the comparison and cross-tradition conflicts; check-concept must pass' },
    { title: 'Check', detail: 'independent verifier' },
    { title: 'Revise', detail: 'resolve findings; check-concept must pass' },
  ],
}
// args: { date, model?, checkModel?, concepts: [{ concept, parts: [[work, ...], ...] }] }
// parts from: python3 curation/phase3/big_concept.py parts <concept> --max 800
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-23'
const ITEMS = (args && args.concepts) || []
const MODEL = args && args.model
const CMODEL = (args && (args.checkModel || args.model)) || 'sonnet'
const mopt = m => (m ? { model: m } : {})
const PS = { type: 'object', properties: { concept: { type: 'string' }, part: { type: 'integer' }, clusters: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'part', 'clusters', 'check'] }
const A = { type: 'object', properties: { concept: { type: 'string' }, clusters: { type: 'integer' }, conflicts: { type: 'integer' },
  systems: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'clusters', 'conflicts', 'check'] }
const V = { type: 'object', properties: { concept: { type: 'string' }, major: { type: 'integer' }, minor: { type: 'integer' }, written: { type: 'boolean' } },
  required: ['concept', 'major', 'minor', 'written'] }
const R = { type: 'object', properties: { concept: { type: 'string' }, fixed: { type: 'integer' }, rejected: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['concept', 'fixed', 'rejected', 'check'] }
const P = c => ({ dir: `runs/phase3/analysis/parts/${c}`, out: `runs/phase3/analysis/concepts/${c}.json`,
  ver: `runs/phase3/analysis/verify/${c}.json`, rev: `runs/phase3/analysis/revise/${c}.json` })
const FIELDS = 'id,system,stance,title,principle,pop,cond,who'

const part = (c, works, i) => agent(
`You are a PART analysis agent for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
The concept ${c} has too many claims for one agent, so it is analysed in parts; you handle part ${i}: the claims from these works only:
${works.join(', ')}
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則", B and D) and ${REPO}/prompts/v3/ontology-list.md (for the concept's neighbours). Do not browse other repository files; use the query tool.
List your claims, one work at a time:  python3 -m cekb q --concept ${c} --work <work> --fields ${FIELDS} --limit 5000
(details with --id <id> --full, quotes with --fields quote).
Write ${REPO}/${P(c).dir}/${i}.json (create the directory):
{"concept": "${c}", "part": ${i}, "works": ${JSON.stringify(works)}, "model": "<your model id>",
 "clusters": [section B records, ids clu.${c}.p${i}.01, clu.${c}.p${i}.02, … — group by norm content, not by work; every one of your claims in at least one cluster],
 "positions": [{"system", "position_zh", "stances", "scope_zh", "reasons_zh", "consequences_zh", "internal_variation_zh", "claims": [up to 12 representative ids]} — one per system in your part, as section C describes, based on your claims only],
 "conflicts": [section D records for conflicts INSIDE your part (within one tradition, or between traditions both in your part); ids conf.${c}.<short-slug>; evidence quotes copied verbatim from the claims],
 "notes_zh": "anything the synthesis agent should know (e.g. clusters that probably match norms in other traditions)"}
Run: python3 curation/phase3/big_concept.py check-part ${P(c).dir}/${i}.json  until it prints OK.
Return JSON: concept, part, clusters (count), check.`,
  { label: `p:${c}#${i}`, phase: 'Parts', schema: PS, ...mopt(MODEL) })

const synth = (c, n) => agent(
`You are the SYNTHESIS agent for concept ${c} in World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (sections "共同規則", B, C and D are your contract). Do not browse other repository files; use the query tool (python3 -m cekb q ...).
Part agents analysed the concept's claims in ${n} parts: ${REPO}/${P(c).dir}/1.json … ${n}.json (clusters, per-system position notes, conflicts found inside each part).
Your job:
1. Final clusters: merge part clusters that state the same norm (often across traditions) into final clusters clu.${c}.01, .02, …; a part cluster that has no match stays a final cluster of its own. Every part cluster must be used exactly once.
2. The comparison record cmp.${c} (section C) over ALL systems: combine the position notes of a system that appears in several parts; agreements, differences, cannot_claim, conflicts, clusters.
3. Conflicts (section D): keep the part conflicts that hold up and add the cross-tradition conflicts that only appear across parts; type each carefully (most opposite stances are contextual). Evidence quotes verbatim (python3 -m cekb q --id <id> --fields quote).
Write a PLAN ${REPO}/${P(c).dir}/plan.json:
{"concept": "${c}", "model": "<your model id>", "clusters": [{"id": "clu.${c}.01", "label_zh", "norm_zh", "polarity", "note_zh", "from": [part cluster ids]}],
 "comparison": {...}, "conflicts": [...], "notes_zh": "..."}
(no member lists — the assembler copies them from the part clusters), then run:
python3 curation/phase3/big_concept.py assemble ${P(c).dir}/plan.json ${P(c).out}  and  python3 -m cekb check-concept ${P(c).out}
and fix the plan until both print OK. Never edit ${P(c).out} by hand.
Return JSON: concept, clusters (count), conflicts (count), systems (count), check.`,
  { label: `s:${c}`, phase: 'Synthesis', schema: A, ...mopt(MODEL) })

const verify = (a, c) => (!a || a.check !== 'OK') ? null : agent(
`You are an INDEPENDENT CHECKER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/prompts/v3/analysis-guide.md (rules) and the analysis ${REPO}/${P(c).out} for concept ${c}. This concept is large: check the comparison, every conflict and the cluster labels against the claims, reading the claims system by system (python3 -m cekb q --concept ${c} --system <system> --fields ${FIELDS} --limit 5000; details with --id <id> --full); for big systems read at least 60 claims spread over their works.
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
Resolve every finding against the claims (python3 -m cekb q ...): fix it if right, reject with a reason if wrong. The file is large: make the changes with a python script that loads ${P(c).out}, edits it and writes ${REPO}/${P(c).rev} (same format, add "revised_by": "<your model id>" and "resolutions": [{"issue": <index>, "action": "fixed|rejected|partly_fixed", "note_zh": "..."}]); do not retype it by hand.
Run: python3 -m cekb check-concept ${P(c).rev} until OK.
Return JSON: concept, fixed, rejected, check.`,
    { label: `r:${c}`, phase: 'Revise', schema: R, ...mopt(MODEL) })
}

const res = await pipeline(ITEMS,
  it => parallel(it.parts.map((w, k) => () => part(it.concept, w, k + 1))).then(rs => {
    const bad = rs.filter(r => !r || r.check !== 'OK').length
    if (bad) throw new Error(`${it.concept}: ${bad} part(s) failed`)
    return rs
  }),
  (rs, it) => synth(it.concept, it.parts.length),
  (a, it) => verify(a, it.concept),
  (v, it) => revise(v, it.concept))
const failed = ITEMS.filter((it, i) => !res[i] || res[i].check !== 'OK').map(it => it.concept)
log(`${ITEMS.length - failed.length}/${ITEMS.length} large concepts analysed`)
return { done: res.filter(Boolean).map(r => r.concept), failed }
