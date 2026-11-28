#!/usr/bin/env bash
# Agentic revision of one batch on API billing.
#   harness=claude : Claude Code --bare (auth strictly ANTHROPIC_API_KEY; never the subscription)
#   harness=pi     : pi coding agent (provider/model via 4th arg, e.g. anthropic/claude-opus-5-5) inside bubblewrap
#   harness=codex  : Codex CLI with CODEX_HOME=~/.config/wmc/codex-api (logged in with OPENAI_API_KEY)
# Every run appends one cost line to work/phase3/api_ledger.jsonl.
# usage: revise_one.sh <claude|codex> <batch_id> [date] [model]
set -uo pipefail
REPO=/run/media/honk/Data/SideProjects/world-moral-code
H=$1; B=$2; DATE=${3:-$(date +%F)}
W=${B%.b*}; OUT=runs/phase3
BMD=work/phase3/batches/$W/$B.md; BJSON=work/phase3/batches/$W/$B.json
XOUT=$OUT/extract/$W/$B.json; VOUT=$OUT/verify/$W/$B.json; ROUT=$OUT/revise/$W/$B.json
PATCH=$OUT/revise/$W/$B.patch.json; RRES=$OUT/revise/$W/$B.resolutions.json
LOG=$OUT/api-logs/$B.revise.$H
mkdir -p "$REPO/$OUT/revise/$W" "$REPO/$OUT/api-logs"
set -a; . ~/.config/wmc/api.env; set +a
PROMPT="You are a revision agent for World Moral Code (phase 3). Date: $DATE. Repository: $REPO (your working directory).
Only read and write inside this repository. Never open data/corpus or any English translation.
1. Read prompts/v3/revise-guide.md (your contract), prompts/v3/extract-guide.md, prompts/v3/ontology-list.md and prompts/v3/example-claims.json. Do not browse other repository files.
2. Inputs: batch $BMD (+ $BJSON); extraction $XOUT (DO NOT modify it); findings $VOUT.
3. Resolve every finding against the source text (fix if right, reject with a reason if wrong; add missing claims that are real). Write ONLY the changes as a patch (with \"model\" = your model id, \"date\" = \"$DATE\") to $PATCH, apply it with python3 -m cekb apply-patch $XOUT $PATCH $ROUT, and write the resolutions to $RRES.
4. Run: python3 -m cekb check-batch $ROUT --batch $BJSON until the last line is OK (fix the patch and re-apply as needed).
Finish with one line: batch_id, fixed, rejected, added, removed, OK/FAIL."
cd "$REPO"
if [ "$H" = claude ]; then
  M=${4:-claude-opus-5-5}
  claude --bare -p "$PROMPT" --model "$M" --output-format json --no-session-persistence \
    --permission-mode acceptEdits --allowedTools "Read" "Write" "Edit" "Bash(python3 -m cekb:*)" "Bash(python3 -m json.tool:*)" \
    --max-budget-usd 3 < /dev/null > "$LOG.json" 2> "$LOG.err"
  python3 - "$LOG.json" "$B" "$M" <<'EOF'
import json, sys, time
f, b, m = sys.argv[1:]
try: d = json.load(open(f))
except Exception: d = {}
u = d.get('usage', {})
rec = dict(ts=time.strftime('%Y-%m-%dT%H:%M:%S%z'), provider='anthropic', model=m, batch_id=b, stage='revise-agent',
           batch_tier=False, usage=dict(input=u.get('input_tokens', 0), cache_read=u.get('cache_read_input_tokens', 0),
           cache_write=u.get('cache_creation_input_tokens', 0), output=u.get('output_tokens', 0)),
           usd=round(d.get('total_cost_usd', 0) or 0, 5), harness='claude-code')
open('/run/media/honk/Data/SideProjects/world-moral-code/work/phase3/api_ledger.jsonl', 'a').write(json.dumps(rec) + '\n')
print(f"  [anthropic {m} revise-agent] ${rec['usd']:.4f}")
EOF
elif [ "$H" = pi ]; then
  M=${4:-anthropic/claude-opus-5-5}
  bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp --bind "$REPO" "$REPO" --bind ~/.pi ~/.pi \
    --tmpfs /run/media/honk/Data/SchoolProjects --tmpfs ~/.claude --tmpfs ~/.codex --tmpfs ~/.config/wmc \
    --die-with-parent --chdir "$REPO" \
    pi -p --no-session --no-context-files --no-extensions --no-skills --tools read,write,edit,bash \
       --model "$M" --mode json "$PROMPT" < /dev/null 2> "$LOG.err" | grep --line-buffered -v '"type":"message_update"' > "$LOG.jsonl"
  python3 - "$LOG.jsonl" "$B" "$M" <<'EOF'
import json, sys, time
f, b, m = sys.argv[1:]
tot = dict(input=0, cache_read=0, cache_write=0, output=0); usd = 0.0
for line in open(f):
    try: d = json.loads(line)
    except Exception: continue
    if d.get('type') == 'message_end' and d['message'].get('role') == 'assistant':
        u = d['message'].get('usage', {})
        tot['input'] += u.get('input', 0); tot['cache_read'] += u.get('cacheRead', 0)
        tot['cache_write'] += u.get('cacheWrite', 0); tot['output'] += u.get('output', 0)
        usd += (u.get('cost') or {}).get('total', 0)
prov, model = m.split('/', 1)
rec = dict(ts=time.strftime('%Y-%m-%dT%H:%M:%S%z'), provider=prov, model=model, batch_id=b, stage='revise-agent',
           batch_tier=False, usage=tot, usd=round(usd, 5), harness='pi')
open('/run/media/honk/Data/SideProjects/world-moral-code/work/phase3/api_ledger.jsonl', 'a').write(json.dumps(rec) + '\n')
print(f"  [{prov} {model} revise-agent pi] ${usd:.4f}")
EOF
elif [ "$H" = codex-sub ]; then
  # Codex on the ChatGPT subscription (default CODEX_HOME); no API cost, nothing written to the ledger
  env -u OPENAI_API_KEY -u ANTHROPIC_API_KEY codex exec --json -s workspace-write -C "$REPO" "$PROMPT" < /dev/null > "$LOG.jsonl" 2> "$LOG.err"
else
  M=${4:-gpt-5.6-sol}
  CODEX_HOME=~/.config/wmc/codex-api codex exec --json --ephemeral -s workspace-write -m "$M" -c model_reasoning_effort=medium \
    -C "$REPO" --skip-git-repo-check "$PROMPT" < /dev/null > "$LOG.jsonl" 2> "$LOG.err"
  python3 - "$LOG.jsonl" "$B" "$M" <<'EOF'
import json, sys, time
sys.path.insert(0, '/run/media/honk/Data/SideProjects/world-moral-code/curation/phase3/api')
from pipeline import PRICES
f, b, m = sys.argv[1:]
inp = cached = out = 0
for line in open(f):
    try: d = json.loads(line)
    except Exception: continue
    if d.get('type') == 'turn.completed':
        u = d['usage']; inp += u.get('input_tokens', 0); cached += u.get('cached_input_tokens', 0); out += u.get('output_tokens', 0)
p = PRICES[m]
usd = ((inp - cached) * p['inp'] + cached * p['cache_read'] + out * p['out']) / 1e6
rec = dict(ts=time.strftime('%Y-%m-%dT%H:%M:%S%z'), provider='openai', model=m, batch_id=b, stage='revise-agent',
           batch_tier=False, usage=dict(input=inp - cached, cache_read=cached, output=out), usd=round(usd, 5), harness='codex')
open('/run/media/honk/Data/SideProjects/world-moral-code/work/phase3/api_ledger.jsonl', 'a').write(json.dumps(rec) + '\n')
print(f"  [openai {m} revise-agent] ${usd:.4f}")
EOF
fi
[ -f "$ROUT" ] && python3 -m cekb check-batch "$ROUT" --batch "$BJSON" | tail -1 || echo FAIL
