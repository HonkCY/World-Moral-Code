"""Direct-API extraction harness (trial): Anthropic extracts, OpenAI verifies, every call is costed.

Keys come from ~/.config/wmc/api.env (never printed). Every API call appends one line to the ledger
(work/phase3/api_ledger.jsonl) with token usage and the computed USD cost.

usage: .venv/bin/python curation/phase3/api/pipeline.py --out runs/phase3/trial-api <batch_id> [...]
       .venv/bin/python curation/phase3/api/pipeline.py --ledger      # totals
"""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
LEDGER = REPO / 'work/phase3/api_ledger.jsonl'
P = REPO / 'prompts/v3'

# USD per 1M tokens. Anthropic: shared/models.md (claude-api skill, 2026-11); OpenAI: developers.openai.com pricing
# page fetched 2026-11-27. cache_write = 5-minute TTL (1.25x input). Batch tier = half price on both.
PRICES = {
    'claude-opus-5-5':   dict(inp=4.00, cache_read=0.20, cache_write=5.00, out=20.00),
    'claude-sonnet-5-5': dict(inp=2.00, cache_read=0.10, cache_write=2.50, out=10.00),
    'gpt-5.6-terra':     dict(inp=2.00, cache_read=0.20, out=12.00),
    'gpt-5.6-luna':      dict(inp=0.20, cache_read=0.02, out=1.20),
    'gpt-5.6-sol':       dict(inp=4.00, cache_read=0.40, out=20.00),
    'gpt-5.5':           dict(inp=5.00, cache_read=0.50, out=30.00),
}


def load_keys():
    for line in (Path.home() / '.config/wmc/api.env').read_text().splitlines():
        if '=' in line:
            k, v = line.split('=', 1)
            os.environ.setdefault(k.strip(), v.strip())


def log_call(provider, model, batch_id, stage, u, batch_tier=False):
    p = PRICES[model]
    cost = (u['input'] * p['inp'] + u['cache_read'] * p['cache_read'] + u.get('cache_write', 0) * p.get('cache_write', 0)
            + u['output'] * p['out']) / 1e6
    if batch_tier:
        cost /= 2
    rec = dict(ts=time.strftime('%Y-%m-%dT%H:%M:%S%z'), provider=provider, model=model, batch_id=batch_id,
               stage=stage, batch_tier=batch_tier, usage=u, usd=round(cost, 5))
    with LEDGER.open('a') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(f'  [{provider} {model} {stage}] in={u["input"]} cache_r={u["cache_read"]} cache_w={u.get("cache_write", 0)} '
          f'out={u["output"]}  ${cost:.4f}', flush=True)
    return cost


def ledger_totals():
    tot, by = 0.0, {}
    if LEDGER.exists():
        for line in LEDGER.read_text().splitlines():
            r = json.loads(line)
            tot += r['usd']
            k = (r['provider'], r['model'])
            by[k] = by.get(k, 0) + r['usd']
    for k, v in sorted(by.items()):
        print(f'{k[0]:10} {k[1]:20} ${v:.4f}')
    print(f'TOTAL ${tot:.4f}')


def json_from(text):
    m = re.search(r'```(?:json)?\s*\n(.*?)\n```', text, re.S)
    s = m.group(1) if m else text[text.find('{'):text.rfind('}') + 1]
    return json.loads(s)


