"""Agentic revision on the Anthropic API (own tool loop; Claude Code cannot use these API credits).

The guides and the batch inputs are preloaded (cached system prompt + first message); the model has three tools:
read_file (repo, never data/corpus), write_file (only runs/phase3/revise/<work>/), run (only cekb apply-patch /
check-batch). Each API call is costed into work/phase3/api_ledger.jsonl via pipeline.log_call.
usage: .venv/bin/python curation/phase3/api/revise_agent.py <batch_id> [--model claude-opus-5-5] [--date D]
"""
import argparse, json, shlex, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

REPO = P.REPO
OUT = 'runs/phase3'
TOOLS = [
    {'name': 'read_file', 'description': 'Read a UTF-8 text file in the repository (relative path).',
     'input_schema': {'type': 'object', 'properties': {'path': {'type': 'string'}}, 'required': ['path']}},
    {'name': 'write_file', 'description': 'Write a file under runs/phase3/revise/<work>/ (relative path). Overwrites.',
     'input_schema': {'type': 'object', 'properties': {'path': {'type': 'string'}, 'content': {'type': 'string'}},
                      'required': ['path', 'content']}},
    {'name': 'run', 'description': 'Run one command. Allowed: "python3 -m cekb apply-patch <x> <patch> <out>" and '
                                   '"python3 -m cekb check-batch <file> --batch <bjson>". Returns stdout+stderr (tail).',
     'input_schema': {'type': 'object', 'properties': {'command': {'type': 'string'}}, 'required': ['command']}},
]


def tool(name, inp, work):
    try:
        if name == 'read_file':
            p = (REPO / inp['path']).resolve()
            if REPO not in p.parents or 'data/corpus' in str(p.relative_to(REPO)):
                return 'ERROR: path not allowed'
            return p.read_text()[:200000]
        if name == 'write_file':
            p = (REPO / inp['path']).resolve()
            if p.parent != (REPO / OUT / 'revise' / work).resolve():
                return f'ERROR: may only write directly under {OUT}/revise/{work}/'
            p.write_text(inp['content'])
            return f'wrote {len(inp["content"])} chars'
        if name == 'run':
            a = shlex.split(inp['command'])
            if a[:3] != ['python3', '-m', 'cekb'] or a[3] not in ('apply-patch', 'check-batch') or \
                    any(x.startswith('/') or '..' in x for x in a[4:]):
                return 'ERROR: command not allowed'
            r = subprocess.run(a, cwd=REPO, capture_output=True, text=True, timeout=300)
            return ((r.stdout + r.stderr).strip() or f'(exit {r.returncode})')[-8000:]
    except Exception as e:
        return f'ERROR: {e!r}'
    return 'ERROR: unknown tool'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('batch')
    ap.add_argument('--model', default='claude-opus-5-5')
    ap.add_argument('--effort', default='medium')
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    ap.add_argument('--max-turns', type=int, default=14)
    a = ap.parse_args()
    b = a.batch; w = b.split('.b')[0]
    bmd, bjson = f'work/phase3/batches/{w}/{b}.md', f'work/phase3/batches/{w}/{b}.json'
    xout, vout = f'{OUT}/extract/{w}/{b}.json', f'{OUT}/verify/{w}/{b}.json'
    rdir = f'{OUT}/revise/{w}'
    rout, patch, rres = f'{rdir}/{b}.json', f'{rdir}/{b}.patch.json', f'{rdir}/{b}.resolutions.json'
    (REPO / rdir).mkdir(parents=True, exist_ok=True)
    pr = REPO / 'prompts/v3'
    system = ('You are a revision agent for World Moral Code (phase 3). Your contract and references follow.\n\n'
              + ''.join(f'=== prompts/v3/{n} ===\n{(pr / n).read_text()}\n\n'
                        for n in ('revise-guide.md', 'extract-guide.md', 'ontology-list.md', 'example-claims.json')))
    task = (f'Date: {a.date}. Batch {b}.\nInputs below: the batch ({bmd}), the extraction ({xout}; do NOT modify it) and '
            f'the independent verifier\'s findings ({vout}). The exact segment JSON is at {bjson} if you need it.\n'
            'Resolve every finding against the source text (fix if right, reject with a reason if wrong; add missing '
            'claims that are real). Write ONLY the changes as a patch (with "model" = '
            f'"{a.model}", "date" = "{a.date}") to {patch}, apply it with: python3 -m cekb apply-patch {xout} {patch} '
            f'{rout} ; write the resolutions to {rres}; then run: python3 -m cekb check-batch {rout} --batch {bjson} '
            'and fix the patch / re-apply until the last line is OK. Faithfulness first: never add meaning the quotes '
            'do not carry. When done, reply with one line: fixed, rejected, added, removed, OK/FAIL.\n\n'
            f'=== {bmd} ===\n{(REPO / bmd).read_text()}\n\n=== {xout} ===\n{(REPO / xout).read_text()}\n\n'
            f'=== {vout} ===\n{(REPO / vout).read_text()}')
    P.load_keys()
    import anthropic
    client = anthropic.Anthropic()
    msgs = [{'role': 'user', 'content': [{'type': 'text', 'text': task, 'cache_control': {'type': 'ephemeral'}}]}]
    for turn in range(a.max_turns):
        with client.messages.stream(model=a.model, max_tokens=64000, system=[{'type': 'text', 'text': system,
                                    'cache_control': {'type': 'ephemeral'}}], tools=TOOLS, messages=msgs,
                                    output_config={'effort': a.effort}) as s:
            m = s.get_final_message()
        u = m.usage
        P.log_call('anthropic', a.model, b, 'revise-agent', dict(input=u.input_tokens,
                   cache_read=u.cache_read_input_tokens or 0, cache_write=u.cache_creation_input_tokens or 0,
                   output=u.output_tokens))
        msgs.append({'role': 'assistant', 'content': m.content})
        if m.stop_reason != 'tool_use':
            print(''.join(c.text for c in m.content if c.type == 'text')[-300:])
            break
        res = [{'type': 'tool_result', 'tool_use_id': c.id, 'content': tool(c.name, c.input, w)}
               for c in m.content if c.type == 'tool_use']
        # move the cache breakpoint to the newest turn (max 4 breakpoints: system + this one)
        for mm in msgs:
            if mm['role'] == 'user' and isinstance(mm['content'], list):
                for blk in mm['content']:
                    if isinstance(blk, dict):
                        blk.pop('cache_control', None)
        res[-1]['cache_control'] = {'type': 'ephemeral'}
        msgs.append({'role': 'user', 'content': res})
    ok = (REPO / rout).exists() and subprocess.run(['python3', '-m', 'cekb', 'check-batch', rout, '--batch', bjson],
                                                    cwd=REPO, capture_output=True, text=True).stdout.strip().endswith('OK')
    print('OK' if ok else 'FAIL')


if __name__ == '__main__':
    main()
