"""Production loop: Codex (subscription) extracts, Sonnet API verifies. Revision runs separately (Claude workflow).

- Skips batches that already have an extraction.
- Stops launching new extractions when Codex weekly used_percent >= --codex-stop.
- Stops verifying when the Anthropic ledger total >= --anthropic-cap (USD).
usage: .venv/bin/python curation/phase3/codex/run.py --par 6 --note-file F work1 work2 ...   (works in priority order)
"""
import argparse, json, os, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'curation/phase3/api'))
import pipeline as P  # noqa: E402

OUT = 'runs/phase3'
lock = threading.Lock()


def codex_used():
    r = subprocess.run([str(REPO / 'curation/phase3/codex/usage.sh')], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def anthropic_spent():
    t = 0.0
    if P.LEDGER.exists():
        for line in P.LEDGER.read_text().splitlines():
            r = json.loads(line)
            if r['provider'] == 'anthropic':
                t += r['usd']
    return t


def say(*a):
    with lock:
        print(time.strftime('%H:%M:%S'), *a, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('works', nargs='+')
    ap.add_argument('--par', type=int, default=6)
    ap.add_argument('--codex-stop', type=float, default=98.0)
    ap.add_argument('--anthropic-cap', type=float, default=140.0)
    ap.add_argument('--note-file')
    ap.add_argument('--reverse', action='store_true')
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    a = ap.parse_args()
    note = Path(a.note_file).read_text().strip() if a.note_file else ''

    queue = []
    if a.reverse:
        a.works = a.works[::-1]
    for w in a.works:
        for f in sorted((REPO / 'work/phase3/batches' / w).glob(f'{w}.b*.json')):
            if not (REPO / OUT / 'extract' / w / f.name).exists():
                queue.append(f.stem)
    say(f'{len(queue)} batches queued; codex used {codex_used()}%; anthropic ${anthropic_spent():.2f}')

    P.load_keys()
    import anthropic
    clients = {'anthropic': anthropic.Anthropic()}
    P.RAW = REPO / OUT / 'api-raw'
    stop = threading.Event()

    def one(b):
        if stop.is_set():
            return
        u = codex_used()
        if u is not None and u >= a.codex_stop:
            stop.set(); say(f'STOP: codex used {u}%'); return
        w = b.split('.b')[0]
        if (REPO / OUT / 'extract' / w / f'{b}.json').exists() or (REPO / OUT / 'codex-logs' / f'{b}.jsonl').exists():
            return  # done or in flight in another loop
        env = dict(os.environ, NOTE=note)
        r = subprocess.run([str(REPO / 'curation/phase3/codex/extract_one.sh'), b, OUT, a.date],
                           cwd=REPO, env=env, capture_output=True, text=True)
        ok = r.stdout.strip().splitlines()[-1:] == ['OK']
        say(f'x {b}: {"OK" if ok else "FAIL"}  codex {codex_used()}%')
        if not ok:
            return
        if anthropic_spent() >= a.anthropic_cap:
            say(f'verify skipped (anthropic cap) {b}'); return
        x = REPO / OUT / 'extract' / w / f'{b}.json'
        try:
            v = P.verify(clients, 'anthropic', 'claude-sonnet-5-5', b, OUT, a.date, x,
                         REPO / f'work/phase3/batches/{w}/{b}.md', 'low')
            say(f'v {b}: {v}')
        except Exception as e:  # keep going; batch stays extract-only
            say(f'v {b}: ERROR {e!r:.200}')

    with ThreadPoolExecutor(a.par) as ex:
        list(ex.map(one, queue))
    say(f'done; codex used {codex_used()}%; anthropic ${anthropic_spent():.2f}')


if __name__ == '__main__':
    main()
