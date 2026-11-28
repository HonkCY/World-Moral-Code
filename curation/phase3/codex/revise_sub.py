"""Revise verified-but-unrevised batches with Codex on the ChatGPT subscription (no API cost).

Loops until nothing is ready and the extraction loops have exited, or Codex weekly usage >= --codex-stop.
usage: .venv/bin/python curation/phase3/codex/revise_sub.py [--par 6] [--date D]
"""
import argparse, json, subprocess, threading, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SUB = REPO / 'work/phase3/revise_submitted.txt'
lock = threading.Lock()


def say(*a):
    with lock:
        print(time.strftime('%H:%M:%S'), *a, flush=True)


def used():
    r = subprocess.run([str(REPO / 'curation/phase3/codex/usage.sh')], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def next_batch():
    with lock:
        r = subprocess.run(['python3', 'curation/phase3/codex/revise_ready.py'], cwd=REPO, capture_output=True, text=True)
        for w, ns in json.loads(r.stdout).items():
            b = f'{w}.b{ns[0]:03d}'
            with SUB.open('a') as f:
                f.write(b + '\n')
            return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--par', type=int, default=6)
    ap.add_argument('--codex-stop', type=float, default=98.0)
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    a = ap.parse_args()
    stop = threading.Event()

    def worker():
        while not stop.is_set():
            u = used()
            if u is not None and u >= a.codex_stop:
                stop.set(); say(f'STOP: codex used {u}%'); return
            b = next_batch()
            if not b:
                if subprocess.run(['pgrep', '-f', 'codex/run.py'], capture_output=True).returncode != 0:
                    say('nothing ready and extraction loops finished'); return
                time.sleep(120); continue
            r = subprocess.run(['curation/phase3/api/revise_one.sh', 'codex-sub', b, a.date], cwd=REPO,
                               capture_output=True, text=True)
            say(f'r {b}: {(r.stdout.strip().splitlines() or ["?"])[-1]}  codex {used()}%')

    ts = [threading.Thread(target=worker) for _ in range(a.par)]
    for t in ts:
        t.start(); time.sleep(3)
    for t in ts:
        t.join()
    say('done')


if __name__ == '__main__':
    main()