def check(xout, bjson):
    r = subprocess.run(['python3', '-m', 'cekb', 'check-batch',
                        str(xout), '--batch', str(bjson)], cwd=REPO, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    return out.splitlines()[-1].strip() == 'OK' if out else False, out


# ---------------------------------------------------------------- provider-neutral call
RAW = None  # directory for raw replies (set in main)


def llm(clients, prov, model, system, messages, batch_id, stage, effort):
    """messages: [{'role': 'user'|'assistant', 'content': str}]. Returns reply text (raw copy saved)."""
    text = _llm(clients, prov, model, system, messages, batch_id, stage, effort)
    if RAW:
        RAW.mkdir(parents=True, exist_ok=True)
        (RAW / f'{batch_id}.{stage}.{prov}.txt').write_text(text)
    return text


def _llm(clients, prov, model, system, messages, batch_id, stage, effort):
    if prov == 'anthropic':
        with clients['anthropic'].messages.stream(
                model=model, max_tokens=128000, messages=messages, output_config={'effort': effort},
                system=[{'type': 'text', 'text': system, 'cache_control': {'type': 'ephemeral'}}]) as s:
            msg = s.get_final_message()
        u = msg.usage
        log_call(prov, model, batch_id, stage, dict(input=u.input_tokens, cache_read=u.cache_read_input_tokens or 0,
                                                    cache_write=u.cache_creation_input_tokens or 0, output=u.output_tokens))
        if msg.stop_reason not in ('end_turn', 'stop_sequence'):
            raise RuntimeError(f'{batch_id} {stage}: stop_reason={msg.stop_reason}')
        return ''.join(b.text for b in msg.content if b.type == 'text')
    r = clients['openai'].responses.create(model=model, instructions=system, input=messages,
                                           reasoning={'effort': effort}, max_output_tokens=128000,
                                           text={'format': {'type': 'json_object'}})
    u = r.usage
    cached = getattr(getattr(u, 'input_tokens_details', None), 'cached_tokens', 0) or 0
    log_call(prov, model, batch_id, stage, dict(input=u.input_tokens - cached, cache_read=cached, output=u.output_tokens))
    if r.status != 'completed':
        raise RuntimeError(f'{batch_id} {stage}: status={r.status} {getattr(r, "incomplete_details", "")}')
    return r.output_text


EXTRACT_SYSTEM = lambda: ('You are an extraction agent for World Moral Code (phase 3). Your contract follows.\n\n'
    '=== prompts/v3/extract-guide.md ===\n' + (P / 'extract-guide.md').read_text() +
    '\n\n=== prompts/v3/ontology-list.md ===\n' + (P / 'ontology-list.md').read_text() +
    '\n\n=== prompts/v3/example-claims.json ===\n' + (P / 'example-claims.json').read_text())
VERIFY_SYSTEM = lambda: ('You are an INDEPENDENT VERIFIER for World Moral Code (phase 3). You did not write this extraction; '
    'do not assume it is right.\n\n=== prompts/v3/verify-guide.md ===\n' + (P / 'verify-guide.md').read_text() +
    '\n\n=== prompts/v3/extract-guide.md (what "correct" means) ===\n' + (P / 'extract-guide.md').read_text() +
    '\n\n=== prompts/v3/ontology-list.md ===\n' + (P / 'ontology-list.md').read_text())


def extract(clients, prov, model, b, out, date, effort):
    work = b.split('.b')[0]
    bmd = REPO / f'work/phase3/batches/{work}/{b}.md'
    bjson = REPO / f'work/phase3/batches/{work}/{b}.json'
    xout = REPO / out / f'extract/{work}/{b}.json'
    xout.parent.mkdir(parents=True, exist_ok=True)
    system = EXTRACT_SYSTEM()
    task = (f'Date: {date}. Batch {b}. Screen every segment and extract every normative claim as the guide specifies.\n'
            f'Reply with ONLY the output JSON object in one ```json block. Top-level "model" = "{model}", "date" = "{date}"; '
            'do NOT write tradition/system/provenance on claims (filled automatically). The coordinator runs '
            'check-batch for you and will send back any errors.\n'
            'Faithfulness first: never add meaning the quotes do not carry; never invent reasons, consequences, '
            'premises or exceptions.\n\n'
            f'=== batch {b}.md ===\n' + bmd.read_text())
    messages = [{'role': 'user', 'content': task}]
    text = llm(clients, prov, model, system, messages, b, 'extract', effort)
    doc = json_from(text)
    xout.write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    ok, report = check(xout.relative_to(REPO), bjson.relative_to(REPO))
    for rnd in range(2):
        if ok:
            break
        print(f'  check FAIL (round {rnd + 1}); asking for a patch', flush=True)
        messages += [{'role': 'assistant', 'content': text},
                     {'role': 'user', 'content':
                      'check-batch output:\n```\n' + report[-6000:] + '\n```\nFix every ERROR. Reply with ONLY a patch JSON '
                      'in one ```json block: {"replace_claims": [full corrected claim records, same ids], "add_claims": [], '
                      '"remove_claims": [ids], "replace_screening": [full corrected screening records], '
                      '"add_interpretations": [], "replace_interpretations": [], "remove_interpretations": []}. '
                      'Empty arrays for unused keys; no provenance/tradition/system.'}]
        text = llm(clients, prov, model, system, messages, b, f'fix{rnd + 1}', effort)
        patch = json_from(text)
        patch.update(batch_id=b, model=model, date=date)
        pf = xout.with_suffix('.fixpatch.json')
        pf.write_text(json.dumps(patch, ensure_ascii=False, indent=1))
        tmp = xout.with_suffix('.fixed.json')
        r = subprocess.run(['python3', '-m', 'cekb', 'apply-patch', str(xout.relative_to(REPO)),
                            str(pf.relative_to(REPO)), str(tmp.relative_to(REPO))], cwd=REPO, capture_output=True, text=True)
        if r.returncode == 0:
            os.replace(tmp, xout)
        ok, report = check(xout.relative_to(REPO), bjson.relative_to(REPO))
    return ok, xout, bmd


def verify(clients, prov, model, b, out, date, xout, bmd, effort):
    work = b.split('.b')[0]
    vout = REPO / out / f'verify/{work}/{b}.json'
    vout.parent.mkdir(parents=True, exist_ok=True)
    inp = (f'Date: {date}. Check every claim against the source texts and every segment for missed normative content. '
           f'Reply with ONLY the findings JSON in one ```json block, with "verifier_model": "{model}" and "date": "{date}". '
           'Every claim id must appear in "claims".\n\n'
           f'=== source batch {b}.md ===\n' + bmd.read_text() + f'\n\n=== extraction {b}.json ===\n' + xout.read_text())
    doc = json_from(llm(clients, prov, model, VERIFY_SYSTEM(), [{'role': 'user', 'content': inp}], b, 'verify', effort))
    vout.write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    cl = doc.get('claims', [])
    cl = cl.values() if isinstance(cl, dict) else cl
    verdicts = [c.get('verdict') for c in cl if isinstance(c, dict)]
    return {k: verdicts.count(k) for k in ('ok', 'minor', 'major')} | {'missing': len(doc.get('missing', []))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('batches', nargs='*')
    ap.add_argument('--out', default='runs/phase3/trial-api')
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    ap.add_argument('--xprov', default='anthropic')
    ap.add_argument('--xmodel', default='claude-opus-5-5')
    ap.add_argument('--vprov', default='openai')
    ap.add_argument('--xeffort', default='medium')
    ap.add_argument('--vmodel', default='gpt-5.6-terra')
    ap.add_argument('--veffort', default='low')
    ap.add_argument('--ledger', action='store_true')
    a = ap.parse_args()
    if a.ledger:
        return ledger_totals()
    load_keys()
    import anthropic, openai
    global RAW
    RAW = REPO / a.out / 'raw'
    clients = {'anthropic': anthropic.Anthropic(), 'openai': openai.OpenAI()}
    for b in a.batches:
        print(f'== {b}', flush=True)
        ok, xout, bmd = extract(clients, a.xprov, a.xmodel, b, a.out, a.date, a.xeffort)
        print(f'  check: {"OK" if ok else "FAIL"}', flush=True)
        if ok:
            print('  verify:', verify(clients, a.vprov, a.vmodel, b, a.out, a.date, xout, bmd, a.veffort), flush=True)
    ledger_totals()


if __name__ == '__main__':
    main()
