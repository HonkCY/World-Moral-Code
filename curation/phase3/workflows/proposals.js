export const meta = {
  name: 'wmc-proposals',
  description: 'World Moral Code phase 3: consolidate concepts proposed during extraction (map to existing or add new), then annotate the phase-1 claims',
  phases: [
    { title: 'Consolidate', detail: 'one agent decides the proposal map and any new reference concepts' },
    { title: 'Phase-1', detail: 'stances/population/strength/speech_act for the 33 curated phase-1 claims (separate annotation file)' },
  ],
}
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-11-19'
const S = { type: 'object', properties: { mapped: { type: 'integer' }, new_concepts: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['mapped', 'new_concepts', 'check'] }
const P = { type: 'object', properties: { annotated: { type: 'integer' }, check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['annotated', 'check'] }

phase('Consolidate')
const a = await agent(
`You consolidate the reference ontology of World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Read ${REPO}/curation/phase3/build_ontology.py (design notes at the top), ${REPO}/prompts/v3/ontology-list.md (the current 26 domains and concepts) and ${REPO}/work/phase3/concept-proposals.json (concepts extraction agents proposed, with counts, domains, definitions and example claims; inspect more examples with python3 -m cekb q --text <label words> or by grepping runs/phase3/*/).
Decide for EVERY proposal label: map it to an existing concept when one fits (prefer this), or create a new reference concept when the idea is genuinely missing and recurs (or is important for cross-tradition comparison). Several proposals with the same idea map to the same target. New concept ids: <domain>.<ascii_snake_case>, neutral labels (not one tradition's term), with label_en and definition_zh.
Write ${REPO}/data/ontology/proposal-map.json: {"note": "...", "decided_by": "agent:<your model id>", "date": "${DATE}", "map": {"proposed:<label>": "<concept id>", ...}, "new_concepts": [{"id", "domain", "label_zh", "label_en", "definition_zh", "from": ["<label>", ...]}]}.
Check: python3 -c "import json; m=json.load(open('data/ontology/proposal-map.json')); p=json.load(open('work/phase3/concept-proposals.json'))['proposals']; c={x['id'] for x in json.load(open('data/ontology/concepts.json'))['concepts']}|{n['id'] for n in m['new_concepts']}; miss=[x['label_zh'] for x in p if 'proposed:'+x['label_zh'] not in m['map']]; bad=[v for v in m['map'].values() if v not in c]; print('missing',miss,'bad',bad); print('OK' if not miss and not bad else 'FAIL')" until it prints OK; then run python3 curation/phase3/build_ontology.py and regenerate prompts/v3/ontology-list.md is NOT needed (the coordinator does it).
Return JSON: mapped (labels), new_concepts (count), check.`,
  { label: 'consolidate', phase: 'Consolidate', schema: S })

phase('Phase-1')
const b = await agent(
`You annotate the 33 curated phase-1 claims of World Moral Code so they can join the cross-tradition analysis. Date: ${DATE}. Repository: ${REPO} — cd there first.
Do NOT modify data/claims/analects.json, mencius.json or matthew.json (immutable phase-1 records). Read ${REPO}/prompts/v3/extract-guide.md (sections 4 and 7 define stances, population, strength, speech_act) and ${REPO}/prompts/v3/ontology-list.md.
For every claim in those three files (python3 -m cekb q --system confucianism --limit 100 --fields id,title,principle,who ; and --system christianity), write an annotation: {"system": "confucianism"|"christianity", "stances": [...], "population": {...}, "strength": {...}, "speech_act": {...}} — judged from the claim's own principle, scope and evidence (python3 -m cekb q --id <id> --full).
Write ${REPO}/data/claims/annotations/phase1.json : {"note": "Phase-3 annotations of the curated phase-1 claims; merged at load time where a field is absent (cekb/kb.py). Records themselves unchanged.", "by": "agent:<your model id>", "date": "${DATE}", "annotations": {"<claim id>": {...}, ...}}.
Check: python3 -c "import json,jsonschema,sys; sys.path.insert(0,'.'); from cekb import schema; from cekb.kb import load; kb=load(); a=json.load(open('data/claims/annotations/phase1.json'))['annotations']; c={x['id'] for x in json.load(open('data/ontology/concepts.json'))['concepts']}; e=[]; [e.extend(f'{k}: {x.message}' for x in jsonschema.Draft202012Validator(schema.CLAIM_V3).iter_errors({kk:vv for kk,vv in kb.claims[k].items() if not kk.startswith('_')})) for k in a]; e+= [f'{k}: unknown concept {s[\\"concept\\"]}' for k,v in a.items() for s in v['stances'] if s['concept'] not in c]; print('\\n'.join(e) or 'OK')" until OK.
Return JSON: annotated (count), check.`,
  { label: 'phase1-annotate', phase: 'Phase-1', schema: P })
return { consolidate: a, phase1: b }
