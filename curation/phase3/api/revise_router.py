"""Revise every verified-but-unrevised batch with the pi agent on API billing, balancing spend across providers.

Each batch goes to the provider with more budget left (cap minus ledger spend, which also counts verification).
Stops when both providers reach their caps, or when nothing is ready and the Codex loop has exited.
usage: .venv/bin/python curation/phase3/api/revise_router.py [--par 4] [--cap-anthropic 140] [--cap-openai 140]
"""
import argparse, json, subprocess, threading, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
LEDGER = REPO / 'work/phase3/api_ledger.jsonl'
SUB = REPO / 'work/phase3/revise_submitted.txt'
MODELS = {'anthropic': 'anthropic/claude-opus-5-5', 'openai': 'openai/gpt-5.6-terra'}
lock = threading.Lock()


def spent():
    t = {'anthropic': 0.0, 'openai': 0.0}
    for line in LEDGER.read_text().splitlines():
        r = json.loads(line); t[r['provider']] = t.get(r['provider'], 0) + r['usd']
    return t


def say(*a):
    with lock:
        print(time.strftime('%H:%M:%S'), *a, flush=True)


def next_batch():
    with lock:
        r = subprocess.run(['python3', 'curation/phase3/codex/revise_ready.py'], cwd=REPO, capture_output=True, text=True)
        ready = json.loads(r.stdout)
        for w, ns in ready.items():
            b = f'{w}.b{ns[0]:03d}'
            with SUB.open('a') as f:
                f.write(b + '\n')
            return b
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--par', type=int, default=4)
    ap.add_argument('--cap-anthropic', type=float, default=140)
    ap.add_argument('--cap-openai', type=float, default=140)
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    a = ap.parse_args()
    caps = {'anthropic': a.cap_anthropic, 'openai': a.cap_openai}
    stop = threading.Event()

    def worker():
        while not stop.is_set():
            s = spent()
            left = {p: caps[p] - s[p] for p in caps}
            prov = max(left, key=left.get)
            if left[prov] <= 1.5:
                stop.set(); say(f'STOP: caps reached {s}'); return
            b = next_batch()
            if not b:
                if subprocess.run(['pgrep', '-f', 'codex/run.py'], capture_output=True).returncode != 0:
                    say('nothing ready and Codex loop finished'); return
                time.sleep(60); continue
            r = subprocess.run(['curation/phase3/api/revise_one.sh', 'pi', b, a.date, MODELS[prov]],
                               cwd=REPO, capture_output=True, text=True)
            say(f'r {b} [{prov}]: {" | ".join(r.stdout.strip().splitlines()[-2:])}')

    ts = [threading.Thread(target=worker) for _ in range(a.par)]
    for i, t in enumerate(ts):
        t.start(); time.sleep(5)
    for t in ts:
        t.join()
    say(f'done; spent {spent()}')


if __name__ == '__main__':
    main()
