"""Sonnet (Anthropic API) verification of every extracted-but-unverified batch, until a ledger cap.

Extractions must pass check-batch. A reply that is not valid JSON is retried once. Loops while the Codex extraction loop
runs; stops at --cap (Anthropic ledger USD). Priority: Pali and Chinese works first.
usage: .venv/bin/python curation/phase3/api/verify_sweep.py --cap 188 [--par 6] [--date D]
"""
import argparse, json, subprocess, sys, threading, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

REPO = P.REPO
X = REPO / 'runs/phase3'
lock = threading.Lock()
taken = set()
FIRST = ('pli-', 'liji', 'jinsilu', 'daodejing', 'mozi', 'hanfeizi', 'ganying', 'gongguoge', 'liaofan', 'yinzhiwen')


def say(*a):
    with lock:
        print(time.strftime('%H:%M:%S'), *a, flush=True)


def spent():
    return sum(json.loads(l)['usd'] for l in P.LEDGER.read_text().splitlines() if json.loads(l)['provider'] == 'anthropic')


def pending():
    out = []
    for x in X.glob('extract/*/*.b[0-9][0-9][0-9].json'):
        b, w = x.stem, x.parent.name
        if b in taken or (X / 'verify' / w / f'{b}.json').exists():
            continue
        out.append(b)
    return sorted(out, key=lambda b: (not b.startswith(FIRST), b))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cap', type=float, required=True)
    ap.add_argument('--par', type=int, default=6)
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    a = ap.parse_args()
    P.load_keys()
    import anthropic
    clients = {'anthropic': anthropic.Anthropic()}
    P.RAW = X / 'api-raw'
    stop = threading.Event()

    def next_b():
        with lock:
            for b in pending():
                w = b.split('.b')[0]
                lg = X / 'codex-logs' / f'{b}.jsonl'
                if lg.exists() and time.time() - lg.stat().st_mtime < 180:
                    continue  # Codex may still be writing/fixing this extraction
                r = subprocess.run(['python3', '-m', 'cekb', 'check-batch', f'runs/phase3/extract/{w}/{b}.json', '--batch',
                                    f'work/phase3/batches/{w}/{b}.json'], cwd=REPO, capture_output=True, text=True)
                taken.add(b)
                if r.stdout.strip().endswith('OK'):
                    return b
        return None

    def worker():
        while not stop.is_set():
            if spent() >= a.cap:
                stop.set(); say(f'STOP: anthropic ledger ${spent():.2f} >= cap {a.cap}'); return
            b = next_b()
            if not b:
                if subprocess.run(['pgrep', '-f', 'codex/run.py'], capture_output=True).returncode != 0:
                    say('nothing pending and extraction loop finished'); return
                time.sleep(90); continue
            w = b.split('.b')[0]
            for attempt in (1, 2):
                try:
                    v = P.verify(clients, 'anthropic', 'claude-sonnet-5-5', b, 'runs/phase3', a.date,
                                 X / 'extract' / w / f'{b}.json', REPO / f'work/phase3/batches/{w}/{b}.md', 'low')
                    say(f'v {b}: {v}'); break
                except Exception as e:
                    say(f'v {b}: attempt {attempt} ERROR {e!r:.150}')

    ts = [threading.Thread(target=worker) for _ in range(a.par)]
    for t in ts:
        t.start(); time.sleep(2)
    for t in ts:
        t.join()
    say(f'done; anthropic ${spent():.2f}')


if __name__ == '__main__':
    main()
