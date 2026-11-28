"""Print JSON {work:[n,...]} of batches with extract+verify but no revise and not yet submitted.
--mark records them as submitted (work/phase3/revise_submitted.txt). --count prints only the count."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; X = R / 'runs/phase3'
S = R / 'work/phase3/revise_submitted.txt'
sub = set(S.read_text().split()) if S.exists() else set()
out = {}
for v in sorted((X / 'verify').glob('*/*.b[0-9][0-9][0-9].json')):
    w, b = v.parent.name, v.stem
    if (X / 'extract' / w / f'{b}.json').exists() and not (X / 'revise' / w / f'{b}.json').exists() and b not in sub:
        out.setdefault(w, []).append(int(b.split('.b')[1]))
n = sum(map(len, out.values()))
if '--count' in sys.argv: print(n); sys.exit()
print(json.dumps(out))
if '--mark' in sys.argv:
    with S.open('a') as f: f.write(''.join(f'{w}.b{i:03d}\n' for w, l in out.items() for i in l))
