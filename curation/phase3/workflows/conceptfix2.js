export const meta = {
  name: 'wmc-conceptfix2',
  description: 'World Moral Code phase 3: review original stances flagged as odd for their claim type or doubted by a reviewer (keep / restance / remove / replace)',
  phases: [{ title: 'Stances', detail: 'one agent per group of ~80 claims; conceptfix.py check must print OK' }],
}
// args: { date, model?, groups: [{ id }] }   groups from work/phase3/conceptfix-groups2.json (conceptfix.py candidates --round 2)
const REPO = '/run/media/honk/Data/SideProjects/world-moral-code'
const DATE = (args && args.date) || '2026-12-24'
const GROUPS = (args && args.groups) || []
const MOPT = (args && args.model) ? { model: args.model } : {}
const S = { type: 'object', properties: { group: { type: 'string' }, decisions: { type: 'integer' }, changes: { type: 'integer' },
  check: { type: 'string', enum: ['OK', 'FAIL'] } }, required: ['group', 'decisions', 'changes', 'check'] }

const one = g => agent(
`You are a STANCE / CONCEPT REVIEWER for World Moral Code (phase 3). Date: ${DATE}. Repository: ${REPO} — cd there first.
Each claim carries stances[] = {concept, stance}: the concepts the claim ITSELF directly talks about, and the text's attitude
toward each concept's subject. The stances marked 待判 below are ORIGINAL stances (from extraction, reviewed twice) picked by a
heuristic — the stance id sits oddly with the claim type, an earlier reviewer doubted the concept, or the concept is tagged
twice. MANY ARE RIGHT: keep them. Change only what misrepresents the claim. Decide each: keep / restance / remove / replace.
Stance ids: require 必須, recommend 應當／建議, permit 允許 (explicitly allowed), praise 讚揚, discourage 勸阻, prohibit 禁止,
condemn 譴責, exempt 例外, rank 價值排序 (A over B), define 界定.
Error types found by the independent audit:
1. define misused. define = the text says what a virtue or duty IS or what counts as it (「孝而不敬，何以別乎」; 「謂之誠」).
   Describing, characterising or classifying an act or a person (「這是臭穢」「這就是堯」「知者不惑」 as praise of the wise) is not
   define → praise / condemn (an evaluation) or require / prohibit (a demand). Keep define when the text really defines.
2. A demand read into a text that states none. require / recommend / prohibit fit only when the claim itself demands or
   advises (必、當、應、宜、不可、毋、勿、must, should). A narrative, a lament or an evaluation (「以此坊民，諸侯猶有薨而不葬者」;
   Ezra 7:14 narrating a commission; 盜跖 berating 孔丘 for not farming) gets the evaluative stance. 君子／聖人 portraits that
   are offered as a model may stay recommend; virtue claims that say 「君子必…」 may stay require.
3. An optional practice tagged require: one of several optional resolutions or vows (voluntary_commitment, weak) → recommend
   or praise; a rule that says how a practice is validly done (受齋要當從人) does not require the practice itself → define or
   keep the procedure's own concept.
4. permit / exempt where the text grants nothing; rank where nothing is ranked.
5. Concept wrong (an earlier reviewer's doubt is quoted): replace with a listed concept the claim directly talks about
   (concept list: grep or read ${REPO}/prompts/v3/ontology-list.md), or remove it if the claim keeps another fitting stance;
   keep it if it fits after all.
6. The same concept tagged twice: remove the redundant stance, or restance it if the claim needs one stance only.
DIRECTION (fixed earlier, do not undo): the stance states the text's attitude toward the concept's SUBJECT ITSELF. A text that
condemns a breach or the absence of a good (purity, funeral rites, friendship, etiquette) keeps a POSITIVE stance on that good
(require when the text treats it as binding, recommend if advisory, praise if it only extols) — never condemn / prohibit the
good itself; a text that praises abstaining from a vice keeps a negative stance on the vice.
Judge on the claim text printed by the items command (principle, scope, reasons, consequences — already checked against the
source). If still unsure, read the source segment (id after 段):
python3 -c "import sys; sys.path.insert(0,'.'); from cekb.kb import load; from cekb.corpus3 import segment_display; kb=load(); print(segment_display(kb.segments['<segment id>']))"
Never open data/corpus or any English translation file directly; do not browse other repository files.
Your items: python3 curation/phase3/conceptfix.py items ${g.id}
Write ${REPO}/runs/phase3/conceptfix/${g.id}.json (create the directory):
{"group": "${g.id}", "model": "<your model id>", "date": "${DATE}", "decisions": [{"claim_id", "concept" (the 待判 concept),
 "action": "keep" | "restance" | "remove" | "replace", "new_stance": "<restance / replace>", "new_concept": "<replace only>",
 "basis_zh": "<restance / remove / replace: 一句話，原則說了什麼、為何原標籤不合>"}]}  — exactly one decision per 待判 stance.
A claim must keep at least one stance. Then run: python3 curation/phase3/conceptfix.py check runs/phase3/conceptfix/${g.id}.json
until it prints OK. Return JSON: group ("${g.id}"), decisions, changes (restance + remove + replace), check ("OK" only if the
last check printed OK).`,
  { label: `cd:${g.id}`, phase: 'Stances', schema: S, ...MOPT })

const res = await pipeline(GROUPS, g => one(g))
const ok = res.filter(r => r && r.check === 'OK')
log(`${ok.length}/${GROUPS.length} groups; ${ok.reduce((a, r) => a + r.changes, 0)} changes of ${ok.reduce((a, r) => a + r.decisions, 0)}`)
return { done: ok.map(r => ({ id: r.group, changes: r.changes })), failed: GROUPS.filter((g, i) => !res[i] || res[i].check !== 'OK').map(g => g.id) }
