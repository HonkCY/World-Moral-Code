"""Codex cross-verification of the Claude-extracted (already revised) batches; stops at Codex weekly usage >= --codex-stop.
usage: .venv/bin/python curation/phase3/codex/xverify.py LIST.json [--par 8] [--date D]"""
import argparse, json, os, subprocess, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
lock = threading.Lock()
def say(*a):
    with lock: print(time.strftime('%H:%M:%S'), *a, flush=True)
def used():
    r = subprocess.run([str(REPO / 'curation/phase3/codex/usage.sh')], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except ValueError: return None
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('list'); ap.add_argument('--par', type=int, default=8)
    ap.add_argument('--codex-stop', type=float, default=98.0); ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    a = ap.parse_args(); stop = threading.Event()
    todo = [b for b in json.load(open(a.list)) if not (REPO / f'runs/phase3/{os.environ.get("XVDIR", "xverify")}/{b.split(".b")[0]}/{b}.json').exists()]
    say(f'{len(todo)} batches to cross-verify; codex {used()}%')
    def one(b):
        if stop.is_set(): return
        u = used()
        if u is not None and u >= a.codex_stop: stop.set(); say(f'STOP: codex used {u}%'); return
        r = subprocess.run([str(REPO / 'curation/phase3/codex' / os.environ.get('XVSCRIPT', 'xverify_one.sh')), b, a.date], cwd=REPO, capture_output=True, text=True)
        say(f'xv {b}: {(r.stdout.strip().splitlines() or ["?"])[-1]}  codex {used()}%')
    with ThreadPoolExecutor(a.par) as ex: list(ex.map(one, todo))
    say('done')
if __name__ == '__main__': main()
