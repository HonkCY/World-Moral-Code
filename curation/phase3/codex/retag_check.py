"""Validate a concept-tag proposal file (runs/phase3/retag/<w>/<b>.json) against the target batch. Prints OK or errors."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
p = Path(sys.argv[1]); errs = []
try: d = json.loads(p.read_text())
except Exception as e: print(f'FAIL json: {e}'); sys.exit(1)
concepts = {c['id'] for c in json.load(open(R / 'data/ontology/concepts.json'))['concepts']}
stances = {s['id'] for s in json.load(open(R / 'data/ontology/vocab.json'))['stances']}
tgt = json.load(open(R / d.get('target', '')))
claims = {c['id']: c for c in tgt['claims']}
seen = set()
for a in d.get('additions', []):
    cid, con, st = a.get('claim_id'), a.get('concept'), a.get('stance')
    if cid not in claims: errs.append(f'unknown claim {cid}'); continue
    if con not in concepts: errs.append(f'{cid}: unknown concept {con}')
    if st not in stances: errs.append(f'{cid}: unknown stance {st}')
    if any(s.get('concept') == con for s in claims[cid].get('stances', [])): errs.append(f'{cid}: {con} already tagged')
    if (cid, con) in seen: errs.append(f'{cid}: {con} proposed twice')
    seen.add((cid, con))
    if not (a.get('basis_zh') or '').strip(): errs.append(f'{cid}: basis_zh missing')
for k in ('batch_id', 'model', 'date', 'target', 'additions'):
    if k not in d: errs.append(f'missing key {k}')
print('\n'.join(errs) + f'\n{len(errs)} error(s)' if errs else f'OK {len(d.get("additions", []))} additions')
