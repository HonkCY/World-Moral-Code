"""Local server for the phase-3 site with persistence (stdlib only).

    python3 -m cekb serve [--port 8770] [--lan]

Serves site/ and a tiny JSON API used by the review queue and the Personal Ethics Portfolio:

    GET  /api/ping
    GET  /api/portfolio          -> portfolio/portfolio.json
    PUT  /api/portfolio          <- whole portfolio; new history items are appended to portfolio/history.jsonl
    GET  /api/reviews            -> data/reviews.jsonl as a list
    POST /api/reviews            <- one human review (appended; never rewrites earlier lines)

Binds to 127.0.0.1 unless --lan is given. Nothing is sent anywhere else.
"""
from __future__ import annotations

import json
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .util import DATA, ROOT, now_iso

SITE = ROOT / "site"
PF_DIR = ROOT / "portfolio"
REVIEWS = DATA / "reviews.jsonl"
DECISIONS = {"accept", "reject", "needs_revision", "comment"}
_lock = threading.Lock()


def _claim_ids() -> set[str]:
    ids = set()
    for p in (DATA / "claims").glob("*.json"):
        try:
            ids.update(c["id"] for c in json.loads(p.read_text(encoding="utf-8"))["claims"])
        except (OSError, ValueError, KeyError):
            pass
    return ids


class Handler(SimpleHTTPRequestHandler):
    claim_ids: set[str] = set()

    def log_message(self, fmt, *args):  # quieter
        if "/api/" in (self.path or ""):
            super().log_message(fmt, *args)

    def _json(self, code: int, obj) -> None:
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _body(self, limit: int = 20_000_000):
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > limit:
            raise ValueError("bad length")
        return json.loads(self.rfile.read(n).decode("utf-8"))

    def _api(self) -> str | None:
        p = self.path.split("?", 1)[0]
        i = p.find("/api/")
        return p[i + 5:] if i >= 0 else None

    def do_GET(self):  # noqa: N802
        api = self._api()
        if api is None:
            return super().do_GET()
        if api == "ping":
            return self._json(200, {"ok": True, "at": now_iso()})
        if api == "portfolio":
            p = PF_DIR / "portfolio.json"
            return self._json(200, json.loads(p.read_text(encoding="utf-8")) if p.exists() else {})
        if api == "reviews":
            rows = [json.loads(x) for x in REVIEWS.read_text(encoding="utf-8").splitlines() if x.strip()] if REVIEWS.exists() else []
            return self._json(200, rows)
        return self._json(404, {"error": "unknown endpoint"})

    def do_PUT(self):  # noqa: N802
        if self._api() != "portfolio":
            return self._json(404, {"error": "unknown endpoint"})
        try:
            pf = self._body()
            if not isinstance(pf, dict) or not isinstance(pf.get("entries"), list) or not isinstance(pf.get("history"), list):
                raise ValueError("not a portfolio")
        except (ValueError, json.JSONDecodeError) as exc:
            return self._json(400, {"error": str(exc)})
        with _lock:
            PF_DIR.mkdir(exist_ok=True)
            cur_p = PF_DIR / "portfolio.json"
            old_n = 0
            if cur_p.exists():
                try:
                    old_n = len(json.loads(cur_p.read_text(encoding="utf-8")).get("history", []))
                except ValueError:
                    old_n = 0
            tmp = cur_p.with_suffix(".tmp")
            tmp.write_text(json.dumps(pf, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, cur_p)
            new = pf["history"][old_n:] if len(pf["history"]) >= old_n else pf["history"]
            if new:
                with open(PF_DIR / "history.jsonl", "a", encoding="utf-8") as fh:
                    for h in new:
                        fh.write(json.dumps(h, ensure_ascii=False) + "\n")
        return self._json(200, {"ok": True, "saved": len(pf["entries"])})

    def do_POST(self):  # noqa: N802
        if self._api() != "reviews":
            return self._json(404, {"error": "unknown endpoint"})
        try:
            r = self._body(100_000)
            entry = {"record_id": str(r["record_id"]), "decision": str(r["decision"]),
                     "reviewer": str(r.get("reviewer", "human:anonymous")), "note": str(r.get("note", ""))[:5000],
                     "at": str(r.get("at") or now_iso())}
            if entry["decision"] not in DECISIONS:
                raise ValueError("bad decision")
            if not entry["reviewer"].startswith("human:"):
                entry["reviewer"] = "human:" + entry["reviewer"]
            if entry["record_id"] not in self.claim_ids:
                raise ValueError("unknown record id")
        except (KeyError, ValueError, json.JSONDecodeError) as exc:
            return self._json(400, {"error": str(exc)})
        with _lock, open(REVIEWS, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return self._json(200, {"ok": True})


def main(port: int = 8770, lan: bool = False) -> int:
    if not (SITE / "index.html").exists():
        print("site/ has not been built yet: run  python3 -m cekb site")
        return 1
    Handler.claim_ids = _claim_ids()
    host = "0.0.0.0" if lan else "127.0.0.1"
    srv = ThreadingHTTPServer((host, port), partial(Handler, directory=str(SITE)))
    print(f"World Moral Code: http://{'<this machine>' if lan else '127.0.0.1'}:{port}/  (Ctrl-C to stop)")
    if lan:
        print("Note: --lan makes the site, your reviews and your portfolio reachable from your local network.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


def import_reviews(path: str) -> int:
    ids = _claim_ids()
    have = set()
    if REVIEWS.exists():
        for ln in REVIEWS.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                x = json.loads(ln)
                have.add((x["record_id"], x.get("at"), x.get("reviewer")))
    added = skipped = bad = 0
    with open(REVIEWS, "a", encoding="utf-8") as out:
        for ln in Path(path).read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            try:
                x = json.loads(ln)
                if x["record_id"] not in ids or x["decision"] not in DECISIONS:
                    raise ValueError
            except (ValueError, KeyError):
                bad += 1
                continue
            key = (x["record_id"], x.get("at"), x.get("reviewer"))
            if key in have:
                skipped += 1
                continue
            if not str(x.get("reviewer", "")).startswith("human:"):
                x["reviewer"] = "human:" + str(x.get("reviewer", "anonymous"))
            out.write(json.dumps({k: x.get(k) for k in ("record_id", "decision", "reviewer", "note", "at")}, ensure_ascii=False) + "\n")
            have.add(key)
            added += 1
    print(f"imported {added}, already present {skipped}, invalid {bad}")
    return 0 if not bad else 1
